import io
import json
import os
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from datetime import date, timedelta
from types import SimpleNamespace
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import daily_budget
from paper_scout.operational_preflight import (
    CostCeilingExceeded, DEFAULT_OPENROUTER_RUN_CEILING_USD as CEILING, MAX_PAPERS_PER_DAY, RunBudget,
)
from paper_scout.runtime_snapshot import STATE_PATHS, pack_snapshot, restore_snapshot
from paper_scout.state import PaperStore


class DailyAssessmentBudgetTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / STATE_PATHS[0]
        self.path.parent.mkdir(parents=True)
        self.day = date(2026, 12, 4)

    def test_only_one_reservation_can_start_and_priced_spend_survives_reruns(self):
        with ThreadPoolExecutor(4) as executor:
            owners = list(executor.map(lambda _: daily_budget.reserve_day(self.path, self.day), range(4)))
        [owner] = [o for o in owners if o]
        self.assertEqual(daily_budget.start_day(self.path, self.day, owner), 0)
        with self.assertRaises(ValueError):
            daily_budget.start_day(self.path, self.day, owner)
        daily_budget.settle_day(self.path, self.day, owner, 0, CEILING - .07, self.day)
        next_owner = daily_budget.reserve_day(self.path, self.day)
        prior = daily_budget.start_day(self.path, self.day, next_owner)
        budget = RunBudget(prior_daily_spend_usd=prior)
        budget.reserve("agent_memory")
        budget.record("agent_memory", openrouter_usd=.04)
        with self.assertRaises(CostCeilingExceeded):
            budget.reserve("deep_research")
        daily_budget.settle_day(self.path, self.day, next_owner, prior, .04, self.day)
        self.assertIsNone(daily_budget.reserve_day(self.path, self.day))

    def test_raised_limits_extend_the_same_utc_day_without_resetting_its_ledger(self):
        # A day that already used 100 attempts and $0.648 under an earlier limit keeps both
        # counters. A rerun may use only the remainder of the current daily allowance.
        owner = daily_budget.reserve_day(self.path, self.day)
        daily_budget.start_day(self.path, self.day, owner)
        daily_budget.settle_day(self.path, self.day, owner, 0, .648, self.day, 100)
        owner = daily_budget.reserve_day(self.path, self.day)
        self.assertIsNotNone(owner)
        prior = daily_budget.start_day(self.path, self.day, owner)
        self.assertAlmostEqual(prior, .648)
        budget = RunBudget(prior_daily_spend_usd=prior,
                           prior_daily_attempts=daily_budget.attempts_used(self.path, self.day))
        while budget.may_assess("agent_memory")[0]:
            budget.reserve("agent_memory")
            budget.record("agent_memory", gemini_calls=1, openrouter_usd=.0065)
        self.assertEqual(budget.total_assessed, MAX_PAPERS_PER_DAY - 100)
        self.assertEqual(budget.may_assess("deep_research")[1], "daily_paper_limit_reached")
        daily_budget.settle_day(self.path, self.day, owner, prior, budget.openrouter_spend_usd,
                                self.day, budget.total_assessed)
        self.assertEqual(daily_budget.attempts_used(self.path, self.day), MAX_PAPERS_PER_DAY)
        self.assertIsNone(daily_budget.reserve_day(self.path, self.day))
        # The next UTC day starts from zero, and a day near the spending ceiling cannot be claimed.
        tomorrow = self.day + timedelta(days=1)
        owner = daily_budget.reserve_day(self.path, tomorrow)
        daily_budget.start_day(self.path, tomorrow, owner)
        daily_budget.settle_day(self.path, tomorrow, owner, 0, CEILING - .04, tomorrow, 3)
        self.assertIsNone(daily_budget.reserve_day(self.path, tomorrow))

    def test_crash_after_checkpoint_cannot_reopen_the_allowance(self):
        for name in STATE_PATHS:
            PaperStore(self.root / name)
        owner = daily_budget.reserve_day(self.path, self.day)
        archive = self.root / "private-state.tar.gz"
        pack_snapshot(archive, self.root)
        daily_budget.start_day(self.path, self.day, owner)
        restored = self.root / "restored"
        restore_snapshot(archive, restored)
        path = restored / STATE_PATHS[0]
        self.assertIsNone(daily_budget.reserve_day(path, self.day))
        self.assertIsNone(daily_budget.reserve_day(path, self.day + timedelta(days=1)))
        self.assertIsNotNone(daily_budget.reserve_day(path, self.day + timedelta(days=2)))

    def test_attempts_survive_reruns_midnight_and_legacy_migration(self):
        import sqlite3
        with sqlite3.connect(self.path) as db:
            db.execute("CREATE TABLE operational_daily_budget(day TEXT PRIMARY KEY, spent REAL NOT NULL DEFAULT 0, owner TEXT, started INTEGER DEFAULT 0)")
            db.execute("INSERT INTO operational_daily_budget(day,spent) VALUES(?,.2)", (self.day.isoformat(),))
        self.assertIsNone(daily_budget.reserve_day(self.path, self.day))
        day = self.day + timedelta(days=1)
        owner = daily_budget.reserve_day(self.path, day)
        daily_budget.start_day(self.path, day, owner)
        daily_budget.settle_day(self.path, day, owner, 0, .11, day, MAX_PAPERS_PER_DAY - 1)
        owner = daily_budget.reserve_day(self.path, day)
        prior = daily_budget.start_day(self.path, day, owner)
        budget = RunBudget(prior_daily_attempts=daily_budget.attempts_used(self.path, day))
        budget.reserve("a")
        budget.record("a", gemini_calls=1)
        self.assertFalse(budget.may_assess("b")[0])
        tomorrow = day + timedelta(days=1)
        daily_budget.settle_day(self.path, day, owner, prior, .01, tomorrow, budget.total_assessed)
        self.assertIsNone(daily_budget.reserve_day(self.path, day))
        self.assertEqual(daily_budget.attempts_used(self.path, tomorrow), 1)

    def test_unsettled_private_claim_survives_crash_and_only_its_owner_can_run_it(self):
        names = {"arxiv:2611.21885", "canonical:arxiv:2611.21885"}
        owner = daily_budget.reserve_day(self.path, self.day, names)
        self.assertEqual(daily_budget.assessment_claims(self.path, owner, self.day), (set(), names))
        self.assertEqual(daily_budget.assessment_claims(self.path, None, self.day), (names, None))
        daily_budget.start_day(self.path, self.day, owner)
        tomorrow, later = self.day + timedelta(days=1), self.day + timedelta(days=2)
        self.assertEqual(daily_budget.assessment_claims(self.path, None, tomorrow), (names, None))
        other = daily_budget.reserve_day(self.path, later, {"different"})
        # The crashed claim is never settled, but it withholds its nominees only as long
        # as it holds the allowance; afterwards they return to ordinary selection.
        self.assertEqual(daily_budget.assessment_claims(self.path, other, later), (set(), {"different"}))
        self.assertEqual(daily_budget.assessment_claims(self.path, owner, later), ({"different"}, names))

    def test_a_settled_claim_releases_its_nominees_at_once(self):
        names = {"arxiv:2611.21885"}
        owner = daily_budget.reserve_day(self.path, self.day, names)
        daily_budget.start_day(self.path, self.day, owner)
        daily_budget.settle_day(self.path, self.day, owner, 0, .01, self.day, 1)
        self.assertEqual(daily_budget.assessment_claims(self.path, None, self.day), (set(), None))

    def test_assessment_starts_the_claimed_day_even_after_midnight(self):
        owner = daily_budget.reserve_day(self.path, self.day, {"a"})
        self.assertEqual(daily_budget.reservation_day(self.path, owner), self.day)
        self.assertEqual(daily_budget.start_day(self.path, daily_budget.reservation_day(self.path, owner), owner), 0)
        with self.assertRaises(ValueError):
            daily_budget.reservation_day(self.path, "unknown-owner")

    def test_midnight_and_invalid_provider_usage_fail_closed(self):
        owner = daily_budget.reserve_day(self.path, self.day)
        daily_budget.start_day(self.path, self.day, owner)
        tomorrow = self.day + timedelta(days=1)
        daily_budget.settle_day(self.path, self.day, owner, .15, .12, tomorrow)
        next_owner = daily_budget.reserve_day(self.path, tomorrow)
        self.assertAlmostEqual(daily_budget.start_day(self.path, tomorrow, next_owner), .12)
        yesterday = daily_budget.utc_day() - timedelta(days=1)
        with self.assertRaisesRegex(CostCeilingExceeded, "expired"):
            RunBudget(reservation_day=yesterday).reserve("engram")
        self.assertEqual(RunBudget.from_env({"PAPER_SCOUT_OPENROUTER_RUN_CEILING_USD": "5"}).openrouter_ceiling_usd, CEILING)
        for value in (None, -1, True, "unknown", float("nan"), .24):
            response = io.BytesIO(json.dumps({"data": {"usage_daily": value, "limit": .30,
                "limit_remaining": .06, "limit_reset": "daily"}}).encode())
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "fixture"}), patch.object(daily_budget, "urlopen", return_value=response):
                if value == .24:
                    self.assertEqual(daily_budget.provider_daily_budget(), (value, .06))
                else:
                    with self.assertRaises(ValueError):
                        daily_budget.provider_daily_budget()

    def test_shared_key_uses_daily_usage_and_any_tighter_provider_headroom(self):
        for limit in (None, .31, .30):
            data = {"usage_daily": .25, "limit": limit, "limit_remaining": .05 if limit else None}
            response = io.BytesIO(json.dumps({"data": data}).encode())
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "fixture"}), patch.object(daily_budget, "urlopen", return_value=response):
                self.assertEqual(daily_budget.provider_daily_budget(), (.25, .05 if limit else None))
        for remaining in (.01, -1):
            data = {"usage_daily": .25, "limit": None, "budgets": [{"limit_usd": 1, "remaining_usd": remaining}]}
            response = io.BytesIO(json.dumps({"data": data}).encode())
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "fixture"}), patch.object(daily_budget, "urlopen", return_value=response):
                if remaining < 0:
                    with self.assertRaises(ValueError):
                        daily_budget.provider_daily_budget()
                else:
                    self.assertEqual(daily_budget.provider_daily_budget(), (.25, .01))

    def test_other_clients_spend_on_a_shared_key_during_the_walk_counts(self):
        readings = iter([(.10, None), (.70, None), (.95, .02)])
        budget = RunBudget(prior_daily_spend_usd=.10, usage_probe=lambda: next(readings))
        budget.reserve("agent_memory")
        budget.record("agent_memory", openrouter_usd=.01)
        # Another client spent about $0.59 on the same key while this run walked.
        budget.reserve("agent_memory")
        self.assertAlmostEqual(budget.prior_daily_spend_usd, .69)
        budget.record("agent_memory", openrouter_usd=.01)
        # The provider's own remaining allowance is tighter still: $0.02 left.
        with self.assertRaises(CostCeilingExceeded):
            budget.reserve("agent_memory")
        self.assertAlmostEqual(budget.openrouter_ceiling_usd, .97)

    def test_an_unreadable_usage_refresh_stops_paid_work(self):
        def broken():
            raise ValueError("invalid usage")
        budget = RunBudget(usage_probe=broken)
        with self.assertRaises(CostCeilingExceeded):
            budget.reserve("agent_memory")
        self.assertEqual(budget.stopped_reason, "provider_daily_usage_unavailable")
        for malformed in ((None, 1.0), (float("nan"), None), (0.2, "unknown")):
            budget = RunBudget(usage_probe=lambda value=malformed: value)
            with self.assertRaises(CostCeilingExceeded):
                budget.reserve("agent_memory")
            self.assertEqual(budget.stopped_reason, "provider_daily_usage_unavailable")

    def test_spending_refusal_does_not_retire_a_manuscript(self):
        from paper_scout.operational_eligibility import retry_state
        receipt = {"execution": {"outcome": "not_assessed", "budget_stop": "daily_reservation_expired",
                                 "calls": [{"status": "success"}]}}
        self.assertEqual(retry_state("paper", [receipt] * 3).attempts, 0)
        for reason in ("google_projection_exceeds_ceiling", "google_price_unavailable"):   # an expired price, or a spent day
            receipt["execution"]["budget_stop"] = reason
            self.assertEqual(retry_state("paper", [receipt] * 3).attempts, 0)
        receipt["execution"]["budget_stop"] = "request_price_exceeds_daily_ceiling"
        self.assertFalse(retry_state("paper", [receipt] * 3).eligible)
        receipt["execution"]["budget_stop"] = "request_price_exceeds_remaining_budget"
        receipt["execution"]["calls"].append({"status": "contract_failure"})
        self.assertFalse(retry_state("paper", [receipt] * 3).eligible)

    def test_retry_cannot_spend_a_previous_calls_reservation_again(self):
        budget = RunBudget(prior_daily_spend_usd=CEILING - .05)
        payload = {"provider": {"max_price": {"prompt": 1.65, "completion": 4.95, "request": 0}},
                   "max_tokens": 4096, "messages": []}
        budget.check_openrouter_request([], payload)
        with self.assertRaises(CostCeilingExceeded):
            budget.check_openrouter_request([{"provider": "openrouter", "usage": {"cost_usd": .03}}], payload)
        self.assertEqual(budget.stopped_reason, "openrouter_projection_exceeds_ceiling")


    def test_expensive_first_request_never_reaches_transport(self):
        from unittest.mock import Mock
        from paper_scout.operational_preflight import active_run_budget
        from paper_scout.promotion_gate import call_model
        budget = RunBudget(prior_daily_spend_usd=CEILING - .05)
        payload = {"model": "deepseek/deepseek-v4-pro-0813",
                   "provider": {"max_price": {"prompt": 1.65, "completion": 4.95, "request": 0}},
                   "max_tokens": 4096, "messages": [{"role": "user", "content": "x" * 25000}]}
        http, calls = Mock(), []
        token = active_run_budget.set(budget)
        try:
            with self.assertRaisesRegex(CostCeilingExceeded, "request_price_exceeds_remaining_budget"):
                call_model("adjudicator", SimpleNamespace(provider="openrouter"), None, payload, http, calls, "run")
            http.post_json.assert_not_called()
            self.assertEqual(calls, [])
            self.assertTrue(budget.may_assess("agent_memory")[0])
            # Large enough that its upper bound exceeds the whole daily ceiling.
            payload["messages"][0]["content"] *= int(CEILING / (25000 * 1.65e-6)) + 2
            with self.assertRaisesRegex(CostCeilingExceeded, "request_price_exceeds_daily_ceiling"):
                budget.check_openrouter_request([], payload)
            payload["messages"][0]["content"] = "short"
            budget.check_openrouter_request([], payload)
        finally:
            active_run_budget.reset(token)

    def test_tighter_price_is_submitted_and_still_must_fit(self):
        from paper_scout.operational_preflight import active_run_budget
        from paper_scout.promotion_gate import request_payload
        from paper_scout.promotion_protocol import ADJUDICATOR_MODEL
        budget = RunBudget(prior_daily_spend_usd=CEILING - .14420142)
        token = active_run_budget.set(budget)
        try:
            settings = SimpleNamespace(provider="openrouter", model=ADJUDICATOR_MODEL)
            context = SimpleNamespace(canonical_id="p", source_hash="s", context_id="c", text="x"*140000)
            payload = request_payload("adjudicator", settings, context, {})
            self.assertEqual(payload["provider"]["max_price"], {"prompt": .26, "completion": .80, "request": 0})
            self.assertEqual(payload["model"], ADJUDICATOR_MODEL)
            budget.check_openrouter_request([], payload)
            budget.prior_daily_spend_usd = CEILING - .04
            with self.assertRaises(CostCeilingExceeded):
                budget.check_openrouter_request([], payload)
        finally:
            active_run_budget.reset(token)

    def test_failed_scope_screen_releases_reserved_day_with_zero_spend(self):
        from paper_scout import cli
        from paper_scout.operational_run import ResearchScreenUnavailable
        PaperStore(self.path)
        day = daily_budget.utc_day()
        owner = daily_budget.reserve_day(self.path, day)
        env = {"PAPER_SCOUT_DAILY_RESERVATION": owner, "GEMINI_API_KEY": "fixture",
               "OPENROUTER_API_KEY": "fixture"}
        args = SimpleNamespace(max_per_track=None, max_per_run=None, date=day.isoformat(),
                               build_time=None, dry_run=False, metrics=self.root / "metrics.json")
        with patch.dict(os.environ, env, clear=True), redirect_stdout(io.StringIO()), patch(
                "paper_scout.config.load_config", return_value=SimpleNamespace(sqlite_path=self.path)), patch(
                "paper_scout.operational_run.select_operational_candidates", side_effect=ResearchScreenUnavailable), patch(
                "paper_scout.daily_budget.provider_daily_budget") as billing:
            self.assertEqual(cli._operational_assess(args, None), 0)
        billing.assert_not_called()
        report = json.loads(args.metrics.read_text())
        self.assertEqual(report["budget"]["stopped_reason"], "research_screen_unavailable")
        self.assertEqual(report["cost"]["deepseek_cost_usd"], 0)
        self.assertIsNotNone(daily_budget.reserve_day(self.path, day))

    def test_operational_cli_reconciles_usage_then_fails_closed_on_an_unpriced_run(self):
        from paper_scout import cli
        from paper_scout.operational_eligibility import retry_state
        from paper_scout.operational_preflight import active_run_budget
        from paper_scout.operational_run import OperationalCandidate, TrackSelection
        from paper_scout.promotion_gate import PRIMARY_MODEL, ADJUDICATOR_MODEL
        PaperStore(self.path)
        c = OperationalCandidate("p", "agent_memory", 1, "Paper", retry_state("p", []))
        args = SimpleNamespace(max_per_track=None, max_per_run=None, date=self.day.isoformat(),
                               build_time=None, dry_run=False, metrics=self.root / "metrics.json")
        priors = []
        def walk(selected, configs, budget, metrics, summaries):
            self.assertIs(active_run_budget.get(), budget)
            priors.append(budget.prior_daily_spend_usd)
            budget.record(c.track, openrouter_usd=.035)
            if len(priors) == 2:
                metrics.unknown_cost_calls = 1

        env = {"GEMINI_API_KEY": "fixture", "OPENROUTER_API_KEY": "fixture",
               "PAPER_SCOUT_QUALITY_LLM_MODEL": PRIMARY_MODEL, "PAPER_SCOUT_QUALITY_ADJUDICATOR_MODEL": ADJUDICATOR_MODEL}
        with patch.dict(os.environ, env, clear=True), redirect_stdout(io.StringIO()), patch(
            "paper_scout.config.load_config", return_value=SimpleNamespace(sqlite_path=self.path)), patch(
            "paper_scout.operational_run.select_operational_candidates", return_value=([c], {c.track: TrackSelection(c.track)})), patch(
            "paper_scout.daily_budget.provider_daily_budget", return_value=(.15, None)), patch.object(cli, "_assess_selected", side_effect=walk):
            for _ in range(3):
                os.environ["PAPER_SCOUT_DAILY_RESERVATION"] = daily_budget.reserve_day(
                    self.path, daily_budget.utc_day(), {"p"}) or ""
                self.assertEqual(cli._operational_assess(args, None), 0)
        self.assertEqual(priors, [.15, .185])
        self.assertEqual(json.loads(args.metrics.read_text())["budget"]["stopped_reason"], "daily_reservation_unavailable")
