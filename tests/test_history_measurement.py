"""Synthetic only. No network, provider, credentials or runtime snapshots."""
from copy import deepcopy
from datetime import date
import json
import unittest
from unittest.mock import patch

from paper_scout import history_measurement as hm, history_waves as waves, interest_budget as ib
import test_gemini_diagnostic as fixture
from test_private_finance import finance


class MeterTests(unittest.TestCase):
    def test_denial_vs_shared_stop_and_concurrent_reservations(self):
        m = hm.Meter()
        for i in range(4):
            m.record("sent", 1)
        for i in range(4):
            m.record("finished", 1, True)
            m.record("shared" if i else "direct", 2, "interest_share_exhausted")
        self.assertTrue(hm.valid(m.private(), 4))
        self.assertEqual(m.counts["retry_direct_budget"], 1)
        self.assertEqual(m.counts["retry_budget_busy"], 1)
        self.assertEqual(m.counts["retry_shared_budget"], 3)
        self.assertEqual(m.counts["retry_shared_busy"], 2)

    def test_cause_allowlist_no_free_text(self):
        for cause, category in (("unexpected_tier", "provider"), ("time_is_up", "deadline"),
                                ("interest_run_expired", "expiry"), ("google_disputed", "accounting"),
                                ("private answer", "other")):
            m = hm.Meter()
            m.record("sent", 1)
            m.record("finished", 1, True)
            m.record("direct", 2, cause)
            self.assertTrue(hm.valid(m.private(), 1))
            self.assertEqual(m.counts["retry_direct_" + category], 1)
            self.assertNotIn("private answer", json.dumps(m.private()))

    def test_interruption_unmatched_duplicate_and_invalid(self):
        m = hm.Meter()
        m.record("sent", 1)
        self.assertIsNone(m.private())
        m.record("finished", 1, True)
        self.assertFalse(hm.valid(m.private(), 1))
        m.record("duplicate", 2)
        self.assertTrue(hm.valid(m.private(), 1))
        for value in (True, -1, 0.1, "private"):
            self.assertFalse(hm.valid(m.private() | {"second": value}, 1))
        m.counts["hidden"] = 0
        self.assertFalse(hm.valid(m.private(), 1))

    def test_broken_observer_cannot_change_admission(self):
        from paper_scout.interest_run import Client

        class Broken:
            __slots__ = ()
            def record(self, *args):
                raise ValueError(fixture.CANARY)
        client = object.__new__(Client)
        client.history_meter = Broken()
        client._measure("sent", 1)
        self.assertIsNone(client.history_meter)


class WaveTests(unittest.TestCase):
    def setUp(self):
        case = self.case = fixture.Diagnostic()
        case.setUp()
        self.addCleanup(case.doCleanups)
        db = case.db
        db.execute(fixture.obs.SCHEMA)
        report = dict(requests=5, scored=4, failed=1, seconds=17, stopped="interest_share_exhausted",
                      retry_v1=dict(sent=5, second=0, eligible=1, retry_shared_budget=1, first_budget=1))
        db.execute("INSERT INTO interest_history_v1 VALUES(?,?,?)",
                   (fixture.OWNER, fixture.DAY, json.dumps(report)))
        for i, (start, end) in enumerate(((1, 3), (4, 17), (5, 6), (7, 15), (8, 10))):
            ref = f"interest-v1-{fixture.OWNER}-1-{i:064x}"
            failed = i == 1
            paid = 60000000 if failed else 9000
            basis = "reserved" if failed else "estimated"
            case.insert(ref, basis=basis, debit=paid, maximum=60000000)
            key = fixture.CANARY + str(i)
            db.execute("INSERT INTO interest_calls_v1 VALUES(?,?,?,?,?,?,?,?,?)",
                       (ref, fixture.OWNER, fixture.DAY, "score", json.dumps([key]),
                        "http_503" if failed else "complete", end-start, "{}", fixture.CANARY))
            if not failed:
                db.execute("INSERT INTO interest_scores_v1 VALUES(?,?,?,?,?,?)",
                           (key, "interest-v1", "score", fixture.DAY, ref, fixture.CANARY))
            fields = dict(prior=0, items=1, requested="flex", response_ok=not failed,
                          left=300000000-(0, 9000, 60009000, 60018000, 120018000)[i],
                          hold=300000000, keep=0, run=fixture.obs.ticket(fixture.OWNER),
                          last=fixture.DAY, minimum=ib.MINIMUM, recovery=ib.RECOVERY, science_floor=ib.SCIENCE,
                          protected=ib.SCIENCE+ib.RECOVERY, leave_bound=0)
            db.execute("INSERT INTO gemini_observations_v1 VALUES(?,?,?,?,?,?,?,?,?)",
                       (fixture.obs.ticket(ref), fixture.DAY, "historical", fixture.START+start*waves.US,
                        fixture.START+end*waves.US, 60000000, paid, basis, json.dumps(fields)))
        db.commit()

    def test_real_copy_aggregate_roundtrip_and_privacy(self):
        self.case.read()
        day = date.fromisoformat(fixture.DAY)
        rows = finance.generate(self.case.path, day)
        finance.validate(rows, day)
        metrics = rows[-1]["history"]["measurement_v1"]
        self.assertEqual(metrics["timing"]["unused_nano"], 239964000)
        self.assertEqual(metrics["retries"]["retry_shared_budget"], 1)
        self.assertEqual(rows[-1]["exposure"]["unresolved_nano"], 60000000)
        for arm, peak, duration in (("observed", 3, 16000), ("two", 2, 24000), ("four", 3, 16000)):
            a = metrics[arm]
            self.assertEqual((a["requests"], a["saved"], a["peak"], a["duration_ms"]), (5, 4, peak, duration))
        for key, value in (("peak", 5), ("saved", True), ("extra", 0),
                           ("duration_ms", 0), ("eligible", fixture.CANARY)):
            bad = deepcopy(rows)
            bad[-1]["history"]["measurement_v1"]["two"][key] = value
            with self.assertRaises(ValueError):
                finance.validate(bad, day)

    def test_cross_validate_receipts_and_debits(self):
        day = date.fromisoformat(fixture.DAY)
        rows = finance.generate(self.case.path, day)
        for part, changes in (("timing", dict(booked_nano=60036001, unused_nano=239963999)),
                              ("retries", dict(second=1, retry_shared_budget=0))):
            bad = deepcopy(rows)
            bad[-1]["history"]["measurement_v1"][part].update(changes)
            with self.assertRaises(ValueError):
                finance.validate(bad, day)

    def test_missing_receipt_withholds_model_and_preserves_counters(self):
        self.case.db.execute("DELETE FROM gemini_observations_v1 WHERE reserved_us=?", (fixture.START+4000000,))
        self.case.db.commit()
        self.assertEqual(set(self.case.read()["history"]["measurement_v1"]), {"retries"})

    def test_failed_computation_preserves_original_report(self):
        with patch.object(waves, "compare", side_effect=ValueError(fixture.CANARY)):
            result = self.case.read()
        self.assertNotIn("measurement_v1", result["history"])
        self.assertEqual(result["coverage"]["matched"], 5)

    def test_replay_waits_for_money_then_obeys_retry_and_deadline(self):
        calls = [waves.Call(i*waves.US, (i+10)*waves.US, 80, 10, 0, (1,), i==3, i==1) for i in range(4)]
        seq, n, blocks = waves._replay(calls, 4, 110)
        self.assertEqual((n, blocks), (4, 1))
        self.assertEqual(seq[-1].start, 40*waves.US)
        a = waves._metrics(seq, 110, [(0, 1)], 22*waves.US)
        self.assertEqual((a["other_overlap"], a["starts_at_risk"]), (1, 1))
        self.assertEqual(a["exposure_peak_nano"], 110)
        self.assertEqual(a["retry_room"], 0)

    def test_bad_balances_or_tied_admissions_disable_timing(self):
        self.case.db.execute("UPDATE gemini_observations_v1 SET reserved_us=?", (fixture.START,))
        self.case.db.commit()
        self.assertEqual(set(self.case.read()["history"]["measurement_v1"]), {"retries"})


    def test_room_is_probed_before_same_instant_retry(self):
        for lag in (0, 1):
            t = 21*waves.US + lag
            seq = [waves.Call(0, waves.US, 100, 100, 0, (1,), False, True),
                   waves.Call(t, t+10, 100, 100, 0, (1,), True, False)]
            a = waves._metrics(seq, 200, [], 30*waves.US)
            self.assertEqual((a["retry_room"], a["retry_waiting_money"]), (1, 0))

    def test_retry_contradiction_even_when_timing_blocked(self):
        meter = dict(sent=2, eligible=1, retry_shared_budget=1)
        flags = {1: ("fixture", False, True), 2: ("fixture", True, False)}
        for blocked in (True, False):
            with self.assertRaises(ValueError):
                waves.compare({"fixture": (meter, 22, 2)}, [], flags, blocked)
        meter = dict(sent=2, eligible=1, second=1)
        flags[1] = ("fixture", False, None)
        self.assertEqual(waves.compare({"fixture": (meter, 22, 2)}, [], flags, True), {"retries": meter})
