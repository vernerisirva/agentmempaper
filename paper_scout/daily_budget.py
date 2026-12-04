"""UTC spending reservations stored in the existing private root database."""
from contextlib import closing
from datetime import UTC, datetime, timedelta
import json
import math
import os
import sqlite3
from urllib.request import Request, urlopen
from uuid import uuid4

from paper_scout.operational_preflight import DEFAULT_OPENROUTER_RUN_CEILING_USD, ESTIMATED_OPENROUTER_USD_PER_PAPER


def utc_day():
    return datetime.now(UTC).date()


def reserve_day(path, day):
    """Claim the day's remaining allowance before any provider request is made."""
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS operational_daily_budget (
                   day TEXT PRIMARY KEY, spent REAL NOT NULL DEFAULT 0,
                   owner TEXT, started INTEGER NOT NULL DEFAULT 0)""")
        db.execute("INSERT OR IGNORE INTO operational_daily_budget(day) VALUES(?)", (day.isoformat(),))
        # An interrupted assessment might have crossed midnight. Hold its
        # remaining allowance through the following day as well.
        prior = (day - timedelta(days=1)).isoformat()
        if db.execute("""SELECT 1 FROM operational_daily_budget
                         WHERE day >= ? AND owner IS NOT NULL""", (prior,)).fetchone():
            return None
        owner = uuid4().hex
        claimed = db.execute("""UPDATE operational_daily_budget SET owner=?, started=0
                                WHERE day=? AND spent <= ?""",
                             (owner, day.isoformat(), round(DEFAULT_OPENROUTER_RUN_CEILING_USD
                                                            - ESTIMATED_OPENROUTER_USD_PER_PAPER, 8)))
        return owner if claimed.rowcount else None


def start_day(path, day, owner):
    """A restored reservation can only start once in this working database."""
    with closing(sqlite3.connect(path)) as db, db:
        result = db.execute("""UPDATE operational_daily_budget SET started=1
                               WHERE day=? AND owner=? AND started=0""", (day.isoformat(), owner))
        if not result.rowcount:
            raise ValueError("no matching unused daily reservation")
        return db.execute("SELECT spent FROM operational_daily_budget WHERE day=?", (day.isoformat(),)).fetchone()[0]


def settle_day(path, day, owner, prior, spend, ended):
    """Release unused capacity only after all issued calls are priced."""
    with closing(sqlite3.connect(path)) as db, db:
        result = db.execute("""UPDATE operational_daily_budget SET spent=?, owner=NULL, started=0
                               WHERE day=? AND owner=? AND started=1""", (prior + spend, day.isoformat(), owner))
        if not result.rowcount:
            raise ValueError("daily reservation changed before settlement")
        if ended != day:
            # The receipt is per run. Conservatively count all its calls on
            # both days when the last assessment straddles the reset.
            db.execute("""INSERT INTO operational_daily_budget(day, spent) VALUES(?, ?)
                          ON CONFLICT(day) DO UPDATE SET spent=spent+excluded.spent""", (ended.isoformat(), spend))


class ProviderBudgetUnavailable(ValueError):
    """The provider does not confirm a sufficient spending safeguard."""


def provider_daily_budget():
    """Read the key's UTC usage and its tightest applicable remaining allowance."""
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
    # OpenRouter enforces all applicable caps. A smaller weekly, monthly or
    # lifetime allowance also bounds today's spend. Resets occur at midnight UTC.
    limits = [(data.get("limit"), data.get("limit_remaining"), data.get("limit_reset"))]
    for cap in data.get("budgets") or ():
        limits.append((cap["limit_usd"], cap["remaining_usd"], cap["reset_interval"]))
    available = [remaining for limit, remaining, reset in limits
                 if amount(limit) and limit <= DEFAULT_OPENROUTER_RUN_CEILING_USD
                 and amount(remaining) and remaining <= limit and reset in {None, "daily", "weekly", "monthly"}]
    if not available:
        raise ProviderBudgetUnavailable("OpenRouter did not confirm a spending limit of $0.30 or less")
    return usage, min(available)


if __name__ == "__main__":
    from paper_scout.config import load_config
    print(reserve_day(load_config(track_id="agent_memory").sqlite_path, utc_day()) or "")
