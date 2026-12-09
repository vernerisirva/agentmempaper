"""The workflow run summary must stay under GitHub's 1 MiB step-summary limit.

The 9 December 2026 runs wrote 5.1 and 5.6 MB, so GitHub dropped the whole summary.
"""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GITHUB_LIMIT = 1024 * 1024


def load():
    spec = importlib.util.spec_from_file_location(
        "write_run_summary", ROOT / ".github" / "scripts" / "write_run_summary.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RunSummary(unittest.TestCase):
    def setUp(self):
        self.module = load()

    def fixture(self, tmp: Path) -> None:
        reports = tmp / "reports" / "paper_scout"
        reports.mkdir(parents=True)
        nominee = {"canonical_id": "arxiv:2612.00001", "title": "x" * 200,
                   "selection": {"reason": "never_assessed"}}
        for day in range(1, 61):
            payload = {"assessment": {"papers_attempted": day},
                       "selection": {"tracks": {"agent_memory": {"eligible": day,
                                                                 "nominated": [nominee] * 300}}}}
            (reports / f"operational-metrics-2026-10-{day:02d}-{1000 + day}-1.json").write_text(
                json.dumps(payload))
        current = {"assessment": {"papers_attempted": 50},
                   "budget": {"openrouter_ceiling_usd": 1.0, "daily_attempt_limit": 50},
                   "selection": {"tracks": {"agent_memory": {"eligible": 102,
                                                             "nominated": [nominee] * 3000}}}}
        (reports / "operational-metrics-2026-12-09-777-1.json").write_text(json.dumps(current))
        for index in range(20):
            (tmp / f"step-{index:02d}.log").write_text(f"start {index}\n" + "y" * 500_000
                                                     + f"\nend {index}\n")

    def test_summary_is_bounded_and_keeps_this_runs_counters(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            text = self.module.build(root, "777", "1")
        size = len(text.encode("utf-8"))
        self.assertLessEqual(size, self.module.MAX_TOTAL)
        self.assertLess(size, GITHUB_LIMIT // 2, "leave room for the other summary sections")
        self.assertIn("operational-metrics-2026-12-09-777-1.json", text)
        self.assertIn('"openrouter_ceiling_usd": 1.0', text)
        self.assertIn('"eligible": 102', text)
        self.assertIn("<3000 entries; see the committed report>", text)
        # Earlier runs' files are history, not this run.
        self.assertNotIn("operational-metrics-2026-10-", text)
        # Log tails keep the end of each log, where failures are reported.
        self.assertIn("end 0", text)
        self.assertIn("further logs omitted", text)

    def test_a_run_without_assessment_says_so(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = self.module.build(Path(tmp), "999", "1")
        self.assertIn("assessment stage did not run", text)

    def test_the_committed_reports_produce_a_summary_within_the_limit(self):
        files = sorted((ROOT / "reports" / "paper_scout").glob("operational-metrics-*-*-*.json"))
        if not files:
            self.skipTest("no committed run-scoped metrics")
        run_id, attempt = files[-1].stem.rsplit("-", 2)[-2:]
        text = self.module.build(ROOT, run_id, attempt)
        self.assertLess(len(text.encode("utf-8")), GITHUB_LIMIT // 2)
        self.assertIn(files[-1].name, text)


if __name__ == "__main__":
    unittest.main()
