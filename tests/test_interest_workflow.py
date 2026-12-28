"""Fixed properties of the reading list workflow: who may spend, write and deploy, and in what order."""
from datetime import timedelta
from pathlib import Path
import unittest

import yaml

from paper_scout import interest_budget, interest_reviewed

PATH = Path(__file__).parent.parent / ".github/workflows/interest-feed.yml"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.text = PATH.read_text()
        self.flow = yaml.safe_load(self.text)
        self.jobs = self.flow["jobs"]

    def steps(self, job):
        return self.jobs[job]["steps"]

    def test_it_shares_the_one_state_lock(self):
        main = yaml.safe_load((PATH.parent / "paper-scout.yml").read_text())
        self.assertEqual(self.flow["concurrency"], main["concurrency"])

    def test_only_the_scoring_steps_see_a_provider_key_and_only_geminis(self):
        holders = [(job, step["name"]) for job in self.jobs for step in self.steps(job)
                   if any(k.endswith("_API_KEY") for k in step.get("env", {}))]
        self.assertEqual(holders, [("score", "Score, compare and explain"), ("score", "Add papers that are already reviewed")])
        for name in ("OPENAI_API_KEY", "secrets.OPENROUTER_API_KEY"):
            self.assertNotIn(name, self.text)

    def test_the_hold_is_saved_before_any_request_and_always_released(self):
        steps = {s.get("id"): (i, s) for i, s in enumerate(self.steps("score")) if s.get("id")}
        self.assertLess(steps["open"][0], steps["checkpoint"][0])
        self.assertLess(steps["checkpoint"][0], steps["score"][0])
        self.assertIn("paper_scout_state.py persist", steps["checkpoint"][1]["run"])
        self.assertEqual(steps["score"][1]["if"], "steps.checkpoint.outcome == 'success'")
        self.assertEqual(steps["final"][1]["if"], "always() && steps.checkpoint.outcome == 'success'")
        self.assertLess(steps["final"][1]["run"].index("close"), steps["final"][1]["run"].index("persist"))

    def test_the_reviewed_papers_cannot_keep_the_list_from_being_published(self):
        """A killed or slow process there leaves the job, and what the later jobs read, as the list left them."""
        steps = self.steps("score")
        place = next(i for i, s in enumerate(steps) if "interest_run reviewed" in s.get("run", ""))
        self.assertEqual((steps[place - 1]["id"], steps[place + 1]["id"]), ("score", "final"))
        self.assertEqual((steps[place]["if"], steps[place]["continue-on-error"]), ("steps.score.outcome == 'success'", True))
        self.assertEqual(self.jobs["score"]["outputs"]["scored"], "${{ steps.score.outcome }}")
        # A slow list, this step and eight minutes for all other steps fit into the job.
        limit = steps[place]["timeout-minutes"]
        self.assertLessEqual(interest_reviewed.LATE / 60 + limit + 8, self.jobs["score"]["timeout-minutes"])
        self.assertLess(interest_reviewed.TIME + 2 * 120, limit * 60)   # The last request can take two minutes, and a repeat as well.

    def test_a_failed_page_build_fails_the_job(self):
        run = next(s["run"] for s in self.steps("publish") if s.get("id") == "build")
        self.assertTrue(run.startswith("set -o pipefail"))

    def test_the_job_ends_before_its_hold_expires(self):
        self.assertLess(timedelta(minutes=self.jobs["score"]["timeout-minutes"]), interest_budget.LIFETIME)

    def test_spending_writing_and_deploying_are_separate_jobs(self):
        self.assertEqual(self.flow["permissions"], dict(contents="read"))
        self.assertNotIn("permissions", self.jobs["score"])
        self.assertEqual(self.jobs["publish"]["permissions"], dict(contents="write"))
        self.assertEqual(self.jobs["deploy"]["permissions"], dict(contents="read", actions="write"))
        self.assertIn("inputs\":{\"deploy_only\":\"true\",\"run_assessment\":\"false\"", self.text)

    def test_only_the_normal_daily_run_starts_it(self):
        self.assertIn("workflow_run.event == 'schedule'", self.jobs["score"]["if"])
        self.assertNotIn("display_title", self.jobs["score"]["if"])
        # GitHub sends no workflow_run event after a run that its own token dispatched (seen on
        # 22, 23 and 24 December 2026), so the clock's run has to ask for the list itself.
        main = yaml.safe_load((PATH.parent / "paper-scout.yml").read_text())["jobs"]
        job = main["reading-list"]
        self.assertEqual((job["needs"], job["permissions"]), (["claim", "scout"], dict(actions="write")))
        for part in ("!cancelled()", "inputs.trigger == 'clock'", "needs.claim.outputs.proceed == 'true'",
                     "github.run_attempt == 1"):
            self.assertIn(part, job["if"])
        self.assertEqual(len(job["steps"]), 1)
        self.assertIn("workflows/interest-feed.yml/dispatches", job["steps"][0]["run"])
        self.assertIn("for attempt in 1 2 3", job["steps"][0]["run"])
        self.assertIn("workflow_dispatch", self.flow[True])

    def test_only_the_reading_list_is_committed(self):
        run = next(s["run"] for s in self.steps("publish") if s.get("id") == "commit")
        self.assertIn("files=(docs/today.html docs/data/reading-list.json reports/paper_scout/interest-*.json)", run)
        self.assertEqual(run.count("git add"), 1)
        self.assertNotIn("--force", run)


if __name__ == "__main__":
    unittest.main()
