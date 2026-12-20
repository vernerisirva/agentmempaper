from datetime import date
import unittest
from unittest.mock import patch

from experiments.preliminary_reviews import capability as c, runner
from paper_scout import preliminary, provider_budget
from paper_scout.operational_preflight import CostCeilingExceeded
from test_evidence_candidate import source


DAY = date(2026, 12, 20)


class DiagnosticComparison(unittest.TestCase):
    def test_matched_exact_pilot_messages_and_bound(self):
        src = source()
        row = dict(context_id=src["context"]["context_id"], revision=src["revision"],
                   pages=1, canonical_id=src["context"]["canonical_id"])
        wires = set()
        for model in c.MODELS:
            google = model in (c.FLASH, c.CARBON)
            pilot = runner.task(row, src, "gemini-standard-low" if google else "mini-low")
            body = c.payload(src, model)
            self.assertEqual(body, dict(pilot["body"], model=model))
            scenario = c.scenario(src, model, DAY)
            wires.add(scenario["wire"])
            p, q = c.rates(model, DAY)
            self.assertEqual(scenario["maximum"], p * scenario["upper_inputs"] + q * 4096)
            if model in (c.CARBON, c.ASTRA):
                with self.assertRaises(CostCeilingExceeded):
                    provider_budget.bound(pilot["provider"], body, DAY)
            else:
                self.assertEqual(scenario["maximum"], provider_budget.bound(pilot["provider"], body, DAY)[0])
        self.assertEqual(len(wires), 4)

    def test_deny_unreviewed_routes_dates_and_large_prompts(self):
        for day in (date(2026, 12, 19), date(2027, 2, 1), None):
            with self.assertRaises(ValueError):
                c.scenario(source(), c.ASTRA, day)
        with self.assertRaises(ValueError):
            c.payload(source(), "provider-latest")
        with patch.object(preliminary, "MAX_INPUT_BYTES", 1):
            with self.assertRaises(ValueError):
                c.scenario(source(), c.ASTRA, DAY)
        with patch.object(c, "payload", return_value={"messages": ["x" * 196000], "max_tokens": 1}):
            with self.assertRaises(ValueError):
                c.scenario(source(), c.ASTRA, DAY)

    def test_prices_include_default_writes_and_early_step(self):
        self.assertEqual(c.rates(c.CARBON, date(2027, 1, 10)), (4000, 20000))
        self.assertEqual(c.rates(c.CARBON, date(2027, 1, 11)), (5000, 20000))
        self.assertEqual(c.rates(c.ASTRA, DAY), (10000, 40000))
        self.assertEqual(c.rates(c.FLASH, date(2026, 12, 31)), (1500, 7500))

    def test_direct_exclusion_and_revision(self):
        src = source()
        with patch.object(preliminary, "protected", return_value={src["context"]["canonical_id"]}):
            with self.assertRaises(ValueError):
                c.payload(src, c.CARBON)
        with self.assertRaises(ValueError):
            c.payload(dict(src, revision="2612.11111v3"), c.ASTRA)

    def test_cues_use_unique_table_labels_and_no_outcome(self):
        clue = " Table I, TABLE I, Table 1, Table 2, Table 3, Table 4. " + "1.25 " * 120
        self.assertEqual(c.signals(source(clue))["table_refs"], 5)
        self.assertTrue(c.signals(source(clue))["flag"])
        self.assertFalse(c.signals(source())["flag"])

    def test_missing_does_not_count_as_correct(self):
        self.assertEqual(c.tradeoff(dict(a=True, b=True, c=False, d=False),
                                    dict(a=True, b=False, c=True, d=False)),
                         dict(hit=1, miss=1, extra=1, clear=1))
        for bad in ({}, {"a": None}, {"a": 1}, {"b": True}):
            with self.assertRaises(ValueError):
                c.tradeoff({"a": True}, bad)
