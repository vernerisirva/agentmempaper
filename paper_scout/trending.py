"""Timestamped, source-specific observations in the existing private root database."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import replace
from datetime import date
import math
import sqlite3

from paper_scout.research import settings


def measurements(paper):
    fields = {"huggingface": {"upvotes": "hf_upvotes", "hf_rank": "hf_rank"},
              "openalex": {"cited_by_count": "openalex_citations"},
              "semantic_scholar": {"citationCount": "semantic_scholar_citations"}}
    return {signal: value for field, signal in fields.get(paper.source, {}).items()
            if type(value := paper.raw.get(field)) is int and value >= (1 if signal == "hf_rank" else 0)}


def has_attention(values):
    """Positive public attention: votes, stars, posts or citations, not a listing rank alone."""
    return any(value > 0 for signal, value in values.items() if signal != "hf_rank")


def attended_keys(db: sqlite3.Connection):
    """Papers with any stored positive attention, in either observation table."""
    tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    keys = set()
    for table in ("attention_samples", "popularity"):
        if table in tables:
            keys.update(row[0] for row in db.execute(
                f"SELECT DISTINCT canonical_key FROM {table} WHERE value > 0 AND signal != 'hf_rank'"))
    return keys


def attention_gated(match):
    """Admit a likely in-scope paper when public attention supplies independent interest."""
    if match.decision != "maybe" or not match.tags:
        return match
    return replace(match, decision="relevant",
                   reason="Topic classifier with public attention: " + ", ".join(match.tags))


def record(db, key, observed_at, values):
    db.executemany("""
        INSERT INTO popularity(canonical_key, signal, observed_at, value) VALUES(?, ?, ?, ?)
        ON CONFLICT(canonical_key,signal,day) DO UPDATE SET
          value=excluded.value, observed_at=excluded.observed_at WHERE excluded.observed_at > popularity.observed_at
    """, [(key, signal, observed_at, value) for signal, value in values.items()])


def trending_scores(db: sqlite3.Connection, as_of: date, config=None):
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='popularity'").fetchone():
        return {}
    config = config or settings()["trending"]
    history = defaultdict(lambda: defaultdict(list))
    for key, published, signal, day, value in db.execute("""
        SELECT s.canonical_key, p.published_date, signal, day, value FROM popularity s
        JOIN papers p USING(canonical_key) WHERE day BETWEEN date(?, '-30 days') AND ?
        ORDER BY day
    """, (as_of.isoformat(), as_of.isoformat())):
        history[(key, published)][signal].append((date.fromisoformat(day), value))
    result = {}
    for (key, published), series in history.items():
        parts = {}
        for source, rows in series.items():
            observed, value = rows[-1]
            try:
                age = max(0, (as_of - date.fromisoformat((published or "")[:10])).days)
            except ValueError:
                age = (as_of - observed).days
            decay = 2 ** (-(as_of - observed).days / config["half_life_days"])
            decay /= math.sqrt(1 + age / 7)
            if source == "hf_upvotes":
                parts[source] = config[source] * math.log1p(value) * decay
            if source == "hf_rank":
                parts[source] = config[source] * decay / math.log2(value + 1)
            if len(rows) > 1 and source != "hf_rank":
                first, previous = rows[0]
                growth = math.log1p(max(0, value - previous) / (observed - first).days)
                if source == "hf_upvotes":
                    parts["hf_vote_growth"] = config["hf_vote_growth"] * growth * decay
                else:
                    # Scholarly providers overlap. Never add both estimates.
                    parts["citation_growth"] = max(parts.get("citation_growth", 0), config["citation_growth"] * growth * decay)
        if parts:
            result[key] = {"score": round(sum(parts.values()), 3),
                           "contributions": {s: round(v, 3) for s, v in parts.items()}}
    return result
