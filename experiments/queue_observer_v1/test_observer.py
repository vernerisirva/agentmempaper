"""Synthetic-only tests. No network, runtime store, selectors or real assignments."""
from copy import deepcopy
from dataclasses import asdict, replace
from datetime import date, timedelta
import json
import random
import unittest

from experiments.queue_observer_v1 import observer as obs
from paper_scout import queue_comparison as q
from paper_scout.operational_eligibility import RetryState
from paper_scout.operational_run import OperationalCandidate

DAY = date(2027, 1, 4)
PROFILE = "synthetic"
OWNER = (str(DAY), "101", "2")


def row(i, *, track="one", urgent=False, debt=False, deferred=False, age=2, history=False):
    key = f"synthetic-{i}"
    state = RetryState(key, False, 0, None, None, True,
                       "adjudication_deferred" if deferred else "never_assessed")
    candidate = OperationalCandidate(
        key, track, i, "Do not retain this title", state,
        identities=("canonical:" + key, "title:common"),
        fresh_core=urgent, core_debt=debt, core_wait_seconds=i,
        queue="backlog" if history else "recent")
    return DAY - timedelta(days=age), candidate, ("version-one",)


def setup(rows, scores=None, maximum=300, prior=0, selected=None, before=0):
    known = {} if scores is None else {
        r[1].canonical_id: (s, "private topic " + str(i % 5), 1)
        for i, (r, s) in enumerate(zip(rows, scores)) if s is not None}
    selected = [r[1] for r in rows] if selected is None else selected
    report = q.compare(rows, selected, known, DAY, prior, before, q.token(OWNER),
                       maximum * 2, min(45, maximum, 300 - prior))
    return dict(pool=rows, selected=selected, known=known, day=DAY, profile=PROFILE,
                owner=OWNER, prior=prior, maximum=maximum, original=report,
                state=obs.State(DAY, PROFILE))


class ObserverTests(unittest.TestCase):
    def test_exact_frozen_orders_no_mutation_and_no_literal_data(self):
        rows = [row(i, history=i % 4 == 0) for i in range(140)]
        args = setup(rows, [100 - i % 76 for i in range(140)], before=13)
        saved = deepcopy(args)
        result = obs.observe(**args)
        self.assertEqual(result, obs.observe(**args))
        self.assertEqual(args, saved)
        self.assertEqual(result.reference, 45)
        for name, refs in args["original"]["refs"].items():
            self.assertEqual([x.work for x in result.prefix(100)[name]], refs)
        for secret in ("synthetic-", "private topic", "Do not retain", "version-one"):
            self.assertNotIn(secret, json.dumps(asdict(result), default=str))

    def test_all_unscored_keeps_fallback_and_unknown_exposure(self):
        data = obs.observe(**setup([row(i) for i in range(125)]))
        plan = data.prefix(100)
        self.assertTrue(data.fallback_b)
        self.assertEqual(plan["A"], plan["B"])
        self.assertTrue(all(x.band is None for x in plan["H"]))
        self.assertEqual(sum(bool(x.swap) for x in plan["H"]), 10)
        self.assertEqual((data.successor.phase, data.successor.tenths), (0, 5))

    def test_reference_credit_expiry_and_absent_revision(self):
        for size, swaps in ((45, 0), (150, 4)):
            args = setup([row(i) for i in range(size)])
            result = obs.observe(**args)
            self.assertEqual(result.exploration(), dict(discretionary=45, earned=4,
                             swaps=swaps, expired=4 - swaps, remainder=5))
        args["pool"][0] = (*args["pool"][0][:2], (None, ""))
        with self.assertRaises(ValueError):
            obs.observe(**args)

    def test_empty_and_underfilled(self):
        for size in (0, 9, 47, 100):
            args = setup([row(i) for i in range(size)])
            result = obs.observe(**args)
            self.assertEqual(result.prefix(100)["D"], result.prefix(100)["H"])
            self.assertEqual(result.successor.phase, 0)
            self.assertEqual(result.reference, min(size, 45))
            self.assertEqual(result.successor.tenths, min(size, 45) % 10)

    def test_second_reads_deadlines_and_debt_never_displaced(self):
        rows = [row(i, deferred=i < 4, urgent=4 <= i < 10, debt=10 <= i < 14)
                for i in range(150)]
        report = obs.observe(**setup(rows, [95] * 150))
        plan = report.prefix(45)
        self.assertTrue(all(x.mandatory for x in plan["D"][:14]))
        self.assertEqual(plan["D"][:14], plan["H"][:14])
        self.assertEqual(sum(bool(x.swap) for x in plan["H"]), 3)
        self.assertEqual(report.successor.tenths, 1)

    def test_tenths_expire_without_advancing_on_blocked_slots(self):
        rows = [row(i) for i in range(110)]
        args = setup(rows, [99] * 110, prior=291)
        args["state"] = obs.State(DAY, PROFILE, 2, 9)
        out = obs.observe(**args)
        self.assertEqual(out.reference, 9)
        self.assertEqual(out.prefix(9)["H"], out.prefix(9)["D"])
        self.assertEqual((out.successor.phase, out.successor.tenths), (2, 8))
        self.assertEqual(out.successor.day, DAY + timedelta(days=1))

    def test_immutable_horizon_and_cursor_cut(self):
        args = setup([row(i) for i in range(140)], prior=263)
        args["state"] = obs.State(DAY, PROFILE, 3, 5)
        report = obs.observe(**args)
        self.assertEqual(report.reference, 37)
        self.assertEqual(report.successor, obs.State(DAY + timedelta(days=1), PROFILE, 3, 2))
        for k in q.CAPACITIES:
            self.assertEqual(report.prefix(k)["H"], report.prefix(100)["H"][:k])
        for bad in (True, 101, -1):
            with self.assertRaises(ValueError):
                report.prefix(bad)

    def test_full_horizon_capacity_and_alternate_copy(self):
        # Track X fills all ten places. The oldest alternative has a Z copy.
        rows = [row(i, track="x" if i < 10 else "y") for i in range(20)]
        extra = [row(20, track=t, age=99) for t in ("x", "z")]
        args = setup(rows + extra, [99] * 20 + [20, 20], maximum=5,
                     selected=[r[1] for r in rows])
        plan = obs.observe(**args).prefix(100)
        self.assertEqual(len(plan["D"]), 21)
        # With enough room for every identity there can be no outsider.
        self.assertFalse(any(x.swap for x in plan["H"]))
        # Test the single-step feasibility check with a binding untouched suffix.
        w = q.frame(extra, {})[0]
        pick = obs._choose([w], set(), {"x": 10, "z": 0}, 10, {}, "oldest")
        self.assertEqual(pick[1][0].track, "z")
        self.assertIsNone(obs._choose([w], set(), {"x": 10, "z": 10}, 10, {}, "oldest"))

    def test_oldest_protected_even_with_credit(self):
        rows = [row(i, age=150 if i == 0 else 1) for i in range(115)]
        args = setup(rows, [70] + [10] * 114)
        args["state"] = obs.State(DAY, PROFILE, 0, 9)
        p = obs.observe(**args).prefix(2)
        self.assertEqual(p["D"][0], p["H"][0])
        self.assertIsNotNone(p["H"][1].swap)

    def test_pre_routing_history_and_revision(self):
        rows = [row(1, history=True)]
        args = setup(rows, selected=[replace(rows[0][1], queue="trending")])
        r = obs.observe(**args)
        self.assertFalse(r.prefix(1)["A"][0].routed_history)
        self.assertTrue(r.prefix(1)["D"][0].routed_history)
        self.assertTrue(r.prefix(1)["A"][0].historical)
        args["pool"] = [(*rows[0][:2], ("version-two",))]
        r2 = obs.observe(**args)
        self.assertNotEqual(r.witness, r2.witness)
        self.assertNotEqual(r.prefix(1)["H"][0].binding, r2.prefix(1)["H"][0].binding)

    def test_selected_copy_and_history_lane(self):
        rows = [row(3, track="x"), row(3, track="y", history=True)]
        first, second = [obs.observe(**setup(rows, selected=[r[1]])) for r in rows]
        self.assertNotEqual(first.witness, second.witness)
        self.assertFalse(first.prefix(1)["A"][0].historical)
        self.assertTrue(second.prefix(1)["B"][0].historical)
        work = q.frame(rows, {"synthetic-3": (93, "topic", 0)})[0]
        pick = obs._choose([work], set(), {"x": 0, "y": 0}, 3, {}, "history")
        self.assertEqual(pick[1][0].track, "y")
        self.assertEqual(pick[2], "history")

    def test_stats_reject_drift_allow_ancillary_annotation(self):
        args = setup([row(0)])
        fields = args["original"]["stats"]["45"]["A"]
        fields["nominal_fill"] = 0.02
        obs.observe(**args)
        fields["historical"] += 1
        with self.assertRaises(ValueError):
            obs.observe(**args)

    def test_refuse_plan_drift_and_invalid_inputs(self):
        args = setup([row(0), row(1)])
        for k,v in (("profile", "changed"), ("owner", ("yesterday", "1", "1")),
                    ("prior", True), ("maximum", 301), ("state", obs.State(DAY, PROFILE, 4)),
                    ("state", obs.State(DAY, PROFILE, version="other")),
                    ("state", obs.State(DAY, PROFILE, tenths=10)),
                    ("state", obs.State(DAY + timedelta(days=1), PROFILE))):
            with self.subTest(field=k), self.assertRaises(ValueError):
                obs.observe(**(args | {k:v}))
        args["original"]["refs"]["B"].reverse()
        with self.assertRaises(ValueError):
            obs.observe(**args)

    def test_reject_ambiguous_alias_bad_score_ineligible_duplicate_and_future(self):
        a,b = row(0),row(1)
        alias = replace(b[1], identities=a[1].identities + b[1].identities)
        closed = replace(a[1], retry=replace(a[1].retry, completed=True))
        args = setup([a,b])
        for pool in ([a,(b[0],alias,b[2])],[a,a],[(a[0],closed,a[2])],
                     [(DAY+timedelta(days=1),a[1],a[2])]):
            with self.assertRaises(ValueError):
                obs.observe(**(args | {"pool":pool}))
        for score in [True, float("nan"), 101]:
            with self.assertRaises(ValueError):
                obs.observe(**(args | {"known":{"synthetic-0":(score,"topic",0)}}))

    def test_generated_prefix_invariants(self):
        rng = random.Random(217)
        for _ in range(45):
            rows = [row(i, urgent=i<4, age=rng.randrange(1,90)) for i in range(135)]
            args = setup(rows,[rng.choice((None, 42, 80, 85, 90, 95, 98)) for r in rows])
            args["state"] = obs.State(DAY, PROFILE, rng.randrange(4), rng.randrange(10))
            report = obs.observe(**args)
            d = report.prefix(100)["D"]
            h = report.prefix(100)["H"]
            self.assertEqual(len(h),len({x.work for x in h}))
            for j in range(1,101):
                if d[j-1].mandatory:
                    self.assertEqual(h[j-1],d[j-1])
                for band in range(1,5):
                    protected = {e.work for e in d[:j] if (e.band or 0) >= band}
                    self.assertLessEqual(len(protected - {e.work for e in h[:j]}),len(protected)//10)


if __name__ == "__main__":
    unittest.main()
