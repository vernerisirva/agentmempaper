"""One-day recovery evidence. Read-only, no reservation, provider or report writes."""
from contextlib import closing
from datetime import date
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
import hashlib
import json
from pathlib import Path
import sqlite3

from paper_scout import daily_budget, provider_budget, trial_hold
from paper_scout.provider_budget import USD
from paper_scout.runtime_snapshot import STATE_PATHS

DAY = date(2027, 1, 1)
TODAY = str(DAY)
LIMITS = {"google": 10 * USD, "openai": 0, "openrouter": 3 * USD}


def require(ok):
    if not ok:
        raise ValueError("unverified recovery evidence")


def nano(value, rounding=ROUND_CEILING):
    require(type(value) in (float, int) and 0 <= value < 10**9)
    return int((Decimal(str(value)) * USD).to_integral_value(rounding=rounding))


def readonly(path):
    db = sqlite3.connect(Path(path).resolve(strict=True).as_uri() + "?mode=ro", uri=True)
    db.execute("PRAGMA query_only=ON")
    db.execute("BEGIN")
    return closing(db)


def money(db, *, settled=False):
    """Use production's inclusive carry, charge and slot functions. Fail closed on ambiguity."""
    require({k: provider_budget.allowance(k) for k in provider_budget.LIMIT} == LIMITS
            and daily_budget.MAX_PAPERS_PER_DAY == 300
            and daily_budget.DEFAULT_OPENROUTER_RUN_CEILING_USD == 3
            and provider_budget.prices("google", provider_budget.FLASH, DAY) == (1500, 7500))
    require(not db.execute("""SELECT 1 FROM operational_daily_budget WHERE day > ?
        OR (day >= '2026-12-31' AND (owner IS NOT NULL OR started IS NOT 0 OR candidates IS NOT NULL
            OR typeof(attempts) != 'integer' OR attempts NOT BETWEEN 0 AND 300 OR spent IS NULL OR spent<0))""",
                           (TODAY,)).fetchone())
    require(db.execute("SELECT 1 FROM operational_daily_budget WHERE day='2026-12-31'").fetchone())
    require(not db.execute("SELECT 1 FROM normal_daily_runs WHERE day>=?", (TODAY,)).fetchone())
    require(not db.execute("SELECT 1 FROM interest_runs_v1 WHERE closed IS NULL OR day>?", (TODAY,)).fetchone())
    require(not db.execute("SELECT 1 FROM gate_trial_runs_v1 WHERE closed IS NULL OR day>?", (TODAY,)).fetchone())
    # The existing gate cannot open before a production attempt. Any new gate
    # record while this run owns the writer lock is inconsistent with that rule.
    require(not db.execute("""SELECT 1 FROM gate_trial_calls_v1 c WHERE day>=? OR NOT EXISTS
        (SELECT 1 FROM gate_trial_runs_v1 r WHERE r.owner=c.owner AND r.day=c.day)""", (TODAY,)).fetchone())
    require(not db.execute("SELECT 1 FROM gate_trial_runs_v1 WHERE day=?", (TODAY,)).fetchone())
    # No release, expiry, or assumption that a pending bill is zero. Reserved
    # charges at their full bound remain included. A straddling bill counts twice.
    require(not db.execute("""SELECT 1 FROM operational_provider_calls WHERE
        basis='disputed' OR day>? OR day IS NULL OR date(day) IS NOT day OR ended IS NULL
        OR date(ended) IS NOT ended OR ended<day OR typeof(debit)!='integer'
        OR typeof(maximum)!='integer' OR debit NOT BETWEEN 0 AND maximum
        OR (ended>=? AND (provider!='google' OR benchmark NOT IN (0,1,2)
             OR basis NOT IN ('estimated','reserved','unsent','verified_carry')
             OR (basis='estimated' AND debit=0) OR (basis='reserved' AND debit!=maximum) OR (basis='unsent' AND debit!=0)))""",
                           (TODAY, TODAY)).fetchone())
    if not settled:
        require(not db.execute("""SELECT 1 FROM operational_provider_calls
            WHERE benchmark=0 AND ended>=? AND (basis!='unsent' OR debit!=0)""", (TODAY,)).fetchone())
    used = provider_budget._totals(db, DAY)
    require(set(used) <= {"google"} and 0 <= used.get("google", 0) <= LIMITS["google"])
    # The first day's budget row can legitimately be absent until reserve_day.
    # An interrupted development call would seed that row with carry. Never ignore it.
    development = 0
    if db.execute("PRAGMA table_info(router_development_v1)").fetchone():
        require(not db.execute("""SELECT 1 FROM router_development_v1 WHERE debit IS NULL
            OR day>? OR typeof(debit)!='integer' OR debit NOT BETWEEN 0 AND maximum""", (TODAY,)).fetchone())
        development, = db.execute("SELECT COALESCE(SUM(debit),0) FROM router_development_v1 WHERE day=?",
                                  (TODAY,)).fetchone()
    row = db.execute("SELECT attempts,spent FROM operational_daily_budget WHERE day=?", (TODAY,)).fetchone()
    attempts, router = row or (0, 0)
    scout = db.execute("SELECT scout_router FROM operational_provider_days WHERE day=?", (TODAY,)).fetchone()
    own = nano(scout[0]) if scout else 0
    require((attempts > 0 and scout is not None) if settled else (attempts == own == 0))
    slots = daily_budget.benchmark_attempts(db, DAY)
    require(0 <= slots <= 300 - attempts and development >= 0)
    # The shared counter already contains these charges. Compare, do not add twice.
    require(own + development <= nano(router) + 1 and nano(router) <= LIMITS["openrouter"])
    return dict(attempts=attempts, slots=slots, google=used.get("google", 0),
                shared=nano(router), scout=own)


def room(balance, observed, available, hold):
    """Project the same tighter key cap used by the live scientific walk."""
    reported = nano(observed)
    cap = LIMITS["openrouter"]
    if available is not None:
        cap = min(cap, nano(observed, ROUND_FLOOR) + nano(available, ROUND_FLOOR))
    router = cap - max(reported, balance["shared"]) - nano(hold)
    google = min(LIMITS["google"], 13 * USD - LIMITS["openrouter"]) - balance["google"]
    left = 300 - balance["attempts"] - balance["slots"]
    require(hold in (0, 0.50) and router >= nano(daily_budget.ESTIMATED_OPENROUTER_USD_PER_PAPER)
            # Require enough for a full primary even at the 600k wire limit.
            and google >= (600_000 + 4096) * 1500 + 4096 * 7500 and left > 0)
    return google, router, left


def check_list(db):
    """Match both already-published runs, and account for the separate history owner."""
    rows = db.execute("""SELECT count(*),sum(p.debit) FROM interest_reports_v1 r
        JOIN interest_calls_v1 i USING(owner,day)
        JOIN operational_provider_calls p USING(reference,owner,day)
        WHERE r.day=? AND p.benchmark=2 AND p.provider='google' GROUP BY r.owner ORDER BY count(*)""",
                      (TODAY,)).fetchall()
    # Exact per-step totals in reports/paper_scout/interest-2027-01-01.json.
    require(rows == [(15, 530787000), (33, 828280500)])
    require(db.execute("SELECT 1 FROM interest_history_v1 WHERE day=?", (TODAY,)).fetchone())
    require(not db.execute("""SELECT 1 FROM interest_calls_v1 i LEFT JOIN
        operational_provider_calls p USING(reference,owner,day)
        LEFT JOIN interest_runs_v1 r USING(owner,day)
        WHERE i.day=? AND (p.benchmark IS NOT 2 OR r.closed IS NULL)""", (TODAY,)).fetchone())


def history(paths, *, settled=False):
    """Fingerprint prior receipts locally. No receipt or fingerprint leaves this runner."""
    previous = hashlib.sha256()
    added = 0
    for path in paths:
        with readonly(path) as db:
            require(not db.execute("""SELECT 1 FROM paper_quality_assessments
                WHERE date(assessed_at) IS NULL OR date(assessed_at)>?""", (TODAY,)).fetchone())
            count, = db.execute("SELECT COUNT(*) FROM paper_quality_assessments WHERE date(assessed_at)=?",
                                (TODAY,)).fetchone()
            added += count
            previous.update(b"track\n")
            for row in db.execute("""SELECT id,canonical_id,assessed_at,payload_json FROM paper_quality_assessments
                    WHERE date(assessed_at)<? ORDER BY id""", (TODAY,)):
                previous.update(json.dumps(row, separators=(",", ":")).encode())
    require(added > 0 if settled else added == 0)
    return previous.hexdigest()


def inspect(root, *, settled=False, plan=None):
    paths = [root / name for name in STATE_PATHS]
    with readonly(paths[0]) as db:
        balance = money(db, settled=settled)
        # December 13's missing-receipt protection is independent of ordinary claims.
        require(db.execute("""SELECT 1 FROM operational_receipt_gaps
            WHERE run_id='49053480136' AND day='2026-12-13' AND canonical_id='arxiv:2611.39546'
              AND EXISTS(SELECT 1 FROM json_each(aliases) WHERE value='canonical:' || canonical_id)""").fetchone())
    gaps = daily_budget.missing_receipt_aliases(paths[0])
    require(gaps and all(type(key) is str and key for key in gaps))
    if plan is not None:
        aliases = plan["aliases"]
        require(plan["day"] == TODAY and aliases and aliases == sorted(set(aliases))
                and all(isinstance(a, str) and a for a in aliases) and gaps.isdisjoint(aliases))
    return balance, history(paths, settled=settled), trial_hold.usd(paths[0], DAY)


def verify_counts(root, metrics, attempts):
    """Match the actual call-bearing receipts. A free acquisition failure is not an attempt."""
    from paper_scout.cli import _role_usage
    from paper_scout.quality_models import QualityAssessment

    paid, completed = set(), set()
    promoted = 0
    for name in STATE_PATHS:
        with readonly(root / name) as db:
            for key, raw in db.execute("""SELECT canonical_id,payload_json FROM paper_quality_assessments
                    WHERE date(assessed_at)=? AND assessor_type!='manual_override'""", (TODAY,)):
                row = QualityAssessment.from_dict(json.loads(raw))
                usage = _role_usage(row)
                if usage["gemini_calls"] + usage["openrouter_calls"]:
                    require((name, key) not in paid and row.canonical_id == key)
                    paid.add((name, key))
                    if row.execution["outcome"] == "success":
                        completed.add((name, key))
                        promoted += int(row.quality_status == "pass")
    record = metrics["assessment"]
    require(metrics["budget"]["reservation_day_utc"] == TODAY
            and len(paid) == record["papers_attempted"] == attempts
            and len(completed) == record["papers_successfully_assessed"] > 0
            and promoted == record["promoted"])
