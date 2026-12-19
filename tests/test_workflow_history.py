import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from paper_scout import workflow_history as history

STAMP = "2026-12-19T17:01:02Z"
SCOUT, BACKFILL, PILOT = history.WORKFLOWS


def outcome(name, result):
    if result in history.PENDING:
        return dict(name=name, status=result, conclusion=None)
    return dict(name=name, status="completed", conclusion=result)


def run(number=101, workflow=SCOUT, event="schedule", attempt=1, result="success"):
    return dict(id=number, head_branch="main", event=event, run_attempt=attempt,
                path=f".github/workflows/{workflow}", created_at=STAMP, updated_at=STAMP,
                actor={"login": "PRIVATE"}, display_title="PRIVATE", html_url="https://PRIVATE",
                **outcome("PRIVATE", result))


def jobs(source, name="scout", steps=()):
    return dict(jobs=[dict(run_id=source["id"], run_attempt=source["run_attempt"], steps=steps,
                          logs_url="PRIVATE", **outcome(name, source["conclusion"] or source["status"]))])


def collect(*sources):
    pages = []
    for workflow in history.WORKFLOWS:
        subset = [(r, j) for r, j in sources if r["path"].endswith("/" + workflow)]
        pages.append(dict(workflow_runs=[r for r, _ in subset]))
        pages.extend(j for _, j in subset if j is not None)
    with patch.object(history, "_api", side_effect=pages):
        return history.collect()


class WorkflowHistoryTest(unittest.TestCase):
    def test_follow_up_is_neither_a_manual_pilot_nor_scheduled_science(self):
        trial = run(workflow=PILOT, event="workflow_run", result="skipped")
        html = history.render(collect((trial, jobs(trial, name="pilot"))))
        self.assertIn("Workflow follow-up", html)
        self.assertIn("Preliminary follow-up", html)
        self.assertNotIn("Experimental pilot", html)

    def test_scheduled_cancellation_during_validation(self):
        r = run(result="cancelled")
        data = collect((r, jobs(r, steps=[
            outcome("Validate rules, idempotency, and live source payloads", "cancelled"),
            outcome("Bounded scientific assessment", "skipped"),
            outcome("Deploy to GitHub Pages", "skipped"),
            outcome("PRIVATE", "failure")])))
        first = data["runs"][0]
        self.assertEqual((first["result"], first["job"]), ("cancelled", "cancelled"))
        self.assertEqual((first["assessment"], first["publication"]), ("skipped", "skipped"))
        html = history.render(data)
        self.assertIn("Scheduled", html)
        self.assertIn("Cancelled", html)
        self.assertIn("Skipped", html)
        self.assertIn("0 failed, 1 cancelled and 0 skipped", html)
        self.assertNotIn("PRIVATE", html + json.dumps(data))

    def test_publication_cannot_hide_assessment_failure_or_turn_dispatch_into_schedule(self):
        r = run(result="failure")
        manual = run(102, event="workflow_dispatch")
        data = collect((r, jobs(r, steps=[
            outcome("Bounded scientific assessment", "success"),
            outcome("Check scientific assessment health", "failure"),
            outcome("Deploy to GitHub Pages", "success")])),
            (manual, jobs(manual, steps=[outcome("Bounded scientific assessment", "skipped"),
                                         outcome("Deploy to GitHub Pages", "success")])))
        deployed, failed = data["runs"]
        self.assertEqual((deployed["assessment"], deployed["publication"]), ("skipped", "success"))
        self.assertEqual((failed["result"], failed["health"], failed["publication"]),
                         ("failure", "failure", "success"))
        html = history.render(data)
        self.assertIn("Manual dispatch", html)
        self.assertIn("Failure", html)
        self.assertIn("1 failed, 0 cancelled and 0 skipped", html)

    def test_backfill_and_experiment_only_report_their_own_stages(self):
        b = run(104, BACKFILL)
        p = run(105, PILOT, "workflow_dispatch")
        data = collect((b, jobs(b, "backfill", [outcome("Publish recovery discoveries", "success")])),
                       (p, jobs(p, "pilot", [outcome("Review without scientific promotion", "failure")])))
        pilot, backfill = data["runs"]
        self.assertEqual((backfill["assessment"], backfill["publication"]), (None, "success"))
        self.assertEqual((pilot["assessment"], pilot["publication"]), ("failure", None))
        html = history.render(data)
        self.assertIn("Experimental pilot", html)
        self.assertIn("Backfill", html)
        self.assertIn("—", html)

    def test_missing_jobs_have_unknown_stages_and_reruns_are_explicit(self):
        first = run(attempt=2, result="skipped")
        second = run(102, event="workflow_dispatch", attempt=3, result="in_progress")
        data = collect((first, {"jobs": []}), (second, jobs(second)))
        self.assertEqual([r["result"] for r in data["runs"]], ["in_progress", "skipped"])
        self.assertTrue(all(r["assessment"] == "unknown" for r in data["runs"]))
        html = history.render(data)
        self.assertIn("Rerun of scheduled event", html)
        self.assertIn("Rerun of manual dispatch event", html)
        self.assertIn("In progress", html)
        self.assertIn("0 failed, 0 cancelled and 1 skipped", html)
        self.assertNotIn(">Scheduled<", html)
        self.assertIn("https://github.com/vernerisirva/agentmempaper/actions/runs/101/attempts/2", html)

    def test_no_pull_requests_other_branches_or_unrelated_workflows(self):
        self.assertEqual(collect((run(event="pull_request"), None),
                                 (dict(run(), head_branch="feature"), None))["runs"], [])
        with patch.object(history, "_api", return_value={"workflow_runs": [run(workflow=PILOT)]}):
            with self.assertRaises(ValueError):
                history.collect()

    def test_api_uses_only_bounded_public_run_and_attempt_endpoints(self):
        r = run(attempt=2)
        pages = [dict(workflow_runs=[r]), jobs(r), dict(workflow_runs=[]), dict(workflow_runs=[])]
        mocked = [subprocess.CompletedProcess([], 0, stdout=json.dumps(page)) for page in pages]
        with patch.object(subprocess, "run", side_effect=mocked) as request:
            history.collect()
        self.assertEqual(request.call_count, 4)
        for call in request.call_args_list:
            command, options = call.args[0], call.kwargs
            self.assertEqual(command[:-1], ["gh", "api", "--hostname", "github.com", "--method", "GET"])
            self.assertTrue(command[-1].startswith("repos/vernerisirva/agentmempaper/actions/"))
            self.assertIn("per_page=", command[-1])
            self.assertLessEqual(options["timeout"], 10)
            self.assertTrue(options["capture_output"] and options["check"])
        self.assertTrue(request.call_args_list[1].args[0][-1].endswith("runs/101/attempts/2/jobs?per_page=10"))
        with patch.object(history, "_api", return_value={"workflow_runs": [r] * 11}) as api:
            with self.assertRaises(ValueError):
                history.collect()
            api.assert_called_once()

    def test_expired_collection_deadline_stops_before_request(self):
        with patch.object(subprocess, "run") as request, patch.object(history.time, "monotonic", return_value=61):
            with self.assertRaises(TimeoutError):
                history._api("unused", deadline=60)
            request.assert_not_called()

    def test_partial_or_malformed_response_keeps_old_snapshot_and_never_prints_payloads(self):
        r = run()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "snapshot.json"
            previous = json.dumps(collect((r, jobs(r))))
            path.write_text(previous)
            for failure in [subprocess.TimeoutExpired("PRIVATE", 10), ValueError("PRIVATE"),
                            {"jobs": [dict(jobs(r)["jobs"][0], run_attempt=3)]}, {}]:
                output = io.StringIO()
                with patch.object(history, "_api", side_effect=[dict(workflow_runs=[r]), failure]), \
                        redirect_stdout(output):
                    history.main(path)
                self.assertEqual(path.read_text(), previous)
                self.assertNotIn("PRIVATE", output.getvalue())

    def test_successful_snapshot_and_public_readback(self):
        r = run()
        pages = [dict(workflow_runs=[r]), jobs(r), dict(workflow_runs=[]), dict(workflow_runs=[])]
        with tempfile.TemporaryDirectory() as tmp, patch.object(history, "_api", side_effect=pages), \
                redirect_stdout(io.StringIO()):
            path = Path(tmp) / "reports" / "snapshot.json"
            self.assertIsNone(history.load(path))
            history.main(path)
            data = history.load(path)
            self.assertEqual(json.loads(path.read_text()), data)
            self.assertNotIn("PRIVATE", path.read_text())
            data["runs"][0]["html_url"] = "PRIVATE"
            path.write_text(json.dumps(data))
            self.assertNotIn("PRIVATE", json.dumps(history.load(path)))
            path.write_text("{}")
            self.assertIsNone(history.load(path))

    def test_untrusted_fields_are_never_rendered_or_used_in_gh_arguments(self):
        r = run()
        record = collect((r, jobs(r)))["runs"][0]
        for key in ("run_id", "event", "workflow", "created_at", "job", "attempt", "health", "result"):
            altered = dict(record, **{key: '"><script>alert(1)</script>'})
            html = history.render(dict(captured_at=STAMP, runs=[altered]))
            self.assertNotIn("<script>", html)
            self.assertIn("unavailable", html)
        for value in (True, -1, "123?PRIVATE"):
            with patch.object(history, "_api", return_value={"workflow_runs": [run(value)]}) as api:
                with self.assertRaises(ValueError):
                    history.collect()
                api.assert_called_once()
