from datetime import datetime, timedelta, UTC
import json
import unittest
from unittest.mock import patch

from paper_scout import provider_suspension, radar_metrics, tier_metrics


NOW = datetime(2026, 12, 19, 12, tzinfo=UTC)


def paper(age, delay=None, *, tier=1, lag=0, status="queued", origin=None, key="paper"):
    seen = NOW - timedelta(hours=age) if age is not None else None
    publication = (seen.date() - timedelta(days=lag)).isoformat() if seen and lag is not None else ""
    review = seen + timedelta(hours=delay) if delay is not None else None
    assessed = review if status == "screened" else None
    return status, seen, review, False, tier, publication, f"papers/{key}.html", origin, assessed


class TierMetricsTests(unittest.TestCase):
    def test_deadlines_have_distinct_denominators_and_include_waiting(self):
        rows = [paper(24, 24, origin="pilot"), paper(47), paper(48, 48, origin="preliminary"),
                paper(73, 72, status="screened", origin="production"), paper(73), paper(100, status="details"),
                paper(4), paper(120, -1, origin="production")]
        data = tier_metrics.measure(rows, NOW, True, [])
        core = data["tiers"]["1"]
        self.assertEqual(1, core["unclassified"])
        for key, expected in (("24", (7, 1, 1, 2)), ("48", (5, 1, 1, 1)), ("72", (4, 1, 0, 1))):
            part = core["cohorts"][key]
            self.assertEqual(expected, tuple(part[k] for k in ("papers", "reviewed", "preliminary", "waiting")))
            self.assertEqual(1, part["unknown_time"])
        self.assertEqual(2, core["week"]["preliminary"])
        self.assertEqual(1, core["week"]["pilot"])
        self.assertEqual(1, core["week"]["recurring"])
        self.assertEqual(1, core["week"]["scientific"])
        self.assertIn("1/5 (20.0%)", tier_metrics.render(data))

    def test_publication_age_at_discovery_is_stable_and_separate_from_waiting(self):
        rows = [paper(144, lag=6), paper(120, lag=7), paper(48, lag=None), paper(52, lag=-1),
                paper(600, key="oldest"), paper(None), paper(24, tier=3)]
        core = tier_metrics.measure(rows, NOW, True, [])["tiers"]["1"]
        self.assertEqual((4, 1, 1, 2), tuple(core["week"][key] for key in
                         ("arrivals", "fresh", "historical", "undated")))
        self.assertEqual(1, core["fresh_cohorts"]["48"]["papers"])
        self.assertEqual(1, core["historical_cohorts"]["48"]["papers"])
        self.assertEqual(4, core["cohorts"]["48"]["papers"])
        self.assertEqual((6, 5, 1, 120, 600), tuple(core["waiting_age"][key] for key in
                         ("papers", "measured", "unknown", "median", "p90")))
        self.assertEqual("papers/oldest.html", core["oldest"]["detail"])
        self.assertEqual(1, core["unknown_discovery"])

    def test_oldest_links_are_local_and_only_queue_status_permits_them(self):
        rows = [paper(72, tier=2, key="valid"), paper(120, status="details", key="restricted"),
                paper(100, tier=3, key='../would-be"><script>')]
        data = tier_metrics.measure(rows, NOW, True, [])
        text = tier_metrics.render(data)
        self.assertIn('href="papers/valid.html"', text)
        self.assertNotIn("restricted", json.dumps(data))
        self.assertNotIn("would-be", json.dumps(data))
        self.assertNotIn("<script>", text)
        data = tier_metrics.measure(rows, NOW, False, [])
        self.assertNotIn("papers/valid.html", tier_metrics.render(data))
        self.assertIsNone(data["tiers"]["2"]["waiting"])
        self.assertIsNone(data["tiers"]["2"]["cohorts"]["48"]["waiting"])

    def test_current_review_flow_uses_review_date_and_direct_queue_observations(self):
        rows = [paper(300, 299, origin="pilot", tier=2, lag=10), paper(50, tier=2)]
        flows = [dict(day="2026-12-18", queued=3, arrivals=4, growth=-1),
                 dict(day="2026-12-19", queued=4, arrivals=2, queue_arrivals=3, departures=1)]
        data = tier_metrics.measure(rows, NOW, True, flows)
        self.assertIsNone(data["traffic"][-2]["departures"])
        self.assertIsNone(data["traffic"][-2]["arrivals"])
        self.assertEqual(3, data["traffic"][-1]["arrivals"])
        self.assertEqual(1, data["traffic"][-1]["departures"])
        tier = data["tiers"]["2"]
        self.assertEqual(7, len(tier["daily"]))
        self.assertEqual(1, tier["daily"][-1]["preliminary"])
        self.assertEqual(0, tier["daily"][-1]["arrivals"])
        self.assertEqual(1, tier["week"]["arrivals"])
        self.assertEqual(1, tier["waiting"])
        self.assertEqual(2, tier["science_waiting"])

    @patch.object(radar_metrics, "costs", return_value={})
    def test_legacy_and_new_rows_never_infer_a_pilot_from_other_ai(self, _costs):
        base = dict(queued=4, completed=0, promoted=0, operations={"days": []})
        rows = [paper(96, 24)[:4], paper(96, 24)[:7], paper(96, 24, origin="production"), paper(90)]
        data = radar_metrics.metrics(rows, None, NOW, base)
        self.assertEqual(1, data["subjects"]["unknown_tier"])
        self.assertEqual(3, data["cohorts"]["72"]["reviewed"])
        self.assertEqual(0, data["subjects"]["tiers"]["1"]["week"]["preliminary"])
        self.assertIn("Review deadlines", radar_metrics.render_radar(data))
        legacy = radar_metrics.metrics(rows[:1], None, NOW, base)
        self.assertEqual({}, legacy["subjects"])
        del legacy["cohorts"]["72"], legacy["subjects"]
        self.assertIn("Within 48 hours", radar_metrics.render_radar(legacy))


class ReviewCostTests(unittest.TestCase):
    def test_numerical_headroom_is_provider_specific_and_conservative(self):
        def result(provider, amount):
            return radar_metrics._headroom(provider, amount, {"google"}, {"openai"})
        self.assertIsNone(result("google", 10)["usd"])
        self.assertEqual(0, result("google", 10)["remaining_usd"])
        self.assertEqual("suspended", result("openai", 2)["state"])
        self.assertEqual((0, 0, 2), tuple(result("openai", 2)[k] for k in ("limit_usd", "remaining_usd", "usd")))
        with patch.object(provider_suspension, "SUSPENDED", frozenset()):
            self.assertEqual("includes holds", result("openai", 2)["state"])
            self.assertEqual(3, result("openai", 2)["remaining_usd"])
        self.assertEqual(0, result("openrouter", 3.01)["remaining_usd"])
        for invalid in (None, float("nan"), -1):
            self.assertIsNone(result("openrouter", invalid)["remaining_usd"])

    def test_provider_rates_include_costly_failures_but_hide_unsettled_values(self):
        rows = [("google", 2, 60_000_000, 0), ("openai", 0, 12_000_000, 0)]
        result = {}
        radar_metrics._preliminary(result, rows, set())
        self.assertEqual(.036, result["per_preliminary"])
        self.assertEqual(.03, result["preliminary_providers"]["google"]["per_review_usd"])
        self.assertIsNone(result["preliminary_providers"]["openai"]["per_review_usd"])
        for disputed, unfinished in (({"google"}, 0), (set(), 1)):
            result = {}
            radar_metrics._preliminary(result, [("google", 1, 10_000_000, unfinished)], disputed)
            self.assertNotIn("per_preliminary", result)
            self.assertIsNone(result["preliminary_providers"]["google"]["per_review_usd"])
