"""One durable normal daily scientific run per UTC accounting day.

GitHub's ``schedule`` event has started this repository's workflows 4-25 hours late
since November 2026. A clock workflow (``paper-scout-clock.yml``) therefore dispatches
the normal run at 06:30 Europe/Stockholm, and the late cron remains as a fallback.
Either trigger may arrive more than once, out of order, or after the other one has
already done the day's work. This module makes that harmless.

The private root database records, per UTC day, which run owns the day's *normal*
scientific execution and whether its assessment stage finished. Only normal triggers
(the cron schedule and the clock) read or write this record. Manual, recovery,
experimental and backfill work never consult it, so it cannot block them, and it never
authorizes spending: the existing daily budget reservation, provider ledger, retry
policy and interrupted-batch protections still govern every paid request.

Decisions for a normal trigger arriving at ``now`` (UTC day D):

* D's normal run already completed      -> skip (duplicate or late trigger).
* cron trigger, clock pending later on D -> skip (the clock owns the morning slot).
* otherwise                              -> proceed, claiming D (or taking over an
  unfinished claim whose run is no longer active; workflow runs are serialized by the
  shared concurrency group, so an earlier claimant has always ended by then).
"""
from __future__ import annotations

import argparse
from contextlib import closing
from datetime import UTC, date, datetime, time, timedelta
import json
import os
from pathlib import Path
import sqlite3
import sys
from zoneinfo import ZoneInfo

ROOT_DATABASE = Path("data/paper_scout.sqlite3")
LOCAL_ZONE = ZoneInfo("Europe/Stockholm")
#: The normal run starts at this local time. The arXiv API manual says new papers become
#: searchable once a day, at midnight after they were processed
#: (https://info.arxiv.org/help/api/user-manual.html). We read that as US Eastern, arXiv's own
#: clock: 06:00 in Stockholm, or 05:00 in the weeks when only one side has changed its clocks.
#: An earlier start can find the latest announcement a day late. Science begins about 20
#: minutes after the start and the site is published about 70 to 90 minutes after it.
LOCAL_START = time(6, 30)
#: Until this day the clock started at 05:00, an hour before the winter refresh. Reports still
#: measure those starts against the time they were meant to keep.
RETIMED = date(2026, 12, 24)
EARLIER_START = time(5, 0)
NORMAL_TRIGGERS = ("schedule", "clock")
SCHEMA = """CREATE TABLE IF NOT EXISTS normal_daily_runs(
    day TEXT PRIMARY KEY NOT NULL,
    run_id TEXT NOT NULL,
    attempt TEXT NOT NULL,
    trigger TEXT NOT NULL CHECK (trigger IN ('schedule', 'clock')),
    claimed_at TEXT NOT NULL,
    completed_at TEXT,
    takeovers INTEGER NOT NULL DEFAULT 0)"""


def target_on(day: date) -> datetime:
    """The UTC instant of the normal start on a Stockholm calendar day.

    Stockholm's daylight-saving changes happen between 02:00 and 03:00 local time, so
    06:30 local is never skipped or repeated: it is 05:30 UTC in winter and 04:30 UTC
    in summer, always on the same UTC date as the Stockholm date.
    """
    start = LOCAL_START if day >= RETIMED else EARLIER_START
    return datetime.combine(day, start, LOCAL_ZONE).astimezone(UTC)


def next_target(now: datetime, lead: timedelta = timedelta(minutes=20)) -> datetime:
    """The earliest normal start at least ``lead`` after ``now``."""
    _aware(now)
    local = now.astimezone(LOCAL_ZONE).date()
    for offset in range(3):
        target = target_on(local + timedelta(days=offset))
        if target >= now + lead:
            return target
    raise AssertionError("unreachable: a target exists within three local days")


def today_target(now: datetime) -> datetime:
    """The normal start that belongs to ``now``'s UTC accounting day."""
    _aware(now)
    return target_on(now.astimezone(UTC).date())


def accounting_day(now: datetime) -> str:
    _aware(now)
    return now.astimezone(UTC).date().isoformat()


def _aware(now: datetime) -> None:
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("time must be timezone-aware")


def read(path: Path, day: str) -> dict | None:
    """Today's normal-run record, read-only. A missing database or table means none."""
    path = Path(path)
    if not path.exists():
        return None
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='normal_daily_runs'").fetchone():
            return None
        row = db.execute("""SELECT day, run_id, attempt, trigger, claimed_at, completed_at, takeovers
                            FROM normal_daily_runs WHERE day=?""", (day,)).fetchone()
    if row is None:
        return None
    keys = ("day", "run_id", "attempt", "trigger", "claimed_at", "completed_at", "takeovers")
    return dict(zip(keys, row))


def decide(record: dict | None, *, now: datetime, trigger: str, run_id: str,
           clock_pending: list[datetime] = ()) -> tuple[bool, str]:
    """Pure decision for one normal trigger. Returns (proceed, reason)."""
    if trigger not in NORMAL_TRIGGERS:
        return True, "not_a_normal_trigger"
    _aware(now)
    if record and record.get("completed_at"):
        return False, "normal_run_already_completed"
    if trigger == "schedule":
        day = now.astimezone(UTC).date()
        if any(t > now and t.astimezone(UTC).date() == day for t in clock_pending):
            return False, "clock_owns_todays_start"
    if record is None:
        return True, "unclaimed"
    if record["run_id"] == run_id:
        return True, "rerun_of_claimant"
    return True, "takeover_of_unfinished_claim"


def claim(path: Path, *, now: datetime, trigger: str, run_id: str, attempt: str) -> str:
    """Record this run as the day's normal owner. Refuses a completed day."""
    if trigger not in NORMAL_TRIGGERS:
        raise ValueError("only normal triggers claim the daily run")
    day = accounting_day(now)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute(SCHEMA)
        row = db.execute("SELECT run_id, completed_at FROM normal_daily_runs WHERE day=?", (day,)).fetchone()
        stamp = now.astimezone(UTC).isoformat()
        if row is None:
            db.execute("""INSERT INTO normal_daily_runs(day, run_id, attempt, trigger, claimed_at)
                          VALUES (?,?,?,?,?)""", (day, run_id, attempt, trigger, stamp))
            return "claimed"
        if row[1] is not None:
            raise RuntimeError(f"normal run for {day} already completed by run {row[0]}")
        same = row[0] == run_id
        db.execute("""UPDATE normal_daily_runs SET run_id=?, attempt=?, trigger=?, claimed_at=?,
                      takeovers=takeovers + ? WHERE day=?""",
                   (run_id, attempt, trigger, stamp, 0 if same else 1, day))
        return "reclaimed" if same else "taken_over"


def complete(path: Path, *, now: datetime, run_id: str, day: str) -> bool:
    """Mark the claimed day complete. Only the claimant can complete it.

    The claim's day, not the clock's: a run that crosses midnight while assessing
    completes the day it claimed, matching the budget reservation's own day handling.
    """
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute(SCHEMA)
        result = db.execute("""UPDATE normal_daily_runs SET completed_at=?
                               WHERE day=? AND run_id=? AND completed_at IS NULL""",
                            (now.astimezone(UTC).isoformat(), day, run_id))
        return bool(result.rowcount)


def _github_trigger(env) -> str:
    event = env.get("GITHUB_EVENT_NAME", "")
    if event == "schedule":
        return "schedule"
    if event == "workflow_dispatch" and env.get("PAPER_SCOUT_TRIGGER") == "clock":
        return "clock"
    return "other"


def _now() -> datetime:
    override = os.environ.get("PAPER_SCOUT_NOW")  # tests only
    return datetime.fromisoformat(override) if override else datetime.now(UTC)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("decide", "claim", "complete", "show"))
    parser.add_argument("--database", type=Path, default=ROOT_DATABASE)
    parser.add_argument("--clock-pending", default="",
                        help="Whitespace-separated UTC targets of clock runs still waiting")
    parser.add_argument("--day", default="",
                        help="claim/complete: the UTC day the claim job decided for")
    args = parser.parse_args(argv)
    env = os.environ
    now = _now()
    trigger = _github_trigger(env)
    run_id, attempt = env.get("GITHUB_RUN_ID", "local"), env.get("GITHUB_RUN_ATTEMPT", "1")
    day = accounting_day(now)
    if args.command == "show":
        print(json.dumps(dict(day=day, trigger=trigger, record=read(args.database, day),
                              today_target=today_target(now).isoformat(),
                              next_target=next_target(now).isoformat()), indent=2))
        return 0
    if args.command == "decide":
        pending = [datetime.fromisoformat(t) for t in args.clock_pending.split()]
        proceed, reason = decide(read(args.database, day) if trigger in NORMAL_TRIGGERS else None,
                                 now=now, trigger=trigger, run_id=run_id, clock_pending=pending)
        print(f"proceed={'true' if proceed else 'false'}")
        print(f"reason={reason}")
        print(f"day={day}")
        print(f"::notice::Normal daily run {day}: {reason}" if proceed else
              f"::notice::Skipping normal daily run {day}: {reason}", file=sys.stderr)
        return 0
    # claim and complete write GitHub step outputs to stdout; notes go to stderr.
    if trigger not in NORMAL_TRIGGERS:
        print("Not a normal daily trigger; nothing recorded.", file=sys.stderr)
        return 0
    if args.command == "claim":
        if args.day != day:
            # Restore, tests and discovery crossed midnight, or the decision is missing:
            # this trigger must not spend the next UTC day's allowance.
            print("ok=false")
            print("reason=normal_day_expired")
            print(f"::warning::Normal run decided for {args.day or 'no day'} but it is now {day};"
                  " skipping assessment.", file=sys.stderr)
            return 0
        result = claim(args.database, now=now, trigger=trigger, run_id=run_id, attempt=attempt)
        print("ok=true")
        print(f"reason={result}")
        print(f"Normal daily run {day}: {result}", file=sys.stderr)
        return 0
    done = complete(args.database, now=now, run_id=run_id, day=args.day)
    print(f"Normal daily run {args.day} completion recorded: {done}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
