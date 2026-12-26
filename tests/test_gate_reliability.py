"""Failure patterns from the December 2026 gate review, as short invented texts.

RecordedBehaviour pins what the present gate does, including where it is wrong; it is a
measurement, not an endorsement. ProposedContract covers tests/gate_proposal.py only.
"""
import json
from pathlib import Path
import re
import unittest

from paper_scout.promotion_protocol import INDEPENDENCE_FIELD, RUBRIC
from evaluation_independence_scenarios import CIRCULAR, block
from gate_proposal import ANSWERS, QUESTIONS, contract_error, proposed_outcome
from test_gemini_promotion_pair import PairModels, run_gate
from test_promotion_gate import INDEPENDENT

ROOT = Path(__file__).resolve().parent.parent
CASES = json.loads((ROOT / 'tests/fixtures/gate_reliability_cases.json').read_text(encoding='utf-8'))['cases']
# The second reviewer names the reuse, then clears it with corroboration it declares itself.
DISMISSED = block(signal_reuse='materially_reused')
TODAY = {'clear': (INDEPENDENT, 'pass'), 'dismissed': (DISMISSED, 'pass'), 'vetoed': (CIRCULAR, 'uncertain')}
BASE = {'comparison': 'matched', 'variation': 'larger', 'scorer': 'objective', 'support': 'confirms',
        'consistency': 'agrees', 'selection': 'no'}


class SplitModels(PairModels):
    """The first reviewer passes the paper; the second gives its own independence answer."""

    def __init__(self, second, decision):
        super().__init__('pass', decision)
        self.answers = (INDEPENDENT, second)

    def post_json(self, url, payload, headers):
        self.independence = self.answers[min(len(self.calls), 1)]
        return super().post_json(url, payload, headers)


def role(case):
    given = {k: {'answer': v, 'evidence_ids': []} for k, v in BASE.items()}
    given.update({k: {'answer': v[0], 'evidence_ids': v[1:]} for k, v in case['answers'].items()})
    veto = case['today'] == 'vetoed' and not case.get('wrong_veto')
    return {'checks': given, 'concern': 'major' if veto else 'none', 'reasons': case.get('reasons', [])}


class RecordedBehaviour(unittest.TestCase):
    def test_present_gate_follows_the_declared_independence_answer_alone(self):
        for name, (second, decision) in TODAY.items():
            with self.subTest(today=name):
                result = run_gate(SplitModels(second, decision))
                self.assertEqual(result.execution['outcome'], 'success')
                self.assertEqual(result.quality_status, decision)

    def test_six_flawed_cases_pass_and_two_sound_ones_are_held(self):
        passes = {c['id'] for c in CASES if TODAY[c['today']][1] == 'pass'}
        self.assertEqual(sum(bool(c.get('holds')) for c in CASES if c['id'] in passes), 6)
        self.assertEqual({c['id'] for c in CASES if c['id'] not in passes and not c.get('holds')},
                         {'known_answers_called_reuse', 'held_for_missing_intervals'})

    def test_present_contract_asks_none_of_the_proposed_questions(self):
        result = run_gate(PairModels())
        for answers in (result.execution['primary'], result.execution['adjudicator']):
            self.assertIn(INDEPENDENCE_FIELD, answers)
            self.assertFalse(set(ANSWERS) & set(answers))
        self.assertFalse([k for k, q in QUESTIONS.items() if q in RUBRIC])


class ProposedContract(unittest.TestCase):
    def test_each_case_gets_the_required_outcome(self):
        for case in CASES:
            with self.subTest(case=case['id']):
                holds = case.get('holds', [])
                self.assertEqual(proposed_outcome(role(case), role(case)),
                                 ('uncertain' if holds else 'pass', holds, case.get('shows', [])))

    def test_one_reviewer_is_enough_to_hold(self):
        flawed, clean = role(CASES[0]), role({'today': 'clear', 'answers': {}})
        self.assertEqual(proposed_outcome(clean, clean)[0], 'pass')
        self.assertEqual(proposed_outcome(flawed, clean), proposed_outcome(clean, flawed))
        self.assertEqual(proposed_outcome(clean, flawed)[0], 'uncertain')

    def test_a_blocking_answer_without_its_passages_is_not_accepted(self):
        for case in (c for c in CASES if c.get('holds')):
            answers = role(case)['checks']
            self.assertIsNone(contract_error(answers))
        answers = role(next(c for c in CASES if c['id'] == 'advice_against_own_table'))['checks']
        answers['consistency']['evidence_ids'] = ['B1', 'B1']
        self.assertEqual(contract_error(answers), 'evidence')

    def test_every_question_has_a_passing_neighbour_and_each_blocking_one_a_holding_case(self):
        for name in set(ANSWERS) - {'scorer'}:
            self.assertTrue([c for c in CASES if name in c.get('shows', []) and not c.get('holds')], name)
            self.assertEqual(any(name in c.get('holds', []) for c in CASES), name != 'comparison', name)

    def test_texts_are_short_and_name_no_paper(self):
        for case in CASES:
            self.assertLess(len(case['text']), 260, case['id'])
            self.assertIsNone(re.search(r'https?:|arxiv|doi|\d{4}\.\d{5}', case['text'], re.I))
            cited = {i for v in case['answers'].values() for i in v[1:]}
            self.assertTrue(cited <= set(re.findall(r'\bB\d\b', case['text'])), case['id'])

    def test_production_does_not_import_the_proposal(self):
        for path in ROOT.rglob('*.py'):
            if 'tests' not in path.relative_to(ROOT).parts:
                self.assertNotIn('gate_proposal', path.read_text(encoding='utf-8'), str(path))


if __name__ == '__main__':
    unittest.main()
