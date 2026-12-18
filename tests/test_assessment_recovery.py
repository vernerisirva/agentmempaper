"""Reproduce the 11–12 December stop with synthetic, single-dispatch transports."""
from datetime import date, timedelta
from io import BytesIO
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError

from paper_scout import daily_budget
from paper_scout.cli import _role_usage
from paper_scout.discovery_metrics import assessment_health
from paper_scout.http import HttpClient
from paper_scout.operational_preflight import RunBudget
from paper_scout.operational_run import select_operational_candidates
from paper_scout.promotion_gate import TIGHT_PRICES, resume_adjudication
from paper_scout.promotion_protocol import ADJUDICATOR_MODEL, validate_deferred_receipt
from test_conditional_adjudication import RoleModels, gate, roundtrip
from test_promotion_gate import ENV


def misquote(value, role):
    if role:
        value["context_id"] = value["context_id"][:-2]


class RejectedRetry(RoleModels):
    def __init__(self, data, status=404):
        super().__init__(change=misquote)
        self.data, self.status = data, status

    def post_json(self, url, payload, headers):
        if len(self.payloads) < 2:
            raw = json.loads(super().post_json(url, payload, headers))
            if payload["model"] == ADJUDICATOR_MODEL:
                raw.update(provider="Example", id="gen-123")
                raw["usage"]["cost"] = .037123577088
            return json.dumps(raw)
        self.payloads.append(payload)
        body = self.data if isinstance(self.data, bytes) else json.dumps(self.data).encode()
        error = HTTPError(url, self.status, "rejected", {}, BytesIO(body))
        with patch("paper_scout.http._post", side_effect=error):
            return HttpClient(retries=1).post_json(url, payload, headers)


class AssessmentRecovery(unittest.TestCase):
    def test_expired_claim_resumes_at_the_owner_before_fresh_priority_work(self):
        def paper(key, score):
            return SimpleNamespace(canonical_id=key, title=key, decision="relevant", score=score,
                                   first_seen_at="2026-12-10", arxiv_id=None, doi=None, url=None,
                                   semantic_scholar_id=None, openalex_id=None)

        with tempfile.TemporaryDirectory() as tmp:
            configs = {k: SimpleNamespace(sqlite_path=Path(tmp) / k)
                       for k in ("agent_memory", "deep_research")}
            root = configs["agent_memory"].sqlite_path
            day = date(2026, 12, 11)
            daily_budget.reserve_day(root, day, {"arxiv:2612.06945"})
            pending = {"execution": {"outcome": "adjudication_deferred",
                                    "adjudication": {"deferred_kind": "budget"}}}
            papers = [paper("fresh", 99), paper("arxiv:2612.06945", 60)]
            with patch("paper_scout.operational_run.ranked_candidates", return_value=(papers, None)), \
                    patch("paper_scout.operational_run._stored_assessments",
                          side_effect=lambda path: {"arxiv:2612.06945": [pending]} if path == root else {}):
                from datetime import UTC, datetime
                for d in (12, 13):
                    now = datetime(2026, 12, d, tzinfo=UTC)
                    rows, _ = select_operational_candidates(configs, now.isoformat(), now=now)
                    owners = [r.track for r in rows if r.retry.reason == "adjudication_deferred"]
                    self.assertEqual(owners, [] if d == 12 else ["agent_memory"])
                    if d == 13:
                        self.assertEqual(rows[0].canonical_id, "arxiv:2612.06945")

    def test_rate_limit_service_failure_and_bad_configuration_are_distinct(self):
        for status, reason in [(429, "provider_rate_limited"), (503, "scientific_provider_unavailable"),
                               (400, "provider_configuration_error")]:
            budget = RunBudget()
            result = gate(RejectedRetry({"error": {"code": status, "message": "Unsupported parameter"}, "usage": {"cost": 0}}, status), budget=budget)
            self.assertEqual(budget.stopped_reason, reason)
            self.assertEqual(_role_usage(result)["unknown_cost_calls"], 0)

    def test_december_retry_and_reservation_across_days(self):
        for data, charge in [
            (b"Not Found", None),
            ({"error": {"code": 404, "message": "unknown"}}, None),
            ({"error": {"code": 404, "message": "No endpoints found matching your price"}}, 0),
            ({"error": {"code": 404, "message": "No endpoints found"}, "id": "gen-123"}, None),
            ({"error": {"code": 404, "message": "No endpoints found"}, "usage": {"cost": -1}}, None),
            ({"error": {"code": 404, "message": "No endpoints found"}, "usage": {"cost": .006}}, .006),
            ({"error": {"code": 404, "message": "do not log"}, "usage": {"cost": 0}}, 0),
        ]:
            with self.subTest(data=data), tempfile.TemporaryDirectory() as tmp:
                models = RejectedRetry(data)
                budget = RunBudget(tight_route_probe=lambda *_: True)
                deferred = roundtrip(gate(models, budget=budget))
                validate_deferred_receipt(deferred)
                self.assertEqual(len(models.payloads), 3)
                self.assertEqual(models.payloads[-1]["provider"]["max_price"], TIGHT_PRICES)
                _, first, last = deferred.execution["calls"]
                self.assertEqual((first["openrouter_provider"], first["openrouter_id"]), ("Example", "gen-123"))
                self.assertEqual(first["contract_error"], "identity")
                self.assertEqual(last["http_status"], 404)
                self.assertEqual(last["usage"]["cost_usd"], charge)
                self.assertNotIn("do not log", json.dumps(last))
                usage = _role_usage(deferred)
                self.assertEqual(usage["unknown_cost_calls"], int(charge is None))
                self.assertAlmostEqual(usage["openrouter_usd"], .037123577088 + (charge or 0))
                if last["error_kind"] == "no_endpoints":
                    self.assertTrue(budget.may_assess("agent_memory")[0])
                    self.assertEqual(last["billing"]["basis"], "no_endpoints_before_inference")
                db = Path(tmp) / "test.sqlite3"
                day = date(2026, 12, 11)
                owner = daily_budget.reserve_day(db, day, {"fixture", "unreached"})
                daily_budget.start_day(db, day, owner)
                daily_budget.settle_day(db, day, owner, 0, .312949837824 + usage["openrouter_usd"],
                                        day, 18, hold=bool(usage["unknown_cost_calls"]))
                reasons = []
                claimed = daily_budget.reserve_day(db, day + timedelta(days=1), reasons=reasons)
                self.assertEqual(daily_budget.attempts_used(db, day), 18)
                self.assertEqual(claimed is None, charge is None)
                self.assertEqual(reasons, ["previous_day_reservation_held"] if charge is None else [])
                if charge is None:
                    self.assertIsNotNone(daily_budget.reserve_day(db, day + timedelta(days=2)))

    def test_schema_incompatible_route_cannot_enable_tight_offer_or_retry(self):
        def available(*routes, excluded=('alibaba',)):
            offers = [{**route, 'pricing': {'prompt': '0.00000020', 'completion': '0.00000060'}}
                      for route in routes]
            data = json.dumps({'data': {'endpoints': offers}}).encode()
            with patch.object(daily_budget, 'urlopen', return_value=BytesIO(data)):
                return daily_budget.tight_route_available(ADJUDICATOR_MODEL, TIGHT_PRICES, excluded)

        for excluded in ({'tag': 'alibaba'}, {'tag': 'alibaba/us-east-1'}, {'provider_name': 'Alibaba'}):
            self.assertFalse(available(excluded))
            self.assertTrue(available(excluded, excluded=()))
            self.assertTrue(available(excluded, {'tag': 'wafer/us'}))
        models = RoleModels(change=misquote)
        result = gate(models, budget=RunBudget(tight_route_probe=lambda *_: True))
        validate_deferred_receipt(result)
        self.assertEqual(len(models.payloads), 3)
        self.assertNotIn('provider', models.payloads[0])
        for payload in models.payloads[1:]:
            self.assertEqual(payload['model'], ADJUDICATOR_MODEL)
            self.assertTrue(payload['provider']['require_parameters'])
            self.assertEqual(payload['provider']['ignore'], ['alibaba'])
            self.assertEqual(payload['provider']['sort'], 'price')
            self.assertEqual(payload['provider']['max_price']['request'], 0)
        self.assertEqual(models.payloads[-1]['provider']['max_price'], TIGHT_PRICES)
        self.assertAlmostEqual(_role_usage(result)['openrouter_usd'], .002)

    def test_price_probe_matches_the_wire_exclusions_and_caches_malformed_catalogue(self):
        from paper_scout.promotion_gate import _check_dispatch
        with patch.object(daily_budget, 'urlopen', return_value=BytesIO(b'{"data":{"endpoints":[null]}}')) as fetch:
            budget = RunBudget(tight_route_probe=daily_budget.tight_route_available)
            for _ in range(2):
                result = gate(RoleModels(change=misquote), budget=budget)
                validate_deferred_receipt(result)
            self.assertEqual(budget.tight_route_status, 'catalogue_unavailable')
            fetch.assert_called_once()
        probe = Mock(return_value=True)
        budget = RunBudget(tight_route_probe=probe)
        settings = SimpleNamespace(provider='openrouter', model=ADJUDICATOR_MODEL)
        payload = {'provider': {'max_price': TIGHT_PRICES}, 'max_tokens': 4096}
        _check_dispatch(budget, 'primary', settings, [], payload)
        probe.assert_called_once_with(ADJUDICATOR_MODEL, TIGHT_PRICES, ())
        payload['provider']['ignore'] = ['alibaba']
        _check_dispatch(budget, 'adjudicator', settings, [], payload)
        probe.assert_called_with(ADJUDICATOR_MODEL, TIGHT_PRICES, ('alibaba',))

    def test_unavailable_price_offer_skips_only_the_retry_and_counts_the_first_call(self):
        for price, expected in [("0.00000054912", False), ("0.00000013860", True)]:
            data = {"data": {"endpoints": [{"pricing": {"prompt": price, "completion": str(3 * float(price))}}]}}
            with patch.object(daily_budget, "urlopen", return_value=BytesIO(json.dumps(data).encode())):
                self.assertIs(daily_budget.tight_route_available(ADJUDICATOR_MODEL, TIGHT_PRICES), expected)
        probe = Mock(return_value=False)
        budget = RunBudget(tight_route_probe=probe)
        for _ in range(2):
            models = RoleModels(change=misquote)
            result = gate(models, budget=budget)
            self.assertEqual(len(models.payloads), 2)
            self.assertEqual(result.execution["adjudication"]["deferred_kind"], "technical")
            self.assertEqual(result.execution["budget_stop"], "no_affordable_route")
            self.assertTrue(budget.may_assess("another")[0])
            self.assertEqual(_role_usage(result)["openrouter_usd"], .001)
        probe.assert_called_once_with(ADJUDICATOR_MODEL, TIGHT_PRICES, ('alibaba',))
        result.execution["calls"][1]["usage"]["cost_usd"] = 0
        with self.assertRaises(ValueError):
            validate_deferred_receipt(result)

    def test_resume_issues_one_call_and_cannot_hide_its_usage(self):
        result = gate(RoleModels(change=misquote), budget=RunBudget(tight_route_probe=lambda *_: False))
        with patch.dict("os.environ", ENV, clear=True):
            models = RoleModels(change=misquote)
            again = resume_adjudication(result, http=models)
            self.assertEqual(len(models.payloads), 1)
            self.assertEqual(again.execution["outcome"], "adjudication_deferred")
            final = resume_adjudication(again, http=RoleModels())
        self.assertEqual(_role_usage(roundtrip(final))["gemini_calls"], 0)
        final.execution["resumption"]["prior_calls"] = 2
        self.assertEqual(_role_usage(final)["openrouter_calls"], 1)
        with self.assertRaises(ValueError):
            roundtrip(final)

    def test_assessment_health_does_not_conflate_publication_and_science(self):
        self.assertEqual(assessment_health(None, requested=True, skip="previous_day_reservation_held"),
                         ("skipped", "previous_day_reservation_held"))
        self.assertEqual(assessment_health(None, requested=False)[0], "not_requested")
        report = {"budget": {"stopped_reason": None}, "assessment": {"papers_successfully_assessed": 14},
                  "cost": {"unknown_cost_calls": 1, "unattributed_calls": 0}}
        self.assertEqual(assessment_health(report, requested=True), ("degraded", "unknown_model_cost"))
        report["cost"]["unknown_cost_calls"] = 0
        self.assertEqual(assessment_health(report, requested=True)[0], "completed")
        self.assertEqual(assessment_health(report, requested=True, failed=True)[0], "failed")
