"""Aggregate checks for a trusted, stationary, read-only ordinary snapshot.

No path reader, deployment, transport, logging, live credentials or scheduler.
Only the runtime verifier can supply independent evidence. Missing means unknown.
"""

from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta
import json
import math
import re
import sqlite3

CAPS = (30, 40, 45, 55, 60, 75, 100)
POLICIES = "ABDJ"
FIRST = date(2026, 12, 31)
LAST = date(2027, 2, 1)
COUNTS = ("urgent", "second", "unknown", "historical", "history85", "retry", "topics")


@dataclass(frozen=True)
class Checkpoint:
    generation: int
    captured: str
    verified: bool
    closed_through: str | None = None  # externally verified closure; never local wall time


@dataclass(frozen=True)
class Execution:
    day: str
    run: str
    attempt: str
    trigger: str
    purpose: str
    start: str
    end: str
    reached: int
    skipped: int
    paid: int
    completed: int
    promoted: int
    succeeded: bool


@dataclass(frozen=True)
class Settlement:
    # Separate evidence supplied by a trusted local reconciler. Never infer this
    # association from a UTC date, successful job or similar dollar total.
    day: str
    run: str
    attempt: str
    generation: int
    reserved: str
    run_attempts: int
    other_daily_attempts: int
    ordinary_link_verified: bool
    receipts_balanced: bool


def check(ok):
    if not ok:
        raise ValueError()


def count(x, maximum=1_000_000):
    check(type(x) is int and 0 <= x <= maximum)
    return x


def stamp(value):
    check(type(value) is str and len(value) <= 40 and "T" in value)
    moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
    check(moment.utcoffset() == timedelta(0))
    return moment


def unique(pairs):
    row = dict(pairs)
    check(len(row) == len(pairs))
    return row


def valid_id(value):
    return type(value) is str and re.fullmatch(r"[1-9][0-9]{0,19}", value)


def describe(obj, nmax):
    n = count(obj["n"], nmax)
    out = {"n": n}
    for key in COUNTS:
        out[key] = count(obj[key], n)
    high = obj["high"]
    check(type(high) is list and len(high) == 4)
    check([count(x, n - out["unknown"]) for x in high] == sorted(high, reverse=True))
    check(out["topics"] <= n - out["unknown"])
    check(out["history85"] <= min(out["historical"], high[1]))
    out["high"] = high.copy()
    for key in ("median_days", "oldest_days"):
        v = obj[key]
        if n:
            check(type(v) in (float, int) and 0 <= v <= 100000 and math.isfinite(v))
            check(int(v * 2) == v * 2)
        else:
            check(v is None)
        out[key] = v
    if n:
        check(type(out["oldest_days"]) is int and out["oldest_days"] >= out["median_days"])
    return out


def buckets(row):
    a, b, c, d = row["high"]
    return (row["unknown"], row["n"] - row["unknown"] - a, a - b, b - c, c - d, d)


def parse(raw):
    check(type(raw) is str and 0 < len(raw) <= 131072)
    report = json.loads(raw, object_pairs_hook=unique, parse_constant=lambda _: check(False))
    check(report["kind"] == "nomination_proxy" and type(report["original_fallback"]) is bool)
    cap = count(report["capacity"], 45)
    before, after = count(report["before"]), count(report["after"])
    check(before <= after <= before + cap)
    frame = describe(report["eligible"], 1_000_000)
    refs, stats = report["refs"], report["stats"]
    check(set(refs) == set(POLICIES) and set(stats) == set(map(str, CAPS)))
    for ids in refs.values():
        check(type(ids) is list and len(ids) <= min(100, frame["n"]))
        check(all(type(x) is str and re.fullmatch("[0-9a-f]{64}", x) for x in ids))
        check(len(ids) == len(set(ids)))
    check(cap > 0 and frame["n"] > 0)
    check(len(set().union(*refs.values())) <= frame["n"])
    for policy in ("DJ" if report["original_fallback"] else "BDJ"):
        check(len(refs[policy]) == min(100, frame["n"]))
    turns = min(cap, len(refs["J"]))
    locked_min = max(frame["urgent"], frame["second"])
    locked_max = frame["urgent"] + frame["second"]
    check(max(0, turns - locked_max) <= after - before <= max(0, turns - locked_min))
    if report["original_fallback"]:
        check(refs["B"] == refs["A"])
    result = {
        "frame": frame,
        "fallback_B": report["original_fallback"],
        "reference_capacity": cap,
        "prefixes": {},
    }
    previous = {}
    for k in CAPS:
        block = stats[str(k)]
        check(set(block) == set(POLICIES))
        band = {}
        for tag in POLICIES:
            s = block[tag]
            row = describe(s, k)
            n = row["n"]
            chosen = set(refs[tag][:k])
            check(n == len(chosen))
            check(set(s["overlap"]) == set(POLICIES))
            overlap = {j: count(s["overlap"][j], n) for j in POLICIES}
            check(all(overlap[j] == len(chosen.intersection(refs[j][:k])) for j in POLICIES))
            check(all(x <= y for x, y in zip(row["high"], frame["high"])))
            check(all(a <= b for a, b in zip(buckets(row), buckets(frame))))
            if n:
                check(row["oldest_days"] <= frame["oldest_days"])
            for other, peer in band.items():
                check(sum(min(a, b) for a, b in zip(buckets(row), buckets(peer))) >= overlap[other])
                if overlap[other] == n == peer["n"]:
                    for field in ("median_days", "oldest_days", "topics"):
                        check(row[field] == peer[field])
            if tag in previous:
                old = previous[tag]
                delta = n - old["n"]
                check(all(x >= y for x, y in zip(buckets(row), buckets(old))))
                if old["n"]:
                    check(row["oldest_days"] >= old["oldest_days"])
                if not delta:
                    check(row["median_days"] == old["median_days"])
                check(all(0 <= row[x] - old[x] <= delta for x in COUNTS))
                check(all(0 <= x - y <= delta for x, y in zip(row["high"], old["high"])))
            row["overlap_A"] = overlap["A"]
            row["unique_vs_A"] = n - overlap["A"]
            price = s["exposure_if_paid_usd"]
            for key, rate in [
                ("google", (2.34412425 + 2.3468655) / 95 * 2),
                ("openrouter", (2.2738848 + 2.2343698) / 95),
            ]:
                expected = round(n * rate, 4)
                check(type(price[key]) in (float, int) and price[key] == expected)
                row[key + "_proxy_usd"] = expected
            band[tag] = row
        if report["original_fallback"]:
            check(band["B"] == band["A"])
        result["prefixes"][str(k)] = band
        previous = band
    return result, before, after


def one(db, table, fields, day):
    # All identifiers and SQL fragments below are fixed by the caller.
    if not db.execute(
        "SELECT 1 FROM main.sqlite_schema WHERE name=? AND type='table'", (table,)
    ).fetchone():
        return "absent_table", None
    rows = db.execute(f"SELECT {fields} FROM main.{table} WHERE day=? LIMIT 2", (day,)).fetchall()
    if len(rows) == 0:
        return "missing_row", None
    if len(rows) != 1:
        return "duplicate", None
    return "one", rows[0]


def report_day(db, day, checkpoint, executions=(), settlements=()):
    """One aggregate. The database must already be query-only and in a read transaction."""
    result = dict(
        schema=1,
        valid=False,
        collection="unknown",
        owner="unknown",
        execution="unknown",
        settlement="unknown",
        closed=False,
        status="unverified",
    )
    try:
        when = date.fromisoformat(day)
        check(when.isoformat() == day and FIRST <= when <= LAST)
        result["day"] = when.isoformat()
        if checkpoint is None or checkpoint.verified is not True:
            return result
        cut = stamp(checkpoint.captured)
        check(count(checkpoint.generation, 10**9) > 0)
        if cut.date() < when:
            return result | {"status": "stale_checkpoint"}
        if checkpoint.closed_through is not None:
            close = date.fromisoformat(checkpoint.closed_through)
            check(close < cut.date())
            result["closed"] = when <= close
        if db is None or not db.in_transaction or db.execute("PRAGMA query_only").fetchone()[0] != 1:
            return result | {"status": "snapshot_unavailable"}
        result["generation"] = checkpoint.generation
        result["owner"], owner = one(
            db, "normal_daily_runs", "run_id,attempt,trigger,claimed_at,completed_at,takeovers", day
        )
        result["collection"], plan = one(db, "queue_shadow_v1", "run,attempt,observed", day)
        if owner is None:
            return result | {"status": "owner_unverified"}
        run, attempt, trigger, start, end, takeovers = owner
        key = (day, run, attempt)
        check(valid_id(run) and valid_id(attempt))
        if count(takeovers) or attempt != "1":
            return result | {"owner": "takeover" if takeovers else "rerun", "status": "excluded"}
        if trigger not in ("clock", "schedule") or not end:
            return result | {"owner": "unfinished" if not end else "nonautomatic", "status": "excluded"}
        claim, finished = stamp(start), stamp(end)
        check(claim.date() == when and claim <= finished <= cut)
        result["owner"] = "completed"
        if plan is None:
            return result | {"status": "collection_unverified"}
        if tuple(plan[:2]) != key[1:]:
            return result | {"collection": "owner_mismatch", "status": "excluded"}
        try:
            observed = stamp(plan[2])
            check(claim <= observed <= finished and observed.date() == when)
            raw = db.execute(
                """SELECT CASE WHEN length(CAST(report AS BLOB))<=131072 THEN report END
                FROM main.queue_shadow_v1 WHERE day=? AND run=? AND attempt=?""",
                key,
            ).fetchone()
            cleaned, cursor, successor = parse(raw[0])
        except (ValueError, KeyError, TypeError, IndexError, OverflowError, RecursionError, AttributeError):
            return result | {"collection": "malformed", "status": "excluded"}
        result["collection"] = "matched"
        if len(executions) != 1:
            return result | {
                "execution": "duplicate" if executions else "unknown",
                "status": "execution_unverified",
            }
        e = executions[0]
        if (
            (e.day, e.run, e.attempt) != key
            or e.trigger != trigger
            or e.purpose != "science"
            or e.succeeded is not True
        ):
            return result | {"execution": "mismatch_or_failure", "status": "excluded"}
        begin, stop = stamp(e.start), stamp(e.end)
        check(observed <= begin < stop <= finished and begin.date() == when and stop.date() == when)
        check(count(e.reached) == count(e.paid, 300) + count(e.skipped))
        check(0 < e.paid and count(e.promoted) <= count(e.completed) <= e.paid)
        check(cleaned["reference_capacity"] == 45 or e.paid <= cleaned["reference_capacity"])
        result["execution"] = "matched"
        result["rotation"] = dict(start=cursor, end=successor)
        result["observed"] = dict(
            reached=e.reached, skipped=e.skipped, paid=e.paid, completed=e.completed, promoted=e.promoted
        )
        result["nomination_proxy"] = cleaned
        if len(settlements) != 1:
            return result | {
                "settlement": "duplicate" if settlements else "unknown",
                "status": "unreconciled",
            }
        s = settlements[0]
        if (
            (s.day, s.run, s.attempt) != key
            or count(s.generation, 10**9) != checkpoint.generation
            or s.ordinary_link_verified is not True
            or s.receipts_balanced is not True
            or count(s.run_attempts, 300) != e.paid
            or not observed <= stamp(s.reserved) <= begin
        ):
            return result | {"settlement": "unverified_binding", "status": "unreconciled"}
        budget_status, budget = one(
            db, "operational_daily_budget", "attempts,owner IS NULL,started,candidates IS NULL", day
        )
        if budget is None:
            return result | {"settlement": budget_status, "status": "unreconciled"}
        if tuple(budget[1:]) != (1, 0, 1):
            return result | {"settlement": "held", "status": "unreconciled"}
        if count(budget[0], 300) != e.paid + count(s.other_daily_attempts, 300):
            return result | {"settlement": "attempt_mismatch", "status": "unreconciled"}
        result["settlement"] = "reconciled"
        result["valid"] = result["closed"]
        result["status"] = "valid" if result["valid"] else "close_unverified"
        return result
    except (
        ValueError,
        KeyError,
        TypeError,
        OverflowError,
        IndexError,
        AttributeError,
        RecursionError,
        sqlite3.Error,
    ):
        return dict(
            schema=1,
            valid=False,
            status="invalid_evidence",
            **({"day": result["day"]} if "day" in result else {}),
        )


def window(first, last, reports):
    """Fold trusted report_day outputs only. A second result for a date quarantines that date."""
    check(FIRST <= first <= last <= LAST)
    by_day = {}
    for record in reports:
        if "day" not in record:
            raise ValueError("undated report")
        d = date.fromisoformat(record["day"])
        check(first <= d <= last)
        by_day.setdefault(d, []).append(record)
    valid = set()
    generations = {r["generation"] for batch in by_day.values() for r in batch if "generation" in r}
    expected = 0 if first == FIRST else None
    rotation_gaps = 0
    gaps = Counter()
    d = first
    while d <= last:
        batch = by_day.get(d, [])
        if len(batch) != 1:
            gaps["duplicate" if batch else "unavailable"] += 1
        elif (
            batch[0].get("valid") is True
            and batch[0].get("status") == "valid"
            and batch[0].get("closed") is True
            and batch[0].get("owner") == "completed"
            and batch[0].get("collection") == batch[0].get("execution") == "matched"
            and batch[0].get("settlement") == "reconciled"
        ):
            record = batch[0]
            check(type(record["generation"]) is int)
            if expected is None or record["rotation"]["start"] != expected:
                rotation_gaps += 1
            expected = record["rotation"]["end"]
            valid.add(d)
        else:
            gaps["unverified"] += 1
        if d not in valid:
            expected = None
        d += timedelta(days=1)
    weeks = sum(d.weekday() == 0 and all(d + timedelta(days=i) in valid for i in range(7)) for d in valid)
    return {
        "days": len(valid) if len(generations) <= 1 else None,
        "full_weeks": weeks if len(generations) <= 1 else None,
        "gaps": dict(gaps),
        "rotation_unverified": rotation_gaps,
        "mixed_generations": len(generations) > 1,
    }
