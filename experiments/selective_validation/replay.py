"""One fixed development panel. Read-only, no keys, calls or publication."""
import argparse
from collections import Counter
from contextlib import closing
import csv
from hashlib import sha256
import json
from pathlib import Path
import sqlite3

from experiments.provider_review.benchmark import SAMPLE, payload_for
from paper_scout import selective
from paper_scout.promotion_protocol import (
    PRIMARY_MODEL, ADJUDICATOR_MODEL, BLIND_PROMOTION_GATE_VERSIONS,
    canonical_json, context_from_dict, parse_response, validate_receipt,
)
from paper_scout.provider_budget import MINI, USD
from paper_scout.quality_models import QualityAssessment
from paper_scout.runtime_snapshot import STATE_PATHS


PANEL = Path(__file__).with_name("development.csv")
PANEL_HASH = "e24f52f77e808aba8b7cb99a81dfa6e88ae5db9e63f82bafd2239d34c6f36ee8"
SAMPLE_HASH = "e9d2e28b0f2ddcd04bf0143b7b56f9daf08c39d8760e259f7df1fa1e5554ca7d"


def panel():
    if sha256(PANEL.read_bytes()).hexdigest() != PANEL_HASH or sha256(SAMPLE.read_bytes()).hexdigest() != SAMPLE_HASH:
        raise ValueError("the frozen sample changed")
    with SAMPLE.open() as stream:
        audit = {r["canonical_id"] for r in csv.DictReader(stream) if r["split"] == "audit"}
    with PANEL.open() as stream:
        ids = {r["canonical_id"]: r["context_id"] for r in csv.DictReader(stream)}
    if len(ids) != 109 or len(set(ids.values())) != 109 or not ids.keys() <= audit:
        raise ValueError("unexpected development membership")
    return ids


def _db(path):
    return closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True))


def _independent(ledger, obj):
    ctx, _, body = payload_for(obj, MINI, "adjudicator")
    ref = "blind-v1-" + sha256(json.dumps(body).encode()).hexdigest()
    result = ledger.execute("""SELECT summary,judgment,debit FROM operational_benchmark_reviews
        JOIN operational_provider_calls USING(reference)
        WHERE reference=? AND benchmark=1 AND wrong_model=0 AND provider='openai'
        AND model=? AND debit>0 AND basis='estimated'""", (ref, MINI)).fetchall()
    if len(result) != 1:
        raise ValueError("missing or ambiguous paid benchmark record")
    summary, raw, debit = result[0]
    s = json.loads(summary)
    if (s["reference"], s["paper"], s["context_id"], s["model"], s["role"]) != (
            ref, ctx.canonical_id, ctx.context_id, MINI, "adjudicator"):
        raise ValueError("unmatched independent review")
    if s["status"] != "valid":
        return None, debit
    vote = parse_response(raw, "adjudicator", ctx)
    if (vote["promotion_decision"] != s["decision"] or not vote["evidence_ids"]
            or vote["evaluation_independence"]["concern"] != s["concern"]
            or len(vote["evidence_ids"]) != s["evidence"]):
        raise ValueError("unsubstantiated decision")
    return vote, debit


def cases(root):
    if not selective.enabled():
        raise ValueError("enable only the versioned shadow experiment")
    wanted = panel()
    seen, hashes = set(), set()
    with _db(root / STATE_PATHS[0]) as ledger:
        for path in STATE_PATHS:
            with _db(root / path) as db:
                for key, context_id in wanted.items():
                    for raw, in db.execute("SELECT payload_json FROM paper_quality_assessments WHERE canonical_id=?",
                                           (key,)):
                        obj = json.loads(raw)
                        e = obj.get("execution") or {}
                        if (e.get("context") or {}).get("context_id") != context_id or e.get("outcome") != "success":
                            continue
                        if (key in seen or obj["source_content_hash"] in hashes or obj["canonical_id"] != key
                                or obj["quality_gate_version"] not in BLIND_PROMOTION_GATE_VERSIONS
                                or e["primary_model"] != PRIMARY_MODEL or e["adjudicator_model"] != ADJUDICATOR_MODEL
                                or e["coverage_gate"]["status"] != "pass"
                                or obj["coverage"]["extraction_complete"] is not True
                                or obj["coverage"]["omitted_body_characters"] != 0):
                            raise ValueError("ineligible or duplicated development manuscript")
                        validate_receipt(QualityAssessment.from_dict(obj))
                        seen.add(key)
                        hashes.add(obj["source_content_hash"])
                        mini, debit = _independent(ledger, obj)
                        deepseek = e.get("adjudicator")
                        context = context_from_dict(e["context"])
                        if not selective.complete(context, obj["coverage"]):
                            raise ValueError("partial or unbound manuscript")
                        for vote in (e["primary"], mini, deepseek):
                            if vote:
                                selective.check_citations(context, vote)
                        calls = [c for c in e["calls"] if c["kind"] == "adjudicator"]
                        yield dict(primary=e["primary"], mini=mini, deepseek=deepseek, mini_nanos=debit,
                                   router_calls=len(calls),
                                   router_first_invalid=bool(calls and calls[0]["status"] != "success"),
                                   router_usd=sum(c["usage"]["cost_usd"] for c in calls) if deepseek else None)
    if seen != wanted.keys():
        raise ValueError("incomplete panel")


def compare(rows):
    counts = Counter()
    modes = {k: Counter() for k in ("disagreement", "with_audit", "selective", "all")}
    reasons = Counter()
    for row in rows:
        counts["cases"] += 1
        counts["mini_nanos"] += row["mini_nanos"]
        first, second, third = row["primary"], row["mini"], row["deepseek"]
        if not second:
            counts["technical_failures"] += 1
            continue
        flags = selective.reasons(first, second)
        reasons.update(flags)
        for mode, totals in modes.items():
            escalate = (mode == "all" or (mode == "selective" and bool(flags))
                        or "decision_disagreement" in flags or (mode == "with_audit" and "audit" in flags))
            if escalate:
                totals["requested"] += 1
                if third is None:
                    totals["missing"] += 1
                    continue
                totals["available"] += 1
                totals["router_calls"] += row["router_calls"]
                totals["first_invalid"] += row["router_first_invalid"]
                totals["historical_usd"] += row["router_usd"]
            if first["decision"] == second["promotion_decision"] == "pass":
                if third and third["promotion_decision"] == "uncertain":
                    totals["additional_objections" if escalate else "unseen_objections"] += 1
    return dict(policy=selective.VERSION, counts=dict(counts), modes=modes, signals=reasons,
                mini_usd=counts["mini_nanos"] / USD)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    print(canonical_json(compare(cases(parser.parse_args().snapshot))))
