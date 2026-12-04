"""Combine curated public card exports without promoting or reassessing a paper."""
from __future__ import annotations

from collections import defaultdict
from contextlib import closing
from datetime import UTC, datetime
from html import escape
import json
from pathlib import Path
import re
import sqlite3
from string import Template

from paper_scout.batch_population import identities
from paper_scout.config import ACTIVE_TRACKS, TRACK_SITES
from paper_scout.promotion_protocol import ASSESSMENT_VERSION, GATE_VERSION
from paper_scout.research import settings
from paper_scout.trending import trending_scores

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
            and quality.get("gate_version") == GATE_VERSION
            and quality.get("assessment_version") == ASSESSMENT_VERSION
            and quality.get("assessor_type") in {"llm", "hybrid"}
            and quality.get("assessment_scope") in {"full_text", "partial_full_text"}
            and quality.get("full_text_assessed") is True
            and promotion_outcome(quality) == "success"
            and not quality.get("manual_override"))


def feed_entries(groups, trends):
    entries = []
    for group in groups:
        active = [(track, row) for track, row in group if track in ACTIVE_TRACKS
                  and row["relevance_decision"] == "relevant" and row["library_admission"] in {"main", "review"}]
        if not active or any(row["scholarly_quality"].get("suppressed") for _, row in group):
            continue
        assessed = [(track, row) for track, row in group if row["scholarly_quality"].get("assessed_at")]
        completed = [(track, row) for track, row in assessed if
                     verified_promotion(row["scholarly_quality"]) or
                     (row["scholarly_quality"]["status"] in {"uncertain", "insufficient"}
                      and row["scholarly_quality"].get("full_text_assessed") is True
                      and promotion_outcome(row["scholarly_quality"]) in {"scientific", "success", None})]
        track, chosen = max(completed or assessed or active, key=lambda pair: (
            pair[1]["scholarly_quality"].get("assessed_at") or "", pair[1]["library_admission"] == "main",
            pair[1]["relevance_score"]))
        quality = chosen["scholarly_quality"]
        if quality["status"] == "insufficient":
            continue
        passed = bool(quality.get("assessed_at")) and verified_promotion(quality)
        status = "Quality screened" if passed else "Pending assessment"
        if (quality["status"] == "uncertain" and quality.get("full_text_assessed") is True
                and promotion_outcome(quality) in {"scientific", "success", None}):
            status = "Assessment inconclusive"
        topics = sorted({topic for source, row in active
                         for topic in (row.get("research_topics") or [FALLBACK_TOPIC[source]])})
        detail = chosen["detail_page"]
        if not re.fullmatch(r"papers/[\w.-]+\.html", detail):
            raise ValueError("unexpected public research-card path")
        trend = next((trends[row["canonical_id"]] for _, row in active if row["canonical_id"] in trends), {})
        entries.append(dict(title=chosen["title"], authors=chosen["authors"], topics=topics, status=status,
            passed=passed, date=chosen.get("effective_sort_date") or chosen.get("publication_date") or "",
            relevance=max(row["relevance_score"] for _, row in active),
            quality=quality.get("overall_quality_score") if passed else None, trend=trend,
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
    status_class = "screened" if row["passed"] else "pending"
    topics = "".join(f"<span>{e(t)}</span>" for t in row["topics"])
    return f'''<article data-authors="{e(', '.join(authors))}" data-topics="{e('|'.join(row['topics']))}" data-date="{e(row['date'])}"
        data-relevance="{row['relevance']}" data-quality="{row['quality'] if row['quality'] is not None else -1}"
        data-trending="{trend.get('score', -1)}" data-status="{status_class}">
      <div class="meta"><time>{e(row['date'] or 'Undated')}</time><span class="{status_class}">{e(row['status'])}</span></div>
      <h2><a href="{e(row['detail'])}">{e(row['title'])}</a></h2>
      <p class="authors">{e(byline)}</p><div class="topics">{topics}</div>
      <div class="sources">{e(' · '.join(row['sources']))}{signals}</div></article>'''


def build_feed(root, state_path, as_of=None, *, allow_partial=False):
    today = as_of or datetime.now(UTC).date()
    trends = {}
    if Path(state_path).is_file():
        with closing(sqlite3.connect(Path(state_path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            trends = trending_scores(db, today)
    entries = feed_entries(grouped_exports(root, allow_partial), trends)
    template = Template((Path(__file__).parent / "templates/feed.html").read_text())
    archive_links = [(directory + "/archive.html", label + " archive") for label, directory in
                     (TRACK_SITES["deep_research"], TRACK_SITES["engram"])]
    html = template.substitute(
        archives="".join(f'<a href="{url}">{label}</a>' for url, label in archive_links if (root / url).is_file()),
        count=f"{len(entries):,}", options="".join(f"<option>{escape(t)}</option>" for t in settings()["topics"]),
        cards="\n".join(card(row) for row in entries))
    (root / "index.html").write_text(html, encoding="utf-8")
    return len(entries)
