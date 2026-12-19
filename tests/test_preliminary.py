from contextlib import closing
from dataclasses import replace
from datetime import date, timedelta
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import daily_budget
from paper_scout import preliminary as pre
from paper_scout import preliminary_pilot as pilot
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.provider_budget import USD
from test_promotion_gate import fixture


DAY = date(2026, 12, 19)


def manuscript(number="2612.11111"):
    paper, document, _, _ = fixture()
    version = number + "v1"
    with patch.object(pre, "fetch_and_extract_pdf",
                      return_value=replace(document, source_url="https://arxiv.org/pdf/" + version)):
        return pre.acquire(replace(paper, arxiv_id=number), version)


def response(source):
    block = next(b["evidence_id"] for b in source["context"]["blocks"] if b["eligible"])
    result = {k: {"block": block, "text": "A narrow result."} for k in pre.FIELDS}
    return dict(model=pre.PRIMARY_MODEL, choices=[dict(finish_reason="stop",
                message=dict(content=json.dumps(result)))],
                usage=dict(prompt_tokens=1000, completion_tokens=160, total_tokens=1160))


class PreliminaryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "p.sqlite3"
        self.source = manuscript()
        self.auth = patch.dict(os.environ, {"GEMINI_API_KEY": "fixture"})
        self.auth.start()
        self.addCleanup(self.auth.stop)
        self.day = patch.object(daily_budget, "utc_day", return_value=DAY)
        self.day.start()
        self.addCleanup(self.day.stop)

    def test_strict_separate_contract(self):
        a = pre.request(self.source)
        self.assertEqual(a, pre.request(json.loads(json.dumps(self.source))))
        notes = pre.parse(self.source, response(self.source))
        self.assertNotIn("decision", notes)
        self.assertNotIn("promotion", notes)
        self.assertTrue(notes["evidence"][0]["quote"])
        for bad in (dict(decision="pass"), dict(contribution={"block": "fake", "text": "Claim"})):
            reply = response(self.source)
            message = reply["choices"][0]["message"]
            message["content"] = json.dumps({**json.loads(message["content"]), **bad})
            with self.assertRaises((ValueError, pilot.jsonschema.ValidationError)):
                pre.parse(self.source, reply)

    def test_wrong_version_partial_source_and_directed_text(self):
        for k, val in (("revision", "2612.11111v2"), ("policy", "old"), ("revision", "2612.22222v1")):
            with self.assertRaises(ValueError):
                pre.request(dict(self.source, **{k: val}))
        for key, value in (("extraction_complete", False), ("omitted_body_characters", 1),
                           ("extraction_truncated", True), ("status", "gap"), ("selected_pages", [])):
            with self.assertRaises(ValueError):
                pre.request(dict(self.source, coverage={**self.source["coverage"], key: value}))
        with patch.object(pre, "reviewer_directed_text", return_value=["match"]), self.assertRaises(ValueError):
            pre.request(self.source)

    def test_no_promotion_no_duplicate_and_no_overwrite(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("CREATE TABLE paper_quality_assessments(original TEXT)")
            db.execute("INSERT INTO paper_quality_assessments VALUES('original')")
            db.execute("CREATE TABLE operational_receipt_gaps(aliases TEXT)")
            db.execute("""INSERT INTO operational_receipt_gaps VALUES('["protected"]')""")
        owner = pilot.stage(self.path, [self.source])
        self.assertEqual(1, daily_budget.attempts_used(self.path, DAY))
        with patch.object(pilot, "_send", return_value=response(self.source)) as send:
            self.assertEqual(1, pilot.run(self.path, owner))
            with self.assertRaises(ValueError):
                pilot.run(self.path, owner)
            self.assertEqual(1, send.call_count)
        self.assertEqual(1, daily_budget.attempts_used(self.path, DAY))
        with pilot.readonly(self.path) as db:
            self.assertEqual([("original",)], db.execute("SELECT * FROM paper_quality_assessments").fetchall())
            self.assertEqual(("complete",), db.execute("SELECT status FROM discovery_notes_v1").fetchone())
            self.assertEqual((None, 0), db.execute("SELECT owner,spent FROM operational_daily_budget").fetchone())
        self.assertEqual({"protected"}, daily_budget.missing_receipt_aliases(self.path))
        with self.assertRaises(sqlite3.IntegrityError):
            pilot.stage(self.path, [self.source])

    def test_stop_after_unknown_cost_keep_maximum(self):
        owner = pilot.stage(self.path, [self.source, manuscript("2612.11112")])
        with patch.object(pilot, "_send", side_effect=TimeoutError) as send:
            self.assertEqual(0, pilot.run(self.path, owner))
            self.assertEqual(1, send.call_count)
        with pilot.readonly(self.path) as db:
            rows = db.execute("SELECT basis,debit,maximum FROM operational_provider_calls").fetchall()
            self.assertEqual("reserved", rows[0][0])
            self.assertEqual(rows[0][1], rows[0][2])
            self.assertGreater(rows[0][1], 0)
            self.assertEqual(("unsent", 0), rows[1][:2])
        self.assertEqual(1, daily_budget.attempts_used(self.path, DAY))

    def test_attempt_and_google_ceiling(self):
        owner = daily_budget.reserve_day(self.path, DAY)
        daily_budget.start_day(self.path, DAY, owner)
        pilot.ProviderLedger(self.path, DAY, owner)
        daily_budget.settle_day(self.path, DAY, owner, 0, 0, DAY, attempts=299)
        with self.assertRaises(CostCeilingExceeded):
            pilot.stage(self.path, [self.source, manuscript("2612.11112")])
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertEqual(0, db.execute("SELECT count(*) FROM operational_provider_calls").fetchone()[0])
            db.execute("UPDATE operational_daily_budget SET owner=NULL")
            db.execute("""INSERT INTO operational_provider_calls VALUES(
             'old','owner',?,'google','original',?,0,0,?,?,'estimated')""",
             (str(DAY), 10*USD, str(DAY), 10*USD))
        with self.assertRaises(CostCeilingExceeded):
            pilot.stage(self.path, [self.source])

    def test_last_slot_of_recovery_floor_is_checked_inside_staging_transaction(self):
        owner = daily_budget.reserve_day(self.path, DAY)
        daily_budget.start_day(self.path, DAY, owner)
        pilot.ProviderLedger(self.path, DAY, owner)
        daily_budget.settle_day(self.path, DAY, owner, 0, 0, DAY, attempts=291)
        with self.assertRaises(CostCeilingExceeded):
            pilot.stage(self.path, [self.source, manuscript("2612.11112")])
        with pilot.readonly(self.path) as db:
            self.assertEqual((None, 291), db.execute("SELECT owner,attempts FROM operational_daily_budget").fetchone())
            self.assertFalse(db.execute("SELECT 1 FROM operational_provider_calls").fetchone())

    def test_refusal_and_unpriced_model(self):
        owner = pilot.stage(self.path, [self.source])
        bad = response(self.source)
        bad["choices"][0]["finish_reason"] = "length"
        with patch.object(pilot, "_send", return_value=bad):
            self.assertEqual(0, pilot.run(self.path, owner))
        with pilot.readonly(self.path) as db:
            self.assertEqual(("invalid", None), db.execute("SELECT status,response FROM discovery_notes_v1").fetchone())
        owner = pilot.stage(self.path, [manuscript("2612.11112")])
        with patch.object(pilot, "_send", return_value={"model": "other"}), self.assertRaises(CostCeilingExceeded):
            pilot.run(self.path, owner)
        with pilot.readonly(self.path) as db:
            self.assertEqual(("disputed",), db.execute("SELECT basis FROM operational_provider_calls WHERE owner=?",
                                                       (owner,)).fetchone())

    def test_checkpoint_mutation_fails_before_network(self):
        owner = pilot.stage(self.path, [self.source])
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_provider_calls SET maximum=1")
        with patch.object(pilot, "_send") as send, self.assertRaises(ValueError):
            pilot.run(self.path, owner)
        send.assert_not_called()

    def test_day_rollover_blocks_new_request(self):
        owner = pilot.stage(self.path, [self.source])
        with patch.object(daily_budget, "utc_day", return_value=DAY+timedelta(days=1)), patch.object(pilot, "_send") as send:
            self.assertEqual(0, pilot.run(self.path, owner))
            send.assert_not_called()
        self.assertEqual(0, daily_budget.attempts_used(self.path, DAY))
        new = pilot.stage(self.path, [self.source])
        self.assertNotEqual(owner, new)
        with pilot.readonly(self.path) as db:
            self.assertEqual(2, db.execute("SELECT count(*) FROM discovery_notes_v1").fetchone()[0])

    def test_malformed_priced_message_settles_without_locking_day(self):
        owner = pilot.stage(self.path, [self.source])
        malformed = response(self.source)
        malformed["choices"][0]["message"] = None
        with patch.object(pilot, "_send", return_value=malformed):
            self.assertEqual(0, pilot.run(self.path, owner))
        self.assertEqual(1, daily_budget.attempts_used(self.path, DAY))
        with pilot.readonly(self.path) as db:
            self.assertEqual((None,), db.execute("SELECT owner FROM operational_daily_budget").fetchone())

    def test_feature_flag_and_manifest(self):
        with patch.dict(os.environ, {pre.FLAG: ""}), self.assertRaises(ValueError):
            pilot.main()
        with patch.object(pre, "SPLIT_HASH", "changed"), self.assertRaises(ValueError):
            pre.protected()
        self.assertGreaterEqual(len(pre.protected()), 131)

    def test_alias_chain_holds_prior_assessments_and_suppressions(self):
        root = self.path.parent
        for path in pilot.STATE_PATHS:
            p = root / path
            p.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(p)) as db, db:
                db.execute("""CREATE TABLE papers(canonical_key,title,doi,arxiv_id,openalex_id,
                               semantic_scholar_id,url)""")
                db.execute("CREATE TABLE paper_quality_assessments(canonical_id)")
                db.execute("CREATE TABLE quality_suppressions(canonical_key,active)")
                if path == pilot.STATE_PATHS[0]:
                    db.execute("INSERT INTO papers VALUES('x','',NULL,'2612.12345',NULL,NULL,NULL)")
                    db.execute("INSERT INTO papers VALUES('y','',NULL,'2612.12346',NULL,NULL,NULL)")
                    db.execute("INSERT INTO papers VALUES('z','',NULL,'2612.12347',NULL,NULL,NULL)")
                else:
                    db.execute("INSERT INTO quality_suppressions VALUES('arxiv:2612.12345',1)")
                    db.execute("INSERT INTO paper_quality_assessments VALUES('arxiv:2612.12346')")
        with patch.object(pilot, 'protected', return_value={'arxiv:2612.12347'}):
            index, blocked, seen = pilot.exclusion_index(root)
            self.assertIn(index['canonical:x'], blocked)
            self.assertIn(index['canonical:y'], seen)
            self.assertIn(index['canonical:z'], blocked)
