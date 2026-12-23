"""One durable normal daily run: DST targets, decisions, claims and trigger simulations.

Nothing here sends a request. The simulations replay the trigger patterns observed in
production (a clock at a fixed Stockholm time, a cron 4-25 hours late, duplicate dispatches,
failed runs, reruns and runs that cross midnight) against a temporary private database.
"""
from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from datetime import UTC, date, datetime, time, timedelta
import io
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

from paper_scout import daily_run
from paper_scout.daily_run import (accounting_day, claim, complete, decide, next_target, read,
                                   target_on, today_target)


def at(text: str) -> datetime:
    return datetime.fromisoformat(text).replace(tzinfo=UTC)


class Targets(unittest.TestCase):
    def test_half_past_six_in_stockholm_follows_the_season(self):
        self.assertEqual(target_on(date(2026, 12, 24)), at("2026-12-24T05:30"))
        self.assertEqual(target_on(date(2027, 7, 1)), at("2027-07-01T04:30"))

    def test_starts_before_the_correction_keep_their_original_time(self):
        self.assertEqual(target_on(date(2026, 12, 22)), at("2026-12-22T04:00"))
        self.assertEqual(target_on(date(2026, 12, 23)), at("2026-12-23T04:00"))

    def test_every_start_follows_the_daily_arxiv_refresh(self):
        # The arXiv API refreshes at midnight US Eastern. Both zones change their clocks,
        # on different dates, so check two full years including the weeks in between.
        eastern = ZoneInfo("America/New_York")
        margins = set()
        for offset in range(800):
            day = date(2026, 12, 24) + timedelta(days=offset)
            refresh = datetime.combine(day, time(0), eastern).astimezone(UTC)
            margins.add(target_on(day) - refresh)
        self.assertEqual(margins, {timedelta(minutes=30), timedelta(minutes=90)})

    def test_daylight_saving_change_days_keep_one_target_on_the_same_utc_date(self):
        # Stockholm switches at 02:00/03:00 local time, before the 06:30 start.
        self.assertEqual(target_on(date(2027, 3, 27)), at("2027-03-27T05:30"))
        self.assertEqual(target_on(date(2027, 3, 28)), at("2027-03-28T04:30"))
        self.assertEqual(target_on(date(2027, 10, 30)), at("2027-10-30T04:30"))
        self.assertEqual(target_on(date(2027, 10, 31)), at("2027-10-31T05:30"))
        for offset in range(800):
            day = date(2026, 12, 1) + timedelta(days=offset)
            self.assertEqual(target_on(day).date(), day)
            self.assertIn(target_on(day).hour, (3, 4, 5))

    def test_next_target_needs_twenty_minutes_of_lead(self):
        self.assertEqual(next_target(at("2026-12-22T03:30")), at("2026-12-22T04:00"))
        self.assertEqual(next_target(at("2026-12-22T03:45")), at("2026-12-23T04:00"))
        self.assertEqual(next_target(at("2026-12-21T23:30")), at("2026-12-22T04:00"))
        self.assertEqual(next_target(at("2027-03-27T12:00")), at("2027-03-28T04:30"))
        # The first corrected day, seen from the last run that started at the earlier time.
        self.assertEqual(next_target(at("2026-12-23T04:01")), at("2026-12-24T05:30"))

    def test_the_accounting_day_is_utc(self):
        late = datetime(2026, 12, 22, 0, 30, tzinfo=daily_run.LOCAL_ZONE)  # 23:30 UTC on the 21st
        self.assertEqual(accounting_day(late), "2026-12-21")
        self.assertEqual(today_target(late), at("2026-12-21T04:00"))
        with self.assertRaises(ValueError):
            accounting_day(datetime(2026, 12, 22, 4))


class Decisions(unittest.TestCase):
    NOW = at("2026-12-22T04:01")

    def test_only_normal_triggers_are_ever_withheld(self):
        done = dict(run_id="1", completed_at="2026-12-22T04:40:00+00:00")
        self.assertEqual(decide(done, now=self.NOW, trigger="other", run_id="9"),
                         (True, "not_a_normal_trigger"))

    def test_a_completed_day_stops_every_later_normal_trigger(self):
        done = dict(run_id="1", completed_at="2026-12-22T04:40:00+00:00")
        for trigger in ("clock", "schedule"):
            self.assertEqual(decide(done, now=self.NOW, trigger=trigger, run_id="2"),
                             (False, "normal_run_already_completed"))
        self.assertEqual(decide(done, now=self.NOW, trigger="clock", run_id="1"),
                         (False, "normal_run_already_completed"))

    def test_an_early_cron_yields_to_a_clock_pending_later_that_utc_day(self):
        cron = at("2026-12-22T03:40")
        self.assertEqual(decide(None, now=cron, trigger="schedule", run_id="5",
                                clock_pending=[at("2026-12-22T04:00")]),
                         (False, "clock_owns_todays_start"))
        # A clock for tomorrow, or one already past, does not hold today's start.
        for pending in ([at("2026-12-23T04:00")], [at("2026-12-22T03:00")], []):
            self.assertEqual(decide(None, now=cron, trigger="schedule", run_id="5", clock_pending=pending),
                             (True, "unclaimed"))
        # The clock itself never yields to another pending clock.
        self.assertTrue(decide(None, now=cron, trigger="clock", run_id="5",
                               clock_pending=[at("2026-12-22T04:00")])[0])

    def test_an_unfinished_claim_is_rerun_or_taken_over(self):
        open_claim = dict(run_id="1", completed_at=None)
        self.assertEqual(decide(open_claim, now=self.NOW, trigger="clock", run_id="1"),
                         (True, "rerun_of_claimant"))
        self.assertEqual(decide(open_claim, now=self.NOW, trigger="schedule", run_id="2"),
                         (True, "takeover_of_unfinished_claim"))


class Claims(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "paper_scout.sqlite3"
        sqlite3.connect(self.db).close()

    def tearDown(self):
        self.tmp.cleanup()

    def record(self, day="2026-12-22"):
        return read(self.db, day)

    def test_claim_takeover_and_completion_are_recorded_once(self):
        now = at("2026-12-22T04:01")
        self.assertEqual(claim(self.db, now=now, trigger="clock", run_id="10", attempt="1"), "claimed")
        self.assertEqual(claim(self.db, now=now, trigger="clock", run_id="10", attempt="2"), "reclaimed")
        self.assertEqual(claim(self.db, now=now, trigger="schedule", run_id="11", attempt="1"), "taken_over")
        record = self.record()
        self.assertEqual((record["run_id"], record["trigger"], record["takeovers"]), ("11", "schedule", 1))
        day = "2026-12-22"
        self.assertFalse(complete(self.db, now=now, run_id="10", day=day), "a displaced claimant cannot complete")
        self.assertFalse(complete(self.db, now=now, run_id="11", day="2026-12-23"), "only the claimed day")
        self.assertTrue(complete(self.db, now=now, run_id="11", day=day))
        self.assertFalse(complete(self.db, now=now, run_id="11", day=day), "completion is recorded once")
        with self.assertRaisesRegex(RuntimeError, "already completed"):
            claim(self.db, now=now, trigger="clock", run_id="12", attempt="1")

    def test_only_normal_triggers_can_claim(self):
        with self.assertRaises(ValueError):
            claim(self.db, now=at("2026-12-22T04:01"), trigger="other", run_id="1", attempt="1")

    def test_a_run_that_crosses_midnight_completes_the_day_it_claimed(self):
        claim(self.db, now=at("2026-12-22T23:50"), trigger="schedule", run_id="20", attempt="1")
        self.assertTrue(complete(self.db, now=at("2026-12-23T00:10"), run_id="20", day="2026-12-22"))
        self.assertIsNotNone(self.record("2026-12-22")["completed_at"])
        self.assertIsNone(self.record("2026-12-23"))

    def test_read_is_read_only_and_tolerates_missing_state(self):
        self.assertIsNone(read(Path(self.tmp.name) / "absent.sqlite3", "2026-12-22"))
        self.assertIsNone(self.record())
        self.assertFalse(sqlite3.connect(self.db).execute(
            "SELECT 1 FROM sqlite_master WHERE name='normal_daily_runs'").fetchone())


class Simulation(unittest.TestCase):
    """Replays triggers through the same decide -> claim -> complete path the workflow uses."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "paper_scout.sqlite3"
        sqlite3.connect(self.db).close()
        self.science = []  # (run_id, day) for every run that reached paid assessment

    def tearDown(self):
        self.tmp.cleanup()

    def trigger(self, when, trigger, run_id, *, outcome="success", pending=(), finish=None,
                claim_after=timedelta(minutes=20)):
        """One serialized workflow run. Returns the claim decision reason."""
        now = at(when)
        day = accounting_day(now)
        proceed, reason = decide(read(self.db, day), now=now, trigger=trigger, run_id=run_id,
                                 clock_pending=[at(p) for p in pending])
        if not proceed:
            return reason
        # The claim step runs just before planning, after restore, tests and discovery.
        claimed = now + claim_after
        if accounting_day(claimed) != day:
            return "normal_day_expired"  # no claim, no reservation, no spending
        claim(self.db, now=claimed, trigger=trigger, run_id=run_id, attempt="1")
        if outcome == "dies_before_reservation":
            return reason  # nothing persisted, nothing paid
        self.science.append((run_id, day))
        if outcome == "success":
            complete(self.db, now=at(finish) if finish else now + timedelta(minutes=45), run_id=run_id, day=day)
        return reason

    def test_clock_then_late_cron_runs_science_once(self):
        self.assertEqual(self.trigger("2026-12-22T04:00", "clock", "1"), "unclaimed")
        self.assertEqual(self.trigger("2026-12-22T10:31", "schedule", "2"), "normal_run_already_completed")
        self.assertEqual(self.science, [("1", "2026-12-22")])

    def test_duplicate_clock_dispatches_queue_and_stand_down(self):
        self.trigger("2026-12-22T04:00", "clock", "1")
        self.assertEqual(self.trigger("2026-12-22T04:46", "clock", "2"), "normal_run_already_completed")
        self.assertEqual(self.trigger("2026-12-22T04:47", "clock", "3"), "normal_run_already_completed")
        self.assertEqual(len(self.science), 1)

    def test_a_failed_clock_run_is_retried_by_the_fallback_cron(self):
        self.trigger("2026-12-22T04:00", "clock", "1", outcome="assessment_failed")
        self.assertEqual(self.trigger("2026-12-22T10:31", "schedule", "2"), "takeover_of_unfinished_claim")
        self.assertEqual(self.science, [("1", "2026-12-22"), ("2", "2026-12-22")])
        self.assertEqual(read(self.db, "2026-12-22")["takeovers"], 1)
        self.assertEqual(self.trigger("2026-12-22T16:00", "schedule", "3"), "normal_run_already_completed")

    def test_a_run_lost_before_its_reservation_leaves_the_day_claimable(self):
        self.trigger("2026-12-22T04:00", "clock", "1", outcome="dies_before_reservation")
        self.assertEqual(self.science, [])
        self.assertEqual(self.trigger("2026-12-22T10:31", "schedule", "2"), "takeover_of_unfinished_claim")
        self.assertEqual(self.science, [("2", "2026-12-22")])

    def test_a_rerun_of_the_claimant_resumes_its_own_claim(self):
        self.trigger("2026-12-22T04:00", "clock", "1", outcome="assessment_failed")
        self.assertEqual(self.trigger("2026-12-22T05:10", "clock", "1"), "rerun_of_claimant")
        self.assertEqual(read(self.db, "2026-12-22")["takeovers"], 0)

    def test_a_cron_twenty_hours_late_does_not_take_the_next_days_morning(self):
        # December 15's cron was created at 00:02 UTC on the 16th and spent the 16th's budget.
        reason = self.trigger("2026-12-16T00:02", "schedule", "1", pending=["2026-12-16T04:00"])
        self.assertEqual(reason, "clock_owns_todays_start")
        self.assertEqual(self.trigger("2026-12-16T04:00", "clock", "2"), "unclaimed")
        self.assertEqual(self.science, [("2", "2026-12-16")])

    def test_a_late_cron_crossing_midnight_never_spends_the_next_day(self):
        # D's clock failed; D's cron arrives at 23:45 and would reserve after midnight.
        self.trigger("2026-12-22T04:00", "clock", "1", outcome="assessment_failed")
        self.assertEqual(self.trigger("2026-12-22T23:45", "schedule", "2"), "normal_day_expired")
        self.assertEqual(self.trigger("2026-12-23T04:00", "clock", "3"), "unclaimed")
        self.assertEqual(self.science, [("1", "2026-12-22"), ("3", "2026-12-23")])

    def test_each_utc_day_is_independent_across_daylight_saving(self):
        start = date(2027, 3, 26)
        for offset in range(4):
            target = target_on(start + timedelta(days=offset))
            self.assertEqual(self.trigger(target.isoformat()[:16], "clock", f"c{offset}"), "unclaimed")
            self.assertEqual(self.trigger((target + timedelta(hours=7)).isoformat()[:16], "schedule", f"s{offset}"),
                             "normal_run_already_completed")
        self.assertEqual([day for _, day in self.science],
                         ["2027-03-26", "2027-03-27", "2027-03-28", "2027-03-29"])


class CommandLine(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "paper_scout.sqlite3"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args, event="workflow_dispatch", trigger="clock", run="7", now="2026-12-22T04:01:00+00:00"):
        env = dict(GITHUB_EVENT_NAME=event, PAPER_SCOUT_TRIGGER=trigger, GITHUB_RUN_ID=run,
                   GITHUB_RUN_ATTEMPT="1", PAPER_SCOUT_NOW=now)
        out, err = io.StringIO(), io.StringIO()
        with patch.dict(os.environ, env), redirect_stdout(out), redirect_stderr(err):
            code = daily_run.main([*args, "--database", str(self.db)])
        self.assertEqual(code, 0)
        return out.getvalue()

    def test_decide_writes_github_outputs(self):
        out = self.run_cli("decide")
        self.assertEqual(out.splitlines(), ["proceed=true", "reason=unclaimed", "day=2026-12-22"])

    def test_cron_reads_clock_targets_in_the_pending_command_format(self):
        out = self.run_cli("decide", "--clock-pending", "2026-12-22T04:00:00+00:00 2026-12-23T04:00:00+00:00",
                           event="schedule", trigger="", now="2026-12-22T03:40:00+00:00")
        self.assertIn("proceed=false", out)
        self.assertIn("reason=clock_owns_todays_start", out)

    def test_full_cycle_through_the_command_line(self):
        sqlite3.connect(self.db).close()
        self.assertEqual(self.run_cli("claim", "--day", "2026-12-22").splitlines(), ["ok=true", "reason=claimed"])
        self.assertEqual(self.run_cli("complete", "--day", "2026-12-22"), "")
        self.assertIn("reason=normal_run_already_completed", self.run_cli("decide", event="schedule", trigger="",
                                                                           run="8"))

    def test_a_claim_on_a_later_utc_day_is_refused_without_writing(self):
        sqlite3.connect(self.db).close()
        out = self.run_cli("claim", "--day", "2026-12-21")
        self.assertEqual(out.splitlines(), ["ok=false", "reason=normal_day_expired"])
        self.assertEqual(self.run_cli("claim", "--day", "").splitlines()[0], "ok=false")
        self.assertIsNone(read(self.db, "2026-12-22"))

    def test_manual_runs_neither_read_nor_write_the_record(self):
        self.assertIn("reason=not_a_normal_trigger", self.run_cli("decide", trigger="manual"))
        # Nothing reaches GITHUB_OUTPUT: a line without "=" would break the step.
        self.assertEqual(self.run_cli("claim", "--day", "2026-12-22", trigger="manual"), "")
        self.assertEqual(self.run_cli("complete", "--day", "2026-12-22", trigger="manual"), "")
        self.assertFalse(self.db.exists())


if __name__ == "__main__":
    unittest.main()
