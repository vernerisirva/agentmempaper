"""Subject-level timing for currently visible, deduplicated Radar papers."""
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
import re

from paper_scout.coverage_operations import COMPLETED, DISCOVERY_DAYS, _durations, _fmt, _row
from paper_scout.subject_tiers import is_fresh


_DETAIL = re.compile(r"(?:(?:deep-research|engram|computer-vision)/)?papers/[\w.-]+\.html")
_PRELIMINARY = ("pilot", "preliminary")
_LABELS = {"1": "Core PhD", "2": "Closely related", "3": "Broader research"}


@dataclass(frozen=True)
class _Paper:
    status: str
    seen: datetime | None
    review: datetime | None
    source: str | None
    science: datetime | None
    publication: str
    detail: str | None
    age: float | None
    delay: float | None


def _observation(row, snapshot):
    status, seen, review, _, _, published, detail, *extra = row
    source = extra[0] if extra else None
    science = extra[1] if len(extra) > 1 and status in COMPLETED else None

    def valid(t):
        if isinstance(t, datetime) and t.utcoffset() is not None and t <= snapshot:
            return t.astimezone(UTC)

    seen, review, science = valid(seen), valid(review), valid(science)
    if not isinstance(detail, str) or not _DETAIL.fullmatch(detail):
        detail = None
    publication = "undated"
    try:
        original = date.fromisoformat(published)
    except (TypeError, ValueError):
        original = None
    if seen and original and original <= seen.date():
        publication = "fresh" if is_fresh({"published": published}, seen.date()) else "historical"
    age = (snapshot - seen).total_seconds() / 3600 if seen else None
    delay = (review - seen).total_seconds() / 3600 if seen and review and seen <= review else None
    return _Paper(status, seen, review, source, science, publication, detail, age, delay)


def _windows(recent, available):
    """Keep waiting, late, untimed and unknown-status discoveries in each denominator."""
    windows = {}
    for hours in (24, 48, 72):
        mature = [p for p in recent if p.age >= hours]
        on_time = [p for p in mature if p.delay is not None and p.delay <= hours]
        windows[str(hours)] = dict(
            papers=len(mature), reviewed=len(on_time),
            preliminary=sum(p.source in _PRELIMINARY for p in on_time),
            waiting=sum(p.status == "queued" and not p.review for p in mature) if available else None,
            unknown_time=sum(p.review is not None and p.delay is None for p in mature))
    return windows


def _summary(papers, days, available):
    recent = [p for p in papers if p.seen and p.seen.date() >= days[0]]
    queued = [p for p in papers if p.status == "queued"]
    waiting = [p for p in queued if not p.review]
    oldest = min((p for p in waiting if p.seen), key=lambda p: (p.seen, p.detail or ""), default=None)
    daily = []
    for day in days:
        arrivals = [p for p in recent if p.seen.date() == day]
        reviewed = [p for p in papers if p.review and p.review.date() == day]
        daily.append(dict(
            day=day.isoformat(), arrivals=len(arrivals),
            fresh=sum(p.publication == "fresh" for p in arrivals),
            historical=sum(p.publication == "historical" for p in arrivals),
            undated=sum(p.publication == "undated" for p in arrivals),
            reviewed=len(reviewed), pilot=sum(p.source == "pilot" for p in reviewed),
            recurring=sum(p.source == "preliminary" for p in reviewed),
            preliminary=sum(p.source in _PRELIMINARY for p in reviewed),
            scientific=sum(p.science is not None and p.science.date() == day for p in papers)))
    week = {k: sum(row[k] for row in daily) for k in daily[0] if k != "day"}
    return dict(papers=len(papers), daily=daily, week=week,
                unknown_discovery=sum(not p.seen for p in papers),
                unclassified=sum(p.status == "details" for p in papers),
                science_waiting=len(queued) if available else None,
                waiting=len(waiting) if available else None,
                waiting_age=_durations([p.age for p in waiting], "hours") if available else None,
                oldest=dict(hours=round(oldest.age, 2), detail=oldest.detail) if available and oldest else None,
                reviewed_delay=_durations([p.delay for p in recent if p.review], "hours"),
                cohorts=_windows(recent, available),
                fresh_cohorts=_windows([p for p in recent if p.publication == "fresh"], available),
                historical_cohorts=_windows([p for p in recent if p.publication == "historical"], available))


def measure(rows, snapshot, available, flows):
    """Calculate publication age at discovery, never reclassifying the same cohort tomorrow."""
    snapshot = snapshot.astimezone(UTC)
    days = [snapshot.date() - timedelta(days=i) for i in reversed(range(DISCOVERY_DAYS))]
    groups = {k: [] for k in _LABELS}
    for row in rows:
        if len(row) >= 7 and type(row[4]) is int and str(row[4]) in groups:
            groups[str(row[4])].append(_observation(row, snapshot))
    if not any(groups.values()):
        return {}
    # Only use directly observed queue movements. A difference of closing
    # totals can include eligibility and hold changes between invocations.
    history = {r["day"]: r for r in flows}
    traffic = []
    for day in days:
        flow = history.get(day.isoformat(), {})
        traffic.append(dict(day=day.isoformat(), arrivals=flow.get("queue_arrivals"),
                            departures=flow.get("departures"), closing=flow.get("queued")))
    return dict(tiers={key: _summary(group, days, available) for key, group in groups.items()},
                traffic=traffic, unknown_tier=len(rows)-sum(map(len, groups.values())))


def _fraction(n, total):
    return f"{n:,}/{total:,} ({100*n/total:.1f}%)" if total and n is not None else "—"


def _table(label, headings, body):
    columns = "".join(f'<th scope="col">{s}</th>' for s in headings)
    return (f'<div class="scroll bounded" tabindex="0"><table aria-label="{label}">'
            f'<thead><tr>{columns}</tr></thead><tbody>{"".join(body)}</tbody></table></div>')


def _tails(sample):
    if not sample or not sample["measured"]:
        return "—"
    return f'{sample["median"]:,.1f} / {sample["p90"]:,.1f} h ({sample["measured"]:,})'


def render(data):
    if not data:
        return ""
    tiers = data["tiers"]
    core = tiers["1"]["fresh_cohorts"]["48"]
    related = tiers["2"]["fresh_cohorts"]["72"]
    weekly, queues, windows, daily = [], [], [], []
    week_keys = ("arrivals", "fresh", "historical", "undated", "pilot", "recurring", "reviewed", "scientific")
    headings = ("First seen", "Fresh", "Older", "Date unclear", "Pilot", "Recurring", "Any AI", "Science")
    for tier, name in _LABELS.items():
        row = tiers[tier]
        label = f"Tier {tier} · {name}"
        weekly.append(_row(label, [_fmt(row["week"][k]) for k in week_keys]))
        for day in reversed(row["daily"]):
            daily.append(_row(f'{day["day"]} · T{tier}', [_fmt(day[k]) for k in week_keys]))
        oldest = row["oldest"]
        age = f'{oldest["hours"]:,.1f} h' if oldest else "—"
        if oldest and oldest["detail"] and _DETAIL.fullmatch(oldest["detail"]):
            age = f'<a href="{oldest["detail"]}">{age}</a>'
        queues.append(_row(f"Tier {tier}", [_fmt(row["papers"]), _fmt(row["science_waiting"]),
                            _fmt(row["waiting"]), _tails(row["waiting_age"]), age,
                            _tails(row["reviewed_delay"]), _fmt(row["unclassified"])]))
        for field, lane in (("cohorts", "All"), ("fresh_cohorts", "Fresh"), ("historical_cohorts", "Older")):
            checks = row[field]
            rates = [_fraction(checks[str(h)][key], checks[str(h)]["papers"])
                     for key in ("preliminary", "reviewed") for h in (24, 48, 72)]
            windows.append(_row(f"Tier {tier} · {lane}", rates))
    traffic = [_row(r["day"], [_fmt(r[k]) for k in ("arrivals", "departures", "closing")])
               for r in reversed(data["traffic"])]
    return f"""<h3 id="subject-tiers">Research subject tiers</h3>
<p><strong>Tier 1 scientific priority</strong> · Eligible core PhD papers in the recent queue published within seven UTC dates of discovery
get an earlier turn during their first 48 hours. After deferred second reviews, one in three recent and trending
nominations favors the earliest deadline. A second favors Tier 1 papers waiting 24 hours or more. Unused slots flow
to other research. One in four paid turns still favors the oldest historical work.</p>
<p class="note">Selection changes the order only. It cannot grant a scientific pass. The figures below include earlier policies.
A dedicated preliminary note and a completed scientific assessment are separate outcomes.</p>
<p>Fresh Tier 1 papers with a dedicated preliminary review within 48 hours ·
<strong>{_fraction(core["preliminary"], core["papers"])}</strong>.
With any visible AI review · {_fraction(core["reviewed"], core["papers"])}.
Fresh Tier 2 papers with a dedicated review within 72 hours · {_fraction(related["preliminary"], related["papers"])}.</p>
<p class="note">The Tier 1 goal is 90% of eligible manuscripts with useful reviews. These rates use all discoveries old
enough for each window. They cannot establish eligibility or usefulness. Subject tiers guide processing.
The five reading priorities describe reading interest separately.</p>
{_table("Seven dates by subject tier", ("Last 7 UTC dates", *headings), weekly)}
<p class="note">The current UTC date is partial. Fresh papers were published on the discovery date or six dates before it.
Older papers include backfill. Pilot and recurring notes are included in Any AI, alongside visible reviews from scientific
work. Science uses the start of the completed assessment. These overlapping counts describe cards visible now.</p>
{_table("Outstanding work by subject tier", ("Subject", "Papers", "Science queue", "Awaiting AI", "Waiting p50 / p90 (n)", "Oldest wait", "AI delay p50 / p90 (n)", "Status unclear"), queues)}
<p class="note">Waiting age covers all dated papers still queued without visible AI notes. The oldest measured
wait links to its card. Review delay covers the last seven discovery dates. Unknown statuses can make queue
counts lower bounds. Papers with unknown subject tier · {data["unknown_tier"]:,}.</p>
<details><summary>Review deadlines and daily activity by tier</summary>
<p>Each denominator retains papers still waiting and those with unknown outcomes. Each time window
includes only first sightings with that much follow-up in the last seven UTC dates. A dash means unavailable.</p>
{_table("Mature cohorts by subject tier", ("Discovery", "Dedicated 24 h", "Dedicated 48 h", "Dedicated 72 h", "Any AI 24 h", "Any AI 48 h", "Any AI 72 h"), windows)}
{_table("Daily activity by subject tier", ("UTC date", *headings), daily)}
<p>Scientific queue movements across all tiers. Departures can include changes in eligibility.
Missing measurements remain unknown.</p>
{_table("Observed scientific queue movements", ("UTC date", "Entered", "Left", "Last observed"), traffic)}
</details>"""
