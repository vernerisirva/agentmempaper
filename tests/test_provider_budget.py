from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import daily_budget as daily, provider_suspension
from paper_scout.http import HttpClient
from paper_scout.operational_preflight import CostCeilingExceeded, RunBudget
from paper_scout.provider_budget import EXPIRES, ProviderLedger, MINI, NANO, LIMIT, USD, prices, bound, charge


DAY = date(2026, 12, 21)
GEMINI = "gemini-3.8-flash"


def request(model=GEMINI, size=1):
    output = "max_tokens" if model == GEMINI else "max_completion_tokens"
    return dict(model=model, messages=[dict(role=r, content="x"*size) for r in ("system", "user")],
                **{output: 4096})


class DirectBudgetTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "private.sqlite3"
        self.addCleanup(patch.stopall)
        self.today = patch.object(daily, "utc_day", return_value=DAY).start()
        # The owner's OpenAI suspension is pinned in test_provider_suspension.
        # These tests keep exercising the ledger a resumption would use.
        patch.object(provider_suspension, "SUSPENDED", frozenset()).start()
        self.start(DAY)

    def start(self, day):
        self.owner = daily.reserve_day(self.path, day, needs_router=False)
        prior = daily.start_day(self.path, day, self.owner)
        self.budget = RunBudget(prior_daily_spend_usd=prior)
        self.ledger = ProviderLedger(self.path, day, self.owner)

    def test_pinned_rates_and_limits(self):
        self.assertEqual(prices("google", GEMINI, DAY), (750, 3750))
        self.assertEqual(prices("google", GEMINI, date(2027, 1, 1)), (1500, 7500))
        self.assertEqual(prices("openai", MINI, DAY), (750, 4500))
        self.assertEqual(prices("openai", NANO, DAY), (200, 1250))
        for provider, model, day in (("google", MINI, DAY), ("openai", "latest", DAY),
                                    ("google", GEMINI, date(2026, 12, 18)), ("google", GEMINI, EXPIRES["google"] + timedelta(days=1)),
                                    ("openai", MINI, date(2027, 2, 1)), ("openrouter", GEMINI, DAY)):
            with self.assertRaises(CostCeilingExceeded):
                prices(provider, model, day)
        for option in (dict(tools=[]),dict(max_tokens=True),dict(max_tokens=4097),dict(messages=[])):
            with self.assertRaises(CostCeilingExceeded):
                bound("google", request() | option, DAY)

    def test_aggregate_limits_and_other_provider_can_continue(self):
        for provider, model in (("openai", MINI), ("google", GEMINI)):
            payload = request(model, 200000)
            maximum, _ = bound(provider, payload, DAY)
            capacity = LIMIT[provider] // maximum
            def reserve(i):
                try:
                    self.ledger.reserve(provider+str(i), provider, payload)
                    return 1
                except CostCeilingExceeded:
                    return 0
            with ThreadPoolExecutor(5) as pool:
                self.assertEqual(sum(pool.map(reserve, range(capacity+4))), capacity)
            self.assertLessEqual(self.ledger.report(self.budget)["providers"][provider]["used_usd"],
                                 LIMIT[provider] / USD)
        self.budget.check_openrouter_request([], {"provider":{"max_price":{
            "prompt":1.65, "completion":4.95, "request":0}}, "max_tokens":4096})
        with patch("paper_scout.provider_budget.TOTAL", 3*USD):
            with self.assertRaisesRegex(CostCeilingExceeded, "combined"):
                self.ledger.reserve("last", "openai", request(NANO))

    def test_unknown_charge_preserves_maximum_and_idempotency(self):
        maximum, output = bound("google", request(), DAY)
        self.ledger.reserve("ref", "google", request())
        with self.assertRaises(sqlite3.IntegrityError):
            self.ledger.reserve("ref", "google", request())
        self.assertEqual(self.ledger.settle("ref", {}), maximum / USD)
        with self.assertRaises(ValueError):
            self.ledger.settle("ref", {}, unsent=True)
        for usage in ({"prompt_tokens": 1, "completion_tokens": -1, "total_tokens": 2},
                      {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": float("nan")}):
            self.assertEqual(charge("google", GEMINI, DAY, usage, output, maximum)[0], maximum)
        with self.assertRaises(CostCeilingExceeded):
            charge("google", GEMINI, DAY, dict(prompt_tokens=999999,completion_tokens=1,total_tokens=1000000),
                   output, maximum)

    def test_commitments_survive_interruptions_and_cross_day_settlement(self):
        self.ledger.reserve("job", "openai", request(MINI), benchmark=True, batch=True)
        self.ledger.reserve("google", "google", request())
        tomorrow = DAY + timedelta(days=1)
        self.today.return_value = tomorrow
        with self.assertRaises(CostCeilingExceeded):
            self.ledger.reserve("late", "google", request())
        usage = dict(prompt_tokens=1000, completion_tokens=100, total_tokens=1100)
        charged = self.ledger.settle("google", usage)
        self.assertEqual(charged, (1000*750 + 4096*3750)/USD)
        daily.settle_day(self.path, DAY, self.owner, 0, .1, tomorrow, attempts=1)
        self.start(tomorrow)
        before = self.ledger.report(self.budget)
        self.assertEqual(before["providers"]["google"]["used_usd"], charged)
        with self.assertRaises(ValueError):
            self.ledger.settle("job", {})
        self.assertEqual(self.ledger.settle("job", usage), .0012)
        self.assertEqual(daily.attempts_used(self.path, tomorrow), 2)
        with self.assertRaises(ValueError):
            self.ledger.settle("job", usage)
        self.assertEqual(self.ledger.report(self.budget)["providers"]["openai"]["used_usd"], .0012)

    def test_experiment_cap_is_atomic_and_does_not_consume_science_reserve(self):
        def reserve(i):
            try:
                self.ledger.reserve(str(i), "openai", request(MINI), benchmark=True)
                return 1
            except CostCeilingExceeded:
                return 0
        with patch.dict("os.environ", {"PAPER_SCOUT_EXPERIMENT_SLOTS": "3"}):
            with ThreadPoolExecutor(5) as pool:
                self.assertEqual(3, sum(pool.map(reserve, range(9))))
        with patch.dict("os.environ", {"PAPER_SCOUT_EXPERIMENT_SLOTS": "invalid"}):
            with self.assertRaisesRegex(CostCeilingExceeded, "invalid_experiment"):
                self.ledger.reserve("unknown", "openai", request(MINI), benchmark=True)
        with patch.dict("os.environ", {"PAPER_SCOUT_SCIENCE_GOOGLE_USD": "9"}):
            with self.assertRaisesRegex(CostCeilingExceeded, "production_funds"):
                self.ledger.reserve("blocked", "google", request(), benchmark=True)
            self.ledger.reserve("science", "google", request())
        self.assertEqual(3, daily.attempts_used(self.path, DAY))

    def test_batch_commitment_counts_on_intermediate_utc_dates_after_settlement(self):
        self.ledger.reserve("rolling", "openai", request(MINI), benchmark=True, batch=True)
        with sqlite3.connect(self.path) as db:
            db.execute("UPDATE operational_provider_calls SET ended=?,debit=25,basis='estimated'",
                       (str(DAY+timedelta(days=2)),))
            self.assertEqual(1, daily.benchmark_attempts(db, DAY+timedelta(days=1)))
            self.assertEqual(0, daily.benchmark_attempts(db, DAY+timedelta(days=3)))
        db.close()

    def test_benchmark_when_router_exhausted_and_legacy_day_closed(self):
        daily.settle_day(self.path, DAY, self.owner, 0, 3, DAY, attempts=283)
        self.assertIsNone(daily.reserve_day(self.path, DAY))
        self.start(DAY)
        self.ledger.reserve("oa", "openai", request(MINI), benchmark=True)
        self.ledger.settle("oa", dict(prompt_tokens=1, completion_tokens=1, total_tokens=2))
        with self.assertRaisesRegex(CostCeilingExceeded, "reserved_production_slots"):
            self.ledger.reserve("oa2", "openai", request(MINI), benchmark=True)
        self.assertEqual(daily.attempts_used(self.path, DAY), 284)
        self.assertEqual(self.ledger.report(self.budget)["providers"]["openrouter"]["remaining_usd"], 0)

    def test_exclusive_claim_and_unmetered_inference_denied(self):
        with self.assertRaises(ValueError):
            ProviderLedger(self.path, DAY, "stale")
        with patch("paper_scout.http._send") as network:
            with self.assertRaisesRegex(RuntimeError, "reserved"):
                HttpClient().post_json("https://api.openai.com/v1/chat/completions",
                                       request(MINI), headers={"Authorization":"Bearer fixture"})
            network.assert_not_called()

    def test_refused_manual_inference_never_creates_call_or_technical_deferral(self):
        from test_conditional_adjudication import gate, DeferredAdjudication
        from test_promotion_gate import ENV
        from paper_scout.promotion_gate import resume_adjudication
        deferred, _ = DeferredAdjudication().deferred_by_budget()
        with patch.dict("os.environ", ENV, clear=True), patch("paper_scout.http._send") as network:
            fresh = gate(HttpClient(retries=1))
            self.assertEqual(fresh.execution["calls"], [])
            self.assertEqual(fresh.execution["budget_stop"], "unreserved_inference")
            resumed = resume_adjudication(deferred)
            self.assertEqual(resumed.execution["calls"], deferred.execution["calls"][:1])
            self.assertEqual(resumed.execution["adjudication"]["deferred_kind"], "budget")
            network.assert_not_called()

    def test_unexpected_price_quarantines_provider_until_reconciliation(self):
        self.ledger.reserve("contradiction", "google", request())
        with self.assertRaises(CostCeilingExceeded):
            self.ledger.settle("contradiction", {"cost_usd": 1})
        daily.settle_day(self.path, DAY, self.owner, 0, 0, DAY)
        next_day = DAY + timedelta(days=1)
        self.today.return_value = next_day
        self.start(next_day)
        with self.assertRaises(CostCeilingExceeded):
            self.ledger.reserve("new", "google", request())
        self.assertIsNone(self.ledger.report(self.budget)["providers"]["google"]["used_usd"])
        self.ledger.reserve("other", "openai", request(NANO), benchmark=True)
        with self.assertRaises(CostCeilingExceeded):
            self.ledger.settle("other", {}, wrong_model=True)

    def test_known_usage_respects_reported_floor_and_does_not_count_unsent_requests(self):
        self.ledger.reserve("a", "openai", request(NANO), benchmark=True)
        self.assertEqual(self.ledger.settle("a", dict(
            prompt_tokens=10, completion_tokens=1, total_tokens=11, cost_usd=.00034)), .00034)
        self.ledger.reserve("b", "google", request(), benchmark=True)
        self.ledger.settle("b", {}, unsent=True)
        self.assertEqual(daily.attempts_used(self.path, DAY), 1)

    def test_account_headroom_and_external_spend_never_enter_public_metrics(self):
        self.budget.openrouter_ceiling_usd = .8123456
        self.budget.prior_daily_spend_usd = .5123456
        self.budget.record("agent_memory", openrouter_usd=.01)
        daily.settle_day(self.path, DAY, self.owner, .5123456, .01, DAY, attempts=1)
        self.assertNotIn("123456", str(self.budget.to_dict()))
        router = self.ledger.report(self.budget)["providers"]["openrouter"]
        self.assertEqual((router["used_usd"], router["remaining_usd"]), (.01, 2.99))

    def test_provider_error_charge_cannot_exceed_quote_silently(self):
        from test_conditional_adjudication import gate
        from test_provider_failures import Reject
        self.budget.ledger = self.ledger
        result = gate(Reject(503, cost=1.0), budget=self.budget)
        self.assertEqual(result.execution["calls"][0]["usage"]["cost_usd"], 1.)
        self.assertEqual(self.budget.stopped_reason, "unknown_model_cost")
        self.assertEqual(self.ledger.report(self.budget)["providers"]["google"]["basis"], "disputed")

    def test_embedded_error_from_wrong_model_blocks_provider(self):
        from test_conditional_adjudication import gate
        from unittest.mock import Mock
        self.budget.ledger = self.ledger
        result = gate(Mock(retries=1, post_json=Mock(return_value='{"error":{"code":503},"model":"other"}')),
                      budget=self.budget)
        self.assertTrue(result.execution["calls"][0]["model_mismatch"])
        self.assertEqual(self.ledger.report(self.budget)["providers"]["google"]["remaining_usd"], 0)
