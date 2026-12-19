"""Separate, overlapping review dimensions and mature first-seen cohorts."""
from pathlib import Path

from paper_scout.coverage_operations import _durations, _ratio
from paper_scout.daily_budget import benchmark_attempts
from paper_scout.preliminary_pilot import readonly
from paper_scout.provider_budget import LIMIT, USD, _totals


def costs(path, day, reports):
    if not Path(path).is_file():
        return {}
    with readonly(path) as db:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"operational_provider_calls", "operational_provider_days"} <= tables:
            return {}
        row = db.execute("SELECT scout_router FROM operational_provider_days WHERE day=?", (str(day),)).fetchone()
        if not row:
            return {}
        used = _totals(db, day)
        disputed = {p for p, in db.execute(
            "SELECT DISTINCT provider FROM operational_provider_calls WHERE basis='disputed'")}
        usage = {p: dict(usd=used.get(p, 0)/USD if p != "openrouter" else row[0],
                         limit_usd=n/USD) for p, n in LIMIT.items()}
        for provider in disputed:
            if provider in usage:
                usage[provider]["usd"] = None
        result = dict(providers=usage, experimental_slots=benchmark_attempts(db, day))
        if "discovery_notes_v1" in tables:
            n, paid, unfinished = db.execute("""SELECT SUM(status='complete'),SUM(c.debit),
                  SUM(c.debit IS NULL OR c.basis NOT IN ('estimated','unsent'))
                  FROM discovery_notes_v1 n JOIN operational_provider_calls c USING(reference)
                  WHERE c.day=?""", (str(day),)).fetchone()
            result["pilot_completed"] = n or 0
            if n and not unfinished and "google" not in disputed:
                result["per_preliminary"] = paid/USD/n
        report = next((r for r in reports if r["day"] == str(day)), None)
        if not report or row[0] is None or report.get("openrouter_reported_usd") is None:
            if report and report.get("openrouter_reported_usd") is None:
                usage["openrouter"]["usd"] = None
            return result
        router = report["openrouter_reported_usd"]
        if abs(row[0]-router) > .00001:
            return result
        result["per_second"] = _ratio(router, report["dual"])
        count, total, unknown = db.execute("""SELECT COUNT(*), SUM(debit), SUM(basis NOT IN ('estimated','verified_carry'))
             FROM operational_provider_calls WHERE day=? AND provider='google' AND benchmark=0""",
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
                                       for status, _,stamp,_ in rows) if available else None
    recent = [(s, (snapshot-t).total_seconds()/3600, (stamp-t).total_seconds()/3600
               if stamp and t <= stamp <= snapshot else None, stamp is not None)
              for s,t,stamp,_ in rows if t and t <= snapshot and (snapshot.date()-t.date()).days < 7]
    cohorts = {}
    for h in (24, 48):
        cohort = [r for r in recent if r[1] >= h]
        cohorts[str(h)] = dict(papers=len(cohort),
                               reviewed=sum(delay is not None and delay <= h for _,_,delay,_ in cohort),
                               waiting=sum(s == "queued" and not done and age > h
                                           for s,age,_,done in cohort) if available else None,
                               unknown_time=sum(done and delay is None for _,_,delay,done in cohort))
    return dict(as_of=snapshot.isoformat(), discovered=len(rows), waiting=waiting,
                reviewed=reviewed, single=reviewed-independent, independent=independent,
                human_verified=0, scientific=coverage["completed"], promoted=coverage["promoted"],
                recent=len(recent), cohorts=cohorts, unclassified=sum(s == "details" for s,_,_,_ in recent),
                reviewed_delay=_durations([d for _,_,d,done in recent if done], "hours"),
                waiting_age=_durations([age for s,age,_,done in recent if s == "queued" and not done],
                                       "hours") if available else None,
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

    spend = []
    for name, row in money.get("providers", {}).items():
        amount, limit = row["usd"], row["limit_usd"]
        display = f"${amount:.3f} of ${limit:g} ({amount/limit:.1%})" if amount is not None else "unknown"
        spend.append(name.replace("openrouter", "OpenRouter").replace("openai", "OpenAI").replace("google", "Google")
                     + " " + display)
    a, b = data["cohorts"]["24"], data["cohorts"]["48"]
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
Within 48 hours · {part(b['reviewed'], b['papers'])}. Still queued beyond 48 hours · {part(b['waiting'], b['papers'])}.</p>
<p>Median and 90th percentile from discovery to recorded review · {delay(data['reviewed_delay'])}.
Elapsed time for papers still waiting · {delay(data['waiting_age'])}.</p>
<p class="note">These are current visible reviews. Dedicated pilot notes use completion time.
Existing scientific reviews use the recorded assessment time. Unknown times remain in the cohort denominator.
For {num(data['unclassified'])} recent papers, status is available only on the original card.
Queued counts by age are lower bounds where status is unavailable.</p>
<h3>Review costs on this UTC date</h3>
<p>Experimental slots including outstanding holds · {num(money.get('experimental_slots'))}.
Completed preliminary pilot notes started on this date · {num(money.get('pilot_completed'))}.</p>
<p>Per new preliminary review · {price('per_preliminary')}. Additional cost per independent scientific review ·
{price('per_second')}. Per completed scientific assessment · {price('per_assessment')}. Per scientific pass · {price('per_pass')}.</p>
<p>{" · ".join(spend) or "No current spending snapshot."}</p>
<p class="note">Provider utilization includes experiments and outstanding commitments. Direct provider charges are
conservative estimates. Scientific costs include unsuccessful calls. Existing notes add no inference cost.
A dash indicates missing or unreconciled measurements.</p></section>"""
