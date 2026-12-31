"""Only synthetic local card checks. Do not send model requests."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from paper_scout import card_check_shadow as sim, interest

ABSTRACT = "We test a search tool. Speed improves on one dataset."
PAPER = dict(title="An example", abstract=ABSTRACT)
SPAN = (2, 2, 0)
CARD = dict(about="We test a search tool.", why="It may help.", idea="Try other tasks.",
            concern="Only one dataset.", finding="Speed improves on one dataset.", limit="")


class CardCheck(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(interest, "withdrawals", return_value={}))
        self.body, self.parts = sim.candidate(PAPER, CARD, span=SPAN, enabled=True)
        self.rows = [dict(n=i, r="scope", e="on one dataset", v="supported", p="")
                     for i in range(1, len(self.parts)+1)]

    def decode(self, rows, end="stop"):
        return sim.decode(json.dumps(dict(papers=rows)), (self.body, self.parts), PAPER, CARD, span=SPAN,
                          finish=end, enabled=True)

    def test_isolated_disabled(self):
        self.assertIsNone(sim.candidate(PAPER, CARD))
        self.assertIsNone(sim.decode("", [], {}, {}, finish="stop"))
        for file in Path(sim.__file__).parent.glob("*.py"):
            if file != Path(sim.__file__):
                self.assertNotIn("card_check_shadow", file.read_text())

    def test_preserve_entire_question_and_contract(self):
        original, parts = interest.check_request(PAPER, CARD)
        self.assertEqual(self.parts, parts)
        self.assertEqual(parts[-1], "quoted")
        self.assertEqual(self.body["messages"][1], original["messages"][1])
        self.assertTrue(self.body["messages"][0]["content"].startswith(interest.CHECK))
        for key in ("model", "temperature", "reasoning_effort", "max_tokens"):
            self.assertEqual(self.body[key], original[key])
        self.assertEqual(interest.check_request(PAPER, CARD)[0], original)
        self.assertLess(len(json.dumps(self.rows)), len(self.decode(self.rows)))

    def test_rejections_and_quotation_memory(self):
        for v in ("outcome", "overstated", "unsupported", "contradicted"):
            rows = deepcopy(self.rows)
            rows[-1].update(v=v, p="omitted condition")
            rows[0].update(v=v, p="overstated")
            answer = self.decode(rows)
            self.assertEqual(set(interest.failing(answer, len(rows))), {1, len(rows)})
            self.assertEqual(interest.refused(answer, CARD), [CARD["about"]])
            self.assertIn("about", interest.repeated(CARD, interest.refused(answer, CARD)))
            problems = interest.verdict_problems(answer, self.parts)
            self.assertTrue(interest.misquoted(CARD, [dict(check="fixture", problems=problems, text=CARD)]))
            self.assertEqual(interest.failing(self.decode(self.rows), len(rows)), {})
            self.assertEqual(problems[-1], "quoted: omitted condition")

    def test_no_partial_or_repaired_output(self):
        for change in (dict(n=True), dict(n=2), dict(e="invented"), dict(r=""),
                       dict(v="OK"), dict(v="unsupported"), dict(p="adverse"),
                       dict(r="word "*21), dict(extra=3), dict(e="o"), dict(r="\ud800"),
                       dict(r="\0"), dict(v="unsupported", p="\u200b"), dict(p=" ")):
            with self.assertRaises(ValueError):
                self.decode([self.rows[0] | change] + self.rows[1:])
        for rows in (self.rows[:-1], self.rows*2, self.rows[::-1]):
            with self.assertRaises(ValueError):
                self.decode(rows)
        with self.assertRaises(ValueError):
            self.decode(self.rows, "length")
        with self.assertRaises(ValueError):
            sim.decode('{"papers":[],"papers":[]}', (self.body, self.parts), PAPER, CARD,
                       span=SPAN, finish="stop", enabled=True)

    def test_source_withdrawal_and_changed_question(self):
        for changed in (dict(finding="invented"), dict(limit="invented")):
            with self.assertRaises(ValueError):
                sim.candidate(PAPER, CARD | changed, span=SPAN, enabled=True)
        with patch.object(interest, "withdrawals", return_value={interest.fingerprint(CARD["about"]): {"day": "fixture"}}):
            with self.assertRaises(ValueError):
                self.decode(self.rows)
        for key, changed in (("temperature", False), ("max_tokens", 4096.0)):
            with patch.dict(self.body, {key: changed}), self.assertRaises(ValueError):
                self.decode(self.rows)
        self.parts[0] = "malicious"
        with self.assertRaises(ValueError):
            self.decode(self.rows)
