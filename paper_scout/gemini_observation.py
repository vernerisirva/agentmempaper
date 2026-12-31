"""Optional, private observation of ordinary Gemini calls. Never a source of funds.

No run or paper identifiers, provider text, prompts, arbitrary strings or response
IDs are collected. A gap (crash, lock, bad schema) is preferable to a paid retry.
The ledger remains the source of truth even if this entire table is missing.
"""
from contextlib import closing
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from functools import wraps
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import sqlite3
import time
from time import perf_counter
from types import MappingProxyType

ENABLED = True
RETENTION_DAYS = 42
CUTOFF_MARGIN = 2.0
SCAN_SECONDS = 0.100
WRITE_SECONDS = 0.750
MODEL = "gemini-3.8-flash"
LANES = {"science", "score", "historical", "recovered", "compare", "wildcard",
         "write", "check", "reviewed_write", "reviewed_check"}
TABLE = "gemini_observations_v1"
SCHEMA = """CREATE TABLE IF NOT EXISTS gemini_observations_v1 (
    ticket TEXT PRIMARY KEY NOT NULL, day TEXT NOT NULL, lane TEXT NOT NULL,
    reserved_us INTEGER NOT NULL, settled_us INTEGER NOT NULL,
    maximum INTEGER NOT NULL, debit INTEGER, basis TEXT NOT NULL,
    metadata TEXT NOT NULL) WITHOUT ROWID"""


def passive(function):
    @wraps(function)
    def attempt(*args, **kwargs):
        if ENABLED is True:
            try:
                return function(*args, **kwargs)
            except Exception:
                # The separate coverage check detects omissions. Never log exception
                # text or change an existing call, return value or exception.
                return None
    return attempt


def ticket(reference):
    # Both supported call paths contain a random UUID nonce. This is a private
    # linkage key, never a public identifier or a digest of a paper.
    return sha256(("gemini-observation-v1/" + reference).encode("ascii")).hexdigest()


def _connect(ledger, mode):
    path = Path(ledger.path).resolve(strict=True)
    return sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True, timeout=0)


def _number(value, maximum=10**11):
    if type(value) is not int or not 0 <= value <= maximum:
        raise ValueError("unusable observation")
    return value


def _tier(value):
    return value if value in ("standard", "default", "flex", "priority", "batch") else "unknown"


@dataclass(frozen=True)
class _Sample:
    reserved_us: int
    day: str
    lane: str
    maximum: int
    key: str
    fields: MappingProxyType
    # In-memory limits only. Neither deadline goes to the observation table.
    cutoff_us: int
    until: float | None

    def near_cutoff(self):
        stamp = time.time_ns() // 1000
        return (stamp < self.reserved_us or self.cutoff_us - stamp <= CUTOFF_MARGIN * 1e6
                or self.until is not None and self.until - time.monotonic() <= CUTOFF_MARGIN)


@passive
def begin(ledger, reference, lane, requested, items=1, keep=0, *, until=None):
    """Observe a just-committed hold before transport. No writing or lock wait."""
    from paper_scout import provider_budget as pb, interest_budget as ib
    deadline = perf_counter() + SCAN_SECONDS
    stamp = time.time_ns() // 1000
    if type(lane) is not str or lane not in LANES or not 1 <= _number(items, 24):
        return None
    scientific = lane == "science"
    pattern = r"[a-f0-9]{32}" if scientific else r"interest-v1-[a-f0-9]{32}-[12]-[a-f0-9]{64}"
    if not re.fullmatch(pattern, reference) or not re.fullmatch(r"[a-f0-9]{32}", ledger.owner):
        return None
    if not scientific and reference.split("-")[2] != ledger.owner:
        return None
    day = ledger.day
    if type(day) is not date or day != datetime.fromtimestamp(stamp / 1e6, UTC).date():
        return None
    # Skip observation only. The original authority still decides whether to
    # dispatch, and a dropped observation never triggers another request.
    latest = datetime.combine(day + timedelta(days=1), datetime.min.time(), UTC)
    if not scientific:
        latest = min(latest, ledger.expires)
    if (latest.timestamp() - stamp / 1e6 <= CUTOFF_MARGIN
            or until is not None and until - time.monotonic() <= CUTOFF_MARGIN):
        return None
    fields = dict(requested=_tier(requested), requested_model=MODEL, items=items, keep=_number(keep))
    with closing(_connect(ledger, "ro")) as db:
        db.set_progress_handler(lambda: perf_counter() >= deadline, 4096)
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("BEGIN")
        # A later reservation between commit and this read makes ordering ambiguous.
        row = db.execute("""SELECT maximum FROM operational_provider_calls
            WHERE reference=? AND owner=? AND provider='google' AND model=? AND day=?
            AND benchmark=? AND basis='pending'
            AND rowid=(SELECT MAX(rowid) FROM operational_provider_calls)
            AND NOT EXISTS (SELECT 1 FROM operational_provider_calls WHERE basis='disputed')""",
            (reference, ledger.owner, MODEL, str(day), 0 if scientific else ib.LANE)).fetchone()
        if not row:
            return None
        maximum = _number(row[0])
        if not maximum:
            return None
        # A single read of active commitments per UTC day. Do not add
        # indexes to, or obtain a write lock on, the accounting tables here.
        def totals(d):
            router = db.execute("SELECT spent FROM operational_daily_budget WHERE day=?", (str(d),)).fetchone()
            extra = max(0, math.ceil((router[0] if router else 0) * pb.USD) - pb.LIMIT["openrouter"])
            google, other, own, spent, lane_total = db.execute("""
                SELECT SUM(CASE WHEN provider='google' THEN cost ELSE 0 END),
                       SUM(CASE WHEN provider!='google' THEN cost ELSE 0 END),
                       SUM(CASE WHEN benchmark=:lane AND owner=:owner THEN cost ELSE 0 END),
                       SUM(CASE WHEN benchmark=0 AND provider='google' AND day=:d THEN cost ELSE 0 END),
                       SUM(CASE WHEN benchmark=:lane THEN cost ELSE 0 END)
                FROM (SELECT provider,day,benchmark,owner,COALESCE(debit,maximum) AS cost
                      FROM operational_provider_calls WHERE :d BETWEEN day AND ended OR debit IS NULL)
                """, {"d": str(d), "lane": ib.LANE, "owner": ledger.owner}).fetchone()
            return _number(google), _number(other + extra), _number(own), _number(spent), _number(lane_total)

        google, extra, hold, spent, lane_total = totals(day)
        if scientific:
            fields.update(prior=_number(google - maximum), extra=extra)
        else:
            # Moves between the interest run's hold and its calls do not change
            # the total. Count the whole hold exactly once. Preserve the actual
            # remaining balance, including simultaneous in-flight reservations.
            last = date.fromisoformat(ib._last_day(ledger.expires))
            fields.update(hold=hold, left=_number(ledger._left(db) + maximum),
                          run=ticket(ledger.owner), last=str(last))
            if fields["left"] > hold:
                return None
            def protected(total, other, own, science):
                return _number(total - own) + max(other, max(0, ib.SCIENCE - science) + ib.RECOVERY)

            required = protected(google, extra, hold, spent)
            if last > day:
                required = max(required, protected(*totals(last)[:4]))
            # Historical runs may protect a later list. Treat any spare
            # headroom as unavailable in the lower-ceiling projection.
            if lane in ("historical", "recovered"):
                fields["leave_bound"] = max(0, min(ib.share(day) - lane_total,
                                                  pb.allowance("google") - required - hold))
            fields.update(prior=_number(google - hold), protected=required, science_floor=ib.SCIENCE,
                          recovery=ib.RECOVERY, minimum=ib.MINIMUM)
    if perf_counter() >= deadline:
        return None
    sample = _Sample(stamp, str(day), lane, maximum, ticket(reference), MappingProxyType(fields),
                     int(latest.timestamp() * 1e6), until)
    return None if sample.near_cutoff() else sample


def _unique(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError("ambiguous JSON")
    return out


def _cost(x):
    if type(x) not in (int, Decimal) or not 0 <= x <= 100:
        return None
    if abs(Decimal(x).as_tuple().exponent) > 80:
        return None
    a, b = Decimal(x).as_integer_ratio()
    return -(-a * 1_000_000_000 // b)


def _model(value):
    if value is None:
        return None
    # An unexpected string might be attacker-supplied. Keep only a mismatch marker.
    if type(value) is str and re.fullmatch(r"gemini-3\.8-flash(?:-[0-9]{3})?", value):
        return value
    return "other"


def _counter(obj, key):
    value = obj.get(key) if type(obj) is dict else None
    return value if type(value) is int and 0 <= value <= 10_000_000 else None


def _invalid(_):
    raise ValueError("nonfinite")


def extract(raw):
    """Compatibility response fields only. An echoed model does not prove a revision."""
    try:
        if type(raw) not in (bytes, str) or len(raw) > 2**20:
            raise ValueError("no bounded reply")
        reply = json.loads(raw, object_pairs_hook=_unique, parse_float=Decimal, parse_constant=_invalid)
        if type(reply) is list and len(reply) == 1:
            reply = reply[0]
        if type(reply) is not dict:
            raise ValueError("invalid envelope")
        state = "parsed"
    except (ValueError, ArithmeticError, RecursionError):
        reply, state = {}, "absent" if raw is None else "invalid"
    u = reply.get("usage")
    u = u if type(u) is dict else {}
    p = _counter(u, "prompt_tokens")
    o = _counter(u, "completion_tokens")
    n = _counter(u, "total_tokens")
    t = _counter(u.get("completion_tokens_details"), "reasoning_tokens")
    cache = _counter(u.get("prompt_tokens_details"), "cached_tokens")
    status = "reported"
    if None in (p, o, n):
        status = "missing"
    elif (p == 0 or n < p + o or (cache is not None and cache > p)
          or (t is not None and t > n - p)):
        status = "inconsistent"
    elif n != p + o or t is None or cache is None:
        status = "partial"
    amount = _cost(u.get("cost"))
    return dict(envelope=state, returned=_model(reply.get("model")),
                version=_model(reply.get("modelVersion")), served=_tier(reply.get("service_tier")),
                prompt=p, completion=o, total=n, reasoning=t, cached=cache,
                counters=status, reported_nano=amount,
                money="reported" if amount is not None else "invalid" if "cost" in u else "missing")


def _guard(action, table, column, database, trigger):
    # Deny trigger effects, even if a restored database is unexpectedly modified.
    if trigger or action == sqlite3.SQLITE_UPDATE and table != "sqlite_master":
        return sqlite3.SQLITE_DENY
    if action in (sqlite3.SQLITE_DELETE, sqlite3.SQLITE_INSERT) and table not in (TABLE, "sqlite_master"):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def _check_table(db):
    expected = SCHEMA.replace(" IF NOT EXISTS", "")
    row = db.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (TABLE,)).fetchone()
    if not row or row[0] != expected:
        raise ValueError("unrecognized observation table")


@passive
def finish(sample, ledger, reference, raw, success):
    """Append once, strictly after the authoritative settlement attempt."""
    if not isinstance(sample, _Sample) or sample.key != ticket(reference):
        return
    stamp = time.time_ns() // 1000
    # The provider exchange can consume the whole margin. Give the next
    # ordinary request (including an independent review) priority over this row.
    if stamp < sample.reserved_us or sample.near_cutoff():
        return
    deadline = perf_counter() + WRITE_SECONDS

    def interrupted():
        return perf_counter() >= deadline or sample.near_cutoff()

    fields = sample.fields | extract(raw) | {"response_ok": success is True}
    encoded = json.dumps(fields, allow_nan=False, separators=(",", ":"))
    today = datetime.fromtimestamp(stamp / 1e6, UTC).date()
    cutoff = str(today - timedelta(days=RETENTION_DAYS - 1))
    if sample.day < cutoff or interrupted():
        return
    with closing(_connect(ledger, "rw")) as db, db:
        db.execute("PRAGMA trusted_schema=OFF")
        db.set_authorizer(_guard)
        db.set_progress_handler(interrupted, 2048)
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("""SELECT debit,basis FROM operational_provider_calls
            WHERE reference=? AND owner=? AND day=? AND maximum=? AND model=?
              AND provider='google' AND benchmark=?""",
            (reference, ledger.owner, sample.day, sample.maximum, MODEL,
             0 if sample.lane == "science" else 2)).fetchone()
        if not row or row[1] not in ("estimated", "disputed", "reserved"):
            return
        debit, basis = row
        if debit is not None:
            _number(debit, sample.maximum)
        db.execute(SCHEMA)
        _check_table(db)
        db.execute("CREATE INDEX IF NOT EXISTS gemini_observed_day_v1 ON gemini_observations_v1(day)")
        db.execute("INSERT OR IGNORE INTO gemini_observations_v1 VALUES(?,?,?,?,?,?,?,?,?)",
                   (sample.key, sample.day, sample.lane, sample.reserved_us, stamp,
                    sample.maximum, debit, basis, encoded))
        db.execute("DELETE FROM gemini_observations_v1 WHERE day<?", (cutoff,))
        if interrupted():
            db.rollback()  # Only this observer transaction. Settlement is already durable.


def coverage(db, day):
    """Read in one caller-owned snapshot. No reconstruction or release of funds.

    The denominator is deliberately broader than the two hooks. A missing row
    is unknown, even if the request has an otherwise complete financial receipt.
    """
    try:
        return _coverage(db, day)
    except (sqlite3.Error, ValueError, TypeError):
        return {"unavailable": True}


def _coverage(db, day):
    observed = {}
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (TABLE,)).fetchone():
        _check_table(db)
        observed = {key: values for key, *values in db.execute(
            "SELECT ticket,maximum,debit,basis FROM gemini_observations_v1 WHERE day=?", (str(day),))}
    calls = gaps = conflicts = uncertain = 0
    for reference, maximum, debit, basis in db.execute("""
            SELECT reference,maximum,debit,basis FROM operational_provider_calls
            WHERE provider='google' AND model=? AND day=? AND benchmark IN (0,2)
            AND reference NOT LIKE 'interest-hold-%' AND basis != 'unsent'""", (MODEL, str(day))):
        calls += 1
        found = observed.pop(ticket(reference), None)
        if found is None:
            gaps += 1
        elif found != [maximum, debit, basis]:
            conflicts += 1
        if basis != "estimated":
            uncertain += maximum
    return dict(calls=calls, gaps=gaps, conflicts=conflicts, unmatched=len(observed),
                uncertain_maximum_nano=uncertain)
