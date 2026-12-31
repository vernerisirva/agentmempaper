"""Synthetic, no state credentials, isolated working files and no external services."""

from contextlib import closing
from datetime import datetime, date, timedelta, UTC
import json
import os
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from paper_scout import private_shadow, queue_aggregate as agg, queue_trace as trace
from paper_scout import daily_budget as budget, daily_run, queue_schema as wire
from paper_scout.queue_report import Checkpoint
from test_queue_comparison import NORMAL, row

FIRST = date(2026, 12, 31)
CANARY = "never-output-value"


def at(d, n):
    return datetime.fromisoformat(f"{d}T06:{n:02}:00+00:00")


class Day(unittest.TestCase):
    def setUp(self):
        self.home = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.path = self.home / "fixture.db"
        self.enterContext(
            patch.dict(
                os.environ,
                dict(
                    NORMAL,
                    GITHUB_ACTIONS="true",
                    GITHUB_REPOSITORY="vernerisirva/agentmempaper",
                    GITHUB_REF="refs/heads/main",
                    GITHUB_EVENT_NAME="workflow_dispatch",
                    PAPER_SCOUT_TRIGGER="clock",
                ),
                clear=True,
            )
        )
        self.enterContext(patch.object(private_shadow, "safe_pool", side_effect=lambda p, _: p))
        with closing(sqlite3.connect(self.path)) as db:
            db.executescript(
                """CREATE TABLE operational_daily_budget(day TEXT PRIMARY KEY, attempts INTEGER DEFAULT 0,
               spent REAL DEFAULT 0, owner TEXT,started INTEGER DEFAULT 0,candidates TEXT);
               CREATE TABLE operational_provider_days(day TEXT PRIMARY KEY,scout_router REAL);
               CREATE TABLE operational_provider_calls(reference,day,owner,provider,benchmark,basis,ended,debit);"""
            )

    def build(self, d=FIRST, *, bad_ref=False, bad_version=False, refused=False, carried=False):
        run = str(111 + (d - FIRST).days)
        os.environ["GITHUB_RUN_ID"] = run
        daily_run.claim(self.path, now=at(d, 1), trigger="clock", run_id=run, attempt="1")
        pool = [row(i, queue="backlog" if i % 3 == 0 else "recent", core=i == 1) for i in range(120)]
        points = {f"work{i}": (i % 101 if i else 98, CANARY, 10) for i in range(115)}
        candidates = [v[1] for v in pool]
        with patch.object(trace, "profile", return_value=trace.profile()), patch.object(
            private_shadow.q, "scores", return_value=points
        ):
            private_shadow.observe(self.path, at(d, 2), pool, candidates, 300)
        if refused:
            trace.claim(self.path, d, None)
            return
        owner = budget.reserve_day(self.path, d, sorted({k for c in candidates for k in c.identities}))
        with patch.object(trace, "datetime") as clock:
            clock.now.return_value = at(d, 3)
            trace.claim(self.path, d, owner)
        prior = budget.start_day(self.path, d, owner)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO operational_provider_days VALUES(?,0)", (str(d),))
            if not carried:
                db.execute(
                    "INSERT INTO operational_provider_calls VALUES(?,?,?,'google',0,'estimated',?,5000000)",
                    (CANARY, str(d), owner, str(d)),
                )
        metrics = SimpleNamespace(
            gemini_calls=int(not carried),
            deepseek_calls=1,
            unknown_cost_calls=0,
            unattributed_calls=0,
            papers_attempted=1,
        )
        if bad_version:
            pool[0] = (pool[0][0], pool[0][1], ("different",))
        trace.begin(metrics, pool)
        execution = dict(
            outcome="success",
            calls=[
                dict(kind="primary", provider="google", budget_reference="bad" if bad_ref else CANARY),
                dict(kind="adjudicator", provider="openrouter", usage={"cost_usd": 0.01}),
            ],
        )
        if carried:
            execution["resumption"] = {"prior_calls": 1}
        trace.event(
            metrics,
            candidates[0],
            SimpleNamespace(execution=execution, quality_status="pass"),
            1 if carried else 2,
        )
        trace.event(
            metrics, candidates[1], SimpleNamespace(execution={"outcome": "manuscript_unavailable"}), 0
        )
        budget.settle_day(self.path, d, owner, prior, 0.01, d, attempts=1)
        with patch.object(trace, "datetime") as clock:
            clock.now.return_value = at(d, 9)
            trace.finish(
                self.path,
                d,
                owner,
                metrics,
                SimpleNamespace(total_assessed=1, openrouter_calls=1, openrouter_spend_usd=0.01),
            )
        daily_run.complete(self.path, now=at(d, 11), day=str(d), run_id=run)
        report = dict(
            origin=dict(purpose="science", event="clock", run_id=run, attempt="1"),
            started_at=at(d, 4).isoformat(),
            completed_at=at(d, 10).isoformat(),
            assessment=dict(
                papers_walked=2,
                skipped_before_model=1,
                papers_attempted=1,
                papers_successfully_assessed=1,
                promoted=1,
                technical_failures=1,
                retries_exhausted=0,
                retry_eligible_failures=1,
            ),
            adjudication=dict(
                adjudications_deferred=0,
                adjudications_resumed=int(carried),
                adjudication_resumption_attempts=int(carried),
            ),
            provider_ledger=dict(
                providers=dict(google=dict(run_usd=0 if carried else 0.005), openrouter=dict(run_usd=0.01))
            ),
            budget=dict(reservation_day_utc=str(d), papers_assessed_total=1),
            cost=dict(
                unknown_cost_calls=0, unattributed_calls=0, gemini_calls=int(not carried), deepseek_calls=1
            ),
        )
        (self.home / f"operational-metrics-{d}-{run}-1.json").write_text(json.dumps(report))

    def verify(self, days=1):
        cp = Checkpoint(
            175,
            at(FIRST + timedelta(days=days), 14).isoformat(),
            True,
            str(FIRST + timedelta(days=days - 1)),
        )
        original = self.path.read_bytes()
        rows = agg.generate(self.path, cp, self.home)
        self.assertEqual(self.path.read_bytes(), original)
        wire.validate(rows, FIRST + timedelta(days=days), 175)
        text = json.dumps(rows)
        for word in (CANARY, "work1", "title:same", '"binding":', "never record this title", "GITHUB"):
            self.assertNotIn(word, text)
        return rows

    def test_free_budget_stop_and_reused_receipt(self):
        m = SimpleNamespace()
        pool = [row(1), row(2)]
        trace.begin(m, pool)
        trace.event(m, pool[0][1], None, 0, reused=True)
        trace.event(
            m,
            pool[1][1],
            SimpleNamespace(execution=dict(outcome="not_assessed", budget_stop="synthetic")),
            0,
        )
        self.assertEqual((m._queue_google, m._queue_router), ([], []))
        events = m._queue_events
        self.assertTrue(events[1]["technical"])  # raw public tally
        items = {e["ref"]: [4] for e in events}
        data = agg.stages(items, events, set(items))["95"]
        self.assertEqual(
            [data[k] for k in ("technical", "cooldown", "paid", "reused", "budget_only")], [0, 0, 0, 1, 1]
        )

    def test_deadline_is_measured_at_return(self):
        m = SimpleNamespace(started_at=at(FIRST, 1).isoformat())
        pool = [row(1, core=True)]
        trace.begin(m, pool)
        from dataclasses import replace

        candidate = replace(pool[0][1], core_wait_seconds=86395)
        with patch.object(trace, "datetime") as clock:
            clock.now.return_value = at(FIRST, 2)
            clock.fromisoformat.side_effect = datetime.fromisoformat
            trace.event(
                m, candidate, SimpleNamespace(execution={"outcome": "success"}, quality_status="pass"), 1
            )
        self.assertEqual(m._queue_events[0]["deadline"], "next24")

    def test_collector_through_aggregate(self):
        self.build()
        self.build(FIRST + timedelta(days=1), carried=True)
        a, b, c = self.verify(2)
        self.assertTrue(a["valid"], a.get("status"))
        self.assertTrue(b["valid"], b.get("status"))
        self.assertEqual(a["stock"]["95"]["stock"], 7)
        self.assertEqual(a["stages"]["95"]["completed"], 1)
        self.assertEqual(b["stages"]["95"]["resumed"], 1)
        self.assertEqual(b["movement"]["95"]["net"], 0)
        self.assertEqual(a["equivalent"]["actual"]["n"], 1)
        self.assertEqual(c["owner"], "missing_row")
        self.assertFalse(c["valid"])

    def test_legacy_observation_without_claim(self):
        self.build()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("DROP TABLE queue_trace_v1")
        r = self.verify()[0]
        self.assertEqual(r["collection"], "matched")
        self.assertEqual(r["execution"], "matched")
        self.assertEqual(r["settlement"], "unknown")
        self.assertFalse(r["valid"])

    def test_swapped_reference(self):
        self.build(bad_ref=True)
        r = self.verify()[0]
        self.assertFalse(r["valid"])
        self.assertEqual(r["reservation_evidence"], "unresolved")

    def test_revised_version_excludes_event(self):
        self.build(bad_version=True)
        r = self.verify()[0]
        self.assertEqual(r["reservation_evidence"], "mismatch")
        self.assertNotIn("stages", r)
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(
                db.execute("SELECT COUNT(*) FROM queue_trace_v1 WHERE stage='settled'").fetchone()[0], 0
            )

    def test_refused_without_metrics(self):
        self.build(refused=True)
        self.assertEqual(self.verify()[0]["reservation_evidence"], "refused")

    def test_sidecar(self):
        self.build()
        Path(str(self.path) + "-wal").touch()
        with self.assertRaises(ValueError):
            self.verify()

    def test_output_rejection(self):
        self.build()
        rows = self.verify()
        rows[0]["stages"]["85"]["leak"] = CANARY
        with self.assertRaises(ValueError):
            wire.validate(rows, FIRST + timedelta(days=1), 175)

    def test_arrival_and_reclassification(self):
        empty = [-1, 2, 0, 0, 0, 0, "", ["v"], "a"]
        high = [4, *empty[1:]]
        old = {"a": empty, "d": high, "e": high, "f": high}
        new = {"a": high, "b": high, "c": high, "f": empty}
        t = agg.movement(old, new, {"b": "ordinary", "c": "recovery"}, [dict(ref="d", completed=True)])[
            "90"
        ]
        self.assertEqual(
            [
                t[k]
                for k in (
                    "late_score",
                    "ordinary",
                    "recovery",
                    "completed_exit",
                    "other_exit",
                    "score_lost",
                    "net",
                )
            ],
            [1, 1, 1, 1, 1, 1, 0],
        )

    def test_scoring_change_suppresses_growth_and_invalid_details_fail_closed(self):
        self.build()
        self.build(FIRST + timedelta(days=1))
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "UPDATE queue_trace_v1 SET payload=json_set(payload,'$.profile',?) WHERE day=? AND stage='frame'",
                ("d" * 64, str(FIRST)),
            )
        _, r, _ = self.verify(2)
        self.assertEqual(r["interval"], "profile_change")
        self.assertNotIn("movement", r)
        self.assertTrue(r["valid"])

    def test_cannot_certify_missing_details_or_future_dates(self):
        self.build()
        batch = self.verify()
        for key in ("deadlines", "stock", "equivalent", "stages"):
            changed = dict(batch[0])
            del changed[key]
            with self.assertRaises((ValueError, KeyError)):
                wire.validate([changed, batch[1]], FIRST + timedelta(days=1), 175)
        self.assertFalse(trace.enabled(date(2027, 2, 3)))

    def test_whole_reporting_window_fits_and_remains_consistent(self):
        for i in range(33):
            self.build(FIRST + timedelta(days=i))
        rows = self.verify(33)
        self.assertTrue(all(r["valid"] for r in rows))
        self.assertEqual(len(rows), 33)
        self.assertLess(len(json.dumps(rows).encode()), wire.MAX_SIZE - 5000)
