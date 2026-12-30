from __future__ import annotations

import logging
import xml.etree.ElementTree as ET
from datetime import date, timedelta

from paper_scout.deduplication import normalize_arxiv_id
from paper_scout.dates import publication_date
from paper_scout.http import HttpClient, HttpRequestError
from paper_scout.models import PaperCandidate, SourceFetchResult
from paper_scout.query_planner import PlannedQuery

LOGGER = logging.getLogger(__name__)
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = "{http://arxiv.org/schemas/atom}"
MONITOR_CATEGORIES = ("cs.AI", "cs.LG", "cs.CL", "cs.MA")
CATEGORIES = "(" + " OR ".join(f"cat:{name}" for name in MONITOR_CATEGORIES) + ")"


class ArxivFetcher:
    source = "arxiv"

    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(pause_seconds=3.0, min_interval_seconds=3.0)

    def search(self, term: str, days: int, max_results: int) -> list[PaperCandidate]:
        return self.search_with_diagnostics(term, days, max_results).candidates

    def search_with_diagnostics(self, term: str, days: int, max_results: int) -> SourceFetchResult:
        return self._search_query(f'all:"{term}"', days, max_results)

    def search_planned(self, query: PlannedQuery, days: int, max_results: int) -> list[PaperCandidate]:
        return self._search_query(query.provider_query, days, query.max_results or max_results).candidates

    def search_planned_with_diagnostics(self, query: PlannedQuery, days: int, max_results: int) -> SourceFetchResult:
        return self._search_query(query.provider_query, days, query.max_results or max_results)

    def submission_day(self, day, page_size, max_pages, *, categories=CATEGORIES):
        """One union query counts cross-lists once; stable day bounds prevent page overlap across dates."""
        query = (f"{categories} AND "
                 f"submittedDate:[{day:%Y%m%d}0000 TO {day:%Y%m%d}2359]")
        papers = {}
        raw = pages = 0
        available = error = None
        complete = False
        for _ in range(max_pages):
            try:
                payload = self.http.get_text("https://export.arxiv.org/api/query", params={
                    "search_query":query, "start":raw, "max_results":page_size,
                    "sortBy":"submittedDate", "sortOrder":"descending"})
                root = ET.fromstring(payload)
                if root.tag != f"{ATOM}feed":
                    raise ValueError("unexpected arXiv response")
                total = root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
                reported = int(total) if total is not None else None
                if reported is not None and reported < 0:
                    raise ValueError("invalid arXiv total")
                if pages and reported != available:
                    raise ValueError("inconsistent submission total")
                available = reported
                batch = parse_arxiv_feed(payload)
                if any(p.title.lower() == "error" and not (p.arxiv_id or "")[:1].isdigit() for p in batch):
                    raise ValueError("arXiv returned an error entry")
            except (HttpRequestError, ValueError, ET.ParseError) as exc:
                error = getattr(exc, "kind", type(exc).__name__)
                # urllib can wrap a reset during connection setup instead of raising it directly.
                if error == "network" and isinstance(getattr(exc.__cause__, "reason", None), ConnectionResetError):
                    error = "connection_error"
                break
            pages += 1
            raw += len(batch)
            for paper in batch:
                if paper.arxiv_id and paper.title and paper.published_date == day.isoformat():
                    papers[paper.arxiv_id] = paper
            if not batch or (raw >= available if available is not None else len(batch) < page_size):
                complete = len(papers) == raw == available if available is not None else len(papers) == raw
                break
        return SourceFetchResult(raw, list(papers.values()), pages, not complete,
                                 available=available, page_error=error,
                                 page_limit_reached=pages == max_pages and not complete and error is None)

    def revisions(self, through: date, since: date, *, page_size=250, max_pages=4):
        """Bounded, overlapping update feed. Restrict original dates before sorting."""
        query = f"{CATEGORIES} AND submittedDate:[199101010000 TO {through:%Y%m%d}2359]"
        papers = {}
        raw = pages = 0
        seen = set()
        available = last_update = None
        for _ in range(max_pages):
            try:
                payload = self.http.get_text("https://export.arxiv.org/api/query", params={
                    "search_query": query, "start": raw, "max_results": page_size,
                    "sortBy": "lastUpdatedDate", "sortOrder": "descending"})
                root = ET.fromstring(payload)
                if root.tag != f"{ATOM}feed":
                    raise ValueError("unexpected revision feed")
                total = root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
                total = int(total) if total is not None else None
                start = root.findtext("{http://a9.com/-/spec/opensearch/1.1/}startIndex")
                if start is not None and int(start) != raw:
                    raise ValueError("unexpected revision offset")
                batch = parse_arxiv_feed(payload)
                if (pages and total != available) or (total is not None and total < raw + len(batch)):
                    raise ValueError("inconsistent revision total")
                available = total
                if not batch and raw != total:
                    return SourceFetchResult(raw, list(papers.values()), pages, incomplete=True,
                                             page_error="unverified_revision_total")
                page = {}
                boundary = False
                for paper in batch:
                    if not paper.arxiv_id or not paper.updated_date or not paper.published_date:
                        raise ValueError("missing revision identity or dates")
                    updated = date.fromisoformat(paper.updated_date)
                    submitted = date.fromisoformat(paper.published_date)
                    # Check all rows, even those excluded from the revision candidates.
                    if paper.arxiv_id in seen or (last_update and updated > last_update):
                        raise ValueError("duplicate or misordered revision page")
                    seen.add(paper.arxiv_id)
                    last_update = updated
                    if updated < since:
                        boundary = True
                    elif submitted <= through and updated > submitted:
                        page[paper.arxiv_id] = paper
            except (HttpRequestError, ValueError, ET.ParseError) as exc:
                # Only complete pages are usable. The sweep itself remains unresolved.
                return SourceFetchResult(raw, list(papers.values()), pages, incomplete=True,
                                         page_error=getattr(exc, "kind", type(exc).__name__))
            pages += 1
            raw += len(batch)
            papers.update(page)
            if boundary or raw == total:
                return SourceFetchResult(raw, list(papers.values()), pages)
            if total is None and len(batch) < page_size:
                return SourceFetchResult(raw, list(papers.values()), pages, incomplete=True,
                                         page_error="unverified_revision_total")
        return SourceFetchResult(raw, list(papers.values()), pages, incomplete=True, page_limit_reached=True)

    def fetch_by_id(self, arxiv_id: str) -> PaperCandidate | None:
        payload = self.http.get_text(
            "https://export.arxiv.org/api/query",
            params={"id_list": normalize_arxiv_id(arxiv_id) or arxiv_id, "max_results": 1},
        )
        papers = parse_arxiv_feed(payload)
        return papers[0] if papers else None

    def _search_query(self, provider_query: str, days: int, max_results: int) -> SourceFetchResult:
        params = {
            "search_query": provider_query,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
        payload = self.http.get_text("https://export.arxiv.org/api/query", params=params)
        cutoff = date.today() - timedelta(days=days)
        papers = parse_arxiv_feed(payload)
        return SourceFetchResult(raw_count=_raw_entry_count(payload), candidates=[paper for paper in papers if _is_recent(paper, cutoff)], incomplete=_raw_entry_count(payload) >= max_results and all(_is_recent(paper, cutoff) for paper in papers))


def parse_arxiv_feed(xml_text: str) -> list[PaperCandidate]:
    root = ET.fromstring(xml_text)
    papers: list[PaperCandidate] = []
    for entry in root.findall(f"{ATOM}entry"):
        entry_id = _text(entry, f"{ATOM}id") or ""
        arxiv_id = normalize_arxiv_id(entry_id)
        authors = [_clean_text(author.findtext(f"{ATOM}name") or "") for author in entry.findall(f"{ATOM}author")]
        doi = _text(entry, f"{ARXIV}doi")
        url = _alternate_link(entry) or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else entry_id)
        published = publication_date(_date_part(_text(entry, f"{ATOM}published")), "arxiv")
        papers.append(
            PaperCandidate(
                title=_clean_text(_text(entry, f"{ATOM}title") or ""),
                authors=[author for author in authors if author],
                abstract=_clean_text(_text(entry, f"{ATOM}summary") or ""),
                source="arxiv",
                source_id=arxiv_id or entry_id,
                doi=doi,
                arxiv_id=arxiv_id,
                url=url,
                published_date=published.value,
                publication_year=published.year,
                publication_date_precision=published.precision,
                publication_date_source=published.source,
                updated_date=_date_part(_text(entry, f"{ATOM}updated")),
                raw={"entry_id": entry_id},
                arxiv_categories=tuple(tag.get("term", "") for tag in entry.findall(f"{ATOM}category")),
            )
        )
    return papers


def _raw_entry_count(xml_text: str) -> int:
    root = ET.fromstring(xml_text)
    return len(root.findall(f"{ATOM}entry"))


def _alternate_link(entry: ET.Element) -> str | None:
    for link in entry.findall(f"{ATOM}link"):
        if link.attrib.get("rel") == "alternate" and link.attrib.get("href"):
            return link.attrib["href"]
    return None


def _text(entry: ET.Element, name: str) -> str | None:
    value = entry.findtext(name)
    return value.strip() if value else None


def _clean_text(text: str) -> str:
    return " ".join(text.split())


def _date_part(value: str | None) -> str | None:
    return value[:10] if value else None


def _is_recent(paper: PaperCandidate, cutoff: date) -> bool:
    value = paper.published_date or paper.updated_date
    if not value:
        return True
    try:
        return date.fromisoformat(value[:10]) >= cutoff
    except ValueError:
        LOGGER.debug("Could not parse arXiv date %s", value)
        return True
