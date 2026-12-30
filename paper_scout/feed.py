"""Combine curated public card exports without promoting or reassessing a paper."""
from __future__ import annotations

from collections import defaultdict
from contextlib import closing
from datetime import UTC, datetime, time
from html import escape
import json
import posixpath
from pathlib import Path
import re
import sqlite3
from string import Template

from paper_scout.batch_population import identities
from paper_scout.dates import leaderboard_publication
from paper_scout.export_index import expand_reference
from paper_scout.config import ACTIVE_TRACKS, TRACK_SITES, load_config
from paper_scout.coverage_operations import first_discovery
from paper_scout.coverage_stock import stage
from paper_scout.operational_eligibility import TECHNICAL_OUTCOMES
from paper_scout.operational_run import select_operational_candidates, ResearchScreenUnavailable
from paper_scout.site import _datetime_value
from paper_scout.promotion_protocol import ASSESSMENT_VERSION, BLIND_PROMOTION_GATE_VERSIONS, GATE_VERSION
from paper_scout.research import settings
from paper_scout.trending import trending_scores
from paper_scout.leaderboard import leaderboard, load_evidence
from paper_scout.leaderboard_site import write_leaderboards
from paper_scout.citations import citation_board
from paper_scout.citations_site import write_citation_pages
from paper_scout.attention_sources import reference

FALLBACK_TOPIC = {"agent_memory": "Agentic memory", "engram": "Agentic memory", "deep_research": "Deep research"}


def grouped_exports(root, allow_partial=False):
    # Union across provider identifiers, including a third record that bridges
    # two previously disjoint aliases. Use the assessment queue's identity rules.
    parents = {}
    records = []

    def representative(key):
        while parents[key] != key:
            parents[key] = parents[parents[key]]
            key = parents[key]
        return key

    for track, (_, directory) in TRACK_SITES.items():
        path = root / directory / "data/papers.json"
        if allow_partial and track != "agent_memory" and not path.exists():
            continue
        for row in json.loads(path.read_bytes()):
            row = expand_reference(row, path.parent.parent)
            # Fresh exports carry only identifiers bound before any title-only
            # dashboard merge. Historical exports can vouch for their own key.
            aliases = row.get("feed_identities") or identities(row["canonical_id"])
            for alias in aliases:
                parents.setdefault(alias, alias)
            key = representative(aliases[0])
            for alias in aliases[1:]:
                parents[representative(alias)] = key
            records.append((key, track, row))
    groups = defaultdict(list)
    for key, track, row in records:
        groups[representative(key)].append((track, row))
    return groups.values()


def promotion_outcome(quality):
    promotion = quality.get("promotion")
    return promotion.get("outcome") if isinstance(promotion, dict) else None


def verified_promotion(quality):
    return (quality.get("verified_promotion") is True
            and quality.get("status") == "pass"
            and quality.get("gate_version") in BLIND_PROMOTION_GATE_VERSIONS
            and quality.get("assessment_version") == ASSESSMENT_VERSION
            and quality.get("assessor_type") in {"llm", "hybrid"}
            and quality.get("assessment_scope") in {"full_text", "partial_full_text"}
            and quality.get("full_text_assessed") is True
            and promotion_outcome(quality) == "success"
            and not quality.get("manual_override"))


STATUS = {
    "screened": "Passed AI screen",
    "queued": "Queued for assessment",
    "discovered": "Discovered",
    "inconclusive": "Assessment inconclusive",
    "unavailable": "Assessment unavailable",
    "held": "Assessment claim held",
    "historical": "Earlier assessment standard",
    "revised": "Earlier version assessed",
    "insufficient": "Scientifically insufficient",
}


def assessment_status(quality, states):
    if quality.get("assessed_at") and verified_promotion(quality):
        return "screened", ""
    outcome = promotion_outcome(quality)
    if (quality.get("assessed_at") and quality.get("assessor_type") in {"llm", "hybrid", "manual_override"}
            and quality.get("assessment_scope") in {"full_text", "partial_full_text"}
            and quality.get("full_text_assessed") is True and outcome in {"scientific", "success", None}):
        if quality["status"] in {"insufficient", "uncertain"}:
            return ("insufficient" if quality["status"] == "insufficient" else "inconclusive"), ""
    if any(s.get("queued") for s in states):
        if any(s.get("retry") == "adjudication_deferred" for s in states):
            return "queued", "Awaiting second AI review"
        retrying = any(s.get("retry") == "retry_eligible" for s in states)
        return "queued", "Eligible for a technical retry" if retrying else ""
    reasons = {s.get("retry") for s in states}
    if "missing_paid_receipt" in reasons:
        return "held", "Paid review receipt missing, awaiting reconciliation"
    if "interrupted_batch" in reasons:
        return "held", "Awaiting reservation reconciliation or expiry"
    if "retry_budget_exhausted" in reasons:
        return "unavailable", "Automatic retries exhausted"
    if "retry_cooldown" in reasons:
        return "unavailable", "Retry deferred during cooldown"
    if outcome in TECHNICAL_OUTCOMES or any(s.get("outcome") in TECHNICAL_OUTCOMES for s in states):
        return "unavailable", "Technical assessment incomplete"
    if quality.get("status") == "pass" and quality.get("assessed_at"):
        return "historical", "Historical review lacks a current promotion receipt"
    return "discovered", ""


def feed_entries(groups, trends, publication=None, broad_keys=(), attention_keys=()):
    publication = publication or {}
    entries = []
    for group in groups:
        states = [publication.get((track, r["canonical_id"]), {}) for track, r in group]
        if any(s.get("suppressed") for s in states) or any(r["scholarly_quality"].get("suppressed") for _, r in group):
            continue
        specialist = [(t, r) for t, r in group if t in ACTIVE_TRACKS and r["relevance_decision"] == "relevant"
                      and (r["library_admission"] in {"main", "review"} or r["scholarly_quality"]["status"] == "insufficient")]
        active = [(t, r) for t, r in group if t in ACTIVE_TRACKS]
        trend = max((trends[r["canonical_id"]] for _, r in active if r["canonical_id"] in trends),
                    key=lambda item: item["score"], default={})
        trending = trend.get("score", 0) > 0 and any(
            r["canonical_id"] in broad_keys or r.get("research_topics") or publication.get((t,r["canonical_id"]), {}).get("topics")
            for t, r in active)
        keys = sorted({alias.removeprefix("canonical:") for _,r in active
                       for alias in (r.get("feed_identities") or identities(r["canonical_id"]))
                       if not alias.startswith("title:")})
        scope = any((r["canonical_id"] in broad_keys or r.get("research_topics") or publication.get((t,r["canonical_id"]), {}).get("topics"))
                    and not (r.get("research_topics") and r["relevance_decision"] == "irrelevant") for t,r in active)
        leaderboard_candidate = scope and any(k in attention_keys for k in keys)
        if not (specialist or trending or leaderboard_candidate):
            continue
        assessed = [(t,r) for t,r in group if r["scholarly_quality"].get("assessed_at")]
        completed = [(t,r) for t,r in assessed if assessment_status(r["scholarly_quality"], [])[0]
                     in {"screened", "inconclusive", "insufficient"}]
        track, chosen = max(completed or assessed or specialist or active, key=lambda pair: (
            _datetime_value(pair[1]["scholarly_quality"].get("assessed_at")) or datetime.min,
            pair[1]["library_admission"] == "main", pair[1]["relevance_score"]))
        quality = chosen["scholarly_quality"]
        status, reason = assessment_status(quality, states)
        if chosen.get("assessment_earlier_revision"):
            status, reason = "revised", "Current revision unreviewed"
        topics = {tag for s in states for tag in s.get("topics", ())}
        for source, row in specialist:
            topics.update(row.get("research_topics") or publication.get((source, row["canonical_id"]), {}).get("topics")
                          or [FALLBACK_TOPIC[source]])
        detail = chosen["detail_page"]
        if not re.fullmatch(r"papers/[\w.-]+\.html", detail):
            raise ValueError("unexpected public research-card path")
        alternate_details = [(Path(TRACK_SITES[t][1]) / r["detail_page"]).as_posix() for t,r in group
                             if re.fullmatch(r"papers/[\w.-]+\.html", r["detail_page"])]
        manuscript = None
        # A dashboard title merge can donate unrelated metadata fields. Only the
        # exported, pre-merge identifiers may bind a manuscript to a ranking.
        for key in keys:
            url = ("https://arxiv.org/abs/" + key[6:] if key.startswith("arxiv:") else
                   "https://doi.org/" + key[4:] if key.startswith("doi:") else "")
            if url and reference(url):
                manuscript = url
                break
        lanes = {s.get("queue") for s in states if s.get("queued")}
        lane = ("recent" if lanes.intersection({"recent","trending"}) else
                "backlog" if "backlog" in lanes else None)
        entries.append(dict(attention_keys=keys, attention_eligible=leaderboard_candidate, queue=lane,
            access_stage=stage(states, promotion_outcome(quality)),
            recovery=any(s.get("retry") in {"adjudication_deferred", "retry_eligible"} for s in states),
            radar_key=chosen["canonical_id"], radar_abstract=chosen.get("abstract_summary") or "",
            radar_aliases={alias for _,r in group for alias in
                           (r.get("feed_identities") or identities(r["canonical_id"]))},
            first_seen_at=first_discovery(r.get("first_seen_at") for _, r in active),
            assessed_at=quality.get("assessed_at"),
            original_publication=leaderboard_publication([r.get("original_publication") for _, r in group], keys),
            manuscript=manuscript, publication_date=chosen.get("publication_date") or chosen.get("publication_year"),
            alternate_details=alternate_details, title=chosen["title"], authors=chosen["authors"], topics=sorted(topics), status=STATUS[status],
            status_key=status, reason=reason, passed=status == "screened", trending_view=trending,
            date=chosen.get("effective_sort_date") or chosen.get("publication_date") or "",
            relevance=max(row["relevance_score"] for _, row in active),
            quality=quality.get("overall_quality_score") if status == "screened" else None, trend=trend,
            sources=sorted({s for _, row in active for s in row.get("sources", [])}),
            detail=(Path(TRACK_SITES[track][1]) / detail).as_posix()))
    return sorted(entries, key=lambda row: (row["date"], row["relevance"]), reverse=True)


def card(row):
    e = escape
    authors = row["authors"]
    byline = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
    trend = row["trend"]
    contributions = ", ".join(f"{key.replace('_', ' ')} {value:g}" for key, value in trend.get("contributions", {}).items())
    signals = f'<details><summary>Trending {trend["score"]:g}</summary>{e(contributions)}</details>' if trend else '<span class="unobserved">Popularity unobserved</span>'
    status_class = row["status_key"]
    retry = f'<small>{e(row["reason"])}</small>' if row["reason"] else ""
    topics = "".join(f"<span>{e(t)}</span>" for t in row["topics"])
    return f'''<article data-authors="{e(', '.join(authors))}" data-topics="{e('|'.join(row['topics']))}" data-date="{e(row['date'])}"
        data-relevance="{row['relevance']}" data-quality="{row['quality'] if row['quality'] is not None else -1}"
        data-trending="{trend.get('score', -1)}" data-status="{status_class}">
      <div class="meta"><time>{e(row['date'] or 'Undated')}</time><span class="{status_class}">{e(row['status'])}</span>{retry}</div>
      <h2><a href="{e(row['detail'])}">{e(row['title'])}</a></h2>
      <p class="authors">{e(byline)}</p><div class="topics">{topics}</div>
      <div class="sources">{e(' · '.join(row['sources']))}{signals}</div></article>'''


def navigation(prefix):
    links = (("Research feed", "index.html"), ("Most cited", "most-cited.html"), ("Trending AI &amp; LLM", "trending.html"),
             ("Popularity leaderboard", "leaderboard.html"), ("Coverage", "coverage.html"),
             ("Archive", "archive.html"), ("Assessment methods", "about.html"))
    return (f'<a class="brand" href="{prefix}index.html">Paper Scout</a><nav aria-label="Research resources">'
            + " ".join(f'<a href="{prefix}{url}">{label}</a>' for label, url in links) + '</nav>')


def redirect(target):
    url = escape(target, quote=True)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Paper Scout</title>'
            f'<meta http-equiv="refresh" content="0;url={url}"><link rel="canonical" href="{url}"></head>'
            f'<body><a href="{url}">Continue to Paper Scout</a></body></html>')


def consolidate(root, entries):
    from urllib.parse import urlencode
    statuses = {detail: row for row in entries for detail in row["alternate_details"]}
    for track, (_, directory) in TRACK_SITES.items():
        base = root / directory
        if not base.is_dir():
            continue
        prefix = "" if track == "agent_memory" else "../"
        if prefix:
            target = ("archive.html" if track == "computer_vision" else
                      "../index.html?" + urlencode({"category": FALLBACK_TOPIC[track]}))
            (base / "index.html").write_text(redirect(target))
        for name, query in (("review.html", "?status=queued"), ("latest.html", "?sort=date")):
            if (base / name).is_file() and track != "computer_vision":
                (base / name).write_text(redirect(prefix + "index.html" + query))
        for path in [*base.glob("*.html"), *(base / "papers").glob("*.html")]:
            if path.name in {"index.html", "trending.html"}:
                continue
            paper = path.parent.name == "papers"
            old = path.read_text()
            nav = navigation(("../" if paper else "") + prefix)
            new = re.sub(r'<nav class="top-nav".*?</nav>', lambda _: '<div class="top-nav">' + nav + '</div>',
                         old, count=1, flags=re.DOTALL)
            if '<nav aria-label="Research resources">' in new and 'Coverage</a>' not in new:
                new = re.sub(r'<nav aria-label="Research resources">.*?</nav>', lambda _: nav[nav.index("<nav "):],
                             new, count=1, flags=re.DOTALL)
            row = statuses.get(path.relative_to(root).as_posix())
            if row and paper:
                # The underlying research card remains available, including earlier receipts.
                caption = escape(row["status"] + (" · " + row["reason"] if row["reason"] else ""))
                if path.relative_to(root).as_posix() != row["detail"]:
                    href = escape(posixpath.relpath(row["detail"], path.parent.relative_to(root).as_posix()))
                    caption += f' · <a href="{href}">Current research card and receipt</a>'
                new = re.sub(r'(<section class="detail-panel wide quality-detail-panel">\s*<h2>).*?(</h2>)',
                             lambda m: m[1] + escape(row["status"]) + m[2], new, count=1)
                new = re.sub(r'<p class="eyebrow">(?:Structured paper detail|Paper Scout assessment.*?)</p>',
                             lambda _: f'<p class="eyebrow">Paper Scout assessment · {caption}</p>', new, count=1)
            if path == root / "archive.html" and 'id="historical-collections"' not in new:
                links = " · ".join(f'<a href="{d}/archive.html">{escape(label)}</a>' for key,(label,d) in TRACK_SITES.items()
                                   if key != "agent_memory" and (root / d / "archive.html").is_file())
                new = new.replace('<section class="archive-list"', f'<p id="historical-collections">Historical collections · {links}</p><section class="archive-list"', 1)
            if new != old:
                path.write_text(new)


def write_research_guide(root):
    template = Template((Path(__file__).parent / "templates/research.html").read_text())
    (root / "research.html").write_text(template.substitute(navigation=navigation("")), encoding="utf-8")


def build_feed(root, state_path, as_of=None, *, allow_partial=False):
    from collections import Counter
    end = datetime.now(UTC) if as_of is None else datetime.combine(as_of,time.max,UTC)
    today = end.date()
    evidence = load_evidence(None, end)
    trends, broad, publication = {}, set(), {}
    queue_available = False
    if Path(state_path).is_file():
        with closing(sqlite3.connect(Path(state_path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            evidence = load_evidence(db, end)
            trends = trending_scores(db, today)
            if "broad_ai" in {r[1] for r in db.execute("PRAGMA table_info(papers)")}:
                broad = {r[0] for r in db.execute("SELECT canonical_key FROM papers WHERE broad_ai=1")}
        if not allow_partial:
            configs = {t: load_config(track_id=t) for t in TRACK_SITES}
            try:
                select_operational_candidates({t:configs[t] for t in ACTIVE_TRACKS}, today.isoformat(),
                    assessment_sources={t:c.sqlite_path for t,c in configs.items()}, publication=publication,
                    screen_automatic=True)
                queue_available = True
            except ResearchScreenUnavailable:
                # Never publish a partial queue if the local encoder was unavailable.
                publication.clear()
                print("::warning::Automatic queue could not be verified during publication.")
    entries = feed_entries(grouped_exports(root, allow_partial), trends, publication, broad,
                           set(evidence[0]) | set(evidence[1]))
    board = leaderboard(entries, evidence, end, settings()["leaderboard"])
    write_leaderboards(root, board, navigation(""))
    # Citation counts are read for display only; they never reach the assessment queue order.
    if Path(state_path).is_file():
        with closing(sqlite3.connect(Path(state_path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            citations = citation_board(db, entries, end)
    else:
        citations = citation_board(None, entries, end)
    write_citation_pages(root, citations, navigation(""))
    template = Template((Path(__file__).parent / "templates/feed.html").read_text())
    for file, heading, papers, order, description in (
        ("index.html", "Research feed", entries, "date", ""),
        ("trending.html", "Trending AI &amp; LLM", sorted((r for r in entries if r["trending_view"]),
              key=lambda r:r["trend"]["score"], reverse=True), "trending",
         "<p>Ordered by a decaying score of Hugging Face upvotes, trending-list positions and citation growth. "
         "The <a href='leaderboard.html'>popularity leaderboard</a> instead combines Hugging Face, GitHub, "
         "Bluesky, Hacker News and citations over 48 hours, seven days and 14 days.</p>")):
        counts = Counter(r["status_key"] for r in papers)
        html = template.substitute(heading=heading, description=description, navigation=navigation(""),
            default_sort=order, count=f"{len(papers):,}",
            options="".join(f"<option>{escape(t)}</option>" for t in settings()["topics"]),
            statuses="".join(f'<option value="{key}">{label} ({counts[key]})</option>' for key,label in STATUS.items()),
            cards="\n".join(card(row) for row in papers))
        (root / file).write_text(html, encoding="utf-8")
    from paper_scout.coverage import publish
    from paper_scout import radar
    write_research_guide(root)
    observations = radar.publish(root, entries, end, state_path, navigation(""), partial=allow_partial)
    publish(root, entries, state_path, today, navigation(""), queue_available,
            snapshot=end if as_of is None else None, observations=observations)
    if not allow_partial:
        consolidate(root, entries)
        summary = {"as_of_utc": today.isoformat(), "papers": len(entries),
                   "categories": {t:sum(t in r["topics"] for r in entries) for t in settings()["topics"]},
                   "statuses": {s:sum(r["status_key"] == s for r in entries) for s in STATUS},
                   "assessment_details": dict(Counter(r["reason"] for r in entries if r["reason"])),
                   "trending": sum(r["trending_view"] for r in entries),
                   "trending_outside_categories": sum(r["trending_view"] and not r["topics"] for r in entries)}
        (root / "data/feed-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return len(entries)
