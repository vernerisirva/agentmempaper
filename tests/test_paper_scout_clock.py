"""The daily clock and its wiring into paper-scout.yml, without calling GitHub."""
from __future__ import annotations

from contextlib import redirect_stdout
from datetime import UTC, datetime, timedelta
import importlib.util
import io
import os
from pathlib import Path
import random
import re
import sys
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("paper_scout_clock", ROOT / ".github/scripts/paper_scout_clock.py")
clock = importlib.util.module_from_spec(spec)
sys.modules["paper_scout_clock"] = clock
spec.loader.exec_module(clock)


def at(text: str) -> datetime:
    return datetime.fromisoformat(text).replace(tzinfo=UTC)


def run(run_id, target, status="waiting", event="workflow_dispatch", dry=False):
    title = f"Paper Scout clock · target {target}" + (" · dry run" if dry else "")
    return dict(id=run_id, display_title=title, status=status, event=event)


class FakeGitHub:
    """Records every API call; serves a fixed clock-run listing and environment timers."""

    def __init__(self, runs=(), timers=None, fail_posts=0):
        self.runs = list(runs)
        self.timers = {m: m for m in clock.WAITS} if timers is None else timers
        self.posts = []
        self.fail_posts = fail_posts

    def __call__(self, *args, payload=None):
        method, path = args[1], args[2]
        if method == "GET" and "/environments/" in path:
            minutes = int(path.rsplit("-", 1)[1])
            timer = self.timers.get(minutes)
            rules = [] if timer is None else [dict(type="wait_timer", wait_timer=timer)]
            return dict(protection_rules=rules)
        if method == "GET" and path.endswith("per_page=50"):
            return dict(workflow_runs=self.runs)
        if method == "POST":
            if self.fail_posts:
                self.fail_posts -= 1
                raise RuntimeError("GitHub API call failed")
            self.posts.append((path.split("/")[-2], payload["inputs"]))
            if path.split("/")[-2] == clock.CLOCK_WORKFLOW:
                self.runs.append(run(10**9 + len(self.posts), payload["inputs"]["target_utc"]))
            return {}
        raise AssertionError(args)

    def scout_dispatches(self):
        return [inputs for workflow, inputs in self.posts if workflow == clock.SCOUT_WORKFLOW]

    def armed(self):
        return [inputs["target_utc"] for workflow, inputs in self.posts if workflow == clock.CLOCK_WORKFLOW]


class Harness(unittest.TestCase):
    def call(self, fake, argv, now, run_id="500"):
        out = io.StringIO()
        env = dict(PAPER_SCOUT_NOW=now.isoformat(), GITHUB_RUN_ID=run_id)
        env.pop("GITHUB_OUTPUT", None)
        with patch.object(clock, "_gh", fake), patch.object(clock.time, "sleep") as sleep, \
                patch.dict(os.environ, env), redirect_stdout(out):
            os.environ.pop("GITHUB_OUTPUT", None)
            code = clock.main(argv)
        return code, out.getvalue(), sleep


class WaitPlans(unittest.TestCase):
    def test_timers_end_before_the_target_and_leave_a_short_final_sleep(self):
        rng = random.Random(20261221)
        now = at("2026-12-21T10:00")
        for _ in range(2000):
            target = now + timedelta(minutes=rng.randint(4, int(clock.MAX_HORIZON.total_seconds() // 60)))
            waits = clock.plan_waits(now, target)
            self.assertEqual(waits, sorted(waits, reverse=True))
            self.assertEqual(len(set(waits)), len(waits))
            estimated = timedelta(minutes=sum(waits)) + clock.JOB_OVERHEAD * len(waits)
            self.assertLessEqual(now + estimated, target - clock.SAFETY)
            # Even if every waiting job started instantly, the remainder fits the fire job.
            self.assertLess(target - now - timedelta(minutes=sum(waits)), clock.MAX_FINAL_SLEEP)

    def test_a_full_day_ahead(self):
        self.assertEqual(clock.plan_waits(at("2026-12-21T10:00"), at("2026-12-22T04:00")), [960, 60, 30, 15])

    def test_target_format(self):
        self.assertEqual(clock.stamp(clock.parse("2026-12-22T04:00Z")), "2026-12-22T04:00Z")
        for bad in ("next", "2026-12-22 04:00", "2026-12-22T04:00:00Z", ""):
            with self.assertRaises(ValueError):
                clock.parse(bad)


class Deduplication(unittest.TestCase):
    def test_lowest_run_id_keeps_each_target(self):
        runs = [dict(id=5, target="A"), dict(id=7, target="A"), dict(id=3, target="B")]
        self.assertTrue(clock.keeps_target(5, "A", runs))
        self.assertFalse(clock.keeps_target(7, "A", runs))
        self.assertTrue(clock.keeps_target(9, "C", runs))

    def test_only_unfinished_real_clock_runs_count(self):
        page = dict(workflow_runs=[
            run(1, "2026-12-22T04:00Z"),
            run(2, "2026-12-22T04:00Z", status="completed"),
            run(3, "2026-12-22T04:00Z", dry=True),
            run(4, "2026-12-22T04:00Z", event="push"),
            dict(id=5, display_title="Paper Scout clock · target next", status="waiting", event="workflow_dispatch"),
            run(6, "2026-12-23T04:00Z", status="queued"),
        ])
        self.assertEqual([(r["id"], r["target"]) for r in clock.clock_runs(page)],
                         [(1, "2026-12-22T04:00Z"), (6, "2026-12-23T04:00Z")])


class Plan(Harness):
    NOW = at("2026-12-21T10:00")

    def test_plan_arms_the_requested_target(self):
        code, out, _ = self.call(FakeGitHub(), ["plan", "--target", "2026-12-22T04:00Z"], self.NOW)
        self.assertEqual(code, 0)
        self.assertIn("armed=true", out)
        self.assertIn("w960=1", out)
        self.assertIn("w480=0", out)

    def test_next_hands_over_to_a_clock_that_names_its_target(self):
        fake = FakeGitHub()
        _, out, _ = self.call(fake, ["plan", "--target", "next"], self.NOW)
        self.assertIn("target=2026-12-22T04:00Z", out)
        self.assertIn("armed=false", out)
        self.assertEqual(fake.armed(), ["2026-12-22T04:00Z"])
        self.assertEqual([i["dry_run"] for _, i in fake.posts], ["false"])
        fake = FakeGitHub()
        self.call(fake, ["plan", "--target", "next", "--dry-run"], self.NOW)
        self.assertEqual([i["dry_run"] for _, i in fake.posts], ["true"])
        fake = FakeGitHub([run(400, "2026-12-22T04:00Z")])
        _, out, _ = self.call(fake, ["plan", "--target", "next"], self.NOW)
        self.assertIn("already armed", out)
        self.assertEqual(fake.posts, [])

    def test_a_later_duplicate_stands_down(self):
        fake = FakeGitHub([run(400, "2026-12-22T04:00Z")])
        _, out, _ = self.call(fake, ["plan", "--target", "2026-12-22T04:00Z"], self.NOW, run_id="500")
        self.assertIn("armed=false", out)
        self.assertNotIn("=1", out)

    def test_a_dry_run_neither_stands_down_nor_blocks_a_real_clock(self):
        fake = FakeGitHub([run(400, "2026-12-22T04:00Z")])
        _, out, _ = self.call(fake, ["plan", "--target", "2026-12-22T04:00Z", "--dry-run"], self.NOW, run_id="500")
        self.assertIn("armed=true", out)
        fake = FakeGitHub([run(400, "2026-12-22T04:00Z", dry=True)])
        _, out, _ = self.call(fake, ["plan", "--target", "2026-12-22T04:00Z"], self.NOW, run_id="500")
        self.assertIn("armed=true", out)

    def test_targets_outside_the_horizon_are_refused(self):
        for target in ("2026-12-21T09:00Z", "2026-12-23T04:00Z"):
            code, _, _ = self.call(FakeGitHub(), ["plan", "--target", target], self.NOW)
            self.assertEqual(code, 1)

    def test_a_missing_or_altered_timer_stops_the_clock(self):
        # GitHub would create a missing environment WITHOUT a timer and fire at once.
        for timers in ({m: m for m in clock.WAITS if m != 60}, {**{m: m for m in clock.WAITS}, 15: 1}):
            with self.assertRaisesRegex(RuntimeError, "wait timer"):
                self.call(FakeGitHub(timers=timers), ["plan", "--target", "2026-12-22T04:00Z"], self.NOW)


class Fire(Harness):
    TARGET = "2026-12-22T04:00Z"

    def test_fire_sleeps_to_the_target_dispatches_once_and_arms_tomorrow(self):
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress")])
        code, _, sleep = self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-22T03:41"))
        self.assertEqual(code, 0)
        self.assertAlmostEqual(sleep.call_args.args[0], 19 * 60)
        self.assertEqual(fake.scout_dispatches(), [{"trigger": "clock"}])
        self.assertEqual(fake.armed(), ["2026-12-23T04:00Z"])

    def test_the_later_start_carries_over_midwinter_and_both_clock_changes(self):
        # The last start at the earlier time hands over to 06:30 Stockholm, and so does every one after it.
        for target, following in (("2026-12-23T04:00Z", "2026-12-24T05:30Z"), ("2026-12-24T05:30Z", "2026-12-25T05:30Z"),
                                  ("2027-03-27T05:30Z", "2027-03-28T04:30Z"), ("2027-10-30T04:30Z", "2027-10-31T05:30Z")):
            with self.subTest(target=target):
                fake = FakeGitHub([run(500, target, status="in_progress")])
                self.call(fake, ["fire", "--target", target], clock.parse(target))
                self.assertEqual(fake.scout_dispatches(), [{"trigger": "clock"}])
                self.assertEqual(fake.armed(), [following])

    def test_tomorrows_clock_is_not_armed_twice(self):
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress"), run(501, "2026-12-23T04:00Z")])
        self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-22T04:00"))
        self.assertEqual(fake.armed(), [])

    def test_a_late_fire_dispatches_at_once(self):
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress")])
        _, out, sleep = self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-22T04:07"))
        sleep.assert_not_called()
        self.assertIn("420 s after target", out)
        self.assertEqual(len(fake.scout_dispatches()), 1)

    def test_timers_that_end_hours_early_never_start_the_run_early(self):
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress")])
        code, _, sleep = self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-21T22:00"))
        self.assertEqual(code, 1)
        sleep.assert_not_called()
        self.assertEqual(fake.scout_dispatches(), [])
        self.assertEqual(fake.armed(), ["2026-12-23T04:00Z"])

    def test_a_duplicate_that_slipped_through_does_not_dispatch_or_arm(self):
        fake = FakeGitHub([run(400, self.TARGET, status="in_progress"), run(500, self.TARGET, status="in_progress")])
        self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-22T04:00"), run_id="500")
        self.assertEqual((fake.scout_dispatches(), fake.armed()), ([], []))

    def test_a_failed_listing_never_loses_the_morning(self):
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress")])
        listing = fake.__call__

        def broken(*args, payload=None):
            if args[1] == "GET" and args[2].endswith("per_page=50"):
                raise RuntimeError("GitHub API call failed")
            return listing(*args, payload=payload)
        code, out, _ = self.call(broken, ["fire", "--target", self.TARGET], at("2026-12-22T04:00"))
        self.assertEqual(code, 0)
        self.assertIn("without the duplicate check", out)
        self.assertEqual(fake.scout_dispatches(), [{"trigger": "clock"}])
        self.assertEqual(fake.armed(), ["2026-12-23T04:00Z"])

    def test_reads_are_retried(self):
        calls = []

        def flaky(command, **kwargs):
            calls.append(command)
            ok = len(calls) == 3
            return type("R", (), dict(returncode=0 if ok else 1, stdout='{"x": 1}' if ok else ""))()
        with patch.object(clock.subprocess, "run", flaky), patch.object(clock.time, "sleep"):
            self.assertEqual(clock._gh("--method", "GET", "repos/x"), {"x": 1})
        self.assertEqual(len(calls), 3)
        calls.clear()
        with patch.object(clock.subprocess, "run", flaky), self.assertRaises(RuntimeError):
            clock._gh("--method", "POST", "repos/x", payload={})
        self.assertEqual(len(calls), 1, "writes are not blindly repeated")

    def test_a_dry_run_dispatches_nothing(self):
        fake = FakeGitHub()
        code, _, _ = self.call(fake, ["fire", "--target", self.TARGET, "--dry-run"], at("2026-12-22T03:50"))
        self.assertEqual((code, fake.posts), (0, []))

    def test_transient_dispatch_failures_are_retried_and_tomorrow_is_armed_regardless(self):
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress")], fail_posts=2)
        self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-22T04:00"))
        self.assertEqual(fake.scout_dispatches(), [{"trigger": "clock"}])
        fake = FakeGitHub([run(500, self.TARGET, status="in_progress")], fail_posts=clock.DISPATCH_TRIES)
        with self.assertRaises(RuntimeError):
            self.call(fake, ["fire", "--target", self.TARGET], at("2026-12-22T04:00"))
        self.assertEqual(fake.armed(), ["2026-12-23T04:00Z"])


class Watchdog(Harness):
    def test_ensure_never_arms_a_clock_that_cannot_wait(self):
        fake = FakeGitHub(timers={})
        with self.assertRaisesRegex(RuntimeError, "wait timer"):
            self.call(fake, ["ensure"], at("2026-12-22T10:30"))
        self.assertEqual(fake.posts, [])

    def test_ensure_arms_a_missing_clock_only(self):
        fake = FakeGitHub()
        self.call(fake, ["ensure"], at("2026-12-22T10:30"))
        self.assertEqual(fake.armed(), ["2026-12-23T04:00Z"])
        self.call(fake, ["ensure"], at("2026-12-22T10:31"))
        self.assertEqual(fake.armed(), ["2026-12-23T04:00Z"])

    def test_ensure_and_next_arm_the_later_start(self):
        for command in (["ensure"], ["plan", "--target", "next"]):
            fake = FakeGitHub()
            self.call(fake, command, at("2026-12-24T07:00"))
            self.assertEqual(fake.armed(), ["2026-12-25T05:30Z"])

    def test_pending_lists_targets_for_the_claim_decision(self):
        fake = FakeGitHub([run(1, "2026-12-22T04:00Z"), run(2, "2026-12-22T04:00Z", dry=True)])
        _, out, _ = self.call(fake, ["pending"], at("2026-12-22T03:40"))
        self.assertEqual(out.strip(), "targets=2026-12-22T04:00:00+00:00")


class Workflows(unittest.TestCase):
    def load(self, name):
        return yaml.load((ROOT / ".github/workflows" / name).read_text(), Loader=yaml.BaseLoader)

    def test_the_clock_waits_on_one_timer_environment_per_wait(self):
        workflow = self.load("paper-scout-clock.yml")
        self.assertNotIn("concurrency", workflow, "a waiting clock must never hold the production writer's group")
        self.assertEqual(workflow["permissions"], {"actions": "write", "contents": "read"})
        jobs = workflow["jobs"]
        previous = None
        for minutes in clock.WAITS:
            job = jobs[f"wait-{minutes}"]
            self.assertEqual(job["environment"], {"name": clock.ENVIRONMENT.format(minutes), "deployment": "false"})
            self.assertIn("!cancelled()", job["if"])
            self.assertIn(f"needs.plan.outputs.w{minutes} == '1'", job["if"])
            self.assertEqual(job["needs"], "plan" if previous is None else ["plan", previous])
            self.assertNotIn("secrets.", str(job))
            self.assertEqual(job["permissions"], {})
            previous = f"wait-{minutes}"
        fire = jobs["fire"]
        self.assertEqual(fire["needs"], ["plan", *[f"wait-{m}" for m in clock.WAITS]])
        self.assertGreater(int(fire["timeout-minutes"]), clock.MAX_FINAL_SLEEP.total_seconds() / 60)
        self.assertNotIn("secrets.", str(workflow))

    def test_the_run_name_carries_the_target_the_deduplication_reads(self):
        name = self.load("paper-scout-clock.yml")["run-name"]
        rendered = name.replace("${{ inputs.target_utc }}", "2026-12-22T04:00Z")
        self.assertEqual(clock.TITLE.search(rendered)[1], "2026-12-22T04:00Z")
        self.assertIn(f"' · {clock.DRY_RUN_TITLE}'", name)

    def test_paper_scout_runs_one_claim_job_before_the_science_job(self):
        from paper_scout.workflow_history import CLOCK_TITLE
        workflow = self.load("paper-scout.yml")
        self.assertIn(f"'{CLOCK_TITLE}'", workflow["run-name"])
        self.assertEqual(list(workflow["jobs"]), ["claim", "scout", "reading-list"])
        self.assertEqual(workflow["on"]["workflow_dispatch"]["inputs"]["trigger"]["default"], "manual")
        claim, scout = workflow["jobs"]["claim"], workflow["jobs"]["scout"]
        self.assertEqual(scout["needs"], "claim")
        self.assertIn("needs.claim.outputs.proceed == 'true'", scout["if"])
        # A failed claim job never blocks manual, recovery or deployment runs.
        self.assertIn("!cancelled()", scout["if"])
        self.assertIn("(github.event_name != 'schedule' && inputs.trigger != 'clock')", scout["if"])
        self.assertIn("day", claim["outputs"])
        ensure = next(s for s in claim["steps"] if s.get("name") == "Keep the daily clock armed")
        self.assertEqual(ensure["if"], "${{ !cancelled() }}")
        for job in (claim, scout):
            self.assertEqual(job["env"]["NORMAL_DAILY"],
                             "${{ github.event_name == 'schedule' || inputs.trigger == 'clock' }}")
        # The claim job reads state and dispatches clocks; it never persists or reaches a model.
        self.assertEqual(claim["permissions"], {"actions": "write", "contents": "read"})
        carriers = [s["name"] for s in claim["steps"] if "PAPER_SCOUT_STATE_TOKEN" in (s.get("env") or {})]
        self.assertEqual(carriers, ["Restore private state to read the normal-run record"])
        text = str(claim)
        for forbidden in ("paper_scout_state.py persist", "prepare_paper_scout_state", "GEMINI", "OPENROUTER", "OPENAI"):
            self.assertNotIn(forbidden, text)
        checkout = next(s for s in claim["steps"] if s.get("uses", "").startswith("actions/checkout@"))
        self.assertEqual(checkout["with"]["persist-credentials"], "false")
        guard = claim["steps"][0]
        self.assertIn("inputs.trigger == 'clock'", guard["if"])
        self.assertIn("exit 1", guard["run"])

    def test_the_claim_is_made_after_restore_and_completed_only_after_assessment(self):
        steps = [s.get("name") for s in self.load("paper-scout.yml")["jobs"]["scout"]["steps"]]
        order = [steps.index(name) for name in (
            "Verify restored state integrity", "Scientific credential preflight", "Claim the normal daily run",
            "Plan the bounded manuscript batch", "Reserve daily assessment budget in private state",
            "Bounded scientific assessment", "Record normal daily completion",
            "Prepare consistent Paper Scout state snapshot", "Persist private Paper Scout state")]
        self.assertEqual(order, sorted(order))
        self.assertEqual(steps.index("Plan the bounded manuscript batch"), steps.index("Claim the normal daily run") + 1)
        job = self.load("paper-scout.yml")["jobs"]["scout"]["steps"]
        claim = job[steps.index("Claim the normal daily run")]
        self.assertIn("--day \"$CLAIM_DAY\"", claim["run"])
        self.assertEqual(claim["env"]["CLAIM_DAY"], "${{ needs.claim.outputs.day }}")
        for name in ("Plan the bounded manuscript batch", "Reserve daily assessment budget in private state"):
            self.assertIn("steps.normal-claim.outputs.ok != 'false'", job[steps.index(name)]["if"])
        complete = job[steps.index("Record normal daily completion")]
        self.assertIn("steps.assess.outcome == 'success'", complete["if"])
        self.assertIn("steps.normal-claim.outputs.ok == 'true'", complete["if"])
        self.assertIn("success()", complete["if"])
        self.assertNotIn("reserve-budget", complete["if"], "a skipped assessment never completes the day")

    def test_clock_dispatches_use_the_scheduled_limits(self):
        text = (ROOT / ".github/workflows/paper-scout.yml").read_text()
        normal = "(github.event_name == 'schedule' || inputs.trigger == 'clock')"
        self.assertEqual(len(re.findall(re.escape(f"MAX_ATTEMPTS: ${{{{ {normal} && '300'"), text)), 2)
        self.assertEqual(len(re.findall(re.escape(f"PAPER_SCOUT_ASSESSMENT_IDS: ${{{{ {normal} && 'automatic'"), text)), 2)
        self.assertNotIn("github.event_name == 'schedule' && '", text.replace(normal, ""))


class Reporting(unittest.TestCase):
    def test_clock_runs_are_labelled_apart_from_manual_dispatches(self):
        from paper_scout import workload
        env = dict(GITHUB_ACTIONS="true", GITHUB_EVENT_NAME="workflow_dispatch", PAPER_SCOUT_TRIGGER="clock",
                   PAPER_SCOUT_WORKLOAD="science", GITHUB_RUN_ID="42", GITHUB_RUN_ATTEMPT="1")
        origin = workload.current(env)
        self.assertEqual(origin, dict(event="clock", purpose="science", run_id="42", attempt="1"))
        self.assertEqual(workload.label(origin), "Daily clock · Scientific assessment")
        self.assertEqual(workload.scientific_origin(origin, "42-1"), origin)
        self.assertEqual(workload.current(dict(env, PAPER_SCOUT_TRIGGER="manual"))["event"], "workflow_dispatch")

    def test_timing_separates_clock_starts_cron_fallbacks_and_stand_downs(self):
        from paper_scout.deadlines import normal_start_timing
        runs = [dict(workflow="paper-scout.yml", event="schedule", attempt=1, created_at="2026-12-23T10:40:00Z",
                     result="failure", job="skipped"),
                dict(workflow="paper-scout.yml", event="schedule", attempt=1, created_at="2026-12-22T10:40:00Z",
                     result="success", job="skipped"),
                dict(workflow="paper-scout.yml", event="clock", attempt=1, created_at="2026-12-22T04:01:00Z",
                     result="success", job="success"),
                dict(workflow="paper-scout.yml", event="schedule", attempt=1, created_at="2026-12-21T09:51:00Z",
                     result="success", job="success")]
        text = normal_start_timing(dict(runs=runs))
        # A failed claim job skips the scout job too, but it is a failure, not a stand-down.
        self.assertIn("1 started by the daily clock and 2 by the 03:37 UTC fallback cron", text)
        self.assertIn("2/3 ended successfully", text)
        self.assertIn("1 triggers stood down", text)
        self.assertIn("Latest fallback cron start created 423 min after its nominal time", text)
        self.assertEqual(normal_start_timing({}), "No normal daily first attempts recorded yet.")

    def test_clock_delay_uses_the_start_time_of_its_own_day(self):
        from paper_scout.deadlines import normal_start_timing
        for created, minutes in (("2026-12-23T04:02:00Z", 2), ("2026-12-24T05:33:00Z", 3)):
            row = dict(workflow="paper-scout.yml", event="clock", attempt=1, created_at=created,
                       result="success", job="success")
            self.assertIn(f"Latest clock start created {minutes} min after its nominal time",
                          normal_start_timing(dict(runs=[row])))

    def test_history_recognises_the_clock_run_name(self):
        from paper_scout import workflow_history
        row = dict(workflow="paper-scout.yml", event="clock", run_id=9, attempt=1,
                   created_at="2026-12-22T04:01:00Z", updated_at="2026-12-22T04:50:00Z",
                   result="success", job="success", assessment="success", health="skipped", publication="success")
        public = workflow_history._public(dict(captured_at="2026-12-22T05:00:00Z", runs=[row]))
        self.assertEqual(public["runs"][0]["event"], "clock")
        self.assertIn("Daily clock", workflow_history.render(public))


if __name__ == "__main__":
    unittest.main()
