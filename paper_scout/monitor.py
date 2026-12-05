"""Bounded research discovery. Writes bibliographic state and no assessment receipts."""
from __future__ import annotations

from collections import Counter
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from functools import partial
import json
from pathlib import Path
import re
from xml.etree.ElementTree import ParseError

from paper_scout.deduplication import canonical_key
from paper_scout.fetchers import ArxivFetcher, OpenAlexFetcher, SemanticScholarFetcher
from paper_scout.fetchers.huggingface import DailyPapers
from paper_scout.fetchers.openalex import parse_openalex_works
from paper_scout.http import HttpRequestError
from paper_scout.query_planner import PlannedQuery
from paper_scout.research import SemanticScreen, settings
from paper_scout.state import PaperStore
from paper_scout.trending import measurements, record


def arxiv_window(source, day, first, last, days, limit):
    query = (f"(cat:cs.AI OR cat:cs.LG OR cat:cs.CL OR cat:cs.MA) AND "
             f"submittedDate:[{day:%Y%m%d}{first} TO {day:%Y%m%d}{last}]")
    planned = PlannedQuery("arxiv", query, query, "raw", "category_sweep")
    return partial(source.search_planned_with_diagnostics, planned, days, limit)


def capped_recovery(queries, end, days, limit):
    # A descending, full-day result has already covered the newest submissions.
    capped = sorted(q["route"] for q in queries if q["source"] == "arxiv" and q.get("capped"))
    if not capped:
        return
    offset = end.toordinal() % len(capped)
    source = ArxivFetcher()
    for label in (capped[offset:] + capped[:offset])[:2 if days <= 7 else 8]:
        day = datetime.fromisoformat(label).date()
        yield "arxiv", label + " 00:00–11:59 UTC", arxiv_window(source, day, "0000", "1159", days, limit)


def discovery_routes(end, days, config):
    daily = DailyPapers()
    for offset in range(days):
        day = end - timedelta(days=offset)
        yield "huggingface", day.isoformat(), partial(daily.listing,
            {"date": day.isoformat(), "limit": config["hf_limit"]}, day, day)
    yield "huggingface", "trending (last seven days)", partial(daily.listing,
        {"sort": "trending", "limit": config["hf_limit"]}, end - timedelta(days=6), end)

    # Partition recovery so a busy last day cannot exhaust every category slot.
    arxiv = ArxivFetcher()
    for offset in range(days):
        day = end - timedelta(days=offset)
        yield "arxiv", day.isoformat(), arxiv_window(arxiv, day, "0000", "2359", days, config["arxiv_limit"])
    sources = (OpenAlexFetcher(), SemanticScholarFetcher(max_metadata_requests=0))
    for provider in sources:
        for query in config["target_queries"]:
            yield provider.source, query, partial(provider.search_with_diagnostics, query, days, config["scholarly_limit"])


def expand_related(ids):
    # One OpenAlex request per run, limited to five provider-linked works.
    source = OpenAlexFetcher()
    payload = source.http.get_text("https://api.openalex.org/works",
                                   params={"filter": "openalex_id:" + "|".join(ids), "per-page": len(ids)})
    papers = parse_openalex_works(payload)
    return len(papers), papers


def run_monitor(path, days=None, *, routes=None, screen=None, audit_path=None, observed=None):
    config = settings()["discovery"]
    days = config["daily_days"] if days is None else days
    if not 1 <= days <= config["recovery_days"]:
        raise ValueError(f"days must be between 1 and {config['recovery_days']}")
    observed = observed or datetime.now(UTC)
    end = observed.date()
    start = end - timedelta(days=days - 1)
    screen = screen or SemanticScreen()
    store = PaperStore(path)
    run = store.start_run(days)
    queries = []
    audit = {}
    counts = Counter()
    related_ids = []
    created = set()
    seen = set()
    by_text = {}

    def consume(provider, route, fetch):
        entry = {"source": provider, "route": route}
        queries.append(entry)
        try:
            result = fetch()
            if isinstance(result, tuple):
                raw, papers = result
                limit = config["hf_limit"] if provider == "huggingface" else None
                entry["capped"] = limit is not None and raw >= limit
            else:
                raw, papers = result.raw_count, result.candidates
                entry["capped"] = result.incomplete
        except (HttpRequestError, ValueError, KeyError, TypeError, ParseError) as exc:
            entry["error"] = getattr(exc, "kind", type(exc).__name__)
            return
        entry.update(raw=raw, screened=0)
        for paper in papers:
            if not paper.title.strip():
                continue
            if provider != "huggingface" and not start.isoformat() <= (paper.published_date or "")[:10] <= end.isoformat():
                continue
            signature = (paper.title, paper.abstract)
            if signature not in by_text:
                by_text[signature] = screen.classify(paper)
            match = by_text[signature]
            entry["screened"] += 1
            existing = store.existing_key(paper)
            key = existing or canonical_key(paper)
            values = measurements(paper)
            broad = bool(values) and (match.decision == "relevant" or screen.broad_ai(paper))
            if match.decision == "relevant" or broad:
                if match.decision == "relevant" or existing is None:
                    classification = match if match.decision == "relevant" else replace(match, decision="maybe")
                    key = store.upsert_paper(paper, classification)
                if broad:
                    with store._connect() as db:
                        db.execute("UPDATE papers SET broad_ai=1 WHERE canonical_key=?", (key,))
                if existing is None:
                    created.add(key)
                if (key, provider, route) not in seen:
                    store.record_sighting(run, key, paper, route)
                    seen.add((key, provider, route))
                if provider == "openalex" and route != "related" and match.score >= 70:
                    related_ids.extend(paper.raw.get("related_works") or [])
            if values:
                with store._connect() as db:
                    record(db, key, observed.isoformat(), values)
            counts[provider] += 1
            row = {"key": key, "title": paper.title, "abstract": paper.abstract,
                   "decision": match.decision, "topics": match.tags, "score": match.score}
            previous_topics = audit.get(key, {}).get("topics", [])
            if key not in audit or (match.decision == "relevant", match.score) > (
                    audit[key]["decision"] == "relevant", audit[key]["score"]):
                audit[key] = row
            if match.decision == "relevant":
                audit[key]["topics"] = sorted(set(previous_topics).union(match.tags))

    try:
        for source, route, fetch in (discovery_routes(end, days, config) if routes is None else routes):
            consume(source, route, fetch)
        if routes is None:
            for source, route, fetch in capped_recovery(queries, end, days, config["arxiv_limit"]):
                consume(source, route, fetch)
        ids = list(dict.fromkeys(str(i).split("/")[-1] for i in related_ids
                                 if re.fullmatch(r"(?:https://openalex.org/)?W\d+", str(i))))[:5]
        if ids:
            consume("openalex", "related", partial(expand_related, ids))
        complete = any("error" not in q for q in queries)
        store.finish_run(run, sum(counts.values()), len(created), 0, "ok" if complete else "failed")
    except Exception:
        store.finish_run(run, sum(counts.values()), len(created), 0, "failed")
        raise
    if audit_path:
        Path(audit_path).write_text(json.dumps(list(audit.values()), ensure_ascii=False))
    return {"start": start.isoformat(), "end": end.isoformat(), "observed_at": observed.isoformat(),
            "run_id": run, "source_counts": dict(counts), "unique": len(audit), "new_relevant": len(created),
            "decisions": dict(Counter(row["decision"] for row in audit.values())), "queries": queries,
            "ok": complete}
