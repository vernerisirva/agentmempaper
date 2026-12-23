"""Read-only planning for opt-in preliminary notes after ordinary science.

The workflow checks rollout approval and holds the production writer lock through
planning, durable staging and settlement. Only preliminary_pilot.stage can
reserve these slots. Planning calls no model and never releases a reservation.
"""
from contextlib import ExitStack
from datetime import date, timedelta
from decimal import Decimal
import json
import os
from pathlib import Path
import re
import sqlite3
import time

from paper_scout import daily_budget, preliminary, provider_budget, subject_tiers
from paper_scout.batch_population import identities
from paper_scout.coverage_operations import _time
from paper_scout.dates import earliest_publication, leaderboard_publication
from paper_scout.operational_preflight import CostCeilingExceeded, MAX_PAPERS_PER_DAY
from paper_scout.preliminary_pilot import candidate, exclusion_index, readonly
from paper_scout.provider_budget import LIMIT, USD
from paper_scout.revisions import version
from paper_scout.runtime_snapshot import STATE_PATHS


FLAG = "PAPER_SCOUT_RECURRING"
MAX_NOTES = 24
MAX_ACQUISITIONS = 48
REPOSITORY = "vernerisirva/agentmempaper"
# A reviewed change may pin the exact (policy, model, effort) only after
# independent validation passes. No currently evaluated route qualifies.
APPROVED_ROUTE = None


def route_enabled():
    return (APPROVED_ROUTE == (preliminary.VERSION, preliminary.PRIMARY_MODEL, "low")
            and os.environ.get(FLAG) == preliminary.VERSION)


def scheduled_run(root, today):
    """Bind the allowlisted route to a successful, first-attempt scheduled walk.

    Check all event data in Python, including case-sensitive repository flags.
    A deployment-only dispatch, rerun or no-op success cannot authorize inference.
    """
    from paper_scout.discovery_metrics import assessment_health
    env = os.environ
    if (not route_enabled() or env.get("GITHUB_ACTIONS") != "true"
            or env.get("GITHUB_REPOSITORY") != REPOSITORY or env.get("GITHUB_REF") != "refs/heads/main"
            or env.get("GITHUB_RUN_ATTEMPT") != "1" or env.get("GITHUB_EVENT_NAME") != "workflow_run"):
        return None
    event = json.loads(Path(env["GITHUB_EVENT_PATH"]).read_bytes())
    run = event["workflow_run"]
    run_id = run["id"]
    if (event["action"] != "completed" or run["name"] != "Paper Scout"
            or run["path"] != ".github/workflows/paper-scout.yml" or run["head_branch"] != "main"
            or run["head_repository"]["full_name"] != REPOSITORY or run["event"] != "schedule"
            or run["conclusion"] != "success" or run["run_attempt"] != 1
            or type(run_id) is not int or run_id < 1):
        return None
    path = root / "reports/paper_scout" / f"operational-metrics-{today}-{run_id}-1.json"
    if not path.is_file():
        return None
    report = json.loads(path.read_bytes())
    finished = _time(report["completed_at"])
    started = _time(report.get("started_at"))
    snapshot = _time(json.loads((root / "docs/data/radar.json").read_bytes())["snapshot_utc"])
    if (report["origin"] != dict(event="schedule", purpose="science", run_id=str(run_id), attempt="1")
            or not finished or not snapshot or not (finished.date() == today == snapshot.date())
            or not started or started.date() != today or started > finished
            or report["budget"].get("reservation_day_utc") != str(today)
            or finished > snapshot or report["provider_ledger"]["day"] != str(today)
            or report["assessment"]["papers_successfully_assessed"] <= 0
            or report["assessment"]["papers_attempted"] < report["assessment"]["papers_successfully_assessed"]
            or assessment_health(report, requested=True)[0] not in ("completed", "partial")):
        return None
    return str(run_id)


def allocation(manual=False):
    """Operator knobs may reserve more capacity but cannot waive production floors."""
    def amount(name, default, dollars=False):
        raw = os.environ.get("PAPER_SCOUT_" + name) or str(default)
        if not re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{1,9})?" if dollars else r"[0-9]{1,3}", raw):
            raise ValueError("invalid " + name)
        return int(Decimal(raw) * (USD if dollars else 1))

    limit = amount("PILOT_LIMIT", 2) if manual else amount("RECURRING_LIMIT", 8)
    if limit > MAX_NOTES:
        raise ValueError("preliminary allocation exceeds the bounded rollout")
    return dict(limit=limit, science_slots=max(100, amount("SCIENCE_SLOTS", 100)),
                recovery_slots=max(8, amount("RECOVERY_SLOTS", 8)),
                science_google=max(6*USD, amount("SCIENCE_GOOGLE_USD", 6, True)),
                recovery_google=max(USD//2, amount("RECOVERY_GOOGLE_USD", "0.5", True)))


def _allowance(path, today, limit, science_slots, recovery_slots, science_google, recovery_google, *, manual=False):
    """Use actual settled science against its floor. Keep the recovery reserve intact."""
    day = str(today)
    if daily_budget.utc_day() != today:
        return 0, 0
    with readonly(path) as db:
        db.execute("BEGIN")
        # Match the daily ledger's two-date claim protection. An old unsettled
        # provider commitment or dispute remains a stop even after claim expiry.
        if db.execute("""SELECT 1 FROM operational_daily_budget
                      WHERE day>=? AND (owner IS NOT NULL OR started!=0)""",
                      (str(today - timedelta(days=1)),)).fetchone():
            return 0, 0
        row = db.execute("""SELECT attempts,spent,scout_router FROM operational_daily_budget
                         LEFT JOIN operational_provider_days USING(day) WHERE day=?""", (day,)).fetchone()
        if manual and not row:
            if db.execute("""SELECT 1 FROM operational_provider_days WHERE day=?
                          UNION ALL SELECT 1 FROM operational_provider_calls WHERE ? BETWEEN day AND ended""",
                          (day, day)).fetchone():
                return 0, 0
            row = (0, 0, 0)  # Existing ledger with no activity yet this UTC day.
        if (not row or type(row[0]) is not int or row[0] < int(not manual) or row[2] is None
                or not 0 <= row[2] <= row[1] <= LIMIT["openrouter"]/USD):
            return 0, 0
        if db.execute("""SELECT 1 FROM operational_provider_calls
                      WHERE debit IS NULL OR ended IS NULL OR basis='disputed' OR ended<day
                      OR (? BETWEEN day AND ended AND
                          (basis NOT IN ('estimated','verified_carry','unsent')
                           OR provider NOT IN ('google','openai')
                           OR benchmark NOT IN (0,1,2) OR debit NOT BETWEEN 0 AND maximum
                           OR (basis='estimated' AND debit=0)
                           OR (basis='unsent' AND (debit!=0 OR benchmark=1))))""", (day,)).fetchone():
            return 0, 0
        science, = db.execute("""SELECT SUM(debit) FROM operational_provider_calls
            WHERE day=? AND ended=? AND provider='google' AND model=? AND benchmark=0
            AND basis='estimated'""", (day, day, preliminary.PRIMARY_MODEL)).fetchone()
        if (row[0] > 0) != bool(science):
            return 0, 0
        notes = 0
        if db.execute("PRAGMA table_info(discovery_notes_v1)").fetchone():
            notes, = db.execute("""SELECT COUNT(*) FROM discovery_notes_v1
                JOIN operational_provider_calls c USING(reference)
                WHERE c.benchmark=1 AND ? BETWEEN c.day AND c.ended""", (day,)).fetchone()
        slots = MAX_PAPERS_PER_DAY - max(science_slots, row[0]) - recovery_slots
        slots -= daily_budget.benchmark_attempts(db, today)
        used = provider_budget._totals(db, today)
        if any(not 0 <= value <= LIMIT[p] for p, value in used.items()):
            return 0, 0
        remaining = min(LIMIT["google"] - used.get("google", 0),
                        provider_budget.TOTAL - LIMIT["openrouter"] - sum(used.values()))
        spare = remaining - max(0, science_google - (science or 0)) - recovery_google
        return min(slots, limit - notes), spare


def _study_groups(dbs, index):
    """Exclude any study job, including uncertain or unfinished dispatches."""
    groups = set()
    for db in dbs:
        if db.execute("PRAGMA table_info(preliminary_study_inputs)").fetchone():
            for manifest, in db.execute("SELECT manifest FROM preliminary_study_inputs"):
                for case in json.loads(manifest)["cases"]:
                    for alias in identities(case["canonical_id"]):
                        groups.add(index.get(alias, alias))
        if db.execute("PRAGMA table_info(preliminary_study_jobs)").fetchone():
            for key, revision in db.execute("SELECT canonical,revision FROM preliminary_study_jobs"):
                for alias in identities(key, arxiv_id=revision):
                    groups.add(index.get(alias, alias))
    return groups


def _check_versions(dbs, index, rows, forbidden):
    """A later revision on any alias vetoes a stale primary v1."""
    for db in dbs:
        versioned = db.execute("PRAGMA table_info(arxiv_versions)").fetchone()
        db.row_factory = sqlite3.Row
        for alias, group in index.items():
            if group not in rows or group in forbidden or not alias.startswith("canonical:"):
                continue
            key = alias.removeprefix("canonical:")
            if versioned and db.execute("""SELECT 1 FROM arxiv_versions WHERE canonical_key=?
                                         AND revision>1""", (key,)).fetchone():
                forbidden.add(group)
                continue
            record = db.execute("""SELECT arxiv_id,published_date,updated_date,url,original_publication,
                relevance_decision, CASE WHEN json_valid(raw_json) THEN json_extract(raw_json,'$.entry_id')
                END AS entry_id FROM papers WHERE canonical_key=?""", (key,)).fetchone()
            if not record:
                continue
            row = rows[group]
            row["original"] = earliest_publication(row.get("original"), record["original_publication"])
            if db is dbs[0] and key == row["key"] and record["relevance_decision"] != "relevant":
                forbidden.add(group)
            conflict = record["arxiv_id"] and (
                "arxiv:" + record["arxiv_id"] != row["key"] or record["published_date"] != record["updated_date"])
            if conflict or any("arxiv.org/" in (url or "") and version(url) > 1
                               for url in (record["url"], record["entry_id"])):
                forbidden.add(group)


def _queue(root, today, ids=None):
    # Radar has already applied the current topical and operational queue rules.
    # No detail sidecars, scientific judgments or study outputs are needed.
    if ids is None:
        radar = json.loads((root / "docs/data/radar.json").read_bytes())
        snapshot = _time(radar.get("snapshot_utc"))
        if radar.get("as_of") != str(today) or not snapshot or snapshot.date() != today:
            return []
        cards = radar["papers"]
    else:
        if not 1 <= len(ids) <= MAX_ACQUISITIONS or any(
                not re.fullmatch(r"[0-9]{4}\.[0-9]{4,5}", aid) for aid in ids):
            raise ValueError("supply one to 48 arXiv identifiers")
        cards = [dict(manuscript="https://arxiv.org/pdf/"+aid) for aid in ids]
    index, blocked, seen = exclusion_index(root)
    with ExitStack() as stack:
        dbs = [stack.enter_context(readonly(root / p)) for p in STATE_PATHS]
        forbidden = blocked | seen | _study_groups(dbs, index)
        rows = {}
        for row in cards:
            match = re.fullmatch(r"https://arxiv\.org/pdf/([0-9]{4}\.[0-9]{4,5})", row.get("manuscript", ""))
            if not match:
                continue
            key = "arxiv:" + match[1]
            group = index.get("canonical:" + key)
            if not group or group in forbidden:
                continue
            if ids is None and (row["status"] != "queued" or "review" in row):
                forbidden.add(group)
                continue
            # Publication verifies notes against the main track only.
            if ids is None and not re.fullmatch(r"papers/[\w.-]+\.html", row["detail"]):
                continue
            rows.setdefault(group, dict(row, key=key))

        _check_versions(dbs, index, rows, forbidden)
        eligible = []
        for group, row in rows.items():
            if group in forbidden:
                continue
            try:
                paper, revision = candidate(dbs[0], row["key"])
                published = date.fromisoformat(paper.published_date[:10])
                original = leaderboard_publication([str(published), row.get("original")], [row["key"]])
                published_days = (str(published), original if len(original) == 10 else "")
                if published > today or (ids is None and (
                        row["published"] not in published_days or paper.title != row["title"])):
                    continue
            except (TypeError, ValueError, AttributeError):
                continue
            eligible.append(dict(row, paper=paper, revision=revision, published=original))
        return eligible


def prepare_recurring(root, today, limit=8, *, science_slots=100, recovery_slots=8,
                      science_google=6*USD, recovery_google=USD//2):
    """Return full, verified v1 sources ready to stage under the same writer.

    The initial daily cap includes manual pilot notes and paid invalid attempts.
    Protect 100 ordinary attempts and $6 of Gemini including science already
    performed, plus eight attempts and $0.50 for recovery. Dollar arguments are
    integer nanodollars. The pilot cannot borrow from another provider.
    """
    if not route_enabled():
        return []
    return _prepare(root, today, None, limit, science_slots, recovery_slots, science_google, recovery_google)


def prepare_manual(root, today, ids, **settings):
    """Preserve operator order for bounded manual pilots under the shared allocation."""
    return _prepare(root, today, ids, **settings)


def _prepare(root, today, ids, limit, science_slots, recovery_slots, science_google, recovery_google):
    if (any(type(n) is not int or n < 0 for n in
            (limit, science_slots, recovery_slots, science_google, recovery_google))
            or limit > MAX_NOTES):
        raise ValueError("invalid recurring allocation")
    if not limit:
        return []
    root = Path(root)
    settings = (root / STATE_PATHS[0], today, limit, science_slots, recovery_slots,
                science_google, recovery_google)
    try:
        count, budget = _allowance(*settings, manual=ids is not None)
        # Even an empty manuscript must fit the wire framing and output cap.
        empty = dict(model=preliminary.PRIMARY_MODEL, max_tokens=preliminary.MAX_OUTPUT_TOKENS,
                     messages=[dict(role=r, content="") for r in ("system", "user")])
        minimum, _ = provider_budget.bound("google", empty, today)
        if count <= 0 or budget < minimum:
            return []
        candidates = _queue(root, today, ids)
        if ids is None:
            candidates = subject_tiers.ordered(candidates, today, min(count*3, MAX_ACQUISITIONS))
        sources = []
        spent = 0
        for item in candidates:
            if len(sources) >= count or spent + minimum > budget:
                break
            time.sleep(3.2)
            if daily_budget.utc_day() != today:
                return []
            try:
                source = preliminary.acquire(item["paper"], item["revision"])
                if source["revision"] != item["revision"] or source["context"]["canonical_id"] != item["key"]:
                    continue
                _, body, _ = preliminary.request(source)
            except Exception as exc:
                print("Skipped recurring manuscript during acquisition or coverage checks", type(exc).__name__)
                continue
            maximum, _ = provider_budget.bound("google", body, today)
            if spent + maximum <= budget:
                sources.append(source)
                spent += maximum
        count, budget = _allowance(*settings, manual=ids is not None)
        return sources if len(sources) <= count and spent <= budget else []
    except (OSError, sqlite3.Error, KeyError, AttributeError, TypeError, ValueError, CostCeilingExceeded) as exc:
        print("Skipped recurring reviews due to unavailable queue, ledger or prices", type(exc).__name__)
        return []
