from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import daily_budget as daily
from paper_scout.http import HttpClient
from paper_scout.operational_preflight import CostCeilingExceeded, RunBudget
from paper_scout.provider_budget import ProviderLedger, MINI, NANO, LIMIT, USD, prices, bound, charge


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
        self.today = patch.object(daily, "utc_day", return_value=DAY).start()
        self.addCleanup(patch.stopall)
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
                                    ("google", GEMINI, date(2027, 2, 1))):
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
                    self.ledger.reserve(provider+str(i), provider, payload, benchmark=True)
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

    def test_benchmark_when_router_exhausted_and_legacy_day_closed(self):
        daily.settle_day(self.path, DAY, self.owner, 0, 3, DAY, attempts=299)
        self.assertIsNone(daily.reserve_day(self.path, DAY))
        self.start(DAY)
        self.ledger.reserve("oa", "openai", request(MINI), benchmark=True)
        self.ledger.settle("oa", dict(prompt_tokens=1, completion_tokens=1, total_tokens=2))
        with self.assertRaisesRegex(CostCeilingExceeded, "daily_paper"):
            self.ledger.reserve("oa2", "openai", request(MINI), benchmark=True)
        self.assertEqual(daily.attempts_used(self.path, DAY), 300)
        self.assertEqual(self.ledger.report(self.budget)["providers"]["openrouter"]["remaining_usd"], 0)

    def test_exclusive_claim_and_unmetered_inference_denied(self):
        with self.assertRaises(ValueError):
            ProviderLedger(self.path, DAY, "stale")
        with patch("paper_scout.http._send") as network:
            with self.assertRaisesRegex(RuntimeError, "reserved"):
                HttpClient().post_json("https://api.openai.com/v1/chat/completions",
                                       request(MINI), headers={"Authorization":"Bearer fixture"})
            network.assert_not_called()
