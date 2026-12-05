"""Public Daily Papers listings. Never ingest submitter profiles or social metadata."""
from __future__ import annotations

import json
import re
from datetime import date

from paper_scout.deduplication import normalize_arxiv_id
from paper_scout.http import HttpClient
from paper_scout.models import PaperCandidate


class DailyPapers:
    def __init__(self, http=None):
        self.http = http or HttpClient(retries=2, min_interval_seconds=0.25)

    def listing(self, params, start: date, end: date):
        rows = json.loads(self.http.get_text("https://huggingface.co/api/daily_papers", params=params))
        if not isinstance(rows, list):
            raise ValueError("unexpected Daily Papers payload")
        papers = []
        for rank, row in enumerate(rows[:params["limit"]], 1):
            item = row["paper"]
            arxiv = normalize_arxiv_id(item.get("id"))
            submitted = (item.get("submittedOnDailyAt") or row.get("publishedAt") or "")[:10]
            if not arxiv or not re.fullmatch(r"\d{4}\.\d{4,5}", arxiv) or not item.get("title"):
                continue
            if not start.isoformat() <= submitted <= end.isoformat():
                continue
            raw = {"upvotes": item.get("upvotes")}
            if isinstance(item.get("githubRepo"), str):
                raw["github_repo"] = item["githubRepo"]
            if params.get("sort") == "trending":
                raw["hf_rank"] = rank  # position in the global API response, before date filtering
            papers.append(PaperCandidate(
                item["title"], [a["name"] for a in item.get("authors", []) if a.get("name")],
                item.get("summary") or "", "huggingface", arxiv, arxiv_id=arxiv,
                url=f"https://arxiv.org/abs/{arxiv}", published_date=(item.get("publishedAt") or "")[:10] or None,
                raw=raw))
        return len(rows), papers
