"""Entirely synthetic. The experimental policy cannot dispatch anything."""
import ast
from dataclasses import replace
from pathlib import Path
from random import Random
import unittest

from paper_scout import history_reliability as sim


ON = sim.Features(True, True, True)
M = 1_000_000
BASE = sim.Window(500*M, 500*M, 500*M, 500*M, 1500, True, True, True)
GROUPS = tuple(sim.Group(i, 100*M) for i in range(1, 21))


def wave(state, groups=GROUPS, now=0):
    return state.plan(groups, now, features=ON)


def ok(state, key, now, attempt=1, estimate=40*M):
    return state.observe(key, attempt, 200, now, estimate=estimate, features=ON)


class Safety(unittest.TestCase):
    def test_disabled_and_no_side_effects(self):
        state = sim.State(BASE)
        self.assertIs(state.plan(GROUPS, 0), state)
        self.assertIs(state.observe(1, 1, 429, 0), state)
        self.assertEqual(sim.recovery([], 0), {})
        self.assertEqual(sim.evidence_label(429), "disabled")
        tree = ast.parse(Path(sim.__file__).read_text())
        self.assertFalse(any(isinstance(n, ast.Import) for n in ast.walk(tree)))
        self.assertEqual({n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)},
                         {"dataclasses", "collections"})
        for file in Path(sim.__file__).parent.glob("*.py"):
            if file != Path(sim.__file__):
                self.assertNotIn("history_reliability", file.read_text())

    def test_existing_priority_and_suspension_guards(self):
        for k in ("owner_current", "fresh_finished", "science_protected", "problems"):
            st = sim.State(replace(BASE, **{k: k == "problems"}))
            self.assertIs(wave(st), st)
        for k in ("provider_room", "combined_room", "share_room", "hold"):
            st = sim.State(replace(BASE, **{k: 99*M}))
            self.assertIs(wave(st), st)
        for bad in (False, None, 1.1, -1):
            with self.assertRaises(ValueError):
                wave(sim.State(replace(BASE, hold=bad)))

    def test_durable_interruption_replay_and_duplicate(self):
        a = wave(sim.State(BASE))
        restored = sim.State(a.window, a.attempts)
        self.assertEqual(restored.exposure, 100*M)
        self.assertIs(wave(restored, now=22), restored)
        self.assertIs(ok(restored, 1, 25), restored)
        st = a.observe(1, 1, -1, 23, features=ON)
        self.assertTrue(st.stopped)
        self.assertIs(wave(st, now=120), st)
        self.assertEqual(st.exposure, 100*M)
        with self.assertRaises(ValueError):
            ok(st, 1, 24)
        with self.assertRaises(ValueError):
            ok(a, 1, 23, estimate=101*M)

    def test_restart_after_hard_stop_or_malformed_snapshot(self):
        old = wave(sim.State(BASE)).observe(1, 1, 401, 2, features=ON)
        audit = sim.State(BASE, old.attempts)
        self.assertTrue(audit.stopped)
        self.assertIs(wave(audit, now=9), audit)
        for size in (0, 5, True):
            with self.assertRaises(ValueError):
                sim.State(BASE, width=size)
        with self.assertRaises(ValueError):
            sim.State(BASE, tuple(sim.Attempt(g, 1, 0, booked=g.maximum) for g in GROUPS[:5]))
        for fields in (dict(booked=0), dict(booked=1), dict(attempt=2),
                       dict(status=False), dict(started=-1)):
            with self.assertRaises(ValueError):
                sim.State(BASE, (replace(old.attempts[0], **fields),))
        with self.assertRaises(ValueError):
            sim.State(BASE, old.attempts * 2)
        with self.assertRaises(ValueError):
            sim.State(BASE, (sim.Attempt(GROUPS[0], 1, 0),))

    def test_worker_limit_duplicate_keys_and_final_attempt(self):
        a = ok(wave(sim.State(BASE)), 1, 10)
        b = wave(a, GROUPS[:2] * 4 + GROUPS[2:], 11)
        self.assertEqual([x.group.key for x in b.pending], [2, 3])
        b = b.observe(2, 1, 429, 12, retry_after=55, jitter=9, features=ON)
        self.assertIs(b.plan(GROUPS, 97, features=ON), b)
        b = ok(b, 3, 18)
        self.assertIs(wave(b, now=66), b)
        b = wave(b, now=67)
        self.assertEqual([(x.group.key, x.attempt) for x in b.pending], [(2, 2)])
        b = b.observe(2, 2, 503, 70, features=ON)
        self.assertTrue(b.stopped)
        self.assertEqual(b.exposure, 280*M)
        self.assertIs(wave(b, now=500), b)

    def test_cooldown_breaker_and_unknown(self):
        for code in (-1, 401, 403, 404, 429, 503):
            s = wave(sim.State(BASE)).observe(1, 1, code, 1, jitter=2, features=ON)
            self.assertEqual(s.exposure, 100*M)
            self.assertEqual(s.stopped, code not in (429, 503))
            if not s.stopped:
                self.assertEqual(s.ready_at, 23)
                s = ok(wave(s, now=23), 1, 25, 2)
                self.assertEqual(s.exposure, 140*M)
                self.assertTrue(all(x.group.key != 1 for x in wave(s, now=25).pending))
        a = wave(ok(wave(sim.State(BASE)), 1, 1), now=2)
        a = a.observe(2, 1, 503, 3, features=ON)
        a = a.observe(3, 1, 429, 4, jitter=19, features=ON)
        self.assertTrue(a.stopped)
        self.assertEqual(a.ready_at, 63)
        self.assertEqual(a.exposure, 240*M)

    def test_oversized_sibling_and_no_unreserved_retry(self):
        # Synthetic experiment with one affordable sibling. Production still stops.
        g = (sim.Group(1, 80*M), sim.Group(2, 105*M), sim.Group(3, 70*M))
        st = sim.State(replace(BASE, hold=300*M))
        a = wave(ok(wave(st, g), 1, 2), g, 3)
        a = a.observe(2, 1, 503, 4, features=ON, breaker=3)
        a = a.observe(3, 1, 429, 5, features=ON, breaker=3)
        b = wave(a, g, 46)
        self.assertEqual([(x.group.key, x.attempt) for x in b.pending], [(3, 2)])
        self.assertEqual(b.exposure, 285*M)
        self.assertEqual(wave(ok(b, 3, 47, 2), g, 48).exposure, 255*M)

    def test_late_answer_no_new_admissions(self):
        a = wave(sim.State(BASE), now=1499)
        self.assertIs(wave(a, now=1500), a)
        b = ok(a, 1, 1510)
        self.assertIs(wave(b, now=1510), b)
        c = a.observe(1, 1, 429, 1500, features=ON)
        self.assertTrue(c.stopped)

    def test_no_extra_exposure_or_science_displacement_on_500_paths(self):
        rng = Random(231)
        for _ in range(500):
            hold = rng.randint(250, 1500) * M
            limits = [rng.randint(99, 1500) * M for _ in range(3)]
            st = sim.State(sim.Window(hold, *limits, 1500, True, True, True))
            science = 10*sim.USD - limits[0]
            seen = set()
            for step in range(80):
                now = max(st.clock, st.ready_at)
                st = wave(st, now=now)
                if not st.pending:
                    break
                self.assertLessEqual(st.exposure, min(hold, *limits))
                self.assertLessEqual(st.exposure + science, 10*sim.USD)
                for x in st.pending:
                    item = (x.group.key, x.attempt)
                    self.assertNotIn(item, seen)
                    seen.add(item)
                    code = rng.choice([200]*8 + [-1, 429, 503])
                    if code == 200:
                        st = ok(st, item[0], now+10, item[1])
                    else:
                        st = st.observe(*item, code, now+10, features=ON)
                self.assertLessEqual(st.exposure, min(hold, *limits))
                self.assertEqual(st.exposure, sum(40*M if x.status == 200 else 100*M for x in st.attempts))

    def test_policy_label_never_changes_a_commitment(self):
        args = dict(direct=True, nonstream=True, one_send=True, receipt_bound=True,
                    no_addons=True, conflict=False)
        for code in [429, 503, 400, 504]:
            self.assertEqual(sim.evidence_label(code, features=ON, **args),
                             "documented_token_exemption_candidate")
            for key, v in args.items():
                self.assertEqual(sim.evidence_label(code, features=ON, **{**args, key: not v}), "unresolved")
        for code in (None, 200, "429", 0, 600):
            self.assertEqual(sim.evidence_label(code, features=ON, **args), "unresolved")


class Regrouping(unittest.TestCase):
    def test_split_repeated_reordered_versioned_and_censored(self):
        a,b,c,d,e = [(i,1,1,1) for i in range(1,6)]
        revised, changed = (3,2,1,1), (3,1,2,1)
        events = [sim.Event(1, 1, (a,b,c), True), sim.Event(2, 1, (a,b,c), True),
                  sim.Event(3, 1, (b,a), False, (a,)),
                  sim.Event(4, 2, (b,d), False, (b,)),
                  sim.Event(5, 2, (revised,changed), False, (revised,changed)),
                  sim.Event(6, 2, (c,), False, (c,), verified=False),
                  sim.Event(7, 2, (d,), True), sim.Event(8, 2, (d,), False, (d,)),
                  sim.Event(11, 3, (e,), True), sim.Event(14, 3, (c,e), False, (c,e))]
        self.assertEqual(sim.recovery(events, 12, window=10, features=ON),
                         dict(failed_slots=8, unique_at_risk=5, same_run_regrouped=1, later_run_regrouped=1,
                              same_run_intact=1, not_saved_in_window=1, censored=1, unverified_events=1))

    def test_bad_lineage_is_rejected(self):
        a,b = (1,1,1,1), (2,1,1,1)
        for events in ([sim.Event(1,1,(a,),False,(b,))],
                       [sim.Event(1,1,(a,),False,((True,1,1,1),))],
                       [sim.Event(1,1,(a,),True),sim.Event(101,2,(a,),True),sim.Event(2,2,(a,),False,(a,))],
                       [sim.Event(1,1,(a,),True),sim.Event(1,2,(a,),False,(a,))],
                       [sim.Event(1,1,(a,a),True)]):
            with self.assertRaises(ValueError):
                sim.recovery(events, 100, features=ON)
