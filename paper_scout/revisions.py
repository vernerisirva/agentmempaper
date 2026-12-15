"""Keep version observations separate from immutable scientific decisions."""
from __future__ import annotations

import re
from paper_scout.deduplication import normalize_text


def version(value):
    match = re.search(r"v([0-9]+)(?:\.pdf)?$", value or "")
    return int(match[1]) if match else 0


def observe_revision(db, row, paper, now):
    """Return stale, same or newer. Called inside the metadata writer's transaction."""
    key = row["canonical_key"]
    if row["arxiv_id"] and row["arxiv_id"] != paper.arxiv_id:
        return "stale"
    old_date = row["updated_date"] if row["source"] == "arxiv" else None
    old_version = version(row["url"]) if "arxiv.org/" in (row["url"] or "") else 0
    new_version = version(paper.raw.get("entry_id") or paper.url)
    db.execute("""CREATE TABLE IF NOT EXISTS arxiv_versions (
        canonical_key TEXT, arxiv_id TEXT, revision INTEGER, updated TEXT, observed TEXT,
        prior_url TEXT, prior_updated TEXT, material INTEGER, receipt_id INTEGER,
        PRIMARY KEY(canonical_key,arxiv_id,revision,updated))""")
    seen = db.execute("""SELECT MAX(revision), MAX(updated) FROM arxiv_versions
                      WHERE canonical_key=? AND arxiv_id=?""", (key, paper.arxiv_id)).fetchone()
    previous = max(old_version, seen[0] or 0)
    updated = max(old_date or "", seen[1] or "")
    if (new_version and previous > new_version) or updated > paper.updated_date:
        return "stale"
    if updated == paper.updated_date and previous >= new_version:
        return "same"
    material = (normalize_text(row["title"]) != normalize_text(paper.title)
                or normalize_text(row["abstract"] or "") != normalize_text(paper.abstract))
    # A previous-version receipt belongs to the reviewed text, even when a deferred
    # adjudication later appends another row for the same manuscript hash.
    boundary = db.execute("""SELECT MAX(id) FROM paper_quality_assessments WHERE canonical_id=?
                           AND (substr(assessed_at,1,10) < ? OR ?)""",
                          (key, paper.updated_date, bool(previous and previous < new_version))).fetchone()[0]
    db.execute("INSERT INTO arxiv_versions VALUES(?,?,?,?,?,?,?,?,?)",
               (key, paper.arxiv_id, new_version, paper.updated_date, now, row["url"],
                old_date, int(material), boundary))
    return "newer"


def previous_manuscripts(db):
    """Match the original receipt and any resumption against its immutable content."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='arxiv_versions'").fetchone():
        return set()
    return {(r[0], r[1]) for r in db.execute("""
        SELECT DISTINCT a.canonical_id, a.source_content_hash FROM arxiv_versions v
        JOIN paper_quality_assessments a ON a.canonical_id=v.canonical_key AND a.id<=v.receipt_id
        WHERE v.receipt_id IS NOT NULL""")}
