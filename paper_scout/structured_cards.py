from __future__ import annotations

from typing import Any


NOT_EXTRACTED = "Not extracted yet"
SCHEMA_VERSION = "paper-scout-card-v2"


def structured_card_for_paper(paper: Any, relevance_profile: str = "agent_memory") -> dict[str, dict[str, str]]:
    """Build a conservative, provenance-aware structured card from existing metadata."""
    method, relation, provenance = _classify_method_and_relation(paper, relevance_profile=relevance_profile)
    research_relevance = _research_relevance(paper, relevance_profile=relevance_profile)
    evidence = _evidence_field(method, provenance)
    return {
        "research_relevance": research_relevance,
        "method_or_system_type": _field(method, "medium", provenance) if method != NOT_EXTRACTED else _not_extracted(),
        "key_contribution": _not_extracted(),
        "evidence_or_evaluation": evidence,
        "relation_to_agentic_memory": _field(relation, _relation_confidence(relation), provenance) if relation != NOT_EXTRACTED else _not_extracted(),
        "limitations_or_uncertainty": _field(
            _limitations_text(paper),
            "high",
            "rule",
        ),
    }


def related_topics_for_paper(paper: Any, relevance_profile: str = "agent_memory") -> list[str]:
    if getattr(paper, "research_topics", []):
        return list(paper.research_topics)
    text = _combined_text(paper)
    topics = set(_tags(paper))
    if relevance_profile == "computer_vision":
        # The memory-specific derivations below would mislabel vision papers -- a
        # detection benchmark is not a memory benchmark -- so this profile derives its
        # own and returns. Screening tags already carry the rest.
        if _contains_any(text, ["yolo"]):
            topics.add("yolo")
        if _contains_any(text, ["object detection", "object detector", "detection head", "anchor-free", "region proposal"]):
            topics.add("object-detection")
        if _contains_any(text, ["detr", "end-to-end object detection"]):
            topics.add("detr")
        if _contains_any(text, ["segmentation", "segment anything"]):
            topics.add("segmentation")
        if _contains_any(text, ["multi-object tracking", "tracking-by-detection", "visual object tracking"]):
            topics.add("tracking")
        if _contains_any(text, ["latency", "throughput", "frames per second", "quantization", "pruning", "knowledge distillation", "edge device"]):
            topics.add("efficient-vision")
        if _contains_any(text, ["coco", "imagenet", "ade20k", "cityscapes", "detection benchmark"]):
            topics.add("vision-benchmark")
        return sorted(topic for topic in topics if topic)
    if _contains_any(text, ["benchmark", "evaluation", "agentshield", "mgbench", "memprobe"]):
        topics.add("memory-benchmark")
    if _contains_any(text, ["poisoning", "jailbreak", "cross-session", "security", "robustness"]):
        topics.add("memory-security")
    if _contains_any(text, ["engram", "parametric memory"]):
        topics.add("parametric-memory")
    if _contains_any(text, ["memory system", "agent-native memory", "memory module", "trustmem", "governed shared memory"]):
        topics.add("agent-memory")
    return sorted(topic for topic in topics if topic)


def paper_card_schema() -> dict[str, Any]:
    field_schema = {
        "type": "object",
        "required": ["value", "confidence", "provenance"],
        "properties": {
            "value": {"type": "string"},
            "confidence": {"enum": ["high", "medium", "low", "unknown", "not_extracted"]},
            "provenance": {"enum": ["curation", "abstract", "metadata", "rule", "not_extracted"]},
        },
        "additionalProperties": False,
    }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Paper Scout Structured Paper Card",
        "type": "object",
        "required": [
            "schema_version",
            "canonical_id",
            "title",
            "authors",
            "publication",
            "relevance",
            "scholarly_quality",
            "structured_card",
            "provenance",
        ],
        "properties": {
            "schema_version": {"const": SCHEMA_VERSION},
            "canonical_id": {"type": "string"},
            "title": {"type": "string"},
            "authors": {"type": "array", "items": {"type": "string"}},
            "url": {"type": ["string", "null"]},
            "sources": {"type": "array", "items": {"type": "string"}},
            "source_ids": {"type": "object"},
            "doi": {"type": ["string", "null"]},
            "arxiv_id": {"type": ["string", "null"]},
            "ssrn_id": {"type": ["string", "null"]},
            "openalex_id": {"type": ["string", "null"]},
            "semantic_scholar_id": {"type": ["string", "null"]},
            "publication": {"type": "object"},
            "publication_status": {"enum": ["peer_reviewed", "preprint", "repository_only", "unknown"]},
            "publication_status_evidence": {"type": "string"},
            "library_admission": {"enum": ["main", "review", "not_surfaced"]},
            "first_seen_at": {"type": ["string", "null"]},
            "last_seen_at": {"type": ["string", "null"]},
            "relevance": {"type": "object"},
            "scholarly_quality": {
                "type": "object",
                "required": [
                    "overall_quality_score",
                    "confidence",
                    "recommendation",
                    "paper_type",
                    "assessment_scope",
                    "dimension_scores",
                    "positive_signals",
                    "concerns",
                    "evidence",
                    "missing_information",
                ],
                "properties": {
                    "status": {"enum": ["pass", "uncertain", "insufficient", "not_assessed"]},
                    "rationale": {"type": "string"},
                    "uncertainty": {"type": "string"},
                    "gate_version": {"type": ["string", "null"]},
                    "full_text_assessed": {"type": "boolean"},
                    "coverage": {"type": "object"},
                    "full_text_url": {"type": ["string", "null"]},
                    "overall_quality_score": {"type": ["integer", "null"], "minimum": 0, "maximum": 100},
                    "confidence": {"enum": ["low", "medium", "high", "unknown"]},
                    "recommendation": {"enum": ["strong", "promising", "uncertain", "weak", "unknown"]},
                    "paper_type": {"type": "string"},
                    "assessment_scope": {"enum": ["metadata_only", "title_and_abstract", "partial_full_text", "full_text"]},
                    "assessment_version": {"type": ["string", "null"]},
                    "rubric_version": {"type": ["string", "null"]},
                    "assessor_type": {"type": ["string", "null"]},
                    "assessor_model": {"type": ["string", "null"]},
                    "source_content_hash": {"type": ["string", "null"]},
                    "assessed_at": {"type": ["string", "null"]},
                    "dimension_scores": {"type": "object"},
                    "positive_signals": {"type": "array", "items": {"type": "string"}},
                    "concerns": {"type": "array", "items": {"type": "string"}},
                    "evidence": {"type": "array", "items": {"type": "object", "properties": {
                        "statement_kind": {"type": ["string", "null"], "enum": ["source_claim", "assessor_inference", None]},
                        "claim_role": {"type": ["string", "null"]},
                        "support_verification": {"type": "object"},
                        "evidence_ids": {"type": "array", "items": {"type": "string"}},
                        "context_id": {"type": ["string", "null"]},
                        "pages": {"type": "array", "items": {"type": "integer", "minimum": 1}},
                        "support_status": {"type": ["string", "null"], "enum": ["supported", "partial", "unsupported", None]},
                        "source_blocks": {"type": "array", "items": {"type": "object", "required": ["evidence_id", "text", "content_hash", "pages", "section", "source_spans"], "properties": {
                            "evidence_id": {"type": "string"}, "text": {"type": "string"},
                            "content_hash": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
                            "pages": {"type": "array", "items": {"type": "integer", "minimum": 1}},
                            "section": {"type": "string"}, "section_role": {"type": "string"}, "source_spans": {"type": "array", "items": {"type": "object"}}}}}
                    }}},
                    "missing_information": {"type": "array", "items": {"type": "string"}},
                    "concise_summary": {"type": ["string", "null"]},
                    "applied_score_cap": {"type": ["integer", "null"]},
                    "applied_score_cap_reason": {"type": ["string", "null"]},
                },
                "additionalProperties": True,
            },
            "structured_card": {
                "type": "object",
                "required": [
                    "research_relevance",
                    "method_or_system_type",
                    "key_contribution",
                    "evidence_or_evaluation",
                    "relation_to_agentic_memory",
                    "limitations_or_uncertainty",
                ],
                "properties": {
                    "research_relevance": field_schema,
                    "method_or_system_type": field_schema,
                    "key_contribution": field_schema,
                    "evidence_or_evaluation": field_schema,
                    "relation_to_agentic_memory": field_schema,
                    "limitations_or_uncertainty": field_schema,
                },
                "additionalProperties": False,
            },
            "related_topics": {"type": "array", "items": {"type": "string"}},
            "provenance": {"type": "object"},
        },
        "additionalProperties": True,
    }


def _research_relevance(paper: Any, relevance_profile: str = "agent_memory") -> dict[str, str]:
    note = getattr(paper, "research_note", None)
    if note:
        return _field(note, "high", "curation")
    if getattr(paper, "research_topics", []):
        return _field("Research topics: " + ", ".join(paper.research_topics), "medium", "rule")
    if getattr(paper, "decision", "") == "relevant":
        if relevance_profile == "engram":
            return _field("Direct relation to Engram / conditional memory based on title/abstract screening.", "medium", "rule")
        if _is_deep_research_paper(paper, relevance_profile):
            return _field("Directly relevant to autonomous/deep research workflows based on screening evidence.", "medium", "rule")
        if relevance_profile == "computer_vision":
            return _field("Directly relevant to computer-vision research based on screening evidence.", "medium", "rule")
        return _field("Directly relevant to agentic-memory research based on screening evidence.", "medium", "rule")
    if getattr(paper, "decision", "") == "maybe":
        return _field("Review candidate", "low", "rule")
    return _not_extracted()


def _limitations_text(paper: Any) -> str:
    quality_scope = getattr(paper, "quality_scope", None)
    if quality_scope in {"partial_full_text", "full_text"}:
        return (
            "Structured research-card claims use title, abstract/summary, metadata, screening rules, and curation. "
            "A separate scholarly-quality assessment used bounded full-text excerpts, but unsupported claim, method, or evidence fields remain unextracted."
        )
    return "Only title, abstract/summary, metadata, screening rules, and curation were used; full text was not analyzed."


def _classify_method_and_relation(paper: Any, relevance_profile: str = "agent_memory") -> tuple[str, str, str]:
    text = _combined_text(paper)
    if relevance_profile == "engram":
        # Screen actual source text, never infer architecture from tags or curation.
        from paper_scout.engram import classify_engram
        from paper_scout.models import PaperCandidate
        source_abstract = getattr(paper, "screening_abstract", None) or getattr(paper, "abstract_summary", "") or ""
        decision = classify_engram(PaperCandidate(getattr(paper, "title", ""), [], source_abstract, "metadata", ""))
        if decision.decision == "relevant":
            return "Model-integrated conditional memory", "Title/abstract evidence connects this study to Engram or related learned lookup mechanisms; specific architectural details require source evidence.", "abstract" if source_abstract else "metadata"
        if decision.decision == "maybe":
            return "Adjacent learned-memory mechanism", "Possible relation to Engram / conditional memory requires review", "abstract" if source_abstract else "metadata"
        return NOT_EXTRACTED, NOT_EXTRACTED, "not_extracted"
    if relevance_profile == "computer_vision":
        return _classify_computer_vision_card(paper, text)
    if _is_deep_research_paper(paper, relevance_profile):
        if _contains_any(text, ["citation", "evidence-grounded", "source-grounded", "literature review", "research report"]):
            provenance = _keyword_provenance(paper, ["citation", "evidence-grounded", "source-grounded", "literature review", "research report"])
            return "Source-grounded research workflow", "Supports evidence-grounded deep research or autonomous research review workflows", provenance
        if _contains_any(text, ["ai scientist", "scientific discovery", "hypothesis", "experiment design"]):
            provenance = _keyword_provenance(paper, ["ai scientist", "scientific discovery", "hypothesis", "experiment design"])
            return "AI-scientist / discovery workflow", "Studies autonomous scientific-discovery or hypothesis-generation workflows", provenance
        if _contains_any(text, ["multi-agent research", "autonomous research agent", "deep research agent"]):
            provenance = _keyword_provenance(paper, ["multi-agent research", "autonomous research agent", "deep research agent"])
            return "Autonomous research-agent system", "Studies agents that perform or evaluate multi-step research workflows", provenance
    if _is_peripheral_memory_candidate(text, paper):
        return NOT_EXTRACTED, "Agentic-AI connection exists, but memory focus is weak or indirect", "rule"
    if _contains_any(text, ["poisoning", "jailbreak", "cross-session", "security", "robustness"]):
        provenance = _keyword_provenance(paper, ["poisoning", "jailbreak", "cross-session", "security", "robustness"])
        return "Security / robustness evaluation", "Studies memory-related safety risks in LLM agents", provenance
    if _contains_any(text, ["engram", "parametric memory"]):
        provenance = _keyword_provenance(paper, ["engram", "parametric memory"])
        return "Parametric memory mechanism", "Studies memory encoded in or attached to model behavior", provenance
    if _contains_any(text, ["agent-native memory", "memory system", "memory module", "trustmem", "governed shared memory"]):
        provenance = _keyword_provenance(paper, ["agent-native memory", "memory system", "memory module", "trustmem", "governed shared memory"])
        return "Memory architecture / system", "Studies memory mechanisms or governance for LLM agents", provenance
    if _contains_any(text, ["benchmark", "evaluation", "agentshield", "mgbench", "memprobe"]):
        provenance = _keyword_provenance(paper, ["benchmark", "evaluation", "agentshield", "mgbench", "memprobe"])
        return "Benchmark / evaluation", "Evaluates memory behavior, safety, or retrieval in LLM agents", provenance
    if _contains_any(text, ["memory system", "agent-native memory", "memory module", "trustmem", "governed shared memory", "long-term memory", "persistent memory"]):
        provenance = _keyword_provenance(
            paper,
            ["memory system", "agent-native memory", "memory module", "trustmem", "governed shared memory", "long-term memory", "persistent memory"],
        )
        return "Memory architecture / system", "Studies memory mechanisms or governance for LLM agents", provenance
    return NOT_EXTRACTED, NOT_EXTRACTED, "not_extracted"


def _classify_computer_vision_card(paper: Any, text: str) -> tuple[str, str, str]:
    """Method type and detection relation for a computer-vision card.

    Ordered so the detector families are named before the broader field: the reader works
    with YOLO, and "which detector family is this" is the first question a card should
    answer. Every branch reports only what the screened text actually contains; nothing
    here infers an architecture, a metric or a result that was not written down.
    """
    detection_terms = ["object detection", "object detector", "one-stage detector", "anchor-free",
                       "region proposal", "detection head", "label assignment"]
    if _contains_any(text, ["yolo"]):
        provenance = _keyword_provenance(paper, ["yolo"])
        return "Real-time / YOLO-family detection", "Directly concerns the YOLO family or real-time single-stage detection", provenance
    if _contains_any(text, ["detr", "end-to-end object detection", "set prediction"]):
        provenance = _keyword_provenance(paper, ["detr", "end-to-end object detection", "set prediction"])
        return "DETR-family detection", "Concerns query-based detection, the main architectural alternative to YOLO-style detectors", provenance
    if _contains_any(text, detection_terms):
        provenance = _keyword_provenance(paper, detection_terms)
        return "Object-detection method", "Concerns object-detection architecture, training, or evaluation", provenance
    if _contains_any(text, ["segmentation", "segment anything", "mask prediction"]):
        provenance = _keyword_provenance(paper, ["segmentation", "segment anything", "mask prediction"])
        return "Segmentation method", "Segmentation task adjacent to detection; shares backbones and dense-prediction evaluation", provenance
    if _contains_any(text, ["multi-object tracking", "tracking-by-detection", "visual object tracking", "re-identification"]):
        provenance = _keyword_provenance(paper, ["multi-object tracking", "tracking-by-detection", "visual object tracking", "re-identification"])
        return "Tracking method", "Tracking consumes detector output, so detector quality and latency propagate into it", provenance
    if _contains_any(text, ["pose estimation", "keypoint"]):
        provenance = _keyword_provenance(paper, ["pose estimation", "keypoint"])
        return "Pose / keypoint method", "Keypoint task that shares detection backbones and real-time constraints", provenance
    if _contains_any(text, ["vision transformer", "swin transformer", "backbone", "feature pyramid", "representation learning", "visual encoder", "self-supervised"]):
        provenance = _keyword_provenance(paper, ["vision transformer", "swin transformer", "backbone", "feature pyramid", "representation learning", "visual encoder", "self-supervised"])
        return "Visual backbone / representation", "Backbone and representation choices feed detectors directly", provenance
    if _contains_any(text, ["depth estimation", "stereo", "point cloud", "3d reconstruction", "novel view synthesis", "neural rendering"]):
        provenance = _keyword_provenance(paper, ["depth estimation", "stereo", "point cloud", "3d reconstruction", "novel view synthesis", "neural rendering"])
        return "3D / geometric vision", "Geometric vision task; relation to 2D detection is indirect", provenance
    if _contains_any(text, ["quantization", "pruning", "knowledge distillation", "edge device", "tensorrt", "latency", "throughput"]):
        provenance = _keyword_provenance(paper, ["quantization", "pruning", "knowledge distillation", "edge device", "tensorrt", "latency", "throughput"])
        return "Efficient / deployment method", "Efficiency and deployment work that bears on running detectors in production", provenance
    if _contains_any(text, ["vision-language", "visual question answering", "image-text"]):
        provenance = _keyword_provenance(paper, ["vision-language", "visual question answering", "image-text"])
        return "Vision-language method", "Multimodal work; relation to detection depends on whether visual perception is the contribution", provenance
    return NOT_EXTRACTED, NOT_EXTRACTED, "not_extracted"


def _evidence_field(method: str, provenance: str) -> dict[str, str]:
    if method == "Benchmark / evaluation":
        return _field(
            "Abstract-level signal: benchmark or evaluation evidence is mentioned in title, abstract, tags, or screening metadata.",
            "medium",
            provenance,
        )
    if method == "Security / robustness evaluation":
        return _field(
            "Abstract-level signal: safety, security, or robustness evaluation is mentioned in available metadata.",
            "medium",
            provenance,
        )
    return _not_extracted()


def _relation_confidence(relation: str) -> str:
    if relation == "Agentic-AI connection exists, but memory focus is weak or indirect":
        return "low"
    return "medium"


def _field(value: str, confidence: str, provenance: str) -> dict[str, str]:
    return {"value": value, "confidence": confidence, "provenance": provenance}


def _not_extracted() -> dict[str, str]:
    return {"value": NOT_EXTRACTED, "confidence": "not_extracted", "provenance": "not_extracted"}


def _combined_text(paper: Any) -> str:
    return " ".join(
        part
        for part in [
            getattr(paper, "title", "") or "",
            getattr(paper, "abstract_summary", "") or "",
            getattr(paper, "reason", "") or "",
            getattr(paper, "research_note", "") or "",
            " ".join(_tags(paper)),
        ]
        if part
    ).lower()


def _tags(paper: Any) -> list[str]:
    tags = getattr(paper, "tags", []) or []
    return [str(tag) for tag in tags]


def _is_deep_research_paper(paper: Any, relevance_profile: str = "agent_memory") -> bool:
    if relevance_profile != "deep_research":
        return False
    text = _combined_text(paper)
    return bool(
        {"deep-research-agents", "ai-scientist", "literature-review", "citation-grounding", "research-planning", "multi-agent-research"}
        & set(_tags(paper))
    ) or _contains_any(
        text,
        [
            "deep research",
            "autonomous research",
            "ai scientist",
            "scientific discovery",
            "literature review",
            "citation verification",
            "source-grounded research",
        ],
    )


def _contains_any(text: str, needles: list[str]) -> bool:
    return any(needle in text for needle in needles)


def _is_peripheral_memory_candidate(text: str, paper: Any) -> bool:
    if getattr(paper, "decision", "") != "maybe":
        return False
    return _contains_any(
        text,
        [
            "peripheral candidate",
            "memory focus is weak",
            "does not clearly study persistent agent memory",
            "lacks explicit persistent memory evidence",
            "without explicit persistent agent memory",
        ],
    )


def _keyword_provenance(paper: Any, needles: list[str]) -> str:
    note = (getattr(paper, "research_note", None) or "").lower()
    abstract = (getattr(paper, "abstract_summary", None) or "").lower()
    title = (getattr(paper, "title", None) or "").lower()
    reason = (getattr(paper, "reason", None) or "").lower()
    tags = " ".join(_tags(paper)).lower()
    if _contains_any(note, needles):
        return "curation"
    if _contains_any(abstract, needles):
        return "abstract"
    if _contains_any(reason, needles):
        return "rule"
    if _contains_any(title, needles) or _contains_any(tags, needles):
        return "metadata"
    return "rule"
