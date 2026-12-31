"""Passive measurements. Only the trusted root holds anonymous work/version joins.

No selector, call, retry, reservation or settlement decision depends on this module.
A missing witness is a gap. Never expose an exception containing a candidate.
"""

from contextlib import closing
from datetime import UTC, date, datetime
import math
import inspect
import json
import os
from pathlib import Path
import sqlite3

from paper_scout import queue_comparison as q
from paper_scout.workload import current

FIRST, LAST = date(2026, 12, 31), date(2027, 2, 2)
TABLE = """CREATE TABLE IF NOT EXISTS queue_trace_v1(
 day TEXT, run TEXT, attempt TEXT, stage TEXT, payload TEXT NOT NULL,
 PRIMARY KEY(day,run,attempt,stage))"""


def enabled(day=None, *, discovery=False):
    d = day or datetime.now(UTC).date()
    src = current()
    ordinary = (
        src["event"] in ("schedule", "clock")
        and src["purpose"] == "science"
        and os.getenv("NORMAL_DAILY") == "true"
    )
    backfill = (
        discovery and src["purpose"] == "backfill" and src["event"] in ("schedule", "workflow_dispatch")
    )
    return (
        FIRST <= d <= LAST
        and os.getenv("GITHUB_REPOSITORY") == "vernerisirva/agentmempaper"
        and os.getenv("GITHUB_REF") == "refs/heads/main"
        and (ordinary or backfill)
    )


def put(path, day, stage, payload):
    if not enabled(day, discovery=stage == "arrival"):
        return
    src = current()
    data = json.dumps(payload, separators=(",", ":"), allow_nan=False)
    if len(data) > 8_000_000:
        raise ValueError()
    with closing(
        sqlite3.connect(Path(path).resolve().as_uri() + "?mode=rw", uri=True, timeout=0.25)
    ) as db, db:
        db.execute(TABLE)
        db.execute(
            "INSERT INTO queue_trace_v1 VALUES(?,?,?,?,?)",
            (str(day), src["run_id"], src["attempt"], stage, data),
        )


def arrivals(path, before, mid, pool):
    """Only newly discovered eligible groups that pass the existing exclusions."""
    from paper_scout.private_shadow import safe_pool

    day = datetime.fromisoformat(mid["at"]).date()
    if not enabled(day, discovery=True):
        return
    previous = {alias for aliases, _ in before["papers"] for alias in aliases}
    fresh = {
        alias
        for aliases, queued in mid["papers"]
        if queued and previous.isdisjoint(aliases)
        for alias in aliases
    }
    allowed = safe_pool(pool, Path(path).resolve().parent.parent)
    works = {q.token(q.strong(c)) for _, c, _ in allowed if q.strong(c) and fresh.intersection(q.strong(c))}
    src = current()
    lane = (
        "ordinary"
        if src["purpose"] == "science"
        else "recovery" if os.getenv("HISTORY_ONLY") == "true" else "broad"
    )
    put(path, day, "arrival", dict(at=mid["at"], lane=lane, works=sorted(works)))


def profile():
    """Segment the series if the weights, score inputs, vote rule or reference changes."""
    from paper_scout import interest, interest_run

    return q.token(
        interest.VERSION,
        interest.WEIGHTS,
        interest.TERMS_PENALTY,
        interest.RAISED,
        interest.load_reference(),
        [
            inspect.getsource(fn)
            for fn in (
                interest.scales,
                interest.raised,
                interest.standing,
                interest.community,
                interest.total,
                interest.inspiration,
                interest_run._votes,
                q.scores,
                q.names,
            )
        ],
    )


def inventory(path, at, pool, known, selected, prior, cursor, seed, maximum, original):
    from paper_scout import interest

    day = at.date()
    if not enabled(day):
        return
    flags = {}
    expanded = q.compare(
        pool,
        selected,
        known,
        day,
        prior,
        cursor,
        seed,
        maximum * 2,
        original["capacity"],
        depth=300,
        flags=flags,
    )
    # Verify the original orders, including any fallback, before extending them.
    if any(v[:100] != original["refs"][k] for k, v in expanded["refs"].items()):
        raise ValueError()
    items = {}
    for w in q.frame(pool, known):
        versions = sorted(q.binding(c, revision) for c, revision, _ in w.copies)
        # Exact alias tuple and observed version per copy. Treat changes conservatively.
        items[w.ref] = [
            sum(w.score >= k for k in q.LEVELS) if w.score is not None else -1,
            (day - w.seen).days,
            int(w.c.fresh_core),
            int(w.second),
            int(w.c.queue == "backlog"),
            int(w.topic == interest.OUTSIDE),
            q.token(w.topic)[:16] if w.score is not None else "",
            versions,
            q.token(w.score, w.topic)[:24],
        ]
    nominations = {q.token(q.strong(c)) for c in selected if q.token(q.strong(c)) in items}
    put(
        path,
        day,
        "frame",
        dict(
            profile=profile(),
            items=items,
            orders=expanded["refs"],
            flags=flags,
            nominated=sorted(nominations),
            plan=q.token(sorted({k for c in selected for k in c.identities})),
        ),
    )


def claim(path, day, owner):
    if not enabled(day) or os.getenv("PAPER_SCOUT_ASSESSMENT_IDS", "automatic") != "automatic":
        return
    if not owner:
        put(path, day, "refused", {})
        return
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True, timeout=0.25)) as db:
        prior, aliases = db.execute(
            "SELECT attempts,candidates FROM operational_daily_budget WHERE day=? AND owner=? AND started=0",
            (str(day), owner),
        ).fetchone()
        previous = db.execute(
            "SELECT scout_router FROM operational_provider_days WHERE day=?", (str(day),)
        ).fetchone()
    put(
        path,
        day,
        "reservation",
        dict(
            at=datetime.now(UTC).isoformat(),
            prior=prior,
            binding=q.token(owner),
            plan=q.token(json.loads(aliases)),
            router=previous[0] if previous else 0,
        ),
    )


def begin(metrics, pool):
    if pool is None:
        return
    metrics._queue_versions = {(c.track, c.canonical_id): revision for _, c, revision in pool}
    metrics._queue_google = []
    metrics._queue_router = []
    metrics._queue_events = []


def event(metrics, candidate, assessment, calls, *, reused=False):
    """A counted event is a paper, never an HTTP request."""
    if not hasattr(metrics, "_queue_events"):
        return
    from paper_scout.operational_eligibility import MAX_OPERATIONAL_ATTEMPTS, TECHNICAL_OUTCOMES

    c = candidate
    revision = metrics._queue_versions[c.track, c.canonical_id]
    execution = {} if reused else (assessment.execution or {})
    outcome = execution.get("outcome")
    defer = outcome == "adjudication_deferred"
    budget = defer and (execution.get("adjudication") or {}).get("deferred_kind") == "budget"
    budget_only = bool(not calls and execution.get("budget_stop"))
    completed = outcome == "success"
    technical = bool(
        not completed
        and not budget
        and (
            calls
            or outcome in TECHNICAL_OUTCOMES
            or (defer and (execution.get("adjudication") or {}).get("deferred_kind") == "technical")
        )
    )
    exhausted = technical and c.retry.attempts + 1 >= MAX_OPERATIONAL_ATTEMPTS
    from paper_scout.promotion_protocol import MODEL_PROVIDERS

    billed = execution.get("calls") or []
    if execution.get("resumption") and billed and billed[0].get("kind") == "primary":
        billed = billed[1:]
    for call in billed:
        provider = call.get("provider") or MODEL_PROVIDERS.get(call.get("model"))
        if provider == "google":
            metrics._queue_google.append(call["budget_reference"])
        elif provider == "openrouter":
            usage = call.get("usage") or {}
            metrics._queue_router.append(usage.get("cost", usage.get("cost_usd")))
        else:
            raise ValueError()
    access = (
        "acquisition_failed"
        if outcome == "manuscript_unavailable"
        else (
            "coverage_failed"
            if outcome == "text_coverage_failure"
            else (
                "integrity_failed"
                if outcome == "integrity_failure"
                else "accessible" if completed or calls else "unknown"
            )
        )
    )
    deadline = "none"
    if completed and c.fresh_core:
        # Measure service at observed return. The receipt timestamp may describe
        # the start of the request. Selection used metrics.started_at for wait.
        elapsed = (datetime.now(UTC) - datetime.fromisoformat(metrics.started_at)).total_seconds()
        if elapsed < 0:
            raise ValueError()
        age = c.core_wait_seconds + elapsed
        deadline = "within24" if age <= 86400 else "next24" if age <= 172800 else "late"
    metrics._queue_events.append(
        dict(
            ref=q.token(q.strong(c)),
            version=q.binding(c, revision),
            paid=bool(calls),
            completed=completed,
            promoted=completed and assessment.quality_status == "pass",
            reused=reused,
            budget_only=budget_only,
            technical=technical,
            cooldown=technical and not exhausted,
            exhausted=exhausted,
            deferred=defer,
            resumed=completed and "resumption" in execution,
            resumption_attempt=bool(calls and "resumption" in execution),
            access=access,
            deadline=deadline,
            historical=int(c.queue == "backlog"),
            urgent=int(c.fresh_core),
            due=int(c.fresh_core and c.core_wait_seconds >= 86400),
            overdue=int(c.core_debt),
        )
    )


def finish(path, day, owner, metrics, budget):
    if not hasattr(metrics, "_queue_events") or not enabled(day):
        return
    events = metrics._queue_events
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True, timeout=0.25)) as db:
        attempts, released = db.execute(
            """SELECT attempts,owner IS NULL AND started=0 AND candidates IS NULL
           FROM operational_daily_budget WHERE day=?""",
            (str(day),),
        ).fetchone()
        src = current()
        parts = dict(
            db.execute(
                """SELECT stage,payload FROM queue_trace_v1 WHERE day=?
                         AND run=? AND attempt=? AND stage IN ('frame','reservation')""",
                (str(day), src["run_id"], src["attempt"]),
            )
        )
        frame, reservation = (json.loads(parts[k]) for k in ("frame", "reservation"))
        if reservation["binding"] != q.token(owner) or reservation["plan"] != frame["plan"]:
            return
        nominated = set(frame["nominated"])
        if any(
            e["ref"] not in nominated or e["version"] not in frame["items"][e["ref"]][7] for e in events
        ):
            put(path, day, "mismatch", {})
            return
        paid = list(
            db.execute(
                """SELECT reference,basis,ended,debit FROM operational_provider_calls
             WHERE day=? AND owner=? AND provider='google' AND benchmark=0 AND basis!='unsent'""",
                (str(day), owner),
            )
        )
        (router,) = db.execute(
            "SELECT scout_router FROM operational_provider_days WHERE day=?", (str(day),)
        ).fetchone()
    charges = metrics._queue_router
    balanced = (
        released
        and len(paid) == metrics.gemini_calls == len(metrics._queue_google)
        and all(
            basis == "estimated" and ended == str(day) and debit is not None
            for _, basis, ended, debit in paid
        )
        and {r[0] for r in paid} == set(metrics._queue_google)
        and not metrics.unknown_cost_calls
        and not metrics.unattributed_calls
        and budget.total_assessed == metrics.papers_attempted
        and budget.openrouter_calls == metrics.deepseek_calls == len(charges)
        and all(type(v) in (float, int) and math.isfinite(v) and v >= 0 for v in charges)
        and math.isclose(sum(charges), budget.openrouter_spend_usd, abs_tol=1e-7)
        and router is not None
        and reservation["router"] is not None
        and math.isclose(router - reservation["router"], sum(charges), abs_tol=1e-7)
    )
    put(
        path,
        day,
        "settled",
        dict(
            at=datetime.now(UTC).isoformat(),
            binding=q.token(owner),
            attempts=attempts,
            balanced=bool(balanced),
            events=events,
            google=len(paid),
            router=len(charges),
            router_usd=budget.openrouter_spend_usd,
            google_nano=sum(v[3] or 0 for v in paid),
        ),
    )
