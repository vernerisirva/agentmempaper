"""Aggregate ordinary queue observations on a stationary checkpoint, without credentials."""

from collections import Counter
from contextlib import closing
from datetime import timedelta
import json
import math
from pathlib import Path
import re
import sqlite3
import time

from paper_scout.queue_report import (
    FIRST,
    LAST,
    POLICIES,
    Execution,
    Settlement,
    report_day,
    count,
    check,
    stamp,
    unique,
)

BANDS = (80, 85, 90, 95)
ACTIONS = (
    "reused",
    "budget_only",
    "paid",
    "completed",
    "promoted",
    "technical",
    "cooldown",
    "exhausted",
    "deferred",
    "resumed",
    "resumption_attempt",
)
ACCESS = ("accessible", "coverage_failed", "integrity_failed", "acquisition_failed", "unknown")
ERRORS = (
    ValueError,
    KeyError,
    TypeError,
    IndexError,
    AttributeError,
    OSError,
    OverflowError,
    RecursionError,
    sqlite3.Error,
)


def inputs(directory, day):
    """Only allowlisted operational counters from automatic children in the checked-out revision."""
    found = []
    for path in directory.glob(f"operational-metrics-{day}-*.json"):
        match = re.fullmatch(r"operational-metrics-\d{4}-\d\d-\d\d-([1-9]\d*)-([1-9]\d*)\.json", path.name)
        if not match:
            continue
        check(not path.is_symlink() and path.stat().st_size <= 16_000_000)
        data = json.loads(path.read_bytes(), object_pairs_hook=unique)
        src = data.get("origin", {})
        if src.get("purpose") != "science" or src.get("event") not in ("clock", "schedule"):
            continue
        check(match.groups() == (src["run_id"], src["attempt"]))
        a, b = data["assessment"], data["budget"]
        ok = (
            b["reservation_day_utc"] == day
            and b["papers_assessed_total"] == a["papers_attempted"]
            and not data["cost"]["unknown_cost_calls"]
            and not data["cost"]["unattributed_calls"]
        )
        found.append(
            (
                Execution(
                    day,
                    src["run_id"],
                    src["attempt"],
                    src["event"],
                    "science",
                    data["started_at"],
                    data["completed_at"],
                    a["papers_walked"],
                    a["skipped_before_model"],
                    a["papers_attempted"],
                    a["papers_successfully_assessed"],
                    a["promoted"],
                    ok,
                ),
                dict(
                    technical_failures=a["technical_failures"],
                    retries_exhausted=a["retries_exhausted"],
                    retry_eligible_failures=a["retry_eligible_failures"],
                    google=data["cost"]["gemini_calls"],
                    router=data["cost"]["deepseek_calls"],
                    google_usd=data["provider_ledger"]["providers"]["google"]["run_usd"],
                    router_usd=data["provider_ledger"]["providers"]["openrouter"]["run_usd"],
                    deferred=data["adjudication"]["adjudications_deferred"],
                    resumed=data["adjudication"]["adjudications_resumed"],
                    resumption_attempt=data["adjudication"]["adjudication_resumption_attempts"],
                ),
            )
        )
    return found


def observed(db, day, run, attempt):
    if not db.execute(
        "SELECT 1 FROM sqlite_schema WHERE name='queue_trace_v1' AND type='table'"
    ).fetchone():
        return {}
    return unique(
        [
            (stage, json.loads(payload, object_pairs_hook=unique))
            for stage, payload in db.execute(
                """SELECT stage,payload FROM queue_trace_v1
        WHERE day=? AND run=? AND attempt=? AND stage!='arrival'""",
                (day, run, attempt),
            )
        ]
    )


def inventory(items):
    output = {}
    for i, k in enumerate(BANDS, 1):
        waits = sorted(v[1] for v in items.values() if v[0] >= i)
        n = len(waits)
        output[str(k)] = dict(
            stock=n,
            p50=waits[(n - 1) // 2] if n % 2 else (waits[n // 2 - 1] + waits[n // 2]) / 2 if n else None,
            p90=waits[math.ceil(0.90 * n) - 1] if n else None,
            p95=waits[math.ceil(0.95 * n) - 1] if n else None,
            oldest=max(waits, default=None),
        )
    return output


def compare(items, orders, paid, flags):
    """Each alternative receives exactly the observed number of counted turns, if available."""
    output = {}
    for name in (*POLICIES, "actual"):
        refs = orders[name][: len(paid)] if name != "actual" else paid
        check(len(set(refs)) == len(refs))
        rows = [items[k] for k in refs]
        retained = len(set(refs) & set(paid))
        copies = flags[name][: len(refs)]
        check(len(copies) == len(refs))
        for copy in copies:
            check(len(copy) == 5)
            for x in copy:
                count(x, 1)
            check(copy[2] <= copy[0])
        output[name] = dict(
            n=len(rows),
            same_paid=retained,
            displaced=len(paid) - retained,
            high=[sum(w[0] >= i for w in rows) for i in range(1, 5)],
            urgent=sum(f[0] for f in copies),
            due=sum(f[2] for f in copies),
            overdue=sum(f[3] for f in copies),
            explore=sum(f[4] for f in copies),
            second=sum(w[3] for w in rows),
            historical=sum(f[1] for f in copies),
            history85=sum(f[1] for f, w in zip(copies, rows) if w[0] >= 2),
            older90d=sum(w[1] >= 90 for w in rows),
            unscored=sum(w[0] < 0 for w in rows),
            outside=sum(w[5] for w in rows),
            topics=len({w[6] for w in rows if w[6]}),
            oldest=max((w[1] for w in rows), default=None),
        )
    return output


def stages(items, events, nominated):
    result = {}
    for i, k in enumerate(BANDS, 1):
        rows = [e for e in events if items[e["ref"]][0] >= i]
        values = {key: sum(e[key] for e in rows) for key in ACTIONS}
        for key in ("technical", "cooldown", "exhausted"):
            values[key] = sum(e[key] and not e["budget_only"] for e in rows)
        values.update({key: sum(e["access"] == key for e in rows) for key in ACCESS})
        values["nominated"] = sum(items[ref][0] >= i for ref in nominated)
        values["reached"] = len(rows)
        values["not_reached"] = sum(w[0] >= i for w in items.values()) - len(rows)
        result[str(k)] = values
    return result


def movement(old, new, arrivals, events):
    """Exact-key stock deltas between consecutive pre-assessment observations."""
    result = {}
    done = {e["ref"] for e in events if e["completed"]}
    for i, k in enumerate(BANDS, 1):
        a, b = ({key for key, v in m.items() if v[0] >= i} for m in (old, new))
        categories = Counter()
        for key in b - a:
            if key in old:
                label = (
                    "revision_in"
                    if old[key][7] != new[key][7]
                    else "late_score" if old[key][0] < 0 else "score_up"
                )
            else:
                label = arrivals.get(key, "other_entry")
            categories[label] += 1
        for key in a - b:
            if key in new:
                label = (
                    "revision_out"
                    if old[key][7] != new[key][7]
                    else "score_lost" if new[key][0] < 0 else "score_down"
                )
            else:
                label = "completed_exit" if key in done else "other_exit"
            categories[label] += 1
        unchanged = [key for key in a & b if old[key][7] == new[key][7]]
        result[str(k)] = dict(
            opening=len(a),
            closing=len(b),
            net=len(b) - len(a),
            changes_inside=sum(old[key][8] != new[key][8] for key in unchanged),
            revision_inside=len(a & b) - len(unchanged),
            **{
                name: categories[name]
                for name in (
                    "ordinary",
                    "recovery",
                    "broad",
                    "other_entry",
                    "late_score",
                    "score_up",
                    "revision_in",
                    "score_down",
                    "revision_out",
                    "score_lost",
                    "completed_exit",
                    "other_exit",
                )
            },
        )
    return result


def binding(db, checkpoint, e, counters, trace):
    reservation, settled = trace["reservation"], trace["settled"]
    events = settled["events"]
    check(
        reservation["binding"] == settled["binding"]
        and re.fullmatch("[0-9a-f]{64}", settled["binding"])
        and stamp(e.start) <= stamp(settled["at"]) <= stamp(e.end)
    )
    check(count(settled["attempts"], 300) == count(reservation["prior"], 300) + e.paid)
    check(
        settled["google"] == counters["google"]
        and settled["router"] == counters["router"]
        and math.isclose(settled["google_nano"] / 1e9, counters["google_usd"], abs_tol=1e-7)
        and math.isclose(settled["router_usd"], counters["router_usd"], abs_tol=1e-7)
    )
    for k in ("deferred", "resumed", "resumption_attempt"):
        check(sum(v[k] for v in events) == counters[k])
    check(len(events) == e.reached and len({v["ref"] for v in events}) == e.reached)
    for event in events:
        check(all(type(event[k]) is bool for k in ACTIONS) and event["access"] in ACCESS)
        check(not ((event["reused"] or event["budget_only"]) and event["paid"]))
        check(event["promoted"] <= event["completed"] <= event["paid"])
        check(event["cooldown"] + event["exhausted"] == event["technical"])
    for name, val in dict(
        paid=e.paid,
        completed=e.completed,
        promoted=e.promoted,
        technical=counters["technical_failures"],
        exhausted=counters["retries_exhausted"],
        cooldown=counters["retry_eligible_failures"],
    ).items():
        check(sum(v[name] for v in events) == val)
    return Settlement(
        e.day,
        e.run,
        e.attempt,
        checkpoint.generation,
        reservation["at"],
        e.paid,
        reservation["prior"],
        True,
        settled["balanced"] is True,
    )


def detail(db, result, e, trace, previous):
    frame = trace["frame"]
    items, orders = frame["items"], frame["orders"]
    check(re.fullmatch("[a-f0-9]{64}", frame["profile"]))
    check(len(items) == result["nomination_proxy"]["frame"]["n"])
    for v in items.values():
        check(type(v[0]) is int and -1 <= v[0] <= 4)
        count(v[1], 100000)
        for j in (2, 3, 4, 5):
            count(v[j], 1)
    stock = inventory(items)
    check([x["stock"] for x in stock.values()] == result["nomination_proxy"]["frame"]["high"])
    raw, observed_at = db.execute(
        "SELECT report,observed FROM queue_shadow_v1 WHERE day=?", (e.day,)
    ).fetchone()
    refs = json.loads(raw)["refs"]
    check(all(orders[k][:100] == refs[k] for k in POLICIES))
    events = trace["settled"]["events"]
    check(all(event["version"] in items[event["ref"]][7] for event in events))
    paid = [event["ref"] for event in events if event["paid"]]
    nominated = set(frame["nominated"])
    check(all(e["ref"] in nominated for e in events) and frame["plan"] == trace["reservation"]["plan"])
    flags = dict(
        frame["flags"],
        actual=[[v["urgent"], v["historical"], v["due"], v["overdue"], 0] for v in events if v["paid"]],
    )
    deadlines = Counter(v["deadline"] for v in events)
    check(set(deadlines) <= {"none", "within24", "next24", "late"})
    check(all((v["deadline"] != "none") == bool(v["urgent"] and v["completed"]) for v in events))
    result.update(
        deadlines=dict(
            eligible=sum(i[2] for i in items.values()),
            reached=sum(v["urgent"] for v in events),
            paid=sum(v["urgent"] for v in events if v["paid"]),
            within24=deadlines["within24"],
            within48=deadlines["within24"] + deadlines["next24"],
            late=deadlines["late"],
            debt_completed=sum(v["overdue"] for v in events if v["completed"]),
        ),
        stock=stock,
        stages=stages(items, events, nominated),
        equivalent=compare(items, orders, paid, flags),
    )
    if previous:
        older, older_at, older_events = previous
        if older["profile"] != frame["profile"]:
            result["interval"] = "profile_change"
        else:
            arrivals = {}
            for (data,) in db.execute(
                """SELECT payload FROM queue_trace_v1 WHERE stage='arrival'
                        AND day BETWEEN ? AND ?""",
                (older_at[:10], observed_at[:10]),
            ):
                d = json.loads(data)
                check(d["lane"] in ("ordinary", "recovery", "broad"))
                if stamp(older_at) < stamp(d["at"]) <= stamp(observed_at):
                    for key in d["works"]:
                        arrivals[key] = d["lane"] if key not in arrivals else "other_entry"
            result["movement"] = movement(older["items"], items, arrivals, older_events)
            result["interval"] = "consecutive"
    return frame, observed_at, events


def guard(action, table, column, database, caller):
    if not caller:
        if action == sqlite3.SQLITE_SELECT or (action == sqlite3.SQLITE_FUNCTION and column == "length"):
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_PRAGMA and table == "query_only" and column is None:
            return sqlite3.SQLITE_OK
        if (
            action == sqlite3.SQLITE_READ
            and database in ("main", None)
            and table
            in {
                "sqlite_master",
                "normal_daily_runs",
                "queue_shadow_v1",
                "queue_trace_v1",
                "operational_daily_budget",
            }
        ):
            return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def generate(path, checkpoint, directory):
    check(not path.is_symlink() and path.is_file())
    for ext in ("-wal", "-shm", "-journal"):
        side = Path(str(path) + ext)
        check(not side.is_symlink() and not side.exists())
    cutoff = min(LAST, stamp(checkpoint.captured).date())
    rows, previous = [], None
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
        db.execute("PRAGMA query_only=ON")
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA temp_store=MEMORY")
        db.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 8_500_000)
        db.execute("BEGIN")
        deadline = time.monotonic() + 35
        db.set_progress_handler(lambda: time.monotonic() > deadline, 4096)
        db.set_authorizer(guard)
        for i in range((cutoff - FIRST).days + 1):
            day = str(FIRST + timedelta(days=i))
            new_previous = None
            try:
                ops = inputs(directory, day)
                args = [p[0] for p in ops]
                trace, witnesses = {}, []
                reason = "unknown"
                if not ops:
                    owners = db.execute(
                        "SELECT run_id,attempt FROM normal_daily_runs WHERE day=? LIMIT 2", (day,)
                    ).fetchall()
                    if len(owners) == 1:
                        trace = observed(db, day, *owners[0])
                        if "refused" in trace:
                            reason = "refused"
                        elif "reservation" in trace:
                            reason = "incomplete"
                if len(ops) == 1:
                    e, counters = ops[0]
                    trace = observed(db, day, e.run, e.attempt)
                    if "mismatch" in trace:
                        reason = "mismatch"
                    elif "refused" in trace:
                        reason = "refused"
                    elif "reservation" in trace:
                        reason = "incomplete"
                        if "settled" in trace:
                            reason = "mismatch"
                            try:
                                witnesses = [binding(db, checkpoint, e, counters, trace)]
                                reason = "balanced" if witnesses[0].receipts_balanced else "unresolved"
                            except ERRORS:
                                pass
                row = report_day(db, day, checkpoint, args, witnesses)
                row["reservation_evidence"] = reason
                if row.get("execution") == "matched" and row.get("settlement") == "reconciled":
                    try:
                        new_previous = detail(db, row, e, trace, previous)
                    except ERRORS:
                        row.update(interval="unavailable", valid=False, status="detail_gap")
            except ERRORS:
                row = dict(schema=1, day=day, status="invalid_evidence", valid=False)
            previous = new_previous
            rows.append(row)
    return rows
