from copy import deepcopy
from datetime import date
import unittest
from unittest.mock import patch

from experiments.preliminary_reviews import paired_verification as p
from test_evidence_candidate import source
from test_preliminary import response


class PairedVerification(unittest.TestCase):
    def setUp(self):
        self.ids = [p.digest(i) for i in range(9)]
        self.order = p.assignments(self.ids, ["a", "b"])
        self.cases = {}
        for key in self.ids:
            self.cases[key] = {arm: dict(wire=p.digest([key,arm]), response=p.digest([arm,key]),
                                         valid=True, seconds=2.5, debit=30_000_000 if arm=="flash" else 200_000_000)
                               for arm in p.ARMS}
        plan = deepcopy(self.cases)
        for row in plan.values():
            row["verified"] = dict(wire=row["verified"]["wire"], maximum=210_000_000)
        self.lock = dict(cases=plan, assignments=self.order, fields=list(p.FIELDS), protocol=p.protocol_pin())
        self.pin = p.digest(self.lock)
        self.readings = {name: {code: dict(response=self.cases[key][arm]["response"],
                                           labels=dict.fromkeys(p.FIELDS, True))
                                for code,key,arm in rows} for name,rows in self.order.items()}

    def compare(self):
        return p.compare(self.cases,self.readings,self.lock,self.pin)

    def test_exact_input_and_control(self):
        src = source()
        flash = response(src)
        body, meta = p.correction(src, flash, date(2026,12,20))
        self.assertEqual(p.digest(body),meta["wire"])
        self.assertTrue(body["messages"][1]["content"].startswith(src["context"]["text"]))
        self.assertTrue(body["messages"][1]["content"].endswith(flash["choices"][0]["message"]["content"]))
        self.assertEqual(meta["maximum"],meta["upper_inputs"]*10000+4096*40000)
        with patch.object(p.preliminary,"MAX_INPUT_BYTES",1), self.assertRaises(ValueError):
            p.correction(src,flash,date(2026,12,20))
        with self.assertRaises(ValueError):
            p.correction(src,dict(flash,model=p.capability.ASTRA),date(2026,12,20))

    def test_complete_pairs_include_failures_and_both_charges(self):
        self.cases[self.ids[0]]["verified"]["valid"] = False
        for reader, items in self.order.items():
            for code,key,arm in items:
                if arm=="direct" and reader=="b":
                    self.readings[reader][code]["labels"]["configuration"]=False
                if arm=="verified" and key==self.ids[0]:
                    self.readings[reader][code]=None
        result=self.compare()
        self.assertIsNone(result["arms"]["direct"]["per_accepted"])
        self.assertEqual(result["arms"]["verified"]["usd"],"2.07")
        self.assertEqual(result["arms"]["verified"]["per_accepted"],"0.25875")
        self.assertEqual(result["arms"]["verified"]["median_seconds"],5)
        self.assertEqual(result["unique_debit"],3_870_000_000)
        self.assertEqual(result["contrasts"]["verified_vs_direct"]["paired_p"],2/256)
        self.assertEqual(result["contrasts"]["verified_vs_direct"]["wins"],8)
        self.assertEqual(result["arms"]["flash"]["accepted"],9)

    def test_blind_and_frozen(self):
        self.assertTrue({i[0] for i in self.order["a"]}.isdisjoint(i[0] for i in self.order["b"]))
        for readers in (["a","a"],["a","A"],["a","a "],["a"," "],[1,2]):
            with self.assertRaises(ValueError):
                p.assignments(self.ids,readers)
        with self.assertRaises(ValueError):
            p.assignments(range(9), ["a","b"])
        self.lock["fields"].pop()
        with self.assertRaises(ValueError):
            self.compare()

    def test_reject_rebinding_nonboolean_and_unsettled(self):
        key=self.ids[0]
        for arm, field, value in [("flash","debit",2),("direct","response",p.digest("other")),
                                  ("verified","seconds",float("nan")),("verified","valid",1),
                                  ("verified","debit",None),("verified","debit",300_000_000),
                                  ("verified","wire",p.digest("other")),("verified","response",p.digest("other"))]:
            with self.subTest(field=field), patch.dict(self.cases[key][arm],{field:value}), self.assertRaises(ValueError):
                self.compare()
        next(iter(self.readings["a"].values()))["labels"]["useful"]=1
        with self.assertRaises(ValueError):
            self.compare()


    def test_presentation_order_protocol_and_token_reuse(self):
        self.order["a"].reverse()
        with self.assertRaises(ValueError):
            self.compare()
        self.order["a"].reverse()
        with patch.object(p, "protocol_pin", return_value=p.digest("other")), self.assertRaises(ValueError):
            self.compare()
        self.order["a"][0][0] = self.order["b"][0][0]
        self.pin = p.digest(self.lock)
        with self.assertRaises(ValueError):
            self.compare()

    def test_bad_lock_even_with_matching_digest(self):
        for value in (None, "x", self.cases[self.ids[1]]["verified"]["wire"]):
            self.lock["cases"][self.ids[0]]["verified"]["wire"] = value
            self.cases[self.ids[0]]["verified"]["wire"] = value
            self.pin = p.digest(self.lock)
            with self.assertRaises(ValueError):
                self.compare()
