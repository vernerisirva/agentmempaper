"""Bounded research discovery. Writes bibliographic state and no assessment receipts."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, replace
from hashlib import sha256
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
from paper_scout.models import ClassificationResult
from paper_scout import research
from paper_scout.research import SemanticScreen, settings
from paper_scout.state import PaperStore
from paper_scout.trending import attended_keys, attention_gated, has_attention, measurements, record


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
        yield "arxiv", day.isoformat(), partial(arxiv.submission_day, day, config["arxiv_limit"], config["arxiv_pages_per_day"])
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


def _share_listing(path, day, result, today):
    """Give the interest feed the complete answer, rejected papers included. Never fail discovery."""
    try:
        from paper_scout.interest_run import share_listing
        share_listing(path, day, result, today)
    except Exception as exc:
        print(f"::warning::Interest feed did not receive the listing for {day} ({type(exc).__name__}).")


def run_monitor(path, days=None, *, routes=None, screen=None, audit_path=None, observed=None,
                paper_id=None):
    config = settings()["discovery"]
    days = config["daily_days"] if days is None else days
    if not 1 <= days <= config["recovery_days"]:
        raise ValueError(f"days must be between 1 and {config['recovery_days']}")
    observed = observed or datetime.now(UTC)
    end = observed.date()
    start = end - timedelta(days=days - 1)
    if paper_id is not None:
        # A manual lookup replaces the window, never expands it for other routes.
        if routes is not None or not re.fullmatch(r"arxiv:[0-9]{4}\.[0-9]{4,5}", paper_id):
            raise ValueError("Specify exactly one unversioned arxiv:YYMM.NNNNN identifier")
        identity = paper_id.removeprefix("arxiv:")
        paper = ArxivFetcher().fetch_by_id(identity)
        if (not paper or paper.arxiv_id != identity or not paper.title.strip() or not paper.authors
                or not paper.abstract.strip() or paper.publication_date_precision != "day"
                or not paper.published_date or not paper.updated_date
                or not paper.published_date <= paper.updated_date <= end.isoformat()):
            raise ValueError("Missing, mismatched or incomplete arXiv metadata")
        routes = [("arxiv-id", paper_id, lambda: (1, [paper]))]
    cache_enabled = screen is None
    screen = screen or SemanticScreen()
    store = PaperStore(path)
    run = store.start_run(days if paper_id is None else 0)
    with store._connect() as db:
        # Attention recorded earlier counts as well, as it does at the assessment re-screen.
        attended = attended_keys(db)
    queries = []
    audit = {}
    counts = Counter()
    related_ids = []
    created = set()
    seen = set()
    by_text = {}
    new_cache = {}
    if cache_enabled:
        # Invalidate both positive and negative decisions when model, code or policy changes.
        version = sha256(Path(research.__file__).read_bytes() + research.SETTINGS.read_bytes()
                         + research.HEAD.read_bytes()).digest()
        with store._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS monitor_screen_cache
                       (digest BLOB PRIMARY KEY, result TEXT NOT NULL, recorded TEXT NOT NULL)""")
            db.execute("DELETE FROM monitor_screen_cache WHERE recorded < ?", ((end-timedelta(days=60)).isoformat(),))
            cached = dict(db.execute("SELECT digest,result FROM monitor_screen_cache"))
    cache_hits = 0

    def consume(provider, route, fetch):
        nonlocal cache_hits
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
                if provider == "arxiv":
                    entry.update(available=result.available, retrieved_unique=len(papers),
                                 capped=result.page_limit_reached, incomplete=result.incomplete,
                                 pages=result.page_count)
                    if isinstance(route, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", route):
                        _share_listing(path, route, result, end)
                    if result.page_error:
                        entry["error"] = result.page_error
        except (HttpRequestError, ValueError, KeyError, TypeError, ParseError) as exc:
            entry["error"] = getattr(exc, "kind", type(exc).__name__)
            return
        entry.update(raw=raw, screened=0)
        relevant_keys = set()
        for paper in papers:
            if not paper.title.strip():
                continue
            if paper_id is None and provider != "huggingface":
                if not start.isoformat() <= (paper.published_date or "")[:10] <= end.isoformat():
                    continue
            signature = (paper.title, paper.abstract)
            if signature not in by_text:
                digest = sha256(version + json.dumps(signature).encode()).digest() if cache_enabled else None
                if cache_enabled and digest in cached:
                    by_text[signature] = ClassificationResult(**json.loads(cached[digest]))
                    cache_hits += 1
                else:
                    by_text[signature] = screen.classify(paper)
                    if cache_enabled:
                        new_cache[digest] = json.dumps(asdict(by_text[signature]))
            match = by_text[signature]
            entry["screened"] += 1
            existing = store.existing_key(paper)
            key = existing or canonical_key(paper)
            values = measurements(paper)
            if has_attention(values) or key in attended:
                match = attention_gated(match)
            if match.decision == "relevant":
                relevant_keys.add(key)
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

        entry["relevant_unique"] = len(relevant_keys)

    try:
        for source, route, fetch in (discovery_routes(end, days, config) if routes is None else routes):
            consume(source, route, fetch)
        ids = list(dict.fromkeys(str(i).split("/")[-1] for i in related_ids
                                 if re.fullmatch(r"(?:https://openalex.org/)?W\d+", str(i))))[:5]
        if ids:
            consume("openalex", "related", partial(expand_related, ids))
        if cache_enabled:
            with store._connect() as db:
                db.executemany("INSERT OR REPLACE INTO monitor_screen_cache VALUES(?,?,?)",
                               [(key,value,end.isoformat()) for key,value in new_cache.items()])
        complete = any("error" not in q for q in queries)
        if paper_id is not None:
            # The downstream reviewed shortlist uses exact canonical keys. A different
            # key (e.g. DOI) or a topical rejection must never start paid work.
            complete = audit.get(paper_id, {}).get("decision") == "relevant"
        store.finish_run(run, sum(counts.values()), len(created), 0, "ok" if complete else "failed")
    except Exception:
        store.finish_run(run, sum(counts.values()), len(created), 0, "failed")
        raise
    if audit_path:
        Path(audit_path).write_text(json.dumps(list(audit.values()), ensure_ascii=False))
    return {"start": start.isoformat() if paper_id is None else None, "end": end.isoformat(),
            "requested_paper": paper_id, "observed_at": observed.isoformat(),
            "run_id": run, "source_counts": dict(counts), "unique": len(audit), "new_relevant": len(created),
            "new_library_papers":len(created), "screened_texts":len(by_text),
            "unchanged_screen_results_reused":cache_hits,
            "capped_queries":sum(bool(q.get("capped")) for q in queries),
            "source_failures":dict(Counter(q["source"] for q in queries if q.get("error"))),
            "decisions": dict(Counter(row["decision"] for row in audit.values())), "queries": queries,
            "ok": complete}
