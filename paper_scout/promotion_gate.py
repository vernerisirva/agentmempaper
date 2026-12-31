"""Two scientific roles, a conditional blind adjudication with one bounded contract retry; fail closed."""
import copy
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
import json
import logging
import os
import re
import socket
from time import monotonic, sleep
from urllib.error import URLError
from urllib.parse import urlsplit
import uuid

from paper_scout.evidence_context import build_evidence_context, digest
from paper_scout.http import HttpClient, HttpRequestError, UnreservedInference, paid_endpoint
from paper_scout import gemini_observation as observer
from paper_scout.operational_preflight import active_run_budget, CostCeilingExceeded
from paper_scout.promotion_protocol import (
    ASSESSMENT_VERSION, GATE_VERSION, INDEPENDENCE_CONTRACT, PRIMARY_MODEL,
    ADJUDICATOR_MODEL, RUBRIC, RECEIPT_VERSION, agreement, canonical_json, parse_response,
    response_binding, MAX_EVIDENCE_IDS, MODEL_PROVIDERS, PROVIDERS, RETRY_POLICY,
    ResponseContractError, attempt_binding, model_pair_provenance, schema, source_block,
    validate_context, validate_pair, INJECTION_SCAN_GATE_VERSIONS, INJECTION_SCAN_VERSION, injection_concern, reviewer_directed_text,
    ADJUDICATION_POLICY, CONDITIONAL_GATE_VERSIONS, DEFERRED_OUTCOME, adjudication_mode, audit_sample, context_from_dict, disagreement,
    validate_deferred_receipt,
)
from paper_scout.provider_errors import ProviderHealth, classify, error_body, safe_reason
from paper_scout.quality_models import QualityEvidence
from paper_scout.manuscript_coverage import validate_assessment_coverage
from paper_scout.quality_llm import _reported_usage

LOGGER = logging.getLogger(__name__)

MAX_INPUT_BYTES = 600_000
MAX_OUTPUT_TOKENS = 4096
GOOGLE_REASONING_EFFORT = "low"
# Ceiling rates checked against public provider endpoints; no tools/cache writes.
# OpenRouter enforces these server side. Google's endpoint has no equivalent
# price-cap parameter, so its per-call commitment uses reviewed standard rates.
PRICE_LIMITS = {'deepseek/deepseek-v4-pro-0813': (1.65, 4.95),
                'anthropic/claude-sonnet-4.6': (3.3, 16.5),
                'anthropic/claude-opus-4.6': (5.5, 27.5)}
TIGHT_PRICES = {'prompt': .26, 'completion': .80, 'request': 0}
# December 18: repeated paid responses omitted required scientific fields.
# Re-admit only after a controlled check against the unchanged schema.
EXCLUDED_ROUTES = {ADJUDICATOR_MODEL: ("alibaba",)}
# Disabled until the frozen provider pilot, independent review and owner approval.
# The alternative does not replace the pinned model, schema, exclusions or caps.
PREFER_WAFER = False


@dataclass(frozen=True)
class RoleSettings:
    """One scientific role's provider, pinned model and credential."""

    provider: str
    model: str
    api_key: str
    base_url: str


def role_settings(model):
    """Resolve one role's provider endpoint and credential, or None if unconfigured.

    Each role reads its own provider credential, so the primary assessor and the
    independent adjudicator do not share an account or an endpoint.
    """
    provider = MODEL_PROVIDERS.get(model)
    if provider is None:
        raise ValueError('unknown scientific model provider')
    spec = PROVIDERS[provider]
    api_key = next((os.environ[name] for name in spec['credential_env']
                    if os.environ.get(name, '').strip()), None)
    if not api_key:
        return None
    base_url = next((os.environ[name] for name in spec['base_url_env']
                     if os.environ.get(name, '').strip()), spec['base_url']).rstrip('/')
    # An exact host match keeps one provider's credential off another's endpoint.
    parsed = urlsplit(base_url)
    if parsed.scheme != 'https' or parsed.netloc != spec['host'] or parsed.query or parsed.fragment:
        raise ValueError('pinned scientific model requires its own provider host')
    return RoleSettings(provider=provider, model=model, api_key=api_key, base_url=base_url)


def settings_from_env():
    mode = os.environ.get('PAPER_SCOUT_LLM_PROVIDER', 'auto').lower()
    if mode in {'', 'none', 'off', 'rules'}:
        return None
    primary = os.environ.get('PAPER_SCOUT_QUALITY_LLM_MODEL') or PRIMARY_MODEL
    adjudicator = os.environ.get('PAPER_SCOUT_QUALITY_ADJUDICATOR_MODEL') or ADJUDICATOR_MODEL
    validate_pair(primary, adjudicator)
    pair = (role_settings(primary), role_settings(adjudicator))
    # Both scientific roles must be configured; one credential is not a usable gate.
    return pair if all(pair) else None


def _wire_coverage(coverage):
    """Encode repeated section keys once. Retain every value, row and column in order."""
    result = dict(coverage)
    for key in ("sections", "selected_sections"):
        rows = coverage.get(key)
        if not isinstance(rows, list) or len(rows) < 2 or not isinstance(rows[0], dict):
            continue
        columns = list(rows[0])
        if columns and all(isinstance(row, dict) and list(row) == columns for row in rows):
            result[key] = {"columns": columns, "rows": [list(row.values()) for row in rows]}
    return result


def request_payload(role, settings, context, coverage, *, retry=False):
    if retry and role != 'adjudicator':
        raise ValueError('only adjudication has a contract retry')
    instruction = RUBRIC
    # The scientific standard for this dimension is stated once, in RUBRIC. What is
    # added here is only the output-format contract over the values each role declares,
    # in the same form as the adjudication contract below: it restates no scientific
    # standard, changes none, and sets no pass-rate target.
    instruction += """
evaluation_independence is answered from the manuscript under the standard already
stated above; the rules here are output format only. Keep each of its prose fields to
one or two sentences. Report a corroboration_direction only when
independent_corroboration is present, and always report one when it is. concern is
major when signal_reuse is materially_reused and independent_corroboration is anything
other than present, or when corroboration_direction is contradicts under a
materially_reused or uncertain signal. Where signal_reuse is materially_reused or
uncertain, concern is none only when independent_corroboration is present and
corroboration_direction is supports. A major concern cannot accompany your pass.
"""
    if role == 'primary':
        instruction += '\nIndependently assess the manuscript. decision is pass or uncertain.'
    else:
        # Blind by construction: no other assessment is ever part of this request, so
        # agreement between the roles is evidence rather than deference.
        instruction += """\nIndependently decide from the manuscript alone whether it should be promoted.
No other assessment is supplied. Look for counterevidence throughout the supplied
context and reach your own evaluation_independence judgment from the manuscript.
Decide whether contribution, method, evaluation, limitations, citation
support and claim scope justify admission. Any important unsupported overclaim means uncertain. Report concise
blocking reasons and your own evidence IDs. No hidden reasoning is supplied or requested.
The decision and blocking_reasons must agree structurally. When promotion_decision is
pass, return blocking_reasons: [] and write nothing in it; never state in prose that
there are no blocking reasons. When one or more blocking reasons exist, list each of
them and promotion_decision cannot be pass. This is an output-format requirement and
changes no scientific standard: it does not make promotion easier or harder.
"""
        instruction += f"""Return at most {MAX_EVIDENCE_IDS} distinct evidence IDs.
Cite the smallest sufficient set of supplied blocks supporting the promotion decision,
blocking reasons and major quality dimensions. Prefer strongest, directly relevant,
non-duplicative evidence; do not enumerate every remotely relevant block. Preserve
support for all material judgments; this budget does not relax the scientific rubric.
"""
        if retry:
            instruction += f"""This is the one permitted fresh adjudication after an output
contract failure. Independently adjudicate the original manuscript again. Return at most {MAX_EVIDENCE_IDS} distinct evidence IDs and obey the
response schema, including the structural rule that a pass has an empty blocking_reasons
array and that any blocking reason means the decision is not pass, and the
evaluation_independence rules stated above.
Select only evidence necessary to justify your final decision.
No previous adjudication is supplied; do not infer or preserve its conclusion.
"""
    content = {'canonical_id': context.canonical_id, 'source_content_hash': context.source_hash,
               'context_id': context.context_id, 'coverage': coverage, 'manuscript': context.text}
    # Keep the primary content encoding stable for historical request reconstruction.
    # Keep the complete evidence namespace and manuscript. Put the three exact
    # identifiers the reviewer must return together after the long document.
    if role == 'adjudicator' and settings.model == ADJUDICATOR_MODEL:
        content = {'coverage': _wire_coverage(coverage), 'manuscript': context.text,
                   'canonical_id': context.canonical_id, 'source_content_hash': context.source_hash,
                   'context_id': context.context_id}
        user_text = json.dumps(content, ensure_ascii=False, separators=(',', ':'))
    else:
        user_text = json.dumps(content, ensure_ascii=False)
    payload = {'model': settings.model, 'temperature': 0, 'max_tokens': MAX_OUTPUT_TOKENS,
               'messages': [{'role': 'system', 'content': instruction},
                            {'role': 'user', 'content': user_text}],
               'response_format': {'type': 'json_schema', 'json_schema': {
                   'name': 'promotion_' + role + '_v2', 'strict': True, 'schema': schema(role)}}}
    # Gemini 3.8 Flash requires thinking. The compatibility API maps "none"
    # to an unsupported minimal level. Only final structured answers are used.
    if settings.provider == 'openrouter':
        input_price, output_price = PRICE_LIMITS[settings.model]
        payload['reasoning'] = {'enabled': False, 'exclude': True}
        payload['provider'] = {'require_parameters': True,
                               'max_price': {'prompt': input_price, 'completion': output_price}}
        if role == 'adjudicator' and settings.model in EXCLUDED_ROUTES:
            payload['provider']['ignore'] = list(EXCLUDED_ROUTES[settings.model])
        budget = active_run_budget.get()
        if budget is not None:
            payload['provider']['max_price']['request'] = 0
            if settings.model == ADJUDICATOR_MODEL:
                payload['provider']['sort'] = 'price'
                if retry or budget.openrouter_request_bound(payload) > budget.remaining_usd:
                    # Restrict the actual provider offer before the independent
                    # dispatch check. Rates are USD per million tokens.
                    payload['provider']['max_price'].update(TIGHT_PRICES)
                elif PREFER_WAFER and role == 'adjudicator' and budget.preferred_route_probe is not None:
                    # Only the reserved automatic science walk supplies this probe.
                    # Never widen the tight budget or change a contract retry.
                    from paper_scout.wafer_route import prefer
                    try:
                        payload = prefer(payload, budget.preferred_route_probe)
                    except CostCeilingExceeded:
                        budget._stop("provider_route_unavailable")
                        raise
    elif settings.provider == 'google':
        payload['reasoning_effort'] = GOOGLE_REASONING_EFFORT
    else:
        raise ValueError('unknown scientific provider')
    if len(json.dumps(payload).encode('utf-8')) > MAX_INPUT_BYTES:
        raise ValueError('promotion request exceeds byte budget; no call sent')
    return payload


def _billing(provider, usage):
    """Record what the provider actually reported; never invent a monetary cost.

    A token count alone cannot identify how a charge was funded.
    """
    if usage.get('cost_usd') is not None:
        return {'source': provider, 'basis': 'provider_reported', 'cost_usd': usage['cost_usd']}
    return {'source': provider, 'cost_usd': None,
            'basis': 'unknown',
            'billing_cost': 'UNKNOWN'}


def _record_router_error(call, data, payload):
    """The classifier cannot establish a charge or imply a free rejection."""
    detail = data.get('error', {})
    if not detail or detail.get('code') != call['http_status']:
        return
    call['usage'] = _reported_usage(data)
    call['billing'] = _billing('openrouter', call['usage'])
    # OpenRouter's billing FAQ excludes failed model attempts, but ancillary
    # services can cost money. Recognize only an explicit pre-routing refusal
    # of this plain text request. A bare HTTP status or missing usage never suffices.
    message = detail.get('message')
    if (call["http_status"] == 404 and isinstance(message, str)
            and re.match(r'^No endpoints found\b', message, re.I)
            and not (set(data) - {'error', 'user_id'})
            and not (set(detail) - {'code', 'message', 'metadata'})
            and detail.get('metadata') in (None, {})
            and payload.get('model') == ADJUDICATOR_MODEL
            and set(payload) == {'model', 'temperature', 'max_tokens', 'messages', 'response_format',
                                 'reasoning', 'provider'}
            and all(isinstance(m.get('content'), str) for m in payload['messages'])
            and payload['provider']['max_price'].get('request') == 0):
        call['usage']['cost_usd'] = 0.0
        call['billing'] = {'source': 'openrouter', 'basis': 'no_endpoints_before_inference', 'cost_usd': 0.0}
        call['error_kind'] = 'no_endpoints'


def _check_dispatch(budget, role, settings, calls, payload):
    if budget is not None:
        budget.check_dispatch_day()
        if settings.provider == "openrouter":
            budget.check_openrouter_request(calls, payload)
            prices = payload['provider']['max_price']
            if prices == TIGHT_PRICES and settings.model == ADJUDICATOR_MODEL:
                budget.check_tight_route(settings.model, prices, retry=any(c['kind'] == role for c in calls),
                                         excluded=payload['provider'].get('ignore', ()))


def _before_connect(exc):
    cause = exc.__cause__
    return (isinstance(cause, URLError) and exc.status_code is None
            and isinstance(cause.reason, (socket.gaierror, ConnectionRefusedError)))


class _ContentRejection(ValueError):
    """A filtered completion cannot satisfy the scientific response contract."""


class _RejectedResponse(HttpRequestError):
    """The POST succeeded at transport level but the provider returned an error."""

    def __init__(self, settings, category):
        super().__init__('provider_error', settings.base_url, 'provider rejected completion')
        self.category = category


def call_model(role, settings, context, payload, client, calls, run_id, *, final_attempt=True):
    budget = active_run_budget.get()
    _check_dispatch(budget, role, settings, calls, payload)
    ledger = budget.ledger if budget is not None else None
    commitment = sample = raw = None
    if ledger and settings.provider == "google":
        commitment = uuid.uuid4().hex
        try:
            ledger.reserve(commitment, "google", payload)
        except CostCeilingExceeded as exc:
            budget.primary_refusals += 1
            if str(exc) != "google_projection_exceeds_ceiling" or budget.primary_refusals >= 4:
                budget.primary_block = str(exc)
            raise
        if (observer.ENABLED and role == "primary"
                and os.getenv("PAPER_SCOUT_WORKLOAD") in ("science", "recovery")
                and settings.base_url == "https://generativelanguage.googleapis.com/v1beta/openai"):
            sample = observer.begin(ledger, commitment, "science", "standard")
    call = {'kind': role, 'model': settings.model, 'provider': settings.provider,
            'context_id': context.context_id,
            'attempt': 1 + sum(c['kind'] == role for c in calls),
            'status': 'failed', 'usage': _reported_usage({}),
            'request_sha256': digest(json.dumps(payload, ensure_ascii=False, sort_keys=True))}
    call['billing'] = _billing(settings.provider, call['usage'])
    if commitment:
        call['budget_reference'] = commitment
    calls.append(call)
    timed = settings.provider == 'openrouter' and budget is not None
    started = monotonic() if timed else None
    health = budget.provider_health if budget is not None else ProviderHealth()
    category = retry = None
    try:
        try:
            raw = _post(settings, payload, client)
        except HttpRequestError as exc:
            # One retry only for a proven pre-connect failure. Never replay a
            # timeout, reset, HTTP response or request of uncertain delivery.
            if not _before_connect(exc):
                raise
            sleep(1)
            retry = 'blocked_before_dispatch'
            _check_dispatch(budget, role, settings, calls[:-1], payload)
            retry = 'connection_retry_failed'
            raw = _post(settings, payload, client)
            retry = 'connection_retry_received_response'
        return _validate_response(role, settings, context, raw, call, run_id, payload=payload)
    except UnreservedInference as exc:
        calls.pop()
        timed = False
        raise CostCeilingExceeded("unreserved_inference") from exc
    except _ContentRejection:
        category = 'content_rejected'
        raise
    except _RejectedResponse as exc:
        call['error_kind'] = 'provider_error'
        category = exc.category
        raise
    except HttpRequestError as exc:
        if _before_connect(exc) and retry == 'connection_retry_failed':
            # Both connection attempts failed before a request could leave.
            # Persist the technical outcome, but there is no model call to bill.
            calls.pop()
            timed = False
        data = error_body(exc, settings.provider)
        call.update(http_status=exc.status_code, error_kind=exc.kind, provider_reason=safe_reason(data.get('error')))
        if exc.retry_after_seconds is not None and 0 <= exc.retry_after_seconds <= 86400:
            call['retry_after_seconds'] = int(exc.retry_after_seconds)
        if settings.provider == 'openrouter':
            _record_router_error(call, data, payload)
        else:
            call["usage"] = _reported_usage(data)
            call["billing"] = _billing(settings.provider, call["usage"])
            if "model" in data and data["model"] != settings.model:
                call["model_mismatch"] = True
        category = ('no_endpoints' if call['error_kind'] == 'no_endpoints' else
                    classify(exc.status_code, data.get('error'), settings.provider))
        raise
    except ResponseContractError:
        category = 'contract_failure'
        raise
    except CostCeilingExceeded:
        if retry != 'blocked_before_dispatch':
            raise
        # The connection never opened and dispatch was refused before retry.
        calls.pop()
        timed = False
        call['http_status'] = None
        category = 'connection_blocked'
        raise
    except Exception:
        category = 'invalid_response'
        raise
    finally:
        if commitment:
            try:
                ledger.settle(commitment, call["usage"], unsent=not any(c is call for c in calls),
                              wrong_model=call.get("model_mismatch", False))
            except Exception:
                budget.stop_for_unknown_cost()
                raise
            finally:
                if sample is not None:
                    observer.finish(sample, ledger, commitment, raw, call.get("status") == "success")
        if timed:
            budget.record_router_response(call, monotonic() - started)
        stop = health.observe(call, context, payload, category, retry, final_attempt=final_attempt)
        if budget is not None and stop and not budget.stopped_reason:
            budget._stop(stop)


def _post(settings, payload, client):
    endpoint = settings.base_url + '/chat/completions'
    budget = active_run_budget.get()
    token = paid_endpoint.set(endpoint if budget and budget.ledger else None)
    try:
        return client.post_json(endpoint, payload, headers={'Authorization': 'Bearer ' + settings.api_key})
    finally:
        paid_endpoint.reset(token)


class _EnvelopeObject(dict):
    """Retain duplicate names locally. Never persist provider objects or reasoning."""

    def __init__(self, pairs):
        super().__init__()
        self.duplicates = set()
        self.billing_fields = []
        for key, value in pairs:
            if key in {"usage", "cost"}:
                self.billing_fields.append((key,value))
            if key in self:
                self.duplicates.add(key)
            self[key] = value


def _validate_response(role, settings, context, raw, call, run_id, *, payload=None):
    try:
        response = json.loads(raw, object_pairs_hook=_EnvelopeObject)
    except (ValueError, TypeError, RecursionError):
        call["invalid_envelope_json"] = True
        raise
    if not isinstance(response, dict):
        call["malformed_envelope"] = True
        raise ValueError('invalid response envelope')

    # Only the envelope, selected choice and message govern the completion.
    # A duplicate in unrelated provider metadata cannot invalidate the answer.
    keys = response.duplicates
    usage = response.get("usage")
    disputed = "usage" in keys
    if isinstance(usage, dict):
        disputed |= bool(usage.duplicates.intersection({
            "prompt_tokens", "completion_tokens", "total_tokens", "cost",
            "prompt_tokens_details", "completion_tokens_details",
        }))
        for field, part in (("prompt_tokens_details","cached_tokens"),
                            ("completion_tokens_details","reasoning_tokens")):
            detail = usage.get(field)
            disputed |= isinstance(detail, dict) and part in detail.duplicates
    if "model" in keys:
        call["model_mismatch"] = True
    # Leave ambiguous charges to the existing unknown-cost path. Preserve
    # unique usage even if the answer is malformed. Never retry this error.
    call['usage'] = _reported_usage({} if disputed else response)
    if disputed and settings.provider == "google":
        # Missing token counters retain the existing full commitment. Still pass
        # through every potential over-quote via the largest numeric charge
        # actually reported, even if a duplicate later provided a lower cost.
        amounts = [_reported_usage({"usage": {"cost": value}})["cost_usd"]
                   for k, item in response.billing_fields if k == "usage" and isinstance(item, dict)
                   for field, value in item.billing_fields if field == "cost"]
        call["usage"]["cost_usd"] = max((x for x in amounts if x is not None), default=None)
    call['billing'] = _billing(settings.provider, call['usage'])
    if settings.provider == 'openrouter' and not response.get('error'):
        for field in ('provider', 'id'):
            value = response.get(field)
            if isinstance(value, str) and re.fullmatch(r'[\w .:/-]{1,128}', value):
                call['openrouter_' + field] = value
    if (PREFER_WAFER and payload and role == "adjudicator" and settings.provider == "openrouter"
            and "only" in payload["provider"]):
        from paper_scout.wafer_route import verify
        # Keep the generation ID, host and reported bill for reconciliation
        # even when the new policy quarantines this response.
        verify(raw, payload, active_run_budget.get())
    error = response.get("error")
    if "model" in response and response["model"] != settings.model:
        call["model_mismatch"] = True
    if isinstance(error, dict):
        call['provider_reason'] = safe_reason(error)
        code = str(error.get('code', ''))
        if re.fullmatch('[45][0-9]{2}', code):
            call['provider_code'] = int(code)
        raise _RejectedResponse(settings, classify(call.get('provider_code', 200), error, settings.provider))
    if not error and response.get('model') != settings.model:
        call["model_mismatch"] = True
    if error or response.get('model') != settings.model:
        raise ValueError('provider error or wrong returned model')
    if disputed or keys.intersection({"choices", "model", "error", "provider", "id"}):
        call["malformed_envelope"] = True
        raise ValueError("ambiguous response envelope")
    choices = response.get('choices')
    if not isinstance(choices, list) or len(choices) != 1:
        call["malformed_envelope"] = True
        raise ValueError('expected exactly one completion')
    choice = choices[0]
    if not isinstance(choice, dict) or choice.duplicates.intersection({'finish_reason', 'message'}):
        call['malformed_envelope'] = True
        raise ValueError('malformed provider choice')
    finish = choice.get('finish_reason')
    call['finish_reason'] = finish if finish in ('stop', 'length', 'content_filter', 'tool_calls', 'error') else None
    if finish == 'content_filter':
        raise _ContentRejection('provider withheld completion')
    if call['finish_reason'] != 'stop':
        raise ValueError('missing, truncated or abnormal completion')
    message = choice.get('message')
    if not isinstance(message, dict) or message.duplicates.intersection({"refusal", "tool_calls", "content"}):
        call['malformed_envelope'] = True
        raise ValueError('missing completion message')
    if message.get('refusal'):
        raise _ContentRejection('provider withheld completion')
    if message.get('tool_calls'):
        raise ValueError('refusal or unexpected tool call')
    content = message.get('content')
    if not isinstance(content, str):
        call['malformed_envelope'] = True
        raise ValueError('non-text completion')
    call['content_sha256'] = digest(content)
    # Preserve the exact final response, never provider hidden-reasoning fields.
    call['raw_content'] = content
    try:
        value = parse_response(content, role, context)
    except ResponseContractError as exc:
        # Keep the existing contract and immutable raw content. No repair or
        # additional retries. A complete JSON object can still fail validation.
        call.update(status='contract_failure', contract_error=exc.reason)
        call['attempt_binding_sha256'] = attempt_binding(call, run_id)
        raise
    call['canonical_response_sha256'] = digest(canonical_json(value))
    call['response_binding_sha256'] = response_binding(call, run_id)
    call['status'] = 'success'
    call['attempt_binding_sha256'] = attempt_binding(call, run_id)
    return value


def _adjudicate(settings, context, coverage, client, receipt):
    """One blind adjudication with its single bounded contract retry.

    Fresh original inputs only: never the primary's verdict, never sliced IDs, never the
    rejected output fed back.
    """
    # A resumed review is itself a recovery attempt. Never silently grant a
    # second contract retry in the same resume operation.
    limit = 1 if 'resumption' in receipt else 2
    for attempt in range(limit):
        payload = request_payload('adjudicator', settings, context, coverage, retry=bool(attempt))
        calls = receipt['calls']
        before = len(calls)
        previous = calls[-1].get('diagnostic') if attempt else None
        try:
            return call_model('adjudicator', settings, context, payload, client, calls,
                              receipt['run_id'], final_attempt=attempt + 1 == limit)
        except ResponseContractError:
            if attempt + 1 == limit:
                raise
        finally:
            if previous:
                previous['retry'] = ('contract_retry_blocked' if len(calls) == before else
                                     'contract_retry_' + calls[-1]['status'])


def _try_adjudicate(settings, context, coverage, client, receipt, canonical_id):
    """Run the adjudication, or return why it must be deferred instead of failing.

    The primary judgment is already valid and bound, so an adjudication that cannot run
    now keeps it rather than discarding it and paying for the primary again later.
    """
    before = len(receipt['calls'])
    try:
        return _adjudicate(settings, context, coverage, client, receipt), None
    except CostCeilingExceeded as exc:
        receipt['budget_stop'] = str(exc)
        # A ceiling reached before any adjudication request costs nothing and is not a
        # failure. Reached at the retry, after a billed attempt, it is technical and
        # counts against the bounded retry budget like any other failed adjudication.
        return None, ('budget' if len(receipt['calls']) == before else 'technical', str(exc))
    except HttpRequestError:
        return None, ('technical', 'adjudicator_transport_failure')
    except Exception as exc:  # noqa: BLE001 - never a scientific verdict; bounded by the retry budget.
        receipt['error_type'] = type(exc).__name__
        LOGGER.warning('Adjudication deferred after a protocol failure: %s', json.dumps({
            'canonical_id': canonical_id, 'error_type': type(exc).__name__,
            'call_count': len(receipt['calls'])}))
        return None, ('technical', 'adjudicator_protocol_failure')


def _decided(record, base, receipt, context, primary, adjudicator, matches):
    """The completed assessment: a pass needs both blind judgments and a clean scan."""
    passed = adjudicator is not None and agreement(primary, adjudicator) and not matches
    receipt.update(outcome='success', provenance_status='pass')
    plan = receipt.get('adjudication')
    if plan is not None:
        plan.update(status='completed' if adjudicator is not None else 'not_required',
                    disagreement=disagreement(primary, adjudicator) if adjudicator is not None else None)
    ids = set(primary['evidence_ids']) | (set(adjudicator['evidence_ids']) if adjudicator else set())
    blocks = [b for b in context.blocks if b.evidence_id in ids]
    base['evidence'] = [QualityEvidence(
        dimension='contribution_clarity', signal_type='positive' if passed else 'concern',
        paraphrase='Canonical source cited in the scientific promotion review.',
        explanation='Source integrity verified; scientific judgments are recorded separately.',
        section=b.spans[0].section, page=b.pages[0] if b.pages else None,
        excerpt=b.text, evidence_ids=[b.evidence_id], context_id=context.context_id,
        pages=b.pages, source_blocks=[source_block(b)]) for b in blocks]
    base['quality_status'] = 'pass' if passed else 'uncertain'
    base['concerns'] = (adjudicator['blocking_reasons'] if adjudicator else []) + injection_concern(matches)
    return replace(record, **base, confidence='high' if passed else 'low',
                   concise_summary=primary['quality_rationale'],
                   quality_rationale=primary['quality_rationale'],
                   quality_uncertainty=primary['limitations'])


DEFERRED_REASON = ('The first scientific assessment is complete; the independent second '
                   'assessment is pending, so no promotion decision exists yet.')


def _deferred(record, base, receipt, coverage, why):
    kind, reason = why
    receipt['outcome'] = DEFERRED_OUTCOME
    # The coverage is kept as the exact JSON text the primary request carried, so a
    # resumption can rebuild that request and verify it against the bound request hash.
    receipt['adjudication'].update(status='deferred', deferred_kind=kind, deferred_reason=reason,
                                   disagreement=None,
                                   request_coverage_json=json.dumps(coverage, ensure_ascii=False))
    base.update(quality_status='uncertain', evidence=[], positive_signals=[], concerns=[])
    return replace(record, **base, confidence='low', quality_rationale=DEFERRED_REASON,
                   concise_summary=DEFERRED_REASON,
                   quality_uncertainty='No promotion without an independent second assessment.')


def assess_promotion(candidate, selected, seed, mode, http=None):
    receipt = {'outcome': 'not_assessed', 'calls': [], 'run_id': uuid.uuid4().hex,
               'receipt_version': RECEIPT_VERSION,
               'retry_policy': RETRY_POLICY,
               'total_request_limit': 3, 'attempt_limit_per_role': {'primary': 1, 'adjudicator': 2}}
    base = dict(assessment_version=ASSESSMENT_VERSION, quality_gate_version=GATE_VERSION,
                quality_status='uncertain', overall_quality_score=None, recommendation='unknown',
                applied_score_cap=None, applied_score_cap_reason=None, dimension_scores={},
                evidence=[], positive_signals=[], concerns=[],
                assessed_at=datetime.now(UTC).isoformat(), execution=receipt)
    def pending(outcome, reason):
        receipt['outcome'] = outcome
        base.update(quality_status='uncertain', evidence=[], positive_signals=[])
        return replace(seed, **base, quality_rationale=reason, concise_summary=reason,
                       quality_uncertainty='No promotion; review candidates may remain pending indefinitely.')
    if mode in {'off', 'deterministic'}:
        return pending('not_assessed', 'Independent scientific assessments have not been performed.')
    try:
        try:
            settings = settings_from_env()
        except ValueError:
            budget = active_run_budget.get()
            if budget is not None:
                budget._stop("provider_configuration_error")
            raise
        if settings is None:
            return pending('not_assessed', 'Independent scientific model configuration is unavailable.')
        primary_settings, adjudicator_settings = settings
        receipt.update(primary_model=primary_settings.model, adjudicator_model=adjudicator_settings.model,
                       primary_provider=primary_settings.provider,
                       adjudicator_provider=adjudicator_settings.provider,
                       model_pair=model_pair_provenance(primary_settings.model, adjudicator_settings.model),
                       independence_contract=INDEPENDENCE_CONTRACT,
                       generation={'temperature': 0, 'max_output_tokens': MAX_OUTPUT_TOKENS,
                                   'hidden_reasoning': 'not_retained', 'max_request_bytes': MAX_INPUT_BYTES})
        if 'google' in (primary_settings.provider, adjudicator_settings.provider):
            receipt['generation']['google_reasoning_effort'] = GOOGLE_REASONING_EFFORT
        if selected.scope not in {'full_text', 'partial_full_text'}:
            return pending('manuscript_unavailable', 'Manuscript unavailable; no scientific decision.')
        identity = selected.coverage.get('manuscript_identity', {})
        if (identity.get('verified') is not True or identity.get('source_content_hash') != selected.content_hash
                or identity.get('source_url') != seed.full_text_url or not seed.full_text_url):
            return pending('integrity_failure', 'Manuscript identity or acquisition provenance is unverified.')
        coverage_failures = validate_assessment_coverage(selected)
        base['coverage'] = selected.coverage
        if coverage_failures:
            receipt['coverage_gate'] = {'version': 'coverage-v2', 'status': 'failed',
                                        'reasons': coverage_failures}
            result = pending('text_coverage_failure',
                             'Scientific manuscript coverage is incomplete; no scientific decision or model call.')
            return replace(result, quality_status='not_assessed')
        receipt['coverage_gate'] = {'version': 'coverage-v2', 'status': 'pass', 'reasons': []}
        context = build_evidence_context(seed.canonical_id, selected)
        validate_context(context, selected)
        if context.source_hash != seed.source_content_hash:
            return pending('integrity_failure', 'Assessment and manuscript hashes differ.')
        receipt.update(context=json.loads(json.dumps(asdict(context))), manuscript_identity=identity)
        scanned = GATE_VERSION in INJECTION_SCAN_GATE_VERSIONS
        matches = reviewer_directed_text(context.text) if scanned else []
        if scanned:
            receipt['injection_scan'] = {'version': INJECTION_SCAN_VERSION, 'matches': matches}
        base['coverage'] = {**selected.coverage, **context.metadata()}
        base['assessor_type'] = 'llm' if mode == 'llm' else 'hybrid'
        base['assessor_model'] = primary_settings.model
        client = http or HttpClient(timeout_seconds=180, retries=1)
        if type(getattr(client, 'retries', None)) is int and client.retries != 1:
            raise ValueError('promotion client cannot retry calls')
        conditional = GATE_VERSION in CONDITIONAL_GATE_VERSIONS
        budget = active_run_budget.get()
        if not conditional and budget is not None and adjudicator_settings.provider == 'openrouter':
            # Unconditional gates always pay for the adjudication, so it must fit
            # before the primary is requested.
            preview = request_payload('adjudicator', adjudicator_settings, context, selected.coverage)
            budget.check_openrouter_request([], preview)
        # Under the conditional gate the primary has its own cost commitment, and
        # whether the paid adjudication fits is decided at its own dispatch, after the
        # primary has decided whether one is needed; a pass that cannot be adjudicated
        # yet is deferred, not lost.
        primary_payload = request_payload('primary', primary_settings, context, selected.coverage)
        primary = call_model('primary', primary_settings, context, primary_payload, client,
                             receipt['calls'], receipt['run_id'])
        receipt['primary'] = primary
        adjudicator = None
        if conditional:
            sample = audit_sample(seed.canonical_id, context.source_hash)
            plan_mode = adjudication_mode(primary, matches, sample)
            receipt['adjudication'] = {'policy': ADJUDICATION_POLICY, 'mode': plan_mode, 'audit_sample': sample}
            if plan_mode != 'not_required':
                adjudicator, why = _try_adjudicate(adjudicator_settings, context, selected.coverage, client,
                                                   receipt, seed.canonical_id)
                if adjudicator is None:
                    return _deferred(seed, base, receipt, selected.coverage, why)
        else:
            adjudicator = _adjudicate(adjudicator_settings, context, selected.coverage, client, receipt)
        if adjudicator is not None:
            receipt['adjudicator'] = adjudicator
        validate_context(context, selected)
        # Both models read the same extracted text, so the scan, not the models, decides
        # whether reviewer-directed instructions block promotion.
        return _decided(seed, base, receipt, context, primary, adjudicator, matches)
    except CostCeilingExceeded as exc:
        receipt["budget_stop"] = str(exc)
        return pending('not_assessed', 'Daily spending allowance unavailable before the next request.')
    except HttpRequestError:
        return pending('transport_failure', 'A scientific model call failed; technical review pending.')
    except Exception as exc:
        # No output repair, scientific negative verdict or exposure of provider response/key.
        receipt['error_type'] = type(exc).__name__
        LOGGER.warning('Promotion protocol failure: %s', json.dumps({
            'canonical_id': seed.canonical_id, 'error_type': type(exc).__name__,
            'call_count': len(receipt['calls'])}))
        return pending('protocol_failure', 'Scientific response or integrity validation failed; technical review pending.')


def resume_adjudication(deferred, http=None):
    """Complete a deferred adjudication from the stored, revalidated primary judgment.

    No manuscript is fetched and no primary is requested again. The adjudicator reads the
    stored manuscript context alone, exactly as it would have in the original run, and
    the assessment keeps its original run id, so its primary bindings still verify.
    Earlier failed adjudication attempts move to ``deferred_attempts``: they were billed
    and counted by the run that made them, and the completed receipt keeps the ordinary
    call sequence of one primary and at most two adjudication attempts.
    """
    validate_deferred_receipt(deferred)
    settings = settings_from_env()
    if settings is None:
        return None
    primary_settings, adjudicator_settings = settings
    receipt = copy.deepcopy(deferred.execution)
    if (receipt['primary_model'], receipt['adjudicator_model']) != (primary_settings.model, adjudicator_settings.model):
        raise ValueError('pinned scientific models changed since the primary judgment')
    plan = receipt['adjudication']
    coverage = json.loads(plan.pop('request_coverage_json'))
    context = context_from_dict(receipt['context'])
    validate_context(context)
    # The coverage the adjudicator will read must be exactly what the primary read: the
    # rebuilt primary request has to reproduce the request hash bound into the receipt.
    rebuilt = request_payload('primary', primary_settings, context, coverage)
    if primary_settings.provider == 'google':
        generation = receipt['generation']
        if generation.get('hidden_reasoning') == 'disabled' and 'google_reasoning_effort' not in generation:
            # Hash verification only. Never dispatch a legacy request or change its receipt.
            rebuilt['reasoning_effort'] = 'none'
        elif (generation.get('google_reasoning_effort') != GOOGLE_REASONING_EFFORT
              or generation.get('hidden_reasoning') != 'not_retained'):
            raise ValueError('inconsistent deferred Google generation settings')
    if digest(json.dumps(rebuilt, ensure_ascii=False, sort_keys=True)) != receipt['calls'][0]['request_sha256']:
        raise ValueError('deferred request coverage differs from the primary request')
    previous = {'deferred_at': deferred.assessed_at, 'kind': plan.pop('deferred_kind'),
                'reason': plan.pop('deferred_reason'), 'calls': receipt['calls'][1:]}
    if adjudicator_settings.provider == 'google':
        # With the reversed role order Google is making a new judgment. Keep
        # any earlier generation declaration with its archived attempts.
        previous['generation'] = receipt['generation']
        receipt['generation'] = dict(receipt['generation'], hidden_reasoning='not_retained',
                                     google_reasoning_effort=GOOGLE_REASONING_EFFORT)
    for key in ('budget_stop', 'error_type'):
        if key in receipt:
            previous[key] = receipt.pop(key)
    receipt['calls'] = receipt['calls'][:1]
    receipt.setdefault('deferred_attempts', []).append(previous)
    receipt['resumption'] = {'resumed_at': datetime.now(UTC).isoformat(),
                             'prior_calls': 1, 'resumptions': len(receipt['deferred_attempts'])}
    receipt['outcome'] = 'not_assessed'
    matches = receipt['injection_scan']['matches']
    base = {'assessed_at': datetime.now(UTC).isoformat(), 'execution': receipt}
    client = http or HttpClient(timeout_seconds=180, retries=1)
    if type(getattr(client, 'retries', None)) is int and client.retries != 1:
        raise ValueError('promotion client cannot retry calls')
    adjudicator, why = _try_adjudicate(adjudicator_settings, context, coverage, client, receipt,
                                       deferred.canonical_id)
    if adjudicator is None:
        return _deferred(deferred, base, receipt, coverage, why)
    receipt['adjudicator'] = adjudicator
    try:
        return _decided(deferred, base, receipt, context, receipt['primary'], adjudicator, matches)
    except Exception as exc:  # noqa: BLE001 - keep the billed calls; never a scientific verdict.
        LOGGER.warning('Resumed adjudication failed validation: %s', json.dumps({
            'canonical_id': deferred.canonical_id, 'error_type': type(exc).__name__}))
        receipt.update(outcome='protocol_failure', error_type=type(exc).__name__)
        receipt.pop('adjudicator', None)
        receipt['adjudication'].update(status='failed', disagreement=None)
        text = 'Scientific response or integrity validation failed; technical review pending.'
        base.update(quality_status='uncertain', evidence=[], positive_signals=[], concerns=[])
        return replace(deferred, **base, confidence='low', quality_rationale=text, concise_summary=text,
                       quality_uncertainty='No promotion without a validated independent second assessment.')
