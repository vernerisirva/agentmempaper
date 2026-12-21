"""Link discovery nominations to bounded walks and visible scientific outcomes."""
from collections import Counter, defaultdict
from datetime import UTC, datetime, time, timedelta
from hashlib import sha256
import json
import sqlite3
from contextlib import closing
from pathlib import Path

from paper_scout.coverage_operations import _time, COMPLETED
from paper_scout.subject_tiers import is_fresh
from paper_scout.workload import experimental, scientific_origin


def tokens(keys):
    """Do not publish names, titles, URLs or a private cross-track alias map."""
    return sorted({sha256(k.encode()).hexdigest() for k in keys
                   if isinstance(k, str) and k.startswith(("canonical:", "doi:", "arxiv:",
                                                         "openalex:", "semantic_scholar:"))})


def record(path, snapshot):
    """Persist only private queue nominations, under the existing discovery writer."""
    if not snapshot.get("deadline_pool"):
        return
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS deadline_pool_v1(
            token TEXT NOT NULL, nominated_at TEXT NOT NULL,
            PRIMARY KEY(token, nominated_at)) WITHOUT ROWID""")
        db.executemany("INSERT OR IGNORE INTO deadline_pool_v1 VALUES (?,?)",
                       ((key, snapshot["at"]) for group in snapshot["deadline_pool"] for key in group))


def pool_start(path):
    """When private deadline-pool records began. A paper first seen earlier cannot have
    a complete first-24-hour pool record, so it is left out of that measurement."""
    if not path or not Path(path).is_file():
        return None
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("PRAGMA table_info(deadline_pool_v1)").fetchone():
            return None
        # Correct only while nothing prunes deadline_pool_v1: pruning would turn this into
        # the oldest retained record and overstate pool coverage.
        (first,) = db.execute("SELECT MIN(nominated_at) FROM deadline_pool_v1").fetchone()
    return _time(first)


def events(folder, snapshot, path=None):
    nominations, walks, failures = (defaultdict(set) for _ in range(3))
    start = snapshot.date() - timedelta(days=6)
    if path and Path(path).is_file():
        with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            if db.execute("PRAGMA table_info(deadline_pool_v1)").fetchone():
                for key, raw in db.execute("SELECT token,nominated_at FROM deadline_pool_v1 WHERE nominated_at>=?",
                                           (start.isoformat(),)):
                    stamp = _time(raw)
                    if stamp and stamp <= snapshot:
                        nominations[key].add(stamp)
    # Legacy reports retain canonical IDs of walk nominees only. No ranking
    # inference from an absent report, a title match, or a later assessment.
    for path in folder.glob("operational-metrics-*.json"):
        suffix = path.stem.removeprefix("operational-metrics-")
        if not start.isoformat() <= suffix[:10] <= snapshot.date().isoformat():
            continue
        try:
            run = json.loads(path.read_text())
            stamp = _time(run["started_at"])
            if (experimental(run) or not stamp or stamp > snapshot
                    or stamp.date().isoformat() != suffix[:10]
                    or run["budget"]["reservation_day_utc"] != suffix[:10]):
                continue
            if run.get("origin") and scientific_origin(run["origin"], suffix[11:])["purpose"] == "unknown":
                continue
            for track in run["selection"]["tracks"].values():
                for candidate in track["nominated"]:
                    key, = tokens(["canonical:" + candidate["canonical_id"]])
                    walks[key].add(stamp)
                for skip in track.get("skipped_before_model", ()):
                    key, = tokens(["canonical:" + skip["canonical_id"]])
                    failures[key].add(stamp)
        except (OSError, KeyError, TypeError, ValueError, AttributeError):
            continue
    return nominations, walks, failures


def measure(entries, observations, snapshot, folder, flows, path=None):
    nomination, walk, failure = events(folder, snapshot, path)
    since = pool_start(path)
    cohorts = {k: Counter() for k in ("fresh", "historical", "undated")}
    queues, misses = Counter(), Counter()
    for entry, obs in zip(entries, observations, strict=True):
        if len(obs) < 9 or not entry.get("radar_key"):
            continue
        status, seen, review, _, tier, published, _, origin, *_ = obs
        if status == "queued":
            if entry.get("recovery"):
                lane = "recovery"
            elif entry.get("queue") == "backlog":
                lane = "core_history" if tier == 1 else "other_history"
            elif entry.get("queue") == "recent":
                lane = "core_recent" if tier == 1 else "other_recent"
            else:
                lane = "unknown"
            queues[lane] += 1
        if tier != 1 or not seen or seen > snapshot or (snapshot.date()-seen.date()).days >= 7:
            continue
        fresh = is_fresh({"published": published}, seen.date())
        group = "fresh" if fresh else "historical" if published and published <= seen.date().isoformat() else "undated"
        row = cohorts[group]
        keys = tokens([*entry.get("radar_aliases", ()), "canonical:" + entry["radar_key"]])
        age = (snapshot - seen).total_seconds() / 3600

        def within(events, hours):
            return any(seen <= stamp <= seen + timedelta(hours=hours)
                       for k in keys for stamp in events.get(k, ()))

        science = obs[8]
        completed = (status in COMPLETED and science is not None and science.utcoffset() is not None
                     and seen <= science <= snapshot)
        visible = completed and origin == "production" and review and seen <= review <= snapshot
        if age >= 24:
            row["mature24"] += 1
            row["pool24"] += within(nomination, 24)
            if since and seen >= since:
                row["pool_mature24"] += 1
                row["pool_since24"] += within(nomination, 24)
            row["walk24"] += within(walk, 24)
            row["either24"] += within(nomination, 24) or within(walk, 24)
        if age >= 48:
            row["mature48"] += 1
            if visible and review <= seen + timedelta(hours=48):
                row["visible48"] += 1
            if completed and science <= seen + timedelta(hours=48):
                row["science48"] += 1
            elif fresh:
                if completed:
                    misses["late"] += 1
                elif within(failure, 48):
                    misses["pre_model"] += 1
                elif within(walk, 48):
                    misses["walk"] += 1
                elif within(nomination, 48):
                    misses["pool"] += 1
                else:
                    misses["unknown"] += 1
        elif fresh and status == "queued" and age >= 36:
            row["due12"] += 1
    movement = defaultdict(Counter)
    reported = set()
    for flow in flows:
        if not isinstance(flow, dict) or not isinstance(flow.get("origin", {}), dict):
            continue
        end = _time(flow.get("as_of_utc"))
        if not end or end > snapshot or (snapshot.date()-end.date()).days >= 7 or experimental(flow):
            continue
        identity = (str(flow.get("run_id",flow["as_of_utc"])), str(flow.get("attempt")))
        if identity in reported:
            continue
        reported.add(identity)
        purpose = flow.get("origin", {}).get("purpose")
        key = purpose if purpose in ("science", "recovery", "discovery", "backfill") else "unknown"
        if key == "backfill" and flow.get("history_only") is True:
            key = "history"
        if all(type(flow.get(k)) is int for k in ("queue_arrivals", "queue_departures")):
            movement[key].update(entered=flow["queue_arrivals"], exited=flow["queue_departures"], reports=1)
    return dict(pool_recorded=bool(nomination), pool_since=since.isoformat() if since else None, cohorts=cohorts, queues=queues, misses=misses, movement=dict(movement))


def _nominal_start(r):
    """The intended creation time of a normal first attempt: the clock's 05:00 Stockholm
    target, or 03:37 UTC for the fallback cron, on the run's UTC date."""
    created = _time(r["created_at"])
    if not created:
        return None, None
    if r["event"] == "clock":
        from paper_scout.daily_run import target_on
        return created, target_on(created.date())
    return created, datetime.combine(created.date(), time(3, 37), UTC)


def normal_start_timing(history):
    """Creation delay of normal daily first attempts, separating the clock from the cron.

    A successful run whose scout job skipped stood down (the day's normal run was already
    complete, or a waiting clock owned the start). It is counted apart and never as a
    scientific success. A failed claim job also skips the scout job, but counts as a
    failed run.
    """
    runs = [r for r in (history or {}).get("runs", []) if r["workflow"] == "paper-scout.yml"
            and r["event"] in ("schedule", "clock") and r["attempt"] == 1 and r["created_at"][:10] >= "2026-12-21"]
    if not runs:
        return "No normal daily first attempts recorded yet."
    from paper_scout.workflow_history import OUTCOMES
    stood_down = [r for r in runs if r.get("job") == "skipped" and r["result"] == "success"]
    worked = [r for r in runs if r not in stood_down]
    closed = [r for r in worked if r["result"] in OUTCOMES]
    ok = sum(r["result"] == "success" for r in closed)
    clock = sum(r["event"] == "clock" for r in worked)
    result = f"{ok}/{len(closed)} ended successfully" if closed else "no final results yet"
    timing = (f"Normal daily runs · {clock} started by the 05:00 Stockholm clock and {len(worked) - clock} "
              f"by the 03:37 UTC fallback cron · {result}. {len(worked) - len(closed)} pending or unknown. "
              f"{len(stood_down)} triggers stood down because the day's run was complete or a clock owned the start.")
    for r in worked:
        created, nominal = _nominal_start(r)
        if created and nominal and created >= nominal - timedelta(minutes=5):
            label = "clock" if r["event"] == "clock" else "fallback cron"
            minutes = max(0, round((created - nominal).total_seconds() / 60))
            timing += f" Latest {label} start created {minutes} min after its nominal time."
            break
    return timing

def render(data):
    sample = data.get("deadlines")
    if not sample:
        return ""
    def ratio(a, b):
        return f"{a}/{b} ({a/b:.1%})" if b else "no mature cohort"
    c = sample["cohorts"]["fresh"]
    def count(k):
        return c.get(k, 0)
    n = count("mature24")
    measured = ratio(count("science48"), count("mature48"))
    q, m = Counter(sample["queues"]), Counter(sample["misses"])
    sources = []
    for r in data["operations"]["days"][:1]:
        if r["day"] != data["as_of_utc"][:10]:
            break
        for key, label in (("google", "Gemini"), ("openrouter", "DeepSeek")):
            p = r["providers"].get(key, {})
            calls, valid, spend = (p.get(k) for k in ("calls", "valid_reviews", "run_usd"))
            if key == "openrouter":
                spend = r.get("openrouter_reported_usd")
            if calls and valid is not None and spend is not None and r["completed"]:
                sources.append(f'{label} ${spend/r["completed"]:.4f} per completion, '
                               f'{calls-valid}/{calls} calls without valid reviews ({1-valid/calls:.1%})')
    details = " · ".join(sources) or "No reconciled provider rates for this snapshot."
    changes = []
    for key, label in (("science", "Daily science"), ("history", "History and revisions"),
                       ("backfill", "Backfill"), ("discovery", "Discovery"), ("recovery", "Recovery"),
                       ("unknown", "Unattributed")):
        x = sample["movement"].get(key)
        if x:
            changes.append(f'{label} {x["entered"]-x["exited"]:+,} ({x["reports"]} runs)')
    change = " · ".join(changes) or "No reconciled movement reports."
    trends = " · ".join(f'{x["days"]} days, {x["completed"]} completions across {x["reconciled_days"]} reconciled dates'
                        for x in data["operations"]["windows"] if x.get("completed") is not None)
    since = (sample.get("pool_since") or "")[:16].replace("T", " ")
    if not sample["pool_recorded"] or not since:
        pool = "Full pool data unavailable"
    elif count("pool_mature24"):
        pool = (f"{ratio(count('pool_since24'), count('pool_mature24'))} 24-hour-old papers first seen after "
                f"pool records began ({since} UTC) have a pool record")
    else:
        pool = f"Pool records began {since} UTC; no paper first seen since then is 24 hours old yet"
    due = (f"{count('due12')} queued with 12 hours or less left" if data.get("queued") is not None
           else "Deadline queue unavailable")
    lanes = (f"""Visible science queue · recent or trending {q['core_recent']} core and {q['other_recent']} other,
historical {q['core_history']} core and {q['other_history']} other,
recovery {q['recovery']}, unknown lane {q['unknown']}. Each paper counts once."""
             if data.get("queued") is not None and not q["unknown"] else "Queue breakdown unavailable.")
    history = data.get("workflow_history") or {}
    timing = normal_start_timing(history)
    return f"""<section id="deadlines"><h3>Fresh Tier 1 deadlines</h3>
<p>Recorded nomination within 24 hours · <strong>{ratio(count('either24'), n)}</strong>.
Scientific outcomes within 48 hours · <strong>{measured}</strong>.
With visible scientific notes · {ratio(count("visible48"),count("mature48"))}.
<a href="radar.html?view=deadlines">Review the queue</a> · {due}.</p>
<p class="note">Seven discovery dates, all mature papers included. The full deadline pool records nominations
before the acquisition limit. {pool}. {count('walk24')} were nominated for a bounded walk
within 24 hours. These overlap. Older logs record only walks. Missing logs remain unknown.
Science uses the recorded attempt time for completed reviews visible at this snapshot. Publication can be later.
Preliminary notes do not count as scientific assessments.</p>
<details><summary>Missed deadlines and current work</summary>
<p>Evidence for missed 48-hour targets · {m['late']} late reviews, {m['pre_model']} pre-model skips,
{m['walk']} other walk nominations, {m['pool']} pool only and {m['unknown']} with no matched record.
These signals cannot establish the cause of every miss.</p>
<p>{lanes}
The archive retains discoveries outside the current queue.</p><p>{details}</p>
<p>{timing}</p><p>{trends}. Spending and remaining limits reflect the snapshot. Later experiments can change balances.</p><p>Net movement by workflow over seven discovery dates · {change}
Only measured entries and exits are included. Backfill can mix older submissions, updates and new research.
Changes between snapshots may be unclassified.</p></details></section>"""
