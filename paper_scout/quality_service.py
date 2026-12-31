from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import UTC, datetime
import hashlib
import json
import logging
from pathlib import Path
import uuid

from paper_scout.config import QualityConfig
from paper_scout.promotion_protocol import (
    ASSESSMENT_VERSION, CONDITIONAL_GATE_VERSIONS, DEFERRED_OUTCOME, DUAL_PROMOTION_GATE_VERSIONS,
    GATE_VERSION, identity_from_document)
from paper_scout.curation import QualityCuration, quality_curation_for_paper
from paper_scout.full_text import (
    FullTextDocument, ManuscriptTooLarge, arxiv_pdf_key, fetch_and_extract_pdf,
    locate_full_text_urls, select_assessment_text,
)
from paper_scout.models import ClassificationResult, PaperCandidate
from paper_scout.quality import assess_quality_deterministically, should_suppress_quality
from paper_scout.operational_preflight import credential_preflight
from paper_scout.quality_llm import assess_with_optional_quality_llm
from paper_scout.llm import openai_compatible_settings_from_env
from paper_scout.quality_models import QualityAssessment, recommendation_for_score
from paper_scout.state import PaperStore


LOGGER = logging.getLogger(__name__)


@dataclass
class QualityRunStats:
    assessed: list[QualityAssessment] = field(default_factory=list)
    failures: list[str] = field(default_factory=list)
    extraction_failures: list[str] = field(default_factory=list)
    reused_receipt: bool = False
    access_observation: dict = field(default_factory=dict)
    cache_hits: int = 0
    cache_misses: int = 0
    suppressed: list[str] = field(default_factory=list)
    downranked: list[str] = field(default_factory=list)
    credential_skipped: list[str] = field(default_factory=list)

    def record(self, assessment: QualityAssessment, cache_hit: bool) -> None:
        self.assessed.append(assessment)
        if assessment.execution.get("outcome") in {"transport_failure", "protocol_failure", "integrity_failure", "text_coverage_failure"}:
            self.failures.append(f"{assessment.canonical_id}: {assessment.execution['outcome']}")
        if cache_hit:
            self.cache_hits += 1
        else:
            self.cache_misses += 1


def assess_and_store_candidate(
    config: QualityConfig,
    store: PaperStore,
    candidate: PaperCandidate,
    canonical_id: str,
    classification: ClassificationResult,
    stats: QualityRunStats | None = None,
    force: bool = False,
    no_full_text: bool = False,
    no_llm: bool = False,
    direct_pdf_url: str | None = None,
    curation_path: Path | None = None,
    manual_assessment: dict | None = None,
    operational_access: bool = False,
) -> QualityAssessment | None:
    if not config.enabled or config.mode == "off" or not _should_assess(config, classification.decision):
        return None
    if manual_assessment is not None and config.assessment.version == ASSESSMENT_VERSION:
        raise ValueError("single manual review cannot bypass the dual promotion gate")
    # Historical passes are retained. Reassessment requires an explicitly targeted force.
    existing = store.get_current_quality_assessment(canonical_id)
    if existing and existing.quality_status == "pass" and not force and manual_assessment is None:
        if stats:
            stats.reused_receipt = True
        return _finalize_assessment(config, store, candidate, existing, curation_path, stats, cache_hit=True)
    if (existing and not force and manual_assessment is None and not no_llm
            and config.mode not in {"off", "deterministic"}
            and existing.quality_gate_version in CONDITIONAL_GATE_VERSIONS
            and existing.execution.get("outcome") == DEFERRED_OUTCOME):
        if existing.canonical_id != canonical_id:
            raise ValueError("deferred receipt belongs to a different paper")
        return _resume_deferred(config, store, candidate, existing, curation_path, stats)
    if manual_assessment is not None:
        from paper_scout.quality_llm import validate_manual_quality_review
        validate_manual_quality_review(manual_assessment)
    current = store.get_current_quality_assessment(canonical_id,
        assessment_version=config.assessment.version, rubric_version=config.assessment.rubric_version)
    if current and current.quality_status in {"pass", "insufficient"} and not force and manual_assessment is None:
        if stats:
            stats.reused_receipt = True
        return _finalize_assessment(config, store, candidate, current, curation_path, stats, cache_hit=True)
    document: FullTextDocument | None = None
    extraction_errors: list[str] = []
    access_failure = None
    if operational_access and config.full_text.enabled and not no_full_text:
        from paper_scout.manuscript_access import acquire
        document, access_failure = acquire(
            candidate, config.full_text, lambda: locate_full_text_urls(candidate, direct_pdf_url or _direct_pdf_url(candidate)),
            fetch_and_extract_pdf, force, observations=stats.access_observation if stats else None)
        if stats:
            stats.access_observation.update(
                retrieved=document is not None,
                normalized=bool(document and document.coverage.get("extractor_version") == "bounded-v2-lf"),
                conflict=access_failure == "version_mismatch")
        if access_failure:
            extraction_errors.append(f"{canonical_id}: {access_failure}")
    elif config.full_text.enabled and not no_full_text:
        oversized = set()
        for url in locate_full_text_urls(candidate, direct_pdf_url or _direct_pdf_url(candidate)):
            arxiv_key = arxiv_pdf_key(url)
            if arxiv_key in oversized:
                continue
            try:
                document = fetch_and_extract_pdf(url, config.full_text, refresh=force)
                break
            except Exception as exc:  # noqa: BLE001 - full-text enrichment is optional.
                if isinstance(exc, ManuscriptTooLarge) and arxiv_key:
                    oversized.add(arxiv_key)
                extraction_errors.append(f"{canonical_id}: {type(exc).__name__}")
                LOGGER.info("Full-text enrichment unavailable for %s (%s)", canonical_id, type(exc).__name__)

    def select(source):
        return select_assessment_text(
            candidate, source,
            max_prompt_characters=config.full_text.max_prompt_characters,
            max_section_characters=config.full_text.max_section_characters,
        )

    try:
        selected = select(document)
        if document is not None and config.assessment.version == ASSESSMENT_VERSION:
            selected = replace(selected, coverage={**selected.coverage,
                               "manuscript_identity": identity_from_document(candidate, document)})
    except (UnicodeError, RecursionError, OverflowError) as exc:
        # Only conversion of an acquired document can take this fallback.
        # The full coverage gate retains a technical receipt without dispatch.
        if document is None or config.assessment.version != ASSESSMENT_VERSION:
            raise
        extraction_errors.append(f"{canonical_id}: {type(exc).__name__}")
        access_failure = "extraction_failure"
        document = None
        selected = select(None)
    matching = store.get_current_quality_assessment(
        canonical_id,
        assessment_version=config.assessment.version,
        rubric_version=config.assessment.rubric_version,
        source_content_hash=selected.content_hash,
    )
    if matching and not force and manual_assessment is None and quality_assessment_matches_mode(config, matching, no_llm=no_llm):
        if stats:
            stats.extraction_failures.extend(extraction_errors)
        if stats:
            stats.reused_receipt = True
        return _finalize_assessment(config, store, candidate, matching, curation_path, stats, cache_hit=True)

    deterministic = assess_quality_deterministically(
        candidate,
        canonical_id,
        selected,
        assessment_version=config.assessment.version,
        rubric_version=config.assessment.rubric_version,
    )
    deterministic = replace(deterministic, full_text_url=document.source_url if document else None)
    mode = "deterministic" if no_llm else config.mode
    if manual_assessment is not None:
        from paper_scout.quality_llm import validate_llm_quality_response
        assessment = validate_llm_quality_response(manual_assessment, deterministic, "manual-review", selected=selected)
        assessment = replace(assessment, assessor_type="manual_override", assessor_model="manual-review:" + hashlib.sha256(json.dumps(manual_assessment, sort_keys=True).encode()).hexdigest()[:16])
    else:
        # A half-configured or unconfigured scientific pair must not reach the gate. It
        # would return a not_assessed result that _finalize_assessment then persists,
        # and a stored row is what operational selection reads. Nothing is written and
        # the paper stays exactly as retry-eligible as it was before the run.
        if deterministic.assessment_version == ASSESSMENT_VERSION and mode not in {"off", "deterministic"}:
            preflight = credential_preflight()
            if not preflight.ok:
                LOGGER.warning(
                    "Scientific assessment skipped without persisting a row: %s",
                    json.dumps({"canonical_id": canonical_id, "reason": preflight.reason,
                                "missing_roles": list(preflight.missing_roles)}))
                if stats:
                    stats.extraction_failures.extend(extraction_errors)
                    stats.credential_skipped.append(f"{canonical_id}: {preflight.reason}")
                return None
        assessment = assess_with_optional_quality_llm(candidate, selected, deterministic, mode)
        if operational_access:
            from paper_scout.manuscript_access import annotate
            assessment = annotate(assessment, access_failure)
        if assessment.execution.get("budget_stop") and not assessment.execution.get("calls"):
            # A cost refusal before dispatch must never replace a receipt or
            # consume a scientific retry for this manuscript.
            return assessment
    if stats:
        stats.extraction_failures.extend(extraction_errors)
    return _finalize_assessment(
        config,
        store,
        candidate,
        assessment,
        curation_path,
        stats,
        cache_hit=bool(document and document.cache_hit),
    )


def _resume_deferred(config, store, candidate, deferred, curation_path, stats):
    """Finish a deferred adjudication from its stored primary judgment.

    Nothing is fetched and the primary is not asked again. A deferred receipt that no
    longer validates, or whose pinned models changed, is recorded as an integrity failure
    with no model call, so the paper returns to an ordinary fresh assessment under the
    bounded retry budget instead of resuming from evidence that cannot be trusted.
    """
    from paper_scout.promotion_gate import resume_adjudication
    preflight = credential_preflight()
    if not preflight.ok:
        LOGGER.warning("Deferred adjudication skipped without persisting a row: %s",
                       json.dumps({"canonical_id": deferred.canonical_id, "reason": preflight.reason}))
        if stats:
            stats.credential_skipped.append(f"{deferred.canonical_id}: {preflight.reason}")
        return None
    try:
        resumed = resume_adjudication(deferred)
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        LOGGER.warning("Deferred adjudication cannot resume: %s",
                       json.dumps({"canonical_id": deferred.canonical_id, "error_type": type(exc).__name__}))
        text = "The stored first assessment could not be verified for resumption; a fresh assessment is pending."
        resumed = replace(deferred, assessed_at=datetime.now(UTC).isoformat(), evidence=[], positive_signals=[],
                          concerns=[], quality_status="uncertain", quality_rationale=text, concise_summary=text,
                          execution={"outcome": "integrity_failure", "calls": [], "run_id": uuid.uuid4().hex,
                                     "resumption_failed": type(exc).__name__,
                                     "receipt_version": deferred.execution.get("receipt_version")})
    if resumed is None:
        return None
    if (resumed.execution.get("outcome") == DEFERRED_OUTCOME
            and resumed.execution["adjudication"]["deferred_kind"] == "budget"):
        # No request was dispatched. Leave the validated primary in place instead
        # of appending the same full manuscript on every allowance-only stop.
        return resumed
    return _finalize_assessment(config, store, candidate, resumed, curation_path, stats, cache_hit=False)


def _finalize_assessment(
    config: QualityConfig,
    store: PaperStore,
    candidate: PaperCandidate,
    assessment: QualityAssessment,
    curation_path: Path | None,
    stats: QualityRunStats | None,
    cache_hit: bool,
) -> QualityAssessment:
    curation = quality_curation_for_paper(curation_path, assessment.canonical_id, candidate.title)
    final = _apply_manual_curation(assessment, curation)
    assessment_id = store.save_quality_assessment(assessment)
    if final != assessment:
        assessment_id = store.save_quality_assessment(final)
    suppressed = should_suppress_quality(
        final,
        config.ranking.behavior,
        config.ranking.hide_below,
        config.ranking.minimum_confidence_for_hiding,
        pinned=curation.pinned,
        include_despite_quality=curation.include_despite_quality,
        suppress_for_quality=curation.suppress_for_quality,
    )
    if suppressed:
        reason = final.applied_score_cap_reason or final.concise_summary
        store.set_quality_suppression(final.canonical_id, assessment_id, reason)
        if stats:
            stats.suppressed.append(final.canonical_id)
    else:
        store.clear_quality_suppression(final.canonical_id)
    if (
        config.ranking.behavior == "downrank"
        and final.overall_quality_score is not None
        and final.overall_quality_score < config.ranking.downrank_below
        and final.confidence in {"medium", "high"}
        and final.assessment_scope in {"partial_full_text", "full_text"}
        and not curation.pinned
        and not curation.include_despite_quality
    ):
        if stats:
            stats.downranked.append(final.canonical_id)
    if stats:
        stats.record(final, cache_hit=cache_hit)
    return final


def _apply_manual_curation(assessment: QualityAssessment, curation: QualityCuration) -> QualityAssessment:
    if not curation.has_manual_assessment:
        return assessment
    score = curation.quality_score_override if curation.quality_score_override is not None else assessment.overall_quality_score
    if score is None:
        recommendation = "unknown"
    else:
        recommendation = curation.quality_recommendation_override or recommendation_for_score(score, "high")
        if recommendation == "unknown":
            recommendation = recommendation_for_score(score, "high")
    if (
        assessment.assessor_type == "manual_override"
        and assessment.assessor_model == "curation"
        and assessment.overall_quality_score == score
        and assessment.recommendation == recommendation
        and (not curation.quality_note or assessment.concise_summary == curation.quality_note)
    ):
        return assessment
    override_payload = json.dumps(
        {
            "score": score,
            "recommendation": recommendation,
            "note": curation.quality_note,
        },
        sort_keys=True,
    )
    source_hash = hashlib.sha256(f"{assessment.source_content_hash}\n{override_payload}".encode("utf-8")).hexdigest()
    summary = curation.quality_note or assessment.concise_summary
    return replace(
        assessment,
        overall_quality_score=score,
        recommendation=recommendation,
        confidence="high",
        assessor_type=assessment.assessor_type if assessment.full_text_assessed else "manual_override",
        assessor_model=assessment.assessor_model if assessment.full_text_assessed else "curation",
        source_content_hash=assessment.source_content_hash if assessment.quality_gate_version in DUAL_PROMOTION_GATE_VERSIONS else source_hash,
        assessed_at=datetime.now(UTC).replace(microsecond=0).isoformat(),
        concise_summary=summary,
    )


def _should_assess(config: QualityConfig, decision: str) -> bool:
    return {
        "relevant": config.assessment.assess_relevant,
        "maybe": config.assessment.assess_maybe_relevant,
        "irrelevant": config.assessment.assess_irrelevant,
    }.get(decision, False)


def quality_assessment_matches_mode(
    config: QualityConfig,
    assessment: QualityAssessment,
    no_llm: bool = False,
) -> bool:
    if assessment.quality_gate_version in DUAL_PROMOTION_GATE_VERSIONS:
        from paper_scout.promotion_gate import settings_from_env
        if no_llm or config.mode in {"off", "deterministic"}:
            return assessment.assessor_type == "deterministic"
        try:
            pair = settings_from_env()
        except ValueError:
            return False
        return bool(pair and assessment.execution.get("outcome") == "success"
                    and assessment.execution.get("primary_model") == pair[0].model
                    and assessment.execution.get("adjudicator_model") == pair[1].model)
    if assessment.quality_status in {"pass", "insufficient"} or assessment.assessor_type == "manual_override":
        return True
    mode = "deterministic" if no_llm else config.mode
    settings = None if mode in {"off", "deterministic"} else openai_compatible_settings_from_env("PAPER_SCOUT_QUALITY_LLM_MODEL")
    if settings is None:
        return assessment.assessor_type == "deterministic"
    expected_type = "llm" if mode == "llm" else "hybrid"
    return assessment.assessor_type == expected_type and assessment.assessor_model == settings.model


def reconcile_quality_curation(
    config: QualityConfig,
    store: PaperStore,
    candidate: PaperCandidate,
    assessment: QualityAssessment,
    curation_path: Path | None,
) -> QualityAssessment:
    curation = quality_curation_for_paper(curation_path, assessment.canonical_id, candidate.title)
    if not curation.has_quality_directive:
        return assessment
    return _finalize_assessment(config, store, candidate, assessment, curation_path, None, cache_hit=True)


def _direct_pdf_url(candidate: PaperCandidate) -> str | None:
    value = candidate.raw.get("direct_pdf_url") if isinstance(candidate.raw, dict) else None
    return str(value) if value else None
