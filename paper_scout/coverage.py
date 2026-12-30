"""Public, aggregate-only coverage from dated observations and the current feed."""
from __future__ import annotations

from calendar import month_name, monthrange
from collections import Counter, defaultdict
from contextlib import closing
from datetime import date, timedelta
from html import escape
import json
from math import ceil, sqrt
from pathlib import Path
import sqlite3
from statistics import mean, stdev
from string import Template

from paper_scout.history import START, MATURE_DAYS
from paper_scout.coverage_operations import COMPLETED, latency, operations, render_latency, render_operations
from paper_scout.workload import experimental
from paper_scout import deadlines, expiry, workflow_history, coverage_stock

DAY = timedelta(days=1)
WINDOW = 14


def count(value):
    return value if type(value) is int and value >= 0 else None


def flow_reports(folder, today):
    reports = []
    for path in folder.glob("discovery-flow-*.json"):
        try:
            row = json.loads(path.read_text())
            stamp = row["as_of_utc"]
            if date.fromisoformat(stamp[:10]) <= today:
                reports.append(row)
        except (ValueError, KeyError, TypeError):
            continue
    return sorted(reports, key=lambda x:x["as_of_utc"])


def observed_days(reports):
    """Use one observation per date. Never sum overlapping seven- and thirty-day windows."""
    days = {}
    for flow in reports:
        if experimental(flow):
            continue
        scans = flow.get("arxiv_days")
        if not isinstance(scans, list):
            continue
        for query in scans:
            if not isinstance(query,dict):
                continue
            key = query.get("route", "")
            try:
                submitted = date.fromisoformat(key)
            except (TypeError, ValueError):
                continue
            if submitted < START or key > flow["as_of_utc"][:10]:
                continue
            n = count(query.get("retrieved_unique"))
            eligible = count(query.get("relevant_unique"))
            complete = (n is not None and n == count(query.get("available")) == count(query.get("screened"))
                        and count(query.get("raw")) == n
                        and eligible is not None and eligible <= n and not query.get("error")
                        and not query.get("incomplete", True) and not query.get("capped"))
            prior = days.get(key)
            if (not complete and prior and prior["complete"]
                    and date.fromisoformat(prior["checked"]) >= submitted + MATURE_DAYS * DAY):
                continue  # A failed refresh cannot erase a verified mature scan.
            days[key] = dict(complete=complete, retrieved=n, eligible=eligible if complete else None,
                             added=None, known=None, origin="rolling", checked=flow["as_of_utc"][:10])
    return days


def read_private(path, observations):
    """Only numeric aggregates and calendar dates cross the publication boundary."""
    attempts = {}
    revision = None
    if not Path(path).is_file():
        return attempts, revision
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if "arxiv_scan_days" in tables:
            for day,stamp,ok,n,eligible,added,tries in db.execute(
                    "SELECT day,checked_at,complete,retrieved,eligible,added,attempts FROM arxiv_scan_days"):
                prior = observations.get(day)
                if (not ok and prior and prior["complete"]
                        and date.fromisoformat(prior["checked"]) >= date.fromisoformat(day) + MATURE_DAYS * DAY):
                    continue
                observations[day] = dict(complete=bool(ok), retrieved=n, eligible=eligible, added=added,
                    known=eligible-added if ok else None, origin="recovery", checked=stamp[:10])
                if not ok and count(tries):
                    observations[day]["attempts"] = tries
        if "arxiv_gap_checks" in tables:
            for day, stamp, ok, n, eligible, added in db.execute(
                    "SELECT day,checked,complete,retrieved,eligible,added FROM arxiv_gap_checks ORDER BY checked"):
                previous = observations.get(day, {})
                if previous.get("checked", "") > stamp or (not ok and previous.get("complete")
                                                           and previous.get("retrieved")):
                    continue
                observations[day] = dict(complete=bool(ok), retrieved=n, eligible=eligible, added=added,
                    known=eligible-added if ok else None, origin="recovery", checked=stamp)
        if "attempts" in {r[1] for r in db.execute("PRAGMA table_info(operational_daily_budget)")}:
            attempts = dict(db.execute("SELECT day,attempts FROM operational_daily_budget"))
        if "arxiv_revision_runs" in tables:
            row = db.execute("""SELECT substr(checked_at,1,10),examined,eligible,added,refreshed,capped,error IS NOT NULL
                              FROM arxiv_revision_runs ORDER BY checked_at DESC LIMIT 1""").fetchone()
            if row:
                revision = dict(zip(("day","examined","eligible","added","refreshed","capped","error"), row))
    return attempts, revision


def calendar(observations, today):
    """Every month from the start of the recovery to the current one."""
    months = []
    for index in range(START.year*12, today.year*12 + today.month):
        year, month, days = index//12, index%12 + 1, []
        for number in range(1, monthrange(year,month)[1]+1):
            d = date(year,month,number)
            obs = observations.get(d.isoformat()) if d <= today else None
            if obs:
                state = "scanned" if obs["complete"] else "incomplete"
            else:
                state = "future" if d > today else "unscanned"
            days.append(dict(day=d.isoformat(), state=state, **(obs or {})))
        ok = [d for d in days if d["state"] == "scanned"]
        recovery = [d for d in ok if d["origin"] == "recovery"]
        totals = {s:sum(d["state"] == s for d in days) for s in ("scanned","incomplete","unscanned","future")}
        for source, keys in ((ok, ("retrieved","eligible")), (recovery, ("added","known"))):
            for key in keys:
                totals[key] = sum(d[key] for d in source) if source else None
        months.append(dict(year=year, month=month, days=days, recovery_days=len(recovery), **totals))
    return months


def daily(reports, ledger):
    """Sum unique run attempts. Compare consecutive closing observations, including expiry."""
    latest, arrivals, discoveries, completions, attempts = {}, Counter(), Counter(), Counter(), Counter()
    seen = set()
    entries, exits = Counter(), Counter()
    for flow in reports:
        if experimental(flow):
            continue
        day = flow["as_of_utc"][:10]
        key = (flow.get("run_id",flow["as_of_utc"]), flow.get("attempt"))
        if key in seen:
            continue
        seen.add(key)
        latest[day] = count(flow.get("backlog_after"))
        for counts, field in ((discoveries,"newly_discovered_unique"), (arrivals,"new_assessment_eligible"),
                              (entries,"queue_arrivals"), (exits,"queue_departures"),
                              (completions,"completed_assessments"),
                              (attempts,"attempted_assessments")):
            n = count(flow.get(field))
            if n is None or counts.get(day,0) is None:
                counts[day] = None
            else:
                counts[day] += n
    result = []
    for day, end in sorted(latest.items()):
        prior = latest.get((date.fromisoformat(day)-DAY).isoformat())
        net = end-prior if prior is not None and end is not None else None
        used = count(ledger.get(day))
        reconciled = (used is not None and used == attempts[day] and completions[day] is not None
                      and completions[day] <= used)
        result.append(dict(day=day, queued=end, growth=net, arrivals=arrivals[day], discovered=discoveries[day],
                           queue_arrivals=entries[day], departures=exits[day],
                           attempts=attempts[day], budget_debits=used, completed=completions[day], reconciled=reconciled))
    return result


def estimate(series, today, queued):
    """Require consecutive closed UTC days and sustained evidence of net scientific progress."""
    if queued is None:
        return None, "Current queue unavailable"
    closed = {r["day"]:r for r in series}
    rates = []
    for offset in range(1, WINDOW+1):
        row = closed.get((today-offset*DAY).isoformat())
        if not row or not row["reconciled"] or any(row[k] is None for k in ("growth","arrivals","completed")):
            return None, "Need 14 consecutive complete UTC days with reconciled attempts"
        # Cooldowns and holds can shrink the queue without any scientific completions.
        rates.append(min(-row["growth"], row["completed"]-row["arrivals"]))
    rate = mean(rates)
    if rate <= 0:
        return None, "No sustained net decrease"
    if rate <= 2.16 * stdev(rates) / sqrt(WINDOW):
        return None, "Daily changes are too variable"
    return ceil(queued/rate), "At the trailing 14-day pace, if arrivals and throughput stay similar"


def measure(entries, path, today, reports, queue_available, metrics_folder=None, *, snapshot=None):
    observations = observed_days(reports)
    ledger, revision = read_private(path, observations)
    history = daily(reports,ledger)
    statuses = Counter(e["status_key"] for e in entries)
    lanes = Counter(e.get("queue") for e in entries if e["status_key"] == "queued")
    available = queue_available and all(lane in ("recent", "backlog") for lane in lanes)
    queue = statuses["queued"] if available else None
    eta, reason = estimate(history, today, queue)
    completed = (entry for entry in entries if entry["status_key"] in COMPLETED)
    discovery = next((count(f["discovered_total"]) for f in reversed(reports)
                      if not experimental(f) and "discovered_total" in f), None)
    return dict(inventory=coverage_stock.inventory(entries, history, today, available, discovery),
                as_of_utc=today.isoformat(), months=calendar(observations,today), notices=expiry.notices(today),
                operations=operations(history, today, completed, metrics_folder),
                latency=latency(entries, today, available, snapshot),
                daily=history, revisions=revision, papers=len(entries), promoted=statuses["screened"],
                completed=sum(statuses[k] for k in COMPLETED), held=statuses["held"] if available else None,
                revised=statuses["revised"],
                queued=queue, recent=lanes["recent"] if available else None,
                historical=lanes["backlog"] if available else None, clearance_days=eta, estimate_note=reason)


def number(n):
    return "—" if n is None else f"{n:,}"


def render(data, navigation):
    months = data["months"]
    grids, rows = defaultdict(list), defaultdict(list)
    pending = []
    for m in months:
        label, year = month_name[m["month"]], m["year"]
        cells = []
        for d in m["days"]:
            caption = f'{d["day"]} · {d["state"]}'
            if "checked" in d:
                caption += f' · {d["origin"]} · checked {d["checked"]} · {number(d["retrieved"])} retrieved'
                if d.get("attempts") and not d["complete"]:
                    tries = d["attempts"]
                    caption += f' · {tries} {"attempt" if tries == 1 else "attempts"}'
                    pending.append(d)
                if d["complete"]:
                    caption += f' · {number(d["eligible"])} eligible'
                    if d["added"] is not None:
                        caption += f' · {d["added"]} new · {d["known"]} known'
            cells.append(f'<button class="{d["state"]}" aria-label="{escape(caption)}" title="{escape(caption)}">{int(d["day"][-2:])}</button>')
        grids[year].append(f'<div class="month"><b>{label[:3]}</b>{"".join(cells)}</div>')
        values = "".join(f"<td>{number(m[k])}</td>" for k in (
            "scanned","incomplete","unscanned","retrieved","eligible","recovery_days","added","known"))
        rows[year].append(f'<tr><th scope="row">{label} {year}</th>{values}</tr>')
    years = sorted(rows, reverse=True)  # The current year comes first.
    grid = "".join(f'<details open><summary>{y}</summary>{"".join(grids[y])}</details>' for y in years)
    retries = ""
    if pending:
        repeated = sum(d["attempts"] >= 2 for d in pending)
        dates = "".join(f'<li>{escape(d["day"])} · {d["attempts"]} '
                        f'{"attempt" if d["attempts"] == 1 else "attempts"} · last checked {escape(d["checked"])}</li>'
                        for d in sorted(pending, key=lambda row: (-row["attempts"], row["day"])))
        retries = (f'<details><summary>Submission dates awaiting retry ({len(pending)}) · '
                   f'Repeated failures ({repeated})</summary><ul>{dates}</ul>'
                   '<p class="note">Recovery retries incomplete days. Dates with two or more incomplete '
                   'attempts appear first. Repeated failures can delay the next attempt.</p></details>')
    daily_rows = []
    recent = data["daily"][-30:]
    peak = max([1] + [r[k] or 0 for r in recent for k in ("arrivals", "completed")])

    def bar(key, value):
        return f'<td class="{key}" style="--width:{(value or 0)*100/peak:.2f}%">{number(value)}</td>'

    for r in reversed(recent):
        used = number(r["attempts"]) + ("*" if not r["reconciled"] else "")
        growth = "—" if r["growth"] is None else f'{r["growth"]:+,}'
        daily_rows.append(f'<tr><th scope="row">{r["day"]}</th>{bar("arrivals", r["arrivals"])}'
                          f'{bar("completed", r["completed"])}'
                          f'<td>{used}</td><td>{number(r["budget_debits"])}</td><td>{number(r["discovered"])}</td>'
                          f'<td>{number(r["queued"])}</td><td>{growth}</td></tr>')
    revision = data["revisions"]
    update = "No revision sweep recorded."
    if revision:
        update = f'Latest sweep on {revision["day"]} UTC. '
        if revision["error"]:
            if revision["examined"] is not None:
                update += (f'Partial sweep. {revision["examined"]:,} older updates checked, '
                           f'{revision["added"]:,} papers added and {revision["refreshed"]:,} records refreshed. ')
            else:
                update += "No verified result. "
            update += "The next recovery will try an overlapping lookup."
        else:
            update += (f'{revision["examined"]:,} older updates checked, {revision["eligible"]:,} eligible, '
                       f'{revision["added"]:,} new papers and {revision["refreshed"]:,} metadata records refreshed.')
            if revision["capped"]:
                update += " The page limit was reached. Additional revisions may exist."
    metrics = {k:number(data[k]) for k in ("recent","historical","queued","completed","promoted","held","revised")}
    totals = {k:sum(m[k] for m in months) for k in ("scanned","incomplete","unscanned","future")}
    eta = "No estimate" if data["clearance_days"] is None else f'About {data["clearance_days"]:,} days'
    template = Template((Path(__file__).parent/"templates/coverage.html").read_text())
    from paper_scout.radar_metrics import render_radar
    return template.substitute(navigation=navigation, asof=data["as_of_utc"], grids=grid, retries=retries,
        notices=expiry.render(data["notices"]),
        workflow_history=workflow_history.render(data.get("workflow_history")),
        radar=coverage_stock.render(data) + deadlines.render(data) + render_radar(data.get("radar")),
        rows="".join(row for y in years for row in rows[y]),
        daily="".join(daily_rows) or '<tr><td colspan="8">No daily reports available</td></tr>',
        **render_operations(data["operations"]), **render_latency(data["latency"]),
        update=escape(update), eta=eta, reason=escape(data["estimate_note"]), **metrics, **totals)


def publish(root, entries, state_path, today, navigation, queue_available, *, snapshot=None, observations=None):
    folder = Path("reports/paper_scout")
    reports = flow_reports(folder,today)
    data = measure(entries,state_path,today,reports,queue_available,folder,snapshot=snapshot)
    data["workflow_history"] = workflow_history.load(folder / "workflow-history.json")
    if observations is not None and snapshot:
        from paper_scout.radar_metrics import metrics
        data["radar"] = metrics(observations, state_path, snapshot, data)
        data["deadlines"] = deadlines.measure(entries, observations, snapshot, folder, reports, state_path)
    (root/"data").mkdir(parents=True, exist_ok=True)
    (root/"data/coverage.json").write_text(json.dumps(data,indent=2)+"\n")
    (root/"coverage.html").write_text(render(data,navigation), encoding="utf-8")
