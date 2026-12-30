"""Only simulated traffic, including when a test enables the candidate."""
import json
import unittest
from unittest.mock import patch

from paper_scout.operational_preflight import CostCeilingExceeded, RunBudget
from paper_scout.promotion_gate import TIGHT_PRICES, PREFER_WAFER, ADJUDICATOR_MODEL
from paper_scout.wafer_route import prefer, verify
from test_conditional_adjudication import RoleModels, gate
from test_assessment_recovery import misquote
from experiments.gate_trial import trial


def offers():
    def row(tag, name, quantization, rates):
        return dict(tag=tag, provider_name=name, model_id=ADJUDICATOR_MODEL, status=0,
                    quantization=quantization, service_tier=None, context_length=1048576,
                    max_prompt_tokens=None, max_completion_tokens=943718,
                    supported_parameters=["temperature", "reasoning", "structured_outputs",
                                          "max_tokens", "response_format"],
                    pricing=dict(zip(("prompt", "completion", "input_cache_read"), rates)))
    return [row("wafer/us", "Wafer", "mxfp4", ("0.0000009", "0.0000026", "0.0000000873")),
            row("digitalocean", "DigitalOcean", "unknown", ("0.00000132", "0.00000396", "0.000000044"))]


def receipt():
    return dict(model=ADJUDICATOR_MODEL, provider="Wafer", id="gen-1",
                usage=dict(prompt_tokens=100, completion_tokens=50, total_tokens=150,
                           prompt_tokens_details=dict(cached_tokens=0), cost=.00022))


class Metered(RoleModels):
    def post_json(self, url, payload, headers):
        raw = super().post_json(url, payload, headers)
        if "only" in payload.get("provider", {}):
            return json.dumps(json.loads(raw) | receipt())
        return raw


class WaferRouting(unittest.TestCase):
    def setUp(self):
        normal = RoleModels()
        gate(normal, budget=RunBudget())
        self.base = normal.payloads[1]

    def test_flag_is_disabled_and_no_probe_means_no_change(self):
        self.assertFalse(PREFER_WAFER)
        self.assertEqual(len([c for c in trial.manifest()["cases"] if c["case"] != "check"]), 60)
        model = RoleModels()
        with patch("paper_scout.promotion_gate.PREFER_WAFER", True):
            gate(model, budget=RunBudget())
        self.assertEqual(model.payloads[1], self.base)

    def test_only_first_normal_operational_route_changes(self):
        baseline, alternate = Metered(change=misquote), Metered(change=misquote)
        for enabled, model in ((False, baseline), (True, alternate)):
            with patch("paper_scout.promotion_gate.PREFER_WAFER", enabled):
                gate(model, budget=RunBudget(tight_route_probe=lambda *_: True, preferred_route_probe=offers))
        self.assertEqual(len(baseline.payloads), 3)
        self.assertEqual(len(alternate.payloads), 3)
        self.assertEqual(baseline.payloads[0], alternate.payloads[0])
        self.assertEqual(baseline.payloads[2], alternate.payloads[2])
        self.assertEqual(alternate.payloads[2]["provider"]["max_price"], TIGHT_PRICES)
        route = alternate.payloads[1]["provider"]
        self.assertEqual(alternate.payloads[1], baseline.payloads[1] | dict(provider=route))
        self.assertEqual(route, dict(order=["wafer/us", "digitalocean"], only=["wafer/us", "digitalocean"],
                                    allow_fallbacks=False, require_parameters=True,
                                    max_price=self.base["provider"]["max_price"]))

    def test_excludes_sibling_ambiguous_routes_drift_and_missing_capabilities(self):
        for change in (dict(status=1), dict(tag="wafer/mxfp4"), dict(service_tier="priority"),
                       dict(context_length=8192), dict(supported_parameters=[]), dict(max_prompt_tokens=1),
                       dict(max_completion_tokens=4095), dict(quantization="unknown")):
            row, fallback = offers()
            wire = prefer(self.base, lambda: [row | change, fallback])
            self.assertEqual(wire["provider"]["only"], ["digitalocean"])
        for change in (dict(request="0.01"), dict(prompt="0.0000007"), dict(completion="0.0000031"),
                       dict(input_cache_read="NaN"), dict(overrides=[])):
            row = offers()[0]
            row["pricing"].update(change)
            with self.assertRaises(CostCeilingExceeded):
                prefer(self.base, lambda: [row])
        for rows in ([], None, offers() * 2, [offers()[1], offers()[1] | dict(tag="digitalocean/us")]):
            with self.assertRaises(CostCeilingExceeded):
                prefer(self.base, lambda: rows)

    def test_no_affordable_route_defers_before_the_router(self):
        models = Metered()
        budget = RunBudget(preferred_route_probe=lambda: [])
        with patch("paper_scout.promotion_gate.PREFER_WAFER", True):
            gate(models, budget=budget)
        self.assertEqual(len(models.payloads), 1)
        self.assertEqual(budget.stopped_reason, "provider_route_unavailable")

    def test_reprice_final_bytes_and_enforce_existing_budget(self):
        wire = prefer(self.base, offers)
        budget = RunBudget()
        self.assertGreater(budget.openrouter_request_bound(wire), budget.openrouter_request_bound(self.base))
        budget.held_usd = budget.remaining_usd - budget.openrouter_request_bound(self.base)
        with self.assertRaises(CostCeilingExceeded):
            budget.check_openrouter_request([], wire)

    def test_valid_fallback_and_cache_but_never_an_unverified_receipt(self):
        wire = prefer(self.base, offers)
        good = receipt()
        good["provider"] = "DigitalOcean"
        good["usage"].update(cost=.0002662, prompt_tokens_details=dict(cached_tokens=50))
        verify(json.dumps(good), wire, RunBudget())
        for patch_data in (dict(model="other"), dict(id=None), dict(provider="Inworld"), dict(service_tier="flex"),
                           dict(usage={}), dict(usage=receipt()["usage"] | {"cost": .001}),
                           dict(usage=receipt()["usage"] | {"total_tokens": 1}), {}):
            budget = RunBudget()
            verify(json.dumps(receipt()), wire, budget)
            with self.assertRaises(ValueError):
                verify(json.dumps(receipt() | ({"id": "gen-2"} if patch_data else {}) | patch_data), wire, budget)
            self.assertEqual(budget.stopped_reason, "unknown_model_cost")

    def test_missing_host_never_accepted_or_retried(self):
        models = RoleModels()
        budget = RunBudget(preferred_route_probe=offers)
        with patch("paper_scout.promotion_gate.PREFER_WAFER", True):
            gate(models, budget=budget)
        self.assertEqual(len(models.payloads), 2)
        self.assertEqual(budget.stopped_reason, "unknown_model_cost")
