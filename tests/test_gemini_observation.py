"""Synthetic SQLite databases and fake compatibility replies only."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import datetime, UTC, timedelta
import json
from math import ceil
import os
import runpy
from statistics import median
from time import perf_counter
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


class ShippingPolicy(unittest.TestCase):
    def test_passive_observer_ships_enabled(self):
        self.assertIs(obs.ENABLED, True)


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
        # One request remains pending. The other settled after the UTC boundary.
        # Neither may get a late sample, and the actual debit remains recorded.
        with patch.object(obs, "_connect") as observer_io:
            obs.finish(first, self.ledger, a, None, False)
            observer_io.assert_not_called()
        self.assertEqual(self.coverage()["gaps"], 2)
        self.assertEqual(self.sql("SELECT debit,maximum FROM operational_provider_calls WHERE reference=?", a),
                         [(first.maximum, first.maximum)])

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
        self.assertEqual(self.sql("PRAGMA journal_mode=WAL"), [("wal",)])
        self.send()
        for name in snapshot.STATE_PATHS:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as db, db:
                for table in ("papers", "runs", "notifications"):
                    db.execute(f"CREATE TABLE IF NOT EXISTS {table} (id INTEGER)")
        script = Path(__file__).resolve().parents[1] / ".github/scripts/prepare_paper_scout_state.py"
        with patch("builtins.print"):
            runpy.run_path(str(script))["prepare_database"](self.path)
        self.assertEqual(self.sql("PRAGMA journal_mode"), [("delete",)])
        archive = self.root / "synthetic.zip"
        snapshot.pack_snapshot(archive, self.root, source={"run_id": "synthetic"})
        target = self.root / "restored"
        snapshot.restore_snapshot(archive, target)
        with closing(sqlite3.connect(target / run.STATE_PATHS[0])) as db:
            db.execute("BEGIN")
            self.assertEqual(obs.coverage(db, DAY), self.coverage())
            self.assertEqual(db.execute("SELECT COUNT(*) FROM gemini_observations_v1").fetchone()[0], 1)

            for table in ("operational_provider_calls", "interest_runs_v1", obs.TABLE):
                self.assertEqual(db.execute(f"SELECT * FROM {table}").fetchall(), self.sql(f"SELECT * FROM {table}"))

    def test_retention_is_transactional_and_does_not_change_the_ledger(self):
        self.sql(obs.SCHEMA)
        for age in (41, 42, 43):
            self.sql("INSERT INTO gemini_observations_v1 VALUES(?,?,'score',0,0,1,1,'reserved','{}')",
                     str(age), str(DAY - timedelta(days=age)))
        sample, ref = self.start()
        self.ledger.settle(ref, {})
        original = self.sql("SELECT * FROM operational_provider_calls")
        with patch.object(obs, "ENABLED", False):
            obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(len(self.sql("SELECT day FROM gemini_observations_v1")), 3)
        with closing(sqlite3.connect(self.path)) as writer:
            writer.execute("BEGIN IMMEDIATE")
            obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(len(self.sql("SELECT day FROM gemini_observations_v1")), 3)
        obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.sql("SELECT day FROM gemini_observations_v1 ORDER BY day"),
                         [(str(DAY - timedelta(days=41)),), (str(DAY),)])
        self.assertEqual(self.sql("SELECT * FROM operational_provider_calls"), original)

    def test_parallel_stage_coverage_missing_fields_and_no_redispatch(self):
        calls = []
        def transport(wire):
            calls.append(wire)
            return json.dumps({"model": ib.MODEL, "choices": reply()["choices"]})
        client = run.Client(self.path, ib.open_run(self.path), transport, 0)
        def one(i):
            body = interest.payload("score", f"private-{i}")
            return client.call("score", body, [f"private-{i}"])
        with ThreadPoolExecutor(max_workers=4) as pool:
            self.assertTrue(all(list(pool.map(one, range(16)))))
        self.assertIsNone(one(0))
        self.assertEqual((len(calls), len(set(calls))), (16, 16))
        metadata = self.sql("SELECT metadata FROM gemini_observations_v1")
        self.assertEqual(len(metadata), 16)
        for (value,) in metadata:
            m = json.loads(value)
            self.assertEqual((m["money"], m["served"], m["version"], m["counters"]),
                             ("missing", "unknown", None, "missing"))
            self.assertNotIn("private", value)
        coverage = self.coverage()
        self.assertEqual((coverage["calls"], coverage["gaps"], coverage["conflicts"]), (16, 0, 0))
        maximum, = self.sql("SELECT SUM(maximum) FROM operational_provider_calls WHERE basis='reserved' "
                            "AND reference NOT LIKE 'interest-hold-%'")[0]
        self.assertEqual(coverage["uncertain_maximum_nano"], maximum)
        self.assertEqual(client.ledger.close(), maximum)

    def test_failed_monitoring_never_changes_calls_or_tier_retry(self):
        def run_pair(enabled, fail):
            wires = []
            def transport(wire):
                wires.append(wire)
                if len(wires) == 1:
                    raise TimeoutError("synthetic transport failure")
                return json.dumps(reply())
            with patch.object(obs, "ENABLED", enabled), patch.object(
                    obs, "extract", side_effect=ValueError("private") if fail else obs.extract):
                result, client = self.send(transport)
            spent = client.ledger.close()
            bills = self.sql("SELECT maximum,debit,basis FROM operational_provider_calls "
                             "WHERE owner=? AND reference NOT LIKE 'interest-hold-%' ORDER BY rowid", client.owner)
            return wires, result[1], spent, bills, client.stopped, client.failures, client.tier
        before = run_pair(False, False)
        self.assertEqual(len(before[0]), 2)
        self.assertEqual(run_pair(True, False), before)
        self.assertEqual(run_pair(True, True), before)
        self.assertEqual(self.coverage()["gaps"], 4)

    def test_observer_skips_near_cutoffs_without_vetoing_a_request(self):
        for cutoff in ("midnight", "expiry", "worker"):
            self.moment = NOW.replace(hour=23, minute=59, second=59) if cutoff == "midnight" else NOW
            owner = ib.open_run(self.path)
            sent = []
            def transport(wire):
                sent.append(wire)
                return json.dumps(reply())
            with patch.object(obs.time, "monotonic", return_value=100):
                client = run.Client(self.path, owner, transport, 0, tier=ib.FLEX,
                                    until=101 if cutoff == "worker" else None)
                if cutoff == "expiry":
                    self.moment = client.ledger.expires - timedelta(seconds=1)
                with patch.object(obs, "_connect") as observer_io:
                    self.assertTrue(client.call("score", BODY, ["synthetic"]))
                    observer_io.assert_not_called()
            self.assertEqual(len(sent), 1)
            self.assertEqual(client.ledger.close(), 4500000)
        self.assertEqual(self.coverage()["gaps"], 3)

    def test_slow_reply_yields_to_next_interest_call(self):
        clock, wires = [100.0], []

        def transport(wire):
            wires.append(wire)
            clock[0] = 199.995
            return json.dumps(reply())

        with patch.object(obs.time, "monotonic", side_effect=lambda: clock[0]), patch.object(obs, "extract") as parse:
            client = run.Client(self.path, ib.open_run(self.path), transport, 0, tier=ib.FLEX, until=200)
            client.score_lane = "historical"
            for n in range(2):
                self.assertTrue(client.call("score", interest.payload("score", f"fake-{n}"), ["fake"]))
            parse.assert_not_called()
        self.assertEqual(len(wires), 2)
        self.assertIsNone(client.stopped)
        self.assertEqual(client.ledger.close(), 9000000)
        self.assertEqual(self.coverage()["gaps"], 2)

    def test_slow_primary_yields_to_required_second_read(self):
        import test_promotion_gate as fixture
        from paper_scout import operational_preflight as op
        midnight = NOW.replace(hour=0) + timedelta(days=1)
        case = self

        class Clock(datetime):
            @classmethod
            def now(cls, *args, **kwargs):
                return case.moment

        class Slow(fixture.Models):
            def post_json(self, *args, **kwargs):
                case.moment = midnight - timedelta(milliseconds=5)
                return super().post_json(*args, **kwargs)

        def execute(enabled):
            self.moment = midnight - timedelta(seconds=10)
            token = active_run_budget.set(RunBudget(ledger=self.ledger, reservation_day=DAY))
            try:
                with patch.object(obs, "ENABLED", enabled), patch.object(op, "datetime", Clock), \
                        patch.object(obs, "extract") as parse, patch.dict(fixture.ENV, PAPER_SCOUT_WORKLOAD="science"):
                    result, model = fixture.PromotionTests().run_gate(Slow())
                    parse.assert_not_called()
                    return result.execution["outcome"], model.payloads
            finally:
                active_run_budget.reset(token)

        before = execute(False)
        self.assertEqual(len(before[1]), 2)
        self.assertEqual(before, execute(True))
        self.assertEqual(self.coverage()["gaps"], 2)

    def test_expiry_during_response_and_clock_rollover_skip_collection(self):
        def slow(wire):
            self.moment = client.ledger.expires - timedelta(milliseconds=1)
            return json.dumps(reply())

        client = run.Client(self.path, ib.open_run(self.path), slow, 0, tier=ib.FLEX)
        with patch.object(obs, "extract") as parse:
            self.assertTrue(client.call("score", BODY, ["fake"]))
            parse.assert_not_called()
        self.assertEqual(client.ledger.close(), 4500000)
        self.assertEqual(self.coverage()["gaps"], 1)

    def test_deadline_during_write_rolls_back_observation_only(self):
        sample, ref = self.start()
        self.ledger.settle(ref, {})
        original = self.sql("SELECT * FROM operational_provider_calls")
        self.sql(obs.SCHEMA)
        with patch.object(obs, "perf_counter", side_effect=[1.0, 1.1, 2.0]):
            obs.finish(sample, self.ledger, ref, None, False)
        self.assertEqual(self.sql("SELECT * FROM operational_provider_calls"), original)
        self.assertEqual(self.coverage()["gaps"], 1)

    def test_scan_timeout_cannot_cancel_a_paid_request(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executemany("""INSERT INTO operational_provider_calls VALUES(
                    ?,'past','2026-09-01','google',?,1000,1,2,'2026-09-01',1000,'estimated')""",
                           ((f"older-{i}", ib.MODEL) for i in range(5000)))
        with patch.object(obs, "perf_counter", side_effect=[1.0, 1.2]) as clock:
            result, client = self.send()
        self.assertTrue(result)
        self.assertEqual(clock.call_count, 2)
        self.assertEqual(client.ledger.close(), 4500000)
        self.assertEqual(self.coverage()["gaps"], 1)

    def test_measured_synthetic_worker(self):
        """One synthetic timing notice, no provider, artifact or workflow changes."""
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executemany("""INSERT INTO operational_provider_calls VALUES(
                    ?,'past','2026-09-01','google',?,1000,1,2,'2026-09-01',1000,'estimated')""",
                           ((f"older-{i}", ib.MODEL) for i in range(50000)))
        received = []
        def transport(wire):
            received.append(wire)
            return json.dumps(reply()).encode()
        owner = ib.open_run(self.path)
        client = run.Client(self.path, owner, transport, 0, tier=ib.FLEX)
        client.score_lane = "historical"
        times = {False: [], True: []}
        # Reverse the order on alternate pairs. The first pair warms caches.
        elapsed = []
        for i in range(31):
            for enabled in ((False, True) if i % 2 == 0 else (True, False)):
                body = interest.payload("score", f"synthetic-{i}-{int(enabled)}")
                with patch.object(obs, "ENABLED", enabled):
                    start = perf_counter()
                    result = client.call("score", body, ["synthetic"])
                    wall = (perf_counter() - start) * 1000
                self.assertIsNotNone(result)
                if i:
                    times[enabled].append(wall)
            if i:
                elapsed.append(times[True][-1] - times[False][-1])
        self.assertEqual((len(received), len(set(received))), (62, 62))
        calls = self.coverage()
        sampled, = self.sql("SELECT COUNT(*) FROM gemini_observations_v1")[0] if self.sql(
            "SELECT name FROM sqlite_master WHERE name=?", obs.TABLE) else (0,)
        self.assertLessEqual(sampled, 31)
        self.assertEqual((calls["calls"], calls["gaps"], calls["conflicts"]), (62, 62 - sampled, 0))
        self.assertEqual(client.ledger.close(), 62 * 4500000)
        size = self.sql("SELECT SUM(length(metadata)) FROM gemini_observations_v1")[0][0] if sampled else 0
        metrics = {"pairs": 30, "history": 50000, "metadata_bytes": size,
                   "observations": sampled, "omitted": 31 - sampled, "synthetic_calls": len(received),
                   "paired_delta_ms": round(median(elapsed), 3)}
        for enabled, values in times.items():
            label = "on" if enabled else "off"
            metrics[label+"_median_ms"] = round(median(values), 3)
            metrics[label+"_p95_ms"] = round(sorted(values)[ceil(.95 * len(values))-1], 3)
        prefix = "::notice title=Gemini synthetic benchmark::" if os.getenv("GITHUB_ACTIONS") else ""
        print(prefix + "GEMINI_SYNTHETIC_V1 " + json.dumps(metrics, sort_keys=True))

    def test_expired_table_sweep_on_synthetic_restore(self):
        sample, ref = self.start()
        self.ledger.settle(ref, {})
        original = self.sql("SELECT * FROM operational_provider_calls")
        before = self.path.stat().st_size
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(obs.SCHEMA)
            db.execute("CREATE INDEX gemini_observed_day_v1 ON gemini_observations_v1(day)")
            db.executemany("""INSERT INTO gemini_observations_v1 VALUES(
                ?,?,'score',0,1,1,1,'reserved',?)""",
                ((obs.ticket(str(i)), str(DAY-timedelta(days=42+i%42)), " " * 640) for i in range(12600)))
        grown = self.path.stat().st_size - before
        start = perf_counter()
        obs.finish(sample, self.ledger, ref, None, False)
        elapsed = (perf_counter() - start) * 1000
        self.assertEqual(self.sql("SELECT COUNT(*) FROM gemini_observations_v1"), [(1,)])
        self.assertEqual(self.sql("SELECT * FROM operational_provider_calls"), original)
        prefix = "::notice title=Gemini synthetic retention::" if os.getenv("GITHUB_ACTIONS") else ""
        print(prefix + "GEMINI_RETENTION_V1 " + json.dumps(dict(
            rows=12600, padded_bytes=640, sweep_ms=round(elapsed, 3),
            growth_bytes=grown, remaining_growth_bytes=self.path.stat().st_size-before)))
