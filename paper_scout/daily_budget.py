"""UTC spending reservations stored in the existing private root database."""
from contextlib import closing
from datetime import UTC, datetime, timedelta
import json
import math
import os
from pathlib import Path
import sqlite3
import sys
from urllib.request import Request, urlopen
from uuid import uuid4

from paper_scout.operational_preflight import DEFAULT_OPENROUTER_RUN_CEILING_USD, ESTIMATED_OPENROUTER_USD_PER_PAPER, MAX_PAPERS_PER_DAY


def utc_day():
    return datetime.now(UTC).date()


def benchmark_attempts(db, day):
    # Matched route requests reserve dollars in the shared router balance.
    # Their separate slot receipts never inflate production completions.
    routed = 0
    if db.execute("PRAGMA table_info(router_development_v1)").fetchone():
        routed, = db.execute("""SELECT count(*) FROM router_development_v1
            WHERE day=? OR debit IS NULL""", (str(day),)).fetchone()
    if not db.execute("PRAGMA table_info(operational_provider_calls)").fetchone():
        return routed
    if db.execute("PRAGMA table_info(gate_trial_runs_v1)").fetchone():
        # A persisted plan reserves every slot until close. An interrupted
        # run may have sent everything. Once complete use actual calls,
        # including OpenRouter. Google already has ledger rows for the
        # same calls and its temporary monetary hold is not a request.
        trial, = db.execute("""SELECT COALESCE(SUM(CASE WHEN outcome='complete'
                              THEN (SELECT COUNT(*) FROM gate_trial_calls_v1 c WHERE c.owner=r.owner)
                              ELSE json_array_length(planned) END),0)
                              FROM gate_trial_runs_v1 r WHERE day=?""", (str(day),)).fetchone()
        other, = db.execute("""SELECT COUNT(*) FROM operational_provider_calls c
                              WHERE benchmark=1 AND (? BETWEEN day AND ended OR debit IS NULL)
                              AND NOT EXISTS (SELECT 1 FROM gate_trial_runs_v1 r
                                              WHERE r.owner=c.owner AND r.day=?)""",
                            (str(day), str(day))).fetchone()
        return routed + trial + other
    return routed + db.execute("""SELECT count(*) FROM operational_provider_calls
                         WHERE benchmark=1 AND (? BETWEEN day AND ended OR debit IS NULL)""", (str(day),)).fetchone()[0]


def _ensure_day(db, day):
    # A previous interrupted matched request is a liability, even on a
    # new accounting day. Fund it once at creation, never on a rerun.
    carry = 0
    if db.execute("PRAGMA table_info(router_development_v1)").fetchone():
        carry, = db.execute("""SELECT COALESCE(SUM(maximum),0) FROM router_development_v1
            WHERE debit IS NULL AND day < ?""", (str(day),)).fetchone()
    db.execute("INSERT OR IGNORE INTO operational_daily_budget(day,attempts,spent) VALUES(?,0,?)",
               (day.isoformat(), carry / 1_000_000_000))


def reserve_day(path, day, candidates=None, *, reasons=None, needs_router=True, rotation=None):
    """Claim the day's remaining allowance before any provider request is made."""
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS operational_daily_budget (
                   day TEXT PRIMARY KEY, spent REAL NOT NULL DEFAULT 0,
                   owner TEXT, started INTEGER NOT NULL DEFAULT 0,
                   attempts INTEGER NOT NULL DEFAULT 0, candidates TEXT)""")
        columns = {row[1] for row in db.execute("PRAGMA table_info(operational_daily_budget)")}
        if "candidates" not in columns:
            db.execute("ALTER TABLE operational_daily_budget ADD COLUMN candidates TEXT")
        if "attempts" not in columns:
            # NULL means the legacy counter is unknown, so that date cannot be claimed.
            db.execute("ALTER TABLE operational_daily_budget ADD COLUMN attempts INTEGER")
        _ensure_day(db, day)
        # An interrupted assessment might have crossed midnight. Hold its
        # remaining allowance through the following day as well.
        prior = (day - timedelta(days=1)).isoformat()
        held = db.execute("""SELECT day FROM operational_daily_budget
                             WHERE day >= ? AND owner IS NOT NULL""", (prior,)).fetchone()
        if held:
            if reasons is not None:
                reasons.append("previous_day_reservation_held" if held[0] == prior else "daily_reservation_held")
            return None
        owner = ("rotation-" if rotation is not None else "") + uuid4().hex
        limit = MAX_PAPERS_PER_DAY - benchmark_attempts(db, day)
        claimed = db.execute("""UPDATE operational_daily_budget SET owner=?, started=0, candidates=?
                                WHERE day=? AND attempts < ? AND (spent <= ? OR ?)""",
                             (owner, json.dumps(sorted(candidates)) if candidates is not None else None,
                              day.isoformat(), limit, round(DEFAULT_OPENROUTER_RUN_CEILING_USD
                                                            - ESTIMATED_OPENROUTER_USD_PER_PAPER, 8), not needs_router))
        if not claimed.rowcount and reasons is not None:
            attempts, = db.execute("SELECT attempts FROM operational_daily_budget WHERE day=?", (day.isoformat(),)).fetchone()
            reasons.append("unknown_daily_attempts" if attempts is None else
                           "daily_paper_limit_reached" if attempts >= limit else "openrouter_ceiling_reached")
        if claimed.rowcount and rotation is not None:
            from paper_scout.interest_queue import claim
            claim(db,owner,day,rotation,candidates)
        return owner if claimed.rowcount else None


def assessment_claims(path, owner, today=None):
    """Retain unresolved manuscript identities after an interrupted private checkpoint.

    An unsettled claim withholds its nominees for the same window that it holds the
    allowance: its own UTC day and the following one, which covers a call spanning
    midnight. After that the nominees return to ordinary selection, where their own
    retry history still applies. Without this expiry a single timeout or crash would
    withhold an entire nomination list indefinitely, because nothing else settles it.
    """
    blocked = set()
    own = None
    if not Path(path).exists():
        return blocked, own
    cutoff = ((today or utc_day()) - timedelta(days=1)).isoformat()
    with closing(sqlite3.connect(path)) as db:
        if "candidates" not in {row[1] for row in db.execute("PRAGMA table_info(operational_daily_budget)")}:
            return blocked, own
        for claim, raw, day in db.execute("SELECT owner,candidates,day FROM operational_daily_budget WHERE owner IS NOT NULL AND candidates IS NOT NULL"):
            aliases = set(json.loads(raw))
            if claim == owner:
                own = aliases
            elif day >= cutoff:
                blocked.update(aliases)
    return blocked, own


def missing_receipt_aliases(path):
    """Prevent a duplicate paid call when the final private receipt was lost."""
    if not Path(path).exists():
        return set()
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("PRAGMA table_info(operational_receipt_gaps)").fetchone():
            return set()
        return {key for raw, in db.execute("SELECT aliases FROM operational_receipt_gaps")
                for key in json.loads(raw)}


def reservation_day(path, owner):
    """The UTC day an existing reservation was claimed for.

    The assess step must start the reservation that was claimed, not whatever day the
    clock shows when it begins: a run that claims just before midnight would otherwise
    fail to start its own reservation and leave it held. Starting the claimed day lets
    the ordinary expiry check stop paid work and settle the reservation cleanly.
    """
    with closing(sqlite3.connect(path)) as db:
        row = db.execute("SELECT day FROM operational_daily_budget WHERE owner=?", (owner,)).fetchone()
    if row is None:
        raise ValueError("no matching unused daily reservation")
    return datetime.fromisoformat(row[0]).date()


def start_day(path, day, owner):
    """A restored reservation can only start once in this working database."""
    with closing(sqlite3.connect(path)) as db, db:
        result = db.execute("""UPDATE operational_daily_budget SET started=1
                               WHERE day=? AND owner=? AND started=0""", (day.isoformat(), owner))
        if not result.rowcount:
            raise ValueError("no matching unused daily reservation")
        return db.execute("SELECT spent FROM operational_daily_budget WHERE day=?", (day.isoformat(),)).fetchone()[0]


def attempts_used(path, day):
    with closing(sqlite3.connect(path)) as db:
        return (db.execute("SELECT attempts FROM operational_daily_budget WHERE day=?", (day.isoformat(),)).fetchone()[0]
                + benchmark_attempts(db, day))


def settle_day(path, day, owner, prior, spend, ended, attempts=0, *, hold=False, rotation_progress=None, request_status="not_reached"):
    """Release unused capacity only after all issued calls are priced."""
    with closing(sqlite3.connect(path)) as db, db:
        result = db.execute("""UPDATE operational_daily_budget SET spent=?, attempts=attempts+?, owner=?, started=?,
                               candidates=CASE WHEN ? THEN candidates ELSE NULL END
                               WHERE day=? AND owner=? AND started=1""", (prior + spend, attempts, owner if hold else None, int(hold), int(hold), day.isoformat(), owner))
        if not result.rowcount:
            raise ValueError("daily reservation changed before settlement")
        if rotation_progress is not None and not hold:
            from paper_scout.interest_queue import settle
            settle(db,owner,rotation_progress,request_status)
        providers = db.execute("PRAGMA table_info(operational_provider_days)").fetchone()
        if providers:
            db.execute("""UPDATE operational_provider_days SET scout_router=scout_router+?
                          WHERE day=?""", (spend if not hold else None, day.isoformat()))
        if ended != day:
            # The receipt is per run. Conservatively count all its calls on
            # both days when the last assessment straddles the reset.
            if (providers
                    and db.execute("SELECT 1 FROM operational_provider_days WHERE day=?",
                                   (day.isoformat(),)).fetchone()
                    and not db.execute("SELECT 1 FROM operational_daily_budget WHERE day=?",
                                       (ended.isoformat(),)).fetchone()):
                # This carry is already priced in operational_provider_calls.
                db.execute("INSERT OR IGNORE INTO operational_provider_days VALUES(?,0)", (ended.isoformat(),))
            if providers:
                db.execute("UPDATE operational_provider_days SET scout_router=scout_router+? WHERE day=?",
                           (spend if not hold else None, ended.isoformat()))
            _ensure_day(db, ended)
            db.execute("""UPDATE operational_daily_budget SET spent=spent+?, attempts=attempts+? WHERE day=?""",
                       (spend, attempts, ended.isoformat()))


def provider_daily_budget():
    """Read UTC usage and any additional provider-imposed headroom."""
    key = next(os.environ[name] for name in ("OPENROUTER_API_KEY", "PAPER_SCOUT_LLM_API_KEY")
               if os.environ.get(name, "").strip())
    request = Request("https://openrouter.ai/api/v1/key", headers={"Authorization": "Bearer " + key})
    with urlopen(request, timeout=15) as response:
        data = json.load(response)["data"]

    def amount(value):
        return type(value) in (float, int) and math.isfinite(value) and value >= 0

    usage = data["usage_daily"]
    if not amount(usage):
        raise ValueError("invalid daily cost returned by OpenRouter")
    limits = []
    if data.get("limit") is not None:
        limits.append((data["limit"], data["limit_remaining"]))
    for cap in data.get("budgets") or ():
        limits.append((cap["limit_usd"], cap["remaining_usd"]))
    if any(not amount(limit) or not amount(remaining) or remaining > limit for limit, remaining in limits):
        raise ValueError("invalid remaining allowance returned by OpenRouter")
    return usage, min((remaining for _, remaining in limits), default=None)


def tight_route_available(model, prices, excluded=()):
    """Negative preflight for a constrained offer. The provider still enforces the caps."""
    try:
        with urlopen(f"https://openrouter.ai/api/v1/models/{model}/endpoints", timeout=10) as response:
            endpoints = json.load(response)["data"]["endpoints"]
        if not isinstance(endpoints, list):
            return None
        for endpoint in endpoints:
            if not isinstance(endpoint, dict):
                return None
            # A base slug in provider.ignore covers its regional variants, too.
            slug = endpoint.get("tag") or endpoint.get("provider_name") or ""
            if str(slug).lower().partition("/")[0] in excluded:
                continue
            pricing = endpoint["pricing"]
            # The catalogue uses dollars/token, routing uses dollars/million.
            if all(0 <= float(pricing[k]) <= prices[k] / 1_000_000 for k in ("prompt", "completion")):
                return True
        return False
    except (OSError, KeyError, TypeError, ValueError):
        return None


def plan_workflow_batch():
    from paper_scout.config import ACTIVE_TRACKS, TRACK_SITES, load_config
    from paper_scout.operational_run import ResearchScreenUnavailable, select_operational_candidates

    configs = {t: load_config(track_id=t) for t in TRACK_SITES}
    day = utc_day()
    scope = os.getenv("PAPER_SCOUT_ASSESSMENT_IDS", "automatic")
    selection_at = datetime.now(UTC)
    pool = [] if os.getenv("NORMAL_DAILY") == "true" and scope == "automatic" else None
    maximum = min(MAX_PAPERS_PER_DAY, max(0, int(os.getenv("MAX_ATTEMPTS", str(MAX_PAPERS_PER_DAY)))))
    try:
        selected, _ = select_operational_candidates(
            {t:configs[t] for t in ACTIVE_TRACKS}, day.isoformat(),
            now=selection_at,
            assessment_sources={t:c.sqlite_path for t,c in configs.items()},
            reviewed_ids=None if scope == "automatic" else frozenset(scope.split()), screen_automatic=True,
            walk_limit=maximum * 2, comparison_pool=pool)
    except ResearchScreenUnavailable:
        return {"day": day.isoformat(), "aliases": [], "reason": "research_screen_unavailable"}
    if pool is not None and selection_at.date() == day:
        try:
            from paper_scout.private_shadow import observe
            observe(configs["agent_memory"].sqlite_path, selection_at, pool, selected, maximum)
        except Exception:
            print("::warning::Private queue comparison unavailable.", file=sys.stderr)
        try:
            from paper_scout.interest_queue import freeze
            rotation = freeze(configs["agent_memory"].sqlite_path,selection_at,pool,maximum*2)
            if rotation:
                return dict(day=str(day),selection_at=selection_at.isoformat(),
                            aliases=rotation["aliases"],rotation=rotation)
        except Exception:
            print("::warning::Using the current daily order.", file=sys.stderr)
    return {"day": day.isoformat(), "selection_at": selection_at.isoformat(),
            "aliases": sorted({alias for c in selected for alias in c.identities})}


if __name__ == "__main__":
    import argparse
    from paper_scout.config import load_config
    parser = argparse.ArgumentParser()
    command = parser.add_mutually_exclusive_group(required=True)
    command.add_argument("--plan", type=Path)
    command.add_argument("--claim", type=Path)
    args = parser.parse_args()
    if args.plan:
        args.plan.write_text(json.dumps(plan_workflow_batch()))
    else:
        plan = json.loads(args.claim.read_text())
        day = utc_day()
        owner, reasons = None, []
        if plan["day"] != day.isoformat():
            reasons.append("plan_day_expired")
        elif not plan["aliases"]:
            reasons.append(plan.get("reason", "no_eligible_batch"))
        else:
            owner = reserve_day(load_config(track_id="agent_memory").sqlite_path, day, plan["aliases"], reasons=reasons,
                                rotation=plan.get("rotation"))
        if reasons:
            # stdout is reserved for the owner. Never include it or candidate IDs in reports.
            args.claim.with_name("assessment-skip.json").write_text(json.dumps({"reason": reasons[0]}))
            print(f"::warning::Scientific assessment skipped ({reasons[0]})", file=sys.stderr)
        print(owner or "")
