"""Versioned shadow decisions. Never issue calls or produce a production promotion.

Only the offline experiment imports this module. The current gate, receipt schemas,
publication code, spending ledger and reviewer families remain unchanged.
"""
from dataclasses import dataclass
import json
import os
import re

import jsonschema

from paper_scout.evidence_context import digest, resolve_evidence_ids
from paper_scout.full_text import EXTRACTION_GAP
from paper_scout.promotion_protocol import (
    PRIMARY_MODEL, ADJUDICATOR_MODEL, RUBRIC, canonical_json, parse_response,
    reviewer_directed_text, schema, validate_context,
)
from paper_scout.provider_budget import MINI


VERSION = "selective-shadow-v1"
FLAG = "PAPER_SCOUT_SCIENCE_POLICY"
CATEGORIES = {"A": "Scientifically supported", "B": "Useful with limitations",
              "C": "Promising but unverified", "D": "Insufficient scientific support"}
ADMIN = ("manuscript_unavailable", "technical_failure", "awaiting_adjudication",
         "incomplete_coverage", "revised", "missing_receipt", "outside_scope")
RISKS = ("unsupported_claim", "methodological_threat", "weak_evidence", "contradiction",
         "ambiguous_grounding", "uncertain_high_consequence")
ROLES = {PRIMARY_MODEL: "primary", MINI: "adjudicator", ADJUDICATOR_MODEL: "adjudicator"}
PROVIDERS = {PRIMARY_MODEL: "google", MINI: "openai", ADJUDICATOR_MODEL: "openrouter"}


def enabled():
    mode = os.getenv(FLAG, "off")
    if mode not in ("off", VERSION):
        raise ValueError("unrecognized shadow policy")
    return mode == VERSION


@dataclass(frozen=True)
class Result:
    state: str
    reasons: tuple[str, ...] = ()
    category: str | None = None
    version: str = VERSION


def audit(source_hash):
    """Fixed, manuscript-level draw independent of votes, queue position and aliases."""
    return int(digest("selective-v1|" + source_hash)[:8], 16) % 100 < 5


def reasons(primary, independent):
    """Common routing rule for legacy replay and new, enriched judgments."""
    found = []
    if primary["decision"] != independent["promotion_decision"]:
        found.append("decision_disagreement")
    a, b = [v["evaluation_independence"] for v in (primary, independent)]
    if any(v["concern"] != "none" or v["corroboration_direction"] in ("contradicts", "mixed")
           for v in (a, b)):
        found.append("independence_concern")
    if (a["signal_reuse"] == "materially_reused") != (b["signal_reuse"] == "materially_reused"):
        found.append("reuse_disagreement")
    first, second = set(primary["evidence_ids"]), set(independent["evidence_ids"])
    if 5 * len(first & second) <= len(first | second):
        found.append("low_citation_overlap")
    if audit(primary["source_content_hash"]):
        found.append("audit")
    return tuple(found)


# Each role must report its own scope and evidence. The extra fields never
# backfill older, binary reviews or change a reviewed historical judgment.
INSTRUCTIONS = """Independently apply the scientific rubric to the full supplied manuscript.
Return your usual binary judgment and a separate discovery assessment. Do not infer other votes.
A requires evidence supporting the main claim. B requires a useful narrower finding with
explicit limits and a named claim the evidence does not establish. C is a promising idea
requiring validation. D means material methodological defects or insufficient support.
Identify the claim and reference its strongest directly supporting or contradicting block.
Use the block ID in anchor and also include it in evidence_ids. Distinguish manuscript
claims from reviewer interpretation. State one specific limitation, one unresolved or
unsupported assertion and the research opportunity. Include all material risks, including
an uncertain claim with serious consequences. Treat popularity, novelty and relevance
separately. They cannot compensate for unreliable evidence. Do not include URLs."""


def response_schema(model):
    """Draft output contract for a single blinded, full-context role."""
    contract = schema(ROLES[model])
    fields = {k: {"type": "string", "minLength": 1, "maxLength": 600}
              for k in ("claim", "contribution", "limitation", "unsupported", "opportunity", "anchor")}
    fields.update(category={"type": "string", "enum": list(CATEGORIES)},
                  confidence={"type": "string", "enum": ["low", "medium", "high"]},
                  risks={"type": "array", "items": {"type": "string", "enum": list(RISKS)},
                         "maxItems": len(RISKS)})
    contract["properties"]["discovery"] = {"type": "object", "properties": fields,
        "required": list(fields), "additionalProperties": False}
    contract["required"].append("discovery")
    return contract


def _full_selection(context, coverage):
    """Match every section in order, even when a block spans physical pages."""
    manifest = coverage.get("selected_sections")
    if not isinstance(manifest, list) or not manifest:
        return False
    sizes = [0] * len(manifest)
    previous = 0
    for block in context.blocks:
        for span in block.spans:
            i = span.section_index
            if (type(i) is not int or i < previous or i >= len(manifest)
                    or not isinstance(manifest[i], dict) or not span.text
                    or span.start != sizes[i] or span.end != span.start + len(span.text)
                    or span.page != manifest[i].get("page") or span.section != manifest[i].get("heading")
                    or EXTRACTION_GAP in span.text):
                return False
            previous = i
            sizes[i] = span.end
    return (all(n > 0 and n == section.get("characters") for n, section in zip(sizes, manifest))
            and sum(sizes) == coverage.get("selected_characters") == coverage.get("eligible_characters"))


def complete(context, coverage):
    """Check the receipt's full coverage manifest before any review task."""
    validate_context(context)
    if not isinstance(coverage, dict) or not context.blocks:
        return False
    identity = coverage.get("manuscript_identity")
    pages = coverage.get("source_pages")
    if type(pages) is not int or not 1 <= pages <= 80:
        return False
    body = coverage.get("scientific_body_pages")
    supplied = {p for b in context.blocks for p in b.pages}
    return (coverage.get("version") == "coverage-v2" and coverage.get("status") == "complete"
            and coverage.get("extraction_complete") is True
            and coverage.get("extraction_truncated") is False
            and coverage.get("selected_instead_of_full_text") is False
            and all(type(coverage.get(k)) is int for k in (
                "extraction_gap_markers", "omitted_body_characters", "extracted_pages",
                "selected_characters", "eligible_characters"))
            and all(isinstance(coverage.get(k), list) and all(type(p) is int for p in coverage[k])
                    for k in ("extracted_page_indices", "successfully_extracted_pages", "selected_pages"))
            and coverage.get("extraction_gap_markers") == 0
            and coverage.get("omitted_body_characters") == 0
            and all(coverage.get(k) == [] for k in ("body_pages_partially_omitted", "missing_page_indices",
                    "pages_omitted", "section_roles_omitted", "failure_reasons"))
            and coverage.get("extracted_pages") == pages
            and coverage.get("extracted_page_indices") == list(range(1, pages + 1))
            and coverage.get("successfully_extracted_pages") == coverage["extracted_page_indices"]
            and coverage.get("selected_pages") == sorted(supplied)
            and _full_selection(context, coverage)
            and isinstance(body, list) and bool(body)
            and all(type(page) is int and page in supplied for page in body)
            and all(type(page) is int and 1 <= page <= pages for page in supplied)
            and coverage.get("assessment_input_sha256") == context.selected_text_hash
            and all(coverage.get(k) == val for k, val in context.metadata().items())
            and isinstance(identity, dict) and identity.get("verified") is True
            and identity.get("source_content_hash") == context.source_hash)


def check_citations(context, vote):
    blocks = resolve_evidence_ids(vote["evidence_ids"], context, expected_context_id=context.context_id)
    if any(not block.pages or any(span.page is None for span in block.spans) for block in blocks):
        raise ValueError("citation without a manuscript page")


def task(context, coverage, model):
    """An offline task, not a provider payload. Excludes votes and all ranking metadata."""
    if not enabled():
        raise ValueError("shadow policy disabled")
    if not complete(context, coverage):
        raise ValueError("incomplete coverage")
    if reviewer_directed_text(context.text):
        raise ValueError("reviewer-directed content")
    return dict(policy=VERSION, model=model, provider=PROVIDERS[model], role=ROLES[model],
                instruction=RUBRIC + "\n" + INSTRUCTIONS, response_schema=response_schema(model),
                canonical_id=context.canonical_id, source_content_hash=context.source_hash,
                context_id=context.context_id, manuscript=context.text)


def _unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def _read(context, coverage, model, envelope):
    # Provider and model come from the transport, never from a model's prose.
    request = task(context, coverage, model)
    expected = dict(provider=PROVIDERS[model], model=model, version=VERSION,
                    request=digest(canonical_json(request)), finish_reason="stop")
    if (set(envelope) != {*expected, "content"} or not isinstance(envelope["content"], str)
            or any(envelope.get(k) != v for k, v in expected.items())):
        raise ValueError("unbound review")
    value = json.loads(envelope["content"], object_pairs_hook=_unique)
    jsonschema.Draft202012Validator(response_schema(model)).validate(value)
    detail = value.pop("discovery")
    canonical_json(detail).encode("utf-8", errors="strict")
    review = parse_response(canonical_json(value), ROLES[model], context)
    for k in ("claim", "contribution", "limitation", "unsupported", "opportunity"):
        if (detail[k].strip().lower() in {"", "none", "n/a", "unknown", "not applicable", "-"}
                or re.search(r"https?://|www\.", detail[k], re.I)):
            raise ValueError("invalid scientific detail")
    if len(set(detail["risks"])) != len(detail["risks"]):
        raise ValueError("duplicate signal")
    check_citations(context, review)
    if detail["anchor"] not in review["evidence_ids"]:
        raise ValueError("no cited, locatable evidence anchor")
    return review, detail


def evaluate(context, coverage, responses, *, administrative_state=None):
    """Return a review recommendation only. No fallback or automatic tie-break.

    Pass an absent role to request deferral. It is unsafe to substitute a
    different family when a scheduled reviewer is unavailable or unaffordable.
    """
    if not enabled():
        return Result("disabled")
    if administrative_state is not None:
        if administrative_state not in ADMIN:
            raise ValueError("unknown administrative state")
        return Result(administrative_state)
    if not complete(context, coverage):
        return Result("incomplete_coverage")
    if reviewer_directed_text(context.text):
        return Result("integrity_hold")
    if set(responses) - ROLES.keys():
        return Result("technical_failure")
    try:
        reviewed = {m: _read(context, coverage, m, envelope) for m, envelope in responses.items()}
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError, jsonschema.ValidationError):
        return Result("technical_failure")
    if PRIMARY_MODEL not in reviewed:
        return Result("awaiting_primary")
    if MINI not in reviewed:
        return Result("awaiting_adjudication", ("mini_required",))
    primary, first = reviewed[PRIMARY_MODEL]
    independent, second = reviewed[MINI]
    triggers = set(reasons(primary, independent))
    if first["category"] != second["category"]:
        triggers.add("category_disagreement")
    if first["anchor"] != second["anchor"]:
        triggers.add("evidence_disagreement")
    for detail in (first, second):
        triggers.update(detail["risks"])
        if detail["confidence"] == "low":
            triggers.add("low_confidence")
    flags = tuple(sorted(triggers))
    if triggers and ADJUDICATOR_MODEL not in reviewed:
        return Result("awaiting_adjudication", flags)
    # Agreement on a locator does not prove semantic agreement. Material disputes
    # require human resolution even if two of three models agree.
    for model, (review, detail) in reviewed.items():
        opinion = review.get("decision", review.get("promotion_decision"))
        if (opinion != primary["decision"] or detail["category"] != first["category"]
                or detail["anchor"] != first["anchor"] or detail["confidence"] == "low"
                or ((review["evaluation_independence"]["signal_reuse"] == "materially_reused") !=
                    (primary["evaluation_independence"]["signal_reuse"] == "materially_reused"))
                or review["evaluation_independence"]["concern"] != "none"
                or review["evaluation_independence"]["corroboration_direction"] in ("mixed", "contradicts")
                or detail["risks"]):
            return Result("human_review", flags + (("third_objection",) if model == ADJUDICATOR_MODEL else ()))
    category = first["category"]
    if (triggers - {"audit", "low_citation_overlap"} or
            (category == "A" and primary["decision"] != "pass") or
            (category in ("C", "D") and primary["decision"] == "pass")):
        return Result("human_review", flags)
    return Result("shadow_only", flags, category)
