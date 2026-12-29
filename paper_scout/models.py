from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class PaperCandidate:
    title: str
    authors: list[str]
    abstract: str
    source: str
    source_id: str
    doi: str | None = None
    arxiv_id: str | None = None
    semantic_scholar_id: str | None = None
    openalex_id: str | None = None
    url: str | None = None
    published_date: str | None = None
    publication_year: str | None = None
    publication_date_precision: str | None = None
    publication_date_source: str | None = None
    publication_date_confidence: str | None = None
    updated_date: str | None = None
    raw: dict[str, Any] = field(default_factory=dict)
    arxiv_categories: tuple[str, ...] = ()  # Live Atom evidence, never inferred from a search term.


@dataclass(frozen=True)
class SourceFetchResult:
    raw_count: int
    candidates: list[PaperCandidate]
    page_count: int = 1
    incomplete: bool = False
    metadata_requests: int = 0
    available: int | None = None
    page_error: str | None = None
    page_limit_reached: bool = False


@dataclass(frozen=True)
class ClassificationResult:
    score: int
    decision: str
    reason: str
    tags: list[str] = field(default_factory=list)
    abstract_summary: str | None = None
    classifier: str = "rules"


@dataclass(frozen=True)
class DigestPaper:
    canonical_key: str
    title: str
    authors: list[str]
    abstract: str
    source: str
    url: str | None
    published_date: str | None
    score: int
    decision: str
    reason: str
    tags: list[str] = field(default_factory=list)
    abstract_summary: str | None = None
    publication_year: str | None = None
    publication_date_precision: str | None = None
    publication_date_source: str | None = None
    publication_date_confidence: str | None = None
    quality_score: int | None = None
    quality_recommendation: str | None = None
    quality_confidence: str | None = None
    quality_scope: str | None = None
    quality_summary: str | None = None
    quality_strengths: list[str] = field(default_factory=list)
    quality_concerns: list[str] = field(default_factory=list)
    quality_assessment_version: str | None = None
    quality_assessed_at: str | None = None
    combined_rank_score: float | None = None
    quality_suppressed: bool = False
