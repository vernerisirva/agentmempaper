"""Compute reproducible rolling attention ranks from observations available at build time."""
from collections import defaultdict
from datetime import date, timedelta
import math
from urllib.parse import urlencode

from paper_scout.attention_sources import instant

WINDOWS = {"48h": 2, "7d": 7, "14d": 14}
NAMES = {"huggingface":"Hugging Face", "github":"GitHub", "citations":"Scholarly citations",
         "bluesky":"Bluesky", "hackernews":"Hacker News"}
METRICS = {"hf_rank":"HF trending rank", "hf_upvotes":"HF upvotes",
           "openalex_citations":"OpenAlex citations", "semantic_scholar_citations":"Semantic Scholar citations"}


def load_evidence(db, end):
    samples, posts = defaultdict(list), defaultdict(list)
    runs = defaultdict(list)
    if db is None:
        return samples, posts, runs
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    begin = end-timedelta(days=14)
    dates = (begin.date().isoformat(), end.date().isoformat())
    # Legacy rows have genuine observation times. Use them even on an offline
    # restore before the optional collectors have initialized their tables.
    table = "attention_samples" if "attention_samples" in tables else "popularity"
    shared = {r[0] for r in db.execute("SELECT repo FROM attention_shared_repos")} if "attention_shared_repos" in tables else set()
    if table in tables:
        for key, signal, ts, value in db.execute(f"SELECT canonical_key,signal,observed_at,value FROM {table} WHERE substr(observed_at,1,10) BETWEEN ? AND ? ORDER BY observed_at", dates):
            if signal.startswith("github_stars/") and signal.split("/",1)[1] in shared:
                continue
            if begin <= instant(ts) <= end:
                samples[key].append((signal, instant(ts), value))
    if "attention_posts" in tables:
        for src, item, ts, key, created, actor, likes, reposts, replies in db.execute(
                "SELECT * FROM attention_posts WHERE substr(observed_at,1,10) BETWEEN ? AND ? ORDER BY observed_at", dates):
            if begin <= instant(ts) <= end:
                posts[key].append((src,item,instant(ts),instant(created),actor,likes,reposts,replies))
    if "attention_runs" in tables:
        for source, ts, status, amount, detail in db.execute(
                "SELECT * FROM attention_runs WHERE observed_at<=? ORDER BY observed_at",(end.isoformat(),)):
            runs[source].append((instant(ts),status,amount,detail))
    return samples, posts, runs


def normalized(value, scale):
    return value / (value + scale)


def increments(rows):
    """Credit retained net gains at the first observation reaching each level."""
    if len(rows)<2:
        return []
    high = rows[0][1]
    final = rows[-1][1]
    gains = []
    for ts,value in rows[1:]:
        level = min(value,final)
        if level>high:
            gains.append((ts,level-high))
            high = level
    return gains


def fresh_mass(gains, end, days):
    return sum(value*2**(-(end-ts).total_seconds()/(86400*days/2)) for ts,value in gains)


def points(gains, scale, start, end, days, velocity_weight):
    volume = sum(v for _,v in gains)
    if not volume:
        return 0
    duration = max(1.0, (end-start).total_seconds()/86400)
    return fresh_mass(gains,end,days)/volume * ((1-velocity_weight)*normalized(volume,scale)
                         + velocity_weight*normalized(volume/duration,scale/3))


def score_paper(snapshots, events, begin, end, days, cfg):
    series = defaultdict(dict)
    for signal, ts, value in snapshots:
        if begin <= ts <= end:
            # Aliases can carry identical observations of the same source.
            old = series[signal].get(ts, value)
            series[signal][ts] = min(old,value) if signal=="hf_rank" else max(old,value)
    parts, reasons, metrics, links = {}, {}, [], {}
    velocity = cfg["velocity_weight"]
    for signal, values in sorted(series.items()):
        rows = sorted(values.items())
        first, baseline = rows[0]
        last, current = rows[-1]
        delta = current-baseline if len(rows)>1 else None
        rank = signal=="hf_rank"
        repo = signal.removeprefix("github_stars/") if signal.startswith("github_stars/") else None
        name = "GitHub stars" if repo else METRICS.get(signal)
        if not name:
            continue
        platform = "github" if repo else "huggingface" if signal.startswith("hf_") else "citations"
        if repo:
            links["GitHub · "+repo] = "https://github.com/"+repo
        metrics.append(dict(metric=name, source=platform, value=current, change=delta, samples=len(rows),
                            first=first.isoformat(), last=last.isoformat()))
        gains = increments([(t,-v if rank else v) for t,v in rows])
        scale = 12 if rank else cfg["repo_stars" if repo else "hf_votes" if platform=="huggingface" else "citations"]
        strength = points(gains, scale, first, end, days, velocity)
        if rank:
            why = f"Climbed {-delta if delta is not None else 0} places in the observed Hugging Face trending list."
        else:
            why = f"Gained {delta or 0:,} {name} between observed readings."
        if rank and days>2:
            # A placement is contemporary attention. Count only the best rank on
            # each observed UTC date, so dispatching repeatedly adds no volume.
            daily = {}
            for ts, val in rows:
                if ts.date() not in daily or val < daily[ts.date()][1]:
                    daily[ts.date()] = (ts,val)
            placements = [(t,1/math.log2(1+v)) for t,v in daily.values()]
            presence = points(placements, 1, first, end, days, velocity)
            if presence > strength:
                strength = presence
                why = f"Reached #{min(values.values())} on the Hugging Face trending list, observed on {len(daily)} UTC date(s)."
        if strength:
            # HF votes and rank are correlated, as are the two citation indexes.
            if strength > parts.get(platform,0):
                parts[platform] = strength
                reasons[platform] = why

    histories = defaultdict(list)
    for row in events:
        if begin <= row[2] <= end:
            histories[row[0], row[1]].append(row)
    channels = defaultdict(lambda:dict(actors={},posts=0,likes=0,reposts=0,replies=0,links=[]))
    for (source,item), rows in histories.items():
        rows.sort(key=lambda r:r[2])
        _, _, last, created, actor, likes, reposts, replies = rows[-1]
        if created > last:
            continue
        new = created >= begin
        if not new and len(rows)<2:
            continue
        observed, retained = [], []
        for i in (5,6,7):
            readings = [(r[2],r[i]) for r in rows if r[i] is not None]
            if new and readings:
                # The first total accrued after the post was written. Date that
                # lower bound conservatively to creation, never to collection.
                first_total = readings[0][1]
                readings[0] = (created,first_total)
                readings.insert(0,(created,0))
            gains = increments(readings)
            retained.extend(gains)
            observed.append(sum(v for _,v in gains))
        engagement = sum(observed)
        if not new and not engagement:
            continue
        c = channels[source]
        # Unknown engagement is displayed only as a count of documented events;
        # total likes/replies shown below are lower bounds in this public sample.
        c["posts"] += int(new)
        for k,v in zip(("likes","reposts","replies"),observed):
            c[k] += v
        scale = cfg["hn_points" if source=="hackernews" else "bluesky_engagement"]
        # Repeated announcements from one account cannot multiply its score.
        effective = 0.25*2**(-(end-created).total_seconds()/(86400*days/2)) if new else 0
        if engagement:
            effective += normalized(engagement,scale)*fresh_mass(retained,end,days)/engagement
        timestamps = [t for t,_ in retained] + ([created] if new else [])
        contribution = (effective,min(timestamps),max(timestamps))
        if contribution>c["actors"].get(actor,(0,)):
            c["actors"][actor] = contribution
        url = ("https://news.ycombinator.com/item?id="+item if source=="hackernews"
               else "https://bsky.app/profile/"+item.split("/")[2]+"/post/"+item.rsplit("/",1)[1])
        c["links"].append((engagement,url))
    for source,c in channels.items():
        winners = list(c["actors"].values())
        mass = sum(value for value,_,_ in winners)
        span = max(1,(end-min(first for _,first,_ in winners)).total_seconds()/86400)
        parts[source] = (1-velocity)*normalized(mass,1.5) + velocity*normalized(mass/span,0.75)
        metrics.append(dict(source=source,metric="Discussion",posts=c["posts"],accounts=len(c["actors"]),
                            likes=c["likes"],reposts=c["reposts"],replies=c["replies"]))
        reasons[source] = f'Observed {len(c["actors"])} posting account(s) on {NAMES[source]}, with {c["likes"]} {"points" if source=="hackernews" else "likes"} and {c["replies"]} replies or comments in this sample.'
        links[NAMES[source]+" discussion"] = max(c["links"])[1]
    weighted = {k:v*cfg["weights"][k] for k,v in parts.items() if v>0}
    if not weighted:
        return None
    # Independent sources add a bonus only in proportion to their own strength, so a
    # repository that gained one star cannot outweigh a strong single-source signal.
    secondary = sorted(weighted.values(), reverse=True)[1:]
    breadth = sum(min(1.0, v / cfg["breadth_full_strength"]) for v in secondary)
    score = 100*(sum(weighted.values()) + cfg["breadth_bonus"]*breadth)
    if score < cfg["min_score"]:
        return None
    return dict(score=round(score,3), reason=reasons[max(weighted,key=weighted.get)], signals={k:round(v,5) for k,v in sorted(weighted.items(),key=lambda kv:-kv[1])},
                metrics=metrics, links=links)


def leaderboard(entries, evidence, end, cfg):
    samples, posts, runs = evidence
    by_source = defaultdict(set)
    for rows in samples.values():
        for signal,ts,_ in rows:
            source = "huggingface" if signal.startswith("hf_") else "github" if signal.startswith("github_stars/") else "citations"
            by_source[source].add(ts)
    for rows in posts.values():
        for source,_,ts,*_ in rows:
            by_source[source].add(ts)
    result = {"as_of_utc":end.isoformat(), "max_publication_age_days":90, "windows":{}}
    recent_entries = []
    for entry in entries:
        published = entry.get("original_publication")
        if not published or not entry["attention_eligible"]:
            continue
        first_day = published + {4:"-01-01", 7:"-01"}.get(len(published), "")
        age = (end.date() - date.fromisoformat(first_day)).days
        if 0 <= age <= 90:
            recent_entries.append((entry, age))
    for window,days in WINDOWS.items():
        begin = end-timedelta(days=days)
        ranking = []
        for entry, age in recent_entries:
            keys = entry["attention_keys"]
            scored = score_paper([r for k in keys for r in samples.get(k,())],
                                 [r for k in keys for r in posts.get(k,())],begin,end,days,cfg)
            if not scored:
                continue
            term = '"' + entry["title"] + '"'
            if entry["manuscript"]:
                term += ' OR "'+entry["manuscript"].split("://",1)[-1]+'"'
            arxiv = next((k[6:] for k in keys if k.startswith("arxiv:")),None)
            if arxiv and any(m["source"]=="huggingface" for m in scored["metrics"]):
                scored["links"]["Hugging Face discussion"] = "https://huggingface.co/papers/"+arxiv
            scored["links"]["Search X"] = "https://x.com/search?"+urlencode({"q":term,"f":"live"})
            ranking.append({**scored, "publication_date":entry["original_publication"], "max_age_days":age,
                            **{k:entry[k] for k in ("title","detail","topics","status","manuscript")}})
        ranking.sort(key=lambda r:(-r["score"],r["title"].casefold(),r["detail"]))
        coverage = {}
        for source in NAMES:
            recent = [r for r in runs.get(source,()) if begin<=r[0]<=end]
            times = sorted(t for t in by_source[source] if begin<=t<=end)
            days_seen = sorted({t.date() for t in times})
            successful_runs = [ts for ts,status,_,_ in recent if status in {"sampled","partial"}]
            collection_times = sorted(set(times) | set(successful_runs))
            checkpoints = [begin,*collection_times,end]
            gap = max((b-a).total_seconds() for a,b in zip(checkpoints,checkpoints[1:]))/3600
            last = recent[-1] if recent else None
            coverage[source] = dict(collection_dates=len({t.date() for t in collection_times}), sample_dates=len(days_seen), largest_gap_hours=round(gap,1), earliest=str(days_seen[0]) if days_seen else None,
                                    latest=str(days_seen[-1]) if days_seen else None,
                                    status=last[1] if last else "observed" if days_seen else "unobserved",
                                    detail=last[3] if last else "")
        def view(age):
            papers = [r for r in ranking if r["max_age_days"] <= age]
            return dict(eligible=len(papers), papers=[dict(rank=i, **r) for i,r in enumerate(papers[:20],1)])
        observed = [c["earliest"] for c in coverage.values() if c["earliest"]]
        first = min(observed) if observed else None
        # Observation history shorter than the window: say so rather than imply a full window.
        history_days = (end.date() - date.fromisoformat(first)).days + 1 if first else 0
        result["windows"][window] = dict(start_utc=begin.isoformat(), coverage=coverage, **view(90),
                                         history=dict(first_observation=first, days=min(history_days, days),
                                                      complete=history_days >= days),
                                         publication_filters={str(age):view(age) for age in (30,60)})
    return result
