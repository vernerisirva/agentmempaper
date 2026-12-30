from __future__ import annotations

import csv
from dataclasses import dataclass, field, replace
from datetime import UTC, date, datetime, timedelta
import hashlib
from html import escape
import io
import json
from pathlib import Path
import re
from contextlib import closing
import sqlite3

from .deduplication import normalize_arxiv_id
from .config import QualityConfig, QualityDisplayConfig, track_links, validate_track
from .curation import parse_curation_sections
from .dates import earliest_publication, reliable_publication, effective_sort_date, precision_rank, publication_date, sort_date_value
from .enrichment import DateEnrichmentDiagnostics, enrich_candidate_publication_date
from .fetchers.arxiv import parse_arxiv_feed
from .http import HttpClient
from .models import PaperCandidate
from .operational_eligibility import is_completed_scientific_assessment
from .promotion_protocol import ASSESSMENT_VERSION, BLIND_PROMOTION_GATE_VERSIONS, DUAL_PROMOTION_GATE_VERSIONS, GATE_VERSION, adjudicator_consistency_error
from .publication import publication_status
from .quality import combined_rank_score
from .quality_models import QualityAssessment, QualityEvidence, recommendation_for_score
from .relevance import classify_with_rules
from .structured_cards import NOT_EXTRACTED, SCHEMA_VERSION, paper_card_schema, related_topics_for_paper, structured_card_for_paper


@dataclass(frozen=True)
class SiteBuildResult:
    built: bool
    message: str
    latest_date: str | None = None
    output_dir: Path | None = None


@dataclass(frozen=True)
class ParsedPaper:
    title: str
    url: str | None
    authors: str
    date: str
    source: str
    decision: str
    score: str
    reason: str
    tags: list[str]
    abstract_summary: str
    section: str

    @property
    def citation(self) -> str:
        parts = [self.title]
        if self.authors and self.authors != "Unknown authors":
            parts.append(self.authors)
        if self.date and self.date != "unknown":
            parts.append(self.date)
        if self.url:
            parts.append(self.url)
        return ". ".join(parts)


@dataclass(frozen=True)
class ParsedDigest:
    date: str
    summary: dict[str, str] = field(default_factory=dict)
    source_warnings: list[str] = field(default_factory=list)
    papers: list[ParsedPaper] = field(default_factory=list)
    digest_quality_warning_count: int = 0


@dataclass(frozen=True)
class LibraryPaper:
    canonical_id: str
    title: str
    authors: list[str]
    abstract_summary: str
    reason: str
    score: int
    decision: str
    tags: list[str]
    source: str
    source_id: str | None
    doi: str | None
    arxiv_id: str | None
    semantic_scholar_id: str | None
    openalex_id: str | None
    url: str | None
    published_date: str | None
    first_seen_at: str | None
    last_seen_at: str | None
    notified_at: str | None
    notified_date: str | None
    updated_date: str | None = None
    publication_year: str | None = None
    publication_date_precision: str | None = None
    publication_date_source: str | None = None
    publication_date_confidence: str | None = None
    appeared_in_latest_run: bool = False
    newly_discovered_in_latest_run: bool = False
    sources: list[str] = field(default_factory=list)
    source_ids: dict[str, list[str]] = field(default_factory=dict)
    alternate_urls: list[str] = field(default_factory=list)
    pinned: bool = False
    research_note: str | None = None
    review_status: str | None = None
    relevance_label: str | None = None
    future_date: bool = False
    is_new: bool = False
    original_publication: str | None = None
    feed_identities: tuple[str, ...] = ()
    research_topics: list[str] = field(default_factory=list)
    research_score: int = 0
    screening_abstract: str | None = None
    metadata_warnings: list[str] = field(default_factory=list)
    quality_score: int | None = None
    quality_recommendation: str | None = None
    quality_confidence: str | None = None
    quality_scope: str | None = None
    quality_summary: str | None = None
    quality_strengths: list[str] = field(default_factory=list)
    quality_concerns: list[str] = field(default_factory=list)
    quality_evidence: list[dict[str, object]] = field(default_factory=list)
    quality_assessment_version: str | None = None
    quality_rubric_version: str | None = None
    quality_assessed_at: str | None = None
    quality_earlier_revision: bool = False
    quality_assessor_type: str | None = None
    quality_assessor_model: str | None = None
    quality_paper_type: str | None = None
    quality_source_content_hash: str | None = None
    quality_dimension_scores: dict[str, int | None] = field(default_factory=dict)
    quality_missing_information: list[str] = field(default_factory=list)
    quality_applied_score_cap: int | None = None
    quality_applied_score_cap_reason: str | None = None
    quality_suppressed: bool = False
    combined_rank_score: float | None = None
    quality_downranked: bool = False
    quality_note: str | None = None
    quality_manual_override: bool = False
    quality_verified_promotion: bool = False
    include_despite_quality: bool = False
    quality_status: str = "not_assessed"
    quality_rationale: str = "Scientific quality has not yet been assessed under the manuscript evidence gate."
    quality_uncertainty: str = "Legacy scores and topical relevance do not establish scientific quality."
    quality_gate_version: str | None = None
    quality_full_text_assessed: bool = False
    quality_promotion: dict = field(default_factory=dict)
    quality_coverage: dict = field(default_factory=dict)
    quality_full_text_url: str | None = None
    publication_status: str = "unknown"
    publication_status_evidence: str = "Insufficient publication provenance."

    @property
    def authors_text(self) -> str:
        return ", ".join(self.authors) if self.authors else "Unknown authors"

    @property
    def first_seen_date(self) -> str:
        return _date_part(self.first_seen_at) or "unknown"

    @property
    def last_seen_date(self) -> str:
        return _date_part(self.last_seen_at) or "unknown"

    @property
    def citation(self) -> str:
        parts = [self.title]
        if self.authors:
            parts.append(self.authors_text)
        if self.published_date:
            parts.append(self.published_date)
        if self.url:
            parts.append(self.url)
        return ". ".join(parts)


@dataclass(frozen=True)
class CurationRule:
    title: str | None = None
    canonical_id: str | None = None
    note: str | None = None
    decision: str | None = None
    score: int | None = None
    tags: list[str] = field(default_factory=list)
    review_status: str | None = None
    reason: str | None = None
    quality_score_override: int | None = None
    quality_recommendation_override: str | None = None
    quality_note: str | None = None
    include_despite_quality: bool = False
    suppress_for_quality: bool = False


@dataclass(frozen=True)
class DateOverride:
    title: str | None = None
    canonical_id: str | None = None
    doi: str | None = None
    publication_date: str | None = None
    publication_date_precision: str | None = None
    publication_date_source: str | None = None
    publication_date_confidence: str | None = None
    display_label: str | None = None
    note: str | None = None


@dataclass(frozen=True)
class CurationConfig:
    pinned: list[CurationRule] = field(default_factory=list)
    overrides: list[CurationRule] = field(default_factory=list)
    excluded: list[CurationRule] = field(default_factory=list)
    date_overrides: list[DateOverride] = field(default_factory=list)


def build_site(
    digest_dir: Path | str = Path("digests"),
    report_dir: Path | str = Path("reports/paper_scout"),
    docs_dir: Path | str = Path("docs"),
    state_path: Path | str = Path("data/paper_scout.sqlite3"),
    curation_path: Path | str = Path("config/curation.yaml"),
    build_time: datetime | str | None = None,
    site_title: str = "Agentic Memory Paper Library",
    site_subtitle: str = "A daily updated library of papers on agentic memory, deep research agents, and memory mechanisms.",
    cross_track_label: str | None = "Deep Research Library",
    cross_track_href: str | None = "deep-research/index.html",
    relevance_profile: str = "agent_memory",
    quality_config: QualityConfig | None = None,
    navigation: tuple[tuple[str, str], ...] | None = None,
    enrich_dates: bool = True,
) -> SiteBuildResult:
    validate_track(relevance_profile)
    if navigation is None:
        navigation = track_links(relevance_profile)
        if cross_track_label and cross_track_href and (cross_track_label, cross_track_href) != ("Deep Research Library", "deep-research/index.html"):
            navigation = tuple((cross_track_label, href) if href == cross_track_href else (label, href) for label, href in navigation)
    digest_path = _latest_digest_path(Path(digest_dir))
    if digest_path is None:
        return SiteBuildResult(False, f"No daily digest files found in {digest_dir}. Run `python3 -m paper_scout run` first.")

    digest_root = Path(digest_dir)
    report_root = Path(report_dir)
    docs_root = Path(docs_dir)
    archive_digests = [_parse_digest(path, report_root) for path in _daily_digest_paths(digest_root)]
    latest = archive_digests[-1]
    site_build_time = _site_build_time(build_time)
    library_papers = _load_library_papers(Path(state_path))
    using_state = bool(library_papers)
    if not library_papers:
        library_papers = _library_from_digests(archive_digests)
    library_papers = _merge_dashboard_duplicates(library_papers)
    if enrich_dates:
        library_papers = _enrich_library_dates(library_papers)
    if using_state:
        library_papers = _refresh_rule_classifications(library_papers, relevance_profile=relevance_profile)
    active_quality = quality_config or QualityConfig(enabled=False)
    library_papers = _apply_curation(library_papers, _load_curation(Path(curation_path)), latest.date, relevance_profile=relevance_profile)
    library_papers = _apply_quality_presentation(library_papers, active_quality)
    library_papers = _mark_new_papers(library_papers, site_build_time, latest.date)
    library_papers = _sort_latest_relevant(library_papers)
    latest_discoveries = [paper for paper in library_papers if paper.newly_discovered_in_latest_run]
    if not using_state and not latest_discoveries:
        latest_discoveries = _mark_new_papers(
            _library_from_digest(latest, latest_run=True, newly_discovered=True),
            site_build_time,
            latest.date,
        )

    docs_root.mkdir(parents=True, exist_ok=True)
    (docs_root / "data").mkdir(parents=True, exist_ok=True)
    generated_at = site_build_time.isoformat(sep=" ")
    _write_paper_detail_pages(docs_root, library_papers, generated_at, relevance_profile=relevance_profile, navigation=navigation)
    (docs_root / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    digest_link_prefix = _digest_link_prefix(digest_root)
    accepted = [p for p in library_papers if _main_library(p)]
    pending = [p for p in library_papers if _review_candidate(p)]
    (docs_root / "index.html").write_text(
        _render_library_page(
            accepted,
            latest,
            archive_digests,
            site_title=site_title,
            site_subtitle=site_subtitle,
            digest_link_prefix=digest_link_prefix,
            cross_track_label=None,
            cross_track_href=None,
            navigation=navigation,
            quality_enabled=active_quality.enabled,
            quality_display=active_quality.display,
            relevance_profile=relevance_profile,
        ),
        encoding="utf-8",
    )
    (docs_root / "review.html").write_text(
        _render_library_page(pending, latest, archive_digests, site_title=site_title,
            site_subtitle="Automatic assessment status, inconclusive results, and possible topical matches.",
            digest_link_prefix=digest_link_prefix, cross_track_label=None, cross_track_href=None,
            navigation=navigation, review_view=True, relevance_profile=relevance_profile), encoding="utf-8")
    (docs_root / "latest.html").write_text(
        _render_latest_discoveries_page(
            [p for p in latest_discoveries if p.quality_status != "insufficient" and not p.quality_suppressed],
            latest,
            archive_digests,
            site_title=site_title,
            digest_link_prefix=digest_link_prefix,
            navigation=navigation,
            quality_enabled=active_quality.enabled,
            quality_display=active_quality.display,
            relevance_profile=relevance_profile,
        ),
        encoding="utf-8",
    )
    (docs_root / "archive.html").write_text(
        _render_archive_page(archive_digests, digest_link_prefix=digest_link_prefix, site_title=site_title, navigation=navigation),
        encoding="utf-8",
    )
    (docs_root / "about.html").write_text(_render_about_page(site_title=site_title, site_subtitle=site_subtitle, quality_enabled=active_quality.enabled, relevance_profile=relevance_profile, navigation=navigation), encoding="utf-8")
    (docs_root / "data" / "papers.json").write_text(json.dumps([_library_paper_to_json(paper) for paper in library_papers], indent=2, sort_keys=True), encoding="utf-8")
    (docs_root / "data" / "latest.json").write_text(json.dumps(_latest_to_json(latest, latest_discoveries), indent=2, sort_keys=True), encoding="utf-8")
    (docs_root / "data" / "paper-card.schema.json").write_text(json.dumps(paper_card_schema(), indent=2, sort_keys=True), encoding="utf-8")
    (docs_root / "data" / "papers.csv").write_text(_papers_csv(library_papers), encoding="utf-8")
    (docs_root / "data" / "papers.bib").write_text(_papers_bibtex(library_papers), encoding="utf-8")
    _write_metadata_quality_report(report_root, latest.date, library_papers, relevance_profile=relevance_profile)
    from .quality_report import write_library_gate_report
    write_library_gate_report(report_root, latest.date, library_papers)
    _write_latest_markdown(digest_root, latest.date, digest_path)

    return SiteBuildResult(True, f"Built Paper Scout dashboard for {latest.date} in {docs_root}", latest.date, docs_root)


def _latest_digest_path(digest_dir: Path) -> Path | None:
    paths = _daily_digest_paths(digest_dir)
    return paths[-1] if paths else None


def _daily_digest_paths(digest_dir: Path) -> list[Path]:
    if not digest_dir.exists():
        return []
    return sorted(path for path in digest_dir.glob("*.md") if re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem))


def _digest_link_prefix(digest_dir: Path) -> str:
    if digest_dir.is_absolute():
        # Preserve the public track path when validating under an isolated root,
        # without exposing the machine's absolute path in a published link.
        if "digests" in digest_dir.parts:
            start = len(digest_dir.parts) - 1 - tuple(reversed(digest_dir.parts)).index("digests")
            return Path(*digest_dir.parts[start:]).as_posix()
        return "digests"
    return digest_dir.as_posix().strip("/") or "digests"


def _parse_digest(path: Path, report_dir: Path) -> ParsedDigest:
    lines = path.read_text(encoding="utf-8").splitlines()
    date = _date_from_title(lines[0] if lines else path.stem) or path.stem
    summary: dict[str, str] = {}
    warnings: list[str] = []
    papers: list[ParsedPaper] = []
    current_section: str | None = None
    current_paper: dict[str, object] | None = None

    for line in lines:
        if line.startswith("## "):
            if current_paper is not None:
                papers.append(_paper_from_dict(current_paper))
                current_paper = None
            current_section = line[3:].strip()
            continue
        if current_section == "Run Summary" and line.startswith("- **"):
            key, value = _parse_bold_bullet(line)
            if key:
                summary[key] = value
            continue
        if current_section == "Source Warnings" and line.startswith("- "):
            warnings.append(_normalize_source_warning(_redact_secrets(line[2:].strip())))
            continue
        if current_section in {"Highly Relevant", "Maybe Relevant"}:
            if line.startswith("### "):
                if current_paper is not None:
                    papers.append(_paper_from_dict(current_paper))
                title, url = _parse_heading_link(line[4:].strip())
                current_paper = {"title": _redact_secrets(title), "url": _redact_secrets(url) if url else url, "section": current_section}
                continue
            if current_paper is not None and line.startswith("- **"):
                key, value = _parse_bold_bullet(line)
                current_paper[key] = _redact_secrets(value)

    if current_paper is not None:
        papers.append(_paper_from_dict(current_paper))

    return ParsedDigest(
        date=date,
        summary=summary,
        source_warnings=warnings,
        papers=papers,
        digest_quality_warning_count=_digest_quality_count(report_dir / f"digest-quality-{date}.md"),
    )


def _date_from_title(title: str) -> str | None:
    match = re.search(r"(\d{4}-\d{2}-\d{2})", title)
    return match.group(1) if match else None


def _parse_bold_bullet(line: str) -> tuple[str | None, str]:
    match = re.match(r"- \*\*(.+?):\*\* ?(.*)", line)
    if not match:
        return None, ""
    return match.group(1), match.group(2).strip()


def _normalize_source_warning(warning: str) -> str:
    if "semantic_scholar" in warning and re.search(r"\b429\b|rate[- ]?limit", warning, flags=re.IGNORECASE):
        prefix = re.split(r":\s*Semantic Scholar", warning, maxsplit=1)[0]
        return f"{prefix}: Semantic Scholar returned HTTP 429. This can happen when query volume is high, even with an API key. The run continued with other sources."
    return warning


def _parse_heading_link(text: str) -> tuple[str, str | None]:
    match = re.match(r"\[(.+?)\]\((.+?)\)", text)
    if match:
        return match.group(1), match.group(2)
    return text, None


def _paper_from_dict(data: dict[str, object]) -> ParsedPaper:
    relevance = str(data.get("Relevance", "unknown (0/100)"))
    decision_match = re.match(r"([a-zA-Z_-]+)\s+\((.+?)\)", relevance)
    decision = decision_match.group(1) if decision_match else relevance
    score = decision_match.group(2) if decision_match else "unknown"
    tags = [tag.strip() for tag in str(data.get("Tags", "")).split(",") if tag.strip() and tag.strip() != "untagged"]
    return ParsedPaper(
        title=str(data.get("title", "")),
        url=data.get("url") if isinstance(data.get("url"), str) else None,
        authors=str(data.get("Authors", "Unknown authors")),
        date=str(data.get("Date", "unknown")),
        source=str(data.get("Source", "unknown")),
        decision=decision,
        score=score,
        reason=str(data.get("Reason", "")),
        tags=tags,
        abstract_summary=str(data.get("Abstract summary", "")),
        section=str(data.get("section", "Maybe Relevant")),
    )


def _digest_quality_count(path: Path) -> int:
    if not path.exists():
        return 0
    match = re.search(r"Likely false positives flagged:\s*(\d+)", path.read_text(encoding="utf-8"))
    return int(match.group(1)) if match else 0


#: C0 control characters other than tab, newline and carriage return. Bounded full-text
#: extraction emits NUL for glyphs pypdf cannot map -- mathematical symbols, mostly -- and
#: those bytes reach a published page through the quality evidence excerpts. A NUL in an
#: HTML file makes it non-text: `file` reports "data", Git treats it as binary, and a
#: browser may stop parsing at the first one. Nothing legitimate in this output needs them.
CONTROL_CHARACTERS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def _strip_control_characters(text: str) -> str:
    return CONTROL_CHARACTERS.sub("", text)


def _redact_secrets(text: str) -> str:
    patterns = [
        r"sk-[A-Za-z0-9_-]{20,}",
        r"sk-proj-[A-Za-z0-9_-]{20,}",
        r"gho_[A-Za-z0-9_]{20,}",
        r"ghp_[A-Za-z0-9_]{20,}",
        r"github_pat_[A-Za-z0-9_]{20,}",
    ]
    redacted = text
    for pattern in patterns:
        redacted = re.sub(pattern, "[REDACTED]", redacted)
    return redacted


def _date_part(value: str | None) -> str | None:
    if not value:
        return None
    match = re.search(r"\d{4}-\d{2}-\d{2}", value)
    return match.group(0) if match else None


def _site_build_time(value: datetime | str | None) -> datetime:
    if isinstance(value, datetime):
        if value.tzinfo is not None:
            value = value.astimezone(UTC).replace(tzinfo=None)
        return value.replace(microsecond=0)
    if isinstance(value, str):
        parsed = _datetime_value(value)
        if parsed:
            return parsed
    return datetime.now(UTC).replace(tzinfo=None, microsecond=0)


def _datetime_value(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
        # Dates alone do not establish a time of entry into a library.
        if "T" not in value and " " not in value:
            return None
        if parsed.tzinfo is not None:
            parsed = parsed.astimezone(UTC).replace(tzinfo=None)
        return parsed
    except ValueError:
        return None


def _first_seen_display(value: str | None) -> str:
    parsed = _datetime_value(value)
    if parsed:
        return parsed.strftime("%Y-%m-%d %H:%M")
    return _date_part(value) or "unknown"


def _json_list(value: str | None) -> list[str]:
    if not value:
        return []
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        return []
    return [str(item) for item in parsed] if isinstance(parsed, list) else []


def _ordered_unique(values: list[str | None]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for value in values:
        if not value:
            continue
        clean = str(value).strip()
        if clean and clean not in seen:
            seen.add(clean)
            result.append(clean)
    return result


def _initial_sources(row: sqlite3.Row, sightings: list[sqlite3.Row], arxiv_id: str | None = None) -> list[str]:
    inferred = ["arxiv"] if arxiv_id else []
    return _ordered_unique([str(row["source"])] + [str(sighting["source"]) for sighting in sightings] + inferred)


def _initial_source_ids(row: sqlite3.Row, sightings: list[sqlite3.Row], arxiv_id: str | None = None) -> dict[str, list[str]]:
    source_ids: dict[str, list[str]] = {}

    def add(source: str | None, value: str | None) -> None:
        if not source or not value:
            return
        source_ids[source] = _ordered_unique([*source_ids.get(source, []), value])

    add(str(row["source"]), str(row["source_id"]) if row["source_id"] else None)
    add("arxiv", str(row["arxiv_id"]) if row["arxiv_id"] else arxiv_id)
    add("semantic_scholar", str(row["semantic_scholar_id"]) if row["semantic_scholar_id"] else None)
    add("openalex", str(row["openalex_id"]) if row["openalex_id"] else None)
    for sighting in sightings:
        add(str(sighting["source"]), str(sighting["source_id"]) if sighting["source_id"] else None)
    return source_ids


def _initial_urls(row: sqlite3.Row, arxiv_id: str | None = None) -> list[str]:
    urls = [str(row["url"]) if row["url"] else None]
    if row["doi"]:
        urls.append(f"https://doi.org/{row['doi']}")
    if row["arxiv_id"] or arxiv_id:
        urls.append(f"https://arxiv.org/abs/{row['arxiv_id'] or arxiv_id}")
    if row["semantic_scholar_id"]:
        urls.append(f"https://www.semanticscholar.org/paper/{row['semantic_scholar_id']}")
    if row["openalex_id"]:
        openalex_id = str(row["openalex_id"])
        urls.append(openalex_id if openalex_id.startswith("http") else f"https://openalex.org/{openalex_id}")
    return _ordered_unique(urls)


def _normalized_title(title: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", title.lower())).strip()


def _infer_arxiv_id_from_text(value: str) -> str | None:
    doi_match = re.search(r"10\.48550/arxiv\.([0-9]{4}\.[0-9]{4,5}(?:v\d+)?)", value, flags=re.I)
    if doi_match:
        return normalize_arxiv_id(doi_match.group(1))
    url_match = re.search(r"arxiv\.org/(?:abs|pdf)/([^?#\s\"}]+)", value, flags=re.I)
    if url_match:
        return normalize_arxiv_id(url_match.group(1))
    return None


def _location_arxiv_id(raw: dict) -> str | None:
    # OpenAlex locations describe this work. Abstracts and references in the
    # very same raw record can contain identifiers belonging to other papers.
    for location in raw.get("locations") or []:
        if isinstance(location, dict):
            for field in ("landing_page_url", "pdf_url"):
                url = location.get(field) or ""
                if isinstance(url, str) and re.fullmatch(r"https?://(?:www\.)?arxiv\.org/(?:abs|pdf)/[^?#\s]+", url):
                    arxiv = _infer_arxiv_id_from_text(url)
                    if arxiv:
                        return arxiv
    return None


def _paper_year(paper: LibraryPaper) -> str:
    date_value = paper.publication_year or paper.published_date or paper.first_seen_date
    match = re.match(r"(\d{4})", date_value or "")
    return match.group(1) if match else ""


def _merge_key(paper: LibraryPaper) -> str:
    normalized = _normalized_title(paper.title)
    if len(normalized) > 12:
        return f"title:{normalized}"
    first_author = _normalized_title(paper.authors[0]) if paper.authors else ""
    return f"title-author-year:{normalized}:{first_author}:{_paper_year(paper)}"


def _merge_dashboard_duplicates(papers: list[LibraryPaper]) -> list[LibraryPaper]:
    merged: dict[str, LibraryPaper] = {}
    for paper in papers:
        key = _merge_key(paper)
        if key not in merged:
            merged[key] = _with_aggregates(paper)
            continue
        merged[key] = _merge_two_papers(merged[key], paper)
    return sorted(
        merged.values(),
        key=lambda paper: (
            _latest_relevant_date(paper) or "",
            paper.score,
            paper.title.lower(),
        ),
        reverse=True,
    )


def _enrich_library_dates(papers: list[LibraryPaper]) -> list[LibraryPaper]:
    http = HttpClient(retries=1, pause_seconds=0.1)
    cache: dict[str, tuple[str | None, str | None]] = {}
    enriched: list[LibraryPaper] = []
    for paper in papers:
        candidate = _paper_to_candidate(paper)
        diagnostics = DateEnrichmentDiagnostics()
        enriched_candidate = enrich_candidate_publication_date(candidate, http=http, diagnostics=diagnostics)
        if enriched_candidate.published_date and (
            enriched_candidate.published_date != paper.published_date
            or enriched_candidate.publication_date_source != paper.publication_date_source
        ):
            enriched.append(_paper_with_candidate_date(paper, enriched_candidate, diagnostics.warnings))
            continue
        if _publication_precision(paper) != "year" or not paper.arxiv_id:
            if diagnostics.warnings:
                enriched.append(LibraryPaper(**{**paper.__dict__, "metadata_warnings": [*paper.metadata_warnings, *diagnostics.warnings]}))
            else:
                enriched.append(paper)
            continue
        if paper.arxiv_id not in cache:
            cache[paper.arxiv_id] = _fetch_arxiv_publication_date(paper.arxiv_id, http)
        published_date, updated_date = cache[paper.arxiv_id]
        if not published_date:
            enriched.append(LibraryPaper(**{**paper.__dict__, "metadata_warnings": [*paper.metadata_warnings, *diagnostics.warnings]}))
            continue
        enriched.append(
            LibraryPaper(
                **{
                    **paper.__dict__,
                    "original_publication": earliest_publication(paper.original_publication, reliable_publication(published_date, "arxiv")),
                    "published_date": published_date,
                    "publication_year": _paper_year_from_value(published_date) or paper.publication_year,
                    "publication_date_precision": "day",
                    "publication_date_source": "arxiv",
                    "publication_date_confidence": "high",
                    "last_seen_at": paper.last_seen_at,
                    "alternate_urls": _ordered_unique([*paper.alternate_urls, f"https://arxiv.org/abs/{paper.arxiv_id}"]),
                    "sources": _ordered_unique([*paper.sources, "arxiv"]),
                    "source_ids": _merge_source_ids(paper.source_ids, {"arxiv": [paper.arxiv_id]}),
                    "screening_abstract": paper.screening_abstract,
                    "metadata_warnings": [*paper.metadata_warnings, *diagnostics.warnings],
                }
            )
        )
    return enriched


def _paper_to_candidate(paper: LibraryPaper) -> PaperCandidate:
    return PaperCandidate(
        title=paper.title,
        authors=paper.authors,
        abstract=paper.screening_abstract or paper.abstract_summary,
        source=paper.source,
        source_id=paper.source_id or paper.canonical_id,
        doi=paper.doi,
        arxiv_id=paper.arxiv_id,
        semantic_scholar_id=paper.semantic_scholar_id,
        openalex_id=paper.openalex_id,
        url=paper.url,
        published_date=paper.published_date,
        publication_year=paper.publication_year,
        publication_date_precision=paper.publication_date_precision,
        publication_date_source=paper.publication_date_source,
        publication_date_confidence=paper.publication_date_confidence,
        raw={},
    )


def _paper_with_candidate_date(paper: LibraryPaper, candidate: PaperCandidate, warnings: list[str]) -> LibraryPaper:
    alternate_urls = paper.alternate_urls
    if candidate.doi:
        alternate_urls = _ordered_unique([*alternate_urls, f"https://doi.org/{candidate.doi}"])
    sources = paper.sources
    if candidate.publication_date_source == "ssrn":
        sources = _ordered_unique([*sources, "ssrn"])
    return LibraryPaper(
        **{
            **paper.__dict__,
            "doi": candidate.doi or paper.doi,
            "original_publication": earliest_publication(paper.original_publication, reliable_publication(
                candidate.published_date, candidate.publication_date_source, candidate.publication_date_confidence)),
            "published_date": candidate.published_date,
            "publication_year": candidate.publication_year,
            "publication_date_precision": candidate.publication_date_precision,
            "publication_date_source": candidate.publication_date_source,
            "publication_date_confidence": candidate.publication_date_confidence,
            "alternate_urls": alternate_urls,
            "sources": sources,
            "metadata_warnings": [*paper.metadata_warnings, *warnings],
        }
    )


def _fetch_arxiv_publication_date(arxiv_id: str, http: HttpClient) -> tuple[str | None, str | None]:
    try:
        payload = http.get_text("https://export.arxiv.org/api/query", params={"id_list": arxiv_id, "max_results": 1})
        papers = parse_arxiv_feed(payload)
    except Exception:
        return None, None
    match = next((paper for paper in papers if paper.arxiv_id == arxiv_id), None)
    if not match or match.publication_date_precision != "day":
        return None, None
    return match.published_date, match.updated_date


def _sort_latest_relevant(papers: list[LibraryPaper]) -> list[LibraryPaper]:
    return sorted(papers, key=_latest_relevant_sort_key)


def _sort_recommended(papers: list[LibraryPaper]) -> list[LibraryPaper]:
    return _sort_latest_relevant(papers)


def _latest_relevant_sort_key(paper: LibraryPaper) -> tuple[object, ...]:
    return (
        0 if paper.is_new else 1,
        0 if paper.decision == "relevant" else 1,
        1 if paper.quality_downranked else 0,
        _latest_relevant_date_bucket(paper),
        _reverse_date_sort_value(_latest_relevant_date(paper)),
        -(paper.combined_rank_score or 0),
        -paper.score,
        paper.title.lower(),
    )


def _recommended_sort_key(paper: LibraryPaper) -> tuple[object, ...]:
    return _latest_relevant_sort_key(paper)


def _latest_relevant_date(paper: LibraryPaper) -> str | None:
    return effective_sort_date(
        paper.published_date,
        _publication_precision(paper),
        paper.first_seen_date,
        paper.future_date,
    )


def _latest_relevant_date_bucket(paper: LibraryPaper) -> int:
    if paper.future_date:
        return 2
    if precision_rank(_publication_precision(paper)) >= precision_rank("month"):
        return 0
    return 1


def _reverse_date_sort_value(value: str | None) -> int:
    parsed = _date_ordinal(sort_date_value(value, publication_date(value, None).precision))
    return -parsed if parsed is not None else 0


def _date_ordinal(value: str | None) -> int | None:
    date_value = _date_part(value)
    if not date_value:
        return None
    try:
        return date.fromisoformat(date_value).toordinal()
    except ValueError:
        return None


def _is_future_date(published_date: str | None, build_date: str) -> bool:
    published_meta = publication_date(published_date, None)
    published = _date_ordinal(sort_date_value(published_meta.value, published_meta.precision))
    built = _date_ordinal(build_date)
    return bool(published is not None and built is not None and published > built)


def _mark_new_papers(papers: list[LibraryPaper], build_time: datetime, fallback_date: str) -> list[LibraryPaper]:
    return [
        LibraryPaper(
            **{
                **paper.__dict__,
                "is_new": _is_new_since_first_seen(paper.first_seen_at, build_time, fallback_date),
            }
        )
        for paper in papers
    ]


def _is_new_since_first_seen(first_seen_at: str | None, build_time: datetime, fallback_date: str) -> bool:
    build_time = _site_build_time(build_time)
    first_seen_time = _datetime_value(first_seen_at)
    if first_seen_time:
        age = build_time - first_seen_time
        return timedelta(0) <= age <= timedelta(hours=24)
    return False


def _apply_curation(
    papers: list[LibraryPaper],
    curation: CurationConfig,
    build_date: str,
    relevance_profile: str = "agent_memory",
) -> list[LibraryPaper]:
    curated: list[LibraryPaper] = []
    for paper in papers:
        if _matching_rule(paper, curation.excluded):
            continue
        pinned_rule = _matching_rule(paper, curation.pinned)
        override_rule = _matching_rule(paper, curation.overrides)
        date_override = _matching_date_override(paper, curation.date_overrides)
        updated = paper
        if override_rule:
            updated = _apply_override(updated, override_rule)
        if date_override:
            updated = _apply_date_override(updated, date_override)
        if pinned_rule:
            updated = LibraryPaper(
                **{
                    **updated.__dict__,
                    "pinned": True,
                    "research_note": pinned_rule.note or updated.research_note,
                    "review_status": pinned_rule.review_status or updated.review_status,
                }
            )
        updated = LibraryPaper(
            **{
                **updated.__dict__,
                "future_date": _is_future_date(updated.published_date, build_date),
                "relevance_label": _relevance_label(updated, relevance_profile=relevance_profile),
            }
        )
        curated.append(updated)
    return curated


def _apply_quality_presentation(papers: list[LibraryPaper], config: QualityConfig) -> list[LibraryPaper]:
    # Admission is mandatory even if enrichment is disabled. Preserve every
    # record for exports/cards and separate accepted and pending reading views.
    presented = []
    for paper in papers:
        publication = publication_status(_paper_to_candidate(paper))
        presented.append(LibraryPaper(**{
            **paper.__dict__,
            "publication_status": paper.publication_status if paper.publication_status != "unknown" else publication.status,
            "publication_status_evidence": paper.publication_status_evidence if paper.publication_status != "unknown" else publication.evidence,
            "combined_rank_score": paper.score / 100,
            "quality_downranked": False,
        }))
    return presented


def _main_library(paper: LibraryPaper) -> bool:
    return (paper.decision == "relevant" and paper.quality_status == "pass"
            and not paper.quality_suppressed and not paper.quality_earlier_revision)


def _review_candidate(paper: LibraryPaper) -> bool:
    return paper.decision in {"relevant", "maybe"} and paper.quality_status != "insufficient" and not paper.quality_suppressed and not _main_library(paper)


def _library_quality_assessment(paper: LibraryPaper, config: QualityConfig) -> QualityAssessment | None:
    if not paper.quality_recommendation:
        return None
    return QualityAssessment(
        canonical_id=paper.canonical_id,
        overall_quality_score=paper.quality_score,
        confidence=paper.quality_confidence or "low",
        recommendation=paper.quality_recommendation,
        paper_type=paper.quality_paper_type or "unclear",
        assessment_scope=paper.quality_scope or "metadata_only",
        assessment_version=paper.quality_assessment_version or config.assessment.version,
        rubric_version=paper.quality_rubric_version or config.assessment.rubric_version,
        assessor_type=paper.quality_assessor_type or "deterministic",
        assessor_model=paper.quality_assessor_model,
        source_content_hash=paper.quality_source_content_hash or "site",
        assessed_at=paper.quality_assessed_at or "unknown",
        dimension_scores=paper.quality_dimension_scores,
        positive_signals=paper.quality_strengths,
        concerns=paper.quality_concerns,
        evidence=[QualityEvidence.from_dict(item) for item in paper.quality_evidence],
        missing_information=paper.quality_missing_information,
        concise_summary=paper.quality_summary or "",
        applied_score_cap=paper.quality_applied_score_cap,
        applied_score_cap_reason=paper.quality_applied_score_cap_reason,
    )


def _matching_date_override(paper: LibraryPaper, overrides: list[DateOverride]) -> DateOverride | None:
    normalized = _normalized_title(paper.title)
    for override in overrides:
        if override.canonical_id and override.canonical_id == paper.canonical_id:
            return override
        if override.doi and paper.doi and override.doi.lower() == paper.doi.lower():
            return override
        if override.title and _normalized_title(override.title) == normalized:
            return override
    return None


def _apply_date_override(paper: LibraryPaper, override: DateOverride) -> LibraryPaper:
    published = publication_date(override.publication_date, override.publication_date_source or "manual", paper.publication_year)
    return LibraryPaper(
        **{
            **paper.__dict__,
            "original_publication": earliest_publication(paper.original_publication, reliable_publication(
                published.value, published.source, override.publication_date_confidence)),
            "published_date": published.value or paper.published_date,
            "publication_year": published.year or paper.publication_year,
            "publication_date_precision": override.publication_date_precision or published.precision,
            "publication_date_source": override.publication_date_source or published.source or paper.publication_date_source,
            "publication_date_confidence": override.publication_date_confidence or paper.publication_date_confidence,
            "research_note": paper.research_note or override.note,
        }
    )


def _refresh_rule_classifications(papers: list[LibraryPaper], relevance_profile: str = "agent_memory") -> list[LibraryPaper]:
    refreshed: list[LibraryPaper] = []
    for paper in papers:
        candidate = PaperCandidate(
            title=paper.title,
            authors=paper.authors,
            abstract=paper.screening_abstract or paper.abstract_summary,
            source=paper.source,
            source_id=paper.source_id or paper.canonical_id,
            doi=paper.doi,
            arxiv_id=paper.arxiv_id,
            semantic_scholar_id=paper.semantic_scholar_id,
            openalex_id=paper.openalex_id,
            url=paper.url,
            published_date=paper.published_date,
            publication_year=paper.publication_year,
            publication_date_precision=paper.publication_date_precision,
            publication_date_source=paper.publication_date_source,
            raw={},
        )
        classification = classify_with_rules(candidate, profile=relevance_profile)
        if paper.research_topics:
            classification = replace(classification, decision="relevant",
                                     score=max(classification.score, paper.research_score),
                                     reason="Research topics: " + ", ".join(paper.research_topics),
                                     tags=list(dict.fromkeys([*paper.research_topics, *classification.tags])))
        refreshed.append(
            LibraryPaper(
                **{
                    **paper.__dict__,
                    "abstract_summary": classification.abstract_summary or paper.abstract_summary,
                    "reason": classification.reason,
                    "score": classification.score,
                    "decision": classification.decision,
                    "tags": classification.tags,
                }
            )
        )
    return refreshed


def _apply_override(paper: LibraryPaper, rule: CurationRule) -> LibraryPaper:
    decision = paper.decision
    if rule.decision:
        decision = "relevant" if rule.decision in {"highly_relevant", "relevant"} else rule.decision
    tags = _ordered_unique([*(rule.tags or []), *paper.tags]) if rule.tags else paper.tags
    manual_quality_score = rule.quality_score_override if rule.quality_score_override is not None else paper.quality_score
    manual_quality_recommendation = rule.quality_recommendation_override or paper.quality_recommendation
    if rule.quality_score_override is not None and not rule.quality_recommendation_override:
        manual_quality_recommendation = recommendation_for_score(rule.quality_score_override, paper.quality_confidence or "high")
    return LibraryPaper(
        **{
            **paper.__dict__,
            "decision": decision,
            "score": rule.score if rule.score is not None else paper.score,
            "tags": tags,
            "reason": rule.reason or paper.reason,
            "research_note": rule.note or paper.research_note,
            "review_status": rule.review_status or paper.review_status,
            "quality_score": manual_quality_score,
            "quality_recommendation": manual_quality_recommendation,
            "quality_note": rule.quality_note or paper.quality_note,
            "quality_manual_override": bool(
                rule.quality_score_override is not None
                or rule.quality_recommendation_override
                or rule.quality_note
                or rule.suppress_for_quality
                or rule.include_despite_quality
            ),
            "quality_assessor_type": "manual_override" if (rule.quality_score_override is not None or rule.quality_recommendation_override) else paper.quality_assessor_type,
            "quality_confidence": (paper.quality_confidence or "high") if (rule.quality_score_override is not None or rule.quality_recommendation_override) else paper.quality_confidence,
            "quality_scope": (paper.quality_scope or "metadata_only") if (rule.quality_score_override is not None or rule.quality_recommendation_override) else paper.quality_scope,
            "include_despite_quality": rule.include_despite_quality,
            "quality_suppressed": rule.suppress_for_quality or paper.quality_suppressed,
        }
    )


def _matching_rule(paper: LibraryPaper, rules: list[CurationRule]) -> CurationRule | None:
    normalized = _normalized_title(paper.title)
    for rule in rules:
        if rule.canonical_id and rule.canonical_id == paper.canonical_id:
            return rule
        if rule.title and _normalized_title(rule.title) == normalized:
            return rule
    return None


def _load_curation(path: Path) -> CurationConfig:
    if not path.exists():
        return CurationConfig()
    sections = _parse_curation_yaml(path.read_text(encoding="utf-8"))
    return CurationConfig(
        pinned=[_curation_rule(item) for item in sections.get("pinned", [])],
        overrides=[_curation_rule(item) for item in sections.get("overrides", [])],
        excluded=[_curation_rule(item) for item in sections.get("excluded", [])],
        date_overrides=[_date_override(item) for item in sections.get("date_overrides", [])],
    )


def _parse_curation_yaml(text: str) -> dict[str, list[dict[str, object]]]:
    return parse_curation_sections(text)


def _clean_yaml_value(value: object) -> str:
    return str(value).strip().strip('"').strip("'")


def _curation_rule(item: dict[str, object]) -> CurationRule:
    score_value = item.get("score")
    try:
        score = int(str(score_value)) if score_value not in {None, ""} else None
    except ValueError:
        score = None
    quality_score_value = item.get("quality_score_override")
    try:
        quality_score = int(str(quality_score_value)) if quality_score_value not in {None, ""} else None
    except ValueError:
        quality_score = None
    tags_value = item.get("tags", [])
    tags = [_redact_secrets(str(tag)) for tag in tags_value] if isinstance(tags_value, list) else []
    return CurationRule(
        title=_redact_secrets(str(item["title"])) if item.get("title") else None,
        canonical_id=_redact_secrets(str(item["canonical_id"])) if item.get("canonical_id") else None,
        note=_redact_secrets(str(item["note"])) if item.get("note") else None,
        decision=_redact_secrets(str(item["decision"])) if item.get("decision") else None,
        score=score,
        tags=tags,
        review_status=_redact_secrets(str(item["review_status"])) if item.get("review_status") else None,
        reason=_redact_secrets(str(item["reason"])) if item.get("reason") else None,
        quality_score_override=quality_score,
        quality_recommendation_override=_redact_secrets(str(item["quality_recommendation_override"])) if item.get("quality_recommendation_override") else None,
        quality_note=_redact_secrets(str(item["quality_note"])) if item.get("quality_note") else None,
        include_despite_quality=_yaml_bool(item.get("include_despite_quality")),
        suppress_for_quality=_yaml_bool(item.get("suppress_for_quality")),
    )


def _yaml_bool(value: object) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "on"}


def _date_override(item: dict[str, object]) -> DateOverride:
    return DateOverride(
        title=_redact_secrets(str(item["title"])) if item.get("title") else None,
        canonical_id=_redact_secrets(str(item["canonical_id"])) if item.get("canonical_id") else None,
        doi=_redact_secrets(str(item["doi"])) if item.get("doi") else None,
        publication_date=_redact_secrets(str(item["publication_date"])) if item.get("publication_date") else None,
        publication_date_precision=_redact_secrets(str(item["publication_date_precision"])) if item.get("publication_date_precision") else None,
        publication_date_source=_redact_secrets(str(item["publication_date_source"])) if item.get("publication_date_source") else None,
        publication_date_confidence=_redact_secrets(str(item["publication_date_confidence"])) if item.get("publication_date_confidence") else None,
        display_label=_redact_secrets(str(item["display_label"])) if item.get("display_label") else None,
        note=_redact_secrets(str(item["note"])) if item.get("note") else None,
    )


def _relevance_label(paper: LibraryPaper, relevance_profile: str = "agent_memory") -> str:
    if paper.research_topics:
        return ", ".join(paper.research_topics)
    tags = set(paper.tags)
    text = " ".join([paper.title, paper.reason, paper.abstract_summary, " ".join(paper.tags)]).lower()
    if relevance_profile == "engram":
        return {"relevant": "Engram / conditional-memory study", "maybe": "Adjacent learned-memory review candidate"}.get(paper.decision, "Peripheral or excluded memory topic")
    if relevance_profile == "computer_vision":
        if paper.decision == "maybe":
            return "Vision-adjacent review candidate"
        if paper.decision == "irrelevant":
            return "Peripheral or excluded vision topic"
        if "yolo" in tags or "yolo" in text:
            return "YOLO / real-time detection"
        if "detr" in tags or "detr" in text:
            return "DETR-family detection"
        if "object-detection" in tags or "object detect" in text:
            return "Object detection"
        if "segmentation" in tags or "segmentation" in text:
            return "Segmentation"
        if "tracking" in tags or "tracking" in text:
            return "Tracking"
        if "pose" in tags or "pose estimation" in text or "keypoint" in text:
            return "Pose / keypoints"
        if {"vision-transformer", "backbone", "visual-representation"} & tags:
            return "Backbone / visual representation"
        if {"3d-vision", "depth"} & tags:
            return "3D / depth"
        if {"efficient-vision", "edge-deployment"} & tags:
            return "Efficient / deployment"
        if "vision-language" in tags:
            return "Vision-language"
        return "Computer vision review topic"
    if relevance_profile == "deep_research":
        if paper.decision == "maybe":
            return "Research-adjacent review candidate"
        if paper.decision == "irrelevant":
            return "Peripheral or excluded research topic"
        if "ai-scientist" in tags or "ai scientist" in text or "scientific discovery" in text:
            return "AI scientist / discovery system"
        if "benchmark" in tags or "evaluation" in text or "benchmark" in text:
            return "Research-agent benchmark/evaluation"
        if "citation-grounding" in tags or "citation" in text or "evidence-ground" in text or "source-grounded" in text:
            return "Source-grounded research workflow"
        if "multi-agent-research" in tags or "multi-agent research" in text:
            return "Multi-agent research workflow"
        if "deep-research-agents" in tags or "autonomous research" in text or "deep research agent" in text:
            return "Autonomous research agent workflow"
        if paper.decision == "maybe":
            return "Research-adjacent review candidate"
        return "Deep research review topic"
    if "benchmark" in tags or "evaluation" in text or "benchmark" in text:
        return "Memory benchmark/evaluation"
    if {"memory-policy", "procedural-memory"} & tags or "write" in text or "read" in text or "retrieval policy" in text or "architecture" in text:
        return "Memory architecture or policy"
    if "deep-research" in tags or "deep research" in text or "literature review" in text:
        return "Deep research agent relevance"
    if "parametric-memory" in tags or "engram" in text or "parametric" in text:
        return "Parametric/Engram-style memory"
    if paper.decision == "relevant" and ("agent-memory" in tags or "memory" in text and "agent" in text):
        return "Core agent-memory paper"
    return "Peripheral review candidate"


def _feed_identities(paper: LibraryPaper) -> tuple[str, ...]:
    from paper_scout.batch_population import identities
    return paper.feed_identities or identities(paper.canonical_id, doi=paper.doi, arxiv_id=paper.arxiv_id,
        openalex_id=paper.openalex_id, semantic_scholar_id=paper.semantic_scholar_id, url=paper.url)


def _with_aggregates(paper: LibraryPaper) -> LibraryPaper:
    sources = _ordered_unique([paper.source, *paper.sources])
    source_ids = _merge_source_ids(paper.source_ids, {paper.source: _ordered_unique([paper.source_id])})
    alternate_urls = _ordered_unique([paper.url, *paper.alternate_urls])
    return LibraryPaper(**{**paper.__dict__, "sources": sources, "source_ids": source_ids, "alternate_urls": alternate_urls})


def _merge_two_papers(left: LibraryPaper, right: LibraryPaper) -> LibraryPaper:
    right = _with_aggregates(right)
    best = left if left.score >= right.score else right
    best_date = _best_publication_metadata(left, right)
    sources = _ordered_unique([*left.sources, left.source, *right.sources, right.source])
    source_ids = _merge_source_ids(left.source_ids, right.source_ids)
    alternate_urls = _ordered_unique([left.url, right.url, *left.alternate_urls, *right.alternate_urls])
    tags = _ordered_unique([*left.tags, *right.tags])
    first_seen_at = _min_date_value(left.first_seen_at, right.first_seen_at)
    last_seen_at = _max_date_value(left.last_seen_at, right.last_seen_at)
    notified_at = _min_date_value(left.notified_at, right.notified_at)
    notified_date = _min_date_value(left.notified_date, right.notified_date)
    decision = "relevant" if "relevant" in {left.decision, right.decision} else best.decision
    # Bibliographic richness/relevance must not erase an existing assessment when a
    # source alias wins the metadata merge. Preserve the newest completed decision,
    # including an inconclusive or insufficient one; do not cherry-pick passes.
    def assessment_order(paper: LibraryPaper) -> tuple[bool, datetime]:
        completed = is_completed_scientific_assessment({
            "assessor_type": paper.quality_assessor_type,
            "assessment_scope": paper.quality_scope,
            "execution": paper.quality_promotion,
            "quality_status": paper.quality_status,
        })
        return completed, _datetime_value(paper.quality_assessed_at) or datetime.min

    # A title-only duplicate can describe a different paper. Only strong aliases
    # can transfer a scientific or technical decision to the metadata owner.
    left_ids, right_ids = set(_feed_identities(left)), set(_feed_identities(right))
    same_manuscript = bool(left_ids & right_ids)
    assessed = max((left, right), key=assessment_order) if same_manuscript else best
    quality_fields = {key: value for key, value in assessed.__dict__.items()
                      if key.startswith("quality_")}
    quality_fields["quality_suppressed"] = left.quality_suppressed or right.quality_suppressed
    return replace(
        best,
        **quality_fields,
        original_publication=earliest_publication(left.original_publication, right.original_publication)
            if same_manuscript else best.original_publication,
        feed_identities=tuple(sorted(left_ids | right_ids)) if same_manuscript else _feed_identities(best),
        canonical_id=best.canonical_id,
        title=best.title,
        authors=best.authors or left.authors or right.authors,
        abstract_summary=best.abstract_summary,
        reason=best.reason,
        score=max(left.score, right.score),
        decision=decision,
        tags=tags,
        research_topics=_ordered_unique(left.research_topics + right.research_topics),
        research_score=max(left.research_score, right.research_score),
        source=best.source,
        source_id=best.source_id,
        doi=best.doi or left.doi or right.doi,
        arxiv_id=best.arxiv_id or left.arxiv_id or right.arxiv_id,
        semantic_scholar_id=best.semantic_scholar_id or left.semantic_scholar_id or right.semantic_scholar_id,
        openalex_id=best.openalex_id or left.openalex_id or right.openalex_id,
        url=best.url or left.url or right.url or (alternate_urls[0] if alternate_urls else None),
        published_date=best_date.value,
        updated_date=(_max_date_value(left.updated_date, right.updated_date)
                      if left.source == right.source else best.updated_date),
        first_seen_at=first_seen_at,
        last_seen_at=last_seen_at,
        notified_at=notified_at,
        notified_date=notified_date,
        publication_year=best_date.year,
        publication_date_precision=best_date.precision,
        publication_date_source=best_date.source,
        publication_date_confidence=_best_publication_confidence(left, right, best_date.source),
        appeared_in_latest_run=left.appeared_in_latest_run or right.appeared_in_latest_run,
        newly_discovered_in_latest_run=left.newly_discovered_in_latest_run or right.newly_discovered_in_latest_run,
        sources=sources,
        source_ids=source_ids,
        alternate_urls=alternate_urls,
        screening_abstract=best.screening_abstract or left.screening_abstract or right.screening_abstract,
        metadata_warnings=[*left.metadata_warnings, *right.metadata_warnings],
    )


def _best_publication_metadata(left: LibraryPaper, right: LibraryPaper):
    left_date = publication_date(left.published_date, left.publication_date_source, left.publication_year)
    right_date = publication_date(right.published_date, right.publication_date_source, right.publication_year)
    if precision_rank(right_date.precision) > precision_rank(left_date.precision):
        return right_date
    return left_date


def _best_publication_confidence(left: LibraryPaper, right: LibraryPaper, source: str | None) -> str | None:
    if source == right.publication_date_source:
        return right.publication_date_confidence
    if source == left.publication_date_source:
        return left.publication_date_confidence
    return left.publication_date_confidence or right.publication_date_confidence


def _merge_source_ids(*groups: dict[str, list[str]]) -> dict[str, list[str]]:
    merged: dict[str, list[str]] = {}
    for group in groups:
        for source, values in group.items():
            merged[source] = _ordered_unique([*merged.get(source, []), *values])
    return {source: values for source, values in merged.items() if values}


def _min_date_value(left: str | None, right: str | None) -> str | None:
    values = [value for value in [left, right] if value]
    return min(values) if values else None


def _max_date_value(left: str | None, right: str | None) -> str | None:
    values = [value for value in [left, right] if value]
    return max(values) if values else None


def _load_library_papers(state_path: Path) -> list[LibraryPaper]:
    if not state_path.exists():
        return []
    # closing(), not the bare connection context manager: that one commits but never
    # closes, so the handle survives until the garbage collector runs and surfaces as a
    # leaked connection in an unrelated test.
    with closing(sqlite3.connect(state_path)) as db:
        db.row_factory = sqlite3.Row
        _ensure_site_column(db, "publication_year", "TEXT")
        _ensure_site_column(db, "publication_date_precision", "TEXT")
        _ensure_site_column(db, "publication_date_source", "TEXT")
        _ensure_site_column(db, "publication_date_confidence", "TEXT")
        has_quality = _site_table_exists(db, "paper_quality_assessments")
        has_suppressions = _site_table_exists(db, "quality_suppressions")
        latest_run = db.execute("SELECT id, started_at FROM runs ORDER BY id DESC LIMIT 1").fetchone()
        latest_run_id = int(latest_run["id"]) if latest_run else None
        latest_started_at = str(latest_run["started_at"]) if latest_run else None
        latest_keys: set[str] = set()
        if latest_run_id is not None:
            latest_keys = {
                str(row["canonical_key"])
                for row in db.execute("SELECT DISTINCT canonical_key FROM sightings WHERE run_id = ?", (latest_run_id,)).fetchall()
            }
        # A newer transport failure cannot supersede a completed manuscript judgment.
        quality_history = {}
        from paper_scout.revisions import previous_manuscripts
        previous_versions = previous_manuscripts(db) if has_quality else set()
        if has_quality:
            for qrow in db.execute("SELECT canonical_id,payload_json FROM paper_quality_assessments ORDER BY assessed_at,id"):
                quality = _site_quality_assessment(qrow["payload_json"])
                key = qrow["canonical_id"]
                if quality is None or quality.canonical_id != key:
                    continue
                prior = quality_history.get(key)
                if (prior is None or is_completed_scientific_assessment(quality)
                        or not is_completed_scientific_assessment(prior)):
                    quality_history[key] = quality
        suppression_select = "CASE WHEN qs.canonical_key IS NULL THEN 0 ELSE 1 END AS quality_suppressed" if has_suppressions else "0 AS quality_suppressed"
        suppression_join = "LEFT JOIN quality_suppressions qs ON qs.canonical_key = p.canonical_key AND qs.active = 1" if has_suppressions else ""
        broad_clause = "OR p.broad_ai=1" if "broad_ai" in {r[1] for r in db.execute("PRAGMA table_info(papers)")} else ""
        from paper_scout.early_arxiv import matches
        early = matches(db)
        if early:
            broad_clause += " OR p.canonical_key IN (SELECT value FROM json_each(?))"
        rows = db.execute(
            f"""
            SELECT p.*, n.digest_date, n.notified_at, {suppression_select}
            FROM papers p
            LEFT JOIN notifications n ON n.canonical_key = p.canonical_key
            {suppression_join}
            WHERE p.relevance_decision IN ('relevant', 'maybe') {broad_clause}
            ORDER BY
              CASE WHEN p.published_date IS NULL OR p.published_date = '' THEN 1 ELSE 0 END,
              p.published_date DESC,
              p.first_seen_at DESC,
              p.relevance_score DESC
            """, (json.dumps(list(early)),) if early else ()
        ).fetchall()
        sighting_rows = db.execute(
            "SELECT canonical_key, source, source_id FROM sightings ORDER BY id"
        ).fetchall()

    sightings_by_key: dict[str, list[sqlite3.Row]] = {}
    for sighting in sighting_rows:
        sightings_by_key.setdefault(str(sighting["canonical_key"]), []).append(sighting)
    papers: list[LibraryPaper] = []
    for row in rows:
        canonical_id = str(row["canonical_key"])
        topics, topic_score = early.get(canonical_id, (
            _json_list(row["research_topics"]) if "research_topics" in row.keys() else [],
            (row["research_score"] or 0) if "research_score" in row.keys() else 0))
        row_sightings = sightings_by_key.get(canonical_id, [])
        first_seen_at = str(row["first_seen_at"]) if row["first_seen_at"] else None
        appeared_in_latest_run = canonical_id in latest_keys
        newly_discovered = appeared_in_latest_run and bool(latest_started_at and first_seen_at and first_seen_at >= latest_started_at)
        doi = _redact_secrets(str(row["doi"])) if row["doi"] else None
        url = _redact_secrets(str(row["url"])) if row["url"] else None
        raw = json.loads(row["raw_json"] or "{}")
        arxiv_id = (_redact_secrets(str(row["arxiv_id"])) if row["arxiv_id"] else
                    _infer_arxiv_id_from_text(" ".join([doi or "", url or "", canonical_id])) or _location_arxiv_id(raw))
        sources = _initial_sources(row, row_sightings, arxiv_id)
        source_ids = _initial_source_ids(row, row_sightings, arxiv_id)
        alternate_urls = _initial_urls(row, arxiv_id)
        quality = quality_history.get(canonical_id)
        withheld = _withheld_scientific_decision(quality)
        if withheld is not None:
            quality = None
        unassessed_rationale = withheld or "Scientific quality has not yet been assessed."
        unassessed_uncertainty = ("No valid scientific promotion decision is published for this paper."
                                  if withheld else "Manuscript evidence has not been reviewed.")
        publication = publication_status(PaperCandidate(str(row["title"]), [], "", str(row["source"]), str(row["source_id"]),
            doi=doi, arxiv_id=arxiv_id, url=url, raw=raw))
        papers.append(
            LibraryPaper(
                canonical_id=_redact_secrets(canonical_id),
                title=_redact_secrets(str(row["title"])),
                authors=[_redact_secrets(author) for author in _json_list(row["authors_json"])],
                abstract_summary=_redact_secrets(str(row["abstract_summary"] or row["abstract"] or "")),
                research_topics=topics,
                research_score=topic_score,
                screening_abstract=_redact_secrets(str(row["abstract"] or row["abstract_summary"] or "")),
                reason=_redact_secrets(str(row["relevance_reason"] or "")),
                score=int(row["relevance_score"]),
                decision=str(row["relevance_decision"]),
                tags=[_redact_secrets(tag) for tag in _json_list(row["tags_json"])],
                source=str(row["source"]),
                source_id=_redact_secrets(str(row["source_id"])) if row["source_id"] else None,
                doi=doi,
                arxiv_id=arxiv_id,
                semantic_scholar_id=_redact_secrets(str(row["semantic_scholar_id"])) if row["semantic_scholar_id"] else None,
                openalex_id=_redact_secrets(str(row["openalex_id"])) if row["openalex_id"] else None,
                url=url,
                original_publication=earliest_publication(
                    row["original_publication"] if "original_publication" in row.keys() else None,
                    reliable_publication(row["published_date"], row["publication_date_source"] or row["source"],
                                         row["publication_date_confidence"])),
                published_date=str(row["published_date"]) if row["published_date"] else None,
                updated_date=str(row["updated_date"]) if "updated_date" in row.keys() and row["updated_date"] else None,
                first_seen_at=first_seen_at,
                last_seen_at=str(row["last_seen_at"]) if row["last_seen_at"] else None,
                notified_at=str(row["notified_at"]) if row["notified_at"] else None,
                notified_date=str(row["digest_date"]) if row["digest_date"] else None,
                publication_year=str(row["publication_year"]) if row["publication_year"] else _paper_year_from_value(row["published_date"]),
                publication_date_precision=str(row["publication_date_precision"]) if row["publication_date_precision"] else publication_date(row["published_date"], None).precision,
                publication_date_source=str(row["publication_date_source"]) if row["publication_date_source"] else str(row["source"]),
                publication_date_confidence=str(row["publication_date_confidence"]) if row["publication_date_confidence"] else _date_confidence(str(row["publication_date_precision"]) if row["publication_date_precision"] else None, str(row["publication_date_source"]) if row["publication_date_source"] else str(row["source"])),
                appeared_in_latest_run=appeared_in_latest_run,
                newly_discovered_in_latest_run=newly_discovered,
                sources=sources,
                source_ids=source_ids,
                alternate_urls=alternate_urls,
                quality_status=quality.quality_status if quality else "not_assessed",
                quality_rationale=quality.quality_rationale if quality else unassessed_rationale,
                quality_uncertainty=quality.quality_uncertainty if quality else unassessed_uncertainty,
                # QualityAssessment replays the complete private receipt on read.
                quality_verified_promotion=bool(quality and quality.canonical_id == canonical_id
                    and quality.quality_status == "pass" and quality.quality_gate_version in BLIND_PROMOTION_GATE_VERSIONS
                    and quality.assessment_version == ASSESSMENT_VERSION),
                quality_gate_version=quality.quality_gate_version if quality else None,
                quality_full_text_assessed=quality.full_text_assessed if quality else False,
                quality_promotion={k: quality.execution[k] for k in
                    ("primary_model", "adjudicator_model", "primary_provider", "adjudicator_provider",
                     "model_pair", "primary", "adjudicator", "outcome", "provenance_status", "injection_scan",
                     "adjudication")
                    if k in quality.execution} if quality and quality.quality_gate_version in DUAL_PROMOTION_GATE_VERSIONS else {},
                quality_coverage=quality.coverage if quality else {},
                quality_full_text_url=quality.full_text_url if quality else None,
                publication_status=publication.status,
                publication_status_evidence=publication.evidence,
                quality_score=quality.overall_quality_score if quality else None,
                quality_recommendation=quality.recommendation if quality else None,
                quality_confidence=quality.confidence if quality else None,
                quality_scope=quality.assessment_scope if quality else None,
                quality_summary=quality.concise_summary if quality else None,
                quality_strengths=quality.positive_signals if quality else [],
                quality_concerns=quality.concerns if quality else [],
                quality_evidence=[item.to_dict() if hasattr(item, "to_dict") else item.__dict__ for item in quality.evidence] if quality else [],
                quality_assessment_version=quality.assessment_version if quality else None,
                quality_rubric_version=quality.rubric_version if quality else None,
                quality_assessed_at=quality.assessed_at if quality else None,
                quality_earlier_revision=bool(quality and is_completed_scientific_assessment(quality)
                                              and (canonical_id, quality.source_content_hash) in previous_versions),
                quality_assessor_type=quality.assessor_type if quality else None,
                quality_assessor_model=quality.assessor_model if quality else None,
                quality_paper_type=quality.paper_type if quality else None,
                quality_source_content_hash=quality.source_content_hash if quality else None,
                quality_dimension_scores=quality.dimension_scores if quality else {},
                quality_missing_information=quality.missing_information if quality else [],
                quality_applied_score_cap=quality.applied_score_cap if quality else None,
                quality_applied_score_cap_reason=quality.applied_score_cap_reason if quality else None,
                quality_suppressed=bool(row["quality_suppressed"]),
            )
        )
    return papers


def _ensure_site_column(db: sqlite3.Connection, column: str, definition: str) -> None:
    columns = {row["name"] for row in db.execute("PRAGMA table_info(papers)").fetchall()}
    if column not in columns:
        db.execute(f"ALTER TABLE papers ADD COLUMN {column} {definition}")


def _site_table_exists(db: sqlite3.Connection, table: str) -> bool:
    return db.execute("SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)).fetchone() is not None


def _withheld_scientific_decision(quality: QualityAssessment | None) -> str | None:
    """Why a stored scientific decision must not be published, or None to publish it.

    An adjudication that passed a paper while also returning blocking reasons contradicts
    itself, so both halves of it are machinery artifacts rather than scientific findings:
    the decision it produced is wrong and its "reason" blocks nothing. Publishing either
    would present a defect as science, so the whole decision is withheld and the paper is
    presented as awaiting assessment. Only the stored structure is read, never the wording
    of a reason. Nothing stored is modified, and a valid reassessment publishes normally.
    """
    if quality is None or quality.quality_gate_version not in DUAL_PROMOTION_GATE_VERSIONS:
        return None
    adjudicator = quality.execution.get("adjudicator")
    if not isinstance(adjudicator, dict) or adjudicator_consistency_error(adjudicator) is None:
        return None
    return ("A recorded scientific decision for this paper is withheld from publication: the "
            "adjudication returned a promotion pass together with blocking reasons, which the "
            "gate's output contract forbids, so its outcome is not a scientific result. The "
            "record is retained for audit and a valid reassessment will publish normally.")


def _site_quality_assessment(payload: object) -> QualityAssessment | None:
    if not payload:
        return None
    try:
        return QualityAssessment.from_dict(json.loads(str(payload)))
    except (ValueError, TypeError, json.JSONDecodeError):
        return None


def _library_from_digests(digests: list[ParsedDigest]) -> list[LibraryPaper]:
    papers: dict[str, LibraryPaper] = {}
    for digest in digests:
        for paper in _library_from_digest(digest, latest_run=False, newly_discovered=False):
            existing = papers.get(paper.canonical_id)
            if existing is None:
                papers[paper.canonical_id] = paper
            else:
                papers[paper.canonical_id] = LibraryPaper(
                    **{**existing.__dict__, "last_seen_at": digest.date}
                )
    if digests:
        latest_date = digests[-1].date
        latest_titles = {paper.title for paper in digests[-1].papers}
        for key, paper in list(papers.items()):
            if paper.title in latest_titles:
                papers[key] = LibraryPaper(
                    **{**paper.__dict__, "appeared_in_latest_run": True, "newly_discovered_in_latest_run": True, "last_seen_at": latest_date}
                )
    return list(papers.values())


def _library_from_digest(digest: ParsedDigest, latest_run: bool, newly_discovered: bool) -> list[LibraryPaper]:
    papers: list[LibraryPaper] = []
    for paper in digest.papers:
        score_match = re.match(r"(\d+)", paper.score)
        published = publication_date(None if paper.date == "unknown" else paper.date, paper.source)
        papers.append(
            LibraryPaper(
                canonical_id=f"digest:{digest.date}:{paper.title.lower()}",
                title=paper.title,
                authors=[author.strip() for author in paper.authors.split(",") if author.strip() and paper.authors != "Unknown authors"],
                abstract_summary=paper.abstract_summary,
                reason=paper.reason,
                score=int(score_match.group(1)) if score_match else 0,
                decision=paper.decision,
                tags=paper.tags,
                source=paper.source,
                source_id=None,
                doi=None,
                arxiv_id=None,
                semantic_scholar_id=None,
                openalex_id=None,
                url=paper.url,
                published_date=published.value,
                first_seen_at=digest.date,
                last_seen_at=digest.date,
                notified_at=None,
                notified_date=digest.date,
                publication_year=published.year,
                publication_date_precision=published.precision,
                publication_date_source=published.source,
                publication_date_confidence=_date_confidence(published.precision, published.source),
                appeared_in_latest_run=latest_run,
                newly_discovered_in_latest_run=newly_discovered,
            )
        )
    return papers


def _write_latest_markdown(digest_dir: Path, latest_date: str, latest_path: Path) -> None:
    body = latest_path.read_text(encoding="utf-8")
    latest = digest_dir / "latest.md"
    latest.write_text(
        f"# Latest Paper Scout Digest\n\nLatest daily digest: [{latest_date}]({latest_date}.md).\n\n{body}",
        encoding="utf-8",
    )


def _write_paper_detail_pages(
    docs_root: Path,
    papers: list[LibraryPaper],
    generated_at: str,
    relevance_profile: str = "agent_memory",
    navigation: tuple[tuple[str, str], ...] = (),
) -> None:
    papers_dir = docs_root / "papers"
    papers_dir.mkdir(parents=True, exist_ok=True)
    # Published paper URLs and citation sidecars survive subsequent discovery windows.
    from jsonschema import Draft202012Validator
    validator = Draft202012Validator(paper_card_schema())
    for paper in papers:
        card = _paper_detail_json(paper, generated_at, relevance_profile=relevance_profile)
        validator.validate(card)
        slug = _paper_slug(paper)
        (papers_dir / f"{slug}.html").write_text(
            _render_paper_detail_page(paper, relevance_profile=relevance_profile, navigation=navigation),
            encoding="utf-8",
        )
        (papers_dir / f"{slug}.json").write_text(
            # json escapes NUL to \u0000 rather than corrupting the file, so this is
            # data hygiene rather than a correctness fix -- but a sidecar is meant to be
            # read by other tools, and an unmappable-glyph placeholder is not evidence.
            _strip_control_characters(json.dumps(card, indent=2, sort_keys=True)),
            encoding="utf-8",
        )


def _paper_slug(paper: LibraryPaper) -> str:
    title = re.sub(r"[^a-z0-9]+", "-", paper.title.lower()).strip("-") or "paper"
    title = title[:84].strip("-") or "paper"
    digest = hashlib.sha1(paper.canonical_id.encode("utf-8")).hexdigest()[:8]
    return f"{title}-{digest}"


def _paper_detail_url(paper: LibraryPaper) -> str:
    return f"papers/{_paper_slug(paper)}.html"


def _paper_detail_json_url(paper: LibraryPaper) -> str:
    return f"papers/{_paper_slug(paper)}.json"


def _paper_detail_json(
    paper: LibraryPaper,
    generated_at: str,
    relevance_profile: str = "agent_memory",
) -> dict[str, object]:
    data = _library_paper_to_json(paper)
    data["detail_page"] = _paper_detail_url(paper)
    data["detail_json"] = _paper_detail_json_url(paper)
    structured_card = structured_card_for_paper(paper, relevance_profile=relevance_profile)
    data["schema_version"] = SCHEMA_VERSION
    data["ssrn_id"] = _ssrn_id(paper)
    data["publication"] = {
        "status": paper.publication_status,
        "status_evidence": paper.publication_status_evidence,
        "date": paper.published_date,
        "latest_revision_date": paper.updated_date if paper.source == "arxiv" else None,
        "year": paper.publication_year or _paper_year_from_value(paper.published_date),
        "precision": _publication_precision(paper),
        "source": paper.publication_date_source,
        "confidence": paper.publication_date_confidence or "unknown",
        "publication_date_confidence": paper.publication_date_confidence or "unknown",
        "display": _published_text(paper),
    }
    data["relevance"] = {
        "decision": paper.decision,
        "public_label": _decision_label(paper.decision),
        "score": paper.score,
        "reason": paper.reason,
        "tags": paper.tags,
        "curation_note": paper.research_note,
        "review_status": paper.review_status,
    }
    data["structured_card"] = structured_card
    data["related_topics"] = related_topics_for_paper(paper, relevance_profile=relevance_profile)
    data["provenance"] = _paper_provenance(paper, generated_at)
    data["structured_sections"] = {
        "possible_key_claims": [],
        "method_or_system_type": structured_card["method_or_system_type"]["value"],
        "evidence_or_evaluation_signals": [],
        "relation_to_agentic_memory": structured_card["relation_to_agentic_memory"]["value"],
    }
    return data


def _paper_provenance(paper: LibraryPaper, generated_at: str | None = None) -> dict[str, object]:
    has_curation = bool(paper.research_note or paper.pinned or paper.review_status)
    screening = "local semantic and mechanism screening" if paper.research_topics else "deterministic rules"
    relevance = screening if paper.research_topics else "deterministic screening"
    return {
        "screening_source": screening + (" + curation" if has_curation else ""),
        "metadata_sources": paper.sources or [paper.source],
        "source_ids": paper.source_ids,
        "date_source": paper.publication_date_source,
        "publication_date_source": paper.publication_date_source,
        "publication_date_precision": _publication_precision(paper),
        "publication_date_confidence": paper.publication_date_confidence,
        "relevance_source": relevance + (" + curation" if has_curation else ""),
        "curation_note": "manually added" if has_curation else None,
        "curated": has_curation,
        "generated_at": generated_at,
        "first_seen_at": paper.first_seen_at,
        "last_seen_at": paper.last_seen_at,
    }


def _digest_to_json(digest: ParsedDigest) -> dict[str, object]:
    return {
        "date": digest.date,
        "summary": digest.summary,
        "source_warnings": digest.source_warnings,
        "digest_quality_warning_count": digest.digest_quality_warning_count,
        "papers": [
            {
                "title": paper.title,
                "url": paper.url,
                "authors": paper.authors,
                "date": paper.date,
                "source": paper.source,
                "decision": paper.decision,
                "score": paper.score,
                "reason": paper.reason,
                "tags": paper.tags,
                "abstract_summary": paper.abstract_summary,
                "section": paper.section,
                "citation": paper.citation,
            }
            for paper in digest.papers
        ],
    }


def _library_paper_to_json(paper: LibraryPaper) -> dict[str, object]:
    data = {
        "feed_identities": list(_feed_identities(paper)),
        "original_publication": paper.original_publication,
        "canonical_id": paper.canonical_id,
        "title": paper.title,
        "authors": paper.authors,
        "abstract_summary": paper.abstract_summary,
        "relevance_reason": paper.reason,
        "relevance_label": paper.relevance_label or _relevance_label(paper),
        "research_topics": paper.research_topics,
        "relevance_score": paper.score,
        "relevance_decision": paper.decision,
        "tags": paper.tags,
        "source": paper.source,
        "sources": paper.sources or [paper.source],
        "source_id": paper.source_id,
        "source_ids": paper.source_ids,
        "doi": paper.doi,
        "arxiv_id": paper.arxiv_id,
        "semantic_scholar_id": paper.semantic_scholar_id,
        "openalex_id": paper.openalex_id,
        "url": paper.url,
        "alternate_urls": paper.alternate_urls,
        "detail_page": _paper_detail_url(paper),
        "detail_json": _paper_detail_json_url(paper),
        "publication_date": paper.published_date,
        "source_updated_date": paper.updated_date,
        "latest_revision_date": paper.updated_date if paper.source == "arxiv" else None,
        "publication_year": paper.publication_year or _paper_year_from_value(paper.published_date),
        "publication_date_precision": _publication_precision(paper),
        "publication_date_source": paper.publication_date_source,
        "publication_date_confidence": paper.publication_date_confidence,
        "effective_sort_date": _latest_relevant_date(paper),
        "latest_relevant_date_bucket": _latest_relevant_date_bucket(paper),
        "first_seen_date": paper.first_seen_date,
        "first_seen_at": paper.first_seen_at,
        "is_new": paper.is_new,
        "last_seen_date": paper.last_seen_date,
        "last_seen_at": paper.last_seen_at,
        "notified_date": paper.notified_date,
        "notified_at": paper.notified_at,
        "appeared_in_latest_run": paper.appeared_in_latest_run,
        "newly_discovered_in_latest_run": paper.newly_discovered_in_latest_run,
        "future_date": paper.future_date,
        "pinned": paper.pinned,
        "research_note": paper.research_note,
        "review_status": paper.review_status,
        "citation": paper.citation,
    }
    data["publication_status"] = paper.publication_status
    data["publication_status_evidence"] = paper.publication_status_evidence
    data["library_admission"] = "main" if _main_library(paper) else "review" if _review_candidate(paper) else "not_surfaced"
    data["assessment_label"] = _assessment_label(paper)
    if paper.quality_earlier_revision:
        data["assessment_earlier_revision"] = True
    data["scholarly_quality"] = _quality_to_json(paper)
    return data


def _quality_to_json(paper: LibraryPaper) -> dict[str, object]:
    return {
        "status": paper.quality_status,
        "rationale": paper.quality_rationale,
        "uncertainty": paper.quality_uncertainty,
        "gate_version": paper.quality_gate_version,
        "verified_promotion": paper.quality_verified_promotion and not paper.quality_manual_override,
        "full_text_assessed": paper.quality_full_text_assessed,
        "promotion": paper.quality_promotion,
        "coverage": paper.quality_coverage,
        "full_text_url": paper.quality_full_text_url,
        "overall_quality_score": paper.quality_score,
        "confidence": paper.quality_confidence or "unknown",
        "recommendation": paper.quality_recommendation or "unknown",
        "paper_type": paper.quality_paper_type or "unclear",
        "assessment_scope": paper.quality_scope or "metadata_only",
        "assessment_version": paper.quality_assessment_version,
        "rubric_version": paper.quality_rubric_version,
        "assessor_type": paper.quality_assessor_type,
        "assessor_model": paper.quality_assessor_model,
        "source_content_hash": paper.quality_source_content_hash,
        "assessed_at": paper.quality_assessed_at,
        "dimension_scores": paper.quality_dimension_scores,
        "positive_signals": paper.quality_strengths,
        "concerns": paper.quality_concerns,
        "evidence": paper.quality_evidence,
        "missing_information": paper.quality_missing_information,
        "concise_summary": paper.quality_summary,
        "applied_score_cap": paper.quality_applied_score_cap,
        "applied_score_cap_reason": paper.quality_applied_score_cap_reason,
        "combined_rank_score": paper.combined_rank_score,
        "downranked": paper.quality_downranked,
        "suppressed": paper.quality_suppressed,
        "manual_override": paper.quality_manual_override,
        "curation_note": paper.quality_note,
    }


def _latest_to_json(latest: ParsedDigest, latest_discoveries: list[LibraryPaper]) -> dict[str, object]:
    return {
        "latest_run_date": latest.date,
        "latest_run_summary": latest.summary,
        "newly_discovered_papers": [_library_paper_to_json(paper) for paper in latest_discoveries],
        "source_diagnostics": latest.source_warnings,
        "digest_quality_warning_count": latest.digest_quality_warning_count,
    }


def _render_library_page(
    papers: list[LibraryPaper],
    latest: ParsedDigest,
    archive: list[ParsedDigest],
    site_title: str = "Agentic Memory Paper Library",
    site_subtitle: str = "A daily updated library of papers on agentic memory, deep research agents, and memory mechanisms.",
    cross_track_label: str | None = "Deep Research Library",
    cross_track_href: str | None = "deep-research/index.html",
    quality_enabled: bool = False,
    quality_display: QualityDisplayConfig | None = None,
    navigation: tuple[tuple[str, str], ...] = (),
    digest_link_prefix: str = "digests",
    review_view: bool = False,
    relevance_profile: str = "agent_memory",
) -> str:
    default_decision = "all" if review_view else "relevant"
    cross_track_link = _cross_track_link(cross_track_label, cross_track_href)
    return _page(
        site_title,
        f"""
        <header class="briefing-hero">
          <nav class="top-nav" aria-label="Primary">
            <a class="brand" href="index.html">Library</a>
            <span class="nav-links">
              <a href="review.html">AI assessment status</a>
              <a href="about.html">About</a>
              <a href="archive.html">Archive</a>
              {cross_track_link}
              <a href="https://github.com/vernerisirva/agentmempaper">GitHub</a>
            </span>
          </nav>
          <div class="library-hero">
            <h1>{escape(site_title)}</h1>
            <p class="hero-copy">{escape(site_subtitle)}</p>
            <p class="hero-line">{_hero_line(papers, latest)}</p>
          </div>
        </header>
        {_library_controls(default_decision=default_decision, quality_enabled=quality_enabled, show_relevance=review_view, relevance_profile=relevance_profile)}
        <section class="paper-section primary-section" id="paper-library" data-section="library">
          <div class="section-heading">
            <h2>{"AI assessment status" if review_view else "High-quality relevant papers"}</h2>
            <p>{"Highly relevant papers are assessed automatically. Pending and inconclusive results do not require you to review papers. Possible topical matches are kept separately from assessed recommendations." if review_view else "Quality-screened papers, newest first. New papers are shown first for 24 hours."}</p>
            {('<p class="empty">No papers have passed manuscript quality review yet. <a href="review.html">Browse AI assessment status</a> while automatic assessment runs.</p>' if not papers and not review_view else '')}
          </div>
          <div class="paper-list" id="paper-list">
            {_library_paper_cards(papers, default_decision=default_decision, quality_display=quality_display) if papers or review_view else ""}
          </div>
          <p class="empty no-results" id="no-results" hidden aria-live="polite">No papers match the current search.</p>
        </section>
        {_secondary_footer(latest, archive, digest_link_prefix=digest_link_prefix)}
        {FILTER_SCRIPT}
        """,
        description=_description_for_site(site_title),
        navigation=navigation,
    )


def _cross_track_link(label: str | None, href: str | None) -> str:
    if not label or not href:
        return ""
    return f'<a href="{escape(href)}">{escape(label)}</a>'


def _render_latest_discoveries_page(
    papers: list[LibraryPaper],
    latest: ParsedDigest,
    archive: list[ParsedDigest],
    site_title: str = "Agentic Memory Paper Library",
    digest_link_prefix: str = "digests",
    quality_enabled: bool = False,
    quality_display: QualityDisplayConfig | None = None,
    navigation: tuple[tuple[str, str], ...] = (),
    relevance_profile: str = "agent_memory",
) -> str:
    has_highly_relevant = any(paper.decision == "relevant" for paper in papers)
    if not papers:
        paper_cards = '<p class="empty latest-empty">No new papers were found in the latest run. The cumulative library was refreshed.</p>'
        latest_heading = "Papers first seen in the latest Paper Scout run."
        latest_notice = ""
    elif not has_highly_relevant:
        paper_cards = _library_paper_cards(papers, default_decision="all", quality_display=quality_display)
        latest_heading = "Possible matches found in the latest run"
        latest_notice = '<p class="empty latest-empty">No highly relevant papers were found in the latest run. The cumulative library was refreshed.</p>'
    else:
        paper_cards = _library_paper_cards(papers, default_decision="all", quality_display=quality_display)
        latest_heading = "Papers first seen in the latest Paper Scout run."
        latest_notice = ""
    page_title = "Latest Paper Scout Run" if site_title == "Agentic Memory Paper Library" else f"Latest Paper Scout Run - {site_title}"
    return _page(
        page_title,
        f"""
        <header class="archive-hero">
          <nav class="top-nav" aria-label="Primary">
            <a class="brand" href="index.html">Paper Scout</a>
            <span class="nav-links">
              <a href="index.html">Library</a>
              <a href="archive.html">Archive</a>
              <a href="review.html">AI assessment status</a>
              <a href="about.html">About</a>
              <a href="https://github.com/vernerisirva/agentmempaper/blob/main/{escape(digest_link_prefix)}/latest.md">Markdown digest</a>
              <a href="https://github.com/vernerisirva/agentmempaper">GitHub</a>
            </span>
          </nav>
          <p class="eyebrow">Latest update {escape(latest.date)}</p>
          <h1>Latest run</h1>
          <p class="hero-copy">Papers first seen in the latest Paper Scout run. The main library remains cumulative.</p>
        </header>
        {_latest_summary_strip(papers, latest)}
        {_library_controls(default_decision="all", quality_enabled=quality_enabled, relevance_profile=relevance_profile)}
        <section class="paper-section primary-section" id="paper-library" data-section="latest">
          <div class="section-heading">
            <p class="section-kicker">New this run</p>
            <h2>{escape(latest_heading)}</h2>
          </div>
          {latest_notice}
          <div class="paper-list" id="paper-list">
            {paper_cards}
          </div>
          <p class="empty no-results" id="no-results" hidden aria-live="polite">No papers match the current search.</p>
        </section>
        {_warnings(latest.source_warnings)}
        <section class="archive-strip" aria-labelledby="recent-archive-heading">
          <div>
            <p class="section-kicker">Context</p>
            <h2 id="recent-archive-heading">Daily run archive</h2>
          </div>
          <div class="archive-links">{''.join(f'<a href="https://github.com/vernerisirva/agentmempaper/blob/main/{escape(digest_link_prefix)}/{escape(item.date)}.md">{escape(item.date)}</a>' for item in reversed(archive[:8]))}</div>
        </section>
        {FILTER_SCRIPT}
        """,
        description=_description_for_site(site_title),
        navigation=navigation,
    )


def _render_archive_page(
    archive: list[ParsedDigest],
    digest_link_prefix: str = "digests",
    site_title: str = "Agentic Memory Paper Library",
    navigation: tuple[tuple[str, str], ...] = (),
) -> str:
    rows = "\n".join(
        f"""
        <article class="archive-entry">
          <div>
            <a href="https://github.com/vernerisirva/agentmempaper/blob/main/{escape(digest_link_prefix)}/{escape(item.date)}.md">{escape(item.date)}</a>
            <p>{escape(item.summary.get('Candidates fetched', '0'))} candidates fetched · {escape(item.summary.get('New unique papers', '0'))} new unique papers</p>
          </div>
          <dl>
            <div><dt>Highly relevant</dt><dd>{_section_count(item, 'Highly Relevant')}</dd></div>
            <div><dt>Possible matches</dt><dd>{_section_count(item, 'Maybe Relevant')}</dd></div>
            <div><dt>Warnings</dt><dd>{len(item.source_warnings)}</dd></div>
          </dl>
        </article>
        """
        for item in reversed(archive)
    )
    return _page(
        "Paper Scout Archive",
        f"""
        <header class="archive-hero">
          <nav class="top-nav" aria-label="Primary">
            <a class="brand" href="index.html">Paper Scout</a>
            <span class="nav-links">
              <a href="index.html">Library</a>
              <a href="latest.html">Latest run</a>
              <a href="review.html">AI assessment status</a>
              <a href="about.html">About</a>
              <a href="https://github.com/vernerisirva/agentmempaper/blob/main/{escape(digest_link_prefix)}/latest.md">Latest Markdown</a>
              <a href="https://github.com/vernerisirva/agentmempaper">GitHub</a>
            </span>
          </nav>
          <p class="eyebrow">Paper Scout provenance</p>
          <h1>Daily run archive</h1>
          <p class="hero-copy">The main library is cumulative; daily digests are kept for provenance and for seeing what changed on a specific day.</p>
        </header>
        <section class="archive-list" aria-label="Digest archive">{rows}</section>
        """,
        description=_description_for_site(site_title),
        navigation=navigation,
    )


def _render_about_page(
    site_title: str = "Agentic Memory Paper Library",
    site_subtitle: str = "A daily updated library of papers on agentic memory, deep research agents, and memory mechanisms.",
    quality_enabled: bool = False,
    relevance_profile: str = "agent_memory",
    navigation: tuple[tuple[str, str], ...] = (),
) -> str:
    is_agent_memory = site_title == "Agentic Memory Paper Library"
    page_title = "About Paper Scout" if is_agent_memory else f"About {site_title}"
    tracking_text = (
        "Paper Scout follows agentic AI, memory (including Engram), deep research, self-improving AI, reinforcement learning, continual learning, LLM training and reasoning, and foundational advances."
        if is_agent_memory
        else f"{site_title} is generated by Paper Scout from a track-specific search configuration, relevance rubric, SQLite state, and optional curation file."
    )
    relevance_text = (
        "The research monitor assigns titles and abstracts to eight research categories with classifiers trained on labelled arXiv abstracts. On two held-out days they admitted 67% of in-scope papers, and 83% of admitted papers were in scope. Papers with public attention are admitted at a lower confidence. Specialist libraries also use track-specific screening rules."
        if is_agent_memory
        else "The scout uses deterministic filters and optional LLM classification. Highly relevant means the paper directly supports autonomous/deep research workflows; possible matches have less certain topical relevance."
    )
    references = ""
    if relevance_profile == "computer_vision":
        tracking_text = (
            "This library tracks object detection first: the YOLO family, one-stage and anchor-free detectors, "
            "DETR and its real-time descendants, the R-CNN lineage, open-vocabulary and small-object detection, "
            "detection losses and label assignment, and detector deployment. Detection is emphasised because it is "
            "the work these papers are read for; competing detector families are included deliberately so the "
            "library shows where YOLO differs from the alternatives rather than only where it wins. "
            "The surrounding field is covered as well: segmentation, tracking, pose and keypoints, visual backbones "
            "and representation learning, vision-language work where visual methodology is the contribution, 3D and "
            "depth, and efficient or edge vision."
        )
        relevance_text = (
            "Highly relevant means the paper makes a methodological contribution to computer vision: a detector, "
            "backbone, segmentation, tracking or pose method, a training or evaluation technique, a foundation "
            "model, or a substantive efficiency and deployment result. A paper that applies an existing detector to "
            "one dataset is a review candidate rather than a core paper, and the reason is the absence of a general "
            "method claim, not the application area: domain work that contributes a broadly useful method is a core "
            "paper. Vision-language work needs visual methodology or visual evaluation to qualify; accepting images "
            "is not enough. Relevance is topical only and says nothing about scientific quality."
        )
        references = '''<article><h2>How detection metrics are read here</h2>
            <p>AP50, AP75 and mAP50-95 are different averages over different IoU thresholds and are never treated as
            the same number. Frames per second is a throughput measure and is not interchangeable with per-image
            latency; a batched throughput figure and a single-image latency figure describe different things.</p>
            <p>No deterministic rule rewards a reported number. A small AP gain is not by itself high-quality science:
            methodological contribution, evaluation breadth, baselines, ablations, efficiency trade-offs, generality,
            limitations and the fit between claims and evidence are what the scientific assessment weighs, and there is
            no hard-coded minimum improvement anywhere in it.</p></article>
            <article><h2>Foundational papers</h2>
            <p>A small set of foundational detection and vision papers is seeded so the library has anchors: the YOLO
            lineage, the R-CNN lineage, the DETR line, the Vision Transformer and Swin, Segment Anything and DINOv2.
            Every identifier was resolved from primary metadata before it was added. Seeds are screened and
            quality-assessed exactly like any other paper and are marked with a curation note; being seeded does not
            admit a paper to the main library.</p></article>
            <article><h2>Coverage</h2>
            <p>Keyword discovery concentrates on detection; a bounded arXiv cs.CV category sweep carries the rest of
            the field, and the relevance screen does the topical filtering. Both are bounded per run, so this is a
            monitored slice of computer vision, not a claim of complete literature coverage. cs.CV is a high-volume
            category and a single sweep cannot see all of it; truncated windows are reported in source
            diagnostics.</p></article>'''
    if relevance_profile == "engram":
        tracking_text = "This library tracks Engram and closely related model-integrated conditional memory: learned lookup tables, hashed n-grams, memory readers, transfer, training, capacity scaling and efficient execution. Related mechanisms are not assumed to be identical architectures."
        relevance_text = "Highly relevant papers substantively study these mechanisms. Product-key memories, neural memory layers, model-memory editing and test-time memory need a concrete connection and may remain review candidates. Name collisions, generic RAG and conversation storage are excluded. Negative findings and unsuccessful replications remain eligible; relevance is not an endorsement."
        references = '''<article><h2>Implementation references</h2>
            <p>Separate from the scholarly paper list: <a href="https://github.com/deepseek-ai/Engram">DeepSeek Engram repository</a>,
            <a href="https://github.com/NVIDIA/Megatron-LM/pull/3689">Megatron-LM integration discussion (PR 3689)</a>, and
            <a href="https://github.com/NVIDIA/Megatron-LM/issues/3382">Megatron-LM feature request (issue 3382)</a>.</p>
            <p>These links provide implementation context; their status is not monitored automatically.</p></article>
            <article><h2>Updates and coverage</h2><p>New means added to this library within the past 24 hours, not newly published. Initial submission, revision and first-seen dates remain separate.</p>
            <p>Each provider has four logical daily queries and one result page per query, capped at 25 records. Incomplete windows and provider errors are retained in diagnostics. Foundational IDs are ingested separately; historical search is an explicit one-time operation.</p>
            <p>Quality assessment uses deterministic metadata checks by default, up to four papers per run, with zero model calls. Missing full-paper evidence remains unknown.</p></article>'''
    return _page(
        page_title,
        f"""
        <header class="archive-hero">
          <nav class="top-nav" aria-label="Primary">
            <a class="brand" href="index.html">Paper Scout</a>
            <span class="nav-links">
              <a href="index.html">Library</a>
              <a href="latest.html">Latest run</a>
              <a href="archive.html">Archive</a>
              <a href="https://github.com/vernerisirva/agentmempaper">GitHub</a>
            </span>
          </nav>
          <p class="eyebrow">About</p>
          <h1>How Paper Scout works</h1>
          <p class="hero-copy">{escape(site_subtitle)}</p>
        </header>
        <section class="about-grid">
          {references}
          <article>
            <h2>What Paper Scout tracks</h2>
            <p>{escape(tracking_text)}</p>
          </article>
          <article>
            <h2>Sources</h2>
            <p>Paper Scout queries arXiv, OpenAlex, Semantic Scholar and Hugging Face Daily Papers. Source metadata can disagree, lag, or contain future publication dates from publisher feeds.</p>
          </article>
          <article>
            <h2>Deduplication</h2>
            <p>Candidate papers are canonicalized by DOI, arXiv ID, Semantic Scholar ID, OpenAlex work ID, then normalized title, first author, and year. The dashboard also collapses duplicate titles while preserving alternate source links.</p>
          </article>
          <article>
            <h2>Relevance screening</h2>
            <p>{escape(relevance_text)}</p>
          </article>
          <article>
            <h2>Scholarly-quality assessment</h2>
            <p>Paper Scout separates topical relevance from scientific-quality assessment. Queued papers have passed the automatic eligibility checks. Discovered papers remain available outside the queue. Technical failures show their retry status. The AI-screened view requires a pass from two language models of different families, each reading the full manuscript on its own; neither sees the other's verdict. Text addressed to AI reviewers blocks a pass. Passes from an earlier gate, where the second model read the first one's verdict, are marked as such. Pending papers are assessed automatically. Inconclusive results and possible topical matches remain available without requiring manual review.</p>
            <p>Institutional affiliation, employer, country, author identity and prestige are not quality criteria. Peer review is informative metadata but is not sufficient. Preprints and repository-only manuscripts can pass with adequate methods, evidence, comparisons appropriate to the claims, and limitations. Missing full text leaves quality uncertain.</p>
            <p>Deterministic text patterns and legacy scores cannot earn pass. Research cards retain concise rationale, limitations, full-text provenance and versioned assessments. Automated scientific assessment is separate from human peer review and independent experimental reproduction.</p>
          </article>
          <article>
            <h2>Manual curation</h2>
            <p>Optional curation can pin, annotate, override, or hide papers in the static dashboard without deleting anything from SQLite state.</p>
          </article>
          <article>
            <h2>Structured paper cards</h2>
            <p>The cumulative library links each paper to a structured detail page and sidecar JSON. These static records support reading and automated research workflows; fields are provenance-aware, fields nothing has extracted are left off the page and marked <code>not_extracted</code> in the sidecar, and the sidecar schema is published at <a href="data/paper-card.schema.json">paper-card.schema.json</a>.</p>
            <p>Structured cards are generated from title, abstract or summary, metadata, deterministic screening, and curation notes. They do not claim that Paper Scout has deeply read the full paper.</p>
          </article>
          <article>
            <h2>Limitations</h2>
            <p>Relevance screening can produce false positives or false negatives. Semantic Scholar rate limits may occur. Source metadata can be wrong, and future publication dates may reflect source metadata rather than actual availability.</p>
          </article>
        </section>
        """,
        description=_description_for_site(site_title),
        navigation=navigation,
    )


def _structured_card_html(card: dict[str, dict[str, str]], relevance_profile: str = "agent_memory",
                          research_topics: list[str] | None = None) -> str:
    relation_label = (
        "Relation to Engram / conditional memory"
        if relevance_profile == "engram"
        else
        "Relation to deep research / autonomous research"
        if relevance_profile == "deep_research"
        else
        "Relation to computer vision / object detection"
        if relevance_profile == "computer_vision"
        else "Relation to agentic memory"
    )
    rows = []
    labels = [
        ("research_relevance", "Research relevance"),
        ("method_or_system_type", "Method / system type"),
        ("key_contribution", "Key contribution"),
        ("evidence_or_evaluation", "Evidence / evaluation"),
        ("relation_to_agentic_memory", relation_label),
        ("limitations_or_uncertainty", "Limitations / uncertainty"),
    ]
    if research_topics:
        # The unified library admits papers by research category; the legacy
        # memory-relation rule would contradict that scope.
        labels = [(k, l) for k, l in labels if k != "relation_to_agentic_memory"]
        rows.append(
            f"""
            <div>
              <dt>Research categories</dt>
              <dd>{escape(", ".join(research_topics))}</dd>
              <dd class="structured-provenance">Provenance: topic classifier</dd>
            </div>
            """
        )
    for key, label in labels:
        field = card.get(key, {})
        if field.get("provenance") == "not_extracted" or field.get("value", NOT_EXTRACTED) == NOT_EXTRACTED:
            # Placeholders for fields nothing extracts read as missing work; the
            # sidecar JSON still records them as not_extracted.
            continue
        value = field.get("value", "Not extracted yet")
        confidence = field.get("confidence", "unknown")
        provenance = field.get("provenance", "unknown")
        value_class = ' class="structured-empty"' if value == "Not extracted yet" else ""
        rows.append(
            f"""
            <div>
              <dt>{escape(label)}</dt>
              <dd{value_class}>{escape(value)}</dd>
              <dd class="structured-provenance">Confidence: {escape(confidence)} · Provenance: {escape(provenance)}</dd>
            </div>
            """
        )
    return f'<dl class="detail-metadata structured-card-fields">{"".join(rows)}</dl>'


def _render_paper_detail_page(paper: LibraryPaper, relevance_profile: str = "agent_memory", navigation: tuple[tuple[str, str], ...] = ()) -> str:
    sources = paper.sources or [paper.source]
    source_items = "".join(f"<li>{escape(label)}</li>" for label in dict.fromkeys(_source_label(source) for source in sources))
    alternate_links = _secondary_links(paper) or '<p class="muted">No alternate source links recorded.</p>'
    identifiers = "".join(f"<li>{item}</li>" for item in _identifier_list(paper)) or "<li>No additional identifiers recorded.</li>"
    structured_card = structured_card_for_paper(paper, relevance_profile=relevance_profile)
    structured_card_html = _structured_card_html(structured_card, relevance_profile=relevance_profile,
                                                 research_topics=paper.research_topics)
    research_note = (
        f"""
        <section class="detail-panel">
          <p class="section-kicker">Research note</p>
          <p>{escape(paper.research_note)}</p>
        </section>
        """
        if paper.research_note
        else ""
    )
    json_href = f"{_paper_slug(paper)}.json"
    open_link = f'<a class="paper-link" href="{escape(paper.url)}">Open paper</a>' if paper.url else '<span class="paper-link disabled">No link available</span>'
    provenance = _paper_provenance(paper)
    provenance_items = "".join(
        f"<li>{escape(label)}: {escape(_display_value(value))}</li>"
        for label, value in [
            ("Metadata sources", ", ".join(str(source) for source in provenance["metadata_sources"])),
            ("Latest revision / source update", paper.updated_date),
            ("Publication date source", provenance["publication_date_source"]),
            ("Publication date precision", provenance["publication_date_precision"]),
            ("Publication date confidence", provenance["publication_date_confidence"]),
            ("Relevance source", provenance["relevance_source"]),
            ("Curation note", provenance["curation_note"]),
            ("First seen by Paper Scout", provenance["first_seen_at"] or paper.first_seen_date),
            ("Last seen by Paper Scout", provenance["last_seen_at"] or paper.last_seen_date),
        ]
    )
    quality_detail = _paper_quality_detail_section(paper)
    return _page(
        paper.title,
        f"""
        <header class="archive-hero paper-detail-hero">
          <nav class="top-nav" aria-label="Primary">
            <a class="brand" href="../index.html">Library</a>
            <span class="nav-links">
              <a href="../index.html">All papers</a>
              <a href="../about.html">About</a>
              <a href="../archive.html">Archive</a>
            </span>
          </nav>
          <p class="eyebrow">Structured paper detail</p>
          <h1>{escape(paper.title)}</h1>
          <p class="hero-copy">{escape(paper.authors_text)}</p>
          <div class="paper-detail-actions">
            {open_link}
            <a class="paper-detail-link" href="{escape(json_href)}">Download paper JSON</a>
          </div>
        </header>
        <section class="paper-detail-layout">
          <section class="detail-panel">
            <p class="section-kicker">Authors</p>
            <p>{escape(paper.authors_text)}</p>
          </section>
          <section class="detail-panel">
            <p class="section-kicker">Publication/date metadata</p>
            <dl class="detail-metadata">
              <div><dt>Display date</dt><dd>{escape(_published_text(paper))}</dd></div>
              <div><dt>Publication date</dt><dd>{escape(_display_value(paper.published_date))}</dd></div>
              <div><dt>Publication year</dt><dd>{escape(_display_value(paper.publication_year or _paper_year_from_value(paper.published_date)))}</dd></div>
              <div><dt>Publication date source</dt><dd>{escape(_display_value(paper.publication_date_source))}</dd></div>
              <div><dt>Publication date precision</dt><dd>{escape(_display_value(_publication_precision(paper)))}</dd></div>
              <div><dt>Publication date confidence</dt><dd>{escape(_display_value(paper.publication_date_confidence))}</dd></div>
            </dl>
          </section>
          <section class="detail-panel">
            <p class="section-kicker">Sources</p>
            <ul>{source_items}</ul>
            {alternate_links}
          </section>
          <section class="detail-panel">
            <p class="section-kicker">Why included</p>
            <p>{escape(_short_reason(paper))}</p>
          </section>
          {research_note}
          <section class="detail-panel wide">
            <p class="section-kicker">Abstract / summary</p>
            <p>{escape(paper.abstract_summary or "No abstract summary available.")}</p>
          </section>
          {quality_detail}
          <section class="detail-panel wide structured-card-panel">
            <p class="section-kicker">Structured research card</p>
            {structured_card_html}
          </section>
          <section class="detail-panel">
            <p class="section-kicker">Review metadata</p>
            <ul>
              <li>Decision: {escape(_decision_label(paper.decision))}</li>
              <li>Internal screening score: {paper.score}/100</li>
              <li>Screening category: {escape(paper.relevance_label or _relevance_label(paper))}</li>
              <li>Tags: {escape(", ".join(paper.tags) or "untagged")}</li>
            </ul>
          </section>
          <section class="detail-panel">
            <p class="section-kicker">Provenance</p>
            <ul>{provenance_items}</ul>
            <ul>{identifiers}</ul>
          </section>
          <section class="detail-panel">
            <p class="section-kicker">Exports</p>
            <p><a href="{escape(json_href)}">Download paper JSON</a></p>
            <details class="paper-more">
              <summary>Citation text</summary>
              <p>{escape(paper.citation)}</p>
            </details>
          </section>
        </section>
        """,
        stylesheet="../style.css",
        description=_description_for_profile(relevance_profile),
        navigation=tuple((label, "../" + href) for label, href in navigation),
    )


def _paper_quality_detail_section(paper: LibraryPaper) -> str:
    evidence = "".join(_quality_evidence_detail(e) for e in paper.quality_evidence)
    return f"""<section class="detail-panel wide quality-detail-panel">
      <h2>{_assessment_label(paper)}</h2>
      <p>{escape(paper.quality_rationale)}</p>
      <p>{escape(paper.quality_uncertainty)}</p>
      <p>Publication: {escape(paper.publication_status.replace('_', ' '))}. {escape(paper.publication_status_evidence)}</p>
      <details><summary>Quality evidence and provenance</summary>
        <p>Manuscript evidence assessed: {str(paper.quality_full_text_assessed).lower()}. Scope: {escape(paper.quality_scope or 'not assessed')}.</p>
        <p>Assessor: {escape(paper.quality_assessor_type or 'none')}. Assessment version: {escape(paper.quality_assessment_version or 'none')}. Gate: {escape(paper.quality_gate_version or 'not assessed')}.</p>
        <p>Assessed: {escape(paper.quality_assessed_at or 'not assessed')}.</p>
        {("<p>Coverage: " + escape(str(paper.quality_coverage.get("selected_characters", "unknown"))) + " of " + escape(str(paper.quality_coverage.get("eligible_characters", "unknown"))) + " eligible manuscript characters; omitted body: " + escape(str(paper.quality_coverage.get("omitted_body_characters", "unknown"))) + ". Extraction complete: " + escape(str(paper.quality_coverage.get("extraction_complete", "unknown"))) + ".</p>") if paper.quality_coverage else ""}
        <ul>{evidence}</ul>
      </details>
      <p>Automated scientific assessment is separate from human peer review and independent experimental reproduction.</p>
    </section>"""


def _display_value(value: object) -> str:
    return str(value) if value is not None and value != "" else "unknown"


def _description_for_site(site_title: str) -> str:
    if site_title == "Computer Vision Paper Library":
        return "Daily Paper Scout library of object detection, YOLO and real-time detectors, segmentation, tracking, and modern computer vision."
    if site_title == "Engram & Conditional Memory Paper Library":
        return "Daily Paper Scout library of Engram-style model memory, learned lookup tables, and transferable memory mechanisms."
    if site_title == "Deep Research Paper Library":
        return "Daily Paper Scout briefing for autonomous research agents, AI-scientist systems, and deep research workflows."
    return "Daily Paper Scout briefing for agentic memory, deep research agents, and memory mechanisms."


def _description_for_profile(relevance_profile: str) -> str:
    if relevance_profile == "computer_vision":
        return _description_for_site("Computer Vision Paper Library")
    if relevance_profile == "engram":
        return _description_for_site("Engram & Conditional Memory Paper Library")
    if relevance_profile == "deep_research":
        return _description_for_site("Deep Research Paper Library")
    return _description_for_site("Agentic Memory Paper Library")


def _page(
    title: str,
    body: str,
    stylesheet: str = "style.css",
    description: str = "Daily Paper Scout briefing for agentic memory, deep research agents, and memory mechanisms.",
    navigation: tuple[tuple[str, str], ...] = (),
) -> str:
    links = " ".join(_cross_track_link(label, href) for label, href in navigation)
    body = body.replace('<span class="nav-links">', '<span class="nav-links">' + links, 1)
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="stylesheet" href="{escape(stylesheet)}">
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to content</a>
  <main class="page" id="main-content">
    {body}
  </main>
</body>
</html>
"""
    # Last stop before any page is written, so no generator path can bypass it. Stripped
    # before splitlines, because splitlines also breaks on vertical tab and form feed --
    # stripping afterwards would silently turn an unmappable glyph into a line break.
    cleaned = _strip_control_characters(html)
    return "\n".join(line.rstrip() for line in cleaned.splitlines()) + "\n"


def _summary_strip(digest: ParsedDigest) -> str:
    cells = [
        ("Candidates fetched", digest.summary.get("Candidates fetched", "0")),
        ("New unique papers", digest.summary.get("New unique papers", "0")),
        ("Highly relevant", digest.summary.get("Relevant", "0")),
        ("Possible matches", digest.summary.get("Maybe relevant", "0")),
        ("Digest-quality warnings", str(digest.digest_quality_warning_count)),
    ]
    metric_cells = "".join(f"<div><span>{escape(label)}</span><strong>{escape(value)}</strong></div>" for label, value in cells)
    return f"""
    <section class="summary-strip" aria-label="Run summary metrics">
      {metric_cells}
      <div class="source-summary"><span>Source summary</span><strong>{escape(digest.summary.get("Source summary", "none"))}</strong></div>
    </section>
    """


def _hero_line(papers: list[LibraryPaper], latest: ParsedDigest) -> str:
    highly = sum(1 for paper in papers if paper.decision == "relevant")
    return f"Updated {escape(latest.date)} · {len(papers)} papers"


def _default_homepage_decision(papers: list[LibraryPaper]) -> str:
    return "relevant" if any(paper.decision == "relevant" for paper in papers) else "all"


def _library_summary_strip(papers: list[LibraryPaper], latest: ParsedDigest) -> str:
    highly = sum(1 for paper in papers if paper.decision == "relevant")
    maybe = sum(1 for paper in papers if paper.decision == "maybe")
    latest_count = sum(1 for paper in papers if paper.newly_discovered_in_latest_run)
    cells = [
        ("Total known papers", str(len(papers))),
        ("New in latest run", str(latest_count)),
        ("Highly relevant", str(highly)),
        ("Possible matches", str(maybe)),
        ("Latest update date", latest.date),
    ]
    metric_cells = "".join(f"<div><span>{escape(label)}</span><strong>{escape(value)}</strong></div>" for label, value in cells)
    return f"""
    <section class="summary-strip library-summary" aria-label="Library summary metrics">
      {metric_cells}
    </section>
    """


def _latest_summary_strip(papers: list[LibraryPaper], latest: ParsedDigest) -> str:
    cells = [
        ("Latest update date", latest.date),
        ("New in latest run", str(len(papers))),
        ("Highly relevant", str(sum(1 for paper in papers if paper.decision == "relevant"))),
        ("Possible matches", str(sum(1 for paper in papers if paper.decision == "maybe"))),
    ]
    metric_cells = "".join(f"<div><span>{escape(label)}</span><strong>{escape(value)}</strong></div>" for label, value in cells)
    return f"""
    <section class="summary-strip" aria-label="Latest run summary metrics">
      {metric_cells}
      <div class="source-summary"><span>Run summary</span><strong>{escape(latest.summary.get("Source summary", "none"))}</strong></div>
    </section>
    """


def _controls(sources: list[str]) -> str:
    source_buttons = "".join(f'<button data-source="{escape(source)}">{escape(source)}</button>' for source in sources)
    return f"""
    <section class="reading-controls" aria-label="Reading controls">
      <label class="search-field" for="paper-search">
        <span>Search papers</span>
        <input id="paper-search" type="search" placeholder="Search title, abstract, tags">
      </label>
      <div class="control-group">
        <span>Relevance</span>
        <div class="segmented" id="relevance-filters">
          <button data-decision="all" class="active">All</button>
          <button data-decision="relevant">Highly relevant</button>
          <button data-decision="maybe">Possible matches</button>
        </div>
      </div>
      <label class="high-toggle">
        <input id="high-only" type="checkbox">
        <span>Show only highly relevant</span>
      </label>
      <div class="control-group sources">
        <span>Source</span>
        <div class="source-buttons" id="source-filters">
          <button data-source="all" class="active">All sources</button>
          {source_buttons}
        </div>
      </div>
    </section>
    """


#: Optional per-track topic filter. A track with no entry renders no control, so every
#: other library's markup is unchanged. Values are screening tags, matched against the
#: card's data-tags attribute; labels are what the reader sees.
TOPIC_FILTERS: dict[str, tuple[tuple[str, str], ...]] = {
    "computer_vision": (
        ("yolo", "YOLO / real-time detection"),
        ("object-detection", "Object detection"),
        ("detr", "DETR family"),
        ("segmentation", "Segmentation"),
        ("tracking", "Tracking"),
        ("pose", "Pose / keypoints"),
        ("vision-transformer", "Vision transformers"),
        ("backbone", "Backbones"),
        ("visual-representation", "Visual representation"),
        ("vision-language", "Vision-language"),
        ("3d-vision", "3D vision"),
        ("depth", "Depth"),
        ("efficient-vision", "Efficient vision"),
        ("edge-deployment", "Edge / deployment"),
    ),
}


def _topic_filter_control(relevance_profile: str) -> str:
    options = TOPIC_FILTERS.get(relevance_profile, ())
    if not options:
        return ""
    choices = "".join(
        f'<option value="{escape(value)}">{escape(label)}</option>' for value, label in options
    )
    return f'''
      <label class="select-field topic-filter" for="topic-filter">
        <span>Topic</span>
        <select id="topic-filter">
          <option value="all" selected>All topics</option>
          {choices}
        </select>
      </label>
    '''


def _library_controls(default_decision: str = "all", quality_enabled: bool = False, show_relevance: bool = True, relevance_profile: str = "agent_memory") -> str:
    selected = {
        "all": " selected" if default_decision == "all" else "",
        "relevant": " selected" if default_decision == "relevant" else "",
        "maybe": " selected" if default_decision == "maybe" else "",
    }
    relevance_control = f'''
      <label class="select-field relevance-filter" for="relevance-filter">
        <span>Show</span>
        <select id="relevance-filter">
          <option value="relevant"{selected["relevant"]}>Highly relevant</option>
          <option value="all"{selected["all"]}>All papers</option>
          <option value="maybe"{selected["maybe"]}>Possible matches</option>
        </select>
      </label>
    ''' if show_relevance else ""
    quality_controls = ""
    return f"""
    <section class="reading-controls library-controls" aria-label="Library controls" data-default-decision="{escape(default_decision)}">
      <label class="search-field" for="paper-search">
        <span>Search</span>
        <input id="paper-search" type="search" placeholder="Search papers...">
      </label>
      <label class="select-field" for="paper-sort">
        <span>Sort</span>
          <select id="paper-sort">
          <option value="latest-relevant" selected>Latest relevant</option>
          <option value="score-desc">Screening match</option>
          <option value="published-desc">Publication date</option>
          <option value="first-seen-desc">First seen</option>
          <option value="title-asc">Title</option>
        </select>
      </label>
      {relevance_control}
      {_topic_filter_control(relevance_profile)}
      <label class="toggle-control new-only-filter" for="new-only">
        <input id="new-only" type="checkbox">
        <span>New only</span>
      </label>
      {quality_controls}
    </section>
    """


def _warnings(warnings: list[str]) -> str:
    if not warnings:
        return '<details class="source-diagnostics"><summary>Source diagnostics <span>0 warnings</span></summary><p>No source warnings.</p></details>'
    summary = _source_warning_summary(warnings)
    compact = "\n".join(f"<li>{escape(warning)}</li>" for warning in warnings)
    return f'<details class="source-diagnostics"><summary>Source diagnostics <span>{escape(summary)}</span></summary><ul>{compact}</ul></details>'


def _source_warning_summary(warnings: list[str]) -> str:
    if not warnings:
        return "0 warnings"
    rate_limited = sum(1 for warning in warnings if re.search(r"\b(429|rate[- ]?limit)", warning, flags=re.IGNORECASE))
    other = len(warnings) - rate_limited
    if rate_limited and not other:
        return "Some source queries were rate-limited. The library was still refreshed from available sources."
    if rate_limited:
        return "Some source queries were rate-limited. Details are available below."
    return "Some source diagnostics need review. Details are available below."


def _secondary_footer(latest: ParsedDigest, archive: list[ParsedDigest], digest_link_prefix: str = "digests") -> str:
    recent = "".join(
        f'<a href="https://github.com/vernerisirva/agentmempaper/blob/main/{escape(digest_link_prefix)}/{escape(item.date)}.md">{escape(item.date)}</a>'
        for item in reversed(archive[:8])
    )
    warnings = "\n".join(f"<li>{escape(warning)}</li>" for warning in latest.source_warnings) or "<li>No source warnings.</li>"
    warning_summary = _source_warning_summary(latest.source_warnings)
    return f"""
    <footer class="library-footer">
      <details class="export-library">
        <summary>Export library</summary>
        <div class="footer-links">
          <a href="data/papers.csv">Download CSV</a>
          <a href="data/papers.bib">Download BibTeX</a>
          <a href="data/papers.json">Download JSON</a>
        </div>
      </details>
      <details class="technical-diagnostics">
        <summary>Technical diagnostics <span>{escape(warning_summary)}</span></summary>
        <div class="diagnostic-grid">
          <div>
            <h3>Run metadata</h3>
            <p>Latest update: {escape(latest.date)}</p>
            <p>Candidates fetched: {escape(latest.summary.get("Candidates fetched", "0"))}</p>
            <p>New unique papers: {escape(latest.summary.get("New unique papers", "0"))}</p>
            <p>Digest-quality warnings: {latest.digest_quality_warning_count}</p>
          </div>
          <div>
            <h3>Sources</h3>
            <p>{escape(latest.summary.get("Source summary", "none"))}</p>
          </div>
          <div>
            <h3>Source warnings</h3>
            <ul>{warnings}</ul>
          </div>
        </div>
      </details>
      <nav class="footer-links" aria-label="Secondary">
        <a href="latest.html">Latest run</a>
        <a href="https://github.com/vernerisirva/agentmempaper/blob/main/{escape(digest_link_prefix)}/latest.md">Markdown digest</a>
        {recent}
      </nav>
    </footer>
    """


def _recommended_papers(papers: list[LibraryPaper], limit: int = 8) -> list[LibraryPaper]:
    highly = [paper for paper in papers if paper.pinned or paper.decision == "relevant"]
    pool = highly if len(highly) >= min(limit, 5) else papers
    return _sort_recommended(pool)[:limit]


def _recommended_cards(papers: list[LibraryPaper]) -> str:
    if not papers:
        return '<p class="empty">No recommended papers yet.</p>'
    return "\n".join(_recommended_card(paper) for paper in papers)


def _recommended_card(paper: LibraryPaper) -> str:
    tags = "".join(f'<span class="badge tag">{escape(tag)}</span>' for tag in paper.tags[:4])
    sources = paper.sources or [paper.source]
    source_badges = "".join(f'<span class="badge source">{escape(_source_label(source))}</span>' for source in sources)
    link = f'<a class="paper-link" href="{escape(paper.url)}">Open paper</a>' if paper.url else '<span class="paper-link disabled">No link available</span>'
    pinned = '<span class="badge pinned">Pinned</span>' if paper.pinned else ""
    status = f'<span class="badge review">{escape(paper.review_status)}</span>' if paper.review_status else ""
    return f"""
    <article class="recommended-card">
      <div class="paper-kicker">{source_badges}<span class="badge relevance">{escape(_decision_label(paper.decision))} · {paper.score}/100</span>{pinned}{status}</div>
      <h3>{escape(paper.title)}</h3>
      <p class="meta">{escape(paper.authors_text)} · {_published_text(paper)}</p>
      <p class="relevance-label">{escape(paper.relevance_label or _relevance_label(paper))}</p>
      <p class="reason">{escape(_short_reason(paper))}</p>
      <div class="tags">{tags}</div>
      {link}
    </article>
    """


def _library_paper_cards(
    papers: list[LibraryPaper],
    default_decision: str = "all",
    quality_display: QualityDisplayConfig | None = None,
) -> str:
    if not papers:
        return '<p class="empty">No papers in this section.</p>'
    return "\n".join(
        _library_paper_card(paper, default_decision=default_decision, quality_display=quality_display)
        for paper in papers
    )


def _library_paper_card(
    paper: LibraryPaper,
    default_decision: str = "all",
    quality_display: QualityDisplayConfig | None = None,
) -> str:
    details_tags = _all_tag_badges(paper.tags)
    sources = paper.sources or [paper.source]
    source_badges = "".join(f'<span class="badge source">{escape(_source_label(source))}</span>' for source in sources)
    source_names = ", ".join(_source_label(source) for source in sources)
    link = f'<a class="paper-link" href="{escape(paper.url)}">Open paper</a>' if paper.url else '<span class="paper-link disabled">No link available</span>'
    detail_link = f'<a class="paper-detail-link" href="{escape(_paper_detail_url(paper))}">Research card</a>'
    secondary_links = _secondary_links(paper)
    published = _published_text(paper)
    search_text = " ".join([paper.title, paper.authors_text, paper.abstract_summary, paper.reason, paper.research_note or "", " ".join(paper.tags), " ".join(sources), paper.decision]).lower()
    tag_text = " ".join(paper.tags)
    source_text = " ".join(sources)
    density = "primary" if paper.decision == "relevant" else "compact"
    pinned_detail = "<li>Pinned for thesis review.</li>" if paper.pinned else ""
    status_detail = f"<li>Review status: {escape(paper.review_status)}</li>" if paper.review_status else ""
    note = f'<p class="research-note"><strong>Research note</strong> {escape(paper.research_note)}</p>' if paper.research_note else ""
    relevance_label = paper.relevance_label or _relevance_label(paper)
    ids = _identifier_list(paper)
    more_items = "".join(f"<li>{item}</li>" for item in ids) or "<li>No additional identifiers.</li>"
    hidden = " hidden" if default_decision != "all" and paper.decision != default_decision else ""
    new_badge = '<span class="new-badge" title="New in the last 24 hours" aria-label="New in the last 24 hours">New</span>' if paper.is_new else ""
    first_seen_text = _first_seen_display(paper.first_seen_at)
    quality_summary = _paper_quality_summary(paper, quality_display)
    quality_metadata = _paper_quality_metadata(paper, quality_display)
    quality_score_data = "" if paper.quality_score is None else str(paper.quality_score)
    combined_score_data = "" if paper.combined_rank_score is None else f"{paper.combined_rank_score:.6f}"
    return f"""
    <article class="paper-card {escape(density)}{' quality-downranked' if paper.quality_downranked else ''}" data-source="{escape(paper.source)}" data-sources="{escape(source_text)}" data-decision="{escape(paper.decision)}" data-tags="{escape(tag_text)}" data-latest-run="{str(paper.newly_discovered_in_latest_run).lower()}" data-is-new="{str(paper.is_new).lower()}" data-published="{escape(paper.published_date or '')}" data-first-seen="{escape(paper.first_seen_date)}" data-score="{paper.score}" data-pinned="{str(paper.pinned).lower()}" data-future-date="{str(paper.future_date).lower()}" data-date-bucket="{_latest_relevant_date_bucket(paper)}" data-title="{escape(paper.title.lower())}" data-search="{escape(search_text)}" data-quality-status="{escape(paper.quality_status)}" data-quality-score="{quality_score_data}" data-quality-recommendation="{escape(paper.quality_recommendation or 'unknown')}" data-quality-confidence="{escape(paper.quality_confidence or 'unknown')}" data-quality-scope="{escape(paper.quality_scope or 'metadata_only')}" data-quality-downranked="{str(paper.quality_downranked).lower()}" data-combined-score="{combined_score_data}"{hidden}>
      <div class="paper-main">
        <h3>{escape(paper.title)}{new_badge}</h3>
        <p class="meta">{escape(paper.authors_text)} · {escape(published)} · Source: {escape(source_names)}</p>
        <p class="reason"><strong>Topic match:</strong> {escape(_short_reason(paper))}</p>
        {quality_summary}
      </div>
      <div class="paper-side">
        {link}
        {detail_link}
        <details class="paper-more">
          <summary>More metadata</summary>
          <p class="abstract-summary">{escape(paper.abstract_summary)}</p>
          {note}
          <div class="details-group">
            <strong>Review metadata</strong>
            <ul>
              <li>Decision: {escape(_decision_label(paper.decision))}</li>
              <li>Internal screening score: {paper.score}/100</li>
              <li>Screening category: {escape(relevance_label)}</li>
              {pinned_detail}
              {status_detail}
            </ul>
          </div>
          <div class="details-group"><strong>Sources</strong><div class="tags">{source_badges}</div></div>
          <div class="details-group"><strong>Tags</strong><div class="tags">{details_tags}</div></div>
          <ul>
            <li>First seen by Paper Scout: {escape(first_seen_text)}</li>
            {more_items}
          </ul>
          {secondary_links}
          <p class="details-reason"><strong>Screening rationale</strong> {escape(paper.reason)}</p>
          {quality_metadata}
          <button class="citation-button" type="button" data-citation="{escape(paper.citation)}">Copy citation</button>
          <span class="copy-status" aria-live="polite"></span>
        </details>
      </div>
    </article>
    """


def _assessment_label(paper: LibraryPaper) -> str:
    if getattr(paper, "quality_earlier_revision", False):
        return "Earlier version assessed. Current revision unreviewed."
    if paper.quality_status == "pass":
        # A pass is two language models reading the manuscript, not peer review. Passes
        # from a superseded gate keep their decision but say which standard they met.
        # v4 and v5 passes meet the same blind two-model standard.
        return ("Passed AI screen" if paper.quality_gate_version in BLIND_PROMOTION_GATE_VERSIONS
                else "Passed earlier AI screen")
    if (getattr(paper, "quality_promotion", None) or {}).get("injection_scan", {}).get("matches"):
        return "Held: text addressed to AI reviewers"
    if paper.quality_status == "insufficient":
        return "Scientifically insufficient"
    outcome = paper.quality_promotion.get("outcome")
    if outcome == "adjudication_deferred":
        return "Awaiting second AI review"
    plan = paper.quality_promotion.get("adjudication") or {}
    if (paper.quality_status == "uncertain" and outcome == "success" and plan.get("mode") == "not_required"
            and paper.quality_full_text_assessed):
        # Only the first model read it: its uncertain verdict already rules promotion out.
        return "First AI review inconclusive"
    if (paper.quality_status == "uncertain"
            and paper.quality_assessor_type in {"llm", "hybrid"}
            and paper.quality_full_text_assessed
            and outcome in {None, "success", "scientific"}):
        return "AI assessment inconclusive"
    if outcome and outcome not in {"success", "scientific", "not_assessed"}:
        return "AI assessment unavailable"
    if paper.decision != "relevant":
        return "Possible topical match"
    return "Awaiting AI assessment"


def _paper_quality_summary(paper: LibraryPaper, display: QualityDisplayConfig | None = None) -> str:
    return f'<p class="quality-summary"><strong>{_assessment_label(paper)}</strong></p>'


def _paper_quality_metadata(paper: LibraryPaper, display: QualityDisplayConfig | None = None) -> str:
    if paper.combined_rank_score is None:
        return ""
    if paper.quality_assessment_version is None:
        return ""
    if paper.quality_score is None:
        return '<div class="details-group"><strong>Scholarly quality</strong><p>Not enough evidence assessed yet.</p></div>'
    dimensions = "".join(
        f"<li>{escape(name.replace('_', ' ').title())}: {escape('unknown' if score is None else f'{score}/5')}</li>"
        for name, score in paper.quality_dimension_scores.items()
    ) or "<li>No dimension scores recorded.</li>"
    active = display or QualityDisplayConfig()
    evidence = "".join(
        f"<li>{escape(str(item.get('paraphrase') or item.get('explanation') or 'Evidence signal'))}"
        f"{_evidence_page_suffix(item, ' (page ', ')')}</li>"
        for item in paper.quality_evidence[:8]
    ) if active.show_evidence else ""
    evidence = evidence or "<li>Evidence display is disabled or no excerpts were recorded.</li>"
    cap = (
        f"<li>Applied score cap: {paper.quality_applied_score_cap}/100 - {escape(paper.quality_applied_score_cap_reason or '')}</li>"
        if paper.quality_applied_score_cap is not None
        else ""
    )
    return f"""
    <details class="quality-evidence">
      <summary>Scholarly quality evidence</summary>
      <p>{escape(paper.quality_summary or 'Automated assessment summary unavailable.')}</p>
      <ul>
        <li>Recommendation: {escape((paper.quality_recommendation or 'unknown').replace('_', ' '))}</li>
        <li>Confidence: {escape(paper.quality_confidence or 'unknown')}</li>
        <li>Assessment scope: {escape((paper.quality_scope or 'metadata_only').replace('_', ' '))}</li>
        <li>Paper type: {escape((paper.quality_paper_type or 'unclear').replace('_', ' '))}</li>
        <li>Assessment: {escape(paper.quality_assessment_version or 'unknown')} / rubric {escape(paper.quality_rubric_version or 'unknown')}</li>
        <li>Assessor: {escape(paper.quality_assessor_type or 'unknown')}{f' ({escape(paper.quality_assessor_model)})' if paper.quality_assessor_model else ''}</li>
        {cap}
      </ul>
      <h4>Dimension scores</h4><ul>{dimensions}</ul>
      <h4>Evidence</h4><ul>{evidence}</ul>
    </details>
    """


def _evidence_page_suffix(item: dict[str, object], prefix: str, suffix: str = "") -> str:
    pages = sorted(set(item.get("pages") or []))
    if pages:
        label = str(pages[0]) if len(pages) == 1 else (f"{pages[0]}–{pages[-1]}" if pages == list(range(pages[0], pages[-1] + 1)) else ", ".join(map(str, pages)))
        return f"{prefix.replace('page ', 'pages ') if len(pages) > 1 else prefix}{label}{suffix}"
    page = item.get("page")
    return f"{prefix}{int(page)}{suffix}" if page else ""


def _quality_evidence_detail(item: dict[str, object]) -> str:
    claim = escape(str(item.get('paraphrase', '')))
    location = _evidence_page_suffix(item, ' — page ')
    if not item.get('evidence_ids'):
        return f"<li>{claim}{location}</li>"
    snippets = ''.join(f"<blockquote>{escape(str(b.get('text', '')))}</blockquote>" for b in item.get('source_blocks', []))
    explanation = escape(str(item.get('explanation', '')))
    support = escape(str(item.get('support_status') or 'unreviewed'))
    kind = 'Assessor inference' if item.get('statement_kind') == 'assessor_inference' else 'Attributed source statement' if item.get('statement_kind') == 'source_claim' else 'Assessor’s interpretation'
    if item.get('claim_role') == 'artifact_availability':kind = 'Artifact link stated by the manuscript; not independently checked'
    verification = item.get('support_verification') or {}
    verification_label = ' Claim/evidence check: ' + escape(str(verification.get('status'))) + '.' if verification else ''
    return (f"<li><strong>{escape(str(item.get('dimension', '')).replace('_', ' ').capitalize())}{location}</strong>"
            f"<p>{claim}</p><p>{kind}: {support}. {explanation}{verification_label}</p>"
            f"<details><summary>Canonical source evidence</summary>{snippets}</details></li>")


def _visible_tag_badges(tags: list[str], limit: int = 4) -> str:
    if not tags:
        return '<span class="badge tag">untagged</span>'
    visible = tags[:limit]
    badges = "".join(f'<span class="badge tag">{escape(tag)}</span>' for tag in visible)
    remaining = len(tags) - len(visible)
    if remaining > 0:
        badges += f'<span class="badge tag tag-more">+{remaining} more</span>'
    return badges


def _all_tag_badges(tags: list[str]) -> str:
    return "".join(f'<span class="badge tag">{escape(tag)}</span>' for tag in tags) or '<span class="badge tag">untagged</span>'


def _secondary_links(paper: LibraryPaper) -> str:
    primary = paper.url
    links: list[tuple[str, str]] = []
    for url in paper.alternate_urls:
        if not url or url == primary:
            continue
        label = _url_label(url)
        if (label, url) not in links:
            links.append((label, url))
    if not links:
        return ""
    rendered = "".join(f'<a href="{escape(url)}">{escape(label)}</a>' for label, url in links[:4])
    return f'<div class="secondary-links">{rendered}</div>'


def _identifier_list(paper: LibraryPaper) -> list[str]:
    identifiers: list[str] = []
    if paper.doi:
        identifiers.append(f"DOI: {escape(paper.doi)}")
    if paper.arxiv_id:
        identifiers.append(f"arXiv: {escape(paper.arxiv_id)}")
    if paper.semantic_scholar_id:
        identifiers.append(f"Semantic Scholar: {escape(paper.semantic_scholar_id)}")
    if paper.openalex_id:
        identifiers.append(f"OpenAlex: {escape(paper.openalex_id)}")
    for source, values in paper.source_ids.items():
        if values:
            identifiers.append(f"{escape(_source_label(source))} IDs: {escape(', '.join(values))}")
    return _ordered_unique(identifiers)


def _ssrn_id(paper: LibraryPaper) -> str | None:
    candidates = [paper.doi or "", paper.url or "", *paper.alternate_urls]
    for candidate in candidates:
        match = re.search(r"(?:ssrn\.|abstract_id=)(\d+)", candidate, flags=re.IGNORECASE)
        if match:
            return match.group(1)
    return None


def _url_label(url: str) -> str:
    if "doi.org" in url:
        return "DOI"
    if "arxiv.org" in url:
        return "arXiv"
    if "semanticscholar.org" in url:
        return "Semantic Scholar"
    if "openalex.org" in url:
        return "OpenAlex"
    return "Alternate link"


def _paper_cards(papers: list[ParsedPaper], density: str) -> str:
    if not papers:
        return '<p class="empty">No papers in this section.</p>'
    return "\n".join(_paper_card(paper, density) for paper in papers)


def _paper_card(paper: ParsedPaper, density: str) -> str:
    tags = "".join(f'<span class="badge tag">{escape(tag)}</span>' for tag in paper.tags) or '<span class="badge tag">untagged</span>'
    link = f'<a class="paper-link" href="{escape(paper.url)}">Open paper</a>' if paper.url else '<span class="paper-link disabled">No link available</span>'
    search_text = " ".join([paper.title, paper.abstract_summary, " ".join(paper.tags), paper.source, paper.decision]).lower()
    return f"""
    <article class="paper-card {escape(density)}" data-source="{escape(paper.source)}" data-decision="{escape(paper.decision)}" data-search="{escape(search_text)}">
      <div class="paper-main">
        <h3>{escape(paper.title)}</h3>
        <p class="meta">{escape(paper.authors)} · Published {escape(paper.date)} · Source: {escape(paper.source)}</p>
        <p class="reason"><strong>Topic match:</strong> {escape(paper.reason)}</p>
      </div>
      <div class="paper-side">
        {link}
        <details class="paper-more">
          <summary>More metadata</summary>
          <p class="abstract-summary">{escape(paper.abstract_summary)}</p>
          <div class="details-group">
            <strong>Review metadata</strong>
            <ul>
              <li>Decision: {escape(paper.decision)}</li>
              <li>Internal screening score: {escape(paper.score)}</li>
            </ul>
          </div>
          <div class="details-group"><strong>Tags</strong><div class="tags">{tags}</div></div>
        </details>
        <details class="citation"><summary>Copy citation</summary><textarea readonly>{escape(paper.citation)}</textarea></details>
      </div>
    </article>
    """


def _section_count(digest: ParsedDigest, section: str) -> int:
    return sum(1 for paper in digest.papers if paper.section == section)


def _source_label(source: str) -> str:
    labels = {
        "huggingface": "Hugging Face Daily Papers",
        "arxiv": "arXiv",
        "openalex": "OpenAlex",
        "semantic_scholar": "Semantic Scholar",
        "ssrn": "SSRN",
    }
    return labels.get(source, source)


def _decision_label(decision: str) -> str:
    return "Highly relevant" if decision == "relevant" else "Possible match" if decision == "maybe" else decision


def _published_text(paper: LibraryPaper) -> str:
    precision = _publication_precision(paper)
    if precision == "year":
        year = paper.publication_year or _paper_year_from_value(paper.published_date)
        return f"Published date unavailable · Year: {year}" if year else "Publication date unavailable"
    if not paper.published_date:
        return "Publication date unavailable"
    if paper.future_date:
        return f"Date from source {paper.published_date}"
    if paper.publication_date_source == "ssrn":
        return f"Date written {paper.published_date}"
    return f"Published {paper.published_date}"


def _publication_precision(paper: LibraryPaper) -> str:
    return paper.publication_date_precision or publication_date(paper.published_date, paper.publication_date_source, paper.publication_year).precision


def _paper_year_from_value(value: object) -> str | None:
    match = re.match(r"(\d{4})", str(value or ""))
    return match.group(1) if match else None


def _date_confidence(precision: str | None, source: str | None) -> str | None:
    if not precision or precision == "unknown":
        return None
    if precision == "year":
        return "low"
    if source in {"arxiv", "ssrn"}:
        return "high"
    if source and source.startswith(("crossref-created", "crossref-deposited")):
        return "low"
    if source and source.startswith("crossref"):
        return "medium"
    return "medium"


def _short_reason(paper: LibraryPaper) -> str:
    reason = (paper.research_note or paper.reason).strip() or (paper.relevance_label or _relevance_label(paper))
    sentence = re.split(r"(?<=[.!?])\s+", reason, maxsplit=1)[0].strip()
    return sentence if sentence else reason


def _papers_csv(papers: list[LibraryPaper]) -> str:
    output = io.StringIO()
    writer = csv.DictWriter(
        output,
        fieldnames=[
            "title",
            "authors",
            "publication_date",
            "first_seen_date",
            "relevance_decision",
            "relevance_score",
            "tags",
            "sources",
            "url",
            "doi",
            "arxiv_id",
            "publication_year",
            "publication_date_precision",
            "publication_date_source",
            "publication_date_confidence",
            "effective_sort_date",
            "publication_status",
            "quality_status",
            "quality_rationale",
            "quality_uncertainty",
            "quality_full_text_assessed",
            "quality_score",
            "quality_recommendation",
            "quality_confidence",
            "quality_assessment_scope",
            "quality_paper_type",
            "quality_assessment_version",
            "quality_rubric_version",
            "quality_assessor_type",
            "quality_assessor_model",
            "quality_assessed_at",
            "quality_summary",
            "quality_strengths",
            "quality_concerns",
            "quality_missing_information",
            "quality_score_cap",
            "quality_score_cap_reason",
            "combined_rank_score",
            "quality_downranked",
            "quality_suppressed",
            "latest_revision_date",
            "source_updated_date",
            "first_seen_at",
        ],
        lineterminator="\n",
    )
    writer.writeheader()
    for paper in papers:
        writer.writerow(
            {
                "title": paper.title,
                "authors": paper.authors_text,
                "publication_date": paper.published_date or "",
                "latest_revision_date": (paper.updated_date or "") if paper.source == "arxiv" else "",
                "first_seen_at": paper.first_seen_at or "",
                "source_updated_date": paper.updated_date or "",
                "first_seen_date": paper.first_seen_date,
                "relevance_decision": paper.decision,
                "relevance_score": paper.score,
                "tags": "; ".join(paper.tags),
                "sources": "; ".join(paper.sources or [paper.source]),
                "url": paper.url or "",
                "doi": paper.doi or "",
                "arxiv_id": paper.arxiv_id or "",
                "publication_year": paper.publication_year or "",
                "publication_date_precision": _publication_precision(paper),
                "publication_date_source": paper.publication_date_source or "",
                "publication_date_confidence": paper.publication_date_confidence or "",
                "effective_sort_date": _latest_relevant_date(paper) or "",
                "publication_status": paper.publication_status,
                "quality_status": paper.quality_status,
                "quality_rationale": paper.quality_rationale,
                "quality_uncertainty": paper.quality_uncertainty,
                "quality_full_text_assessed": paper.quality_full_text_assessed,
                "quality_score": "" if paper.quality_score is None else paper.quality_score,
                "quality_recommendation": paper.quality_recommendation or "unknown",
                "quality_confidence": paper.quality_confidence or "unknown",
                "quality_assessment_scope": paper.quality_scope or "metadata_only",
                "quality_paper_type": paper.quality_paper_type or "unclear",
                "quality_assessment_version": paper.quality_assessment_version or "",
                "quality_rubric_version": paper.quality_rubric_version or "",
                "quality_assessor_type": paper.quality_assessor_type or "",
                "quality_assessor_model": paper.quality_assessor_model or "",
                "quality_assessed_at": paper.quality_assessed_at or "",
                "quality_summary": paper.quality_summary or "",
                "quality_strengths": "; ".join(paper.quality_strengths),
                "quality_concerns": "; ".join(paper.quality_concerns),
                "quality_missing_information": "; ".join(paper.quality_missing_information),
                "quality_score_cap": "" if paper.quality_applied_score_cap is None else paper.quality_applied_score_cap,
                "quality_score_cap_reason": paper.quality_applied_score_cap_reason or "",
                "combined_rank_score": "" if paper.combined_rank_score is None else f"{paper.combined_rank_score:.4f}",
                "quality_downranked": paper.quality_downranked,
                "quality_suppressed": paper.quality_suppressed,
            }
        )
    return output.getvalue()


def _papers_bibtex(papers: list[LibraryPaper]) -> str:
    entries = [_paper_bibtex(paper) for paper in papers]
    return "\n\n".join(entries) + ("\n" if entries else "")


def _paper_bibtex(paper: LibraryPaper) -> str:
    year = _paper_year(paper) or _paper_year(LibraryPaper(**{**paper.__dict__, "published_date": paper.first_seen_date}))
    key = _bibtex_key(paper, year)
    note = f"Paper Scout relevance: {_decision_label(paper.decision)} ({paper.score}/100)"
    if paper.quality_score is not None:
        note += (
            f"; automated scholarly quality: {paper.quality_score}/100, "
            f"{paper.quality_recommendation or 'unknown'}, {paper.quality_confidence or 'unknown'} confidence, "
            f"{(paper.quality_scope or 'metadata_only').replace('_', ' ')}"
        )
    fields = [
        ("title", paper.title),
        ("author", " and ".join(paper.authors) if paper.authors else ""),
        ("year", year),
        ("url", paper.url or ""),
        ("doi", paper.doi or ""),
        ("eprint", paper.arxiv_id or ""),
        ("note", note),
    ]
    rendered = [f"  {name} = {{{_bibtex_escape(value)}}}" for name, value in fields if value]
    return "@misc{" + key + ",\n" + ",\n".join(rendered) + "\n}"


def _bibtex_key(paper: LibraryPaper, year: str) -> str:
    first = _normalized_title(paper.authors[0]).split(" ")[-1] if paper.authors else "paper"
    title_word = _normalized_title(paper.title).split(" ")[0] if _normalized_title(paper.title) else "memory"
    return re.sub(r"[^A-Za-z0-9_:-]", "", f"{first}{year or 'n.d.'}{title_word}")


def _write_metadata_quality_report(report_dir: Path, report_date: str, papers: list[LibraryPaper], relevance_profile: str = "agent_memory") -> None:
    report_dir.mkdir(parents=True, exist_ok=True)
    year_only = [paper for paper in papers if _publication_precision(paper) == "year"]
    high_without_exact = [paper for paper in papers if paper.decision == "relevant" and precision_rank(_publication_precision(paper)) < precision_rank("day")]
    future_or_imprecise = [paper for paper in papers if paper.future_date or _publication_precision(paper) in {"year", "month"}]
    high_generic_reason = [
        paper
        for paper in papers
        if paper.decision == "relevant"
        and re.search(r"peripheral|does not clearly|mentions memory", paper.reason, flags=re.I)
    ]
    biological_terms = re.compile(r"protein synthesis|fear memory|neural inactivation|hippocampus|amygdala|animal memory|human cognitive|psychology|neuroscience", re.I)
    biological_high = [paper for paper in papers if paper.decision == "relevant" and biological_terms.search(" ".join([paper.title, paper.abstract_summary, paper.reason]))]
    maybe_core = [
        paper
        for paper in papers
        if paper.decision == "maybe"
        and re.search(r"agent[- ]native memory|llm agents?.{0,80}memory|memory systems?.{0,80}llm agents?|autonomous llm agents?.{0,80}memory", " ".join([paper.title, paper.abstract_summary]), flags=re.I)
    ]
    persistent_reason_without_memory = [
        paper
        for paper in papers
        if re.search(r"persistent or long[- ]term memory", paper.reason, flags=re.I)
        and not _has_explicit_agent_memory_evidence(paper)
    ]
    high_agentic_without_memory = [
        paper
        for paper in papers
        if paper.score >= 70
        and re.search(r"\bagentic ai\b|\bagentic artificial intelligence\b|\borchestration\b|\bexecution layers?\b", " ".join([paper.title, paper.abstract_summary]), flags=re.I)
        and not _has_explicit_agent_memory_evidence(paper)
    ]
    enrichment_warnings = [paper for paper in papers if paper.metadata_warnings]
    ssrn_or_doi_weak = [
        paper
        for paper in papers
        if precision_rank(_publication_precision(paper)) < precision_rank("day")
        and (
            (paper.url and "ssrn.com" in paper.url)
            or (paper.doi and paper.doi.lower().startswith("10.2139/ssrn."))
            or any("ssrn.com" in url for url in paper.alternate_urls)
        )
    ]
    first_seen_sort_fallback = [
        paper
        for paper in papers
        if _latest_relevant_date(paper) == paper.first_seen_date and _publication_precision(paper) in {"unknown", "year"}
    ]
    low_confidence_dates = [
        paper
        for paper in papers
        if paper.publication_date_confidence == "low"
        or (paper.publication_date_source or "").startswith(("crossref-created", "crossref-deposited"))
    ]
    lines = [
        f"# Paper Scout Metadata Quality - {report_date}",
        "",
        f"- **Year-only publication dates:** {len(year_only)}",
        f"- **SSRN/DOI date enrichment warnings:** {len(enrichment_warnings)}",
        f"- **SSRN/DOI papers still without exact dates:** {len(ssrn_or_doi_weak)}",
        f"- **First-seen sort fallbacks:** {len(first_seen_sort_fallback)}",
        f"- **Low-confidence date fields:** {len(low_confidence_dates)}",
        f"- **Highly relevant without exact date:** {len(high_without_exact)}",
        f"- **Biological/cognitive high-relevance risks:** {len(biological_high)}",
        f"- **Highly relevant with generic/peripheral reasons:** {len(high_generic_reason)}",
        f"- **Future or imprecise source dates:** {len(future_or_imprecise)}",
        "",
    ]
    if relevance_profile == "agent_memory":
        lines[11:11] = [
            f"- **Persistent-memory reason without explicit memory evidence:** {len(persistent_reason_without_memory)}",
            f"- **High-scoring agentic-AI papers without explicit memory evidence:** {len(high_agentic_without_memory)}",
            f"- **Maybe papers with core memory phrases:** {len(maybe_core)}",
        ]
    sections = [
        ("Year-Only Publication Dates", year_only),
        ("SSRN/DOI Date Enrichment Warnings", enrichment_warnings),
        ("SSRN/DOI Papers Still Without Exact Dates", ssrn_or_doi_weak),
        ("First-Seen Sort Fallbacks", first_seen_sort_fallback),
        ("Low-Confidence Date Fields", low_confidence_dates),
        ("Highly Relevant Without Exact Date", high_without_exact),
        ("Biological/Cognitive High-Relevance Risks", biological_high),
        ("Highly Relevant With Generic Reasons", high_generic_reason),
        ("Future Or Imprecise Source Dates", future_or_imprecise),
    ]
    if relevance_profile == "agent_memory":
        sections[9:9] = [
            ("Persistent-Memory Reasons Without Explicit Memory Evidence", persistent_reason_without_memory),
            ("High-Scoring Agentic-AI Papers Without Explicit Memory Evidence", high_agentic_without_memory),
            ("Maybe Papers With Core Memory Phrases", maybe_core),
        ]
    for title, items in sections:
        lines.extend([f"## {title}", ""])
        if not items:
            lines.extend(["- None", ""])
            continue
        for paper in items[:50]:
            date_text = paper.published_date or "unknown"
            lines.append(f"- **{paper.title}** — {paper.decision}, {date_text}, precision={_publication_precision(paper)}, source={paper.publication_date_source or 'unknown'}")
            for warning in paper.metadata_warnings[:3]:
                lines.append(f"  - {warning}")
        lines.append("")
    (report_dir / f"metadata-quality-{report_date}.md").write_text("\n".join(lines), encoding="utf-8")


def _has_explicit_agent_memory_evidence(paper: LibraryPaper) -> bool:
    text = " ".join([paper.title, paper.abstract_summary, paper.reason, " ".join(paper.tags)]).lower()
    patterns = [
        r"\bagent[- ]native memory\b",
        r"\bagent memory\b",
        r"\bmemory systems?\b",
        r"\bmemory modules?\b",
        r"\bpersistent memory\b",
        r"\blong[- ]term memory\b",
        r"\b(episodic|semantic|procedural) memory\b",
        r"\bmemory (storage|retrieval|update|consolidation|governance|policy|benchmark|evaluation)\b",
        r"\bshared memory\b",
        r"\bparametric memory\b",
        r"\bengram\b",
    ]
    return any(re.search(pattern, text) for pattern in patterns)


def _bibtex_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")


STYLE_CSS = """
:root {
  color-scheme: light;
  --bg: #f5f5f7;
  --surface: #ffffff;
  --surface-soft: #fbfbfd;
  --surface-muted: #f1f3f6;
  --text: #1d1d1f;
  --muted: #5f6369;
  --faint: #7b8088;
  --line: #d9dde4;
  --line-soft: #e8ebf0;
  --accent: #1769d2;
  --accent-strong: #0a4fa8;
  --accent-soft: #edf5ff;
  --success-soft: #edf8f2;
  --success-text: #25684a;
  --warning-soft: #fff7e8;
  --warning-text: #805a1d;
  --shadow: rgba(28, 35, 48, .08);
  --radius-lg: 1.35rem;
  --radius-md: .95rem;
  --radius-sm: .65rem;
  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display", "Segoe UI", sans-serif;
  --font-mono: "SFMono-Regular", ui-monospace, Menlo, Monaco, Consolas, monospace;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: linear-gradient(180deg, #fbfbfd 0%, var(--bg) 28rem);
  color: var(--text);
  font: 16px/1.58 var(--font-sans);
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
body::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  background: radial-gradient(circle at 50% -12rem, rgba(23, 105, 210, .08), transparent 34rem);
}
a {
  color: var(--accent-strong);
  text-decoration-thickness: .08em;
  text-underline-offset: .18em;
}
a:hover { color: var(--accent); }
button, input, textarea, select { font: inherit; }
button, a, input, summary, textarea, select {
  transition: background-color .18s ease, border-color .18s ease, color .18s ease, box-shadow .18s ease, transform .18s ease;
}
button:focus-visible, a:focus-visible, input:focus-visible, summary:focus-visible, textarea:focus-visible, select:focus-visible {
  outline: 3px solid rgba(23, 105, 210, .26);
  outline-offset: 3px;
}
.skip-link {
  position: absolute;
  left: 1rem;
  top: .75rem;
  z-index: 2;
  transform: translateY(-160%);
  background: var(--text);
  color: var(--surface);
  padding: .55rem .8rem;
  border-radius: var(--radius-sm);
}
.skip-link:focus { transform: translateY(0); }
.page {
  width: min(1040px, calc(100% - 40px));
  margin: 0 auto;
  padding: 28px 0 68px;
}
.top-nav {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  align-items: center;
  padding-bottom: 1.75rem;
}
.brand {
  color: var(--text);
  font-weight: 650;
  text-decoration: none;
  letter-spacing: -.01em;
}
.nav-links { display: flex; gap: 1rem; flex-wrap: wrap; justify-content: flex-end; }
.nav-links a {
  color: var(--muted);
  font-size: .94rem;
  font-weight: 520;
  text-decoration: none;
}
.nav-links a:hover { color: var(--accent-strong); }
.briefing-hero, .archive-hero { padding: .8rem 0 2rem; }
.library-hero {
  max-width: 48rem;
  padding: 1.2rem 0 .8rem;
}
.hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(220px, 280px);
  gap: clamp(1.5rem, 4vw, 3.25rem);
  align-items: end;
}
.eyebrow, .section-kicker, .summary-strip span, .control-group > span, .search-field span, .select-field span {
  margin: 0;
  color: var(--faint);
  font-size: .78rem;
  font-weight: 650;
  letter-spacing: .04em;
  text-transform: uppercase;
}
h1, h2, h3 { margin: 0; text-wrap: balance; }
h1 {
  max-width: 15ch;
  font-size: clamp(2.85rem, 6vw, 5.35rem);
  line-height: .92;
  letter-spacing: -.045em;
  font-weight: 720;
}
.archive-hero h1 { max-width: 15ch; font-size: clamp(2.7rem, 5.6vw, 4.8rem); }
.library-hero h1 {
  max-width: 14ch;
  font-size: clamp(3rem, 6vw, 5.6rem);
}
h2 {
  font-size: clamp(1.7rem, 3vw, 2.45rem);
  line-height: 1.05;
  letter-spacing: -.03em;
  font-weight: 690;
}
h3 {
  font-size: clamp(1.18rem, 1.8vw, 1.55rem);
  line-height: 1.2;
  letter-spacing: -.018em;
  font-weight: 650;
}
.hero-copy {
  max-width: 38rem;
  margin: 1.15rem 0 0;
  color: var(--muted);
  font-size: clamp(1.05rem, 2vw, 1.22rem);
  line-height: 1.55;
  text-wrap: pretty;
}
.hero-actions { display: flex; flex-wrap: wrap; gap: .7rem; margin-top: 1.55rem; }
.hero-line {
  margin: 1rem 0 0;
  color: var(--faint);
  font-family: var(--font-mono);
  font-size: .9rem;
  line-height: 1.6;
  font-variant-numeric: tabular-nums;
  overflow-wrap: anywhere;
}
.button, .paper-link, .citation-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 2.55rem;
  border-radius: 999px;
  padding: .66rem .95rem;
  font-size: .93rem;
  font-weight: 620;
  text-decoration: none;
}
.button.primary, .paper-link {
  background: var(--accent);
  color: #fff;
  box-shadow: 0 10px 24px rgba(23, 105, 210, .18);
}
.paper-detail-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 2.35rem;
  border: 1px solid var(--line-soft);
  border-radius: 999px;
  padding: .56rem .86rem;
  background: rgba(255, 255, 255, .72);
  color: var(--accent-strong);
  font-size: .9rem;
  font-weight: 610;
  text-decoration: none;
}
.button.secondary {
  background: rgba(255, 255, 255, .74);
  border: 1px solid var(--line-soft);
  color: var(--accent-strong);
}
.button:hover, .paper-link:hover, .paper-detail-link:hover { transform: translateY(-1px); }
.button:active, .paper-link:active, .paper-detail-link:active, button:active { transform: translateY(1px); }
.digest-note {
  background: rgba(255, 255, 255, .78);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-lg);
  box-shadow: 0 16px 40px var(--shadow);
  padding: 1.15rem;
}
.digest-note span, .digest-note a {
  display: block;
}
.digest-note span { color: var(--faint); font-size: .82rem; font-weight: 600; }
.digest-note strong {
  display: block;
  margin: .2rem 0 .75rem;
  font-family: var(--font-mono);
  font-size: 1.45rem;
  font-variant-numeric: tabular-nums;
}
.recommended-section {
  margin-top: 1.5rem;
  padding: 1.35rem;
  background: rgba(255, 255, 255, .64);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-lg);
}
.recommended-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(17rem, 1fr));
  gap: .9rem;
}
.recommended-card {
  display: flex;
  flex-direction: column;
  gap: .7rem;
  min-height: 100%;
  padding: 1rem;
  background: var(--surface);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
  box-shadow: 0 14px 34px var(--shadow);
}
.recommended-card h3 {
  margin: .1rem 0 0;
  font-size: clamp(1.18rem, 1.7vw, 1.55rem);
}
.recommended-card .paper-link { margin-top: auto; }
.recommended-card .reason {
  margin: 0;
  padding: .65rem .75rem;
}
.export-strip {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: .55rem;
  margin: 1.2rem 0;
  padding: .8rem .9rem;
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
  background: rgba(255, 255, 255, .72);
}
.export-strip span {
  color: var(--muted);
  font-weight: 620;
  margin-right: .25rem;
}
.export-strip a {
  padding: .38rem .58rem;
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-sm);
  color: var(--accent-strong);
  text-decoration: none;
  font-size: .88rem;
  font-weight: 600;
}
.summary-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(7rem, 1fr));
  gap: 0;
  margin: 1.45rem 0 1.2rem;
  background: rgba(255, 255, 255, .86);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: 0 16px 44px var(--shadow);
}
.summary-strip div { padding: .95rem 1rem; border-left: 1px solid var(--line-soft); }
.summary-strip div:first-child { border-left: 0; }
.summary-strip strong {
  display: block;
  margin-top: .15rem;
  font-family: var(--font-mono);
  font-size: 1.05rem;
  font-variant-numeric: tabular-nums;
}
.summary-strip .source-summary {
  grid-column: 1 / -1;
  border-left: 0;
  border-top: 1px solid var(--line-soft);
}
.summary-strip .source-summary strong {
  font-size: .98rem;
  font-weight: 560;
}
.reading-controls {
  display: grid;
  grid-template-columns: minmax(18rem, 1fr) minmax(10rem, .38fr) minmax(11rem, .44fr) max-content;
  gap: .8rem;
  align-items: end;
  margin: .9rem 0 1.65rem;
  padding: .85rem;
  background: rgba(255, 255, 255, .78);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-lg);
  box-shadow: 0 14px 38px rgba(28, 35, 48, .055);
}
.search-field, .select-field, .control-group { display: grid; gap: .45rem; }
input[type="search"], input[type="number"], select {
  width: 100%;
  min-height: 2.8rem;
  border: 1px solid var(--line);
  border-radius: .8rem;
  background: var(--surface);
  color: var(--text);
  padding: .72rem .86rem;
  font-size: .96rem;
}
select {
  appearance: none;
  background-image: linear-gradient(45deg, transparent 50%, var(--faint) 50%), linear-gradient(135deg, var(--faint) 50%, transparent 50%);
  background-position: calc(100% - 18px) 50%, calc(100% - 13px) 50%;
  background-size: 5px 5px, 5px 5px;
  background-repeat: no-repeat;
  padding-right: 2rem;
}
input[type="search"]::placeholder { color: var(--faint); }
.quality-controls {
  grid-column: 1 / -1;
  padding-top: .15rem;
  color: var(--muted);
}
.quality-controls > summary {
  width: max-content;
  cursor: pointer;
  color: var(--accent-strong);
  font-size: .88rem;
  font-weight: 620;
}
.quality-control-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(9rem, 1fr));
  gap: .7rem;
  align-items: end;
  margin-top: .75rem;
  padding-top: .75rem;
  border-top: 1px solid var(--line-soft);
}
.segmented, .source-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: .35rem;
}
button {
  border: 1px solid var(--line-soft);
  background: var(--surface);
  color: var(--muted);
  border-radius: 999px;
  padding: .56rem .78rem;
  font-size: .88rem;
  font-weight: 580;
  cursor: pointer;
}
button:hover { border-color: var(--line); color: var(--text); background: var(--surface-soft); }
button.active { background: var(--text); border-color: var(--text); color: #fff; }
.toggle-control {
  display: inline-flex;
  gap: .55rem;
  align-items: center;
  min-height: 2.75rem;
  padding: .58rem .72rem;
  border: 1px solid var(--line-soft);
  border-radius: .85rem;
  background: var(--surface);
  color: var(--muted);
  font-size: .88rem;
  font-weight: 580;
}
.toggle-control input { accent-color: var(--accent); }
.tag-filter { min-width: 12rem; }
.topic-filter { min-width: 12rem; }
.tag-filter span { color: var(--faint); }
.sources { grid-column: 1 / -1; }
.paper-section { margin-top: 2.2rem; }
.section-heading {
  max-width: 44rem;
  margin-bottom: 1.05rem;
}
.section-heading p:not(.section-kicker) {
  margin: .7rem 0 0;
  color: var(--muted);
  font-size: 1rem;
}
.paper-card {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(8rem, 9.75rem);
  gap: clamp(1rem, 2.2vw, 1.55rem);
  margin: .72rem 0;
  padding: clamp(1rem, 1.8vw, 1.25rem);
  background: rgba(255, 255, 255, .92);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-lg);
  box-shadow: 0 14px 40px rgba(28, 35, 48, .055);
}
.paper-card.primary { border-color: rgba(23, 105, 210, .2); }
.paper-card.compact {
  background: rgba(255, 255, 255, .66);
  box-shadow: none;
  border-color: var(--line-soft);
  padding-top: 1rem;
  padding-bottom: 1rem;
  opacity: .78;
}
.paper-card.compact h3 {
  font-size: clamp(1.08rem, 1.5vw, 1.32rem);
}
.paper-card.quality-downranked {
  border-color: var(--line-soft);
}
.quality-summary {
  display: grid;
  gap: .28rem;
  margin-top: .8rem;
  padding: .68rem .75rem;
  border-left: 3px solid var(--accent);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  background: var(--accent-soft);
  color: var(--muted);
  font-size: .84rem;
}
.quality-summary strong { color: var(--text); font-size: .86rem; }
.quality-summary.quality-unknown { border-left-color: var(--line); background: var(--surface-muted); }
.quality-signal-list { margin: .25rem 0 0; padding-left: 1rem; }
.quality-signal-list li + li { margin-top: .18rem; }
.quality-evidence {
  margin: .8rem 0;
  padding: .7rem .75rem;
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-sm);
  background: var(--surface-soft);
}
.quality-evidence summary { cursor: pointer; color: var(--text); font-weight: 620; }
.quality-evidence h4, .quality-evidence h3 { margin: .8rem 0 .25rem; font-size: .92rem; }
.quality-detail-panel { border-left: 3px solid var(--accent); }
.quality-detail-panel h2 { margin-top: .25rem; font-size: 1.55rem; }
.quality-overview { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.quality-columns { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
.quality-columns h3 { margin-top: .8rem; font-size: 1rem; }
.quality-cap { padding: .65rem .75rem; background: var(--warning-soft); color: var(--warning-text); border-radius: var(--radius-sm); }
.paper-kicker, .tags { display: flex; gap: .45rem; flex-wrap: wrap; align-items: center; }
.paper-card h3 {
  display: flex;
  align-items: baseline;
  gap: .5rem;
  flex-wrap: wrap;
  margin-top: .55rem;
  font-size: clamp(1.16rem, 1.65vw, 1.46rem);
  overflow-wrap: anywhere;
}
.meta, .empty {
  color: var(--muted);
}
.meta { margin: .55rem 0 0; font-size: .95rem; }
.paper-dates {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, max-content));
  gap: .6rem 1rem;
  margin: .85rem 0 0;
}
.paper-dates div {
  padding: .52rem .62rem;
  background: var(--surface-soft);
  border: 1px solid var(--line-soft);
  border-radius: .72rem;
}
.paper-dates dt {
  color: var(--faint);
  font-size: .72rem;
  font-weight: 650;
}
.paper-dates dd {
  margin: .12rem 0 0;
  font-family: var(--font-mono);
  font-size: .9rem;
  font-weight: 650;
  font-variant-numeric: tabular-nums;
}
.reason {
  max-width: 68ch;
  margin: .55rem 0 0;
  padding: 0;
  border-left: 0;
  background: transparent;
  color: #334155;
  font-weight: 560;
}
.relevance-label {
  display: inline-flex;
  width: fit-content;
  margin: .65rem 0 0;
  padding: .28rem .55rem;
  border-radius: 999px;
  background: var(--accent-soft);
  color: var(--accent-strong);
  font-size: .82rem;
  font-weight: 650;
}
.research-note {
  margin: .85rem 0 0;
  padding: .75rem .85rem;
  border: 1px dashed var(--line);
  border-radius: var(--radius-sm);
  background: var(--surface-soft);
  color: var(--muted);
}
.research-note strong {
  display: block;
  color: var(--accent-strong);
  font-size: .78rem;
  text-transform: uppercase;
  letter-spacing: .05em;
}
.abstract-summary {
  max-width: 67ch;
  margin: .75rem 0;
  color: #383c43;
  text-wrap: pretty;
}
.badge {
  display: inline-flex;
  align-items: center;
  border-radius: 999px;
  padding: .2rem .5rem;
  border: 1px solid var(--line-soft);
  font-size: .76rem;
  font-weight: 620;
}
.source { background: var(--accent-soft); color: var(--accent-strong); border-color: #d5e8ff; }
.relevance { background: var(--warning-soft); color: var(--warning-text); border-color: #f3dfb9; }
.latest { background: var(--success-soft); color: var(--success-text); border-color: #cfe9dc; }
.pinned { background: #f2f0ff; color: #514a93; border-color: #ddd9ff; }
.review { background: #f4f4f6; color: #4f5560; border-color: var(--line-soft); }
.tag { background: #f4f5f7; color: #555b64; }
.new-badge {
  display: inline-flex;
  align-items: center;
  border-radius: 999px;
  padding: .16rem .42rem;
  border: 1px solid #cfe1f7;
  background: #eef6ff;
  color: #1e5f9f;
  font-size: .72rem;
  font-weight: 680;
  letter-spacing: .01em;
  vertical-align: middle;
}
.tags { margin-top: .65rem; }
.tag-more { color: var(--faint); }
.paper-side {
  display: flex;
  flex-direction: column;
  align-items: stretch;
  gap: .6rem;
}
.paper-link.disabled {
  background: var(--surface-muted);
  color: var(--faint);
  box-shadow: none;
}
.secondary-links {
  display: flex;
  flex-wrap: wrap;
  gap: .45rem;
}
.secondary-links a {
  display: inline-flex;
  align-items: center;
  min-height: 2rem;
  padding: .35rem .55rem;
  border: 1px solid var(--line-soft);
  border-radius: 999px;
  background: var(--surface);
  color: var(--accent-strong);
  font-size: .82rem;
  font-weight: 600;
  text-decoration: none;
}
.citation-button {
  border: 1px solid var(--line);
  background: var(--surface-soft);
  color: var(--accent-strong);
  cursor: pointer;
}
.paper-more {
  color: var(--muted);
  font-size: .84rem;
}
.paper-more summary {
  cursor: pointer;
  color: var(--faint);
  font-weight: 620;
}
.paper-more ul {
  margin: .55rem 0;
  padding-left: 1rem;
}
.details-group {
  margin: .75rem 0;
}
.details-group strong, .details-reason strong {
  display: block;
  color: var(--text);
  margin-bottom: .25rem;
  font-weight: 650;
}
.details-reason {
  margin: .75rem 0;
}
.citation-button:hover {
  background: var(--surface);
  border-color: var(--accent);
}
.copy-status {
  min-height: 1.2rem;
  color: var(--faint);
  font-size: .78rem;
}
.paper-detail-hero {
  margin-bottom: 2rem;
}
.paper-detail-actions {
  display: flex;
  flex-wrap: wrap;
  gap: .65rem;
  margin-top: 1.35rem;
}
.paper-detail-layout {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}
.detail-panel {
  background: rgba(255, 255, 255, .82);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
  padding: 1rem;
}
.detail-panel.wide {
  grid-column: 1 / -1;
}
.detail-panel p {
  margin: .35rem 0 0;
}
.detail-panel ul {
  margin: .55rem 0 0;
  padding-left: 1.1rem;
  color: var(--muted);
}
.detail-metadata {
  display: grid;
  gap: .55rem;
  margin: .5rem 0 0;
}
.detail-metadata div {
  display: grid;
  grid-template-columns: minmax(8rem, .65fr) 1fr;
  gap: .75rem;
  border-top: 1px solid var(--line-soft);
  padding-top: .55rem;
}
.detail-metadata dt {
  color: var(--faint);
  font-size: .84rem;
}
.detail-metadata dd {
  margin: 0;
  color: var(--text);
}
.structured-card-fields .structured-provenance {
  grid-column: 2;
  color: var(--faint);
  font-size: .8rem;
}
.structured-empty, .muted {
  color: var(--faint);
}
.citation summary {
  cursor: pointer;
  color: var(--muted);
  font-size: .88rem;
  font-weight: 600;
}
textarea {
  width: 100%;
  min-height: 6rem;
  margin-top: .55rem;
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-sm);
  background: var(--surface-soft);
  color: var(--text);
  padding: .7rem;
  resize: vertical;
}
.source-diagnostics {
  margin: 2.6rem 0 0;
  padding: .9rem 1rem;
  background: rgba(255, 255, 255, .58);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
  color: var(--muted);
}
.library-footer {
  display: grid;
  gap: .8rem;
  margin-top: 2.4rem;
  padding-top: 1.2rem;
  border-top: 1px solid var(--line);
}
.export-library, .technical-diagnostics {
  padding: .8rem .9rem;
  background: rgba(255, 255, 255, .58);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
  color: var(--muted);
}
.export-library summary, .technical-diagnostics summary {
  cursor: pointer;
  color: var(--text);
  font-weight: 650;
}
.diagnostic-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr));
  gap: 1rem;
  margin-top: .85rem;
}
.diagnostic-grid h3 {
  font-size: 1rem;
  letter-spacing: 0;
}
.diagnostic-grid p, .diagnostic-grid ul {
  margin: .35rem 0 0;
}
.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: .55rem;
}
.footer-links a {
  padding: .38rem .55rem;
  border: 1px solid var(--line-soft);
  border-radius: 999px;
  background: rgba(255, 255, 255, .68);
  color: var(--accent-strong);
  font-size: .86rem;
  font-weight: 600;
  text-decoration: none;
}
.source-diagnostics summary {
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  font-weight: 650;
  color: var(--text);
}
.source-diagnostics summary span {
  color: var(--faint);
  font-size: .9rem;
  font-weight: 560;
}
.source-diagnostics ul {
  max-height: 13rem;
  overflow: auto;
  margin: .85rem 0 0;
  padding-left: 1.1rem;
}
.archive-strip {
  display: grid;
  grid-template-columns: minmax(10rem, 16rem) 1fr;
  gap: 1.5rem;
  margin-top: 3rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--line);
}
.archive-strip h2 { font-size: 2rem; }
.archive-links {
  display: flex;
  flex-wrap: wrap;
  gap: .55rem;
  align-content: start;
}
.archive-links a {
  padding: .45rem .6rem;
  border: 1px solid var(--line-soft);
  border-radius: 999px;
  background: rgba(255, 255, 255, .68);
  color: var(--accent-strong);
  font-family: var(--font-mono);
  font-size: .88rem;
  text-decoration: none;
}
.archive-list {
  display: grid;
  gap: .85rem;
  margin-top: 1.6rem;
}
.archive-entry {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(18rem, 28rem);
  gap: 1rem;
  align-items: center;
  padding: 1rem;
  background: rgba(255, 255, 255, .74);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
}
.archive-entry a {
  font-family: var(--font-mono);
  font-size: 1.1rem;
  font-weight: 650;
  text-decoration: none;
}
.archive-entry p {
  margin: .35rem 0 0;
  color: var(--muted);
}
.archive-entry dl {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: .55rem;
  margin: 0;
}
.archive-entry dl div {
  padding: .65rem;
  background: var(--surface);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-sm);
}
.archive-entry dt {
  color: var(--faint);
  font-size: .75rem;
  font-weight: 650;
}
.archive-entry dd {
  margin: .15rem 0 0;
  font-family: var(--font-mono);
  font-size: 1.2rem;
  font-weight: 650;
}
.about-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(18rem, 1fr));
  gap: 1rem;
  margin-top: 1.6rem;
}
.about-grid article {
  padding: 1.15rem;
  background: rgba(255, 255, 255, .74);
  border: 1px solid var(--line-soft);
  border-radius: var(--radius-md);
}
.about-grid h2 {
  font-size: clamp(1.45rem, 3vw, 2.1rem);
}
.about-grid p {
  margin: .75rem 0 0;
  color: var(--muted);
  text-wrap: pretty;
}
[hidden] { display: none !important; }
@media (max-width: 640px) {
  .page { width: calc(100% - 24px); padding-top: 18px; }
  .top-nav, .hero-grid, .paper-card, .archive-strip, .archive-entry { grid-template-columns: 1fr; }
  .top-nav { align-items: flex-start; flex-direction: column; gap: .75rem; }
  .nav-links { justify-content: flex-start; }
  .library-hero { padding-top: .6rem; }
  .summary-strip { grid-template-columns: repeat(2, 1fr); }
  .summary-strip div:nth-child(odd) { border-left: 0; }
  .reading-controls { grid-template-columns: 1fr; }
  .recommended-section { padding: .9rem; }
  .paper-dates { grid-template-columns: 1fr; }
  .paper-card { border-radius: 1rem; }
  .paper-detail-layout, .detail-metadata div, .quality-columns, .quality-overview { grid-template-columns: 1fr; }
  .archive-entry dl { grid-template-columns: 1fr; }
  h1 { font-size: clamp(2.7rem, 14vw, 4.35rem); }
}
@media print {
  body { background: #fff; }
  body::before, .reading-controls, .hero-actions, .source-diagnostics, .archive-strip, .top-nav, .export-strip { display: none; }
  .page { width: 100%; padding: 0; }
  .paper-card { break-inside: avoid; box-shadow: none; }
}
"""


FILTER_SCRIPT = """
<script>
(() => {
  const search = document.querySelector('#paper-search');
  const relevanceFilter = document.querySelector('#relevance-filter');
  const newOnly = document.querySelector('#new-only');
  const topicFilter = document.querySelector('#topic-filter');
  const sortSelect = document.querySelector('#paper-sort');
  const qualityMinimum = document.querySelector('#quality-minimum');
  const qualityRecommendation = document.querySelector('#quality-recommendation');
  const qualityConfidence = document.querySelector('#quality-confidence');
  const qualityScope = document.querySelector('#quality-scope');
  const qualityVisibility = document.querySelector('#quality-visibility');
  const qualityIncludeUnknown = document.querySelector('#quality-include-unknown');
  const list = document.querySelector('#paper-list');
  const cards = Array.from(document.querySelectorAll('.paper-card'));
  const emptyState = document.querySelector('#no-results');
  let decision = relevanceFilter ? relevanceFilter.value : 'all';
  function sortableDate(card, attr) {
    const value = card.dataset[attr] || '';
    return /^\\d{4}-\\d{2}-\\d{2}/.test(value) ? value : (card.dataset.firstSeen || '');
  }
  function latestRelevantDate(card) {
    return card.dataset.futureDate === 'true'
      ? sortableDate(card, 'firstSeen')
      : sortableDate(card, 'published');
  }
  function latestRelevantRank(a, b) {
    const newness = (a.dataset.isNew === 'true' ? 0 : 1) - (b.dataset.isNew === 'true' ? 0 : 1);
    if (newness) return newness;
    const rel = (a.dataset.decision === 'relevant' ? 0 : 1) - (b.dataset.decision === 'relevant' ? 0 : 1);
    if (rel) return rel;
    if (!qualityVisibility || qualityVisibility.value === 'configured') {
      const qualityRank = (a.dataset.qualityDownranked === 'true' ? 1 : 0) - (b.dataset.qualityDownranked === 'true' ? 1 : 0);
      if (qualityRank) return qualityRank;
    }
    const bucket = Number(a.dataset.dateBucket || 1) - Number(b.dataset.dateBucket || 1);
    if (bucket) return bucket;
    const date = latestRelevantDate(b).localeCompare(latestRelevantDate(a));
    if (date) return date;
    const score = Number(b.dataset.score || 0) - Number(a.dataset.score || 0);
    if (score) return score;
    return a.dataset.title.localeCompare(b.dataset.title);
  }
  function sortCards() {
    if (!list || !sortSelect) return;
    const mode = sortSelect.value || 'latest-relevant';
    const sorted = [...cards].sort((a, b) => {
      if (mode === 'latest-relevant') return latestRelevantRank(a, b);
      if (mode === 'first-seen-desc') return sortableDate(b, 'firstSeen').localeCompare(sortableDate(a, 'firstSeen')) || b.dataset.score - a.dataset.score;
      if (mode === 'score-desc') return Number(b.dataset.score || 0) - Number(a.dataset.score || 0) || a.dataset.title.localeCompare(b.dataset.title);
      if (mode === 'quality-desc') return Number(b.dataset.qualityScore || -1) - Number(a.dataset.qualityScore || -1) || latestRelevantRank(a, b);
      if (mode === 'combined-desc') return Number(b.dataset.combinedScore || 0) - Number(a.dataset.combinedScore || 0) || latestRelevantRank(a, b);
      if (mode === 'title-asc') return a.dataset.title.localeCompare(b.dataset.title);
      if (mode === 'published-desc') return sortableDate(b, 'published').localeCompare(sortableDate(a, 'published')) || b.dataset.score - a.dataset.score;
      return latestRelevantRank(a, b);
    });
    for (const card of sorted) {
      list.appendChild(card);
    }
  }
  function update() {
    const query = (search.value || '').toLowerCase();
    let visibleCount = 0;
    for (const card of cards) {
      const matchesQuery = !query || card.dataset.search.includes(query);
      const matchesDecision = decision === 'all' || card.dataset.decision === decision;
      const matchesNewOnly = !newOnly || !newOnly.checked || card.dataset.isNew === 'true';
      const topic = topicFilter ? topicFilter.value : 'all';
      const matchesTopic = topic === 'all' || (card.dataset.tags || '').split(' ').includes(topic);
      const qualityKnown = card.dataset.qualityScore !== '';
      const minimum = qualityMinimum ? Number(qualityMinimum.value || 0) : 0;
      const matchesQualityMinimum = !qualityKnown ? (!qualityIncludeUnknown || qualityIncludeUnknown.checked) : Number(card.dataset.qualityScore) >= minimum;
      const matchesQualityRecommendation = !qualityRecommendation || qualityRecommendation.value === 'all' || card.dataset.qualityRecommendation === qualityRecommendation.value;
      const matchesQualityConfidence = !qualityConfidence || qualityConfidence.value === 'all' || card.dataset.qualityConfidence === qualityConfidence.value;
      const matchesQualityScope = !qualityScope || qualityScope.value === 'all' || card.dataset.qualityScope === qualityScope.value;
      const matchesQualityVisibility = !qualityVisibility || qualityVisibility.value !== 'hide' || card.dataset.qualityDownranked !== 'true';
      card.hidden = !(matchesQuery && matchesDecision && matchesNewOnly && matchesTopic && matchesQualityMinimum && matchesQualityRecommendation && matchesQualityConfidence && matchesQualityScope && matchesQualityVisibility);
      if (!card.hidden) visibleCount += 1;
    }
    if (emptyState) emptyState.hidden = visibleCount > 0 || cards.length === 0;
  }
  if (search) search.addEventListener('input', update);
  if (relevanceFilter) relevanceFilter.addEventListener('change', () => { decision = relevanceFilter.value || 'all'; update(); });
  if (newOnly) newOnly.addEventListener('change', update);
  if (topicFilter) topicFilter.addEventListener('change', update);
  if (sortSelect) sortSelect.addEventListener('change', () => { sortCards(); update(); });
  [qualityMinimum, qualityRecommendation, qualityConfidence, qualityScope, qualityIncludeUnknown].filter(Boolean).forEach(control => control.addEventListener('input', update));
  if (qualityVisibility) qualityVisibility.addEventListener('change', () => { sortCards(); update(); });
  document.querySelectorAll('.citation-button').forEach(button => {
    button.addEventListener('click', async () => {
      const status = button.parentElement.querySelector('.copy-status');
      const citation = button.dataset.citation || '';
      try {
        if (!navigator.clipboard) throw new Error('Clipboard unavailable');
        await navigator.clipboard.writeText(citation);
        if (status) status.textContent = 'Copied';
      } catch (error) {
        if (status) status.textContent = 'Select citation text from the page source if copying is unavailable.';
      }
    });
  });
  sortCards();
  update();
})();
</script>
"""
