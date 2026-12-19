"""Offline cross-checks of the capacity analysis. No production data is required."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from experiments.scout_capacity.estimate import (
    outcome_growth, project, route_metrics, site_bytes, storage_projection, wilson,
)
from paper_scout.export_index import convert


class CapacityTests(unittest.TestCase):
    def setUp(self):
        self.bulk = {
            'cost': {'gemini_calls': 10, 'gemini_input_tokens': 500_000, 'gemini_output_tokens': 10_000},
            'adjudication': {'primary_assessments': 9, 'primary_passes': 8, 'primary_uncertain': 1},
            'started_at': '2026-12-18T22:00:00+00:00', 'completed_at': '2026-12-18T22:04:00+00:00',
        }
        self.ds = dict(calls=10, success=8, known_cost_usd=.6, prompt_tokens=400_000, completion_tokens=8_000,
                       contract_failures=2, other_failures=0, unpriced=0)

    def test_scenarios_preserve_separate_ceilings_and_distinct_reviewers(self):
        for caps in ((10, 0, 3), (10, 5, 0), (0, 5, 3), (10, 0, 0), (5, 2, 3), (10, 5, 3)):
            with self.subTest(caps=caps):
                r = project(self.bulk, self.ds, ceilings=caps)
                self.assertEqual(r['attempts'] == 0, not caps[0] or not any(caps[1:]))
                self.assertAlmostEqual(sum(r['reviews']), .81*r['attempts'])
                self.assertAlmostEqual(r['complete'], .90*r['attempts'] - .05*r['reviews'][0] - .20*r['reviews'][1])
                for cap, cost in zip(caps, r['spend']):
                    self.assertLessEqual(cost, .90*cap)
                self.assertLessEqual(r['attempts'], 300)

    def test_price_expiry_attempt_cap_and_throughput_sensitivity(self):
        dec = project(self.bulk, self.ds, model='nano')
        jan = project(self.bulk, self.ds, model='nano', january=True)
        self.assertLessEqual(jan['attempts'], dec['attempts']//2)
        discounted = project(self.bulk, self.ds, model='nano', batch_share=1)
        self.assertEqual(discounted['attempts'], 300)
        self.assertEqual(dec['reviews'][1], 0)
        stress = project(self.bulk, self.ds, model='nano', openai_failure=.25)
        self.assertLess(stress['complete'], dec['complete'])
        self.assertEqual(stress['spend'], dec['spend'])

    def test_invalid_planning_inputs_rejected(self):
        for wrong in (dict(limit=301), dict(batch_share=1.1), dict(ceilings=(11, 0, 0)),
                      dict(ceilings=(9, 6, 1)), dict(ceilings=(2, 1, 4)), dict(openai_failure=-.1)):
            with self.assertRaises(ValueError):
                project(self.bulk, self.ds, **wrong)

    def test_incomplete_measurements_do_not_inflate_success_or_savings(self):
        record = {'budget': {'router_responses': {'Route': self.ds}}, 'cost': {'deepseek_calls': 10}}
        old = {'budget': {}, 'cost': {'deepseek_calls': 20}}
        self.assertEqual(route_metrics([old, record, record])['Route']['calls'], 20)
        self.ds['unpriced'] = 1
        with self.assertRaises(ValueError):
            route_metrics([record])
        self.ds['unpriced'] = 0
        record['cost']['deepseek_calls'] += 1
        with self.assertRaises(ValueError):
            route_metrics([record])
        self.assertGreater(wilson(0, 5)[1], wilson(0, 100)[1])

    def test_storage_measures_expanded_git_index_without_writing(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'papers').mkdir()
            (root / 'data').mkdir()
            row = dict(canonical_id='x', detail_json='papers/x.json', detail_page='papers/x.html',
                       assessment_label='Passed AI screen', scholarly_quality=dict(evidence=['quoted'], coverage={}))
            (root / 'papers/x.json').write_text(json.dumps(row, indent=2))
            (root / 'papers/x.html').write_text('paper')
            listing = root / 'data/papers.json'
            listing.write_text(json.dumps([row], indent=2))
            expected = site_bytes(root)
            convert(listing, for_git=True, threshold=0, row_threshold=0)
            original = listing.read_bytes()
            self.assertEqual(site_bytes(root), expected)
            self.assertEqual(listing.read_bytes(), original)
            self.assertEqual(expected[1]['Passed AI screen'][2], sum(expected[0].values()) - 2)

    def test_frozen_track_constant_and_growth_weighted_by_actual_counts(self):
        self.assertEqual(storage_projection(10, {'Frozen computer vision': 100, 'Other': 50}, 20), 200)
        sizes = {'Passed AI screen': (1, 1, 10), 'AI assessment inconclusive': (3, 5, 30),
                 'Awaiting AI assessment': (40, 1, 2)}
        self.assertEqual(outcome_growth(sizes), 23)
