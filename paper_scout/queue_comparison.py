"""Private, offline order comparisons. Inputs have already passed automatic eligibility.

No storage, network, authorization or scientific decisions. A turn is a nomination.
"""
from collections import Counter, deque
from dataclasses import dataclass, replace
from datetime import date
import hashlib
import json
import math
from statistics import median

from paper_scout.operational_run import _priority_order

CAPACITIES = (30, 40, 45, 55, 60, 75, 100)
LEVELS = (80, 85, 90, 95)
ORIGINAL = "FIFIFIFIIFIFIFIRFIFO"
SPILL = "HFHRDHUHOFHKHVDHHFBH"


def token(*parts):
    return hashlib.sha256(json.dumps(parts, separators=(",", ":")).encode()).hexdigest()


def strong(c):
    return tuple(sorted(k for k in c.identities if not k.startswith("title:")))


def binding(c, revision):
    return token(c.track, c.canonical_id, strong(c), revision)


def scores(db, day, needed):
    from paper_scout import interest as i
    from paper_scout.interest_run import _votes
    reference, votes = i.load_reference(), _votes(db)
    known = {}
    for key, raw, stamp in db.execute("""SELECT paper,result,day FROM interest_scores_v1
            WHERE version=? AND step='score' AND day<=?""", (i.VERSION, str(day))):
        if key not in needed:
            continue
        try:
            item = json.loads(raw)
            fields = (*i.PARTS, "relevance", "credibility", "novelty", "impact")
            if (not isinstance(item, dict) or type(item.get("terms_only")) is not bool
                    or not isinstance(item.get("idea"), str) or item.get("topic") not in i.TOPICS or date.fromisoformat(stamp) > day
                    or any(type(item.get(k)) is not int or not 0 <= item[k] <= 100 for k in fields)):
                continue
            ranks = {k:i.standing(reference[k], v) for k,v in i.scales(item).items()}
            vote = votes.get(key, 0)
            if type(vote) not in (float, int) or not math.isfinite(vote) or vote < 0:
                continue
            known[key] = (i.total(ranks, vote, item["terms_only"]), item["topic"], item["opportunity"])
        except (ValueError, KeyError, TypeError, IndexError, AttributeError, OverflowError):
            continue
    return known


def names(c):
    return sorted({k.removeprefix("canonical:") for k in strong(c)},
                  key=lambda k:(not k.startswith("arxiv:"), k)) + [c.canonical_id]


@dataclass(frozen=True)
class Work:
    copies: tuple
    seen: date
    score: float | None
    topic: str
    opportunity: int
    ref: str

    @property
    def c(self):
        return self.copies[0][0]

    @property
    def value(self):
        return 50 if self.score is None else self.score

    @property
    def second(self):
        return self.c.retry.reason == "adjudication_deferred"


def frame(pool, known):
    groups = {}
    for seen, c, revision in pool:
        if strong(c) and c.retry.eligible and not c.retry.completed:
            groups.setdefault(strong(c), []).append((c, revision, seen))
    result = []
    for identity, copies in groups.items():
        copies.sort(key=lambda t:(t[0].retry.reason != "adjudication_deferred",
                                  not t[0].fresh_core, not t[0].core_debt))
        c = copies[0][0]
        seen = min(t[2] for t in copies)
        if c.retry.reason == "adjudication_deferred":
            copies = [t for t in copies if t[0].retry.reason == "adjudication_deferred"]
        score, topic, opportunity = next((known[k] for k in names(c) if k in known),
                                          (None, "Unscored", 0))
        result.append(Work(tuple(copies), seen, score, topic, opportunity, token(identity)))
    return result


def production(selected, prior):
    """Paid-turn proxy only. Actual unpaid skips can change the walk."""
    backlog = deque(c for c in selected if c.queue == "backlog")
    recent = deque(c for c in selected if c.queue != "backlog")
    for j in range(len(selected)):
        yield ((recent or backlog) if (j + prior) % 4 else (backlog or recent)).popleft()


def original(items, day, prior, *, explored=None):
    """Frozen #142 prefix, including its single-copy tie break and debt precedence."""
    early = [w for w in items if w.second or w.c.fresh_core or w.c.core_debt]
    by_id = {id(w.c):w for w in early}
    for c in _priority_order([w.c for w in early]):
        yield by_id[id(c)]
    rest = [w for w in items if id(w.c) not in by_id]
    def tie(w, role="tie"):
        return hashlib.sha256(f"{role}|{day}|{w.c.canonical_id}".encode()).hexdigest()
    def new(w):
        return w.c.queue == "recent" and w.value >= 80
    best = sorted(rest, key=lambda w:(-w.value, tie(w)))
    lanes = dict(F=iter(w for w in best if new(w)), I=iter(w for w in best if not new(w)),
                 R=iter(sorted(rest,key=lambda w:tie(w, "explore"))),
                 O=iter(sorted(rest,key=lambda w:(min(t[2] for t in w.copies if t[0].canonical_id == w.c.canonical_id),tie(w)))))
    used = set()
    for i in range(len(rest)):
        for lane in (ORIGINAL[(prior+i)%20], "F", "I"):
            w = next((x for x in lanes[lane] if x.ref not in used), None)
            if w:
                used.add(w.ref)
                if explored is not None and lane == "R":
                    explored.add(w.ref)
                yield w
                break


def rotate(items, policy, seed, *, threshold=85, offset=0, limit=600, turns=100):
    """Return (work, exact eligible copy, revision, next cursor, private lane)."""
    if (policy not in ("D","J") or type(threshold) is not int or not 0 <= threshold <= 100
            or type(offset) is not int or offset < 0 or not 0 <= limit <= 600 or not 0 <= turns <= 1800):
        raise ValueError("invalid rotation")
    used, filled = set(), Counter()
    best = sorted(items,key=lambda w:(-w.value, w.c.retry.attempts, w.seen, w.ref))
    oldest = sorted(items,key=lambda w:(w.seen,w.ref))
    core = sorted(items,key=lambda w:(-w.c.core_wait_seconds,w.ref))
    high = [w for w in best if w.score is not None and w.score >= threshold]
    lanes = dict(second=[w for w in oldest if w.second],
                 deadline=[w for w in core if w.c.fresh_core],
                 debt=[w for w in core if w.c.core_debt],
                 priority=high, senior=sorted(high,key=lambda w:(w.seen,w.ref)), oldest=oldest,
                 unknown=sorted((w for w in items if w.score is None),key=lambda w:(-w.c.relevance,w.seen,w.ref)),
                 explore=sorted(items,key=lambda w:token(seed,w.ref)), general=best,
                 fresh=[w for w in best if w.c.queue=="recent" and w.value>=80],
                 foundation=[w for w in best if w.c.queue=="backlog"],
                 recovery=sorted((w for w in best if w.c.retry.attempts),key=lambda w:(w.c.retry.attempts,-w.value,w.seen,w.ref)),
                 bridge=sorted((w for w in best if w.opportunity>=15),key=lambda w:-w.opportunity),
                 variety=[w for w in best if w.topic == "Outside these topics"])
    queues = {k:deque(v) for k,v in lanes.items()}
    def peek(key):
        q = queues[key]
        while q:
            w = q[0]
            if w.ref not in used:
                for c, rev, _ in w.copies:
                    if filled[c.track] < limit and (not w.c.fresh_core or c.fresh_core):
                        return w, c, rev
            q.popleft()
        return None
    for _ in range(turns):
        if peek("second") or peek("deadline"):
            choices = ("second","deadline")
        elif policy == "D":
            choices = ("debt","general")
        else:
            j = offset % 40
            if peek("priority"):
                lane = {3:"explore",23:"explore",9:"senior",19:"senior",29:"senior",39:"senior",
                        15:"oldest",35:"unknown"}.get(j,"priority")
            else:
                broad = ("foundation","bridge","variety")[(offset//20)%3]
                lane = dict(R="explore",O="oldest",K="recovery",B="debt",F="fresh",U="unknown",
                            V=broad,H="priority",D="senior")[SPILL[offset%20]]
            choices = (lane,"priority","fresh","general")
            offset += 1
        for lane in choices:
            item = peek(lane)
            if item:
                break
        if not item:
            break
        w, c, rev = item
        used.add(w.ref)
        filled[c.track] += 1
        yield w, c, rev, offset, lane


def compare(pool, selected, known, day, prior=0, cursor=0, seed="", limit=600, capacity=45, *, depth=100, flags=None):
    items = frame(pool, known)
    index = {strong(w.c):w for w in items}
    def chosen(w,c):
        return replace(w,copies=((c,None,w.seen),))
    actual = [chosen(index[strong(c)],c) for c in production(selected,prior) if strong(c) in index]
    n = max(max(CAPACITIES), min(depth, 300))
    plans = {"A":actual[:n]}
    rest = [w for w in items if not (w.second or w.c.fresh_core or w.c.core_debt)]
    fallback = sum(w.score is not None for w in rest) * 2 < len(rest)
    exploration = {"B":set()}
    if fallback:
        plans["B"] = plans["A"]
    else:
        plans["B"] = []
        counts = Counter()
        for w in original(items,day,prior,explored=exploration["B"]):
            if counts[w.c.track] < limit:
                counts[w.c.track] += 1
                plans["B"].append(w)
            if len(plans["B"]) == n:
                break
    next_cursor = cursor
    for policy in ("D","J"):
        picks = list(rotate(items,policy,seed,offset=cursor,limit=limit,turns=n))
        exploration[policy] = {row[0].ref for row in picks if row[4]=="explore"}
        plans[policy] = [chosen(row[0],row[1]) for row in picks]
        if policy == "J" and picks and capacity:
            next_cursor = picks[min(capacity,len(picks))-1][3]
    def describe(rows, k):
        a = rows[:k]
        waits = sorted((day-w.seen).days for w in a)
        return dict(n=len(a), high=[sum(w.score is not None and w.score>=bar for w in a) for bar in LEVELS],
                    urgent=sum(w.c.fresh_core for w in a), second=sum(w.second for w in a),
                    unknown=sum(w.score is None for w in a), historical=sum(w.c.queue=="backlog" for w in a),
                    history85=sum(w.c.queue=="backlog" and w.value>=85 for w in a),
                    retry=sum(w.c.retry.attempts>0 for w in a),
                    topics=len({w.topic for w in a if w.score is not None}),
                    median_days=median(waits) if waits else None, oldest_days=max(waits,default=None))
    if flags is not None:
        flags.update({p:[[int(w.c.fresh_core),int(w.c.queue=="backlog"),
                          int(w.c.fresh_core and w.c.core_wait_seconds>=86400),int(w.c.core_debt),
                          int(w.ref in exploration.get(p,()))] for w in rows]
                      for p,rows in plans.items()})
    stats = {}
    refs = {p:[w.ref for w in plan] for p,plan in plans.items()}
    for k in CAPACITIES:
        row = {p:describe(v,k) for p,v in plans.items()}
        for p in plans:
            row[p]["overlap"] = {q:len(set(refs[p][:k]) & set(v[:k])) for q,v in refs.items()}
        stats[str(k)] = row
    return dict(kind="nomination_proxy", original_fallback=fallback, capacity=capacity, before=cursor, after=next_cursor,
                eligible=describe(items,len(items)), refs=refs, stats=stats)
