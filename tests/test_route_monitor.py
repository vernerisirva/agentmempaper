"""Only fabricated operational reports and existing offline gate fixtures."""
import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.cli import _tally_adjudication
from paper_scout.coverage import daily
from paper_scout.coverage_operations import operations, render_operations
from paper_scout.operational_run import OperationalMetrics
from paper_scout.route_monitor import monitor
from test_conditional_adjudication import RoleModels, gate, keys
from test_coverage_operations import DAY, TODAY, flow, run


def synthetic(name="Wafer", n=60, objections=1, *, measured=True, seconds=2, price=.02, audits=0):
    record = run()
    record["assessment"].update(papers_attempted=n+audits+1, papers_successfully_assessed=n+audits,
                                promoted=n-objections)
    record["cost"].update(deepseek_calls=n+audits, route_rejections_before_inference=0)
    record["budget"]["router_responses"] = {
        name: dict(calls=n+audits, success=n+audits, contract_failures=0, other_failures=0,
                   elapsed_ms=seconds*1000*(n+audits), prompt_tokens=30000*(n+audits),
                   known_cost_usd=price*(n+audits), unpriced=0)}
    plan = record["adjudication"]
    plan.update(policy="conditional-adjudication-v1", required_adjudications=n, adjudicator_vetoes=objections,
                audit_adjudications=audits, audit_disagreements=audits, dual_model_assessments=n+audits)
    if measured:
        plan["route_judgments_v1"] = {
            name: dict(required=n, vetoes=objections, audits=audits, audit_disagreements=audits,
                       recent_short=n, recent_short_vetoes=objections)}
    return record


def compare(today, *history):
    rows = monitor([(DAY, today), ("2026-12-18", history)])["rows"]
    return {row["route"]: row for row in rows}


class TestMonitor(unittest.TestCase):
    def test_only_successful_adjudicator_counts_per_pair(self):
        metrics = OperationalMetrics()
        first = gate(RoleModels("pass", "uncertain"))
        calls = first.execution["calls"]
        calls[-1]["openrouter_provider"] = "Inworld"
        calls[-1]["usage"]["prompt_tokens"] = 32768
        calls.insert(1, dict(calls[-1], status="contract_failure", openrouter_provider="Wafer"))
        before = json.dumps(first.execution)
        _tally_adjudication(first, metrics, "trending")
        self.assertEqual(json.dumps(first.execution), before)
        audited = gate(RoleModels("uncertain", "pass"), keys(True)[0])
        audited.execution["calls"][-1]["openrouter_provider"] = "Inworld"
        _tally_adjudication(audited, metrics, "backlog")
        _tally_adjudication(gate(RoleModels("uncertain", "pass"), keys(False)[0]), metrics)
        first.execution["outcome"] = "adjudication_deferred"
        _tally_adjudication(first, metrics)
        self.assertEqual(metrics.to_dict()["adjudication"]["route_judgments_v1"],
                         {"Inworld": dict(required=1, vetoes=1, audits=1, audit_disagreements=1,
                                          trending_long=1, trending_long_vetoes=1)})

    def test_unknown_missing_or_unexpected_provider_is_redacted(self):
        metrics = OperationalMetrics()
        for name in ("<PRIVATE>", None):
            result = gate(RoleModels("pass", "pass"))
            result.execution["calls"][-1]["openrouter_provider"] = name
            _tally_adjudication(result, metrics, "PRIVATE")
        self.assertEqual(set(metrics.route_judgments), {"other", "unattributed"})
        self.assertNotIn("PRIVATE", json.dumps(metrics.to_dict()))

    def test_review_denominators_intervals_and_sudden_shift(self):
        rows = compare([synthetic("Inworld", n=37, objections=25, audits=2)], synthetic())
        route = rows["Inworld"]
        self.assertEqual(route["comparison"], "pooled")
        self.assertEqual(route["current"]["objection"],
                         dict(n=37, events=25, rate=.67568, low=.51463, high=.80367))
        self.assertEqual(route["current"]["disagreement"]["n"], 39)
        self.assertEqual(route["current"]["disagreement"]["events"], 27)
        self.assertIn("Objection rate shifted", route["alerts"])
        self.assertIn("Response share shifted", rows["Wafer"]["alerts"])
        self.assertEqual(route["matched"], dict(matched=37, observed=25, expected=.62))

    def test_composition_common_support_and_same_route(self):
        current = synthetic(n=25, objections=9)
        current["adjudication"]["route_judgments_v1"]["Wafer"].update(
            recent_short=20, recent_short_vetoes=7, trending_long=5, trending_long_vetoes=2)
        route = compare([current], synthetic(objections=6), synthetic("Inworld", objections=40))["Wafer"]
        self.assertEqual(route["matched"], dict(matched=20, observed=7, expected=2))
        self.assertEqual(route["comparison"], "same route")
        self.assertEqual(route["reference"]["n"], 60)

    def test_minimums_and_window(self):
        for now, old in [(14, 50), (15, 49)]:
            route = compare([synthetic(n=now, objections=now, seconds=10, price=.1)], synthetic(n=old))["Wafer"]
            self.assertFalse(route["alerts"])
        result = monitor([(DAY, [synthetic()]), ("2026-12-05", [synthetic()]), ("2026-12-04", [synthetic()])])
        self.assertEqual(result["prior_dates"], ["2026-12-05"])

    def test_legacy_is_pooled_only_and_unpriced_not_free(self):
        for bucket in ("other", "unattributed"):
            result = compare([synthetic(bucket)], synthetic(bucket), synthetic("Wafer"))[bucket]
            self.assertEqual(result["comparison"], "pooled")
            self.assertEqual(result["reference"]["n"], 120)
        route = synthetic("other", measured=False)
        route["budget"]["router_responses"]["other"]["unpriced"] = 1
        rows = compare([route], synthetic(measured=False))
        self.assertIsNone(rows["other"]["current"]["objection"])
        self.assertIsNone(rows["other"]["current"]["mean_usd"])
        self.assertEqual(rows["All"]["current"]["objection"]["events"], 1)
        self.assertIn("Check provider attribution", rows["other"]["alerts"])
        self.assertIsNone(rows["All"]["matched"])

    def test_failures_have_no_decision_latency_and_cost_comparisons(self):
        current = synthetic(seconds=5, price=.05)
        error = synthetic("unattributed", n=1, objections=0)
        error["budget"]["router_responses"]["unattributed"].update(success=0, other_failures=1)
        error["cost"]["route_rejections_before_inference"] = 1
        error["assessment"].update(papers_attempted=1, papers_successfully_assessed=0, promoted=0)
        error["adjudication"].update(required_adjudications=0, dual_model_assessments=0, route_judgments_v1={})
        rows = compare([current, error], synthetic())
        self.assertEqual(rows["All"]["current"]["failed"], 1)
        self.assertEqual(rows["All"]["current"]["objection"]["n"], 60)
        self.assertEqual(rows["Wafer"]["alerts"], ["Cost per call changed", "Mean latency changed"])
        self.assertEqual(monitor([(DAY, [error])])["rejected"], 1)

    def test_incomplete_or_conflicting_reports_do_not_report_rates(self):
        for delta in [{"calls": 0}, {"known_cost_usd": float("nan")}, {"success": True}, {"unpriced": 70}]:
            record = synthetic()
            record["budget"]["router_responses"]["Wafer"].update(delta)
            self.assertTrue(monitor([(DAY, [record])])["unavailable"])
        for delta in [{"required": 61}, {"recent_short": 61}, {"vetoes": 2}, {"recent_short_vetoes": 3}]:
            record = synthetic()
            record["adjudication"]["route_judgments_v1"]["Wafer"].update(delta)
            self.assertTrue(monitor([(DAY, [record])])["unavailable"])

    def test_inconsistent_legacy_judgments_do_not_reach_current_or_baseline(self):
        broken = synthetic(n=1, measured=False)
        broken["budget"]["router_responses"]["Wafer"].update(success=0, other_failures=1)
        self.assertTrue(monitor([(DAY, [broken])])["unavailable"])
        self.assertEqual(monitor([(DAY, [synthetic()]), ("2026-12-18", [broken])])["prior_dates"], [])
        for measured in (True, False):
            report = synthetic(measured=measured)
            report["cost"]["route_rejections_before_inference"] = 1
            self.assertTrue(monitor([(DAY, [report])])["unavailable"])
            for key in ("papers_successfully_assessed", "papers_attempted"):
                report = synthetic(measured=measured)
                report["assessment"][key] = 59
                self.assertTrue(monitor([(DAY, [report])])["unavailable"])

    def test_coverage_hides_more_judgments_than_completed_papers(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / f"operational-metrics-{DAY}-555-1.json"
            record = synthetic("Inworld", n=60, objections=20)
            record["assessment"] = run()["assessment"]  # Three attempts, two completions.
            record["origin"] = dict(event="clock", purpose="science", run_id="555", attempt="1")
            path.write_text(json.dumps(record))
            out = operations(daily([flow()], {DAY: 3}), TODAY, [], Path(tmp))
            self.assertIsNone(out["days"][0]["dual"])
            self.assertTrue(out["route_monitor"]["unavailable"])
            self.assertNotIn("20/60", render_operations(out)["route_monitor"])

    def test_coverage_uses_only_reconciled_automatic_science(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / f"operational-metrics-{DAY}-555-1.json"
            record = synthetic("<PRIVATE>", n=2)
            for event, purpose, included in [("clock", "science", True), ("schedule", "science", True),
                                             ("workflow_dispatch", "science", False), ("schedule", "recovery", False),
                                             ("clock", "experiment", False), ("unknown", "unknown", False)]:
                record["origin"] = dict(event=event, purpose=purpose, run_id="555", attempt="1")
                path.write_text(json.dumps(record))
                out = operations(daily([flow()], {DAY: 3}), TODAY, [], Path(tmp))
                self.assertEqual(bool(out["route_monitor"]), included)
                html = render_operations(out)["route_monitor"]
                if included:
                    self.assertIn("Check provider attribution", html)
                self.assertNotIn("PRIVATE", json.dumps(out) + html)
            record["origin"] = dict(event="clock", purpose="science", run_id="555", attempt="1")
            path.write_text(json.dumps(record))
            self.assertIsNone(operations(daily([flow()], {DAY: 4}), TODAY, [], Path(tmp))["route_monitor"])
            record["preflight"]["roles"][1]["model"] = "PRIVATE"
            path.write_text(json.dumps(record))
            self.assertIsNone(operations(daily([flow()], {DAY: 3}), TODAY, [], Path(tmp))["route_monitor"])
