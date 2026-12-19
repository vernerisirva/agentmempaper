"""Private, read-only study source preparation. Never send earlier judgments to a model."""
from __future__ import annotations

from datetime import date
import json
from pathlib import Path
import re

from paper_scout import preliminary, reading, subject_tiers
from paper_scout.preliminary_pilot import exclusion_index, readonly
from paper_scout.promotion_protocol import context_from_dict, reviewer_directed_text, validate_receipt
from paper_scout.quality_models import QualityAssessment
from paper_scout.runtime_snapshot import STATE_PATHS
from .evaluation import classify_flags


def verified(source):
    ctx = context_from_dict(source["context"])
    revision = source["revision"]
    if revision.startswith("sha256:"):
        if (revision != "sha256:" + ctx.source_hash or source["policy"] != preliminary.VERSION
                or not preliminary.complete(ctx, source["coverage"]) or reviewer_directed_text(ctx.text)):
            raise ValueError("invalid or incomplete archived context")
        url = source["coverage"]["manuscript_identity"]["source_url"]
        if not re.fullmatch(r"https://arxiv\.org/pdf/" + re.escape(ctx.canonical_id[6:])
                            + r"(?:v[1-9]\d*)?(?:\.pdf)?", url):
            raise ValueError("archived source mismatch")
        preliminary.note_request(ctx, revision)
    else:
        preliminary.request(source)
    return ctx


def pool(root, roster, day, fresh=()):
    """Exclude aliases before opening individual receipts. Require a verified exact context."""
    index, blocked, seen = exclusion_index(root)
    rows, sources, used, hashes = [], {}, set(), set()
    live = {}
    for r in roster:
        key = r["radar_key"]
        if (r.get("status_key") not in {"screened", "insufficient", "inconclusive", "queued"}
                or not re.fullmatch(r"arxiv:\d{4}\.\d{4,5}", key)
                or not re.fullmatch(r"(?:(?:deep-research|engram|computer-vision)/)?papers/[\w.-]+\.html",
                                    r["detail"])
                or not r.get("radar_aliases") or index.get("canonical:" + key) in blocked
                or any(index.get(a, a) in blocked for a in r["radar_aliases"])):
            continue
        live[key] = r

    def add(source, flags):
        if source["context"]["canonical_id"] not in live:
            return
        ctx = verified(source)
        key = ctx.canonical_id
        row = live[key]
        group = index.get("canonical:" + key)
        if (not group or group in blocked or group in used or ctx.source_hash in hashes
                or ("assessed" not in flags and group in seen)):
            return
        published = date.fromisoformat(row["publication_date"][:10])
        if published > day:
            return
        args = row["title"], row["radar_abstract"], row["topics"]
        rec = reading.recommend(*args)
        rows.append(dict(canonical_id=key, context_id=ctx.context_id, revision=source["revision"],
                         published=published.isoformat(), tier=subject_tiers.classify(*args)["tier"],
                         priority=rec["priority"], pages=source["coverage"]["source_pages"],
                         topics=rec["topics"], flags=flags+classify_flags(ctx.text)))
        sources[ctx.context_id] = source
        hashes.add(ctx.source_hash)
        used.add(group)

    for source in fresh:
        add(source, [])
    for filename in STATE_PATHS:
        with readonly(Path(root)/filename) as db:
            for key, in db.execute("""SELECT DISTINCT canonical_id FROM paper_quality_assessments
                                    WHERE canonical_id LIKE 'arxiv:%' ORDER BY canonical_id"""):
                group = index.get("canonical:" + key)
                if (key not in live or not group or group in used or group in blocked
                        or not re.fullmatch(r"arxiv:\d{4}\.\d{4,5}", key)):
                    continue
                entry = live[key]
                public = json.loads((Path("docs") / entry["detail"]).with_suffix(".json").read_bytes())
                q = public["scholarly_quality"]
                if (public["canonical_id"] != key or public.get("assessment_earlier_revision")
                        or public.get("detail_page") != "papers/" + Path(entry["detail"]).name
                        or q.get("manual_override") or not q.get("source_content_hash")):
                    continue
                hit = db.execute("""SELECT payload_json FROM paper_quality_assessments
                                 WHERE canonical_id=? AND source_content_hash=? AND assessed_at=?""",
                                 (key, q["source_content_hash"], q.get("assessed_at"))).fetchone()
                if not hit:
                    continue
                record = json.loads(hit[0])
                receipt = record.get("execution") or {}
                if (receipt.get("outcome") != "success" or record.get("canonical_id") != key
                        or record.get("source_content_hash") != q["source_content_hash"]
                        or record.get("assessment_scope") != "full_text"
                        or receipt.get("injection_scan", {}).get("matches")):
                    continue
                try:
                    validate_receipt(QualityAssessment.from_dict(record))
                    ctx = receipt["context"]
                    if (ctx["canonical_id"] != key or ctx["source_hash"] != q["source_content_hash"]
                            or ctx["context_id"] != q["coverage"]["evidence_context_id"]):
                        continue
                    flags = ["assessed"]
                    if record["quality_status"] != "pass":
                        flags.append("limited")
                    if record["quality_status"] == "uncertain" or (receipt.get("adjudicator") or {}).get("blocking_reasons"):
                        flags.append("difficult")
                    add(dict(context=ctx, coverage=record["coverage"], policy=preliminary.VERSION,
                             revision="sha256:"+ctx["source_hash"]), flags)
                except (KeyError, TypeError, ValueError, AttributeError):
                    continue
    return rows, sources
