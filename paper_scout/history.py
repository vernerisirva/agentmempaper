"""Unpaid arXiv recovery. Only verified submission days advance the calendar."""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import UTC, date, datetime, timedelta
import json
import os
from pathlib import Path
from xml.etree.ElementTree import ParseError

from paper_scout.batch_population import identities, _row_identities
from paper_scout.config import TRACK_SITES, load_config
from paper_scout.deduplication import canonical_key, normalize_doi
from paper_scout.fetchers import ArxivFetcher
from paper_scout.http import HttpClient, HttpRequestError
from paper_scout.research import SemanticScreen, settings
from paper_scout.revisions import observe_revision
from paper_scout.state import PaperStore

START = date(2026, 1, 1)
MAX_DAYS = 3
DAY = timedelta(days=1)
GAPS = tuple(date(2026, 12, d) for d in (24, 25, 26, 28, 30))
# A rolling scan may predate arXiv indexing. Use the existing mature verification boundary.
MATURE_DAYS = 7

SCHEMA = """
CREATE TABLE IF NOT EXISTS arxiv_gap_checks (
 day TEXT NOT NULL, checked TEXT NOT NULL, complete INTEGER NOT NULL,
 available INTEGER, retrieved INTEGER NOT NULL, eligible INTEGER, added INTEGER,
 issue TEXT, PRIMARY KEY(day,checked));
CREATE TABLE IF NOT EXISTS arxiv_scan_days (
 day TEXT PRIMARY KEY, checked_at TEXT NOT NULL, attempts INTEGER NOT NULL,
 complete INTEGER NOT NULL, available INTEGER, retrieved INTEGER NOT NULL,
 eligible INTEGER, added INTEGER, issue TEXT);
CREATE TABLE IF NOT EXISTS arxiv_revision_runs (
 checked_at TEXT PRIMARY KEY, examined INTEGER, eligible INTEGER, added INTEGER,
 refreshed INTEGER, capped INTEGER, error TEXT);
CREATE TABLE IF NOT EXISTS arxiv_recovery_plans (
 run_id TEXT PRIMARY KEY, days TEXT NOT NULL, revisions_complete INTEGER NOT NULL DEFAULT 0);
"""


def plan_days(db, today, limit, verified=(), incomplete=()):
    """Continue below the oldest attempt. Reserve a slot for a missed or failed date.

    The daily and weekly listings cover the newest dates, in any year. A date that aged out
    without a verified listing is missed. It must not wait for the sweep to reach January 2026,
    and the sweep must not wait for it. A manual run of a single date
    alternates between the sweep and failed dates, and takes a missed one when neither is left."""
    if not 1 <= limit <= MAX_DAYS:
        raise ValueError(f"history requires 1 to {MAX_DAYS} days")
    last = today - timedelta(days=settings()["discovery"]["recovery_days"])
    rows = db.execute("SELECT day,complete,attempts,checked_at FROM arxiv_scan_days ORDER BY checked_at,day").fetchall()
    verified = set(verified)
    verified.update(date.fromisoformat(day) for day, in db.execute(
        "SELECT day FROM arxiv_gap_checks WHERE complete AND checked>=date(day,'+7 days')"))
    attempted = {date.fromisoformat(d) for d, *_ in rows}
    mature = today - MATURE_DAYS * DAY
    # Retry a known incomplete rolling date before it ages out of the 30-day window.
    # One such date per bounded run leaves room for the original historical sweep.
    # A later provisional rolling result must not hide an outstanding maturity check.
    if db.execute("SELECT 1 FROM arxiv_gap_checks LIMIT 1").fetchone():
        incomplete = set(incomplete).union(GAPS)
    recent = set(incomplete) - verified
    urgent = sorted(d for d in recent - attempted if START <= d <= mature and d > last)
    due, retry = [], []
    for day, done, attempts, checked in rows:
        day = date.fromisoformat(day)
        if not done and day not in verified and (day <= last or day in recent and day <= mature):
            waited = today - date.fromisoformat(checked[:10])
            if waited >= min(7*(attempts-1), 28)*DAY:
                (urgent if day > last else due).append(day)
            elif day <= last:
                retry.append(day)
    missing = [last - i*DAY for i in range((last-START).days+1)
               if last-i*DAY not in attempted and last-i*DAY not in verified]
    cursor = min(attempted, default=last+DAY)
    sweep, missed = [d for d in missing if d < cursor], [d for d in missing if d >= cursor]
    # A failed date goes first, then waits up to four weeks between tries. So missed dates cannot
    # starve it, and a date that always fails cannot starve them.
    other = due + missed + retry
    if urgent:
        # Never schedule the same date twice, even if it is also on the historical cursor.
        return (sorted(urgent)[:1] + sweep[:1] + other[:1] + sweep[1:] + other[1:])[:limit]
    if limit == 1 and rows and rows[-1][1] and due + retry:
        return (due + retry)[:1]
    return (sweep[:1] + other[:1] + sweep[1:] + other[1:])[:limit]


def _refresh(store, key, paper, match, now):
    """Update an unambiguous owner in place. Never replace a verdict or infer its version."""
    with store._connect() as db:
        row = db.execute("SELECT * FROM papers WHERE canonical_key=?", (key,)).fetchone()
        if any(a.startswith("arxiv:") and a != "arxiv:" + paper.arxiv_id for a in _row_identities(row)):
            return None
        change = observe_revision(db, row, paper, now)
        if change == "stale":
            return None
        topics = set(json.loads(row["research_topics"] or "[]"))
        if match.decision == "relevant":
            topics.update(match.tags)
            db.execute("""UPDATE papers SET research_topics=?,research_score=MAX(COALESCE(research_score,0),?),
                       relevance_decision='relevant' WHERE canonical_key=?""",
                       (json.dumps(sorted(topics)), match.score, key))
        if change == "same":
            return False
        db.execute("""UPDATE papers SET title=?,abstract=?,abstract_summary=NULL,authors_json=?,
                   arxiv_id=?,doi=COALESCE(doi,?),url=?,updated_date=?,last_seen_at=datetime('now')
                   WHERE canonical_key=?""",
                   (paper.title, paper.abstract, json.dumps(paper.authors), paper.arxiv_id,
                    normalize_doi(paper.doi), paper.url, paper.updated_date, key))
        return True


class Catalog:
    """Resolve all four libraries before writing. A weak title match cannot authorize an edit."""

    def __init__(self, stores, screen):
        self.stores = stores
        self.screen = screen
        self.index = defaultdict(set)
        for track, store in stores.items():
            with store._connect() as db:
                for row in db.execute("""SELECT canonical_key,title,arxiv_id,doi,openalex_id,
                                      semantic_scholar_id,url FROM papers"""):
                    for alias in _row_identities(row):
                        self.index[alias].add((track, row["canonical_key"]))

    def ingest(self, papers, now, source="history", *, add_only=False):
        eligible = added = refreshed = 0
        for paper in papers:
            match = self.screen.classify(paper)
            relevant = match.decision == "relevant"
            eligible += int(relevant)
            aliases = identities(canonical_key(paper), title=paper.title, doi=paper.doi,
                                 arxiv_id=paper.arxiv_id, url=paper.url)
            strong = set()
            known = False
            for alias in aliases:
                owners = self.index.get(alias, ())
                known |= bool(owners)
                if not alias.startswith("title:"):
                    strong.update(owners)
            matched = set()
            if add_only and (known or not relevant or
                             any(store.existing_key(paper) for store in self.stores.values())):
                continue
            if not known and relevant:
                key = self.stores["agent_memory"].upsert_paper(paper, match)
                with self.stores["agent_memory"]._connect() as db:
                    db.execute("UPDATE papers SET recovery_source=? WHERE canonical_key=?", (source, key))
                matched.add(("agent_memory", key))
                added += 1
            elif strong:
                for track, key in strong:
                    if track != "computer_vision":
                        changed = _refresh(self.stores[track], key, paper, match, now)
                        if changed is not None:
                            matched.add((track, key))
                            refreshed += int(changed)
            if matched:
                for alias in aliases:
                    self.index[alias].update(matched)
        return eligible, added, refreshed


def usable(paper, today):
    return bool(paper.arxiv_id and paper.title.strip() and paper.authors and paper.abstract.strip()
                and paper.published_date and paper.updated_date
                and paper.published_date <= paper.updated_date <= today.isoformat())


def _verified(result, day, today):
    n = len(result.candidates)
    return (not result.incomplete and not result.page_error and not result.page_limit_reached
            and type(result.available) is int and result.available == result.raw_count == n
            and len({p.arxiv_id for p in result.candidates}) == n
            and all(usable(p, today) and p.published_date == day.isoformat() for p in result.candidates))


def repair_december(paths, *, observed=None, fetcher=None, screen=None, verified=()):
    """Add missing works only. Never move the historical cursor or edit a known paper.

    Only the scheduled planner certifies mature history. Do not retry
    provisional listings here. They are rechecked after seven days.
    """
    today = (observed or datetime.now(UTC)).date()
    if set(paths) != set(TRACK_SITES) or not all(Path(p).is_file() for p in paths.values()):
        raise ValueError("all four restored databases required")
    stores = {t: PaperStore(p) for t, p in paths.items()}
    main = stores["agent_memory"]
    with main._connect() as db:
        db.executescript(SCHEMA)
        done = set(verified)
        done.update(date.fromisoformat(d) for d, in db.execute("SELECT day FROM arxiv_scan_days WHERE complete"))
        checks = list(db.execute("SELECT day,checked,complete FROM arxiv_gap_checks ORDER BY checked"))
    done.update(date.fromisoformat(key) for key, *_ in checks)
    due = [d for d in GAPS if d <= today and d not in done]
    if not due:
        return []
    fetcher = fetcher or ArxivFetcher(HttpClient(timeout_seconds=30, retries=1, min_interval_seconds=3.2))
    catalog = Catalog(stores, screen or SemanticScreen())
    report = []
    for day in due:
        result = fetcher.submission_day(day, 250, 4)
        issue = result.page_error
        eligible = added = None
        if not _verified(result, day, today):
            issue = issue or ("page_limit" if result.page_limit_reached else "unverified_count_or_metadata")
        elif not result.candidates and today < day + MATURE_DAYS*DAY:
            issue = "pending_indexing"
        else:
            eligible, added, _ = catalog.ingest(result.candidates, today.isoformat(), add_only=True)
        record = dict(day=str(day), checked=str(today), complete=issue is None, available=result.available,
                      retrieved=len(result.candidates), eligible=eligible, added=added, issue=issue)
        with main._connect() as db:
            db.execute("INSERT INTO arxiv_gap_checks VALUES(:day,:checked,:complete,:available,"
                       ":retrieved,:eligible,:added,:issue)", record)
        report.append(record)
        if result.page_error:
            break
    return report


def _plan(db, today, limit, verified, run_id, incomplete=()):
    """A rerun of an already persisted workflow may finish its dates, never claim new ones."""
    if run_id:
        row = db.execute("SELECT days,revisions_complete FROM arxiv_recovery_plans WHERE run_id=?",
                         (run_id,)).fetchone()
        if row:
            dates = [date.fromisoformat(d) for d in json.loads(row[0])]
            if not len(dates) <= limit <= MAX_DAYS or limit < 1:
                raise ValueError("recovery plan exceeds the requested limit")
            done = {d for d, in db.execute("SELECT day FROM arxiv_scan_days WHERE complete=1")}
            return [d for d in dates if d.isoformat() not in done and d not in verified], bool(row[1])
    dates = plan_days(db, today, limit, verified, incomplete)
    if run_id:
        db.execute("INSERT INTO arxiv_recovery_plans(run_id,days) VALUES(?,?)",
                   (run_id, json.dumps([d.isoformat() for d in dates])))
    return dates, False


def recover(paths, limit=2, *, observed=None, fetcher=None, screen=None, verified=(), run_id=None, incomplete=()):
    """Two dates by default. Failed days stay pending and never contribute partial counts."""
    observed = observed or datetime.now(UTC)
    today, now = observed.date(), observed.isoformat()
    # Do not silently deduplicate against an empty replacement store.
    if set(paths) != set(TRACK_SITES) or not all(Path(p).is_file() for p in paths.values()):
        raise ValueError("all four restored databases required")
    stores = {t: PaperStore(p) for t, p in paths.items()}
    main = stores["agent_memory"]
    with main._connect() as db:
        db.executescript(SCHEMA)
        planned, swept = _plan(db, today, limit, verified, run_id, incomplete)
        last, = db.execute("""SELECT MAX(substr(checked_at,1,10)) FROM arxiv_revision_runs
                              WHERE error IS NULL AND capped=0""").fetchone()
    report = {"days": []}
    if swept and not planned:
        return dict(report, revisions={"previously_completed": True})
    catalog = Catalog(stores, screen or SemanticScreen())
    fetcher = fetcher or ArxivFetcher(HttpClient(timeout_seconds=15, retries=1, min_interval_seconds=3.1))
    provider_error = False
    for day in planned:
        with main._connect() as db:
            row = db.execute("SELECT attempts FROM arxiv_scan_days WHERE day=?", (day.isoformat(),)).fetchone()
        attempt = 1 + (row[0] if row else 0)
        result = fetcher.submission_day(day, 250, min(16, 4 * attempt))
        retrieved = len(result.candidates)
        complete = _verified(result, day, today)
        eligible = added = None
        issue = None
        if complete:
            eligible, added, _ = catalog.ingest(result.candidates, now, add_only=day in GAPS)
        else:
            issue = result.page_error or ("page_limit" if result.page_limit_reached else "unverified_count_or_metadata")
        with main._connect() as db:
            db.execute("INSERT OR REPLACE INTO arxiv_scan_days VALUES(?,?,?,?,?,?,?,?,?)",
                       (day.isoformat(), now, attempt, complete, result.available, retrieved, eligible, added, issue))
        report["days"].append(dict(day=day.isoformat(), complete=complete, available=result.available,
                                  retrieved=retrieved, eligible=eligible, added=added, issue=issue))
        if result.page_error and result.page_error not in ("ValueError", "ParseError"):
            # Stop pagination. A single interrupted response still permits the independent
            # update query on the same throttled client. HTTP and Retry-After stop both.
            provider_error = result.page_error not in ("timeout", "incomplete_response", "connection_error")
            break

    if swept:
        return dict(report, revisions={"previously_completed": True})
    if provider_error:
        revision = dict(error="skipped_after_provider_error")
    else:
        try:
            # Extend the overlap after an interruption, within the same four-page bound.
            since = today - 3*DAY
            result = fetcher.revisions(today - 7*DAY, min(since, date.fromisoformat(last)) if last else since)
        except (HttpRequestError, ValueError, ParseError) as exc:
            revision = dict(error=type(exc).__name__)
        else:
            if result.page_error and not result.page_count:
                revision = dict(error=result.page_error)
            else:
                candidates = [p for p in result.candidates if usable(p, today)]
                eligible, added, refreshed = catalog.ingest(candidates, now, "revision")
                revision = dict(examined=len(candidates), eligible=eligible, added=added,
                                refreshed=refreshed, capped=result.page_limit_reached)
                if result.page_error or len(candidates) < len(result.candidates):
                    revision["error"] = result.page_error or "incomplete_metadata"
                elif result.incomplete:
                    revision["capped"] = True
    with main._connect() as db:
        db.execute("INSERT OR REPLACE INTO arxiv_revision_runs VALUES(?,?,?,?,?,?,?)",
                   (now, *(revision.get(k) for k in ("examined","eligible","added","refreshed","capped","error"))))
        if run_id and not revision.get("error") and not revision.get("capped"):
            db.execute("UPDATE arxiv_recovery_plans SET revisions_complete=1 WHERE run_id=?", (run_id,))
    report["revisions"] = revision
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=2, choices=range(1, MAX_DAYS+1))
    parser.add_argument("--repair-december", action="store_true")
    args = parser.parse_args()
    paths = {t: load_config(track_id=t).sqlite_path for t in TRACK_SITES}
    from paper_scout.coverage import flow_reports, observed_days
    today = datetime.now(UTC).date()
    rolling = observed_days(flow_reports(Path("reports/paper_scout"),today))
    # A same-day response can predate indexing. Skip only verified, mature scans.
    verified = {date.fromisoformat(d) for d,row in rolling.items()
                if row["complete"] and date.fromisoformat(row["checked"]) >= date.fromisoformat(d)+MATURE_DAYS*DAY}
    incomplete = {date.fromisoformat(d) for d, row in rolling.items() if not row["complete"]}
    if args.repair_december:
        result = dict(days=repair_december(paths, verified=verified), revisions={"skipped": True})
    else:
        result = recover(paths, args.days, verified=verified, incomplete=incomplete,
                         run_id=os.environ.get("GITHUB_RUN_ID"))
    print(json.dumps(result, indent=2))
    if result["revisions"].get("error") or any(not d["complete"] for d in result["days"]):
        print("::warning::Incomplete arXiv recovery. Verified progress retained and unfinished dates will be retried.")
