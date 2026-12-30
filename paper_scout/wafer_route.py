"""Disabled operational preference. No credentials, ledger or inference client here."""
from decimal import Decimal, InvalidOperation
import json
import re
from urllib.request import urlopen

from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.promotion_protocol import ADJUDICATOR_MODEL

# Exact reviewed prices in dollars per million tokens, including cache reads.
OFFERS = {
    "wafer/us": ("Wafer", "mxfp4", ("0.90", "2.60", "0.0873")),
    "digitalocean": ("DigitalOcean", "unknown", ("1.32", "3.96", "0.044")),
}
PARAMETERS = {"temperature", "reasoning", "max_tokens", "response_format", "structured_outputs"}
MILLION = Decimal(1_000_000)


def catalogue():
    """Fetch only public metadata for the pinned model. No response implies no route."""
    with urlopen(f"https://openrouter.ai/api/v1/models/{ADJUDICATOR_MODEL}/endpoints", timeout=10) as response:
        return json.load(response)["data"]["endpoints"]


def _eligible(offers, tag, prompt, output, caps):
    # A bare slug also selects its regional and tier variants. A regional
    # slug can itself match a tier. Refuse ambiguous prefixes.
    matches = [o for o in offers if o["tag"] == tag or o["tag"].startswith(tag + "/")]
    if len(matches) != 1 or matches[0]["tag"] != tag:
        return False
    offer = matches[0]
    host, quantization, rates = OFFERS[tag]
    prices = offer["pricing"]
    fields = ("prompt", "completion", "input_cache_read")
    return (offer["provider_name"] == host and offer["model_id"] == ADJUDICATOR_MODEL
            and type(offer["status"]) is int and offer["status"] == 0
            and offer["service_tier"] is None and offer["quantization"] == quantization
            and PARAMETERS <= set(offer["supported_parameters"])
            and offer["context_length"] >= prompt + output and offer["max_completion_tokens"] >= output
            and (offer["max_prompt_tokens"] is None or offer["max_prompt_tokens"] >= prompt)
            and all(Decimal(str(prices[k])) * MILLION == Decimal(rate) for k, rate in zip(fields, rates))
            and all(Decimal(str(v)) == 0 for k, v in prices.items() if k not in fields)
            and all(Decimal(r) <= Decimal(str(caps[k])) for r, k in zip(rates, fields[:2])))


def prefer(payload, probe):
    """Narrow a normal, first-attempt operational request before the ordinary wire checks."""
    route = payload["provider"]
    try:
        if (payload["model"] != ADJUDICATOR_MODEL or route["require_parameters"] is not True
                or route["sort"] != "price" or route["max_price"]["request"] != 0
                or payload["max_tokens"] != 4096):
            raise ValueError
        offers = probe()
        if not isinstance(offers, list):
            raise ValueError
        tags = [t for t in OFFERS if not any(t == s or t.startswith(s + "/") for s in route["ignore"])]
        while tags:
            selected = dict(order=tags, only=tags, allow_fallbacks=False, require_parameters=True,
                            max_price=route["max_price"])
            wire = payload | {"provider": selected}
            prompt = len(json.dumps(wire).encode()) + 4096
            checked = [t for t in tags if _eligible(offers, t, prompt, payload["max_tokens"], route["max_price"])]
            if checked == tags:
                return wire
            tags = checked
    except (OSError, ValueError, TypeError, KeyError, AttributeError, InvalidOperation):
        pass
    raise CostCeilingExceeded("preferred_route_unverified")


def verify(raw, payload, budget):
    """Require a coherent, metered response from an allowed family before accepting content.

    A matching charge establishes consistency with a tariff, not endpoint attestation.
    Any ambiguity leaves the existing daily reservation held and blocks further work.
    """
    try:
        data = json.loads(raw, parse_float=Decimal)
        tag, = [t for t in payload["provider"]["only"] if OFFERS[t][0] == data["provider"]]
        usage = data["usage"]
        n, m = usage["prompt_tokens"], usage["completion_tokens"]
        cached = usage["prompt_tokens_details"]["cached_tokens"]
        cost, reference = usage["cost"], data["id"]
        if (data["model"] != ADJUDICATOR_MODEL or data.get("error")
                or data.get("service_tier") not in (None, "default", "standard")
                or not re.fullmatch(r"[\w.:/-]{1,128}", reference) or reference in budget.preferred_ids
                or any(type(v) is not int for v in (n, m, cached, usage["total_tokens"]))
                or not 0 <= cached <= n <= len(json.dumps(payload).encode()) + 4096 or n == 0
                or not 0 < m <= payload["max_tokens"] or usage["total_tokens"] != n + m
                or type(cost) not in (int, Decimal) or cost <= 0):
            raise ValueError
        p, c, r = map(Decimal, OFFERS[tag][2])
        expected = ((n - cached)*p + m*c + cached*r) / MILLION
        if abs(cost - expected) <= Decimal("0.000000001") and cost <= Decimal(str(budget.openrouter_request_bound(payload))):
            budget.preferred_ids.add(reference)
            return
    except (KeyError, ValueError, TypeError, AttributeError, InvalidOperation):
        pass
    budget.stop_for_unknown_cost()
    raise ValueError("unverified preferred provider receipt")
