"""Screen fresh specialist hits that arrived before the monitor's dated arXiv listing."""
from datetime import date, timedelta
from hashlib import sha256
import json
import logging
import re

from paper_scout import research
from paper_scout.fetchers.arxiv import MONITOR_CATEGORIES

LOGGER = logging.getLogger(__name__)


def in_window(paper, today, days):
    """Only direct, complete Atom records in exactly the monitor's category and date window."""
    identifier = paper.arxiv_id or ""
    if (paper.source != "arxiv" or not re.fullmatch(r"[0-9]{4}\.[0-9]{4,5}", identifier)
            or paper.source_id != identifier or not set(MONITOR_CATEGORIES).intersection(paper.arxiv_categories)
            or not paper.title.strip() or not paper.authors or not paper.abstract.strip()
            or paper.publication_date_precision != "day"):
        return False
    address = rf"https?://arxiv\.org/abs/{re.escape(identifier)}(v[1-9][0-9]*)?"
    links = [re.fullmatch(address, value or "") for value in (paper.url, paper.raw.get("entry_id"))]
    if not all(links) or len({link[1] for link in links if link[1]}) > 1:
        return False
    try:
        published = date.fromisoformat(paper.published_date or "")
        updated = date.fromisoformat(paper.updated_date or "")
    except ValueError:
        return False
    return today - timedelta(days=days - 1) <= published <= updated <= today


def _signature(row, version):
    fields = ("arxiv_id", "title", "abstract", "url", "published_date", "updated_date")
    return sha256(version + json.dumps([row[k] for k in fields]).encode()).digest()


def screen_new(store, prior_rowid, candidates, today):
    """Keep local positives apart from specialist digest data and ordinary monitor records."""
    try:
        days = research.settings()["discovery"]["daily_days"]
        version = research.screen_version()
        screen = None
        positives = []
        examined = 0
        with store._connect() as db:
            for row in db.execute("""SELECT * FROM papers WHERE rowid > ? AND source='arxiv'
                                  AND research_topics IS NULL AND relevance_decision!='relevant'""",
                                  (prior_rowid,)):
                key = row["canonical_key"]
                paper = candidates.get(key)
                if (not paper or key != "arxiv:" + paper.arxiv_id or not in_window(paper, today, days)
                        or _signature(row, version) != _signature(vars(paper), version)):
                    continue
                if screen is None:
                    screen = research.SemanticScreen(research.load_encoder(local_only=True))
                match = screen.classify(paper)
                examined += 1
                if match.decision == "relevant" and match.tags:
                    positives.append((key, _signature(row, version), json.dumps(sorted(match.tags)), match.score))
            if positives:
                db.execute("""CREATE TABLE IF NOT EXISTS early_arxiv_screen(
                    canonical_key TEXT PRIMARY KEY, signature BLOB NOT NULL, topics TEXT NOT NULL, score INTEGER NOT NULL)""")
                db.executemany("INSERT OR IGNORE INTO early_arxiv_screen VALUES(?,?,?,?)", positives)
        return {"screened": examined, "relevant": len(positives)}
    except Exception as exc:
        LOGGER.warning("Early arXiv screen unavailable (%s). Dated listings remain active.", type(exc).__name__)
        return {"unavailable": True}


def matches(db, paper_id=None):
    """Later monitor labels take precedence. Changed text, revisions or screen invalidate the supplement."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='early_arxiv_screen'").fetchone():
        return {}
    try:
        clause, params = (" AND e.canonical_key=?", (paper_id,)) if paper_id else ("", ())
        version = research.screen_version()
        return {row["canonical_key"]: (json.loads(row["topics"]), row["score"])
                for row in db.execute("""SELECT p.canonical_key,p.arxiv_id,p.title,p.abstract,p.url,
                                    p.published_date,p.updated_date,e.signature,e.topics,e.score
                                    FROM early_arxiv_screen e JOIN papers p USING(canonical_key)
                                    WHERE p.research_topics IS NULL AND p.source='arxiv'""" + clause, params)
                if row["signature"] == _signature(row, version)}
    except Exception as exc:
        LOGGER.warning("Early arXiv matches unavailable (%s).", type(exc).__name__)
        return {}
