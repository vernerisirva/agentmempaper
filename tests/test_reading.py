import inspect
import unittest

from paper_scout import reading
from paper_scout.research import settings


class ReadingTests(unittest.TestCase):
    def test_feed_labels_and_specific_questions(self):
        for topic in settings()["topics"]:
            row = reading.recommend("", None, [topic])
            self.assertEqual(len(row["topics"]), 1, topic)
            self.assertIn(row["topics"][0], reading.DIRECTIONS)
            self.assertTrue(row["opportunity"].endswith("?"))
        row = reading.recommend("A benchmark for LLM agents learning from past experience",
                                "Knowledge supersession in long-term agent adaptation.", ["Agentic AI"])
        self.assertEqual(set(row["topics"]), {"Learning from experience", "Agent evaluation",
                                              "Knowledge supersession", "Long-term agent adaptation",
                                              "Agentic AI"})
        row = reading.recommend("A case study", "Knowledge supersession in agents.", ["Agentic AI"])
        self.assertIn("obsolete", row["opportunity"])

    def test_qualitative_bands_and_explanations(self):
        examples = [
            ("Self‑evolving agents with episodic memory", "Negative results from an ablation.", []),
            ("Agent memory", "", ["Agentic memory", "Agentic AI"]),
            ("Action policy", "We propose a new method.", ["Reinforcement learning"]),
            ("An introduction to software", "", ["Agentic AI"]),
            ("Memory-efficient GPU kernels", "Highly cited. Passed AI screen.", ["Unknown"]),
        ]
        self.assertEqual(len(reading.PRIORITIES), len(examples))
        for band, inputs in enumerate(examples):
            decision = reading.recommend(*inputs)
            self.assertEqual(decision["priority"], band, decision)
            self.assertTrue(all(decision[k] for k in ("reading", "opportunity", "relevance", "reasons")))
        self.assertIn("Check prior work", " ".join(reading.recommend(*examples[2])["reasons"]))

    def test_no_review_attention_or_citation_inputs(self):
        self.assertEqual(list(inspect.signature(reading.recommend).parameters),
                         ["title", "abstract", "topics"])
        before = reading.recommend("LLM reasoning", "", ["LLM training and reasoning"])
        after = reading.recommend("LLM reasoning", "100 citations. Trending. Unverified.",
                                  ["LLM training and reasoning", "LLM training and reasoning"])
        self.assertEqual(before, after)
        self.assertEqual(after["topics"], ["LLM reasoning and training"])

    def test_abstract_only_and_hype_cannot_be_essential(self):
        row = reading.recommend("A novel method", "Benchmark for agents with episodic memory.", [])
        self.assertGreater(row["priority"], 0)
        self.assertEqual(reading.recommend(None, "", None)["priority"], 4)
        row = reading.recommend("Agentic memory", "Continual learning and an ablation.", ["Agentic AI"])
        self.assertEqual(row["priority"], 1)


class AllocationSimulationTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(detail=str(i), queue="backlog" if i < 50 else "recent",
                          seen=f"2026-01-{i % 25 + 1:02d}", priority=4) for i in range(100)]
        self.rows[0]["seen"] = "2024-12-01"

    def test_stratified_audits_share_age_and_reproducibility(self):
        plan = reading.simulate_verification(self.rows, 40, seed=3)
        self.assertEqual(plan, reading.simulate_verification(reversed(self.rows), 40, seed=3))
        self.assertEqual(len(plan), 40)
        self.assertEqual(len(dict(plan)), 40)
        self.assertEqual(sum(int(i) < 50 for i, _ in plan), 10)
        self.assertEqual(sum(r == "audit" for _, r in plan), 4)
        self.assertIn("0", dict(plan))
        before = [i for i, reason in plan if reason == "audit"]
        for row in self.rows:
            row.update(nominated=True, priority=0)
        after = reading.simulate_verification(self.rows, 40, seed=3)
        self.assertEqual(before, [i for i, reason in after if reason == "audit"])
        self.assertNotEqual(after, reading.simulate_verification(self.rows, 40, seed=4))

    def test_nominations_concerns_and_unused_capacity(self):
        recent = self.rows[50:]
        recent[8].update(nominated=True, queue="trending")
        recent[9].update(contradiction=True)
        recent[10].update(surprising=True)
        recent[11].update(breakthrough=True)
        recent[12].update(priority=0)
        self.assertEqual(reading.simulate_verification(recent, 5, seed=3),
                         [("58", "nominated"), ("59", "contradiction"), ("60", "surprising"),
                          ("61", "breakthrough"), ("62", "priority")])
        self.assertEqual(len(reading.simulate_verification(self.rows[:6], 12, seed=2)), 6)
        self.assertEqual(len(reading.simulate_verification(self.rows[48:], 20, seed=2)), 20)
        self.assertEqual(reading.simulate_verification(self.rows, 0, seed=0), [])

    def test_require_eligible_deduplicated_rows(self):
        for cohort in (self.rows * 2, [dict(self.rows[0], queue=None)]):
            with self.assertRaises(ValueError):
                reading.simulate_verification(cohort, 20, seed=1)
