"""Optional public Actions metadata for Coverage. Never inspect logs, inputs or artifacts."""
from __future__ import annotations

import json
import subprocess
import tempfile
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from paper_scout.workload import EVENTS

PATH = Path("reports/paper_scout/workflow-history.json")
REPO = "vernerisirva/agentmempaper"
WORKFLOWS = {
    "paper-scout.yml": dict(label="Paper Scout", job="scout", limit=10,
                            assessment="Bounded scientific assessment",
                            health="Check scientific assessment health",
                            publication="Deploy to GitHub Pages"),
    "paper-scout-backfill.yml": dict(label="Backfill", job="backfill", limit=4,
                                     publication="Publish recovery discoveries"),
    "research-pilot.yml": dict(label="Experimental pilot", job="pilot", limit=2,
                               assessment="Review without scientific promotion"),
}
STAGES = ("assessment", "health", "publication")
#: paper-scout.yml's run name for a dispatch from the daily clock (see its run-name).
CLOCK_TITLE = "Paper Scout · daily clock"
EVENT_NAMES = {"schedule", "clock", "workflow_dispatch", "workflow_run"}
PENDING = {"in_progress", "queued", "requested", "waiting", "pending"}
OUTCOMES = {"success", "failure", "cancelled", "skipped", "timed_out", "action_required",
            "startup_failure", "neutral", "stale"}
UTC = "%Y-%m-%dT%H:%M:%SZ"
INVALID = (ValueError, KeyError, TypeError, AttributeError, RecursionError)


def _choice(value, choices):
    if value not in choices:
        raise ValueError("Unexpected Actions metadata")
    return value


def _number(value, digits):
    if type(value) is not int or not 0 < value < 10**digits:
        raise ValueError("Invalid run identifier")
    return value


def _timestamp(value):
    return datetime.strptime(value, UTC).strftime(UTC)


def _public(data):
    """Rebuild the allowlist even for previously saved snapshots embedded in public JSON."""
    runs = []
    seen = set()
    if not isinstance(data["runs"], list) or len(data["runs"]) > sum(w["limit"] for w in WORKFLOWS.values()):
        raise ValueError("Invalid run list")
    for r in data["runs"]:
        workflow = _choice(r["workflow"], WORKFLOWS)
        run_id = _number(r["run_id"], 20)
        if run_id in seen:
            raise ValueError("Duplicate run")
        seen.add(run_id)
        row = dict(workflow=workflow, event=_choice(r["event"], EVENT_NAMES),
                   run_id=run_id, attempt=_number(r["attempt"], 9),
                   created_at=_timestamp(r["created_at"]), updated_at=_timestamp(r["updated_at"]))
        for field in ("result", "job", *STAGES):
            if field in STAGES and field not in WORKFLOWS[workflow]:
                row[field] = None
            else:
                row[field] = _choice(r[field], PENDING | OUTCOMES | {"unknown"})
        runs.append(row)
    runs.sort(key=lambda r: (r["created_at"], r["run_id"]), reverse=True)
    return dict(captured_at=_timestamp(data["captured_at"]), runs=runs)


def _status(item):
    if item is None:
        return "unknown"
    if item["status"] == "completed":
        return _choice(item.get("conclusion") or "unknown", OUTCOMES | {"unknown"})
    return _choice(item["status"], PENDING)


def _api(path, deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", "--method", "GET", f"repos/{REPO}/actions/{path}"],
        check=True, capture_output=True, timeout=min(10, remaining),
    )
    return json.loads(result.stdout)


def collect():
    """A single page per workflow, then one jobs page per latest attempt. No retries."""
    deadline = time.monotonic() + 60
    runs = []
    for workflow, spec in WORKFLOWS.items():
        limit = spec["limit"]
        path = f"workflows/{workflow}/runs?branch=main&exclude_pull_requests=true&per_page={limit}"
        page = _api(path, deadline)["workflow_runs"]
        if not isinstance(page, list) or len(page) > limit:
            raise ValueError("Unexpected run page")
        for r in page:
            if r["head_branch"] != "main" or r["event"] not in ("schedule", "workflow_dispatch", "workflow_run"):
                continue
            if r["path"] != f".github/workflows/{workflow}":
                raise ValueError("Mismatched workflow")
            run, attempt = _number(r["id"], 20), _number(r["run_attempt"], 9)
            jobs = _api(f"runs/{run}/attempts/{attempt}/jobs?per_page=10", deadline)["jobs"]
            if not isinstance(jobs, list):
                raise ValueError("Unexpected job page")
            job = next((j for j in jobs if j["name"] == spec["job"]), None)
            steps = {}
            if job:
                if job["run_id"] != run or job.get("run_attempt", attempt) != attempt:
                    raise ValueError("Mismatched job attempt")
                steps = {s["name"]: s for s in job.get("steps") or []}
            event = r["event"]
            if (workflow == "paper-scout.yml" and event == "workflow_dispatch"
                    and r.get("display_title") == CLOCK_TITLE):
                event = "clock"
            runs.append(dict(workflow=workflow, event=event, run_id=run, attempt=attempt,
                             created_at=r["created_at"], updated_at=r["updated_at"],
                             result=_status(r), job=_status(job),
                             **{k: _status(steps.get(spec[k])) for k in STAGES if k in spec}))
    return _public(dict(captured_at=datetime.now(timezone.utc).strftime(UTC), runs=runs))


def main(path=PATH):
    try:
        history = collect()
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            snapshot = Path(tmp) / path.name
            snapshot.write_text(json.dumps(history, indent=2) + "\n", encoding="utf-8")
            snapshot.replace(path)
    except (*INVALID, OSError, subprocess.SubprocessError):
        # GitHub errors can contain arbitrary response data. Keep them out of build logs.
        print("Workflow history unavailable. Keeping any previous snapshot.")
        return
    print(f"Recorded {len(history['runs'])} recent workflow runs.")


def load(path=PATH):
    try:
        return _public(json.loads(path.read_text(encoding="utf-8")))
    except (*INVALID, OSError):
        return None


def render(history):
    heading = '<section id="workflow-history"><h2>Workflow health</h2>'
    try:
        history = _public(history)
    except INVALID:
        return heading + "<p>Recent workflow metadata is unavailable.</p></section>"

    def display(status):
        return status.replace("_", " ").capitalize() if status else "—"

    rows = []
    for r in history["runs"]:
        run, attempt = r["run_id"], r["attempt"]
        url = f"https://github.com/{REPO}/actions/runs/{run}/attempts/{attempt}"
        trigger = EVENTS[r["event"]]
        if attempt > 1:
            trigger = f"Rerun of {trigger.lower()} event"
        title = WORKFLOWS[r["workflow"]]["label"]
        if r["workflow"] == "research-pilot.yml" and r["event"] == "workflow_run":
            title = "Preliminary follow-up"
        values = [title, trigger, r["created_at"][:16].replace("T", " ")]
        values.extend(display(r[k]) for k in ("result", "job", *STAGES))
        cells = "".join(f"<td>{value}</td>" for value in values)
        rows.append(f'<tr><th scope="row"><a href="{url}">{run} · {attempt}</a></th>{cells}</tr>')
    captured = history["captured_at"][:16].replace("T", " ")
    if not rows:
        return heading + f"<p>No matching runs at {captured} UTC.</p></section>"
    counts = Counter(r["result"] for r in history["runs"])
    return (heading + f"<p>GitHub snapshot at {captured} UTC. Among {len(rows)} recent runs on main, "
            f"{counts['failure']} failed, {counts['cancelled']} cancelled and {counts['skipped']} skipped. "
            "Only the latest attempt per run is shown. Results can lag behind GitHub.</p>"
            '<div class="scroll bounded" tabindex="0"><table aria-label="Recent workflow attempts">'
            "<thead><tr><th>Run · attempt</th><th>Workflow</th><th>Trigger</th><th>Created UTC</th>"
            "<th>Run result</th><th>Job</th><th>Review step</th><th>Health alert</th><th>Pages</th>"
            "</tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>"
            '<p class="note">The review step is scientific for Paper Scout and preliminary for the pilot. '
            "A successful step alone cannot confirm completed reviews. Manual dispatches can include recovery "
            "or deployment only. The health alert normally skips unless a scientific issue is detected. "
            "A dash means the step does not apply. Unknown means no step or result was reported. A successful "
            "daily clock or scheduled run whose job skipped stood down: that day's normal run was complete, "
            "or a waiting clock owned the start.</p></section>")


if __name__ == "__main__":
    main()
