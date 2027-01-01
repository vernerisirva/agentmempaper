"""Disabled discretionary transpositions. No I/O, environment switch, UI or workflow hook."""
from dataclasses import asdict, dataclass, replace
from datetime import date, timedelta
from random import Random

from paper_scout import queue_comparison as q
from paper_scout import ps5_order as order

# A future release must replace this with a reviewed exact experiment commitment.
# It cannot be set with an environment variable or an input from the scheduler.
AUTHORIZED_COMMITMENT = None
VERSION = "ps5-canary-v1"
LIMITS = {10:(14,2), 25:(28,11), 50:(28,22)}


class Halt(ValueError):
    """Stop substitutions. The existing operational stop may independently stop all service."""


def require(ok):
    if not ok:
        raise Halt("canary stopped")


@dataclass(frozen=True)
class Trial:
    policy: str
    percent: int
    start: date
    days: int
    seed: int
    revision: str
    profile: str
    routing: str
    pricing: str

    def calendar(self):
        require(self.policy in ("D","H") and type(self.percent) is int and self.percent in LIMITS)
        require(type(self.days) is int and self.days % 14 == 0 and
                LIMITS[self.percent][0] <= self.days <= 112)
        require(self.percent != 10 or self.days == 14)
        require(type(self.start) is date and self.start.weekday()==0 and type(self.seed) is int)
        require(all(type(s) is str and s for s in (self.revision,self.profile,self.routing,self.pricing)))
        rng = Random(self.seed)
        days = []
        for _ in range(self.days//14):
            first = [bool(rng.getrandbits(1)) for _ in range(7)]
            days += first + [not b for b in first]
        return tuple(days)

    def commitment(self):
        return q.token(VERSION,self.policy,self.percent,str(self.start),self.days,
                       self.seed,self.revision,self.profile,self.routing,self.pricing,self.calendar())


@dataclass(frozen=True)
class Proof:
    """Independent, fresh attestations from the trusted owner at the offer boundary."""
    day: date
    owner: tuple
    revision: str
    profile: str
    routing: str
    pricing: str
    gate_closed: bool
    base_study_closed: bool
    sole_ordinary_owner: bool
    receipts_balanced: bool
    reservation_matches: bool
    unchanged_limits: bool
    provider_bounds_held: bool
    priority_capacity_held: bool
    clock_safe: bool
    kill: bool
    # Subset of existing claim. Both copies require all eligibility and safety
    # checks, including conservative full-request and retry costs for the suffix.
    approved_copies: frozenset
    protected_works: frozenset

    def check(self, trial):
        require(type(self.day) is date and type(self.owner) is tuple and len(self.owner)==3
                and self.owner[0]==str(self.day) and self.owner[2]=="1" and self.owner[1].isdigit())
        require((self.revision,self.profile,self.routing,self.pricing) ==
                (trial.revision,trial.profile,trial.routing,trial.pricing))
        require(self.kill is False and all(v is True for v in (
            self.gate_closed,self.base_study_closed,self.sole_ordinary_owner,self.receipts_balanced,
            self.reservation_matches,self.unchanged_limits,self.provider_bounds_held,
            self.priority_capacity_held,self.clock_safe)))
        require(type(self.approved_copies) is frozenset and type(self.protected_works) is frozenset)


@dataclass(frozen=True)
class Record:
    commitment: str
    next_day: date
    exposed: frozenset = frozenset()
    changes: int = 0
    stopped: bool = False


@dataclass(frozen=True)
class Offer:
    position: int
    displaced: str
    promoted: str
    old_binding: str
    new_binding: str
    owner: tuple


@dataclass(frozen=True)
class Batch:
    owner: tuple
    treatment: bool
    opportunities: int
    offers: tuple
    baseline: tuple
    commitment: str
    prior: int
    cut: str
    seal: str = ""

    def verify(self, trial):
        idx = (date.fromisoformat(self.owner[0])-trial.start).days
        require(0 <= idx < trial.days and self.treatment is trial.calendar()[idx]
                and self.commitment == trial.commitment() and self.seal==seal(self))
        require(len(self.offers)<=LIMITS[trial.percent][1]
                and len(self.offers)*100<=self.opportunities*trial.percent)
        require(len({o.position for o in self.offers})==len(self.offers))
        require(len({k for o in self.offers for k in (o.promoted,o.displaced)})==2*len(self.offers))
        for o in self.offers:
            require(o.owner==self.owner and 0<o.position<=45 and
                    self.baseline[o.position-1]==o.displaced and o.promoted in self.baseline[45:])


def seal(batch):
    # Corruption check, not a source of approval. Pin this value in the owner journal.
    return q.token(asdict(replace(batch,seal="")))


def free(c):
    return (not c.fresh_core and not c.core_debt and not c.fresh_priority and
            c.retry.eligible is True and c.retry.completed is False and c.retry.attempts==0 and
            c.retry.reason=="never_assessed")


def ref(c):
    return q.token(q.strong(c))


def prepare(trial, state, proof, pool, selected, known, prior, phase, credit, maximum=300):
    """Rehearse from current eligibility. Never read a stored shadow plan or study asset."""
    proof.check(trial)
    require(not state.stopped and state.commitment==trial.commitment() and state.next_day==proof.day)
    day=(proof.day-trial.start).days
    require(0<=day<trial.days and type(state.changes) is int and 0<=state.changes<=day*LIMITS[trial.percent][1])
    require(type(prior) is int and 0<=prior<=300 and type(maximum) is int and 0<maximum<=300)
    require(type(phase) is int and 0<=phase<4 and type(credit) is int and 0<=credit<10)
    treatment=trial.calendar()[day]
    pool,selected=tuple(pool),tuple(selected)
    items=order._frame(pool,known,proof.day)
    index={w.ref:w for w in items}
    actual=tuple(q.production(selected,prior))
    baseline=tuple(ref(c) for c in actual)
    require(len(set(baseline))==len(actual) and all(q.strong(c) for c in actual))
    locked=set(state.exposed)|set(proof.protected_works)
    allowed={}
    for c in actual:
        w=index.get(ref(c))
        if not w or w.ref in locked or any(not free(x[0]) for x in w.copies) or not free(c):
            continue
        copy=order._copy(w,c)
        # No promotion between backlog and recent, or across trending or track caps.
        if copy[0].queue!=c.queue or c.queue not in ("backlog","recent"):
            continue
        key=q.binding(c,copy[1])
        if key in proof.approved_copies:
            allowed[w.ref]=key
    horizon=min(45,maximum,300-prior,len(actual))
    deadline=[(w,order._copy(w,c)) for w,c,*_ in q.rotate(
        items,"D",q.token(proof.owner),limit=2*maximum,turns=100)]
    if trial.policy=="D":
        ranks=[order._entry(w,copy) for w,copy in deadline]
    else:
        ranks,_=order._hybrid(items,deadline,2*maximum,
                               order.State(proof.day,proof.profile,phase,credit),min(len(deadline),horizon))
    # Displace only with an exact copy already inside the unchanged claim,
    # outside the original 45, and within the finalist's reference horizon.
    outside={ref(c):c for c in actual[45:]}
    offers=[]
    discretionary=0
    for pos,c in enumerate(actual[:horizon],1):
        key=ref(c)
        if key not in allowed:
            continue
        discretionary+=1
        if discretionary*trial.percent//100==(discretionary-1)*trial.percent//100:
            continue
        if len(offers)>=LIMITS[trial.percent][1]:
            continue
        for r in ranks[:horizon]:
            if r.work == key:
                break  # Only an earlier-ranked alternative can displace this work.
            b=outside.get(r.work)
            if (not b or allowed.get(r.work)!=r.binding or r.mandatory
                    or (b.track,b.queue)!=(c.track,c.queue)):
                continue
            offers.append(Offer(pos,key,r.work,allowed[key],r.binding,proof.owner))
            del outside[r.work]
            break
    cut=q.token(phase,credit,prior,maximum,sorted(allowed.items()),sorted(locked),
                [(ref(c),q.binding(c,rev),str(seen),c.queue,free(c)) for seen,c,rev in pool],
                sorted(known.items()),[(ref(c),c.track,c.queue) for c in actual])
    batch=Batch(proof.owner,treatment,discretionary,tuple(offers),baseline,state.commitment,prior,cut)
    return replace(batch,seal=seal(batch))


def transpose(trial, batch, proof, position, lane, revisions, already_walked, attempted_aliases):
    """Pure late-bound proposal. Caller must durably record intent before a real change."""
    proof.check(trial)
    batch.verify(trial)
    require(batch.owner==proof.owner)
    idx=(proof.day-trial.start).days
    require(0<=idx<trial.days and batch.treatment==trial.calendar()[idx])
    lane=tuple(lane)
    if not batch.treatment:
        return lane
    require(1<=position<=45 and position==len(already_walked)+1)
    offers=[o for o in batch.offers if o.position==position]
    if not offers:
        return lane
    require(len(offers)==1 and len(batch.offers)<=LIMITS[trial.percent][1]
            and len(batch.offers)*100<=batch.opportunities*trial.percent)
    offer=offers[0]
    require(offer.owner==batch.owner and batch.baseline[position-1]==offer.displaced
            and offer.promoted in batch.baseline[45:])
    # Paid-turn phase can differ after free skips. Never force a substitute in a new slot.
    if not lane or ref(lane[0])!=offer.displaced:
        return lane
    require(len(set(ref(c) for c in lane))==len(lane))
    matches=[i for i,c in enumerate(lane) if ref(c)==offer.promoted]
    require(len(matches)==1 and matches[0]>0)
    j=matches[0]
    a,b=lane[0],lane[j]
    require((a.track,a.queue)==(b.track,b.queue) and free(a) and free(b))
    for c,binding in ((a,offer.old_binding),(b,offer.new_binding)):
        require(ref(c) not in proof.protected_works and ref(c) not in already_walked
                and attempted_aliases.isdisjoint(c.identities) and binding in proof.approved_copies
                and q.binding(c,revisions[(c.track,c.canonical_id)])==binding)
    return (b,)+lane[1:j]+(a,)+lane[j+1:]


def live_lane(trial, batch, proof, position, lane, revisions, already_walked, attempted_aliases,
              *, journal=None, acknowledge=None):
    """The live path has no enabled commitment or production caller in this draft."""
    if AUTHORIZED_COMMITMENT is None:
        return lane
    require(trial.commitment()==AUTHORIZED_COMMITMENT and journal is not None)
    return guarded_offer(trial,batch,proof,position,lane,revisions,already_walked,attempted_aliases,
                         journal=journal,acknowledge=acknowledge)


def guarded_offer(trial, batch, proof, position, lane, revisions, already_walked, attempted_aliases,
                  *, journal, acknowledge):
    """Record a unique intent before exposing a changed lane. No dispatch capability."""
    try:
        require(journal.key==trial.commitment() and callable(acknowledge))
        changed=transpose(trial,batch,proof,position,lane,revisions,already_walked,attempted_aliases)
        if changed==tuple(lane):
            return lane
        offer,=[o for o in batch.offers if o.position==position]
        journal.intend(batch,offer)
        # A local commit alone does not establish cross-run durability. Require
        # the trusted writer's durable acknowledgment and a fresh kill check.
        require(acknowledge(batch.seal,offer) is True)
        with journal.transaction() as db:
            journal.check_open(db,batch)
            require(db.execute("SELECT status FROM journal WHERE day=? AND slot=? AND seal=?",
                               (batch.owner[0],position,batch.seal)).fetchone()==("intent",))
        # A durable write can take time. Fail closed if eligibility, lane,
        # exact versions or the attempted aliases changed during acknowledgment.
        require(changed==transpose(trial,batch,proof,position,lane,revisions,
                                   already_walked,attempted_aliases))
        return changed
    except Exception as exc:
        try:
            journal.halt()
        finally:
            raise Halt("stop and reconcile before any further service") from exc


def rollback(baseline_lane, remaining_lane, attempted, *, reconciled, ordinary_safe):
    """Restore only the surviving untouched work to A order after a clean stop."""
    require(reconciled is True and ordinary_safe is True)
    source=tuple(baseline_lane)
    remaining=tuple(remaining_lane)
    original={ref(x):x for x in source}
    keep={ref(x) for x in remaining}
    require(len(original)==len(source) and len(keep)==len(remaining))
    require(all(original.get(ref(x))==x for x in remaining))
    require(keep.isdisjoint(attempted))
    return tuple(x for x in source if ref(x) in keep)


def close(trial, state, batch, realized, *, settled, incident, mature_safety):
    """Advance exactly one assigned day. Latch incidents, never auto-promote stages."""
    batch.verify(trial)
    require(not state.stopped and state.commitment==batch.commitment==trial.commitment())
    idx=(state.next_day-trial.start).days
    require(0<=idx<trial.days and batch.owner[0]==str(state.next_day)
            and batch.treatment==trial.calendar()[idx])
    realized=tuple(realized)
    require((batch.treatment or not realized) and len(set(realized))==len(realized)
            and set(realized)<=set(batch.offers) and len(realized)<=LIMITS[trial.percent][1])
    pairs=frozenset(v for o in realized for v in (o.promoted,o.displaced))
    require(len(pairs)==2*len(realized) and pairs.isdisjoint(state.exposed))
    total=state.changes+len(realized)
    require(total<=trial.days//2*LIMITS[trial.percent][1])
    return replace(state, next_day=state.next_day+timedelta(days=1),exposed=state.exposed|pairs,
                   changes=total,stopped=settled is not True or incident is not False
                   or mature_safety is not True or idx==trial.days-1)
