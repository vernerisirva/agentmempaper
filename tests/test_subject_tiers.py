from copy import deepcopy
from datetime import date, timedelta
import unittest

from paper_scout import reading
from paper_scout.subject_tiers import classify, is_fresh, ordered


DAY = date(2026, 12, 19)


def paper(key, tier=1, priority=2, published=DAY, seen=DAY, **kwargs):
    return dict(detail=str(key), tier=tier, priority=priority, topics=[],
                published=published.isoformat() if published else "",
                seen=seen.isoformat() if seen else "", **kwargs)


class SubjectTierTests(unittest.TestCase):
    def test_future_work_is_not_a_current_contribution(self):
        self.assertEqual(classify("Deep research agents", "In future work we investigate agent memory.",
                                  ["Agentic memory"])["tier"], 2)

    def test_core_directions_and_neighbouring_fields(self):
        examples = {
            1: ["Self‑evolving agents", "LLM agents with episodic memory", "Memory for AI agents",
                "Learning from past experiences", "Knowledge supersession for dialogue",
                "Long-term agent adaptation", "Self-improvement of LLMs"],
            2: ["Reinforcement learning", "Continual learning for vision",
                "Evaluating deep research agents", "Benchmark for LLM agents"],
            3: ["LLM reasoning and post-training", "Mechanistic interpretability",
                "A tool for browser agents", "Interdisciplinary study of AI"],
        }
        for tier, titles in examples.items():
            for title in titles:
                with self.subTest(title=title):
                    result = classify(title, "", [])
                    self.assertEqual(tier, result["tier"])
                    self.assertTrue(result["tier_reasons"])

    def test_core_tag_or_incidental_mention_alone_is_insufficient(self):
        texts = [
            "Related work includes long-term agent adaptation and agentic memory.",
            "We build a web crawler inspired by self-improving agents.",
            "We evaluate parsing. A future use case is agent memory.",
            "We propose a metric for tasks such as learning from experience.",
            "We present a token budget policy using agentic memory as an example.",
            "We introduce a new algorithm for tokenization, unlike prior work in agentic memory.",
            "We present a technique to reduce agent memory footprint.",
        ]
        for text in texts:
            with self.subTest(text=text):
                result = classify("Fast inference", text, ["Agentic memory", "Self-improving AI"])
                self.assertEqual(3, result["tier"])
        self.assertEqual(3, classify(None, None, None)["tier"])
        self.assertEqual(3, classify("Episodic memory in neuroscience", "", [])["tier"])
        self.assertEqual(2, classify("An empirical study", "", ["Deep research", "Agentic memory"])["tier"])

    def test_contextual_memory_title_needs_an_actor_and_a_topic(self):
        headline = "Selective memory intervention"
        abstract = "Long-horizon language agents reuse past strategies."
        self.assertEqual(3, classify(headline, "", ["Agentic memory"])["tier"])
        self.assertEqual(3, classify(headline, abstract, [])["tier"])
        self.assertEqual(1, classify(headline, abstract, ["Agentic memory"])["tier"])

    def test_multiple_directions_preserve_reading_priority(self):
        title = "A benchmark for LLM agents learning from prior experience"
        abstract = "We study knowledge supersession in long-term agent adaptation."
        topics = ["Reinforcement learning", "Agentic AI"]
        before = reading.recommend(title, abstract, topics)
        tier = classify(title, abstract, topics)
        self.assertEqual(1, tier["tier"])
        self.assertEqual(3, len(tier["tier_reasons"]))
        self.assertIn("Knowledge supersession", " ".join(tier["tier_reasons"]))
        self.assertNotIn("priority", tier)
        self.assertEqual(before, reading.recommend(title, abstract, topics))
        self.assertEqual(tier, classify(title, abstract, reversed(topics)))
        self.assertEqual(1, classify("Reinforcement learning", "We propose a new architecture "
                                    "for agentic memory.", ["Continual learning"])["tier"])


class ProcessingOrderTests(unittest.TestCase):
    def test_publication_age_and_discovery_age_are_independent(self):
        for days, expected in ((-1, False), (0, True), (6, True), (7, False), (99, False)):
            self.assertEqual(expected, is_fresh(paper(1, published=DAY-timedelta(days=days)), DAY))
        for invalid in ("", "unknown", "2026-99-99", None):
            self.assertFalse(is_fresh(dict(published=invalid), DAY))
        fresh = paper("recent", seen=DAY-timedelta(days=2))
        fresh_today = paper("new")
        # A recently discovered old publication remains in the historical lane.
        history = paper("old", priority=0, published=date(2020, 1, 1), emerging=True)
        self.assertEqual([fresh, fresh_today], ordered([history, fresh_today, fresh], DAY, 2))
        self.assertEqual([history], ordered([history], DAY, 1))

    def test_fresh_core_protection_and_borrowing(self):
        core = [paper(f"core{i}") for i in range(20)]
        due = [paper(f"due{i}", tier=2, seen=DAY-timedelta(days=2)) for i in range(20)]
        old = [paper(f"old{i}", tier=1, priority=0, published=date(2019, 1, 1)) for i in range(200)]
        rows = old + core + due
        before = deepcopy(rows)
        chosen = ordered(rows, DAY, 10)
        self.assertEqual(6, sum(r in core for r in chosen))
        self.assertEqual(3, sum(r in due for r in chosen))
        self.assertEqual(1, sum(r in old for r in chosen))
        self.assertEqual(before, rows)
        self.assertEqual(chosen, ordered(reversed(rows), DAY, 10))
        self.assertEqual(len(rows), len({r["detail"] for r in ordered(rows, DAY, 500)}))
        self.assertEqual(10, len(ordered(core, DAY, 10)))
        self.assertEqual(10, len(ordered(old, DAY, 10)))
        self.assertEqual(9, sum(r in core for r in ordered(core + old, DAY, 10)))

    def test_aging_and_starvation_protection_under_saturation(self):
        old = paper("waiting", tier=3, priority=4, published=date(2024, 1, 1),
                    seen=DAY-timedelta(days=40))
        # Even with one slot daily, old low-priority work eventually gets a turn.
        days = []
        for delta in range(10):
            now = DAY + timedelta(days=delta)
            new = paper("new", published=now, seen=now)
            recent_backfill = paper("other", published=date(2020, 1, 1), seen=now)
            days += ordered([new, recent_backfill, old], now, 1)
        self.assertEqual(1, days.count(old))
        self.assertEqual(9, sum(p["detail"] == "new" for p in days))
        aged = DAY - timedelta(days=6)
        waiting = paper("aged", tier=3, priority=4, published=aged, seen=aged)
        self.assertIn(waiting, ordered([waiting] + [paper(i) for i in range(10)], DAY, 10))

    def test_explicit_elevations_ignore_popularity_and_verdicts(self):
        plain = paper("plain", tier=2, priority=1, citations=500, status="screened")
        emerging = paper("new", tier=2, priority=4, emerging=True)
        essential = paper("important", tier=2, priority=0)
        rows = [plain, emerging, essential]
        self.assertEqual([essential, emerging, plain], ordered(rows, DAY, 3))
        self.assertEqual([1, 4, 0], [p["priority"] for p in rows])
        self.assertEqual([2, 2, 2], [p["tier"] for p in rows])

    def test_only_unique_valid_papers_can_be_scheduled(self):
        self.assertEqual([], ordered([], DAY, 15))
        self.assertEqual([], ordered([paper(1)], DAY, 0))
        for cohort in ([paper(0), paper(0)], [paper("x", True)], [paper(1, 4)],
                       [paper(0, priority=5)], [paper("", 2)]):
            with self.assertRaises(ValueError):
                ordered(cohort, DAY, 1)
        for limit in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                ordered([paper("x")], DAY, limit)
