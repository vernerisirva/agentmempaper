"""The order by reading score: off by default, complete, fair to old papers, and never in the way of a deadline."""
from collections import Counter
from contextlib import closing
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import interest, interest_queue as Q, trial_hold
from paper_scout.operational_run import OperationalCandidate, RunBudget
import test_operational_eligibility as operational_tests
import test_scientific_priority as priority

DAY = date(2027, 1, 10)
STATE = operational_tests.retry_state("paper", [], now=datetime(2027, 1, 10, tzinfo=UTC))


def candidate(key, queue="recent", **changes):
    return replace(OperationalCandidate(key, "t", 1, key, STATE, queue=queue, identities=("canonical:" + key,)), **changes)


def pool():
    """120 papers: 40 new, 80 old, scores 0-99, waiting days unrelated to the score."""
    papers = [candidate(f"p{i:03}", "recent" if i % 3 == 0 else "backlog") for i in range(120)]
    return papers, {c.canonical_id: float(i * 37 % 100) for i, c in enumerate(papers)}, {
        c.canonical_id: f"2026-{12 - i * 7 % 11:02}-01" for i, c in enumerate(papers)}


class Switch(unittest.TestCase):
    def policy(self, text, day):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "policy.json"
            path.write_text(text)
            with patch.object(Q, "POLICY", path), patch("builtins.print"):
                return Q.enabled(day)

    def test_the_repository_has_it_switched_off(self):
        self.assertEqual(json.loads(Q.POLICY.read_text())["policy"], "current")
        self.assertFalse(any(Q.enabled(date(2026, 12, 28) + timedelta(days=i)) for i in range(400)))

    def test_it_cannot_start_during_the_gate_trial_and_a_damaged_switch_is_off(self):
        on = '{"policy": "interest"}'
        self.assertFalse(self.policy(on, trial_hold.DAYS[0]))
        self.assertFalse(self.policy(on, trial_hold.DAYS[1]))
        self.assertTrue(self.policy(on, trial_hold.DAYS[1] + timedelta(days=1)))
        for text in ("", "{}", "[]", '{"policy": "on"}', '{"policy": true}'):
            self.assertFalse(self.policy(text, DAY), text)


class Order(unittest.TestCase):
    def setUp(self):
        self.papers, self.known, self.waited = pool()

    def arrange(self, first=(), day=DAY, known=None, start=0):
        return Q.arrange(list(first), self.papers, self.known if known is None else known, self.waited, day, start)

    def test_every_paper_keeps_exactly_one_place(self):
        order = [c.canonical_id for c in self.arrange()]
        self.assertEqual(sorted(order), sorted(c.canonical_id for c in self.papers))
        self.assertEqual(order, [c.canonical_id for c in self.arrange()])   # A run can be repeated.

    def test_twenty_turns_have_nine_nine_one_and_one(self):
        first = self.arrange()[:20]
        self.assertEqual(Counter(c.lane for c in first), {"new, high interest": 8, "best interest": 10, "random check": 1, "longest wait": 1})
        self.papers = [replace(c, queue="recent") for c in self.papers]     # With enough new papers above the bar.
        self.known = {k: 81 + v / 10 if i % 2 else v / 2 for i, (k, v) in enumerate(self.known.items())}
        first = self.arrange()[:20]
        self.assertEqual(Counter(c.lane for c in first), {"new, high interest": 9, "best interest": 9, "random check": 1, "longest wait": 1})
        self.assertEqual(Counter(c.lane for c in self.arrange(start=17)[:20]), Counter(c.lane for c in first))

    def test_each_lane_does_what_its_name_says(self):
        order = self.arrange()
        lanes = {name: [c for c in order if c.lane == name] for name in Q.LANES.values()}
        for name in ("new, high interest", "best interest"):
            scores = [self.known[c.canonical_id] for c in lanes[name]]
            self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertTrue(all(c.queue == "recent" and c.interest >= Q.BAR for c in lanes["new, high interest"]))
        oldest = lanes["longest wait"][0]
        after = order[order.index(oldest):]
        self.assertEqual(self.waited[oldest.canonical_id], min(self.waited[c.canonical_id] for c in after))

    def test_the_random_lane_ignores_the_score_and_records_its_chance(self):
        def drawn(known, day=DAY):
            return next(c for c in self.arrange(known=known, day=day) if c.lane == "random check")
        usual = drawn(self.known)
        self.assertEqual(usual.lane_chance, 1 / 120)
        low = drawn({k: 1.0 if k == usual.canonical_id else v for k, v in self.known.items()})
        self.assertEqual(low.canonical_id, usual.canonical_id)
        self.assertGreater(len({drawn(self.known, DAY + timedelta(days=i)).canonical_id for i in range(12)}), 6)

    def test_a_paper_without_a_score_is_neither_first_nor_last(self):
        del self.known["p001"]
        order = [c.canonical_id for c in self.arrange() if c.lane == "best interest"]
        if "p001" in order:
            position = order.index("p001")
            self.assertTrue(all(self.known[k] >= Q.NEUTRAL for k in order[:position]))
            self.assertTrue(any(self.known[k] < Q.NEUTRAL for k in order[position:] if k != "p001"))

    def test_too_few_scores_are_an_error_not_an_order(self):
        with self.assertRaises(ValueError):
            self.arrange(known=dict(list(self.known.items())[:59]))

    def test_nobody_starves(self):
        """Forty excellent new papers a day and 20 turns: the least interesting old papers still get out."""
        waiting = {f"old{i}": f"2026-01-{i + 1:02}" for i in range(10)}
        days = 0
        backlog = [candidate(k, "backlog") for k in waiting]
        while backlog:
            new = [candidate(f"new{days}-{i}") for i in range(40)]
            known = dict.fromkeys((c.canonical_id for c in backlog), 0.0) | dict.fromkeys((c.canonical_id for c in new), 99.0)
            waited = {c.canonical_id: waiting.get(c.canonical_id, "2027-01-10") for c in backlog + new}
            chosen = {c.canonical_id for c in Q.arrange([], backlog + new, known, waited, DAY + timedelta(days=days))[:20]}
            self.assertIn(min(backlog, key=lambda c: waiting[c.canonical_id]).canonical_id, chosen)
            backlog = [c for c in backlog if c.canonical_id not in chosen]
            days += 1
            self.assertLessEqual(days, 10)


class Selection(unittest.TestCase):
    """Through the real selection, with the clock of the existing priority tests (2026-10-16)."""
    papers = {"agent_memory": [priority.paper(f"broad{i}", title=f"Broad paper number {i}") for i in range(6)]
              + [priority.paper(f"old{i}", title=f"Older paper number {i}", seen=f"2026-09-0{i + 1} 01:00:00", published="2026-08-30") for i in range(4)]
              + [priority.paper("core-a", title="Agentic Memory", seen="2026-10-15 17:00:00"),
                 priority.paper("core-b", title="Agentic Memory on time", seen="2026-10-14 17:00:00")]}
    known = {f"broad{i}": 60.0 + 6 * i for i in range(6)} | {f"old{i}": 95.0 - 30 * i for i in range(4)}

    def select(self, on=True, totals=None, papers=None, **options):
        with (patch.object(Q, "enabled", return_value=on), patch("builtins.print") as said,
              patch.object(Q, "totals", side_effect=totals or (lambda path: self.known))):
            result = priority.ScientificPriority().select(papers or self.papers, **options)
        self.said = str(said.call_args_list)
        return result

    def test_switched_off_it_is_never_asked_and_adds_nothing(self):
        with patch.object(Q, "arrange", side_effect=AssertionError), patch.object(Q, "totals", side_effect=AssertionError):
            before = priority.ScientificPriority().select(self.papers)
        self.assertTrue(all(c.lane == "" and "lane" not in c.to_dict() for c in before))
        self.assertEqual(before, self.select(on=False))

    def test_deadlines_come_first_and_everyone_stays(self):
        order = self.select()
        self.assertEqual([c.canonical_id for c in order[:2]], ["core-b", "core-a"])   # The longer wait first.
        self.assertTrue(all(c.lane == "fresh Tier 1" and c.fresh_core for c in order[:2]))
        self.assertEqual({c.canonical_id for c in order}, {p.canonical_id for p in self.papers["agent_memory"]})
        self.assertEqual([c.canonical_id for c in order[2:5]], ["broad5", "old0", "broad4"])
        self.assertEqual(order[3].to_dict()["interest"], 95.0)

    def test_any_failure_gives_exactly_the_current_order(self):
        def broken(path):
            raise sqlite3.OperationalError("no such table")
        current = self.select(on=False)
        for totals in (broken, lambda path: {}, lambda path: {"broad0": 50.0}):
            self.assertEqual(self.select(totals=totals), current)
            self.assertIn("current order is used", self.said)

    def test_one_manuscript_in_two_tracks_gets_one_turn_and_a_track_keeps_its_limit(self):
        same = {t: [replace(p, arxiv_id="2610.00001") if p.canonical_id == "broad5" else p for p in self.papers["agent_memory"]]
                for t in ("agent_memory", "engram")}
        order = self.select(papers=same)
        self.assertEqual(len(order), len({c.canonical_id for c in order}))
        self.assertEqual(max(Counter(c.track for c in self.select(limit=3)).values()), 3)


class Walk(unittest.TestCase):
    def test_the_walk_keeps_the_order_and_counts_the_lanes(self):
        h = operational_tests.AcquisitionWalk()
        done = lambda: h.fake_assessment("success", gemini=1, openrouter=1, cost=0.03, status="pass")
        nominees = [replace(h.nominee("t", i, str(i)), queue=q, lane="best interest")
                    for i, q in enumerate(["recent", "recent", "backlog", "recent", "backlog"])]
        metrics, _, seen, _ = h.walk(nominees, {str(i): done() for i in range(5)}, budget=RunBudget())
        self.assertEqual(seen, ["0", "1", "2", "3", "4"])
        self.assertEqual(metrics.to_dict()["assessment"]["attempts_by_lane"], {"best interest": 5})

    def test_without_lanes_the_record_is_unchanged(self):
        h = operational_tests.AcquisitionWalk()
        metrics, *_ = h.walk([h.nominee("t", 0, "0")], {"0": h.fake_assessment("success", gemini=1, openrouter=1, cost=0.03, status="pass")},
                             budget=RunBudget())
        self.assertNotIn("attempts_by_lane", metrics.to_dict()["assessment"])


class Scores(unittest.TestCase):
    def test_totals_come_from_stored_parts_and_reach_the_right_paper(self):
        item = dict(topic="World models", second="none", terms_only=False, idea="reuse the index as a baseline",
                    relevance=80, novelty=70, transfer=60, connection=40, opportunity=80, credibility=60, impact=50)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "state.sqlite3"
            with closing(sqlite3.connect(path)) as db, db:
                db.execute("CREATE TABLE interest_scores_v1(paper,version,step,day,reference,result)")
                db.executemany("INSERT INTO interest_scores_v1 VALUES(?,?,?,'2026-12-28','r',?)", [
                    ("arxiv:2612.00001", interest.VERSION, "score", json.dumps(item)),
                    ("doi:10.1/x", interest.VERSION, "score", json.dumps(item | dict(relevance=20))),
                    ("arxiv:2612.00002", "interest-v0", "score", json.dumps(item)),
                    ("arxiv:2612.00003", interest.VERSION, "wildcard", "{}")])
            known = Q.totals(path)
        self.assertEqual(set(known), {"arxiv:2612.00001", "doi:10.1/x"})
        self.assertGreater(known["arxiv:2612.00001"], known["doi:10.1/x"])
        self.assertEqual(Q.score_of(candidate("doi:10.1/y", identities=("arxiv:2612.00001", "canonical:doi:10.1/y")), known), known["arxiv:2612.00001"])
        self.assertEqual(Q.score_of(candidate("doi:10.1/x"), known), known["doi:10.1/x"])
        self.assertIsNone(Q.score_of(candidate("doi:10.1/z"), known))


if __name__ == "__main__":
    unittest.main()
