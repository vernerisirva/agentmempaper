from contextlib import closing
import json
import sqlite3
import unittest
from unittest.mock import patch

from experiments.provider_review import openai_batch as batch
from paper_scout.operational_preflight import CostCeilingExceeded
import test_provider_budget as budget_tests


class AsyncReviewTests(unittest.TestCase):
    def setUp(self):
        self.b = budget_tests.DirectBudgetTests()
        self.addCleanup(self.b.doCleanups)
        self.b.setUp()
        self.work = {i:(i, batch.topical(i), None) for i in ("one", "two")}
        self.job = dict(metadata={"scout_batch":batch.marker(self.work)}, endpoint=batch.ENDPOINT,
                        id="batch_synthetic", status="completed", output_file_id="file_a")
        self.reply = dict(model=batch.MINI, choices=[dict(finish_reason="stop",
            message={"content":json.dumps({"tier":"core"})})],
            usage=dict(prompt_tokens=500, completion_tokens=60, total_tokens=560))

    def submit(self):
        sender = batch.stage(self.b.ledger, self.work)
        with patch.object(batch, "api", side_effect=[{"id":"file"},self.job]):
            sender("fixture", lambda: True)
        with self.assertRaises(ValueError):
            sender("fixture", lambda: True)

    def test_partial_reservation_rolls_back_no_orphan(self):
        with closing(sqlite3.connect(self.b.path)) as db, db:
            db.execute("UPDATE operational_daily_budget SET attempts=299")
        with self.assertRaises(CostCeilingExceeded):
            batch.stage(self.b.ledger, self.work)
        self.assertEqual(self.b.ledger.report(self.b.budget)["benchmark_attempts"], 0)

    def test_no_submission_after_failed_checkpoint_or_lost_reply(self):
        sender = batch.stage(self.b.ledger, self.work)
        with patch.object(batch, "api") as api, self.assertRaises(ValueError):
            sender("fixture", lambda: False)
        api.assert_not_called()
        with self.assertRaises(ValueError):
            sender("fixture", lambda: True)
        with self.assertRaises(sqlite3.IntegrityError):
            batch.stage(self.b.ledger, self.work)

    def output(self, *ids):
        return b"\n".join(json.dumps(dict(custom_id=i,
                response=dict(status_code=200, body=self.reply))).encode() for i in ids)

    def test_unordered_partial_duplicate_and_replayed_results(self):
        self.submit()
        with patch.object(batch, "api", side_effect=[self.job,self.output("one","one")]):
            with self.assertRaises(ValueError):
                batch.collect(self.b.ledger, self.work, "fixture")
        with patch.object(batch, "api", side_effect=[self.job,self.output("two")]):
            self.assertEqual(batch.collect(self.b.ledger, self.work, "fixture"), "unresolved")
        with patch.object(batch, "api", side_effect=[self.job,self.output("two","one")]):
            self.assertEqual(batch.collect(self.b.ledger, self.work, "fixture"), "reconciled")
            self.assertEqual(batch.collect(self.b.ledger, self.work, "fixture"), "reconciled")
        charges = self.b.ledger.report(self.b.budget)
        self.assertEqual(charges["providers"]["openai"]["used_usd"], .00129)
        self.assertEqual(charges["benchmark_attempts"], 2)

    def test_errors_retain_unknown_cost_and_dispute_overcharge(self):
        self.submit()
        self.job.update(error_file_id="file_b")
        error = dict(custom_id="one",response=dict(status_code=503,body={"usage":{"cost":2.0}}))
        with patch.object(batch, "api", side_effect=[self.job,self.output("two"),json.dumps(error).encode()]):
            self.assertEqual(batch.collect(self.b.ledger, self.work, "fixture"), "unresolved")
        self.assertEqual(self.b.ledger.report(self.b.budget)["providers"]["openai"]["basis"], "disputed")
        with closing(sqlite3.connect(self.b.path)) as db:
            self.assertEqual(dict(db.execute("SELECT reference,basis FROM operational_provider_calls")),
                             {"one":"disputed","two":"estimated"})
