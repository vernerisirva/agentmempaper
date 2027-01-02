"""Disabled offline classification of synthetic Gemini HTTP outcomes.

A label is never a credit. No ledger, transport, configuration, customer data,
credential, recovery hook or clock. Only independent synthetic ordinal slots.
"""
from dataclasses import dataclass

ENABLED = False
DIRECT = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODEL = "gemini-3.8-flash"


@dataclass(frozen=True)
class Evidence:
    slot: int
    maximum_nano: int
    outcome: str = "interrupted"
    status: int | None = None
    endpoint: str = ""
    model: str = ""
    tier: str = ""
    project_verified: bool = False
    terms_effective: bool = False
    tier_verified: bool = False
    origin_authenticated: bool = False
    one_unary_send: bool = False
    final_response: bool = False
    exact_reservation: bool = False
    no_other_charges: bool = False
    no_conflict: bool = False
    prospective: bool = False
    current_owner: bool = False
    final_charge_nano: int | None = None


def _classify(e):
    if e.outcome in ("transport", "timeout", "missing_response", "interrupted"):
        return "hold_" + e.outcome
    if e.outcome != "http" or type(e.status) is not int or not 400 <= e.status <= 599:
        return "outside_http_rule"
    if (e.endpoint != DIRECT or e.model != MODEL or e.tier not in ("standard", "flex")
            or any(v is not True for v in (e.project_verified, e.terms_effective, e.tier_verified,
                                           e.origin_authenticated, e.one_unary_send, e.final_response,
                                           e.exact_reservation, e.no_other_charges, e.no_conflict,
                                           e.prospective, e.current_owner))):
        return "hold_unverified"
    if e.final_charge_nano is None:
        return "policy_candidate_awaiting_billing"
    if type(e.final_charge_nano) is not int or e.final_charge_nano != 0:
        return "hold_conflict"
    return "matched_zero_shadow"


def evaluate(bundle, *, enabled=ENABLED):
    """Classify a complete synthetic snapshot from scratch. Never accumulate refunds."""
    if enabled is not True:
        return None
    if type(bundle) is not tuple or len(bundle) > 10000:
        raise ValueError("invalid input")
    seen = set()
    counts = {}
    exposure = candidate = 0
    for e in bundle:
        if (type(e) is not Evidence or type(e.slot) is not int or e.slot < 1 or e.slot in seen
                or type(e.maximum_nano) is not int or not 0 < e.maximum_nano <= 10_000_000_000
                or any(type(v) is not str for v in (e.outcome, e.endpoint, e.model, e.tier))):
            raise ValueError("inconsistent evidence")
        seen.add(e.slot)
        label = _classify(e)
        counts[label] = counts.get(label, 0) + 1
        exposure += e.maximum_nano
        if label == "matched_zero_shadow":
            candidate += e.maximum_nano
    return dict(counts=counts, retained_nano=exposure, matched_subset_nano=candidate)
