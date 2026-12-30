"""Synthetic SQLite databases and fake compatibility replies only."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import datetime, UTC, timedelta
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from uuid import uuid4

from paper_scout import daily_budget as daily, interest, interest_budget as ib, interest_run as run
from paper_scout import provider_budget as pb, gemini_observation as obs, runtime_snapshot as snapshot
from paper_scout.operational_preflight import RunBudget, active_run_budget

NOW = datetime(2027, 1, 9, 8, tzinfo=UTC)
DAY = NOW.date()
BODY = interest.payload("score", "private manuscript sentinel")


def reply():
    return dict(model=ib.MODEL, modelVersion=ib.MODEL + "-002", service_tier="flex",
                id="private-response", usage=dict(prompt_tokens=3000, completion_tokens=600,
                total_tokens=3600, cost=.009, prompt_tokens_details=dict(cached_tokens=50),
                completion_tokens_details=dict(reasoning_tokens=100)),
                choices=[dict(message=dict(role="assistant", content="private-response"), finish_reason="stop")])


class Observation(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.path = self.root / run.STATE_PATHS[0]
        self.path.parent.mkdir(parents=True)
        self.moment = NOW
        self.enterContext(patch.object(daily, "utc_day", lambda: self.moment.date()))
        self.enterContext(patch.object(ib, "now", lambda: self.moment))
        self.enterContext(patch.object(obs.time, "time_ns", lambda: int(self.moment.timestamp()) * 10**9))
        self.owner = daily.reserve_day(self.path, DAY, needs_router=False)
        daily.start_day(self.path, DAY, self.owner)
        self.ledger = pb.ProviderLedger(self.path, DAY, self.owner)
        run.prepare(self.path)
        self.assertIs(obs.ENABLED, False)
        self.enterContext(patch.object(obs, "ENABLED", True))

    def sql(self, stmt, *args):
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute(stmt, args).fetchall()

    def coverage(self):
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("BEGIN")
            return obs.coverage(db, DAY)

    def start(self):
        ref = uuid4().hex
        self.ledger.reserve(ref, "google", BODY)
        sample = obs.begin(self.ledger, ref, "science", "standard")
        self.assertIsNotNone(sample)
        return sample, ref

    def send(self, transport=None, lane="historical", tier=ib.FLEX):
        client = run.Client(self.path, ib.open_run(self.path),
                            transport or (lambda _: json.dumps(reply()).encode()), 0, tier=tier)
        client.score_lane = lane
        value = client.call("score", BODY, ["private-paper"], keep=11)
        return value, client

    def test_default_off_no_schema(self):
        with patch.object(obs, "ENABLED", False):
            value, _ = self.send()
        self.assertTrue(value)
        self.assertFalse(self.sql("SELECT * FROM sqlite_master WHERE name=?", obs.TABLE))
        self.assertEqual(self.coverage()["gaps"], 1)

    def test_flex_private_projection_and_authoritative_debit(self):
        value, client = self.send()
        ref, _ = value
        rows = self.sql("SELECT ticket,lane,maximum,debit,basis,metadata FROM gemini_observations_v1")
        (key, lane, maximum, debit, basis, meta), = rows
        self.assertEqual((key, lane, debit, basis), (obs.ticket(ref), "historical", 4500000, "estimated"))
        self.assertEqual([(maximum, debit, basis)], self.sql(
            "SELECT maximum,debit,basis FROM operational_provider_calls WHERE reference=?", ref))
        data = json.loads(meta)
        self.assertEqual((data["prior"], data["left"], data["hold"], data["keep"]), (0, ib.FEED, ib.FEED, 11))
        self.assertEqual(data["protected"], ib.SCIENCE + ib.RECOVERY)
        self.assertEqual([data[k] for k in ("prompt", "completion", "total", "cached", "reasoning",
                         "version", "requested", "served", "reported_nano")],
                         [3000, 600, 3600, 50, 100, ib.MODEL + "-002", "flex", "flex", 9000000])
        for private in ("private", client.owner, ref, self.owner, "manuscript"):
            self.assertNotIn(private, str(rows))
        self.assertEqual(self.coverage()["gaps"], 0)
        with run.connect(self.path) as db:
            self.assertEqual(obs.coverage(db, DAY), self.coverage())

    def test_failure_retry_keeps_first_hold_and_tier_unknown(self):
        wires = []
        def transport(wire):
            wires.append(wire)
            if len(wires) == 1:
                raise TimeoutError("private")
            data = reply()
            del data["service_tier"]
            return json.dumps([data])
        self.assertTrue(self.send(transport, lane="recovered")[0])
        self.assertEqual([json.loads(w).get("service_tier") for w in wires], ["flex", None])
        rows = self.sql("SELECT basis,maximum,debit,metadata FROM gemini_observations_v1 ORDER BY basis")
        (basis, _, debit, last), (held, maximum, paid, first) = rows
        self.assertEqual((basis, held, debit, paid), ("estimated", "reserved", 9000000, maximum))
        self.assertEqual(json.loads(last)["left"], ib.FEED - maximum)
        self.assertEqual([json.loads(row)["requested"] for row in (first, last)], ["flex", "standard"])
        for blob in (first, last):
            self.assertEqual(json.loads(blob)["served"], "unknown")
        self.assertEqual(self.coverage()["uncertain_maximum_nano"], maximum)

    def test_malformed_envelopes_and_sensitive_strings(self):
        for bad in (b"\x80", "x" * (2**20+1), "NaN", "[{},{}]", '{"usage":1,"usage":2}'):
            self.assertEqual(obs.extract(bad)["envelope"], "invalid")
        self.assertEqual(obs.extract(None)["money"], "missing")
        data = reply()
        data.update(model="private", service_tier=["private"], modelVersion="private")
        data["usage"].update(cost=True, prompt_tokens=True)
        clean = obs.extract(json.dumps(data))
        self.assertNotIn("private", str(clean))
        self.assertEqual((clean["counters"], clean["money"]), ("missing", "invalid"))
        data = reply()
        data["usage"]["prompt_tokens_details"]["cached_tokens"] = 3001
        self.assertEqual(obs.extract(json.dumps(data))["counters"], "inconsistent")

    def test_lost_write_lock_and_bad_schema_leave_ledger_untouched(self):
        sample, ref = self.start()
        self.ledger.settle(ref, {})
        original = self.sql("SELECT * FROM operational_provider_calls")
        with closing(sqlite3.connect(self.path)) as locked:
            locked.execute("BEGIN IMMEDIATE")
            obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.coverage()["gaps"], 1)
        self.sql("CREATE TABLE gemini_observations_v1 (day TEXT)")
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(original, self.sql("SELECT * FROM operational_provider_calls"))

        self.assertEqual(self.coverage(), {"unavailable": True})

    def test_unsent_expired_and_disputed(self):
        sample, ref = self.start()
        self.ledger.settle(ref, {}, unsent=True)
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.coverage()["unmatched"], 0)
        sample, ref = self.start()
        self.ledger.settle(ref, {})
        self.moment += timedelta(days=obs.RETENTION_DAYS)
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.coverage()["gaps"], 1)
        self.moment = NOW
        def wrong(_):
            return json.dumps(reply() | {"model": "private-model"})
        result, client = self.send(wrong)
        self.assertIsNone(result)
        self.assertEqual(client.stopped, "unexpected_billing_model")
        self.assertEqual(self.sql("SELECT basis FROM gemini_observations_v1"), [("disputed",)])

    def test_trigger_cannot_modify_ledger(self):
        sample, ref = self.start()
        self.ledger.settle(ref, {})
        self.sql(obs.SCHEMA)
        self.sql("""CREATE TRIGGER damage BEFORE INSERT ON gemini_observations_v1
                    BEGIN DELETE FROM operational_provider_calls; END""")
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.coverage()["gaps"], 1)
        self.assertEqual(len(self.sql("SELECT * FROM operational_provider_calls")), 1)

    def test_pending_crash_concurrency_and_retention(self):
        sample, ref = self.start()
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.coverage()["uncertain_maximum_nano"], sample.maximum)
        self.ledger.settle(ref, {})
        self.sql(obs.SCHEMA)
        self.sql("INSERT INTO gemini_observations_v1 VALUES('old','2025-01-01','score',0,0,1,1,'reserved','{}')")
        def write(_):
            obs.finish(sample, self.ledger, ref, None, False)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(write, range(16)))
        write(0)
        self.assertEqual(self.sql("SELECT ticket FROM gemini_observations_v1"), [(obs.ticket(ref),)])
        self.assertEqual(self.coverage()["gaps"], 0)
        self.sql("UPDATE gemini_observations_v1 SET maximum=1")
        self.assertEqual(self.coverage()["conflicts"], 1)

    def test_day_guard_and_reserve_timing(self):
        first, a = self.start()
        second, b = self.start()
        self.assertEqual(second.fields["prior"], first.maximum)
        self.assertIsNone(obs.begin(self.ledger, a, "science", "standard"))
        self.assertIsNone(obs.begin(self.ledger, b, "secret", "standard"))
        self.moment += timedelta(days=1)
        self.assertIsNone(obs.begin(self.ledger, b, "science", "standard"))
        self.ledger.settle(a, {})
        obs.finish(first, self.ledger, a, None, False)
        self.assertEqual(self.coverage()["gaps"], 1)

    def test_missing_unique_ticket_and_immutable_fields(self):
        sample, ref = self.start()
        with self.assertRaises(TypeError):
            sample.fields["text"] = "private"
        self.sql(obs.SCHEMA.replace(" PRIMARY KEY", "").replace(" WITHOUT ROWID", ""))
        self.ledger.settle(ref, {})
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.sql("SELECT * FROM gemini_observations_v1"), [])
        self.assertEqual(self.coverage(), {"unavailable": True})

    def test_previous_dispute_makes_projection_unavailable(self):
        _, ref = self.start()
        self.sql("""INSERT INTO operational_provider_calls VALUES(
                    'prior','other','2027-01-08','openai','other',1,1,0,'2027-01-08',1,'disputed')""")
        self.assertIsNone(obs.begin(self.ledger, ref, "science", "standard"))

    def test_gate_payloads_and_decisions_unchanged(self):
        import test_promotion_gate as fixture
        test = fixture.PromotionTests()
        def execute(workload):
            token = active_run_budget.set(RunBudget(ledger=self.ledger))
            try:
                with patch.dict(fixture.ENV, PAPER_SCOUT_WORKLOAD=workload):
                    return test.run_gate()
            finally:
                active_run_budget.reset(token)
        expected, before = execute("experiment")
        self.assertEqual(self.coverage()["gaps"], 1)
        actual, after = execute("science")
        self.assertEqual(before.payloads, after.payloads)
        self.assertEqual(actual.execution["outcome"], expected.execution["outcome"])
        self.assertEqual(self.sql("SELECT lane FROM gemini_observations_v1"), [("science",)])
        self.assertEqual(self.coverage()["gaps"], 1)

    def test_restore_synthetic_databases(self):
        self.send()
        for name in snapshot.STATE_PATHS:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as db, db:
                for table in ("papers", "runs", "notifications"):
                    db.execute(f"CREATE TABLE IF NOT EXISTS {table} (id INTEGER)")
        archive = self.root / "synthetic.zip"
        snapshot.pack_snapshot(archive, self.root, source={"run_id": "synthetic"})
        target = self.root / "restored"
        snapshot.restore_snapshot(archive, target)
        with closing(sqlite3.connect(target / run.STATE_PATHS[0])) as db:
            db.execute("BEGIN")
            self.assertEqual(obs.coverage(db, DAY), self.coverage())
            self.assertEqual(db.execute("SELECT COUNT(*) FROM gemini_observations_v1").fetchone()[0], 1)
