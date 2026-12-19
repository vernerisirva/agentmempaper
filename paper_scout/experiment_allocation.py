"""Keep experimental calls inside the residual allocation, including asynchronous jobs."""
import os
import re

from paper_scout import daily_budget
from paper_scout.operational_preflight import CostCeilingExceeded, MAX_PAPERS_PER_DAY
from paper_scout.provider_budget import LIMIT, USD


def check_note(db, day, attempts, projection, settings):
    """Recheck the planned headroom under the reservation transaction."""
    if (max(attempts, settings["science_slots"]) + settings["recovery_slots"]
            + daily_budget.benchmark_attempts(db, day) >= MAX_PAPERS_PER_DAY):
        raise CostCeilingExceeded("reserved_production_slots")
    consumed, = db.execute("""SELECT COALESCE(SUM(debit),0) FROM operational_provider_calls
        WHERE day=? AND provider='google' AND benchmark=0 AND basis IN ('estimated','verified_carry')""",
                           (str(day),)).fetchone()
    if projection + settings["recovery_google"] + max(0, settings["science_google"]-consumed) > LIMIT["google"]:
        raise CostCeilingExceeded("reserved_production_funds")


def check(db, day, attempts, provider, projection):
    """Called under the direct ledger's write lock before every experimental reservation.

    Experiments get a configurable upper bound. They cannot spend the reserved
    slots or Google funds for ordinary work, even before the first daily walk.
    The hard provider and combined limits are enforced separately by the ledger.
    """
    from paper_scout.recurring import allocation
    cap = os.environ.get("PAPER_SCOUT_EXPERIMENT_SLOTS") or "64"
    if not re.fullmatch(r"[0-9]{1,3}", cap):
        raise CostCeilingExceeded("invalid_experiment_allocation")
    settings = allocation()
    # Dedicated notes share the ledger's benchmark bit. Keep them out of the
    # experiment tally, but include them in the global shared-slot guard.
    experiments = daily_budget.benchmark_attempts(db, day)
    notes = 0
    if db.execute("PRAGMA table_info(discovery_notes_v1)").fetchone():
        notes, = db.execute("""SELECT count(*) FROM discovery_notes_v1 n
            JOIN operational_provider_calls c USING(reference)
            WHERE c.benchmark=1 AND (? BETWEEN c.day AND c.ended OR c.debit IS NULL)""", (str(day),)).fetchone()
    if (experiments - notes >= int(cap) or
            max(attempts, settings["science_slots"]) + settings["recovery_slots"]
            + max(notes, settings["limit"]) + experiments - notes >= MAX_PAPERS_PER_DAY):
        raise CostCeilingExceeded("reserved_production_slots")
    if provider == "google":
        consumed, = db.execute("""SELECT COALESCE(SUM(debit),0) FROM operational_provider_calls
             WHERE day=? AND provider='google' AND benchmark=0 AND basis IN ('estimated','verified_carry')""",
                               (str(day),)).fetchone()
        # Leave $1.25 for an initial run of eight notes until the notes land.
        spare = (LIMIT[provider] - max(0, settings["science_google"] - consumed)
                 - settings["recovery_google"] - (0 if notes >= settings["limit"] else 5*USD//4))
        if projection > spare:
            raise CostCeilingExceeded("reserved_production_funds")
