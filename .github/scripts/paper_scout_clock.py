#!/usr/bin/env python3
"""Start the normal Paper Scout run at 06:30 Europe/Stockholm without GitHub's cron.

GitHub created this repository's scheduled runs 4-25 hours late on every date from
November to December 2026, whatever the cron minute. ``workflow_dispatch`` runs start
within seconds, and a workflow may dispatch another with its own GITHUB_TOKEN.

The clock is a chain of dispatch-only workflow runs. Each run waits for its target on
*environment wait timers* -- GitHub holds a waiting job without a runner and does not
bill the wait -- then dispatches ``paper-scout.yml`` with ``trigger=clock`` and arms the
next day's clock. Seven environments with fixed timers of 15 * 2**k minutes (k = 0..6)
express any delay up to 31 h 45 min in 15-minute steps; the last job sleeps the
remainder (under half an hour) on a runner.

Safety does not depend on the clock firing exactly once:

* Duplicate clocks for one target are resolved here: the lowest run id keeps it, both
  when it plans its wait and again before it dispatches. Dry runs never count.
* ``paper-scout.yml`` decides from private state whether the day's normal run is
  already complete (``paper_scout/daily_run.py``), so a duplicate dispatch, a late
  cron run or a rerun cannot repeat the day's normal science or spending.
* The late cron and every ``paper-scout.yml`` run re-arm a missing clock.

This script sends no model request, reads no secret and never touches private state.
"""
from __future__ import annotations

import argparse
from datetime import UTC, datetime, timedelta
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from paper_scout.daily_run import next_target  # noqa: E402

REPO = "vernerisirva/agentmempaper"
CLOCK_WORKFLOW = "paper-scout-clock.yml"
SCOUT_WORKFLOW = "paper-scout.yml"
WAITS = (960, 480, 240, 120, 60, 30, 15)
ENVIRONMENT = "paper-scout-clock-{}"
#: Per waiting job: dependency resolution, runner start and a one-line step.
JOB_OVERHEAD = timedelta(minutes=1)
SAFETY = timedelta(minutes=3)
#: After the timers, the remainder is under 16 min + SAFETY + one estimated minute per
#: waiting job (at most 26 min); anything longer means the timers ended early.
MAX_FINAL_SLEEP = timedelta(minutes=30)
MAX_HORIZON = timedelta(hours=32)
TITLE = re.compile(r"\btarget (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z)\b")
DRY_RUN_TITLE = "dry run"
DISPATCH_TRIES = 3
READ_TRIES = 3
PENDING = {"queued", "in_progress", "waiting", "requested", "pending"}


def stamp(t: datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%MZ")


def parse(text: str) -> datetime:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z", text or ""):
        raise ValueError("target must look like 2026-12-24T05:30Z")
    return datetime.strptime(text, "%Y-%m-%dT%H:%MZ").replace(tzinfo=UTC)


def plan_waits(now: datetime, target: datetime) -> list[int]:
    """Largest-first 15-minute timers that end before the target with a margin."""
    remaining = target - now - SAFETY
    chosen = []
    for minutes in WAITS:
        step = timedelta(minutes=minutes) + JOB_OVERHEAD
        if remaining >= step:
            chosen.append(minutes)
            remaining -= step
    return chosen


def keeps_target(my_id: int, target: str, runs: list[dict]) -> bool:
    """Of all unfinished clock runs for one target, only the lowest run id proceeds."""
    rivals = [r["id"] for r in runs if r["target"] == target and r["id"] != my_id]
    return all(my_id < rival for rival in rivals)


def _gh(*args: str, payload: dict | None = None) -> dict:
    """One GitHub API call. Reads are retried; writes are retried by their callers."""
    command = ["gh", "api", "--hostname", "github.com", *args]
    if payload is not None:
        command += ["--input", "-"]
    tries = READ_TRIES if "GET" in args[:2] else 1
    for attempt in range(1, tries + 1):
        try:
            result = subprocess.run(command, input=json.dumps(payload) if payload is not None else None,
                                    capture_output=True, text=True, timeout=30, check=False)
        except subprocess.TimeoutExpired:
            result = None
        if result is not None and result.returncode == 0:
            return json.loads(result.stdout) if result.stdout.strip() else {}
        if attempt < tries:
            time.sleep(5)
    # API errors can echo request details; keep only the status line.
    code = "timeout" if result is None else result.returncode
    raise RuntimeError(f"GitHub API call failed: {' '.join(args[:2])} -> exit {code}")


def clock_runs(page: dict) -> list[dict]:
    """Unfinished, non-dry-run clock runs with the target from their run name.

    A dry run dispatches nothing, so it must neither keep a target from a real clock nor
    count as an armed clock.
    """
    runs = []
    for r in page.get("workflow_runs", []):
        title = r.get("display_title") or ""
        match = TITLE.search(title)
        if (r.get("status") in PENDING and r.get("event") == "workflow_dispatch" and match
                and DRY_RUN_TITLE not in title):
            runs.append(dict(id=int(r["id"]), target=match[1], status=r["status"]))
    return runs


def pending_clock_runs() -> list[dict]:
    return clock_runs(_gh("--method", "GET",
                          f"repos/{REPO}/actions/workflows/{CLOCK_WORKFLOW}/runs?branch=main&per_page=50"))


def check_environments() -> None:
    """A missing environment would be auto-created WITHOUT a timer and fire at once."""
    for minutes in WAITS:
        env = _gh("--method", "GET", f"repos/{REPO}/environments/{ENVIRONMENT.format(minutes)}")
        timers = [rule.get("wait_timer") for rule in env.get("protection_rules", [])
                  if rule.get("type") == "wait_timer"]
        if timers != [minutes]:
            raise RuntimeError(f"environment {ENVIRONMENT.format(minutes)} lacks its {minutes}-minute wait timer")


def dispatch(workflow: str, inputs: dict, tries: int = DISPATCH_TRIES, pause: float = 10.0) -> None:
    """Dispatch, retrying transient API failures.

    A retry after an ambiguous failure can create a second run. That is harmless:
    paper-scout.yml lets only one normal run per UTC day do the day's work, and a second
    clock for one target stands down.
    """
    for attempt in range(1, tries + 1):
        try:
            _gh("--method", "POST", f"repos/{REPO}/actions/workflows/{workflow}/dispatches",
                payload={"ref": "main", "inputs": inputs})
            return
        except RuntimeError:
            if attempt == tries:
                raise
            time.sleep(pause)


def arm(target: datetime, dry_run: bool = False) -> None:
    dispatch(CLOCK_WORKFLOW, {"target_utc": stamp(target), "dry_run": str(dry_run).lower()})
    print(f"Armed the clock for {stamp(target)}{' (dry run)' if dry_run else ''}.")


def output(**values) -> None:
    lines = "".join(f"{k}={v}\n" for k, v in values.items())
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(lines)
    print(lines, end="")


def now_utc() -> datetime:
    override = os.environ.get("PAPER_SCOUT_NOW")  # tests only
    return datetime.fromisoformat(override) if override else datetime.now(UTC)


def command_plan(args) -> int:
    now = now_utc()
    resolve = args.target in ("", "next")
    target = next_target(now) if resolve else parse(args.target)
    if not now < target <= now + MAX_HORIZON:
        print(f"::error::Clock target {stamp(target)} is not within the next {MAX_HORIZON}.")
        return 1
    check_environments()
    if resolve:
        # Deduplication and the cron's yield read the target from the run name, which
        # would say "next". Hand the resolved target to a clock that names it.
        if not args.dry_run and stamp(target) in {r["target"] for r in pending_clock_runs()}:
            print(f"::notice::A clock is already armed for {stamp(target)}.")
        else:
            arm(target, dry_run=args.dry_run)
            print(f"::notice::Resolved next to {stamp(target)} and armed a clock that names it.")
        output(armed="false", target=stamp(target), **{f"w{m}": "0" for m in WAITS})
        return 0
    my_id = int(os.environ["GITHUB_RUN_ID"])
    if not args.dry_run and not keeps_target(my_id, stamp(target), pending_clock_runs()):
        print(f"::notice::Another clock run already holds {stamp(target)}; this one stands down.")
        output(armed="false", target=stamp(target), **{f"w{m}": "0" for m in WAITS})
        return 0
    waits = plan_waits(now, target)
    print(f"Target {stamp(target)}; waiting {sum(waits)} min on timers {waits}.")
    output(armed="true", target=stamp(target), **{f"w{m}": "1" if m in waits else "0" for m in WAITS})
    return 0


def command_fire(args) -> int:
    target = parse(args.target)
    remaining = target - now_utc()
    if remaining > MAX_FINAL_SLEEP:
        # The timers ended early, which a correct environment never does. Fail loudly
        # rather than start the normal run hours early; the cron fallback covers today
        # and tomorrow's clock is still armed below.
        print(f"::error::Wait timers ended {remaining} before {stamp(target)}; not dispatching.")
        if not args.dry_run:
            arm_following(target)
        return 1
    if remaining > timedelta(0):
        time.sleep(remaining.total_seconds())
    late = now_utc() - target
    print(f"Clock reached {stamp(target)} ({late.total_seconds():.0f} s after target).")
    if args.dry_run:
        print("Dry run: would dispatch paper-scout.yml with trigger=clock and arm the next clock.")
        return 0
    try:
        runs = pending_clock_runs()
    except RuntimeError:
        # Never lose the morning to a listing failure: a duplicate dispatch is harmless,
        # because paper-scout.yml lets only one normal run per UTC day do the work.
        print("::warning::Could not list clock runs; dispatching without the duplicate check.")
        runs = None
    keeper = runs is None or keeps_target(int(os.environ["GITHUB_RUN_ID"]), stamp(target), runs)
    try:
        if keeper:
            dispatch(SCOUT_WORKFLOW, {"trigger": "clock"})
            print("Dispatched the normal Paper Scout run.")
        else:
            print(f"::notice::An earlier clock run holds {stamp(target)}; not dispatching.")
    finally:
        if keeper:
            arm_following(target)
    return 0


def arm_following(target: datetime) -> None:
    """Arm the next day's clock unless one is already waiting for it."""
    following = next_target(max(now_utc(), target + timedelta(minutes=1)))
    try:
        armed = {r["target"] for r in pending_clock_runs()}
    except RuntimeError:
        armed = set()  # a duplicate clock stands down at its own plan
    if stamp(following) not in armed:
        arm(following)


def command_pending(args) -> int:
    targets = sorted({r["target"] for r in pending_clock_runs()})
    output(targets=" ".join(parse(t).isoformat() for t in targets))
    return 0


def command_ensure(args) -> int:
    """Watchdog: make sure the next normal start has a waiting clock."""
    check_environments()  # never arm a clock that would refuse to plan
    target = next_target(now_utc())
    if stamp(target) in {r["target"] for r in pending_clock_runs()}:
        print(f"Clock already armed for {stamp(target)}.")
        return 0
    print(f"::notice::No clock armed for {stamp(target)}; arming one.")
    arm(target)
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Paper Scout daily clock")
    sub = parser.add_subparsers(dest="command", required=True)
    plan = sub.add_parser("plan")
    plan.add_argument("--target", default="next")
    plan.add_argument("--dry-run", action="store_true")
    fire = sub.add_parser("fire")
    fire.add_argument("--target", required=True)
    fire.add_argument("--dry-run", action="store_true")
    sub.add_parser("pending")
    sub.add_parser("ensure")
    args = parser.parse_args(argv)
    return dict(plan=command_plan, fire=command_fire, pending=command_pending,
                ensure=command_ensure)[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
