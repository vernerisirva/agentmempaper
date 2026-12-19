from contextlib import closing
from datetime import timedelta
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from experiments.preliminary_reviews import runner as r
from paper_scout import provider_budget as pb, daily_budget as daily
from test_preliminary import manuscript, response, DAY


def synthetic(source, route=r.ev.ROUTES[0]):
    row = dict(canonical_id=source["context"]["canonical_id"], context_id=source["context"]["context_id"],
               revision=source["revision"], published=str(DAY), tier=1, priority=1, pages=source["coverage"]["source_pages"],
               topics=["Agentic memory"], flags=[])
    return r.task(row, source, route)


class RunnerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / r.STATE_PATHS[0]
        self.path.parent.mkdir(parents=True)
        self.source = manuscript()
        self.item = synthetic(self.source)
        self.tasks = [self.item]
        day = patch.object(daily, "utc_day", return_value=DAY)
        day.start()
        self.addCleanup(day.stop)
        self.owner = daily.reserve_day(self.path, DAY, needs_router=False)
        daily.start_day(self.path, DAY, self.owner)
        self.ledger = pb.ProviderLedger(self.path, DAY, self.owner)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(r.TABLE)
            db.execute("UPDATE operational_daily_budget SET spent=2.542,attempts=57")
            db.executemany("INSERT INTO operational_provider_calls VALUES(?,?,?,'google','old',1,1,1,?,1,'estimated')",
                           [(str(i),'prior',str(DAY),str(DAY)) for i in range(241)])
        self.assertEqual(daily.attempts_used(self.path, DAY), 298)
        self.refs = [self.item["reference"]]+["notes-study1-"+sha256(str(i).encode()).hexdigest() for i in range(99)]
        checksum = patch.object(pb, "STUDY_SET", sha256("\n".join(sorted(self.refs)).encode()).hexdigest())
        checksum.start()
        self.addCleanup(checksum.stop)

    def reserve(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            self.ledger.reserve_in_transaction(db, self.item["reference"], "google", self.item["body"],
                                               benchmark=True, batch=False, study_refs=self.refs)
            db.execute("INSERT INTO preliminary_study_jobs VALUES(?,?,?,?,?,?,'prepared',NULL,NULL,NULL,NULL)",
                       (self.item["reference"], r.PIN, self.item["route"], self.item["context_id"],
                        self.item["canonical_id"], self.item["revision"]))

    def test_scoped_cap_and_bad_pin(self):
        self.assertEqual(pb.study_limit(DAY, self.refs[0], self.item["body"], self.refs), 398)
        self.assertEqual(pb.study_limit(DAY+timedelta(days=1), self.refs[0], self.item["body"], self.refs), 300)
        with self.assertRaises(pb.CostCeilingExceeded):
            pb.study_limit(DAY, self.refs[0], dict(self.item["body"], temperature=.3), self.refs)
        with self.assertRaises(pb.CostCeilingExceeded):
            r.stage(self.ledger, self.tasks, 1)
        self.assertEqual(daily.attempts_used(self.path, DAY), 298)
        self.assertIsNone(daily.reserve_day(self.path, DAY, needs_router=False))

    def historical_attempt(self):
        # Simulate another historical receipt under the pre-allocation rules.
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,'google','old',1,1,1,?,1,'estimated')",
                       ("extra", "prior", str(DAY), str(DAY)))

    def test_changed_day_counter_blocks_new_allocation(self):
        self.historical_attempt()
        with self.assertRaisesRegex(pb.CostCeilingExceeded, "counter_changed"):
            self.reserve()

    def test_no_accidental_bypass_or_borrowing(self):
        self.reserve()
        with self.assertRaisesRegex(pb.CostCeilingExceeded, "reserved_production_slots"):
            self.ledger.reserve("normal", "google", self.item["body"], benchmark=True)
        self.historical_attempt()
        with self.assertRaisesRegex(pb.CostCeilingExceeded, "daily_paper"):
            self.ledger.reserve("other", "google", self.item["body"], benchmark=True)
        self.assertEqual(daily.attempts_used(self.path, DAY), 300)
        self.assertNotEqual(self.item["reference"], synthetic(self.source,"mini-low")["reference"])
        with self.assertRaisesRegex(ValueError, "pending commitment"):
            r.stage(self.ledger, self.tasks, 1)

    def test_unsettled_execution_and_duplicate_dispatch(self):
        self.reserve()
        with patch.object(r, "_post", side_effect=TimeoutError) as post:
            self.assertEqual(r.dispatch(self.ledger, self.item, lambda _: "fixture")[0], "failed")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                r.dispatch(self.ledger, self.item, lambda _: "fixture")
            self.assertEqual(post.call_count, 1)
        rows, notes = r.results(self.path, self.tasks)
        self.assertIsNone(rows[0]["debit"])
        self.assertFalse(notes)
        with r.readonly(self.path) as db:
            self.assertEqual(db.execute("SELECT maximum=debit FROM operational_provider_calls WHERE reference=?",
                                        (self.refs[0],)).fetchone(), (1,))

    def test_response_is_revalidated_and_separate(self):
        self.reserve()
        with patch.object(r,"_post", return_value=response(self.source)):
            self.assertEqual(r.dispatch(self.ledger, self.item, lambda _: "fixture")[0], "complete")
        rows, notes = r.results(self.path, self.tasks)
        self.assertEqual(len(notes), 1)
        self.assertTrue(rows[0]["full_coverage"])
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertFalse(db.execute("PRAGMA table_info(paper_quality_assessments)").fetchall())
            self.assertFalse(db.execute("PRAGMA table_info(discovery_notes_v1)").fetchall())
            db.execute("UPDATE preliminary_study_jobs SET response='{}'")
        with self.assertRaises(ValueError):
            r.results(self.path, self.tasks)

    def test_unknown_day_and_proven_unsent(self):
        self.reserve()
        with patch.object(daily,"utc_day",return_value=DAY+timedelta(days=1)), patch.object(r,"_post") as send:
            with self.assertRaises(ValueError):
                r.dispatch(self.ledger, self.item, lambda _: "fixture")
            send.assert_not_called()
        self.ledger.settle(self.refs[0],{},unsent=True)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE preliminary_study_jobs SET status='unsent'")
        self.assertEqual(r.results(self.path, self.tasks), ([],{}))

    def test_expensive_configuration_fails_before_debit(self):
        with patch.dict(pb.LIMIT,google=10):
            with self.assertRaisesRegex(pb.CostCeilingExceeded, "projection"):
                self.reserve()
        self.assertEqual(daily.attempts_used(self.path, DAY), 298)
