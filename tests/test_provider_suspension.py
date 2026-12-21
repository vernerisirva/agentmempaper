"""The owner's suspension of OpenAI for Paper Scout, from 21 December 2026."""
import sqlite3
import unittest
from unittest.mock import MagicMock, patch

import test_provider_budget as budget_tests
from test_provider_budget import DAY, request
from test_tier_metrics import NOW, paper

from experiments.preliminary_reviews import runner, staged
from experiments.provider_review import benchmark, openai_batch
from paper_scout import daily_budget as daily, provider_suspension, radar_metrics
from paper_scout.http import HttpClient, UnreservedInference, paid_endpoint
from paper_scout.llm import openai_compatible_settings_from_env
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.provider_budget import LIMIT, MINI, NANO, TOTAL, USD, _totals, allowance

REAL = provider_suspension.SUSPENDED
ASTRA = "gpt-6.3-astra"


class OpenAISuspensionTests(unittest.TestCase):
    def setUp(self):
        self.b = budget_tests.DirectBudgetTests()
        self.addCleanup(self.b.doCleanups)
        self.b.setUp()
        # The budget fixture lifts the suspension for its mechanics tests.
        patch.object(provider_suspension, "SUSPENDED", REAL).start()

    def rows(self, provider):
        with sqlite3.connect(self.b.path) as db:
            return db.execute("SELECT reference FROM operational_provider_calls WHERE provider=?",
                              (provider,)).fetchall()

    def test_only_openai_is_suspended_and_no_budget_moves(self):
        self.assertEqual(REAL, frozenset({"openai"}))
        self.assertEqual(LIMIT, {"google": 10 * USD, "openai": 5 * USD, "openrouter": 3 * USD})
        self.assertEqual(TOTAL, 18 * USD)
        self.assertEqual((0, LIMIT["google"], LIMIT["openrouter"]), tuple(map(allowance, ("openai", "google", "openrouter"))))

    def test_every_new_openai_reservation_is_refused_without_a_row(self):
        for model in (MINI, NANO, ASTRA):
            for benchmark_flag, batch in ((False, False), (True, False), (True, True)):
                with self.assertRaisesRegex(CostCeilingExceeded, "^openai_suspended$"):
                    self.b.ledger.reserve(model + str(batch), "openai", request(model),
                                          benchmark=benchmark_flag, batch=batch)
        self.assertEqual([], self.rows("openai"))
        self.assertEqual(0, daily.attempts_used(self.b.path, DAY))
        self.b.ledger.reserve("gemini", "google", request())
        self.assertEqual([("gemini",)], self.rows("google"))

    def test_an_earlier_hold_still_counts_and_can_settle(self):
        with patch.object(provider_suspension, "SUSPENDED", frozenset()):
            self.b.ledger.reserve("held", "openai", request(MINI), benchmark=True)
        with sqlite3.connect(self.b.path) as db:
            held = _totals(db, DAY)["openai"]
            self.assertGreater(held, 0)
            self.assertEqual(1, daily.benchmark_attempts(db, DAY))
        report = self.b.ledger.report(self.b.budget)
        self.assertEqual(report["providers"]["openai"]["limit_usd"], 0)
        self.assertEqual(report["providers"]["openai"]["remaining_usd"], 0)
        self.assertEqual(report["providers"]["openai"]["used_usd"], held / USD)
        self.assertTrue(report["providers"]["openai"]["suspended"])
        self.assertEqual(report["providers"]["google"]["limit_usd"], 10)
        self.assertEqual(report["providers"]["openrouter"]["limit_usd"], 3)
        self.assertNotIn("suspended", report["providers"]["google"])
        self.assertEqual(report["combined_limit_usd"], 13)
        self.b.ledger.settle("held", dict(prompt_tokens=10, completion_tokens=1, total_tokens=11))
        with sqlite3.connect(self.b.path) as db:
            debit, basis = db.execute("SELECT debit,basis FROM operational_provider_calls WHERE reference='held'").fetchone()
        self.assertEqual("estimated", basis)
        self.assertLess(0, debit)
        with self.assertRaisesRegex(CostCeilingExceeded, "openai_suspended"):
            self.b.ledger.reserve("again", "openai", request(MINI), benchmark=True)

    def test_an_unpriced_astra_hold_never_settles_below_its_maximum(self):
        # The live hold is an Astra correction. Only its operator's reviewed
        # ledger can price it, so here it may settle only conservatively.
        maximum = 1_444_350_000

        def held(reference):
            with sqlite3.connect(self.b.path) as db:
                db.execute("""INSERT INTO operational_provider_calls VALUES(?,?,?,'openai',?,?,4096,1,
                              NULL,NULL,'pending')""", (reference, self.b.ledger.owner, str(DAY), ASTRA, maximum))

        def row(reference):
            with sqlite3.connect(self.b.path) as db:
                return db.execute("SELECT debit,basis FROM operational_provider_calls WHERE reference=?",
                                  (reference,)).fetchone(), _totals(db, DAY)

        held("unused")
        self.b.ledger.settle("unused", {})
        (debit, _), totals = row("unused")
        self.assertEqual(maximum, debit)
        self.assertEqual(maximum, totals["openai"])
        held("priced")
        with self.assertRaises(CostCeilingExceeded):
            self.b.ledger.settle("priced", dict(prompt_tokens=33996, completion_tokens=529, total_tokens=34525))
        (debit, basis), totals = row("priced")
        self.assertEqual((None, "disputed"), (debit, basis))
        self.assertEqual(LIMIT["openai"], totals["openai"])
        self.b.ledger.reserve("gemini", "google", request())

    def test_http_client_refuses_openai_hosts_before_connecting(self):
        url = "https://api.openai.com/v1/chat/completions"
        token = paid_endpoint.set(url)
        self.addCleanup(paid_endpoint.reset, token)
        with patch("paper_scout.http._send") as send, patch("paper_scout.http.urlopen") as get:
            for call in (lambda: HttpClient(retries=1).post_json(url, request(MINI), headers={"Authorization": "Bearer x"}),
                         lambda: HttpClient(retries=1).get_text("https://API.OpenAI.com./v1/models"),
                         lambda: HttpClient(retries=1).get_text("https://files.openai.com/v1/x")):
                with self.assertRaisesRegex(UnreservedInference, "openai_suspended"):
                    call()
            send.assert_not_called()
            get.assert_not_called()
        for lookalike in ("https://api.openai.\uff43\uff4f\uff4d/v1", "https://api\u3002openai\u3002com/v1",
                          "https://user@API.OPENAI.COM:443/v1"):
            self.assertEqual("openai", provider_suspension.provider_of(lookalike))
        self.assertIsNone(provider_suspension.provider_of("https://api.openai.com.example.org/v1"))
        self.assertIsNone(provider_suspension.provider_of("https://openrouter.ai/api/v1"))

    def test_openai_classifier_settings_are_never_configured(self):
        env = {"OPENAI_API_KEY": "fixture", "PAPER_SCOUT_LLM_MODEL": MINI}
        with patch.dict("os.environ", env, clear=True), patch("paper_scout.llm.os.environ.get",
                                                               wraps=__import__("os").environ.get) as read:
            self.assertIsNone(openai_compatible_settings_from_env())
        names = [c.args[0] for c in read.call_args_list]
        self.assertFalse({"OPENAI_API_KEY", "PAPER_SCOUT_LLM_API_KEY"} & set(names))
        with patch.dict("os.environ", {**env, "PAPER_SCOUT_LLM_BASE_URL": "https://openrouter.ai/api/v1/"}, clear=True):
            self.assertEqual("https://openrouter.ai/api/v1", openai_compatible_settings_from_env().base_url)

    def test_experiment_senders_stop_before_any_credential_or_connection(self):
        key = MagicMock(return_value="fixture")
        with patch("experiments.preliminary_reviews.runner.build_opener") as runner_net:
            with self.assertRaisesRegex(provider_suspension.ProviderSuspended, "openai_suspended"):
                runner.dispatch(None, dict(provider="openai"), key)
            runner_net.assert_not_called()
        with patch.object(benchmark, "payload_for", return_value=(None, "openai", request(MINI))), \
                patch("experiments.provider_review.benchmark.build_opener") as bench_net:
            with self.assertRaisesRegex(provider_suspension.ProviderSuspended, "openai_suspended"):
                benchmark.review(self.b.ledger, None, MINI, "primary", key)
            bench_net.assert_not_called()
        with patch("experiments.provider_review.openai_batch.build_opener") as batch_net:
            for path in ("files", "batches", "batches/batch_1", "files/file_1/content"):
                with self.assertRaisesRegex(provider_suspension.ProviderSuspended, "openai_suspended"):
                    openai_batch.api("fixture", path)
            batch_net.assert_not_called()
        key.assert_not_called()
        self.assertEqual([], self.rows("openai"))

    def test_frozen_corrections_choose_no_new_request(self):
        from test_staged_panels import TestStagedPanel
        panel = TestStagedPanel()
        panel.setUp()
        self.addCleanup(panel.doCleanups)
        with patch.object(provider_suspension, "SUSPENDED", REAL):
            with self.assertRaisesRegex(provider_suspension.ProviderSuspended, "openai_suspended"):
                panel.choose()
            done = [dict(item, status="complete", debit=1) for item in
                    sorted(panel.items, key=lambda e: (-e["maximum"], e["wire"]))]
            self.assertIsNone(staged.next_request(panel.lock, panel.pin, done, 5 * USD, 1))

    @patch.object(radar_metrics, "costs")
    def test_radar_reports_the_suspension_without_dividing_by_zero(self, costs):
        costs.return_value = dict(providers={
            "google": radar_metrics._headroom("google", 3.5, set(), set()),
            "openai": radar_metrics._headroom("openai", 1.44435, set(), {"openai"}),
            "openrouter": radar_metrics._headroom("openrouter", 2.7, set(), set())})
        data = radar_metrics.metrics([paper(96, 24)[:4]], None, NOW,
                                     dict(queued=4, completed=0, promoted=0, operations={"days": []}))
        openai = costs.return_value["providers"]["openai"]
        self.assertEqual((0, 0, "suspended"), (openai["limit_usd"], openai["remaining_usd"], openai["state"]))
        page = radar_metrics.render_radar(data)
        self.assertIn("OpenAI suspended · $1.444 earlier holds and charges", page)
        self.assertIn("Google $3.500 of $10 (35.0%) · $6.500 remaining", page)
        self.assertIn("OpenRouter $2.700 of $3", page)


if __name__ == "__main__":
    unittest.main()
