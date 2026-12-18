"""Provider failures. Only local labels and numeric measurements leave the parser."""
from collections import Counter
from dataclasses import dataclass, field
import hashlib
from http.client import HTTPException
import json
import re
from urllib.error import HTTPError

from paper_scout.promotion_protocol import MODEL_PROVIDERS, PROVIDERS


def error_body(exc, provider):
    """Read once, from the pinned completion endpoint only. Never log the body."""
    error = exc.__cause__
    if (not isinstance(error, HTTPError) or error.code != exc.status_code
            or error.geturl() != PROVIDERS[provider]['base_url'] + '/chat/completions'):
        return {}
    try:
        with error:
            raw = error.read(65537)
        data = json.loads(raw) if len(raw) <= 65536 else None
    except (OSError, ValueError, RecursionError, HTTPException, AttributeError):
        return {}
    if isinstance(data, list) and len(data) == 1:  # Google compatibility API
        data = data[0] if provider == 'google' else None
    return data if isinstance(data, dict) and isinstance(data.get('error'), dict) else {}


def _argument_hint(message):
    """Match fixed concepts, never copy a provider message or a field value."""
    if not isinstance(message, str):
        return None
    text = message[:4096].strip().lower()
    if text.rstrip('.') == 'request contains an invalid argument':
        return 'GENERIC_INVALID_ARGUMENT'
    rejected = re.search(
                 r'\b(?:thinking(?:[ _]?(?:level|budget|mode))?|reasoning[_ ]?effort)'
                 r'(?:[ _:=]+(?:minimal|none|zero|0|off|low|medium|high|thinking_level_minimal))? '
                 r'(?:is )?(?:unsupported|not supported|not allowed|cannot be disabled|'
                 r'must be (?:greater|positive)|mandatory|required|always enabled)\b|'
                 r'\bonly (?:supports?|works? in) thinking mode\b|'
                 r'\bunsupported thinking (?:level|budget)\b', text)
    if rejected:
        clause = rejected.group()
        if 'minimal' in clause or re.match(r'\s*[:=]\s*thinking_level_minimal\b', text[rejected.end():]):
            return 'UNSUPPORTED_MINIMAL_THINKING'
        if re.search(r'\b(?:0|zero|none|off|disabled?)\b', clause):
            return 'THINKING_REQUIRED'
        return 'UNSUPPORTED_THINKING_PARAMETER'
    for pattern, hint in (
        (r'(?:api[ _-]?key|credential|authentication)', 'CREDENTIAL'),
        (r'location|country|region', 'LOCATION'),
        (r'billing|paid tier|free tier|payment', 'BILLING'),
        (r'schema|response[_ ]?format|response[_ ]?mime', 'RESPONSE_FORMAT'),
        (r'context (?:window|length)|input token|prompt token', 'INPUT_TOKENS'),
        (r'output token|max[_ ]?tokens', 'OUTPUT_TOKENS'),
        (r'system[_ ]?(?:instruction|message|prompt)', 'SYSTEM_INSTRUCTION'),
        (r'safety|moderation|blocked content', 'CONTENT_POLICY'),
        (r'temperature|top[_ ]?[kp]\b', 'SAMPLING_PARAMETER'),
        (r'thinking|reasoning[_ ]?effort', 'THINKING_CONFIGURATION'),
        (r'\bmodel\b', 'MODEL'),
    ):
        if re.search(pattern, text):
            return hint
    return None


def safe_reason(detail):
    """Expose known status codes or fixed diagnostic labels only."""
    if not isinstance(detail, dict):
        return 'no_error_detail'
    entries = detail.get('details')
    entries = entries if isinstance(entries, list) else []
    reasons = [item.get('reason') for item in entries if isinstance(item, dict)]
    for value in [*reasons, detail.get('status')]:
        if value in ('API_KEY_INVALID', 'API_KEY_EXPIRED', 'SERVICE_DISABLED', 'API_KEY_SERVICE_BLOCKED',
                     'BILLING_DISABLED', 'QUOTA_EXCEEDED', 'RATE_LIMIT_EXCEEDED', 'RESOURCE_EXHAUSTED',
                     'INVALID_ARGUMENT', 'FAILED_PRECONDITION', 'PERMISSION_DENIED', 'UNAUTHENTICATED',
                     'NOT_FOUND', 'UNAVAILABLE', 'INTERNAL', 'DEADLINE_EXCEEDED'):
            if value != 'INVALID_ARGUMENT':
                return value
            return _argument_hint(detail.get('message')) or value
    return _argument_hint(detail.get('message')) or 'unrecognized'


def _category(detail):
    if not isinstance(detail, dict):
        return None
    # ErrorInfo and BadRequest details are often more specific than INVALID_ARGUMENT.
    entries = detail.get('details')
    entries = [v for v in entries if isinstance(v, dict)] if isinstance(entries, list) else []
    codes = {s.upper() for s in (detail.get('status'), detail.get('code'),
                                  *(v.get('reason') for v in entries)) if isinstance(s, str)}
    message = detail.get('message')
    msg = message.lower()[:4096] if isinstance(message, str) else ''
    if (codes & {'API_KEY_INVALID', 'API_KEY_EXPIRED', 'UNAUTHENTICATED', 'INVALID_API_KEY'}
            or re.search(r'api key (?:not valid|expired|is invalid)|invalid api key|invalid credential', msg)):
        return 'invalid_credentials'
    if (codes & {'BILLING_DISABLED', 'BILLING_NOT_ACTIVE', 'INSUFFICIENT_CREDITS'}
            or re.search('insufficient credits|billing (?:is )?(?:disabled|required)', msg)):
        return 'billing'
    if codes & {'RESOURCE_EXHAUSTED', 'QUOTA_EXCEEDED', 'RATE_LIMIT_EXCEEDED'} or 'quota exceeded' in msg:
        return 'quota'
    if codes & {'PERMISSION_DENIED', 'SERVICE_DISABLED', 'API_KEY_SERVICE_BLOCKED'} or 'user location is not supported' in msg:
        return 'access_denied'
    if (codes & {'CONTEXT_LENGTH_EXCEEDED', 'INPUT_TOO_LONG'}
            or re.search(r'input token count.{0,50}exceed|maximum context length|context (?:window|length) exceeded|'
                         r'prompt (?:is )?too long|request (?:entity|payload) (?:size )?(?:too large|exceed)', msg)):
        return 'context_limit'
    if codes & {'CONTENT_FILTER', 'CONTENT_POLICY_VIOLATION', 'SAFETY'} or 'blocked for safety' in msg or msg.startswith(
            ('request blocked: prompt injection', 'request blocked: content filter')):
        return 'content_rejected'
    if _argument_hint(message) in ('THINKING_REQUIRED', 'UNSUPPORTED_MINIMAL_THINKING',
                                    'UNSUPPORTED_THINKING_PARAMETER'):
        return 'unsupported_parameter'
    if re.search(r'\bmodels?\b.{0,150}(?:not found|does not exist|not supported|decommissioned)', msg):
        return 'model_unavailable'
    fields = [v.get('field') for entry in entries if isinstance(entry.get('fieldViolations'), list)
              for v in entry['fieldViolations'] if isinstance(v, dict)]
    if (any(isinstance(f, str) and f.startswith(('response_format', 'generation_config.response_schema',
                                               'generationConfig.responseSchema')) for f in fields)
            or re.search(r'invalid (?:json )?schema|(?:response_format|response_schema|json_schema).{0,80}(?:invalid|not supported)', msg)):
        return 'invalid_schema'
    if (codes & {'UNSUPPORTED_PARAMETER', 'UNKNOWN_PARAMETER'}
            or re.search(r'unknown name "|unsupported (?:parameter|argument)|unrecognized request argument|'
                         r'(?:reasoning_effort|temperature|max_tokens).{0,60}(?:not supported|unsupported)', msg)):
        return 'unsupported_parameter'
    if 'invalid json payload' in msg or 'malformed json' in msg:
        return 'malformed_request'
    if codes & {'UNAVAILABLE', 'INTERNAL', 'DEADLINE_EXCEEDED'}:
        return 'temporary_outage'
    return None


def _router_category(detail):
    metadata = detail.get('metadata')
    if not isinstance(metadata, dict):
        return None
    if metadata.get('limit_source') in ('openrouter_guardrail_budget', 'openrouter_workspace_budget',
                                        'openrouter_key_limit'):
        return 'billing'
    if isinstance(metadata.get('reasons'), list) and isinstance(metadata.get('flagged_input'), str):
        return 'content_rejected'
    raw = metadata.get('raw')
    if isinstance(raw, str) and len(raw) <= 65536:
        try:
            raw = json.loads(raw)
        except (ValueError, RecursionError):
            return None
    return _category(raw.get('error')) if isinstance(raw, dict) else None


def classify(status, detail, provider):
    if status in (401, 402, 429):
        return {401: 'invalid_credentials', 402: 'billing', 429: 'rate_limited'}[status]
    if status is None or status == 408 or status >= 500:
        return 'temporary_outage'
    if status == 404:
        return 'model_unavailable'
    category = _category(detail)
    if provider == 'openrouter' and isinstance(detail, dict):
        upstream = _router_category(detail)
        if upstream == 'billing' or not category:
            category = upstream
    if status == 403:
        return category if category in {'quota', 'billing', 'invalid_credentials', 'content_rejected'} else 'access_denied'
    if category:
        return category
    if status == 413:
        return 'context_limit'
    return 'ambiguous_request' if status in (400, 422, 200) else 'configuration'


@dataclass
class ProviderHealth:
    """Per-walk breaker. Independent successes on the other provider cannot reset it."""
    streak: dict = field(default_factory=dict)
    counts: Counter = field(default_factory=Counter)
    examples: list = field(default_factory=list)

    def observe(self, call, context, payload, category, retry, *, final_attempt=True):
        provider = call['provider']
        if call['status'] == 'success':
            self.streak.pop(provider, None)
        if not category and not retry:
            return None
        category = category or 'connection_recovered'
        identifier = context.canonical_id
        if not re.fullmatch(r'arxiv:[0-9]{4}\.[0-9]{4,5}', identifier):
            identifier = 'paper-' + hashlib.sha256(identifier.encode()).hexdigest()[:16]
        event = dict(provider=provider, model=call['model'] if call['model'] in MODEL_PROVIDERS else 'unknown',
                     manuscript=identifier, http_status=call.get('http_status', '2xx'), category=category,
                     provider_code=call.get('provider_code'), reason=call.get('provider_reason'),
                     retry_after_seconds=call.get('retry_after_seconds'),
                     request_bytes=len(json.dumps(payload).encode()),
                     estimated_input_tokens=(len(json.dumps(payload, ensure_ascii=False)) + 3) // 4,
                     retry=retry or 'not_replayed', attempt=call['attempt'])
        call['diagnostic'] = event
        self.counts[category] += 1
        if len(self.examples) < 8:
            self.examples.append(event)
        else:
            self.examples[-1] = event  # retain the terminal event, too
        # A first adjudicator contract failure may still be repaired by its
        # existing blind retry. Never open the circuit between those two calls.
        if (category in {'ambiguous_request', 'invalid_response'}
                or category == 'contract_failure' and final_attempt):
            sources = self.streak.setdefault(provider, set())
            sources.add(context.source_hash)
            if len(sources) >= 3:
                return 'provider_circuit_open'
        elif category in {'rate_limited', 'quota'}:
            return 'provider_rate_limited'
        elif category == 'temporary_outage':
            return 'scientific_provider_unavailable'
        elif category == 'no_endpoints':
            if call['attempt'] == 1:
                return 'provider_route_unavailable'
        elif category not in {'context_limit', 'content_rejected', 'connection_recovered', 'connection_blocked', 'contract_failure'}:
            return 'provider_configuration_error'
        return None

    def summary(self):
        return {'counts': dict(self.counts), 'examples': self.examples}
