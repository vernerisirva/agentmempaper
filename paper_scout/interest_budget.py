"""The interest feed's own share of the daily Google allowance.

The owner approved this lane on 23 December 2026 inside unchanged hard limits: $10
Google, $3 OpenRouter, $0 OpenAI and $13 combined per UTC day. The lane cannot raise
any of them. It writes to the same private ledger as every other Google request, so a
scientific run always sees what the feed has used, and the feed sees what science used.

One hold per run is taken before the private state is saved and before the first
request. The hold and every request are recorded as already spent, with the last day on
which they could be billed. Each request moves its maximum cost out of the hold and
returns what it did not use. An interrupted run therefore counts as spending its whole
hold, on the day it could have been billed and on no later day, even if no later feed
run ever tidies up.

The hold is separate from the scientific reservation in ``operational_daily_budget``.
An unsettled scientific run cannot stop the feed, and an interrupted feed cannot stop
science. Both still count against the same provider limit. The one exception is a bill
that cannot be trusted. As for scientific requests, it closes Google for everyone until
a person reconciles it.
"""
from contextlib import closing
from datetime import UTC, date, datetime, timedelta
import math
from pathlib import Path
import sqlite3
from uuid import uuid4

from paper_scout import daily_budget, provider_budget, provider_suspension
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.provider_budget import LIMIT, USD

#: Marks this lane in ``operational_provider_calls.benchmark``. Science is 0 and
#: experiments are 1. A third value keeps the feed out of the experiment slots, and out
#: of the scientific spending that would otherwise release the reserve below.
LANE = 2
PROVIDER = "google"
MODEL = "gemini-3.8-flash"
#: Shares of the $10 Google limit. The rest is unassigned.
FEED = 5 * USD // 2
SCIENCE = 9 * USD // 2
RECOVERY = USD // 2
#: On 25 December 2026 the owner approved a larger share for these UTC days only, first to last,
#: so that the historical scores can be finished before Google's price doubles. Every other day
#: has FEED again. No limit and no reserve changes.
RAISED, RAISED_DAYS = 4 * USD, (date(2026, 12, 26), date(2026, 12, 30))
#: Google's name for its half-price tier. It answers when it has spare capacity, or refuses.
FLEX = "flex"
#: Below this a run could not even score one day's papers.
MINIMUM = USD // 4
#: A run has a shorter job timeout and starts no request after this.
LIFETIME = timedelta(hours=1)
#: Longer than one request can take, so a late answer still falls on a charged day.
GRACE = timedelta(minutes=10)


def now():
    return datetime.now(UTC)


def share(day):
    """What this lane may commit on one UTC day."""
    return RAISED if RAISED_DAYS[0] <= day <= RAISED_DAYS[1] else FEED


def _tables(db):
    db.execute("""CREATE TABLE IF NOT EXISTS operational_provider_calls(
        reference TEXT PRIMARY KEY NOT NULL, owner TEXT NOT NULL, day TEXT NOT NULL,
        provider TEXT NOT NULL, model TEXT NOT NULL, maximum INTEGER NOT NULL,
        output_limit INTEGER NOT NULL, benchmark INTEGER NOT NULL,
        ended TEXT, debit INTEGER, basis TEXT NOT NULL,
        CHECK(maximum>=0 AND (debit IS NULL OR debit BETWEEN 0 AND maximum)))""")
    db.execute("""CREATE TABLE IF NOT EXISTS interest_runs_v1(
        owner TEXT PRIMARY KEY NOT NULL, day TEXT NOT NULL, opened TEXT NOT NULL,
        expires TEXT NOT NULL, closed TEXT, outcome TEXT)""")


def _hold(owner):
    return "interest-hold-" + owner


def _last_day(expires):
    return (expires + GRACE).date().isoformat()


def _expire(db, moment):
    """End every interrupted run. Its hold and its unpriced requests stay charged in full."""
    for owner, expires in db.execute("SELECT owner,expires FROM interest_runs_v1 WHERE closed IS NULL").fetchall():
        if datetime.fromisoformat(expires) > moment:
            return False
        db.execute("""UPDATE operational_provider_calls SET basis='reserved'
                      WHERE owner=? AND benchmark=? AND basis='pending'""", (owner, LANE))
        db.execute("UPDATE interest_runs_v1 SET closed=?,outcome='interrupted' WHERE owner=?",
                   (moment.isoformat(), owner))
    return True


def headroom(db, day):
    """Nanodollars this lane may still commit today, whichever limit is the closest."""
    used = provider_budget._totals(db, day)
    lane, = db.execute("""SELECT COALESCE(SUM(COALESCE(debit,maximum)),0) FROM operational_provider_calls
                          WHERE benchmark=? AND ? BETWEEN day AND ended""", (LANE, str(day))).fetchone()
    science, = db.execute("""SELECT COALESCE(SUM(COALESCE(debit,maximum)),0) FROM operational_provider_calls
                             WHERE benchmark=0 AND provider=? AND day=?""", (PROVIDER, str(day))).fetchone()
    google = used.get(PROVIDER, 0)
    # A provider's allowance is zero while the owner suspends it, which makes the
    # combined limit $13. OpenRouter's $3 always belongs to the scientific walk, and
    # the shared key can have used more than that.
    row = db.execute("SELECT spent FROM operational_daily_budget WHERE day=?", (str(day),)).fetchone()
    router = max(LIMIT["openrouter"], math.ceil((row[0] if row else 0) * USD))
    combined = sum(map(provider_budget.allowance, LIMIT)) - router - sum(used.values())
    return max(0, min(share(day) - lane, combined,
                      provider_budget.allowance(PROVIDER) - google - max(0, SCIENCE - science) - RECOVERY))


def open_run(path, *, reasons=None, leave=0):
    """Take one hold for this run, or return nothing and say why. ``leave`` stays free for a later run."""
    def refuse(reason):
        if reasons is not None:
            reasons.append(reason)
    moment = now()
    day = moment.date()
    provider_budget.prices(PROVIDER, MODEL, day)  # Refuses a stale price table before anything is held.
    if provider_suspension.suspended(PROVIDER):
        return refuse("google_suspended")
    if not Path(path).is_file():
        return refuse("private_ledger_missing")
    with closing(sqlite3.connect(path, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        if not db.execute("PRAGMA table_info(operational_daily_budget)").fetchone():
            return refuse("private_ledger_missing")  # A fresh or wrong database would hide today's spending.
        _tables(db)
        if not _expire(db, moment):
            return refuse("interest_run_active")
        if db.execute("SELECT 1 FROM operational_provider_calls WHERE provider=? AND basis='disputed'", (PROVIDER,)).fetchone():
            return refuse("google_bill_disputed")
        expires = moment + LIFETIME
        # A hold that could cross midnight counts on both days, so it has to fit into both.
        hold = min(headroom(db, d) for d in {day, date.fromisoformat(_last_day(expires))}) - leave
        if hold < MINIMUM:
            return refuse("interest_share_unavailable")
        owner = uuid4().hex
        db.execute("INSERT INTO interest_runs_v1 VALUES(?,?,?,?,NULL,NULL)",
                   (owner, str(day), moment.isoformat(), expires.isoformat()))
        db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,?,?,?,0,?,?,?,'reserved')",
                   (_hold(owner), owner, str(day), PROVIDER, MODEL, hold, LANE, _last_day(expires), hold))
        return owner


class InterestLedger:
    """Moves money between one run's hold and its requests. It can never add to the hold."""

    def __init__(self, path, owner):
        self.path, self.owner = path, owner
        with self._write() as db:
            self.day, self.expires = self._run(db)

    def _write(self):
        db = sqlite3.connect(self.path, timeout=30)
        db.execute("BEGIN IMMEDIATE")
        return _Transaction(db)

    def _run(self, db):
        row = db.execute("SELECT day,expires FROM interest_runs_v1 WHERE owner=? AND closed IS NULL",
                         (self.owner,)).fetchone()
        if row is None:
            raise ValueError("no open interest run")
        return date.fromisoformat(row[0]), datetime.fromisoformat(row[1])

    def remaining(self):
        with self._write() as db:
            return self._left(db)

    def _left(self, db):
        row = db.execute("SELECT debit FROM operational_provider_calls WHERE reference=? AND basis='reserved'",
                         (_hold(self.owner),)).fetchone()
        return row[0] if row else 0

    def _move(self, db, amount):
        db.execute("UPDATE operational_provider_calls SET maximum=maximum+?,debit=debit+? WHERE reference=?",
                   (amount, amount, _hold(self.owner)))

    def reserve(self, reference, payload, *, keep=0):
        """Commit one request's maximum cost. ``keep`` leaves money for later steps."""
        if provider_suspension.suspended(PROVIDER):
            raise CostCeilingExceeded("google_suspended")
        if payload.get("model") != MODEL:
            raise CostCeilingExceeded("unexpected_model")
        if payload.get("service_tier", FLEX) != FLEX:
            raise CostCeilingExceeded("unexpected_tier")
        # The full price is held for every tier, because the answer decides which one was billed.
        maximum, output = provider_budget.bound(
            PROVIDER, {k: v for k, v in payload.items() if k != "service_tier"}, self.day)
        with self._write() as db:
            self._run(db)
            if now() >= self.expires or daily_budget.utc_day() != self.day:
                raise CostCeilingExceeded("interest_run_expired")
            if db.execute("SELECT 1 FROM operational_provider_calls WHERE provider=? AND basis='disputed'",
                          (PROVIDER,)).fetchone():
                raise CostCeilingExceeded("google_disputed")
            if self._left(db) - keep < maximum:
                raise CostCeilingExceeded("interest_share_exhausted")
            self._move(db, -maximum)
            db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,?,?,?,?,?,?,?,'pending')",
                       (reference, self.owner, str(self.day), PROVIDER, MODEL, maximum, output, LANE,
                        _last_day(self.expires), maximum))
        return maximum

    def settle(self, reference, usage, *, unsent=False, wrong_model=False, tier=None):
        """Price one request. An unknown cost stays at its maximum.

        ``tier`` is what the answer itself reports. Only an answer that says it was served
        at the half price is charged half. Silence means the full price."""
        with self._write() as db:
            late = db.execute("SELECT closed FROM interest_runs_v1 WHERE owner=?", (self.owner,)).fetchone()[0]
            row = db.execute("""SELECT output_limit,maximum FROM operational_provider_calls
                WHERE reference=? AND owner=? AND benchmark=? AND basis=?""",
                             (reference, self.owner, LANE, "reserved" if late else "pending")).fetchone()
            if row is None or reference == _hold(self.owner):
                raise ValueError("unknown or settled commitment")
            output, maximum = row
            try:
                if wrong_model:
                    raise CostCeilingExceeded("unexpected_billing_model")
                debit, basis = (0, "unsent") if unsent else provider_budget.charge(
                    PROVIDER, MODEL, self.day, usage, output, maximum)
                if tier == FLEX and basis == "estimated":
                    debit = -(-debit // 2)
            except CostCeilingExceeded:
                # The same rule as the scientific ledger. If a bill cannot be trusted,
                # the provider stays closed until someone reconciles it.
                db.execute("UPDATE operational_provider_calls SET basis='disputed' WHERE reference=?", (reference,))
                db.commit()
                raise
            if late:  # The run was already closed. Its request stays charged in full.
                return maximum
            db.execute("UPDATE operational_provider_calls SET debit=?,ended=?,basis=? WHERE reference=?",
                       (debit, str(daily_budget.utc_day()), basis, reference))
            self._move(db, maximum - debit)
            return debit

    def close(self, outcome="complete"):
        """Release what was not used. Any request without a price keeps its maximum."""
        with self._write() as db:
            self._run(db)
            today = str(daily_budget.utc_day())
            db.execute("""UPDATE operational_provider_calls SET basis='reserved'
                WHERE owner=? AND benchmark=? AND basis='pending'""", (self.owner, LANE))
            db.execute("UPDATE operational_provider_calls SET debit=0,ended=?,basis='unsent' WHERE reference=?",
                       (today, _hold(self.owner)))
            db.execute("UPDATE interest_runs_v1 SET closed=?,outcome=? WHERE owner=?",
                       (now().isoformat(), outcome, self.owner))
            return self.spent(db)

    def spent(self, db):
        return db.execute("""SELECT COALESCE(SUM(COALESCE(debit,maximum)),0) FROM operational_provider_calls
            WHERE owner=? AND reference!=?""", (self.owner, _hold(self.owner))).fetchone()[0]


class _Transaction:
    """Commit on success, roll back on any error, and always close the connection."""

    def __init__(self, db):
        self.db = db

    def __enter__(self):
        return self.db

    def __exit__(self, kind, *_):
        try:
            if kind is None:
                self.db.commit()
            else:
                self.db.rollback()
        finally:
            self.db.close()
