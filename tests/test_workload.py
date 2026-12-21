"""Report triggers and purposes separately. A daily total cannot certify cron."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

from paper_scout import workload
from paper_scout.coverage_operations import operations, render_operations
from test_coverage_operations import DAY, TODAY, flow, daily, run
from test_run_summary import load


class WorkloadTests(unittest.TestCase):
    def env(self, event="schedule", purpose="science", attempt="1"):
        return dict(GITHUB_ACTIONS="true", GITHUB_EVENT_NAME=event, GITHUB_RUN_ID="101",
                    GITHUB_RUN_ATTEMPT=attempt, PAPER_SCOUT_WORKLOAD=purpose)

    def test_event_and_purpose_are_separate(self):
        for event, purpose, label in [
            ("schedule", "science", "Scheduled · Scientific assessment"),
            ("schedule", "backfill", "Scheduled · Backfill"),
            ("workflow_dispatch", "science", "Manual dispatch · Scientific assessment"),
            ("workflow_dispatch", "experiment", "Manual dispatch · Experimental"),
            ("workflow_run", "preliminary", "Workflow follow-up · Recurring preliminary reviews"),
            ("workflow_dispatch", "recovery", "Manual dispatch · Recovery"),
            ("workflow_dispatch", "discovery", "Manual dispatch · Discovery only"),
            ("workflow_dispatch", "deploy", "Manual dispatch · Deployment only"),
        ]:
            with self.subTest(label=label), patch.dict(os.environ, self.env(event, purpose), clear=True):
                self.assertIn(label, workload.summary())
                self.assertIn("Run 101, attempt 1", workload.summary())
        self.assertEqual(workload.current(dict(PAPER_SCOUT_WORKLOAD="recovery")),
                         dict(event="local", purpose="recovery"))

    def test_reruns_and_invalid_events_cannot_pass_as_scheduled(self):
        self.assertIn("Rerun", workload.label(workload.current(self.env(attempt="2"))))
        for env in [self.env("pull_request"), self.env(attempt=""), self.env(attempt="-2"),
                    dict(self.env(), GITHUB_RUN_ID="bad"), dict(self.env(), GITHUB_ACTIONS="false")]:
            self.assertNotEqual(workload.current(env)["event"], "schedule")

    def test_mixed_day_and_untrusted_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for i, origin in enumerate([
                    workload.current(self.env()), workload.current(self.env("workflow_dispatch", "recovery")),
                    dict(event="local", purpose="recovery"), dict(event="schedule", purpose="science",
                    run_id="<script>PRIVATE", attempt="1")]):
                suffix = ["101-1", "101-2", "local-operator-1", "106-1"][i]
                if i == 1:
                    origin["attempt"] = "2"
                record = run(str(10+i), prior=i*3)
                record["origin"] = dict(origin, ignored="PRIVATE")
                (root / f"operational-metrics-{DAY}-{suffix}.json").write_text(json.dumps(record))
            rows = daily([dict(flow(), run_id=str(i)) for i in range(4)], {DAY: 12})
            result = operations(rows, TODAY, [], root)
            public = render_operations(result)["workloads"]
        self.assertEqual(result["days"][0]["completed"], 8)
        self.assertIn("Scheduled · Scientific assessment", public)
        self.assertIn("Rerun of manual dispatch event · Recovery", public)
        self.assertIn("Local · Recovery", public)
        self.assertIn("Unknown trigger", public)
        self.assertNotIn("PRIVATE", public + json.dumps(result))

    def test_history_is_matched_by_full_filename_and_attempt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            filename = f"operational-metrics-{DAY}-101-1.json"
            report = root / filename
            report.write_text(json.dumps(run()))
            rows = daily([flow()], {DAY: 3})
            index = root / "verified-workloads.json"
            for value, expected in [(None,"unknown"), (self.env(),"unknown"),
                                    (workload.current(self.env(attempt="2")),"unknown"),
                                    (workload.current(self.env()),"schedule")]:
                index.write_text(json.dumps({filename:value}))
                data = operations(rows, TODAY, [], root)
                self.assertEqual(data["days"][0]["workloads"][0]["origin"]["event"], expected)
            report.write_text(json.dumps(dict(run(), origin=workload.current(self.env("workflow_dispatch","experiment")))))
            self.assertEqual(operations(rows, TODAY, [], root)["days"], [])

    def test_cancelled_execution_with_missing_metrics_is_not_an_assertion_of_zero(self):
        env = dict(self.env(), ASSESS_OUTCOME="cancelled")
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, env, clear=True):
            text = load().build(Path(tmp), "101", "1")
            self.assertIn("Scheduled · Scientific assessment", text)
            self.assertIn("metrics missing", text)
            self.assertNotIn("assessment stage did not run", text)

    def test_summary_from_outside_checkout_without_pythonpath(self):
        script = Path(__file__).resolve().parents[1] / ".github/scripts/write_run_summary.py"
        with tempfile.TemporaryDirectory() as tmp:
            text = subprocess.check_output([sys.executable, str(script)], cwd=tmp, text=True, env=self.env())
        self.assertIn("Scheduled · Scientific assessment", text)

    def test_experimental_flow_cannot_displace_a_scientific_observation(self):
        pilot = dict(flow(), origin=workload.current(self.env("workflow_dispatch", "experiment")),
                     backlog_after=0, completed_assessments=31)
        self.assertEqual(daily([pilot, flow()], {DAY: 3}), daily([flow()], {DAY: 3}))
        self.assertEqual(daily([pilot], {}), [])

    def test_workflows_declare_purpose_without_changing_permission_to_assess(self):
        def job(name):
            path = Path(".github/workflows") / (name + ".yml")
            jobs = yaml.load(path.read_text(), Loader=yaml.BaseLoader)["jobs"]
            return jobs["scout"] if "scout" in jobs else next(iter(jobs.values()))
        science = job("paper-scout")
        self.assertIn("github.event_name == 'schedule'", science["env"]["PAPER_SCOUT_WORKLOAD"])
        self.assertIn("inputs.recovery", science["env"]["PAPER_SCOUT_WORKLOAD"])
        self.assertEqual(science["env"]["RUN_ASSESSMENT"],
                         "${{ github.event_name == 'schedule' || inputs.trigger == 'clock' || inputs.run_assessment }}")
        self.assertEqual(job("paper-scout-backfill")["env"]["PAPER_SCOUT_WORKLOAD"], "backfill")
        pilot = job("research-pilot")["env"]["PAPER_SCOUT_WORKLOAD"]
        self.assertIn("github.event_name == 'workflow_run' && 'preliminary' || 'experiment'", pilot)
