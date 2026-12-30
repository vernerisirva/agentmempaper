import json
from hashlib import sha256
from decimal import Decimal
import unittest

from experiments.provider_review.financial_preflight import compare, within_cap


class FinancialPreflight(unittest.TestCase):
    def wire(self, **changes):
        request = dict(model="deepseek/deepseek-v4-pro-0813", max_tokens=4096, temperature=0,
                       messages=[dict(role="system",content="test"),dict(role="user",content="test")],
                       reasoning=dict(enabled=False,exclude=True),response_format=dict(type="json_schema"),
                       provider=dict(order=["wafer"], allow_fallbacks=False, require_parameters=True,
                                     max_price=dict(prompt=1.65, completion=4.95, request=0)))
        request["provider"].update(changes)
        wire = json.dumps(request).encode()
        return wire, sha256(wire).hexdigest()

    def test_tariff_forecast_never_replaces_frozen_reservation(self):
        wire, digest = self.wire()
        answer = compare(wire,digest)
        self.assertEqual(set(answer["catalogue_by_endpoint"]), {"wafer/mxfp4","wafer/us"})
        self.assertLess(answer["catalogue_max"], answer["unchanged_wire_max"])
        self.assertTrue(within_cap([answer["unchanged_wire_max"]], Decimal("9.00")))
        self.assertFalse(within_cap([answer["unchanged_wire_max"]], Decimal("9.50")))
        self.assertEqual(sha256(wire).hexdigest(), digest)
        with self.assertRaises(ValueError):
            compare(wire+b" ",digest)

    def test_ambiguous_route_and_missing_fee_cap_fail_closed(self):
        for changes in ({"allow_fallbacks":True}, {"order":["inworld"]},
                        {"require_parameters":False}, {"max_price":{"prompt":1.65,"completion":4.95}}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                compare(*self.wire(**changes))
        self.assertIsNone(compare(*self.wire(max_price=dict(prompt=.26,completion=.8,request=0)))["catalogue_max"])
