"""Private, in-memory research comparison. No persistence or execution adapter."""
from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta
import math

from paper_scout import queue_comparison as q

VERSION = "PS5-v1"
HORIZON = 100
LANES = ("oldest", "underserved", "history", "breadth")


@dataclass(frozen=True)
class State:
    """Zero defaults are for an explicitly initialized new segment only."""

    day: date
    profile: str  # opaque scoring-version identifier only
    phase: int = 0
    tenths: int = 0
    version: str = VERSION


@dataclass(frozen=True)
class Entry:
    work: str
    binding: str
    band: int | None
    topic: str | None
    historical: bool
    routed_history: bool
    mandatory: bool
    swap: str | None = None


@dataclass(frozen=True)
class Observation:
    start: State
    successor: State
    witness: str
    population: int
    reference: int
    fallback_b: bool
    orders: tuple[tuple[str, tuple[Entry, ...]], ...]

    def prefix(self, depth):
        if type(depth) is not int or not 0 <= depth <= HORIZON:
            raise ValueError("outside fixed horizon")
        return {name: entries[:depth] for name, entries in self.orders}

    def exploration(self):
        """Account for credit at the reference cut only, before any execution."""
        plans = self.prefix(self.reference)
        discretionary = sum(not entry.mandatory for entry in plans["D"])
        earned, remainder = divmod(self.start.tenths + discretionary, 10)
        swaps = sum(entry.swap is not None for entry in plans["H"])
        _check(earned >= swaps and remainder == self.successor.tenths)
        return dict(discretionary=discretionary, earned=earned, swaps=swaps,
                    expired=earned - swaps, remainder=remainder)


def _mandatory(work):
    return work.second or any(c.fresh_core or c.core_debt for c, _, _ in work.copies)


def _entry(work, copy, lane=None, *, routed=None):
    candidate, revision, _ = copy
    band = None if work.score is None else sum(work.score >= k for k in q.LEVELS)
    return Entry(work.ref, q.binding(candidate, revision), band,
                 None if band is None else q.token(work.topic),
                 candidate.queue == "backlog", (routed or candidate).queue == "backlog",
                 _mandatory(work), lane)


def _choose(outside, used, counts, limit, topics, lane):
    """Match a feasible copy, accounting for the entire untouched suffix."""
    def available(history=False):
        for work in outside:
            if work.ref in used:
                continue
            for copy in work.copies:
                if counts[copy[0].track] < limit and (not history or copy[0].queue == "backlog"):
                    yield work, copy
                    break

    if lane != "oldest":
        def preferred():
            for work, copy in available(history=lane == "history"):
                score = work.score
                if score is None:
                    continue
                if lane == "history":
                    if score < 85:
                        continue
                    key = (score < 95, work.seen, -score, work.ref)
                else:
                    if lane == "underserved" and score < 90:
                        continue
                    key = (topics[work.topic], -score, work.seen, work.ref)
                yield key, work, copy

        best = min(preferred(), default=None, key=lambda row: row[0])
        if best:
            return best[1], best[2], lane
    fallback = next(available(), None)
    if fallback:
        return *fallback, "oldest"
    return None


def _hybrid(items, deadline, limit, state, reference):
    output = []
    phase, credit = state.phase, state.tenths
    carried = phase, credit
    planned = {w.ref for w, _ in deadline}
    oldest = sorted(items, key=lambda w: (w.seen, math.inf if w.score is None else -w.score, w.ref))
    outside = [w for w in oldest if w.ref not in planned and not _mandatory(w)]
    counts = Counter(copy[0].track for _, copy in deadline)
    topics = Counter(w.topic for w, _ in deadline if w.score is not None)
    seen, lost, used = Counter(), Counter(), set()
    for pos, (work, copy) in enumerate(deadline, 1):
        chosen = _entry(work, copy)
        bands = [k for k in q.LEVELS if work.score is not None and work.score >= k]
        seen.update(bands)
        if not chosen.mandatory:
            credit += 1
            if (credit >= 10 and work.ref != oldest[0].ref
                    and all(lost[k] < seen[k] // 10 for k in bands)):
                counts[copy[0].track] -= 1
                if work.score is not None:
                    topics[work.topic] -= 1
                pick = _choose(outside, used, counts, limit, topics, LANES[phase])
                if pick:
                    replacement, exact, lane = pick
                    used.add(replacement.ref)
                    lost.update(bands)
                    chosen = _entry(replacement, exact, lane)
                    credit -= 10
                    phase = (phase + 1) % len(LANES)
                    work, copy = replacement, exact
                counts[copy[0].track] += 1
                if work.score is not None:
                    topics[work.topic] += 1
        output.append(chosen)
        if pos == reference:
            carried = phase, credit % 10
    return tuple(output), State(state.day + timedelta(days=1), state.profile, *carried)


def _check(condition):
    if not condition:
        raise ValueError("invalid private comparison input")


def _frame(pool, known, day):
    aliases, copies = {}, set()
    for seen, candidate, revision in pool:
        strong = q.strong(candidate)
        _check(type(seen) is date and seen <= day and strong
               and isinstance(revision, tuple) and any(x is not None and x != "" for x in revision)
               and candidate.retry.eligible is True and candidate.retry.completed is False)
        key = candidate.track, candidate.canonical_id
        _check(key not in copies)
        copies.add(key)
        for alias in strong:
            _check(aliases.setdefault(alias, strong) == strong)
    items = q.frame(pool, known)
    for work in items:
        if work.score is not None:
            _check(type(work.score) in (float, int) and math.isfinite(work.score)
                   and -8 <= work.score <= 100 and isinstance(work.topic, str) and work.topic)
    return items


def _copy(work, candidate):
    for copy in work.copies:
        c = copy[0]
        if (c.track, c.canonical_id) == (candidate.track, candidate.canonical_id):
            return copy
    raise ValueError("missing eligible copy")


def observe(pool, selected, known, *, day, profile, owner, prior, maximum, original, state):
    """Use only the exclusion-filtered pool and simultaneous pre-reservation witness.

    Use only an opaque scoring-version token as profile.
    owner is the (UTC day string, run ID, attempt) triple. The caller establishes
    eligibility, provenance and continuity. This function does not open a database.
    """
    _check(type(day) is date and isinstance(profile, str) and profile
           and isinstance(owner, tuple) and len(owner) == 3 and owner[0] == str(day)
           and all(isinstance(s, str) and s.isdecimal() for s in owner[1:]))
    _check(state.version == VERSION and state.day == day and state.profile == profile
           and type(state.tenths) is int and 0 <= state.tenths < 10
           and type(state.phase) is int and 0 <= state.phase < len(LANES))
    _check(type(maximum) is int and 1 <= maximum <= 300
           and type(prior) is int and 0 <= prior <= 300)
    cursor = original["before"]
    _check(type(cursor) is int and cursor >= 0)
    pool, selected = tuple(pool), tuple(selected)
    items = _frame(pool, known, day)
    index = {w.ref: w for w in items}
    capacity = min(45, maximum, 300 - prior)
    limit, seed = maximum * 2, q.token(owner)
    replay = q.compare(pool, selected, known, day, prior, cursor, seed, limit, capacity)
    for field in ("kind", "eligible", "refs", "before", "after", "original_fallback", "capacity"):
        _check(original[field] == replay[field])

    for cap, arms in replay["stats"].items():
        for arm, metrics in arms.items():
            stored = original["stats"][cap][arm]
            _check(all(stored[key] == value for key, value in metrics.items()))

    actual = {}
    for c in selected:
        ref = q.token(q.strong(c))
        if ref in index:
            _check(ref not in actual)
            actual[ref] = _entry(index[ref], _copy(index[ref], c), routed=c)

    orders = {}
    for arm in ("A", "B"):
        use_actual = arm == "A" or replay["original_fallback"]
        orders[arm] = tuple(actual[k] if use_actual else _entry(index[k], index[k].copies[0])
                            for k in replay["refs"][arm])
    for arm in ("D", "J"):
        picks = [(w, _copy(w, c)) for w, c, *_ in q.rotate(
            items, arm, seed, offset=cursor, turns=HORIZON, limit=limit)]
        _check([w.ref for w, _ in picks] == replay["refs"][arm])
        orders[arm] = tuple(_entry(w, copy) for w, copy in picks)
        if arm == "D":
            deadline = picks
    reference = min(capacity, len(orders["D"]))
    orders["H"], successor = _hybrid(items, deadline, limit, state, reference)
    for entries in orders.values():
        _check(len({e.work for e in entries}) == len(entries) <= HORIZON)

    # Bind even non-nominated outsiders, score inputs and exact copy order.
    witness = q.token(VERSION, owner, profile, prior, maximum, cursor, state.phase,
                      state.tenths, replay["refs"],
                      [(x.work, x.binding, x.routed_history) for x in orders["A"]], [
                          (w.ref, w.score, w.topic, w.opportunity, str(w.seen),
                           [(q.binding(c, rev), str(seen), c.queue, c.retry.reason,
                             c.retry.attempts, c.fresh_core, c.core_debt,
                             c.core_wait_seconds, c.relevance, c.trend, c.rank, c.topics)
                            for c, rev, seen in w.copies])
                          for w in items])
    return Observation(state, successor, witness, len(items), reference,
                       replay["original_fallback"], tuple((k, orders[k]) for k in "ABDJH"))
