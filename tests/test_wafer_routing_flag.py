"""Offline-only; switching the flag in tests must never contact a provider."""
import unittest
from unittest.mock import patch

from paper_scout.operational_preflight import RunBudget
from paper_scout.promotion_gate import TIGHT_PRICES, PREFER_WAFER
from test_conditional_adjudication import RoleModels, gate
from test_assessment_recovery import misquote
from experiments.gate_trial import trial


class WaferRouting(unittest.TestCase):
    def test_frozen_plan_still_verifies_and_flag_is_disabled(self):
        self.assertFalse(PREFER_WAFER)
        self.assertEqual(len([c for c in trial.manifest()["cases"] if c["case"] != "check"]), 60)

    def test_only_operational_adjudicator_routing_changes_when_explicitly_enabled(self):
        baseline, alternate = RoleModels(change=misquote), RoleModels(change=misquote)
        for enabled, model in ((False, baseline), (True, alternate)):
            with patch("paper_scout.promotion_gate.PREFER_WAFER", enabled):
                gate(model, budget=RunBudget(tight_route_probe=lambda *_: True))
        self.assertEqual(len(baseline.payloads), 3)
        self.assertEqual(len(alternate.payloads), 3)
        self.assertEqual(baseline.payloads[0], alternate.payloads[0])
        for a,b in zip(baseline.payloads[1:], alternate.payloads[1:]):
            self.assertEqual({k:v for k,v in a.items() if k != "provider"},
                             {k:v for k,v in b.items() if k != "provider"})
            self.assertEqual(a["provider"]["sort"], "price")
            self.assertNotIn("sort", b["provider"])
            self.assertEqual(b["provider"]["order"], ["wafer"])
            self.assertTrue(b["provider"]["allow_fallbacks"])
            self.assertEqual({k:v for k,v in a["provider"].items() if k != "sort"},
                             {k:v for k,v in b["provider"].items() if k not in ("order","allow_fallbacks")})
        self.assertEqual(alternate.payloads[-1]["provider"]["max_price"], TIGHT_PRICES)
