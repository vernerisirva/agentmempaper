"""No provider, real identifiers, state or financial writes."""
from dataclasses import fields, replace
from pathlib import Path
import unittest

from paper_scout import http_settlement_shadow as sim

GOOD = sim.Evidence(1, 100000000, "http", 429, sim.DIRECT, sim.MODEL, "standard",
                    project_verified=True, terms_effective=True, tier_verified=True,
                    origin_authenticated=True, one_unary_send=True, final_response=True,
                    exact_reservation=True, no_other_charges=True, no_conflict=True,
                    prospective=True, current_owner=True, final_charge_nano=0)


class HTTPShadow(unittest.TestCase):
    def one(self, **changes):
        result = sim.evaluate((replace(GOOD, **changes),), enabled=True)
        self.assertEqual(result["retained_nano"], GOOD.maximum_nano)
        return result

    def test_isolated_default_and_no_imports(self):
        self.assertIsNone(sim.evaluate((GOOD,)))
        self.assertIsNone(sim.evaluate((GOOD,), enabled=1))
        for p in Path(sim.__file__).parent.glob("*.py"):
            if p != Path(sim.__file__):
                self.assertNotIn("http_settlement_shadow", p.read_text())

    def test_each_gate_is_required(self):
        for f in fields(GOOD):
            if getattr(GOOD, f.name) is True:
                for value in (1, False, None, "true"):
                    self.assertEqual(self.one(**{f.name: value})["matched_subset_nano"], 0)
        for key in ("tier", "endpoint", "model"):
            self.assertEqual(self.one(**{key:"other"})["matched_subset_nano"], 0)
        for v in (None, False, 0.0, 1, -1):
            self.assertEqual(self.one(final_charge_nano=v)["matched_subset_nano"], 0)

    def test_ambiguous_transport_and_nested_http(self):
        for outcome in ("timeout", "transport", "missing_response", "interrupted", "nested", "truncated"):
            self.assertEqual(self.one(outcome=outcome)["matched_subset_nano"], 0)
        for code in (None, 200, 307, "503", True, 429.0, 600):
            self.assertEqual(self.one(status=code)["matched_subset_nano"], 0)
        for code in (408, 429, 503, 504):
            for tier in ("standard", "flex"):
                self.assertEqual(self.one(status=code, tier=tier)["matched_subset_nano"], GOOD.maximum_nano)

    def test_replay_and_interruption(self):
        rows = (GOOD, sim.Evidence(2, 100))
        result = sim.evaluate(rows, enabled=True)
        self.assertEqual(sim.evaluate(rows, enabled=True), result)
        self.assertEqual(result["retained_nano"], 100000100)
        self.assertEqual(result["matched_subset_nano"], 100000000)
        self.assertEqual(result["counts"]["hold_interrupted"], 1)
        for bad in (GOOD, replace(GOOD, slot=True), replace(GOOD, maximum_nano=-1, slot=2)):
            with self.assertRaises(ValueError):
                sim.evaluate((GOOD, bad), enabled=True)
