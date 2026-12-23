"""Separate, overlapping review dimensions and mature first-seen cohorts."""
from math import isfinite
from pathlib import Path

from paper_scout import tier_metrics, review_capacity
from paper_scout.coverage_operations import PROVIDERS, _durations, _ratio
from paper_scout.daily_budget import benchmark_attempts
from paper_scout.preliminary_pilot import readonly
from paper_scout import provider_suspension
from paper_scout.provider_budget import LIMIT, USD, _totals, allowance


def _headroom(provider, amount, disputed, held):
    """Public ceilings only. No account data or claims about endpoint health."""
    limit = allowance(provider) / USD
    if provider in disputed:
        amount, remaining, state = None, 0, "disputed"
    elif type(amount) not in (int, float) or not isfinite(amount) or amount < 0:
        amount, remaining, state = None, None, "unknown"
    else:
        remaining = max(0, round(limit - amount, 9))
        state = ("suspended" if provider_suspension.suspended(provider) else "includes holds" if provider in held
                 else "exhausted" if not remaining else "recorded")
    return dict(limit_usd=limit, usd=amount, remaining_usd=remaining, state=state)


def _preliminary(result, rows, disputed):
    """Include paid failures. Missing usage withholds the affected rate and the pooled rate."""
    completed = total = 0
    known = True
    by_provider = {}
    for provider, n, paid, unfinished in rows:
        if provider not in LIMIT:
            known = False
            continue
        settled = not unfinished and paid is not None and provider not in disputed
        known &= settled
        completed += n
        total += paid or 0
        by_provider[provider] = dict(completed=n, per_review_usd=paid/USD/n if n and settled else None)
    result.update(pilot_completed=completed, preliminary_providers=by_provider)
    if completed and known:
        result["per_preliminary"] = total/USD/completed


def costs(path, day, reports):
    if not Path(path).is_file():
        return {}
    with readonly(path) as db:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"operational_provider_calls", "operational_provider_days"} <= tables:
            return {}
        row = db.execute("SELECT scout_router FROM operational_provider_days WHERE day=?", (str(day),)).fetchone()
        # A discovery-only date has no new provider-day record. Carries,
        # outstanding commitments and completed historical studies still exist.
        if not row:
            row = (None,)
        used = _totals(db, day)
        disputed = {p for p, in db.execute(
            "SELECT DISTINCT provider FROM operational_provider_calls WHERE basis='disputed'")}
        held = {p for p, in db.execute("""SELECT DISTINCT provider FROM operational_provider_calls
             WHERE debit IS NULL OR (? BETWEEN day AND ended AND basis IN ('reserved','pending','legacy_unknown'))""",
                                        (str(day),))}
        report = next((r for r in reports if r["day"] == str(day)), None)
        router = report.get("openrouter_reported_usd") if report else None
        reconciled = row[0] is not None and router is not None and abs(row[0]-router) <= .00001
        usage = {p: _headroom(p, used.get(p, 0)/USD if p in used or row[0] is not None else None,
                              disputed, held) for p in LIMIT if p != "openrouter"}
        router_amount = row[0] if not report or reconciled else None
        if "router_development_v1" in tables:
            balance = db.execute("SELECT spent FROM operational_daily_budget WHERE day=?", (str(day),)).fetchone()
            if db.execute("SELECT 1 FROM router_development_v1 WHERE debit IS NULL").fetchone():
                held.add("openrouter")
            if router_amount is not None and balance and balance[0] >= router_amount:
                router_amount = balance[0]
            else:
                router_amount = None
        usage["openrouter"] = _headroom("openrouter", router_amount, disputed, held)
        result = dict(providers=usage, experimental_slots=benchmark_attempts(db, day))
        result["allocation"] = review_capacity.measure(db, tables, day, disputed)
        if "discovery_notes_v1" in tables:
            result["finished_on_date"], = db.execute("""SELECT count(*) FROM discovery_notes_v1
                WHERE status='complete' AND date(ended)=?""", (str(day),)).fetchone()
            rows = db.execute("""SELECT c.provider, SUM(n.status='complete'),SUM(c.debit),
                  SUM(c.debit IS NULL OR c.basis NOT IN ('estimated','unsent'))
                  FROM discovery_notes_v1 n JOIN operational_provider_calls c USING(reference)
                  WHERE c.day=? GROUP BY c.provider""", (str(day),))
            _preliminary(result, rows, disputed)
        if not reconciled or "openrouter" in disputed:
            return result
        result["per_second"] = _ratio(router, report["dual"])
        count, total, unknown = db.execute("""SELECT COUNT(*), SUM(debit), SUM(basis NOT IN ('estimated','verified_carry'))
             FROM operational_provider_calls WHERE day=? AND provider='google' AND benchmark=0 AND basis!='unsent'""",
             (str(day),)).fetchone()
        if "google" not in disputed and not unknown and count == report["providers"]["google"]["calls"]:
            science = (total or 0)/USD + router
            result.update(per_assessment=_ratio(science, report["completed"]),
                          per_pass=_ratio(science, report["promoted"]))
        return result


def metrics(rows, path, snapshot, coverage):
    available = coverage["queued"] is not None
    reviewed = sum(bool(r[2]) for r in rows)
    independent = sum(r[3] for r in rows)
    waiting = coverage["queued"] - sum(status == "queued" and stamp is not None
                                       for status, _,stamp,*_ in rows) if available else None
    recent = [(s, (snapshot-t).total_seconds()/3600, (stamp-t).total_seconds()/3600
               if stamp and t <= stamp <= snapshot else None, stamp is not None)
              for s,t,stamp,*_ in rows if t and t <= snapshot and (snapshot.date()-t.date()).days < 7]
    cohorts = {}
    for h in (24, 48, 72):
        cohort = [r for r in recent if r[1] >= h]
        cohorts[str(h)] = dict(papers=len(cohort),
                               reviewed=sum(delay is not None and delay <= h for _,_,delay,_ in cohort),
                               waiting=sum(s == "queued" and not done and age >= h
                                           for s,age,_,done in cohort) if available else None,
                               unknown_time=sum(done and delay is None for _,_,delay,done in cohort))
    return dict(as_of=snapshot.isoformat(), discovered=len(rows), waiting=waiting,
                reviewed=reviewed, single=reviewed-independent, independent=independent,
                human_verified=0, scientific=coverage["completed"], promoted=coverage["promoted"],
                recent=len(recent), cohorts=cohorts, unclassified=sum(s == "details" for s,_,_,_ in recent),
                reviewed_delay=_durations([d for _,_,d,done in recent if done], "hours"),
                waiting_age=_durations([age for s,age,_,done in recent if s == "queued" and not done],
                                       "hours") if available else None,
                subjects=tier_metrics.measure(rows, snapshot, available, coverage.get("daily", [])),
                costs=costs(path, snapshot.date(), coverage["operations"]["days"]))


def render_radar(data):
    if not data:
        return ""
    def num(x):
        return f"{x:,}" if x is not None else "—"

    def part(n, d):
        return f"{n:,} of {d:,} ({100*n/d:.1f}%)" if d and n is not None else "—"

    def delay(sample):
        if not sample or not sample["measured"]:
            return "—"
        return f'{sample["median"]:.1f} h / {sample["p90"]:.1f} h (n = {sample["measured"]:,})'

    money = data["costs"]
    def price(key):
        x = money.get(key)
        return "—" if x is None else f"${x:.4f}"

    spend, prices = [], []
    for name, label in PROVIDERS.items():
        row = money.get("providers", {}).get(name)
        if not row:
            continue
        amount, limit = row["usd"], row["limit_usd"]
        if row.get("state") == "suspended" or (amount is not None and not limit):
            display = "suspended" + (f" · ${amount:.3f} earlier holds and charges" if amount else "")
        else:
            display = f"${amount:.3f} of ${limit:g} ({amount/limit:.1%})" if amount is not None else "unknown"
            if row.get("remaining_usd") is not None:
                display += f" · ${row['remaining_usd']:.3f} remaining"
            if row.get("state") in ("disputed", "exhausted", "includes holds"):
                display += f" ({row['state']})"
        spend.append(f"{label} {display}")
        preliminary = money.get("preliminary_providers", {}).get(name)
        if preliminary:
            rate = preliminary["per_review_usd"]
            unit = "—" if rate is None else f"${rate:.4f}"
            prices.append(f'{label} {unit} per dedicated review ({num(preliminary["completed"])} complete)')
    a, b = data["cohorts"]["24"], data["cohorts"]["48"]
    c = data["cohorts"].get("72", {})
    return f"""<section id="radar"><h2><a href="radar.html">My Research Radar</a></h2>
<p>Among {num(data['discovered'])} distinct discoveries, {num(data['waiting'])} eligible papers have no visible Radar
review. Radar shows {num(data['reviewed'])} full AI reviews, including
{num(data['single'])} with a single reviewer and {num(data['independent'])} with two independent AI families.
Documented human verifications on Radar · {num(data['human_verified'])}.</p>
<p>The scientific gate has {num(data['scientific'])} completed assessments and {num(data['promoted'])} passes.
These counts overlap with AI reviews. A missing note can mean a source or version could not be confirmed.</p>
<h3>Recent discovery</h3>
<p>Of {num(data['recent'])} papers first seen over seven UTC dates, each measure includes only papers old enough
for that window. Recorded AI review within 24 hours · {part(a['reviewed'], a['papers'])}.
Within 48 hours · {part(b['reviewed'], b['papers'])}. Within 72 hours · {part(c.get('reviewed'), c.get('papers'))}.
Still queued at 48 hours or longer · {part(b['waiting'], b['papers'])}.</p>
<p>Median and 90th percentile from discovery to recorded review · {delay(data['reviewed_delay'])}.
Elapsed time for papers still waiting · {delay(data['waiting_age'])}.</p>
<p class="note">These are current visible reviews. Dedicated preliminary notes use completion time.
Existing scientific reviews use the recorded assessment time. Unknown times remain in the cohort denominator.
For {num(data['unclassified'])} recent papers, status is available only on the original card.
Queued counts by age are lower bounds where status is unavailable.</p>
{tier_metrics.render(data.get('subjects'))}
<h3>Review costs on this UTC date</h3>
<p>Preliminary and experimental slots including outstanding holds · {num(money.get('experimental_slots'))}.
Completed dedicated reviews started on this date · {num(money.get('pilot_completed'))}.
Dedicated reviews finished on this date · {num(money.get('finished_on_date'))}. Both include private pilots.</p>
<p>Per new preliminary review · {price('per_preliminary')}. Additional cost per independent scientific review ·
{price('per_second')}. Per completed scientific assessment · {price('per_assessment')}. Per scientific pass · {price('per_pass')}.</p>
<p>{" · ".join(prices) or "No provider-specific preliminary review costs recorded."}</p>
<p>{"<br>".join(spend) or "No current spending snapshot."}</p>
{review_capacity.render(money.get("allocation", {}))}
<p class="note">Provider utilization includes experiments and outstanding commitments. Direct provider charges are
conservative estimates. Scientific costs include unsuccessful calls. Existing notes add no inference cost.
Remaining dollars use Paper Scout limits. They cannot establish provider availability.
A dash indicates missing or unreconciled measurements.</p></section>"""
