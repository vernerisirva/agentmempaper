from datetime import date
import importlib.util
import json
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from paper_scout import daily_budget
from paper_scout.feed import assessment_status
from paper_scout.operational_run import select_operational_candidates
from paper_scout.runtime_snapshot import STATE_PATHS


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("recovery", ROOT / ".github/scripts/reconcile_49053480136.py")
recovery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recovery)


class InterruptedCheckpoint(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.ledger = self.root / STATE_PATHS[0]
        source = self.root / STATE_PATHS[1]
        source.parent.mkdir(parents=True)
        db = sqlite3.connect(source)
        db.executescript("CREATE TABLE papers(canonical_key TEXT);"
                         "CREATE TABLE paper_quality_assessments(canonical_id TEXT);")
        db.execute("INSERT INTO papers VALUES (?)", (recovery.KEY,))
        db.commit()
        db.close()
        self.aliases = {recovery.KEY, "canonical:" + recovery.KEY}
        self.day = date.fromisoformat(recovery.DAY)
        self.owner = daily_budget.reserve_day(self.ledger, self.day, self.aliases | {"other"})
        db = sqlite3.connect(self.ledger)
        db.execute("UPDATE operational_daily_budget SET spent=2.611539580416, attempts=120")
        db.commit()
        db.close()
        self.restore = {"generation": 13, "manifest": {"source": {
            "repository": "vernerisirva/agentmempaper", "run_id": recovery.RUN, "run_attempt": "1"}}}

    def test_records_the_interrupted_charge_once_and_keeps_the_owner(self):
        for _ in range(2):
            recovery.reconcile(self.restore, self.root)
        db = sqlite3.connect(self.ledger)
        self.addCleanup(db.close)
        attempts, spent, owner, started, raw = db.execute(
            "SELECT attempts,spent,owner,started,candidates FROM operational_daily_budget").fetchone()
        self.assertEqual((attempts, owner, started, set(json.loads(raw))),
                         (121, self.owner, 0, self.aliases | {"other"}))
        self.assertAlmostEqual(spent, 2.628467625416, places=12)
        self.assertIsNone(daily_budget.reserve_day(self.ledger, date(2026, 12, 14)))
        self.assertIsNotNone(daily_budget.reserve_day(self.ledger, date(2026, 12, 15)))
        self.assertEqual(daily_budget.missing_receipt_aliases(self.ledger), self.aliases)
        self.assertEqual(assessment_status({}, [{"retry": "missing_paid_receipt"}])[0], "held")

    def test_wrong_checkpoint_or_prior_counters_do_not_change_anything(self):
        recovery.reconcile(dict(self.restore, generation=14), self.root)
        self.restore["manifest"]["source"]["run_id"] = "other"
        with self.assertRaises(ValueError):
            recovery.reconcile(self.restore, self.root)
        self.restore["manifest"]["source"]["run_id"] = recovery.RUN
        daily_budget.start_day(self.ledger, self.day, self.owner)
        with self.assertRaises(ValueError):
            recovery.reconcile(self.restore, self.root)
        self.assertEqual(daily_budget.attempts_used(self.ledger, self.day), 120)
        self.assertFalse(daily_budget.missing_receipt_aliases(self.ledger))

    def test_expiry_does_not_duplicate_paid_inference_under_an_alias(self):
        recovery.reconcile(self.restore, self.root)
        from datetime import UTC, datetime
        now = datetime(2026, 12, 15, tzinfo=UTC)
        configs = {"agent_memory": SimpleNamespace(sqlite_path=self.ledger)}
        papers = [SimpleNamespace(canonical_id=k, title=k, decision="relevant", score=80,
                                  first_seen_at="2026-12-13", arxiv_id=aid, doi=None, url=None,
                                  semantic_scholar_id=None, openalex_id=None)
                  for k, aid in (("other-key", "2611.39546"), ("other", None))]
        publication = {}
        with patch("paper_scout.operational_run.ranked_candidates", return_value=(papers, None)), \
                patch("paper_scout.operational_run._stored_assessments", return_value={}):
            selected, _ = select_operational_candidates(configs, now.isoformat(), now=now, publication=publication)
        self.assertEqual([row.canonical_id for row in selected], ["other"])
        self.assertEqual(publication["agent_memory", "other-key"]["retry"], "missing_paid_receipt")
