"""Queue-only tests, including the second pass over reserved identities."""
from dataclasses import replace
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from datetime import UTC, datetime

from paper_scout.operational_run import _priority_order, _without_fresh_priority
from paper_scout.site import LibraryPaper
import test_automatic_assessment as automatic


def paper(key, *, seen="2026-10-15 17:00:00", published="2026-10-14", summary="", title=None):
    return LibraryPaper(canonical_id=key, title=title or key, authors=[], abstract_summary=summary,
                        reason="", score=99, decision="relevant", tags=[], source="arxiv",
                        source_id=key, doi=None, arxiv_id=None, semantic_scholar_id=None,
                        openalex_id=None, url=None, published_date=published,
                        first_seen_at=seen, last_seen_at=seen, notified_at=None, notified_date=None,
                        original_publication=published)


class ScientificPriority(unittest.TestCase):
    def select(self, papers, limit=600, manual=None):
        def match(x):
            return SimpleNamespace(decision="relevant", score=66 if x.source_id.startswith("core") else 96,
                                   tags=["Continual learning"] if x.source_id.startswith("core") else ["Agentic AI"])
        with patch("paper_scout.operational_run.SemanticScreen") as screen:
            screen.return_value.classify.side_effect = match
            return automatic.AutomaticSelection().select(papers, screen_automatic=True, walk_limit=limit, reviewed_ids=manual)[0]

    def test_real_abstract_core_survives_cut_and_reselection(self):
        core = paper("core", summary="We introduce a new algorithm for agentic memory.")
        pool = [paper("broad"), paper("other", seen="2026-10-12 01:00:00"), core]
        for limit in (1, 2, 3):
            result = self.select({"t": pool}, limit)
            self.assertEqual(result[0].canonical_id, "core")
            self.assertFalse(result[0].fresh_priority)
            self.assertTrue(result[0].to_dict()["fresh_core"])
        with patch("paper_scout.daily_budget.assessment_claims", return_value=(set(), {"canonical:core", "canonical:broad"})):
            result = self.select({"agent_memory": pool}, 2)
            self.assertEqual([x.canonical_id for x in result], ["core", "broad"])

    def test_precise_dates_and_verified_age_only(self):
        core = paper("core", title="Agentic Memory", summary=None)
        self.assertTrue(self.select({"t": [core]})[0].fresh_core)
        for change in (dict(first_seen_at="2026-10-15"), dict(first_seen_at="2026-10-16 01:00:00"),
                       dict(first_seen_at="2026-10-13 23:59:59"), dict(original_publication=None),
                       dict(original_publication="2026-10"), dict(original_publication="2026-10-16"),
                       dict(arxiv_id="2601.12345"), dict(original_publication="2026-02-01")):
            with self.subTest(change=change):
                self.assertFalse(self.select({"t": [replace(core, **change)]})[0].fresh_core)
        self.assertFalse(self.select({"t": [core]}, manual=frozenset({"core"}))[0].fresh_core)

    def test_deadlines_deferrals_overflow_and_peer_floor(self):
        group = [paper("core"+str(i), title="Agentic Memory "+str(i), seen=f"2026-10-14 0{i}:00:00")
                 for i in reversed(range(5))]
        ordinary = [paper("ordinary"+str(i)) for i in range(3)]
        result = self.select({"x": ordinary, "y": group})
        self.assertEqual([p.canonical_id for p in result], ["core0","core1","ordinary0","core2","core3",
                                                          "ordinary1","core4","ordinary2"])
        deferred = replace(result[-1], retry=replace(result[-1].retry, reason="adjudication_deferred"))
        self.assertEqual(_priority_order([*result[:-1],deferred])[0], deferred)
        self.assertEqual(_priority_order(result), result)
        self.assertEqual(len(self.select({"t": group})), 5)

    def test_newest_core_gets_one_turn_and_backlog_stays_separate(self):
        group = [paper("core"+str(i), title="Agentic Memory "+str(i)) for i in range(2)]
        pool = group + [paper("one"),paper("two"),paper("old", published="2026-01-03")]
        result = self.select({"t": pool})
        self.assertEqual([x.canonical_id for x in result], ["old","core0","one","two","core1"])
        self.assertEqual(result[0].queue, "backlog")


    def test_deadline_uses_earliest_alias_across_bridging_records(self):
        observations = [(("a", "b"), "2026-10-14 18:00:00"),
                        (("c", "d"), "2026-10-15 19:00:00"),
                        (("b", "c"), "2026-10-15 20:00:00")]
        times = {}
        self.assertEqual(_without_fresh_priority(observations, datetime(2026, 10, 16, tzinfo=UTC), times), set())
        self.assertEqual(times, dict.fromkeys("abcd", datetime(2026, 10, 14, 18, tzinfo=UTC)))
