"""A daily, read-only selection from already validated Radar notes."""
from datetime import date, timedelta
import json
import re

from paper_scout.attention_sources import ARXIV, DOI, reference
from paper_scout.coverage_operations import COMPLETED


def manuscript_url(key, revision=None):
    """Rebuild links from the owning identifier. Never copy a model or track URL."""
    if not isinstance(key, str):
        return ""
    identifier = key.removeprefix("arxiv:")
    if key.startswith("doi:") and re.fullmatch(DOI, key[4:], re.ASCII | re.I):
        key = reference("https://doi.org/" + key[4:])
        if key and key.startswith("doi:"):
            return "" if any(p in {".", ".."} for p in key.split("/")) else "https://doi.org/" + key[4:]
        identifier = key[6:] if key else ""
    elif not key.startswith("arxiv:"):
        return ""
    if not re.fullmatch(ARXIV, identifier, re.ASCII):
        return ""
    if revision and (not isinstance(revision, str)
                     or not re.fullmatch(re.escape(identifier) + r"v[1-9][0-9]*", revision)):
        return ""
    return "https://arxiv.org/pdf/" + (revision or identifier)


def _past(path, today):
    """Read only publication history. Nothing from a past review is republished."""
    if not path.is_file():
        return {}
    try:
        history = json.loads(path.read_bytes()).get("digest_history", {})
        return {key: day for key, day in history.items()
                if isinstance(day, str) and date.fromisoformat(day) <= today}
    except (AttributeError, OSError, TypeError, ValueError, RecursionError):
        return {}


def daily_digest(papers, today, previous):
    """Hold the day's valid recommendations across builds, then prefer fresh research.

    The feed already groups aliases across tracks. Persist a version-independent
    identity only while it is still publicly eligible. A different review date,
    a change in rank, or the same paper in another track cannot reset it.
    """
    history = _past(previous, today)
    day, recent = today.isoformat(), (today - timedelta(days=6)).isoformat()
    retained, choices = {}, []
    for paper in papers:
        if paper["status"] not in COMPLETED | {"queued"}:
            continue
        key = reference(paper.get("manuscript", ""))
        if not key:
            continue
        last = history.get(key)
        if last:
            retained[key] = last
            if last != day:
                continue
        review = paper.get("review")
        if (not review or not review.get("evidence") or paper["priority"] > 2
                or not review.get("date") or review["date"] > day):
            continue
        published = paper["published"]
        if published and published > day:
            continue
        rank = (last != day, published < recent, review["date"] < recent,
                paper["tier"], paper["priority"], -date.fromisoformat(review["date"]).toordinal(),
                paper["detail"])
        choices.append((rank, key, paper))
    selected, used = [], set()
    for _, key, paper in sorted(choices, key=lambda x: x[0]):
        if key in used:
            continue
        selected.append(paper["detail"])
        retained[key] = day
        used.add(key)
        if len(selected) == 8:
            break
    return dict(digest=selected, digest_history=retained)
