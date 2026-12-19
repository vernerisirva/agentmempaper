from datetime import date, timedelta
import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.coverage import daily, render, measure
from paper_scout.coverage_operations import operations, render_operations
from paper_scout.feed import feed_entries, navigation


DAY = "2026-12-19"
TODAY = date.fromisoformat(DAY)


def flow():
    return dict(as_of_utc=DAY + "T12:05:00Z", run_id="a", attempt="1",
                attempted_assessments=3, completed_assessments=2,
                newly_discovered_unique=4, new_assessment_eligible=5, backlog_after=100)


def run(hour="10", prior=0):
    return dict(started_at=DAY + "T" + hour + ":00:00Z", completed_at=DAY + "T" + hour + ":04:00Z",
                preflight=dict(roles=[
                    dict(model="gemini-3.8-flash", provider="google", role="primary"),
                    dict(model="deepseek/deepseek-v4-pro-0813", provider="openrouter", role="adjudicator")]),
                budget=dict(reservation_day_utc=DAY, prior_daily_attempts=prior),
                cost=dict(gemini_calls=3, gemini_input_tokens=6000, gemini_output_tokens=1000,
                          deepseek_calls=3, deepseek_input_tokens=3000, deepseek_output_tokens=500,
                          unknown_cost_calls=0, unattributed_calls=0, deepseek_cost_usd=0.1),
                adjudication=dict(primary_assessments=3, dual_model_assessments=2, adjudicator_vetoes=1,
                                  audit_disagreements=0, adjudications_deferred=1),
                assessment=dict(papers_attempted=3, papers_successfully_assessed=2,
                                promoted=1, technical_failures=4),
                provider_ledger=dict(day=DAY, providers={
                    "google": dict(limit_usd=10, used_usd=0.3, remaining_usd=9.7, run_usd=0.3),
                    "openrouter": dict(limit_usd=3, used_usd=0.1, remaining_usd=2.9, run_usd=0.1),
                    "openai": dict(limit_usd=5, used_usd=0, remaining_usd=5, run_usd=0)}))


class OperationCoverageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def reports(self, *runs, rows=None, entries=()):
        for i, item in enumerate(runs):
            (self.folder / f"operational-metrics-{DAY}-run-{i}.json").write_text(json.dumps(item))
        if rows is None:
            rows = daily([flow()], {DAY: 3})
        return operations(rows, TODAY, entries, self.folder)

    def test_sums_deltas_once_and_displays_only_final_ledger(self):
        first, second = run(), run("11", 3)
        second["provider_ledger"]["providers"]["google"].update(used_usd=.6, remaining_usd=9.4)
        second["provider_ledger"]["providers"]["openrouter"].update(used_usd=.2, remaining_usd=2.8)
        rows = daily([flow(), flow(), dict(flow(), attempt="2")], {DAY: 6})
        self.assertEqual((rows[0]["discovered"], rows[0]["arrivals"]), (8, 10))
        data = self.reports(second, first, first, rows=rows)
        result, = data["days"]
        self.assertAlmostEqual(result["nominal_usd"], .8)
        self.assertEqual(result["cost_per_completed_usd"], .2)
        self.assertEqual(result["cost_per_promoted_usd"], .4)
        self.assertEqual((result["technical"], result["deferred"]), (8, 2))
        self.assertEqual((result["promotion_rate"], result["disagreement_rate"]), (.5, .5))
        google, router = result["providers"]["google"], result["providers"]["openrouter"]
        self.assertEqual((google["input_tokens"], router["output_tokens"]), (12000, 1000))
        self.assertEqual((google["calls"], router["valid_reviews"]), (6, 4))
        self.assertEqual((google["used_usd"], router["remaining_usd"]), (.6, 2.8))
        html = render_operations(data)
        self.assertIn("6.0%", html["budgets"])
        self.assertIn("$18.00000", html["budgets"])
        self.assertIn("$17.20000", html["budgets"])
        self.assertIn("66.7%", html["providers"])

    def test_legacy_router_only_and_unknown_charges(self):
        record = run()
        del record["provider_ledger"]
        data = self.reports(record)
        result, = data["days"]
        self.assertEqual(result["cost_basis"], "openrouter")
        self.assertEqual(result["cost_per_completed_usd"], .05)
        self.assertIsNone(result["providers"]["openrouter"]["remaining_usd"])
        self.assertIn("OpenRouter only", render_operations(data)["outcomes"])
        record["cost"]["unknown_cost_calls"] = 1
        result, = self.reports(record)["days"]
        self.assertIsNone(result["cost_per_completed_usd"])
        self.assertIsNone(result["cost_per_promoted_usd"])

    def test_benchmarks_use_capacity_without_adding_assessments_or_unit_cost(self):
        record = run(prior=7)
        record["provider_ledger"]["benchmark_attempts"] = 7
        record["provider_ledger"]["providers"]["openai"].update(used_usd=.2, remaining_usd=4.8)
        result, = self.reports(record)["days"]
        self.assertEqual(result["completed"], 2)
        self.assertEqual(result["cost_per_completed_usd"], .2)
        self.assertEqual(result["providers"]["openai"]["remaining_usd"], 4.8)
        record["cost"]["unknown_cost_calls"] = 1
        result, = self.reports(record)["days"]
        self.assertIsNone(result["cost_per_completed_usd"])
        self.assertIsNone(result["providers"]["openrouter"]["used_usd"])
        self.assertIsNone(result["providers"]["openrouter"]["remaining_usd"])

    def test_intervening_benchmarks_change_the_cap_balance_only(self):
        first, second = run(), run("11", prior=5)
        second["provider_ledger"]["benchmark_attempts"] = 2
        last = second["provider_ledger"]["providers"]
        last["google"].update(used_usd=.95, remaining_usd=9.05)
        last["openai"].update(used_usd=.1, remaining_usd=4.9)
        last["openrouter"].update(used_usd=.2, remaining_usd=2.8)
        rows = daily([flow(), dict(flow(), attempt="2")], {DAY: 6})
        data = self.reports(first, second, rows=rows)
        result, = data["days"]
        self.assertAlmostEqual(result["nominal_usd"], .8)
        self.assertEqual(result["cost_per_completed_usd"], .2)
        self.assertEqual(result["cost_per_promoted_usd"], .4)
        self.assertIn("$16.75000", render_operations(data)["budgets"])
        last["openrouter"]["remaining_usd"] = .4321
        data = self.reports(first, second, rows=rows)
        self.assertNotIn(".4321", json.dumps(data))
        page = measure([], self.folder / "none", TODAY, [], False)
        page["operations"] = data
        self.assertIn("Providers may enforce stricter limits", render(page, navigation("")))

    def test_private_data_invalid_numeric_values_and_missing_usage_never_published(self):
        record = run()
        record["preflight"]["roles"][0].update(model="<script>PRIVATE</script>", key="PRIVATE")
        record["budget"]["router_responses"] = {"PRIVATE": {"account": "PRIVATE"}}
        record["provider_ledger"]["providers"]["openai"].update(used_usd="PRIVATE", run_usd=float("nan"))
        record["provider_ledger"]["providers"]["google"].update(remaining_usd=10)
        record["cost"].update(gemini_input_tokens=0, gemini_output_tokens=False)
        data = self.reports(record)
        result, = data["days"]
        google = result["providers"]["google"]
        self.assertIsNone(result["nominal_usd"])
        self.assertIsNone(google["input_tokens"])
        self.assertIsNone(google["output_tokens"])
        self.assertIsNone(google["remaining_usd"])
        self.assertEqual(result["providers"]["openai"]["limit_usd"], 5)
        page = measure([], self.folder / "none", TODAY, [], False)
        page["operations"] = data
        self.assertNotIn("PRIVATE", json.dumps(page, allow_nan=False))
        self.assertNotIn("PRIVATE", render(page, navigation("")))

    def test_cross_midnight_unreconciled_conflicting_or_corrupt_reports(self):
        (self.folder / f"operational-metrics-{DAY}-malformed.json").write_text("[")
        for record in [dict(run(), completed_at="2026-12-20T01:00:00Z"), run(prior=1),
                       dict(run(), assessment={}), dict(run(), budget=None)]:
            self.assertFalse(self.reports(record)["days"])
        self.assertFalse(self.reports(run(), rows=daily([flow()], {DAY: 4}))["days"])
        self.assertFalse(self.reports(run(), dict(run(), cost={}))["days"])

    def test_zero_promotions_and_no_adjudications_do_not_imply_free_or_agreement(self):
        record = run()
        record["assessment"].update(promoted=0)
        record["adjudication"].update(dual_model_assessments=0, adjudicator_vetoes=0)
        record["provider_ledger"]["day"] = "2026-12-18"
        result, = self.reports(record)["days"]
        self.assertEqual(result["promotion_rate"], 0)
        self.assertIsNone(result["cost_per_promoted_usd"])
        self.assertIsNone(result["disagreement_rate"])
        self.assertIsNone(result["providers"]["google"]["used_usd"])

    def test_inconsistent_ledger_and_tiny_debits_do_not_turn_into_false_zeros(self):
        record = run()
        record["provider_ledger"]["providers"]["google"].update(run_usd=.6)
        record["provider_ledger"]["providers"]["openai"].update(used_usd=.000001, remaining_usd=4.999999)
        data = self.reports(record)
        result, = data["days"]
        self.assertIsNone(result["nominal_usd"])
        self.assertIsNone(result["providers"]["google"]["used_usd"])
        self.assertIn("&lt;$0.00001", render_operations(data)["budgets"])

    def test_latency_uses_public_completed_cards_with_valid_utc_timestamp_pairs(self):
        paper = dict(canonical_id="arxiv:2612.22222", title="Example", authors=[], sources=["arxiv"],
                     relevance_decision="relevant", library_admission="review", relevance_score=88,
                     detail_page="papers/result.html", first_seen_at="2026-12-18 00:00:00",
                     scholarly_quality=dict(status="uncertain", assessor_type="llm",
                         assessment_scope="full_text", full_text_assessed=True,
                         assessed_at="2026-12-20T00:01:00+02:00"))
        card, = feed_entries([[("agent_memory", paper)]], {})
        entries = [card, dict(card, first_seen_at=DAY), dict(card, first_seen_at="2026-12-20T00:01:01Z")]
        result, = self.reports(run(), entries=entries)["days"]
        self.assertEqual(result["latency_n"], 1)
        self.assertEqual(result["median_hours"], 46.02)

    def test_latency_starts_at_earliest_valid_active_alias_and_keeps_latest_assessment(self):
        quality = dict(status="uncertain", assessor_type="llm", assessment_scope="full_text",
                       full_text_assessed=True, assessed_at="2026-12-19T12:00:00Z")
        selected = dict(canonical_id="arxiv:2612.22222", title="Example", authors=[], sources=["arxiv"],
                        relevance_decision="relevant", library_admission="review", relevance_score=88,
                        detail_page="papers/result.html", scholarly_quality=quality)
        earlier = dict(selected, canonical_id="doi:10.48550/arxiv.2612.22222",
                       first_seen_at="2026-12-18T02:00:00+01:00",
                       scholarly_quality=dict(quality, assessed_at="2026-12-18T13:00:00Z"))
        undated = dict(earlier, first_seen_at="2026-12-01")
        retired = dict(earlier, first_seen_at="2026-11-01 01:00:00")
        for stamp in ("2026-12-18T00:30:00-02:00", None, "malformed"):
            aliases = [("agent_memory", dict(selected, first_seen_at=stamp)), ("engram", earlier),
                       ("deep_research", undated), ("computer_vision", retired)]
            card, = feed_entries([aliases], {})
            self.assertEqual(card["first_seen_at"], "2026-12-18T01:00:00+00:00")
            self.assertEqual(card["assessed_at"], quality["assessed_at"])
            result, = self.reports(run(), entries=[card])["days"]
            self.assertEqual((result["latency_n"], result["median_hours"]), (1, 35))

    def test_closed_calendar_windows_exclude_today_missing_and_unreconciled_dates(self):
        days = [(TODAY-timedelta(days=i)).isoformat() for i in (0, 1, 2, 7, 8, 30, 31)]
        reports = [dict(flow(), run_id=d, as_of_utc=d+"T00:00:00Z") for d in days]
        ledger = {d: 3 for d in days if d != days[2]}
        windows = operations(daily(reports, ledger), TODAY, [], None)["windows"]
        self.assertEqual(windows[0], dict(days=7, reconciled_days=2, attempts=6, completed=4))
        self.assertEqual(windows[1], dict(days=30, reconciled_days=4, attempts=12, completed=8))
        self.assertIsNone(operations([], TODAY, [], None)["windows"][0]["completed"])
