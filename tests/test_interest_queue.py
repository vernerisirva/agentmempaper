"""The order by reading score: off by default, complete, fair to old papers, and never in the way of a deadline."""
from collections import Counter
from contextlib import closing
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
import json
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace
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

    def test_the_committed_switch_is_readable(self):
        # Not which way it stands: the daily run starts with these tests, so that would stop the day it is switched.
        self.assertIn(json.loads(Q.POLICY.read_text())["policy"], ("current", "interest"))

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
        self.assertEqual(Counter(c.lane for c in first), {"new, high interest": 8, "best of the others": 10, "random check": 1, "longest wait": 1})
        self.papers = [replace(c, queue="recent") for c in self.papers]     # With enough new papers above the bar.
        self.known = {k: 81 + v / 10 if i % 2 else v / 2 for i, (k, v) in enumerate(self.known.items())}
        first = self.arrange()[:20]
        self.assertEqual(Counter(c.lane for c in first), {"new, high interest": 9, "best of the others": 9, "random check": 1, "longest wait": 1})
        self.assertEqual(Counter(c.lane for c in self.arrange(start=17)[:20]), Counter(c.lane for c in first))

    def test_each_lane_does_what_its_name_says(self):
        order = self.arrange()
        lanes = {name: [c for c in order if c.lane == name] for name in Q.LANES.values()}
        for name in ("new, high interest", "best of the others"):
            scores = [self.known[c.canonical_id] for c in lanes[name]]
            self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertTrue(all(c.queue == "recent" and self.known[c.canonical_id] >= Q.BAR for c in lanes["new, high interest"]))
        oldest = lanes["longest wait"][0]
        after = order[order.index(oldest):]
        self.assertEqual(self.waited[oldest.canonical_id], min(self.waited[c.canonical_id] for c in after))

    def test_the_random_lane_ignores_the_score(self):
        def drawn(known, day=DAY):
            return next(c.canonical_id for c in self.arrange(known=known, day=day) if c.lane == "random check")
        usual = drawn(self.known)
        self.assertEqual(drawn({k: 1.0 if k == usual else v for k, v in self.known.items()}), usual)
        self.assertGreater(len({drawn(self.known, DAY + timedelta(days=i)) for i in range(12)}), 6)

    def test_the_random_papers_stay_random_when_the_run_selects_again_among_the_claimed(self):
        """The claimed papers were mostly chosen by score. A fresh draw among them would follow the score."""
        self.papers = [candidate(f"p{i:04}", "recent" if i % 9 == 0 else "backlog") for i in range(2000)]
        self.known = {c.canonical_id: float(i * 37 % 100) for i, c in enumerate(self.papers)}
        self.waited = dict.fromkeys(self.known, "2026-12-01")
        scores = []
        for i in range(12):
            plan = self.arrange(day=DAY + timedelta(days=i))[:300]
            again = Q.arrange([], [replace(c, lane="") for c in reversed(plan)], self.known, self.waited, DAY + timedelta(days=i))
            picks = [[c.canonical_id for c in order[:80] if c.lane == "random check"] for order in (plan, again)]
            self.assertEqual(picks[0], picks[1])
            scores += [self.known[k] for k in picks[1]]
        self.assertEqual(len(scores), 48)
        self.assertTrue(30 < sum(scores) / 48 < 60, sum(scores) / 48)

    def test_a_paper_without_a_score_is_neither_first_nor_last(self):
        self.papers = [candidate(f"p{i}", "backlog") for i in range(9)]
        self.known = {f"p{i}": 10.0 * i + 15 for i in range(8)}          # 15 to 85, and p8 has none.
        self.waited = dict.fromkeys((c.canonical_id for c in self.papers), "2026-12-01")
        order = [c.canonical_id for c in self.arrange()]
        self.assertEqual(order, ["p7", "p6", "p5", "p4", "p8", "p3", "p2", "p1", "p0"])

    def test_too_few_scores_are_an_error_not_an_order(self):
        with self.assertRaises(ValueError):
            self.arrange(known=dict(list(self.known.items())[:59]))

    def test_with_only_priority_papers_nothing_fails(self):
        first = self.papers[:3]
        self.papers = []
        self.assertEqual(self.arrange(first), first)
        order = Selection().select(papers={"agent_memory": Selection.papers["agent_memory"][-2:]})
        self.assertEqual([c.lane for c in order], ["fresh Tier 1"] * 2)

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


def paper(key, **options):
    return priority.paper(key, **options)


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
        record = order[3].to_dict()      # Committed to the public repository, so without the score.
        self.assertEqual(record["lane"], "best of the others")
        self.assertNotIn(95.0, record.values())

    def test_a_paid_first_review_and_an_overdue_tier_1_paper_come_first(self):
        from paper_scout import operational_run
        real = operational_run.retry_state

        def deferred(canonical_id, prior, *args, **kwargs):
            state = real(canonical_id, [], *args, **kwargs)
            return replace(state, reason="adjudication_deferred") if prior else state
        late = paper("core-late", title="Agentic Memory late", seen="2026-10-13 12:00:00", published="2026-10-11")
        stored = {"old3": [{"assessed_at": "2026-10-14T00:00:00+00:00", "execution": {"outcome": "adjudication_deferred"}}]}
        real_select = priority.automatic.AutomaticSelection.select
        with patch.object(operational_run, "retry_state", side_effect=deferred), \
             patch.object(priority.automatic.AutomaticSelection, "select", lambda case, papers, **options:
                          real_select(case, papers, stored=stored, **options)):
            order = self.select(papers={"agent_memory": [*self.papers["agent_memory"], late]})
        self.assertEqual([c.canonical_id for c in order[:4]], ["old3", "core-b", "core-a", "core-late"])
        self.assertEqual([c.lane for c in order[:4]], ["second review"] + ["fresh Tier 1"] * 3)
        self.assertTrue(order[3].core_debt)

    def test_a_deadline_counts_for_every_copy_of_a_manuscript(self):
        """One copy looks unremarkable, the other one is Tier 1. Whichever is walked carries the deadline."""
        filler = self.papers["agent_memory"][:6]
        plain = replace(paper("twin-a", title="Something else"), doi="10.1000/twin")
        core = replace(paper("twin-b", title="Agentic Memory twin"), doi="10.1000/twin")
        for tracks in ([plain, core], [core, plain]):
            order = self.select(papers={"agent_memory": [*filler, tracks[0]], "engram": [tracks[1]]})
            self.assertEqual(sum(c.canonical_id.startswith("twin") for c in order), 1)
            self.assertEqual((order[0].canonical_id, order[0].fresh_core), (tracks[1].canonical_id, True))   # Engram goes first that day.
            self.assertGreater(order[0].core_wait_seconds, 0)

    def test_of_two_copies_the_one_with_the_deadline_keeps_the_turn(self):
        def copy(key, **changes):
            return replace(candidate(key), identities=("canonical:" + key, "arxiv:2610.1"), **changes)
        plain, core = copy("a", queue="backlog"), copy("b", fresh_core=True, core_wait_seconds=5.0)
        rest = [candidate("c"), candidate("d")]
        with patch.object(Q, "totals", return_value={"c": 60.0, "d": 70.0}), patch.object(Q, "turns_done", return_value=0):
            from paper_scout.operational_run import _interest_order
            order = _interest_order({"x": [("2026-10-01", plain)], "y": [("2026-10-15", c) for c in (core, *rest)]},
                                    ["x", "y"], {}, {}, None, DAY, 9)
        self.assertEqual([c.canonical_id for c in order][:1], ["b"])

    def test_the_page_learns_the_queue_of_every_paper(self):
        publication = {}
        with patch("paper_scout.operational_run.SemanticScreen") as screen, patch.object(Q, "enabled", return_value=True), \
             patch.object(Q, "totals", return_value=self.known):
            screen.return_value.classify.return_value = SimpleNamespace(decision="relevant", score=96, tags=["Agentic AI"])
            priority.automatic.AutomaticSelection().select(self.papers, screen_automatic=True, walk_limit=2, publication=publication)
        self.assertEqual({k[1]: v["queue"] for k, v in publication.items() if k[1] in ("broad0", "old0")}, {"broad0": "recent", "old0": "backlog"})

    def test_a_second_run_of_the_day_goes_on_in_the_pattern(self):
        with patch.object(Q, "turns_done", return_value=15) as done:
            order = self.select()
        self.assertEqual(done.call_args.args[1], date(2026, 10, 16))
        self.assertEqual([c.lane for c in order[2:7]], ["random check", "new, high interest", "best of the others", "new, high interest", "longest wait"])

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
        same["engram"].append(replace(paper("another-name", title="Broad paper number 5"), arxiv_id="2610.00001"))
        order = self.select(papers=same)
        self.assertEqual(sum(c.canonical_id in ("broad5", "another-name") for c in order), 1)
        self.assertEqual(len(order), len({c.canonical_id for c in order}))
        self.assertEqual(max(Counter(c.track for c in self.select(limit=3)).values()), 3)


class Walk(unittest.TestCase):
    def test_the_walk_keeps_the_order_and_counts_the_lanes(self):
        h = operational_tests.AcquisitionWalk()
        done = lambda: h.fake_assessment("success", gemini=1, openrouter=1, cost=0.03, status="pass")
        nominees = [replace(h.nominee("t", i, str(i)), queue=q, lane="best of the others")
                    for i, q in enumerate(["recent", "recent", "backlog", "recent", "backlog"])]
        metrics, _, seen, _ = h.walk(nominees, {str(i): done() for i in range(5)}, budget=RunBudget())
        self.assertEqual(seen, ["0", "1", "2", "3", "4"])
        self.assertEqual(metrics.to_dict()["assessment"]["attempts_by_lane"], {"best of the others": 5})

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
        # Scored under the library key of another copy.
        self.assertEqual(Q.score_of(candidate("title:y", identities=("canonical:title:y", "canonical:doi:10.1/x")), known), known["doi:10.1/x"])

    def test_votes_and_the_penalty_count_as_on_the_page(self):
        item = dict(topic="World models", second="none", terms_only=False, idea="x", relevance=80, novelty=70, transfer=60,
                    connection=40, opportunity=80, credibility=60, impact=50)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "state.sqlite3"
            with closing(sqlite3.connect(path)) as db, db:
                db.execute("CREATE TABLE interest_scores_v1(paper,version,step,day,reference,result)")
                db.execute("CREATE TABLE attention_samples(canonical_key,signal,value)")
                db.execute("INSERT INTO attention_samples VALUES('voted','hf_upvotes',500)")
                db.executemany("INSERT INTO interest_scores_v1 VALUES(?,?,'score','2026-12-28','r',?)", [
                    (k, interest.VERSION, json.dumps(item | dict(terms_only=k == "terms"))) for k in ("plain", "voted", "terms")])
            known = Q.totals(path)
        self.assertGreater(known["voted"], known["plain"])
        self.assertAlmostEqual(known["plain"] - known["terms"], interest.TERMS_PENALTY)

    def test_earlier_paid_reviews_of_the_day_are_counted(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "state.sqlite3"
            with closing(sqlite3.connect(path)) as db, db:
                self.assertEqual(Q.turns_done(path, DAY), 0)
                db.execute("CREATE TABLE operational_daily_budget(day,attempts)")
                self.assertEqual(Q.turns_done(path, DAY), 0)
                db.execute("INSERT INTO operational_daily_budget VALUES(?,37)", (DAY.isoformat(),))
            self.assertEqual(Q.turns_done(path, DAY), 37)


if __name__ == "__main__":
    unittest.main()
