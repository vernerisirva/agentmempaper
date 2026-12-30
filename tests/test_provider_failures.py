"""Synthetic transports exercise the production gate, queue, billing and health summary."""
from contextlib import redirect_stdout
from dataclasses import replace
from datetime import date
import hashlib
from io import BytesIO, StringIO
import json
from pathlib import Path
import socket
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from paper_scout import cli
from paper_scout.config import QualityConfig, QualityFullTextConfig
from paper_scout.discovery_metrics import assessment_health, write_health
from paper_scout.http import HttpClient
from paper_scout.operational_eligibility import retry_state
from paper_scout.operational_preflight import RunBudget, active_run_budget
from paper_scout.promotion_gate import resume_adjudication
from paper_scout.operational_run import OperationalCandidate, OperationalMetrics, TrackSelection
from paper_scout.promotion_protocol import PRIMARY_MODEL, validate_deferred_receipt, validate_receipt
from paper_scout.provider_errors import ProviderHealth, classify
from paper_scout.quality_service import assess_and_store_candidate, quality_assessment_matches_mode
from paper_scout.state import PaperStore
from test_conditional_adjudication import RoleModels, gate, roundtrip
from test_promotion_gate import ENV, fixture

SECRET = 'Bearer private-manuscript-test-secret'
TARGET = 'arxiv:2607.08448'


class Reject(RoleModels):
    def __init__(self, status=400, detail=None, *, router=False, body=None, cost=None):
        super().__init__()
        self.status, self.router = status, router
        data = {'error': {'code': status, 'message': SECRET, **(detail or {})}}
        if cost is not None:
            data['usage'] = {'cost': cost}
        self.body = json.dumps(data).encode() if body is None else body

    def post_json(self, url, payload, headers):
        if self.router and payload['model'] == PRIMARY_MODEL:
            return super().post_json(url, payload, headers)
        self.payloads.append(payload)
        error = HTTPError(url, self.status, SECRET, {'X-Test': SECRET}, BytesIO(self.body))
        with patch('paper_scout.http._post', side_effect=error):
            return HttpClient(retries=1).post_json(url, payload, headers)


def walk(models):
    track = 'agent_memory'
    budget = RunBudget()
    metrics = OperationalMetrics()
    store = SimpleNamespace(quality_candidates=lambda days, paper_id, early_listing=False: [(paper_id, object(), 'relevant')])
    configs = {track: SimpleNamespace(sqlite_path=':memory:', curation_path=None, quality=None)}
    summary = TrackSelection(track)
    results = []
    for rank in range(len(models)):
        key = f'arxiv:2607.{8448 + rank:05d}'
        summary.candidates.append(OperationalCandidate(key, track, rank + 1, 'fixture', retry_state(key, [])))

    def run(_config, _store, _paper, key, *args, **kwargs):
        model = models[len(results)]
        if isinstance(model, Exception):
            raise model
        results.append(roundtrip(gate(model, key, budget)))
        return results[-1]

    def distinct_fixture(key):
        candidate, document, selected, seed = fixture(key)
        digest = hashlib.sha256(key.encode()).hexdigest()
        identity = dict(selected.coverage['manuscript_identity'], source_content_hash=digest)
        selected = replace(selected, content_hash=digest, coverage=dict(selected.coverage, manuscript_identity=identity))
        return candidate, document, selected, replace(seed, source_content_hash=digest)

    with patch.object(cli, 'PaperStore', return_value=store), patch.object(cli, 'assess_and_store_candidate', run), \
            patch('test_conditional_adjudication.fixture', distinct_fixture), redirect_stdout(StringIO()):
        # GitHub interprets simulated ::warning:: lines even inside unit tests.
        cli._assess_selected(summary.candidates, configs, budget, metrics, {track: summary})
    metrics.budget = budget.to_dict()
    return metrics.to_dict(), results


class ProviderFailures(unittest.TestCase):
    def test_december_18_walk_continues_and_persists_both_attempts(self):
        with self.assertLogs('paper_scout.http', level='WARNING') as logs:
            report, results = walk([Reject(detail={'status': 'INVALID_ARGUMENT'}), RoleModels(), RoleModels()])
        self.assertEqual(len(results), 3)
        failed, *good = results
        self.assertEqual((failed.execution['outcome'], failed.quality_status), ('transport_failure', 'uncertain'))
        with patch.dict('os.environ', ENV, clear=True):
            self.assertFalse(quality_assessment_matches_mode(QualityConfig(mode='llm'), failed))
        for row in good:
            validate_receipt(row)
        work = report['assessment']
        self.assertEqual((work['papers_attempted'], work['papers_successfully_assessed'], work['promoted']), (3, 2, 2))
        self.assertEqual(report['budget']['openrouter_spend_usd'], .002)
        self.assertEqual(assessment_health(report, requested=True)[0], 'partial')
        event = failed.execution['calls'][0]['diagnostic']
        self.assertEqual((event['category'], event['manuscript'], event['http_status'], event['model']),
                         ('ambiguous_request', TARGET, 400, PRIMARY_MODEL))
        self.assertEqual(event['reason'], 'INVALID_ARGUMENT')
        self.assertGreater(event['request_bytes'], event['estimated_input_tokens'])
        self.assertNotIn(SECRET, str(logs.output) + json.dumps(report) + str(failed.execution))
        with tempfile.TemporaryDirectory() as tmp:
            store = PaperStore(Path(tmp) / 'state.sqlite3')
            first = store.save_quality_assessment(failed)
            recovered = walk([RoleModels()])[1][0]
            self.assertEqual(recovered.source_content_hash, failed.source_content_hash)
            second = store.save_quality_assessment(recovered)
            self.assertNotEqual(first, second)
            self.assertEqual(second, store.save_quality_assessment(recovered))
            self.assertTrue(retry_state(TARGET, [failed.to_dict(), recovered.to_dict()]).completed)
            root = Path(tmp)
            (root / 'discovery-assessment.json').write_text(json.dumps(report))
            with patch.dict('os.environ', {'GITHUB_STEP_SUMMARY': str(root / 'summary'),
                                           'GITHUB_OUTPUT': str(root / 'outputs'), 'RUN_ASSESSMENT': 'true'}):
                with redirect_stdout(StringIO()) as output:
                    write_health(root)
                self.assertIn('::warning::', output.getvalue())
            summary = (root / 'summary').read_text()
            self.assertIn('**partial**', summary)
            self.assertIn(TARGET, summary)
            self.assertIn('ambiguous_request', summary)
            self.assertNotIn(SECRET, summary)
            self.assertIn('issue=false', (root / 'outputs').read_text())

    def test_first_confirmed_global_failure_ends_walk(self):
        for status, detail, category in (
            (400, {'details': [{'reason': 'API_KEY_INVALID'}]}, 'invalid_credentials'),
            (400, {'status': 'RESOURCE_EXHAUSTED'}, 'quota'),
            (400, {'message': 'Invalid schema for response_format'}, 'invalid_schema'),
            (400, {'message': 'Unsupported parameter reasoning_effort'}, 'unsupported_parameter'),
            (400, {'message': 'Invalid JSON payload received.'}, 'malformed_request'),
            (401, {}, 'invalid_credentials'), (403, {}, 'access_denied'), (402, {}, 'billing'),
            (404, {}, 'model_unavailable'), (429, {}, 'rate_limited'), (503, {}, 'temporary_outage')):
            with self.subTest(category=category):
                model = Reject(status, detail)
                report, results = walk([model, RoleModels()])
                self.assertEqual((len(results), len(model.payloads)), (1, 1))
                self.assertEqual(report['budget']['provider_health']['counts'], {category: 1})
                self.assertEqual(assessment_health(report, requested=True)[0], 'failed')
        report, _ = walk([RoleModels(), Reject(403), RoleModels()])
        self.assertEqual(assessment_health(report, requested=True)[0], 'degraded')

    def test_google_invalid_argument_hints_are_allowlisted_and_specific(self):
        for message, reason, stop in (
            ('Thinking level is unsupported: THINKING_LEVEL_MINIMAL', 'UNSUPPORTED_MINIMAL_THINKING', True),
            ('Thinking budget 0 is not allowed for this model', 'THINKING_REQUIRED', True),
            ('Thinking budget 0 is not allowed. The minimal supported budget is 128.', 'THINKING_REQUIRED', True),
            ('This model only supports thinking mode', 'UNSUPPORTED_THINKING_PARAMETER', True),
            ('Inspect your thinking configuration', 'THINKING_CONFIGURATION', False),
            ('Check response schema field', 'RESPONSE_FORMAT', False),
            ('Review billing account', 'BILLING', False),
            ('Request contains an invalid argument.', 'GENERIC_INVALID_ARGUMENT', False),
        ):
            if reason != 'GENERIC_INVALID_ARGUMENT':
                message += ' ' + SECRET
            budget = RunBudget()
            model = Reject(detail={'status': 'INVALID_ARGUMENT', 'message': message})
            result = roundtrip(gate(model, budget=budget))
            event = result.execution['calls'][0]['diagnostic']
            self.assertEqual(event['reason'], reason)
            self.assertEqual(bool(budget.stopped_reason), stop)
            self.assertNotIn(SECRET, str(result.execution) + str(budget.to_dict()))

    def test_local_evidence_precedes_incidental_thinking_language(self):
        for signal, message, category in (
            ('INVALID_ARGUMENT', 'The input token count exceeds the limit. This model only supports '
             '128000 tokens including thinking tokens.', 'context_limit'),
            ('CONTEXT_LENGTH_EXCEEDED', 'Unsupported thinking level', 'context_limit'),
            ('SAFETY', 'Thinking budget 0 is not allowed', 'content_rejected'),
            ('INVALID_ARGUMENT', 'Only supports 128000 tokens including thinking tokens.', 'ambiguous_request'),
        ):
            budget = RunBudget()
            model = Reject(detail={'status': signal, 'message': message})
            result = roundtrip(gate(model, budget=budget))
            self.assertEqual(result.execution['calls'][0]['diagnostic']['category'], category)
            self.assertIsNone(budget.stopped_reason)

    def test_local_rejections_malformed_bodies_and_upstream_signals(self):
        for model, expected in (
                (Reject(413), 'context_limit'),
                (Reject(detail={'message': 'The input token count exceeds the maximum'}), 'context_limit'),
                (Reject(body=b'!' * 70000), 'ambiguous_request'),
                (Reject(body=b'not JSON'), 'ambiguous_request'),
                (Reject(body=b'[{"error":{"code":400,"status":"SAFETY"}}]'), 'content_rejected'),
                (Reject(422, {'details': [None, {'reason': {}}], 'status': SECRET}), 'ambiguous_request')):
            budget = RunBudget()
            result = roundtrip(gate(model, budget=budget))
            self.assertIsNone(budget.stopped_reason)
            self.assertEqual(result.execution['calls'][0]['diagnostic']['category'], expected)
            self.assertNotIn(SECRET, json.dumps(budget.to_dict()))
        self.assertEqual(classify(400, {'metadata': {'raw': '{"error":{"code":"context_length_exceeded"}}'}},
                                  'openrouter'), 'context_limit')

    def test_breaker_stops_walk_after_three_distinct_failures_on_either_role(self):
        for router in (False, True):
            report, results = walk([Reject(router=router, cost=0) for _ in range(5)])
            self.assertEqual(len(results), 3)
            self.assertEqual(report['budget']['stopped_reason'], 'provider_circuit_open')
            self.assertEqual(report['assessment']['nominees_not_walked'], 2)

    def test_breaker_counts_distinct_sources_and_resets_per_provider(self):
        health = ProviderHealth()

        def event(source, provider='google', category='ambiguous_request'):
            call = dict(provider=provider, model=PRIMARY_MODEL, attempt=1, status='failed' if category else 'success')
            return health.observe(call, SimpleNamespace(canonical_id=SECRET, source_hash=source), {}, category, None)

        for source in 'aaaaab':
            self.assertIsNone(event(source))
        event('a', category=None)
        for source in 'abb':
            self.assertIsNone(event(source))
        event('z', 'openrouter', None)
        self.assertEqual(event('c'), 'provider_circuit_open')
        self.assertEqual(len(health.examples), 8)
        self.assertNotIn(SECRET, json.dumps(health.summary()))

    def test_moderation_and_explicit_refusals_do_not_trip_breaker(self):
        for detail in ({'metadata': {'raw': '{"error":{"code":"content_policy_violation"}}'}},
                       {'metadata': {'reasons': ['safety'], 'flagged_input': SECRET}},
                       {'message': 'Request blocked: prompt injection patterns detected'}):
            report, results = walk([Reject(403, detail, router=True, cost=0), RoleModels()])
            self.assertEqual(len(results), 2)
            self.assertEqual(report['budget']['provider_health']['counts'], {'content_rejected': 1})
            self.assertNotIn(SECRET, json.dumps(report))
        report, results = walk([RoleModels(finish='content_filter') for _ in range(4)] + [RoleModels()])
        self.assertEqual(len(results), 5)
        self.assertEqual([r.execution['outcome'] for r in results[:4]], ['protocol_failure'] * 4)
        self.assertEqual(report['assessment']['promoted'], 1)
        self.assertEqual(classify(403, {'metadata': {'limit_source': 'openrouter_key_limit'}}, 'openrouter'), 'billing')

    def test_embedded_provider_code_and_explicit_refusal_have_successful_transport(self):
        for response, code, category in (
                ({'error': {'code': 429, 'message': SECRET}}, 429, 'rate_limited'),
                ({'model': PRIMARY_MODEL, 'choices': [{'finish_reason': 'stop', 'message': {'refusal': SECRET}}]},
                 None, 'content_rejected')):
            client = RoleModels()
            with patch.object(client, 'post_json', return_value=json.dumps(response)):
                row = gate(client)
            event = row.execution['calls'][0]['diagnostic']
            self.assertEqual((event['http_status'], event['provider_code'], event['category']), ('2xx', code, category))
            self.assertNotIn(SECRET, str(row.execution))

    def test_resumed_contract_failures_are_terminal_on_attempt_one(self):
        _, deferred = walk([Reject(413, router=True, cost=.001) for _ in range(3)])
        budget = RunBudget()
        token = active_run_budget.set(budget)
        try:
            for index, row in enumerate(deferred, 1):
                client = RoleModels(change=lambda value, role: value.update(context_id='wrong'))
                with patch.dict('os.environ', ENV, clear=True):
                    result = roundtrip(resume_adjudication(row, http=client))
                validate_deferred_receipt(result)
                self.assertEqual(len(client.payloads), 1)
                self.assertEqual(result.execution['calls'][-1]['status'], 'contract_failure')
                self.assertEqual(budget.stopped_reason, 'provider_circuit_open' if index == 3 else None)
        finally:
            active_run_budget.reset(token)

    def test_router_costs_and_deferred_primary_on_rejection(self):
        for charge in (0, .012, None):
            model = Reject(router=True, cost=charge)
            report, results = walk([model, RoleModels()])
            validate_deferred_receipt(results[0])
            self.assertEqual(len(model.payloads), 2)
            self.assertEqual(len(results), 1 if charge is None else 2)
            if charge is None:
                self.assertEqual(report['budget']['stopped_reason'], 'unknown_model_cost')
            else:
                self.assertAlmostEqual(report['budget']['openrouter_spend_usd'], charge + .001)

    def test_no_replay_after_uncertain_delivery_or_storage_failure(self):
        for problem in (TimeoutError(SECRET), ConnectionResetError(SECRET)):
            with patch('paper_scout.http._post', side_effect=problem) as send:
                report, _ = walk([HttpClient(retries=1), RoleModels()])
                self.assertEqual(send.call_count, 1)
                self.assertEqual(report['budget']['stopped_reason'], 'scientific_provider_unavailable')
        with self.assertLogs('paper_scout.cli') as logs:
            report, _ = walk([OSError(SECRET), RoleModels()])
        self.assertEqual(report['budget']['stopped_reason'], 'unknown_model_cost')
        self.assertNotIn(SECRET, str(logs.output))

    def test_retry_only_before_connection_and_recheck_utc_day_and_price(self):
        for change in ('none', 'expired', 'ceiling', 'outage'):
            client = RoleModels()
            budget = RunBudget()
            posted = []
            original = client.post_json

            def submit(url, payload, headers):
                posted.append(payload['model'])
                if len(posted) == 2 or len(posted) == 3 and change == 'outage':
                    with patch('paper_scout.http._post', side_effect=URLError(socket.gaierror(-3, SECRET))):
                        return HttpClient(retries=1).post_json(url, payload, headers)
                return original(url, payload, headers)

            def backoff(_seconds):
                if change == 'expired':
                    budget.reservation_day = date(2000, 1, 1)
                if change == 'ceiling':
                    budget.openrouter_spend_usd = 3

            with patch.object(client, 'post_json', submit), patch('paper_scout.promotion_gate.sleep', backoff):
                result = roundtrip(gate(client, budget=budget))
            if change == 'none':
                validate_receipt(result)
                self.assertEqual(len(result.execution['calls']), 2)
                self.assertEqual(len(client.payloads), 2)
                self.assertEqual(cli._role_usage(result)['openrouter_usd'], .001)
                self.assertEqual(budget.provider_health.counts, {'connection_recovered': 1})
            else:
                validate_deferred_receipt(result)
                self.assertEqual(len(posted), 3 if change == 'outage' else 2)
                self.assertEqual(len(client.payloads), 1)
                self.assertEqual(cli._role_usage(result)['openrouter_calls'], 0)
                self.assertEqual(cli._role_usage(result)['unknown_cost_calls'], 0)
                self.assertIsNotNone(budget.stopped_reason)

    def test_corrupt_document_conversion_never_sends_metadata_for_review(self):
        from paper_scout.models import ClassificationResult
        from paper_scout.full_text import select_assessment_text
        candidate, document, _, _ = fixture()

        def convert(paper, source, **kw):
            if source:
                raise UnicodeError(SECRET)
            return select_assessment_text(paper, source, **kw)

        with tempfile.TemporaryDirectory() as tmp, patch.dict('os.environ', ENV, clear=True), \
                patch('paper_scout.quality_service.fetch_and_extract_pdf', return_value=document), \
                patch('paper_scout.quality_service.select_assessment_text', convert), \
                patch('paper_scout.promotion_gate._post') as dispatch:
            store = PaperStore(Path(tmp) / 'state.sqlite3')
            config = QualityConfig(enabled=True, mode='llm', full_text=QualityFullTextConfig(enabled=True))
            result = assess_and_store_candidate(config, store, candidate, 'fixture',
                ClassificationResult(91, 'relevant', 'fixture'), direct_pdf_url=document.source_url)
            self.assertEqual(result.execution['outcome'], 'manuscript_unavailable')
            dispatch.assert_not_called()
