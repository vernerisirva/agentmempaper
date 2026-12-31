"""Offline history-only planner. No transport, live store, credentials or scheduler.

Inputs are synthetic group ordinals, integer nanodollars and elapsed seconds
from one simulated historical scoring owner. Do not feed real identifiers.
A plan is a counterfactual, never authority to spend. No production imports.
"""
from collections import Counter
from dataclasses import InitVar, dataclass, replace

USD = 1_000_000_000
_STEP = object()
TRANSIENT = frozenset((408, 429, 500, 502, 503, 504))


@dataclass(frozen=True)
class Features:
    history_shadow: bool = False
    recovery_shadow: bool = False
    billing_shadow: bool = False


OFF = Features()


def _check(test):
    if not test:
        raise ValueError("invalid synthetic evidence")


def _number(value, low=0, high=10 * USD):
    _check(type(value) is int and low <= value <= high)
    return value


@dataclass(frozen=True)
class Window:
    # Committed historical hold AFTER live protections. Neither slack from
    # another lane nor a future refund creates capacity here.
    hold: int
    provider_room: int
    combined_room: int
    share_room: int
    deadline: int
    fresh_finished: bool
    science_protected: bool
    owner_current: bool
    problems: bool = False

    def available(self):
        for v in (self.hold, self.provider_room, self.combined_room, self.share_room):
            _number(v)
        _number(self.deadline, 1, 1500)
        if (self.fresh_finished is not True or self.science_protected is not True
                or self.owner_current is not True or self.problems is not False
                or not USD // 4 <= self.hold <= 5 * USD // 2):
            return 0
        return min(self.hold, self.provider_room, self.combined_room, self.share_room)


@dataclass(frozen=True)
class Group:
    key: int
    maximum: int
    slots: int = 24


@dataclass(frozen=True)
class Attempt:
    group: Group
    attempt: int
    started: int
    status: int = 0  # pending. -1 denotes ambiguous delivery.
    booked: int = 0
    until: int = 0


@dataclass(frozen=True)
class State:
    window: Window
    attempts: tuple = ()
    width: int = 1
    streak: int = 0
    clock: int = 0
    stopped: bool = False

    # Rehydrating even well-formed receipts without the live transition is
    # audit-only. Do not recover retry authority from an incomplete snapshot.
    _audit: bool = False
    _transition: InitVar[object] = None

    def __post_init__(self, _transition):
        _number(self.clock)
        _number(self.streak, 0, 6)
        _number(self.width, 1, 4)
        _check(type(self.stopped) is bool and type(self.attempts) is tuple)
        previous = {}
        last_start = 0
        for a in self.attempts:
            _check(type(a) is Attempt and type(a.group) is Group)
            g = a.group
            _number(g.key, 1)
            _number(g.maximum, 1, 5*USD//2)
            _number(g.slots, 1, 24)
            _number(a.attempt, 1, 2)
            last_start = _number(a.started, last_start, self.window.deadline - 1)
            _number(a.until)
            _number(a.booked, 1, g.maximum)
            _check(type(a.status) is int and (a.status in (-1, 0, 200) or 400 <= a.status <= 599))
            _check(a.status == 200 or a.booked == g.maximum)
            before = previous.get(g.key)
            if before is None:
                _check(a.attempt == 1)
            else:
                _check(a.attempt == 2 and before.attempt == 1 and before.group == g
                       and before.status in TRANSIENT and a.started >= before.until)
            previous[g.key] = a
        _check(self.exposure <= self.window.available() and len(self.pending) <= 4)
        if self.attempts and _transition is not _STEP:
            object.__setattr__(self, "_audit", True)
            object.__setattr__(self, "stopped", True)
            object.__setattr__(self, "clock", max(last_start, self.clock))

    @property
    def exposure(self):
        return sum(a.booked for a in self.attempts)

    @property
    def pending(self):
        return tuple(a for a in self.attempts if a.status == 0)

    @property
    def ready_at(self):
        return max((a.until for a in self.attempts), default=0)

    def plan(self, candidates, now, *, features=OFF, max_width=4, adaptive=True):
        """One wave at a time. Persist the returned state before simulation advances.

        On restart pending attempts stay fully encumbered. A state owner must
        serialize updates. This immutable model is not a distributed lock.
        """
        if self._audit or features.history_shadow is not True:
            return self
        _number(now, self.clock)
        _number(max_width, 1, 4)
        capacity = self.window.available()
        if (not capacity or self.pending or self.stopped
                or not self.ready_at <= now < self.window.deadline):
            return self
        left = capacity - self.exposure
        _check(left >= 0)
        last = {a.group.key: a for a in self.attempts}
        retry = [a.group for a in last.values() if a.status in TRANSIENT and a.attempt == 1]
        width = min(max_width, self.width) if adaptive else max_width
        # The existing first group tests capacity alone. A transient event
        # reduces the next wave to one. Don't mix fresh work with retries.
        if not last or retry:
            width = 1
        pending, seen = [], set()
        for g in retry or candidates:
            _number(g.key, 1)
            _number(g.maximum, 1, 5 * USD // 2)
            _number(g.slots, 1, 24)
            if g.key in seen or (not retry and g.key in last):
                continue
            seen.add(g.key)
            if left < g.maximum:
                # A costly retry may no longer fit. Check its already eligible
                # siblings, but never let newer work leapfrog the queue.
                if retry:
                    continue
                break
            pending.append(Attempt(g, 2 if retry else 1, now, booked=g.maximum))
            left -= g.maximum
            if len(pending) == width:
                break
        if not pending:
            return self
        return replace(self, _transition=_STEP, attempts=self.attempts + tuple(pending), clock=now)

    def observe(self, key, attempt, status, now, *, estimate=None, jitter=0,
                retry_after=0, features=OFF, breaker=2):
        """Apply one observation once. An HTTP error always keeps its maximum."""
        if self._audit or features.history_shadow is not True:
            return self
        _number(now, self.clock)
        _number(key, 1)
        _number(attempt, 1, 2)
        _number(breaker, 1, 6)
        _check(type(status) is int and (status in (-1, 200) or 400 <= status <= 599))
        index, = [i for i, a in enumerate(self.attempts)
                  if a.group.key == key and a.attempt == attempt and a.status == 0]
        old = self.attempts[index]
        width, streak, stop = self.width, self.streak, self.stopped
        until = now
        if status == 200:
            # Only a successfully validated, priced receipt qualifies.
            cost = _number(estimate, 1, old.group.maximum)
            streak = 0
            if len(self.pending) == 1 and not any(
                    a.started == old.started and a.status in TRANSIENT for a in self.attempts):
                width = min(4, width + 1)
        else:
            _check(estimate is None)
            cost = old.group.maximum
            if status in TRANSIENT:
                streak += 1
                width = 1
                _number(jitter, 0, 20)
                _number(retry_after, 0, 86400)
                until += max(retry_after, min(160, 20 * 2 ** (streak - 1)) + jitter)
                stop |= streak >= breaker or attempt == 2 or until >= self.window.deadline
            else:
                stop = True
        receipt = replace(old, status=status, booked=cost, until=until)
        return replace(self, _transition=_STEP, attempts=self.attempts[:index] + (receipt,) + self.attempts[index+1:],
                       width=width, streak=streak, clock=now, stopped=stop)


def evidence_label(http, *, features=OFF, direct=False, nonstream=False, one_send=False,
                   receipt_bound=False, no_addons=False, conflict=True):
    """Policy sensitivity label only. No credit, refund or ledger API."""
    if features.billing_shadow is not True:
        return "disabled"
    if (type(http) is int and 400 <= http <= 599 and conflict is False
            and all(v is True for v in (direct, nonstream, one_send, receipt_bound, no_addons))):
        return "documented_token_exemption_candidate"
    return "unresolved"


@dataclass(frozen=True)
class Event:
    """Synthetic evidence only. Member tuple = work, revision, score version, purpose."""
    when: int
    run: int
    members: tuple
    failed: bool
    saved: tuple = ()
    verified: bool = True


def recovery(events, through, *, window=7 * 86400, features=OFF):
    """First failure per unique version, first later accepted save within window.

    Never match on cardinality, cost, date, title similarity or rank. Callers
    must exclude protected cohorts. Ambiguous identities have no membership.
    """
    if features.recovery_shadow is not True:
        return {}
    _number(through)
    _number(window, 1)
    first, saved, done = {}, {}, set()
    prior = -1
    counts = Counter()
    for e in events:
        _number(e.when, prior + 1)
        prior = e.when
        if e.when > through:
            continue
        if e.verified is not True:
            counts["unverified_events"] += 1
            continue
        _number(e.run, 1)
        _check(type(e.members) is tuple and type(e.saved) is tuple)
        for k in e.members + e.saved:
            _check(type(k) is tuple and len(k) == 4)
            for x in k:
                _number(x, 1)
        _check(type(e.failed) is bool and 0 < len(e.members) <= 24
               and len(e.members) == len(set(e.members))
               and len(e.saved) == len(set(e.saved)) and set(e.saved) <= set(e.members)
               and not (e.failed and e.saved))
        for k in e.members:
            if e.failed:
                counts["failed_slots"] += 1
                if k not in done:
                    first.setdefault(k, e)
            elif k in e.saved:
                done.add(k)
                if k in first:
                    saved.setdefault(k, e)
    counts["unique_at_risk"] = len(first)
    for k, start in first.items():
        end = saved.get(k)
        if end and end.when <= start.when + window:
            kind = "same_run" if start.run == end.run else "later_run"
            counts[kind + ("_intact" if end.members == start.members else "_regrouped")] += 1
        else:
            counts["censored" if through < start.when + window else "not_saved_in_window"] += 1
    return dict(counts)
