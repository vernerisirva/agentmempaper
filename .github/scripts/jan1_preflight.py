"""One January 1 recovery. No dispatch, state change, report upload or provider inference."""
from contextlib import contextmanager
from datetime import datetime, UTC, timedelta
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import private_finance as finance
from paper_scout import daily_budget
from paper_scout.recovery_accounting import DAY, TODAY, check_list, inspect, nano, readonly, require, room, verify_counts
from paper_scout.runtime_snapshot import STATE_PATHS

PUBLIC = finance.state.PUBLIC_REPO
SCOUT = ".github/workflows/paper-scout.yml"
CHECK = ".github/workflows/paper-scout-preflight.yml"
CLOCK = 53094742948
# Both failed entries and the three publication-only entries were individually
# verified to have skipped reservation and assessment. Refuse any additional entry.
PRIOR = {53094738435: "failure", 53134190525: "failure", 53096566501: "success",
         53135948889: "success", 53162769580: "success"}
TITLE = "January 1 accounting "
CUTOFF = datetime(2027, 1, 1, 17, 55, tzinfo=UTC)  # Leave the entire six-hour job window.


def context(env, now, manual):
    path = SCOUT if manual else CHECK
    require(now.date() == DAY and env["GITHUB_ACTIONS"] == "true"
            and env["GITHUB_EVENT_NAME"] == "workflow_dispatch"
            and env["GITHUB_REPOSITORY"] == PUBLIC and env["GITHUB_REF"] == "refs/heads/main"
            and env["GITHUB_ACTOR"] == env["GITHUB_TRIGGERING_ACTOR"] == finance.OWNER
            and re.fullmatch("[1-9][0-9]{0,18}", env["GITHUB_RUN_ID"])
            and env["GITHUB_RUN_ATTEMPT"] == "1"
            and env["GITHUB_WORKFLOW_REF"] == f"{PUBLIC}/{path}@refs/heads/main"
            and re.fullmatch("[0-9a-f]{40}", env["GITHUB_SHA"]))
    if manual:
        require(env["PAPER_SCOUT_TRIGGER"] == "manual" and env["NORMAL_DAILY"] == "false"
                and env["PAPER_SCOUT_WORKLOAD"] == "recovery"
                and re.fullmatch("[1-9][0-9]{0,18}", env["JAN1_PROOF"]))


def ticket(binding):
    # Opaque binding to the generation, destination, asset ID and private archive digest.
    return sha256(json.dumps(binding[:5], separators=(",", ":")).encode()).hexdigest()


def read(path):
    require(path.is_file() and not path.is_symlink())
    return json.loads(path.read_bytes())


def checkpoint(tmp, manual, *, again=False):
    binding, _ = finance.Channel().inventory()
    require(binding[0] == finance.state._read_marker())
    seal = ticket(binding)
    mark = tmp / "jan1-checkpoint"
    if again:
        require(mark.read_text() == seal)
        return
    if not manual:
        require(seal == os.environ["CHECKPOINT"])
    info = read(tmp / "state-restore.json")
    with tempfile.TemporaryDirectory(dir=tmp) as scratch:
        _, created = finance.checked_copy(Path.cwd(), Path(scratch), info, binding[0], True)
    require(created == DAY)
    for name in STATE_PATHS:
        require(finance.state._sha256(Path(name)) == info["manifest"]["sha256"][name])
    with mark.open("x") as out:
        out.write(seal)


def get(endpoint):
    # Only public repository GETs. Never pass provider or private-state credentials to gh.
    env = {key: os.environ[key] for key in ("PATH", "HOME", "GH_TOKEN")}
    raw = subprocess.run(["gh", "api", "--method", "GET", "repos/" + PUBLIC + endpoint],
                         env=env, capture_output=True, check=True, timeout=20).stdout
    return json.loads(raw)


def operations(fetch, env, seal, now, manual):
    sha = env["GITHUB_SHA"]
    own = int(env["GITHUB_RUN_ID"])
    proof = int(env["JAN1_PROOF"]) if manual else own
    require(now < CUTOFF and now.date() == DAY and re.fullmatch("[a-f0-9]{64}", seal))
    require(fetch("/commits/main")["sha"] == sha)
    data = fetch("/actions/runs?per_page=100&created=" + TODAY)
    runs = {run["id"]: run for run in data["workflow_runs"]}
    require(len(runs) == data["total_count"] <= 100)
    for rid in (own, proof):
        r = runs[rid]
        require(r["head_sha"] == sha and r["head_branch"] == "main" and r["run_attempt"] == 1
                and r["path"] == (CHECK if rid == proof else SCOUT)
                and r["event"] == "workflow_dispatch" and r["actor"]["login"] == finance.OWNER)
    require(runs[own]["status"] == "in_progress" and runs[proof]["display_title"] == TITLE + seal)
    if manual:
        require(proof != own and runs[proof]["conclusion"] == "success"
                and runs[proof]["status"] == "completed"
                and timedelta() <= now - datetime.fromisoformat(runs[proof]["updated_at"]) <= timedelta(minutes=45))
        jobs = fetch(f"/actions/runs/{proof}/jobs")
        job, = jobs["jobs"]
        require(jobs["total_count"] == 1 and job["conclusion"] == "success"
                and any(s["name"] == "Verify admission" and s["conclusion"] == "success" for s in job["steps"]))
    require({k for k, r in runs.items() if r["path"] == SCOUT and k != own} == set(PRIOR))
    for k, outcome in PRIOR.items():
        require(runs[k]["run_attempt"] == 1 and runs[k]["conclusion"] == outcome)
    require(runs[CLOCK]["status"] == "waiting"
            and runs[CLOCK]["display_title"] == "Paper Scout clock · target 2027-01-02T05:30Z")
    # Include older reruns, approvals and pending entries outside today's list too.
    for status in ("requested", "waiting", "pending", "queued", "in_progress"):
        active = fetch("/actions/runs?per_page=100&status=" + status)
        require(len(active["workflow_runs"]) == active["total_count"] <= 100)
        require(all(r["id"] in (own, CLOCK) for r in active["workflow_runs"]))
    require(fetch("/commits/main")["sha"] == sha)


@contextmanager
def stage(code):
    """Report only a fixed check category. Never include a value or exception."""
    try:
        yield
    except Exception:
        raise SystemExit(code) from None


def verify(tmp, manual):
    plan = read(tmp / "assessment-plan.json") if manual else None
    with stage(31), readonly(STATE_PATHS[0]) as db:
        check_list(db)
    with stage(32):
        balance, prior, hold = inspect(Path.cwd(), plan=plan)
    if manual:
        require(os.environ["CREDENTIALS_OK"] == "true")
    else:
        require(os.environ["GOOGLE_PRESENT"] == "true")
    require(not list(Path("reports/paper_scout").glob(f"operational-metrics-{TODAY}-*.json")))
    seal = (tmp / "jan1-checkpoint").read_text()
    with stage(33):
        operations(get, os.environ, seal, datetime.now(UTC), manual)
    # Same read-only key-usage GET as the production walk. No generative endpoint.
    with stage(34):
        usage = daily_budget.provider_daily_budget()
    with stage(35):
        room(balance, *usage, hold)
    require(datetime.now(UTC) < CUTOFF)
    if manual:
        with (tmp / "jan1-before.json").open("x") as out:
            json.dump([balance, prior], out)


def settlement(tmp):
    """Check durable round-trip evidence and reconcile the existing operational report."""
    before, prior = read(tmp / "jan1-before.json")
    info = read(tmp / "state-persist.json")
    generation = read(tmp / "state-restore.json")["generation"] + 2
    require(generation == finance.state._read_marker())
    with tempfile.TemporaryDirectory(dir=tmp) as scratch:
        _, created = finance.checked_copy(Path.cwd(), Path(scratch), info, generation, False)
    require(created == DAY)
    for name in STATE_PATHS:
        require(finance.state._sha256(Path(name)) == info["manifest"]["sha256"][name])
    with readonly(STATE_PATHS[0]) as db:
        check_list(db)
    after, history, _ = inspect(Path.cwd(), settled=True)
    metrics = read(tmp / "discovery-assessment.json")
    cost = metrics["cost"]
    budget = metrics["budget"]
    report = metrics["provider_ledger"]
    providers = report["providers"]
    verify_counts(Path.cwd(), metrics, after["attempts"])
    require(before["slots"] == after["slots"] == report["benchmark_attempts"] == budget["prior_daily_attempts"]
            and budget["papers_assessed_total"] == after["attempts"]
            and 0 < metrics["assessment"]["papers_successfully_assessed"] <= after["attempts"]
            and not cost["unknown_cost_calls"] and not cost["unattributed_calls"]
            and history == prior and report["day"] == TODAY and report["combined_limit_usd"] == 13
            and metrics["origin"] == dict(event="workflow_dispatch", purpose="recovery",
                                          run_id=os.environ["GITHUB_RUN_ID"], attempt="1")
            and after["google"] == nano(providers["google"]["used_usd"])
            and after["google"] - before["google"] == nano(providers["google"]["run_usd"])
            and abs(after["scout"] - nano(providers["openrouter"]["run_usd"])) <= 1
            and after["shared"] + 1 >= before["shared"] + after["scout"])


def main(mode):
    os.umask(0o077)
    tmp = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    manual = mode not in ("bind", "admit")
    context(os.environ, datetime.now(UTC), manual)
    require(subprocess.check_output(["git", "rev-parse", "HEAD"], env={"PATH": os.environ["PATH"]},
                                    text=True).strip() == os.environ["GITHUB_SHA"])
    if mode in ("bind", "restored", "current"):
        checkpoint(tmp, manual, again=mode == "current")
        require(datetime.now(UTC) < CUTOFF)
    elif mode in ("admit", "recheck"):
        verify(tmp, manual)
    elif mode == "settled":
        settlement(tmp)
    else:
        raise ValueError("unsupported operation")


if __name__ == "__main__":
    main(sys.argv[1])
