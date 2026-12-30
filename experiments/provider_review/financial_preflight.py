"""Offline Wafer financial amendment calculator; never sends or authorizes a request.

The original frozen bytes and SHA-256 must come from the pilot owner. Public endpoint
tariffs are a forecast, not an enforceable cap. Use the actual frozen max_price for
the reservation: a tariff can change inside the accepted wire ceiling.
"""
from decimal import Decimal
from hashlib import sha256
import json

MILLION = Decimal(1_000_000)
PILOT_CAP = Decimal("9.50")
# OpenRouter endpoint catalogue, UTC December 30, 2026; no cache savings assumed.
WAFER = {
    "wafer/mxfp4": (Decimal("0.77"), Decimal("4.30")),
    "wafer/us": (Decimal("0.90"), Decimal("2.60")),
}


def compare(wire: bytes, frozen_sha: str):
    """Report maximum forecast at these tariffs and the unchanged wire ceiling.

    A route-family lock can reach either endpoint; never combine the cheapest
    input with the cheapest output from a different endpoint.
    """
    if sha256(wire).hexdigest() != frozen_sha:
        raise ValueError("frozen request mismatch")
    payload = json.loads(wire)
    if (set(payload) != {"model","temperature","max_tokens","messages","response_format","reasoning","provider"}
            or payload.get("reasoning") != {"enabled":False,"exclude":True}
            or not isinstance(payload.get("messages"),list) or len(payload["messages"]) != 2
            or any(not isinstance(m,dict) or set(m) != {"role","content"}
                   or not isinstance(m["content"],str) for m in payload["messages"])):
        raise ValueError("not a bounded text-only scientific request")
    route = payload["provider"]
    order, only = route.get("order"), route.get("only")
    selected = only or order
    if (payload.get("model") != "deepseek/deepseek-v4-pro-0813"
            or route.get("allow_fallbacks") is not False
            or route.get("require_parameters") is not True
            or not isinstance(selected, list) or not selected
            or any(t not in {"wafer", *WAFER} for t in selected)
            or (order is not None and (not isinstance(order,list) or any(t not in {"wafer",*WAFER} for t in order)))):
        raise ValueError("not a frozen Wafer-only request")
    cap = route["max_price"]
    if cap.get("request") != 0:
        raise ValueError("unbounded fixed charge")
    p, c = Decimal(str(cap["prompt"])), Decimal(str(cap["completion"]))
    if not all(v.is_finite() and v >= 0 for v in (p,c)):
        raise ValueError("invalid wire cap")
    output = payload.get("max_tokens")
    if type(output) is not int or not 1 <= output <= 4096:
        raise ValueError("unbounded output")
    prompt = max(len(wire), len(json.dumps(payload, ensure_ascii=True).encode("ascii"))) + 4096
    def cost(rate):
        return (prompt * rate[0] + output * rate[1]) / MILLION
    offered = {tag: cost(rate) for tag,rate in WAFER.items()
               if ("wafer" in selected or tag in selected) and rate[0] <= p and rate[1] <= c}
    return dict(catalogue_by_endpoint=offered, catalogue_max=max(offered.values(), default=None),
                unchanged_wire_max=cost((p,c)))


def within_cap(unchanged_wire_maxima, already_committed=Decimal(0)):
    """No forecast is accepted as a reservation; whole-pilot cap remains $9.50."""
    items = list(unchanged_wire_maxima)
    if not items or not all(isinstance(v, Decimal) and v.is_finite() and v >= 0
                            for v in [already_committed,*items]):
        raise ValueError("invalid commitment")
    return sum(items, already_committed) <= PILOT_CAP
