"""Private, assignment-level measurement. No transport and no new service."""
from collections import Counter
from dataclasses import dataclass
from datetime import date as Date, timedelta
from math import exp, log

from .policy import require


@dataclass(frozen=True)
class Outcome:
    work: str
    binding: str
    paid: bool
    decision: bool
    technical: bool
    accessible: bool | None
    opens: tuple  # two blinded families, None if absent
    topic: str | None


@dataclass(frozen=True)
class Day:
    batch: object
    realized: tuple
    outcomes: tuple
    google_nano: int
    router_nano: int
    available_nano: tuple
    route_mix: tuple
    intake: tuple
    fresh: int
    on_time: int
    reconciled: bool
    mature: bool


def ratio(a,b):
    return a/b if b else None


def analyze(trial, days):
    """Fixed ITT calendar. Missing days block inference, assigned no-ops stay in denominators."""
    cal = trial.calendar()
    require(len(days)==len(cal))
    decisions=set()
    used=set()
    totals=[Counter(), Counter()]
    themes=[Counter(), Counter()]
    daily=[]
    owners=set()
    for i, d in enumerate(days):
        batch=d.batch
        batch.verify(trial)
        require(batch.owner[1] not in owners)
        owners.add(batch.owner[1])
        assignment=int(cal[i])
        date=(trial.start+timedelta(days=i)).isoformat()
        require(batch.owner[0]==date and batch.commitment==trial.commitment()
                and batch.treatment==cal[i] and d.mature is True and d.reconciled is True)
        require(not d.realized or batch.treatment)
        require(len(set(d.realized))==len(d.realized) and set(d.realized)<=set(batch.offers))
        require(all(type(x) is int and x>=0 for x in (d.google_nano,d.router_nano,d.fresh,d.on_time)))
        require(d.on_time<=d.fresh and len(d.available_nano)==2
                and d.google_nano<=d.available_nano[0]<=10_000_000_000
                and d.router_nano<=d.available_nano[1]<=3_000_000_000)
        t=Counter(assigned=1,offers=len(batch.offers),swaps=len(d.realized),discretionary=batch.opportunities,
                  google=d.google_nano,router=d.router_nano,spend=d.google_nano+d.router_nano,
                  fresh=d.fresh,on_time=d.on_time)
        reached=set()
        for x in d.outcomes:
            require(x.accessible is None or type(x.accessible) is bool)
            require(not x.decision or x.accessible is True)
            require(x.work in batch.baseline and x.work not in reached)
            reached.add(x.work)
            require(all(type(v) is bool for v in (x.paid,x.decision,x.technical)) and
                    (not x.decision or (x.paid and not x.technical and x.work not in decisions)))
            require(len(x.opens)==2 and all(v is None or type(v) is bool for v in x.opens))
            t.update(reached=1,paid=int(x.paid),technical=int(x.technical),paid_failure=int(x.paid and x.technical),
                     accessible=int(x.accessible is True),access_unknown=int(x.accessible is None))
            if x.decision:
                decisions.add(x.work)
                t["completed"]+=1
                for j,op in enumerate(x.opens):
                    t["useful"+str(j)]+=int(op is True)
                    t["unknown"+str(j)]+=int(op is None)
                if x.topic:
                    themes[assignment][x.topic]+=1
                else:
                    t["topic_unknown"]+=1
        for o in d.realized:
            require(o.position<=len(d.outcomes) and not {o.promoted,o.displaced}&used)
            actual=d.outcomes[o.position-1]
            require((actual.work,actual.binding)==(o.promoted,o.new_binding)
                    and o.displaced not in {x.work for x in d.outcomes[:o.position]})
            t["hard_stop"]+=int(actual.technical or actual.accessible is not True or not actual.paid)
            used.update([o.promoted,o.displaced])
        totals[assignment].update(t)
        daily.append(dict(owner=batch.owner,pricing=trial.pricing,routing=trial.routing,pair=14*(i//14)+i%7,day=date,treatment=cal[i],counts=dict(t),
                          available=d.available_nano,routes=d.route_mix,intake=d.intake))
    by_arm={}
    for i,c in enumerate(totals):
        n=sum(themes[i].values())
        breadth=exp(-sum((v/n)*log(v/n) for v in themes[i].values())) if n else None
        by_arm["treatment" if i else "A"]=dict(
            counts=dict(c), exposure=ratio(c["swaps"],c["discretionary"]),
            completion=ratio(c["completed"],c["paid"]), timely=ratio(c["on_time"],c["fresh"]),
            technical=ratio(c["paid_failure"],c["paid"]), availability=ratio(c["accessible"],c["reached"]),
            effective_topics=breadth, families=[dict(
                useful_per_day=ratio(c[f"useful{j}"],c["assigned"]),
                cost_usd_per_useful=ratio(c["spend"]/1e9,c[f"useful{j}"]),
                useful_per_usd_bounds=[ratio(c[f"useful{j}"]+extra,c["spend"]/1e9)
                                       for extra in (0,c[f"unknown{j}"])]) for j in range(2)])
    return dict(by_arm=by_arm,paired_days=daily)


def displacement(days, labels, service, closed_through):
    """Private pair-level audit. service contains deduplicated decision dates across follow-up."""
    rows=[]
    for d in days:
        for offer in d.realized:
            key=offer.displaced
            date=d.batch.owner[0]
            when=Date.fromisoformat(date)
            age=(closed_through-when).days
            delay=(service[key]-when).days if key in service else None
            require(age>=0 and (delay is None or 0<=delay<=age))
            rows.append(dict(added=labels.get(offer.promoted,(None,None)),
                             lost=labels.get(key,(None,None)),delay=delay,
                             served=[True if delay is not None and delay<=k else False if age>=k else None
                                     for k in (7,28)]))
    return rows
