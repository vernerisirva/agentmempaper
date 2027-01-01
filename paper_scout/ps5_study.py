"""One-way, private PS5-v1 projection. No access to provider or transport credentials."""
from dataclasses import astuple
from datetime import date
import json
import math
from pathlib import Path
import sqlite3
from contextlib import closing

from experiments.queue_observer_v1 import observer as obs
from paper_scout import queue_aggregate as agg, queue_comparison as q, queue_trace
from paper_scout.ps5_capture import location
from paper_scout.queue_report import Checkpoint, check, parse, stamp, unique


def entry(x):
    return list(astuple(x))


def text_index(items, source, monday):
    # Only identities in the exclusion-filtered frame may contribute. Raw
    # bibliographic text never leaves this process. Never substitute a summary.
    available = {(c.track,c.canonical_id): q.binding(c, rev)
                 for w in items for c, rev, _ in w.copies}
    texts = {}
    for track, papers in (source or {}).items():
        for p in papers:
            key = track, p.canonical_id
            if key not in available:
                continue
            title = " ".join((p.title or "").split())
            abstract = " ".join((p.screening_abstract or "").split())
            if title and abstract and abstract != " ".join((p.abstract_summary or "").split()):
                texts[available[key]] = q.token(title, abstract)
    strata = []
    if monday:
        for w in items:
            score = w.score
            cell = 0 if score is None else 1 + int(score >= 75) + int(score >= 85)
            c, rev, _ = w.copies[0]
            key = q.binding(c, rev)
            strata.append([w.ref,key,texts.get(key),cell])
    return texts, strata


def snapshot(at, pool, selected, known, ids, prior, maximum, original, source=None):
    """Compute every possible incoming H state on one cut, without reading prior results."""
    day = at.date()
    profile = queue_trace.profile()
    base = obs.observe(pool, selected, known, day=day, profile=profile, owner=ids, prior=prior,
                       maximum=maximum, original=original, state=obs.State(day, profile))
    items = q.frame(pool, known)
    limit = 2 * maximum
    deadline = [(w, obs._copy(w, c)) for w, c, *_ in q.rotate(
        items, "D", q.token(ids), offset=original["before"], turns=100, limit=limit)]
    orders = {k: [entry(x) for x in rows] for k, rows in base.orders if k != "H"}
    check([w.ref for w, _ in deadline] == original["refs"]["D"])
    variants = []
    for phase in range(4):
        for credit in range(10):
            state = obs.State(day, profile, phase, credit)
            hybrid, successor = obs._hybrid(items, deadline, limit, state, base.reference)
            if not variants:
                check(hybrid == base.prefix(100)["H"] and successor == base.successor)
            variants.append([[i, entry(x)] for i, x in enumerate(hybrid) if x.swap])
    versions = {(c.track, c.canonical_id): (q.token(q.strong(c)), q.binding(c, rev))
                for _, c, rev in pool}
    selected_copies = [versions[(c.track, c.canonical_id)] for c in selected
                       if (c.track, c.canonical_id) in versions]
    # The complete processed input and all selections are bound, including the unranked tail.
    witness = q.token(base.witness, [(q.binding(c, rev), str(seen), c.queue) for seen, c, rev in pool],
                      [(c.track, c.canonical_id, q.strong(c), c.queue) for c in selected],
                      sorted(known.items()))
    texts, strata = text_index(items, source, day.weekday()==0)
    needed = {x[1] for arm in orders.values() for x in arm}
    needed.update(x[1] for variant in variants for _, x in variant)
    texts = {k:v for k,v in texts.items() if k in needed}
    result = dict(texts=texts, strata=strata, owner=list(ids), at=at.isoformat(), original=q.token(original), profile=profile,
                witness=witness, selected=selected_copies, reference=base.reference,
                plan=q.token(sorted({k for c in selected for k in c.identities})),
                orders=orders, variants=variants)
    result["sealed"] = q.token(result)
    return result


def verify(plan):
    check(plan["sealed"] == q.token({k:v for k,v in plan.items() if k != "sealed"}))


def read(kind):
    path = location(kind)
    check(not path.is_symlink() and path.is_file() and path.stat().st_size <= 14_000_000)
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def extended(db, day, attempts):
    """Same receipt checks after queue_trace expires, using only private runner-local taps."""
    reservation, walk = read("claim"), read("walk")
    key = walk["binding"]
    paid = [(ref, basis, end, debit) for owner, ref, basis, end, debit in db.execute(
        """SELECT owner,reference,basis,ended,debit FROM operational_provider_calls
           WHERE day=? AND provider='google' AND benchmark=0 AND basis!='unsent'""", (day,))
            if q.token(owner) == key]
    (router,) = db.execute("SELECT scout_router FROM operational_provider_days WHERE day=?",
                           (day,)).fetchone()
    charges = walk["router"]
    check(len(paid) == len(walk["google"]) and
          sorted(q.token(x[0]) for x in paid) == sorted(walk["google"]))
    check(all(b == "estimated" and e == day and d is not None for _, b, e, d in paid))
    check(all(type(x) in (float, int) and math.isfinite(x) and x >= 0 for x in charges))
    check(len(charges) == walk["calls"] and attempts == reservation["prior"] + walk["total"])
    check(math.isclose(sum(charges), walk["spend"], abs_tol=1e-7)
          and math.isclose(router - reservation["router"], sum(charges), abs_tol=1e-7))
    return dict(reservation=reservation, settled=dict(
        at=walk["at"], binding=key, balanced=True, attempts=attempts, events=walk["events"],
        google=len(paid), router=len(charges), router_usd=walk["spend"],
        google_nano=sum(x[3] for x in paid)))


def validate_execution(db, checkpoint, directory, plan, event):
    day, run, attempt = plan["owner"]
    owner, = db.execute("""SELECT run_id,attempt,trigger,claimed_at,completed_at,takeovers
                            FROM normal_daily_runs WHERE day=?""", (day,))
    check(owner[:3] == (run, "1", event) and attempt == "1" and owner[-1] == 0)
    shadow, = db.execute("SELECT run,attempt,observed,report FROM queue_shadow_v1 WHERE day=?", (day,))
    check(shadow[:3] == (run, attempt, plan["at"]))
    _, before, after = parse(shadow[3])
    original = json.loads(shadow[3], object_pairs_hook=unique)
    check(plan["original"] == q.token(original) and plan["reference"] == min(
        original["capacity"], len(original["refs"]["D"])))
    check(set(plan["orders"]) == set("ABDJ"))
    for arm, entries in plan["orders"].items():
        check([x[0] for x in entries] == original["refs"][arm])
    (execution, counters), = agg.inputs(directory, day)
    e = execution
    check((e.run, e.attempt, e.trigger) == (run, attempt, event) and e.succeeded)
    check(0 < e.paid <= 300 and e.reached == e.paid + e.skipped
          and 0 <= e.promoted <= e.completed <= e.paid)
    budget, = db.execute("""SELECT attempts, owner, started, candidates
                              FROM operational_daily_budget WHERE day=?""", (day,))
    check(budget[1:] == (None, 0, None) and e.paid <= budget[0] <= 300)
    if date.fromisoformat(day) <= queue_trace.LAST:
        trace = agg.observed(db, day, run, attempt)
        check(set(trace) == {"frame", "reservation", "settled"})
        frame = trace["frame"]
        check(frame["plan"] == plan["plan"] and frame["profile"] == plan["profile"])
        check(all(frame["orders"][k][:100] == v for k, v in original["refs"].items()))
    else:
        trace = extended(db, day, budget[0])
    settlement = agg.binding(db, checkpoint, e, counters, trace)
    check(trace["reservation"]["plan"] == plan["plan"] and settlement.receipts_balanced
          and budget[0] == trace["settled"]["attempts"])
    times = list(map(stamp, (owner[3], plan["at"], settlement.reserved, e.start, e.end,
                             owner[4], checkpoint.captured)))
    check(sorted(times) == times and times[3] < times[4] and
          all(str(t.date()) == day for t in times))
    selected = set(map(tuple, plan["selected"]))
    events = trace["settled"]["events"]
    check(all((x["ref"], x["version"]) in selected for x in events))
    return original, events, [before, after]


def materialize(plan, start):
    verify(plan)
    rows = dict(plan["orders"])
    rows["H"] = list(rows["D"])
    reference = plan["reference"]
    phase, credit = start
    check(0 <= phase < 4 and 0 <= credit < 10 and len(plan["variants"]) == 40)
    for i, row in plan["variants"][phase * 10 + credit]:
        check(0 <= i < len(rows["H"]) and not rows["H"][i][-1] and row[-1] in obs.LANES)
        rows["H"][i] = row
    orig = {x[0] for x in rows["D"]}
    check(len({x[0] for x in rows["H"]}) == len(rows["H"]))
    swaps = discretionary = 0
    outgoing = list(start)
    counts, lost = [0]*4, [0]*4
    for pos, (d, h) in enumerate(zip(rows["D"], rows["H"]), 1):
        discretionary += int(not d[6])
        if h != d:
            check(not d[6] and not h[6] and h[0] not in orig and h[7] in obs.LANES)
            swaps += 1
        check(swaps <= (credit + discretionary) // 10)
        for k in range(d[2] or 0):
            counts[k] += 1
            lost[k] += int(h != d)
            check(lost[k] <= counts[k] // 10)
        if pos == reference:
            outgoing = [(phase + swaps) % 4, (credit + discretionary) % 10]
    return rows, outgoing


def summaries(rows, events, depth):
    paid = {e["ref"] for e in events if e["paid"]}
    base = {x[0] for x in rows["D"][:depth]}
    return {k: dict(n=len(r), high=[sum((x[2] or 0) >= i for x in r) for i in range(1, 5)],
                    mandatory=sum(x[6] for x in r), history=sum(x[4] for x in r),
                    unknown=sum(x[2] is None for x in r), topics=len({x[3] for x in r if x[3]}),
                    shared_d=sum(x[0] in base for x in r), shared_paid=sum(x[0] in paid for x in r),
                    swaps=sum(bool(x[7]) for x in r))
            for k, r in ((name, order[:depth]) for name, order in rows.items())}


def project(path, directory, captured, generation, owner, event, start):
    plan = read("plan")
    verify(plan)
    check(plan["owner"] == owner)
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
        db.execute("PRAGMA query_only=ON")
        db.execute("BEGIN")
        original, events, rotation = validate_execution(
            db, Checkpoint(generation, captured, True), directory, plan, event)
    rows, end = materialize(plan, start)
    paid = sum(e["paid"] for e in events)
    depths = sorted(set(q.CAPACITIES) | {plan["reference"]} | {v for v in (paid, len(events)) if v <= 100})
    # Never export alias keys, text, topics, exact scores or private provider receipts.
    bindings = {r[1] for arm in rows.values() for r in arm}
    union = {r[0] for arm in rows.values() for r in arm[:45]}
    complement = [x for x in plan["strata"] if x[0] not in union]
    private = dict(witness=plan["sealed"], orders=rows,
                   text={k:plan["texts"].get(k) for k in bindings}, complement=complement,
                   walk=[[e["ref"], e["version"], e["paid"], e["completed"], e["technical"],
                          e["access"]] for e in events])
    summary = dict(at=plan["at"], profile=plan["profile"], start=start, end=end,
                   rotation=rotation, reference=plan["reference"], population=original["eligible"]["n"],
                   fallback=original["original_fallback"], reached=len(events), paid=paid,
                   completed=sum(e["completed"] for e in events), technical=sum(e["technical"] for e in events),
                   prefixes={str(k): summaries(rows, events, k) for k in depths})
    return private, summary
