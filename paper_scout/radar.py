"""Publish discovery-only notes independently from the existing feed and scientific gate."""
from contextlib import ExitStack
from datetime import UTC, date
import json
import os
from pathlib import Path
import re
from types import SimpleNamespace

import jsonschema

from paper_scout import preliminary, reading, subject_tiers
from paper_scout.coverage_operations import COMPLETED, _time
from paper_scout.radar_digest import daily_digest, manuscript_url
from paper_scout.evidence_context import digest, resolve_evidence_ids
from paper_scout.preliminary_pilot import candidate, exclusion_index, readonly
from paper_scout.promotion_gate import request_payload
from paper_scout.promotion_protocol import (
    ADJUDICATOR_MODEL, ASSESSMENT_VERSION, DEFERRED_OUTCOME, GATE_VERSION, PRIMARY_MODEL,
    context_from_dict, disagreement, validate_deferred_receipt, validate_receipt,
)
from paper_scout.quality_models import QualityAssessment
from paper_scout.runtime_snapshot import STATE_PATHS


def _day(value):
    try:
        return date.fromisoformat(value).isoformat()
    except (TypeError, ValueError):
        return ""


def _eligible_blocks(ctx, vote):
    blocks = resolve_evidence_ids(vote["evidence_ids"], ctx, expected_context_id=ctx.context_id)
    if not all(b.pages and b.eligible for b in blocks):
        raise ValueError("unlocatable evidence")
    return blocks


def from_science(record, public, status):
    """Project the original reviewer text only. Never convert notes back into a receipt."""
    quality = public["scholarly_quality"]
    if (record["canonical_id"] != public["canonical_id"] or public.get("assessment_earlier_revision")
            or record["quality_gate_version"] != GATE_VERSION or record["assessment_version"] != ASSESSMENT_VERSION
            or record["assessment_scope"] != "full_text" or quality.get("manual_override")
            or quality.get("gate_version") != GATE_VERSION
            or any(record[k] != quality.get(k) for k in ("source_content_hash", "assessed_at"))
            or record["coverage"]["evidence_context_id"] != quality["coverage"]["evidence_context_id"]):
        raise ValueError("wrong receipt or manuscript")
    assessment = QualityAssessment.from_dict(record)
    receipt = assessment.execution
    ctx = context_from_dict(receipt["context"])
    if (not preliminary.complete(ctx, assessment.coverage) or receipt["injection_scan"]["matches"]
            or receipt["primary_model"] != PRIMARY_MODEL or receipt["adjudicator_model"] != ADJUDICATOR_MODEL):
        raise ValueError("ineligible review")
    if status == "queued" and receipt["outcome"] == DEFERRED_OUTCOME:
        validate_deferred_receipt(assessment)
        original = json.loads(receipt["adjudication"]["request_coverage_json"])
        settings = SimpleNamespace(provider="google", model=PRIMARY_MODEL)
        body = request_payload("primary", settings, ctx, original)
        if digest(json.dumps(body, ensure_ascii=False, sort_keys=True)) != receipt["calls"][0]["request_sha256"]:
            raise ValueError("stale deferred request")
    elif status in COMPLETED and receipt["outcome"] == "success":
        expected = {"screened": "pass", "inconclusive": "uncertain", "insufficient": "insufficient"}[status]
        if (quality.get("status") != expected or assessment.quality_status != expected
                or (quality.get("verified_promotion") is True) != (status == "screened")):
            raise ValueError("scientific badge mismatch")
        validate_receipt(assessment)
    else:
        raise ValueError("not a completed review")
    primary = receipt["primary"]
    blocks = _eligible_blocks(ctx, primary)
    result = dict(model=PRIMARY_MODEL, origin="production", contribution=primary["scoped_contribution"],
                  method=primary["method_assessment"], findings=primary["evaluation_assessment"],
                  support=primary["claim_evidence_alignment"], limitations=primary["limitations"],
                  problem="From the title · " + public["title"], evidence=[preliminary.excerpt(b) for b in blocks[:3]])
    if status in COMPLETED:
        result["screen_confidence"] = assessment.confidence
    revision = re.fullmatch(r"https://arxiv\.org/pdf/([0-9]{4}\.[0-9]{4,5}v[1-9][0-9]*)(?:\.pdf)?",
                            assessment.full_text_url or "")
    if revision and manuscript_url(public["canonical_id"], revision[1]):
        result["revision"] = revision[1]
    second = receipt.get("adjudicator")
    if second:
        _eligible_blocks(ctx, second)
        result.update(second=ADJUDICATOR_MODEL, agreement="disagree" if disagreement(primary, second) else "agree",
                      first_position=primary["decision"], second_position=second["promotion_decision"])
        if second["blocking_reasons"]:
            result["concerns"] = " ".join(second["blocking_reasons"])
    return result, assessment.assessed_at


def from_pilot(db, public):
    """Require a paid, current, version-specific task and recheck all source bindings."""
    key = public["canonical_id"]
    row = db.execute("""SELECT n.source,n.response,n.ended,n.reference,c.owner,n.revision
        FROM discovery_notes_v1 n JOIN operational_provider_calls c USING(reference)
        WHERE n.canonical=? AND n.status='complete' AND c.provider='google' AND c.model=?
        AND c.benchmark=1 AND c.basis='estimated' AND c.debit>0""", (key, PRIMARY_MODEL)).fetchone()
    if not row:
        return None
    raw, response, stamp, reference, owner, revision = row
    columns = {r[1] for r in db.execute("PRAGMA table_info(discovery_notes_v1)")}
    if "origin" in columns:
        if "released" not in columns:
            return None
        origin, released = db.execute("SELECT origin,released FROM discovery_notes_v1 WHERE reference=?",
                                      (reference,)).fetchone()
        if origin not in ("pilot", "preliminary"):
            raise ValueError("unrecognized preliminary provenance")
        from paper_scout.recurring import route_enabled
        if released != 1 or (origin == "preliminary" and not route_enabled()):
            return None
    else:
        origin = "pilot"
    paper, current = candidate(db, key)
    source = json.loads(raw)
    if (source["context"]["canonical_id"] != key or source["revision"] != revision or revision != current
            or paper.title != public["title"] or public.get("assessment_earlier_revision")
            or preliminary.request(source)[0] + "-" + owner != reference):
        raise ValueError("mismatched discovery review")
    result = preliminary.parse(source, json.loads(response))
    result.update(origin=origin, revision=revision)
    return result, stamp


def historical_source(public, status, dbs):
    """Match the receipt owner across a supported OpenAlex/arXiv metadata merge.

    A public alias is a lookup hint only. The publisher binds the original
    manuscript hash, timestamp, full-text URL and evidence context independently.
    """
    quality = public["scholarly_quality"]
    aliases = set(public.get("feed_identities") or ())
    key = public["canonical_id"]
    owners = {key}
    alternate = False
    source = quality.get("full_text_url") or ""
    if (status in COMPLETED and "canonical:"+key in aliases
            and any(k.startswith("canonical:openalex:") for k in aliases)
            and any(k.startswith("canonical:arxiv:") for k in aliases)):
        alternate = True
        arxiv = {k.removeprefix("canonical:") for k in aliases
                 if k.startswith(("canonical:arxiv:", "arxiv:"))}
        oa = {k.removeprefix("canonical:") for k in aliases
              if k.startswith(("canonical:openalex:", "openalex:"))}
        if len(arxiv)!=1 or len(oa)!=1 or key not in arxiv | oa:
            return None
        name = next(iter(arxiv))
        match = re.fullmatch(r"https://arxiv\.org/pdf/([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?(?:\.pdf)?",source)
        if (not match or name != "arxiv:"+match[1] or name not in aliases
                or public.get("arxiv_id") != match[1] or next(iter(oa)) not in aliases
                or (public.get("openalex_id") and "openalex:"+public["openalex_id"] not in oa)
                or quality.get("assessment_version") != ASSESSMENT_VERSION
                or quality.get("assessment_scope") != "full_text" or not quality.get("full_text_assessed")
                or quality.get("suppressed") or public.get("assessment_earlier_revision")):
            return None
        current = re.fullmatch(r"https?://arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?(?:\.pdf)?",
                               re.split(r"[?#]",public.get("url") or "",maxsplit=1)[0])
        if current and (current[1]!=match[1] or (current[2] and current[2]!=match[2])):
            return None
        owners = arxiv | oa
    matches = {}
    for db in dbs:
        for owner in sorted(owners):
            for (raw,) in db.execute("""SELECT payload_json FROM paper_quality_assessments
                      WHERE canonical_id=? AND source_content_hash=? AND assessed_at=?""",
                      (owner,quality["source_content_hash"],quality["assessed_at"])):
                obj = json.loads(raw)
                if obj["canonical_id"] != owner or (alternate and obj.get("full_text_url") != source):
                    return None
                matches[json.dumps(obj,sort_keys=True)] = obj
        if alternate and db.execute("PRAGMA table_info(arxiv_versions)").fetchone():
            for revision, receipt_id in db.execute(
                    "SELECT revision,receipt_id FROM arxiv_versions WHERE arxiv_id=?", (match[1],)):
                if revision and (not match[2] or revision>int(match[2][1:])):
                    return None
                if receipt_id is not None and db.execute("""SELECT 1 FROM paper_quality_assessments
                      WHERE id<=? AND canonical_id IN (?,?) AND source_content_hash=? AND assessed_at=?""",
                      (receipt_id,*sorted(owners),quality["source_content_hash"],quality["assessed_at"])).fetchone():
                    return None
    if len(matches) != 1:
        return None
    record = next(iter(matches.values()))
    # Keep the exported metadata key and the immutable receipt untouched.
    result, stamp = from_science(record,public | dict(canonical_id=record["canonical_id"]),status)
    if alternate:
        if match[2]:
            result["revision"] = match[1]+match[2]
        result["_bound_source"] = name
    return result,stamp


def lookup(public, status, dbs, pilot):
    if status not in COMPLETED | {"queued"} or public.get("assessment_earlier_revision"):
        return None
    q = public["scholarly_quality"]
    if q.get("gate_version") == GATE_VERSION and q.get("assessed_at") and q.get("source_content_hash"):
        return historical_source(public,status,dbs)
    if pilot and status == "queued" and not q.get("assessed_at"):
        return from_pilot(dbs[0], public)
    return None


def build(root, entries, snapshot, state_root, *, publish_notes):
    """Read only allowlisted identities. No scientific result from reserved units enters Radar."""
    snapshot = snapshot.astimezone(UTC)
    index, blocked, dbs, pilot_keys = {}, set(), [], set()
    papers, observations = [], []
    with ExitStack() as stack:
        if publish_notes and all((state_root / p).is_file() for p in STATE_PATHS):
            index, blocked, _ = exclusion_index(state_root)
            dbs = [stack.enter_context(readonly(state_root / p)) for p in STATE_PATHS]
            if dbs[0].execute("PRAGMA table_info(discovery_notes_v1)").fetchone():
                pilot_keys = {k for k, in dbs[0].execute("SELECT canonical FROM discovery_notes_v1 WHERE status='complete'")}
        for entry in entries:
            key, detail = entry["radar_key"], entry["detail"]
            if not re.fullmatch(r"(?:(?:deep-research|engram|computer-vision)/)?papers/[\w.-]+\.html", detail):
                raise ValueError("unsafe public detail")
            identity = index.get("canonical:" + key)
            allowed = bool(identity and identity not in blocked and not any(
                index.get(a, a) in blocked for a in entry["radar_aliases"]))
            status = entry["status_key"] if allowed else "details"
            if status == "historical":
                status = "details"
            suggestions = reading.recommend(entry["title"], entry["radar_abstract"], entry["topics"])
            subject = subject_tiers.classify(entry["title"], entry["radar_abstract"], entry["topics"])
            seen = _time(entry["first_seen_at"])
            row = dict(title=entry["title"], detail=detail, seen=seen.date().isoformat() if seen else "",
                       seen_at=seen.isoformat() if seen else "",
                       published=_day(entry.get("original_publication", entry.get("publication_date"))),
                       status=status,
                       tier=subject["tier"], tier_reasons=subject["tier_reasons"],
                       **{k: suggestions[k] for k in ("priority", "topics", "reasons")})
            stamp = None
            link_key = key
            if allowed and (status in COMPLETED or
                            (status == "queued" and (key in pilot_keys or entry.get("assessed_at")))):
                try:
                    public = json.loads((root / detail).with_suffix(".json").read_bytes())
                    if public["canonical_id"] != key or public["detail_page"] != "papers/" + Path(detail).name:
                        raise ValueError("unbound publication")
                    if not set(public.get("feed_identities",())).issubset(entry["radar_aliases"]):
                        raise ValueError("unchecked publication identity")
                    pair = lookup(public, status, dbs, key in pilot_keys)
                    if pair:
                        review, raw_stamp = pair
                        stamp = _time(raw_stamp)
                        if not stamp or stamp > snapshot:
                            raise ValueError("invalid review time")
                        review.setdefault("opportunity", suggestions["opportunity"])
                        review.update(date=stamp.date().isoformat(), reviewed_at=stamp.isoformat(),
                                      reading=suggestions["reading"],
                                      relevance=suggestions["relevance"])
                        if not all(isinstance(review[k], str) and review[k].strip() for k in preliminary.FIELDS):
                            raise ValueError("missing fields")
                        link_key = review.pop("_bound_source",key)
                        row["review"] = review
                except (KeyError, ValueError, TypeError, IndexError, AttributeError, OSError, jsonschema.ValidationError):
                    # An unverifiable observation is absent, never a negative judgment.
                    stamp = None
            if allowed:
                url = manuscript_url(link_key, row.get("review", {}).get("revision"))
                if url:
                    row["manuscript"] = url
            papers.append(row)
            shown = row.get("review", {})
            assessed = None
            if allowed and status in COMPLETED:
                assessed = _time(entry.get("assessed_at"))
                if not assessed and shown.get("origin") == "production":
                    assessed = stamp
            observations.append((status, seen, stamp, bool(shown.get("second")), row["tier"],
                                 row["published"], detail, shown.get("origin"), assessed))
    data = dict(as_of=snapshot.date().isoformat(), snapshot_utc=snapshot.isoformat(),
                directions=reading.DIRECTIONS, priorities=reading.PRIORITIES, papers=papers)
    if publish_notes:
        data.update(daily_digest(papers, snapshot.date(), root / "data/radar.json"))
    return data, observations


def publish(root, entries, snapshot, state_path, navigation, *, partial=False):
    # build-site runs before the final cross-track build-feed. A partial set
    # cannot retire past selections or establish a new daily digest.
    if partial and (root / "data/radar.json").is_file() and (root / "radar.html").is_file():
        return None
    path = Path(state_path).resolve()
    enabled = os.environ.get("PAPER_SCOUT_RADAR_NOTES") == preliminary.VERSION
    data, observations = build(root, entries, snapshot, path.parent.parent, publish_notes=enabled)
    (root / "data").mkdir(exist_ok=True)
    (root / "data/radar.json").write_text(json.dumps(data, separators=(",", ":"))+"\n")
    template = (Path(__file__).parent / "templates/radar.html").read_text()
    (root / "radar.html").write_text(template.replace("<!--NAVIGATION-->", navigation))
    return observations
