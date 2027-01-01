"""Weekly OpenAlex citation snapshots and citation rankings.

Citation collection calls no language model: it uses bounded OpenAlex list requests and the
local CPU topic classifier. Citation counts never feed the scientific assessment, its queue
order or the popularity leaderboard. Only one citation provider is used, so counts from
different indexes are never added together.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
import json
import logging
import os
from pathlib import Path
import re

from paper_scout import research
from paper_scout.deduplication import normalize_arxiv_id, normalize_doi, normalize_openalex_id, normalize_text
from paper_scout.fetchers.openalex import parse_openalex_works
from paper_scout.http import HttpClient, HttpRequestError
from paper_scout.research import settings

API = "https://api.openalex.org/works"
FIELDS = ("id,doi,title,display_name,publication_date,publication_year,type,cited_by_count,counts_by_year,"
          "ids,abstract_inverted_index,authorships,primary_location,primary_topic")
COMPUTER_SCIENCE, ARTIFICIAL_INTELLIGENCE = "17", "1702"
BROADER = "Broader AI & LLM research"
EXCLUDED_TYPES = {"dataset", "paratext", "erratum", "retraction", "editorial", "peer-review", "letter",
                  "grant", "libguides", "supplementary-materials", "other"}
# An estimate only for a response that omits its own cost; OpenAlex reports it in meta.
ESTIMATED_COST = {"list": 0.0001, "search": 0.001}

SCHEMA = """
CREATE TABLE IF NOT EXISTS citation_works(
 work_id TEXT PRIMARY KEY, title TEXT NOT NULL, first_author TEXT, publication_date TEXT,
 original_date TEXT, doi TEXT, arxiv TEXT, type TEXT, venue TEXT, subfield TEXT,
 eligible INTEGER NOT NULL, basis TEXT NOT NULL, decision TEXT NOT NULL, score INTEGER NOT NULL, categories TEXT NOT NULL,
 title_only INTEGER NOT NULL, screen_version TEXT NOT NULL, routes TEXT NOT NULL,
 first_seen TEXT NOT NULL, last_seen TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS citation_snapshots(
 work_id TEXT NOT NULL, observed_on TEXT NOT NULL, observed_at TEXT NOT NULL,
 cited_by_count INTEGER NOT NULL, counts_by_year TEXT NOT NULL, PRIMARY KEY(work_id, observed_on));
CREATE TABLE IF NOT EXISTS citation_routes(
 route TEXT PRIMARY KEY, fetched_at TEXT NOT NULL, status TEXT NOT NULL, results INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS citation_runs(
 observed_at TEXT PRIMARY KEY, status TEXT NOT NULL, requests INTEGER NOT NULL, cost_usd REAL NOT NULL,
 detail TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS citation_year_rankings(
 year INTEGER PRIMARY KEY, frozen_at TEXT NOT NULL, snapshot_on TEXT NOT NULL, payload TEXT NOT NULL);
"""


class _RedactKey(logging.Filter):
    """Keep an OpenAlex key out of the HTTP client's failure warnings."""

    def filter(self, record):
        record.msg = re.sub(r"api_key=[^&\s]+", "api_key=REDACTED", str(record.msg))
        if record.args:
            record.args = tuple(re.sub(r"api_key=[^&\s]+", "api_key=REDACTED", str(a)) if isinstance(a, str) else a
                                for a in record.args)
        return True


logging.getLogger("paper_scout.http").addFilter(_RedactKey())


class Exhausted(Exception):
    """The run's request or cost bound was reached."""


class Budget:
    def __init__(self, cfg):
        self.max_requests, self.max_cost = cfg["max_requests"], cfg["max_cost_usd"]
        self.requests, self.cost = 0, 0.0
        # The dearest cost OpenAlex has reported for each kind of request in this run.
        self.price = dict(ESTIMATED_COST)

    def check(self, kind):
        if self.requests >= self.max_requests or self.cost + self.price[kind] > self.max_cost + 1e-12:
            raise Exhausted

    def charge(self, kind, cost):
        self.cost += cost
        self.price[kind] = max(self.price[kind], cost)


def config():
    return settings()["citations"]


def screen_version():
    # Reclassify when the model, the classifier code or its policy changes.
    return sha256(Path(research.__file__).read_bytes() + research.SETTINGS.read_bytes()
                  + research.HEAD.read_bytes() + Path(__file__).read_bytes()).hexdigest()[:16]


def fetch(http, budget, params, kind):
    budget.check(kind)
    query = {**params, "select": FIELDS}
    if os.environ.get("OPENALEX_MAILTO"):
        query["mailto"] = os.environ["OPENALEX_MAILTO"]
    if os.environ.get("OPENALEX_API_KEY"):
        query["api_key"] = os.environ["OPENALEX_API_KEY"]
    budget.requests += 1
    try:
        text = http.get_text(API, params=query)
    except HttpRequestError:
        budget.charge(kind, budget.price[kind])
        raise
    payload = json.loads(text)
    cost = (payload.get("meta") or {}).get("cost_usd")
    budget.charge(kind, float(cost) if isinstance(cost, (int, float)) else budget.price[kind])
    return payload.get("results") or []


# ---------------------------------------------------------------- identity and dates

def arxiv_of(work):
    ids = work.get("ids") or {}
    value = ids.get("arxiv") or ""
    match = re.search(r"arxiv\.org/(?:abs|pdf)/([^\s?#]+?)(?:v\d+)?(?:\.pdf)?$", value, re.I)
    if match:
        return normalize_arxiv_id(match[1])
    doi = normalize_doi(work.get("doi")) or ""
    return normalize_arxiv_id(doi.removeprefix("10.48550/arxiv.")) if doi.startswith("10.48550/arxiv.") else None


def arxiv_month(arxiv):
    match = re.fullmatch(r"(\d{2})(0[1-9]|1[0-2])\.\d{4,5}", arxiv or "")
    return f"20{match[1]}-{match[2]}" if match else None


def original_date(publication_date, arxiv):
    """The earliest public date: OpenAlex's date, or the arXiv submission month when earlier.

    An arXiv identifier dates the first submission even when OpenAlex indexes the paper
    under a later conference or journal version.
    """
    month = arxiv_month(arxiv)
    if publication_date and (not month or publication_date[:7] <= month):
        return publication_date
    return month or publication_date


def counts_by_year(work):
    return {int(row["year"]): int(row["cited_by_count"]) for row in work.get("counts_by_year") or ()
            if isinstance(row.get("year"), int) and isinstance(row.get("cited_by_count"), int)}


def earlier_version(counts, year, total, cfg):
    """Citing works dated before the paper's year show that an earlier version circulated."""
    prior = sum(n for y, n in counts.items() if y < year)
    return prior > max(cfg["earlier_version_citations"], cfg["earlier_version_share"] * total)


# ---------------------------------------------------------------- screening

def screen_work(screen, paper, work, cfg):
    """Return (eligible, basis, decision, score, categories). Reuses the library's topic classifier."""
    topic = work.get("primary_topic") or {}
    field = str(((topic.get("field") or {}).get("id") or "")).rsplit("/", 1)[-1]
    subfield = (topic.get("subfield") or {}).get("display_name") or ""
    if (work.get("type") or "") in EXCLUDED_TYPES:
        return False, "type", "excluded", 0, []
    if field != COMPUTER_SCIENCE:
        return False, "field", "excluded", 0, []
    match = screen.classify(paper)
    core = set(cfg["core"])
    if subfield in cfg["excluded_subfields"] and not (match.decision == "relevant" and core & set(match.tags)):
        return False, "subfield", match.decision, match.score, list(match.tags)
    if match.decision == "relevant":
        return True, "classifier", "relevant", match.score, list(match.tags)
    if match.decision == "maybe":
        # Citations are public attention: the library admits such papers the same way.
        return True, "classifier with public attention", "maybe", match.score, list(match.tags)
    if screen.broad_ai(paper):
        return True, "broad AI comparison", "broad", match.score, [BROADER]
    return False, "classifier", match.decision, match.score, []


# ---------------------------------------------------------------- collection

def routes(year, cfg, fetched, now):
    """Bounded discovery routes, the current publication year first."""
    def scope(name, years):
        rows = [(f"{name}:ai", {"filter": ",".join(filter(None, [years, "primary_topic.subfield.id:" + ARTIFICIAL_INTELLIGENCE])),
                               "sort": "cited_by_count:desc", "per-page": cfg["per_page"]}, "list")]
        for category, terms in cfg["queries"].items():
            rows.append((f"{name}:{category}", {"filter": ",".join(filter(None, [years, "primary_topic.field.id:" + COMPUTER_SCIENCE,
                         "title_and_abstract.search:" + terms])), "sort": "cited_by_count:desc", "per-page": cfg["per_page"]}, "search"))
        return rows
    current = scope(str(year), f"publication_year:{year}")
    stale = now - timedelta(days=cfg["historical_refresh_days"])
    later = scope("all-time", "") + [r for y in range(year - 1, cfg["first_year"] - 1, -1)
                                     for r in scope(str(y), f"publication_year:{y}")]
    due = [r for r in later if r[0] not in fetched or fetched[r[0]] < stale]
    # Never-fetched routes first, then the stalest, so a bounded run resumes next week.
    due.sort(key=lambda r: fetched.get(r[0], datetime.min.replace(tzinfo=UTC)))
    return current, due


def collect_citations(path, *, observed=None, screen=None, http=None, store=None, cfg=None):
    from paper_scout.research import SemanticScreen
    from paper_scout.state import PaperStore
    cfg = cfg or config()
    observed = observed or datetime.now(UTC)
    today = observed.date()
    year = today.year
    # One attempt per counted request, so the request bound holds for real HTTP calls.
    http = http or HttpClient(retries=1)
    budget = Budget(cfg)
    version = screen_version()
    store = store or PaperStore(path)
    report = Counter()
    errors, done, skipped = [], [], []
    with store._connect() as db:
        db.executescript(SCHEMA)
        known = {row[0]: row for row in db.execute(
            "SELECT work_id, screen_version, eligible, basis, decision, score, categories, routes FROM citation_works")}
        fetched = {route: datetime.fromisoformat(ts) for route, ts in db.execute(
            "SELECT route, fetched_at FROM citation_routes WHERE status='ok'")}
    seen_today = set()
    candidates = {}

    def ingest(db, work, route):
        work_id = normalize_openalex_id(work.get("id"))
        title = (work.get("title") or work.get("display_name") or "").strip()
        if not work_id or not title or not isinstance(work.get("cited_by_count"), int):
            return
        paper = parse_openalex_works(json.dumps({"results": [work]}))[0]
        arxiv = arxiv_of(work)
        row = known.get(work_id)
        if row and row[1] == version:
            eligible, basis, decision, score, categories = bool(row[2]), row[3], row[4], row[5], json.loads(row[6])
        else:
            eligible, basis, decision, score, categories = screen_work(screen, paper, work, cfg)
            report["screened"] += 1
        old_routes = set(json.loads(row[7])) if row else set()
        if route:
            old_routes.add(route.split(":", 1)[0])
        authors = work.get("authorships") or []
        first = ((authors[0].get("author") or {}).get("display_name") if authors else None) or None
        venue = (((work.get("primary_location") or {}).get("source") or {}).get("display_name")) or None
        subfield = ((work.get("primary_topic") or {}).get("subfield") or {}).get("display_name")
        published = work.get("publication_date") or (str(work["publication_year"]) if work.get("publication_year") else None)
        db.execute("""INSERT INTO citation_works VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(work_id) DO UPDATE SET title=excluded.title, first_author=excluded.first_author,
             publication_date=excluded.publication_date, original_date=excluded.original_date, doi=excluded.doi,
             arxiv=excluded.arxiv, type=excluded.type, venue=excluded.venue, subfield=excluded.subfield,
             eligible=excluded.eligible, basis=excluded.basis, decision=excluded.decision, score=excluded.score,
             categories=excluded.categories,
             title_only=excluded.title_only, screen_version=excluded.screen_version, routes=excluded.routes,
             last_seen=excluded.last_seen""",
            (work_id, title, first, published, original_date(published, arxiv), normalize_doi(work.get("doi")), arxiv,
             work.get("type"), venue, subfield, int(eligible), basis, decision, score, json.dumps(categories),
             int(not paper.abstract), version, json.dumps(sorted(old_routes)), today.isoformat(), today.isoformat()))
        known[work_id] = (work_id, version, int(eligible), basis, decision, score, json.dumps(categories),
                          json.dumps(sorted(old_routes)))
        if not eligible:
            return
        db.execute("INSERT OR REPLACE INTO citation_snapshots VALUES(?,?,?,?,?)",
                   (work_id, today.isoformat(), observed.isoformat(), work["cited_by_count"],
                    json.dumps(counts_by_year(work), sort_keys=True)))
        seen_today.add(work_id)
        if decision == "relevant":
            candidates[work_id] = (paper, arxiv, categories, work, score)

    def discover(db, planned):
        for route, params, kind in planned:
            try:
                works = fetch(http, budget, params, kind)
            except Exhausted:
                skipped.append(route)
                continue
            except (HttpRequestError, ValueError, KeyError, TypeError) as exc:
                errors.append(dict(route=route, error=getattr(exc, "kind", type(exc).__name__)))
                db.execute("INSERT OR REPLACE INTO citation_routes VALUES(?,?,?,?)",
                           (route, observed.isoformat(), "failed", 0))
                continue
            for work in works:
                ingest(db, work, route)
            db.execute("INSERT OR REPLACE INTO citation_routes VALUES(?,?,?,?)",
                       (route, observed.isoformat(), "ok", len(works)))
            done.append(route)
            db.commit()

    def refresh(db):
        """Refresh every tracked paper's count with batch lookups of 100 identifiers."""
        stale = [w for (w,) in db.execute("SELECT work_id FROM citation_works WHERE eligible=1 ORDER BY work_id")
                 if w not in seen_today]
        for i in range(0, len(stale), 100):
            chunk = stale[i:i + 100]
            try:
                works = fetch(http, budget, {"filter": "openalex:" + "|".join(chunk), "per-page": 100}, "list")
            except Exhausted:
                report["refresh_skipped"] += len(stale) - i
                break
            except (HttpRequestError, ValueError, KeyError, TypeError) as exc:
                errors.append(dict(route="refresh", error=getattr(exc, "kind", type(exc).__name__)))
                report["refresh_skipped"] += len(chunk)
                continue
            for work in works:
                ingest(db, work, None)
            returned = {normalize_openalex_id(w.get("id")) for w in works}
            report["refreshed"] += len(returned & set(chunk))
            report["refresh_missing"] += len(set(chunk) - returned)
            db.commit()

    try:
        if screen is None:
            screen = SemanticScreen()
        with store._connect() as db:
            current, historical = routes(year, cfg, fetched, observed)
            discover(db, current)
            refresh(db)
            discover(db, historical)
            frozen = freeze_completed_years(db, today, cfg)
        admitted = admit(store, candidates, year, cfg)
    except Exception as exc:
        status = "failed"
        detail = dict(error=type(exc).__name__, routes_fetched=len(done), routes_deferred=skipped, errors=errors,
                      snapshots=len(seen_today), screened=report["screened"], refreshed=report["refreshed"],
                      refresh_missing=report["refresh_missing"], refresh_deferred=report["refresh_skipped"],
                      admitted=[], frozen_years=[])
        with store._connect() as db:
            db.executescript(SCHEMA)
            db.execute("INSERT OR REPLACE INTO citation_runs VALUES(?,?,?,?,?)",
                       (observed.isoformat(), status, budget.requests, round(budget.cost, 6), json.dumps(detail)))
        raise
    status = "ok" if not errors and not skipped and not report["refresh_skipped"] else "partial" if done else "failed"
    detail = dict(routes_fetched=len(done), routes_deferred=skipped, errors=errors, snapshots=len(seen_today),
                  screened=report["screened"], refreshed=report["refreshed"], refresh_missing=report["refresh_missing"],
                  refresh_deferred=report["refresh_skipped"], admitted=admitted, frozen_years=frozen)
    with store._connect() as db:
        db.execute("INSERT OR REPLACE INTO citation_runs VALUES(?,?,?,?,?)",
                   (observed.isoformat(), status, budget.requests, round(budget.cost, 6), json.dumps(detail)))
    return dict(status=status, observed_at=observed.isoformat(), requests=budget.requests,
                cost_usd=round(budget.cost, 6), **detail)


def admit(store, candidates, year, cfg):
    """Add current-year papers the library lacks to the ordinary assessment queue."""
    from dataclasses import replace
    from paper_scout.models import ClassificationResult
    admitted = []
    ranked = sorted(candidates.items(), key=lambda kv: -kv[1][3]["cited_by_count"])
    for work_id, (paper, arxiv, categories, work, score) in ranked:
        if len(admitted) >= cfg["max_admissions"]:
            break
        published = original_date(work.get("publication_date"), arxiv)
        counts = counts_by_year(work)
        if not published or int(published[:4]) != year or earlier_version(counts, year, work["cited_by_count"], cfg):
            continue
        paper = replace(paper, arxiv_id=paper.arxiv_id or arxiv)
        if store.existing_key(paper) is not None:
            continue
        classification = ClassificationResult(score, "relevant", "Topic classifier: " + ", ".join(categories),
                                              categories, classifier="research")
        store.upsert_paper(paper, classification)
        admitted.append(work_id)
    return admitted


# ---------------------------------------------------------------- ranking

def load_pool(db, as_of, cfg):
    """Eligible works with their latest reading on or before ``as_of`` and the previous weekly one."""
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if "citation_works" not in tables:
        return {}
    works = {row[0]: dict(zip(("work_id", "title", "first_author", "publication_date", "original_date", "doi", "arxiv",
                                "type", "venue", "subfield", "basis", "decision", "categories", "title_only"), row))
             for row in db.execute("""SELECT work_id,title,first_author,publication_date,original_date,doi,arxiv,type,venue,
                                      subfield,basis,decision,categories,title_only FROM citation_works WHERE eligible=1""")}
    readings = defaultdict(list)
    for work_id, day, total, counts in db.execute(
            "SELECT work_id, observed_on, cited_by_count, counts_by_year FROM citation_snapshots WHERE observed_on<=? ORDER BY observed_on",
            (as_of.isoformat(),)):
        if work_id in works:
            readings[work_id].append((day, total, counts))
    pool = {}
    for work_id, rows in readings.items():
        day, total, counts = rows[-1]
        limit = (date.fromisoformat(day) - timedelta(days=cfg["weekly_gap_days"])).isoformat()
        previous = [r for r in rows if r[0] <= limit]
        work = works[work_id]
        pool[work_id] = dict(work, categories=json.loads(work["categories"]), observed_on=day, total=total,
                             counts={int(k): v for k, v in json.loads(counts).items()},
                             previous=(previous[-1][0], previous[-1][1]) if previous else None,
                             first_observed=rows[0][0])
    # A record OpenAlex stopped returning (merged or withdrawn) keeps no frozen count on the board.
    newest = max((w["observed_on"] for w in pool.values()), default=None)
    if newest:
        cutoff = (date.fromisoformat(newest) - timedelta(days=21)).isoformat()
        pool = {k: w for k, w in pool.items() if w["observed_on"] >= cutoff}
    return pool


def surname(name):
    parts = normalize_text(name or "").split()
    return parts[-1] if parts else ""


def group_versions(pool):
    """Merge works that are versions of one manuscript: a shared arXiv id or DOI, or the same
    distinctive title with the same first author's surname. Counts are never added together."""
    parent = {w: w for w in pool}

    def find(w):
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    index = {}
    for work_id, work in sorted(pool.items()):
        title = normalize_text(work["title"])
        keys = [k for k in (("arxiv", work["arxiv"]), ("doi", work["doi"])) if k[1]]
        if len(title.split()) >= 4 and surname(work["first_author"]):
            keys.append(("title", title, surname(work["first_author"])))
        for key in keys:
            if key in index:
                parent[find(work_id)] = find(index[key])
            else:
                index[key] = work_id
    groups = defaultdict(list)
    for work_id in pool:
        groups[find(work_id)].append(pool[work_id])
    return list(groups.values())


def months_since(start, end):
    first = date.fromisoformat(start + {4: "-01-01", 7: "-01"}.get(len(start), ""))
    return max(1.0, (end - first).days / 30.4375)


def paper_rows(pool, entries, end, cfg):
    year = end.year
    library = {}
    for entry in entries or ():
        for key in entry["attention_keys"]:
            library.setdefault(key, entry)
    rows = []
    for versions in group_versions(pool):
        versions.sort(key=lambda w: (-w["total"], w["work_id"]))
        main = versions[0]
        dates = [w["original_date"] for w in versions if w["original_date"]]
        published = min(dates, key=lambda d: d.ljust(10, "~")) if dates else None
        if not published:
            continue
        first_year = int(published[:4])
        earlier = any(earlier_version(w["counts"], first_year, w["total"], cfg) for w in versions)
        arxiv = next((w["arxiv"] for w in versions if w["arxiv"]), None)
        doi = next((w["doi"] for w in versions if w["doi"] and not w["doi"].startswith("10.48550/")), None) or main["doi"]
        keys = {f"openalex:{w['work_id']}" for w in versions}
        keys |= {f"arxiv:{w['arxiv']}" for w in versions if w["arxiv"]} | {f"doi:{w['doi']}" for w in versions if w["doi"]}
        entry = next((library[k] for k in sorted(keys) if k in library), None)
        categories = sorted({c for w in versions for c in w["categories"]}, key=lambda c: (c == BROADER, c))
        if entry and entry.get("topics"):
            categories = sorted((set(categories) | set(entry["topics"])) - {BROADER}) or categories
        growth = main["total"] - main["previous"][1] if main["previous"] else None
        rows.append(dict(
            work_id=main["work_id"], title=main["title"], published=published, earlier_version=earlier,
            total=main["total"], observed_on=main["observed_on"], first_observed=min(w["first_observed"] for w in versions),
            growth=growth, growth_since=main["previous"][0] if main["previous"] else None,
            # Measured to the reading's date, so a rebuild between readings changes nothing.
            per_month=round(main["total"] / months_since(published, date.fromisoformat(main["observed_on"])), 1),
            this_year=main["counts"].get(year) if main["counts"] else None,
            categories=categories, basis=main["basis"], title_only=bool(main["title_only"]),
            versions=[dict(work_id=w["work_id"], total=w["total"], venue=w["venue"], type=w["type"]) for w in versions[1:]],
            venue=main["venue"],
            manuscript=f"https://arxiv.org/abs/{arxiv}" if arxiv else f"https://doi.org/{doi}" if doi else None,
            source=f"https://openalex.org/works/{main['work_id']}",
            status=entry["status"] if entry else "Not in the Paper Scout library",
            status_key=entry["status_key"] if entry else "outside",
            detail=entry["detail"] if entry else None))
    return rows


SORTS = {"total": "Total citations", "growth": "Growth since previous week", "rate": "Citations per month"}


def sort_key(sort, year):
    def key(row):
        value = {"total": row["total"], "growth": row["growth"], "rate": row["per_month"],
                 "year": row["this_year"]}[sort]
        return (value is None, -(value or 0), -row["total"], row["title"].casefold())
    return key


def displayed(rows, categories, sorts, limit):
    """The union of the top papers for every category filter and sort the page offers."""
    keep = {}
    for category in (None, *categories):
        subset = [r for r in rows if category is None or category in r["categories"]]
        for sort in sorts:
            for row in sorted(subset, key=sort_key(sort, None))[:limit]:
                keep[row["work_id"]] = row
    return sorted(keep.values(), key=sort_key(sorts[0], None))


def year_end_ranking(db, year, cfg):
    """Rank a completed year's papers by their last weekly reading inside that year."""
    end = date(year, 12, 31)
    rows = [r for r in paper_rows(load_pool(db, end, cfg), (), end, cfg)
            if int(r["published"][:4]) == year and not r["earlier_version"] and r["observed_on"][:4] == str(year)]
    if not rows:
        return None
    rows.sort(key=sort_key("total", year))
    payload = [dict(rank=i, work_id=r["work_id"], title=r["title"], total=r["total"], observed_on=r["observed_on"],
                    categories=r["categories"]) for i, r in enumerate(rows, 1)]
    return max(r["observed_on"] for r in rows), payload


def freeze_completed_years(db, today, cfg):
    """Preserve each completed year's ranking and its year-end reading, once."""
    frozen = []
    first_snapshot = db.execute("SELECT min(observed_on) FROM citation_snapshots").fetchone()[0]
    if not first_snapshot:
        return frozen
    done = {r[0] for r in db.execute("SELECT year FROM citation_year_rankings")}
    for year in range(int(first_snapshot[:4]), today.year):
        ranking = None if year in done else year_end_ranking(db, year, cfg)
        if ranking:
            db.execute("INSERT INTO citation_year_rankings VALUES(?,?,?,?)",
                       (year, datetime.now(UTC).isoformat(), ranking[0], json.dumps(ranking[1])))
            frozen.append(year)
    return frozen


def _display_citation(row):
    # Verified 2027-01-01. https://arxiv.org/abs/2110.14168 identifies Training
    # Verifiers to Solve Math Word Problems. OpenAlex W3210904070 names a
    # different work. Do not assign its counts to either paper by guessing.
    # After sorting only. The stored observations and frozen payloads are unchanged.
    if (row["work_id"] == "W3210904070"
            and row["manuscript"] == "https://arxiv.org/abs/2110.14168"
            and row["title"] == "Socratic guiding questions in synthetic arithmetic data: matched LoRA runs (revision v2)"):
        return dict(row, title="Unverified title · OpenAlex W3210904070",
                    status="OpenAlex title conflicts with arXiv. Manuscript link withheld.",
                    status_key="identity_conflict", manuscript=None, detail=None)
    return row


def citation_board(db, entries, end, cfg=None):
    """Every citation view, computed from stored observations only."""
    cfg = cfg or config()
    year = end.year
    categories = [*settings()["topics"], BROADER]
    result = dict(current_year=year, source="OpenAlex", views={}, coverage={})
    if db is None or "citation_works" not in {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}:
        result["coverage"] = dict(collected=False)
        return result
    pool = load_pool(db, end.date(), cfg)
    rows = paper_rows(pool, entries, end.date(), cfg)
    limit = cfg["display"]

    def view(key, label, subset, sorts, kind, note="", **extra):
        counts = {c: sum(c in r["categories"] for r in subset) for c in categories}
        result["views"][key] = dict(label=label, kind=kind, note=note, eligible=len(subset), sorts=sorts, category_counts=counts,
                                    display=limit,
                                    papers=[_display_citation(r) for r in displayed(subset, categories, sorts, limit)], **extra)

    current = [r for r in rows if int(r["published"][:4]) == year and not r["earlier_version"]]
    excluded = [r for r in rows if int(r["published"][:4]) == year and r["earlier_version"]]
    view(str(year), f"Published in {year}", current, ["total", "growth", "rate"], "observed",
         excluded_earlier_versions=len(excluded))
    frozen = {y: (snapshot_on, json.loads(payload)) for y, snapshot_on, payload in
              db.execute("SELECT year, snapshot_on, payload FROM citation_year_rankings")}
    first_snapshot = db.execute("SELECT min(observed_on) FROM citation_snapshots").fetchone()[0]
    for y in range(int(first_snapshot[:4]) if first_snapshot else year, year):
        # Between New Year and the first collection of the year, show the ranking the
        # collection will preserve, computed the same way from the same readings.
        if y not in frozen and (ranking := year_end_ranking(db, y, cfg)):
            frozen[y] = ranking
    by_id = {r["work_id"]: r for r in rows}
    for y in range(year - 1, cfg["first_year"] - 1, -1):
        if y in frozen:
            snapshot_on, payload = frozen[y]
            papers = []
            # Keep each category's own top papers, as the live views do.
            chosen = {i["work_id"] for c in (None, *categories)
                      for i in [i for i in payload if c is None or c in i["categories"]][:limit]}
            for item in [i for i in payload if i["work_id"] in chosen]:
                live = by_id.get(item["work_id"])
                papers.append(dict(live or {}, **{k: item[k] for k in ("work_id", "title", "categories")},
                                   year_end_total=item["total"], year_end_on=item["observed_on"], frozen_rank=item["rank"],
                                   **({} if live else dict(total=None, growth=None, per_month=None, this_year=None,
                                                          status="Not in the current citation pool", status_key="outside",
                                                          detail=None, manuscript=None, versions=[],
                                                          source=f"https://openalex.org/works/{item['work_id']}"))))
            result["views"][str(y)] = dict(label=f"Published in {y}", kind="frozen", snapshot_on=snapshot_on, display=limit,
                                           category_counts={c: sum(c in item["categories"] for item in payload) for c in categories},
                                           eligible=len(payload), sorts=["frozen"], papers=papers, note="")
        else:
            subset = [r for r in rows if int(r["published"][:4]) == y and not r["earlier_version"]]
            view(str(y), f"Published in {y}", subset, ["total", "rate", "growth"], "retrospective")
    older = [r for r in rows if int(r["published"][:4]) < year]
    view("classics", "All-time classics", older, ["total", "rate", "growth"], "observed")
    view("cited-this-year", f"Older papers most cited in {year}", [r for r in older if r["this_year"] is not None],
         ["year", "total", "growth"], "observed", missing=sum(r["this_year"] is None for r in older))
    runs = list(db.execute("SELECT observed_at, status, requests, cost_usd, detail FROM citation_runs ORDER BY observed_at"))
    routes = dict(db.execute("SELECT route, fetched_at FROM citation_routes WHERE status='ok'"))
    years = {}
    for route, ts in routes.items():
        scope = route.split(":", 1)[0]
        years[scope] = min(years.get(scope, ts), ts)
    observed = sorted({r["observed_on"] for r in rows})
    result["as_of_utc"] = observed[-1] if observed else None
    last = runs[-1] if runs else None
    result["coverage"] = dict(
        collected=bool(runs), runs=len(runs), first_observation=min((r["first_observed"] for r in rows), default=None),
        latest_observation=observed[-1] if observed else None,
        last_run=dict(observed_at=last[0], status=last[1], requests=last[2], cost_usd=last[3], **json.loads(last[4])) if last else None,
        total_requests=sum(r[2] for r in runs), total_cost_usd=round(sum(r[3] for r in runs), 4),
        tracked_works=len(pool), papers=len(rows), merged_versions=sum(len(r["versions"]) for r in rows),
        title_only=sum(r["title_only"] for r in rows), with_growth=sum(r["growth"] is not None for r in rows),
        scopes_collected={k: v[:10] for k, v in sorted(years.items())},
        in_library=sum(r["status_key"] != "outside" for r in rows))
    return result
