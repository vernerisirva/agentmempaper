"""Paired, blind replication from verified public-paper receipts. No promotion path."""
from contextlib import closing
import csv
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from time import monotonic
from types import SimpleNamespace
from urllib.error import HTTPError
from urllib.request import build_opener, Request

from paper_scout import daily_budget, provider_suspension
from paper_scout.http import _NoRedirect
from paper_scout.promotion_gate import request_payload, MAX_INPUT_BYTES, MAX_OUTPUT_TOKENS
from paper_scout.promotion_protocol import (
    PRIMARY_MODEL, ADJUDICATOR_MODEL, BLIND_PROMOTION_GATE_VERSIONS,
    context_from_dict, parse_response, validate_receipt, validate_pair, ResponseContractError,
)
from paper_scout.quality_models import QualityAssessment
from paper_scout.quality_llm import _reported_usage
from paper_scout.provider_budget import MINI, NANO
from paper_scout.runtime_snapshot import STATE_PATHS

SAMPLE = Path(__file__).resolve().parents[1] / "science_audit" / "sample.csv"
URL = {"google": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
       "openai": "https://api.openai.com/v1/chat/completions"}


def matched(obj, public):
    q = public["scholarly_quality"]
    return (obj["canonical_id"] == public["canonical_id"]
            and all(obj[k] == q[k] for k in ("source_content_hash", "assessed_at"))
            and obj["coverage"]["evidence_context_id"] == q["coverage"]["evidence_context_id"])


def cases(root):
    """Fixed order, balanced conflict and promotion strata, no test-set access."""
    with SAMPLE.open() as stream:
        chosen = [r for r in csv.DictReader(stream)
                  if r["split"] == "audit" and r["stratum"] in ("promoted", "conflict", "primary_uncertain")]
    eligible = {r["canonical_id"]: json.loads((SAMPLE.parents[2] / r["detail_json"]).read_text())
                for r in chosen}
    found = {}
    for filename in STATE_PATHS:
        path = (root / filename).resolve()
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
            for key, raw in db.execute("""SELECT canonical_id,payload_json FROM paper_quality_assessments
                    WHERE assessed_at >= '2026-12-01' AND assessed_at < '2026-12-19' ORDER BY id"""):
                if key not in eligible:
                    continue
                obj = json.loads(raw)
                e = obj.get("execution") or {}
                if (e.get("outcome") != "success" or obj.get("quality_gate_version") not in BLIND_PROMOTION_GATE_VERSIONS
                        or e.get("primary_model") != PRIMARY_MODEL or e.get("adjudicator_model") != ADJUDICATOR_MODEL
                        or e.get("coverage_gate", {}).get("status") != "pass"
                        or obj["coverage"].get("omitted_body_characters") != 0
                        or not obj.get("full_text_url", "").startswith("https://arxiv.org/")):
                    continue
                if not matched(obj, eligible[key]):
                    continue
                validate_pair(e["primary_model"], e["adjudicator_model"])
                validate_receipt(QualityAssessment.from_dict(obj))
                found[key] = obj if key not in found else None
    groups = {k: [] for k in ("promoted", "conflict", "primary_uncertain")}
    seen = set()
    for row in chosen:
        obj = found.get(row["canonical_id"])
        if not obj or obj["source_content_hash"] in seen:
            continue
        seen.add(obj["source_content_hash"])
        groups[row["stratum"]].append(obj)
    for i in range(14):
        for stratum, rows in groups.items():
            if i < min(len(rows), 4 if stratum == "primary_uncertain" else 14):
                yield stratum, rows[i]


def openai_schema(node):
    # The wire subset lacks uniqueItems. Local validation still uses the
    # original strict promotion schema including identity and unique evidence.
    if isinstance(node, dict):
        if "enum" in node:
            node["type"] = "string"
        node.pop("uniqueItems", None)
        for value in node.values():
            openai_schema(value)


def payload_for(obj, model, role):
    ctx = context_from_dict(obj["execution"]["context"])
    # Never forward a stored coverage object. Context includes every verified
    # evidence block. Only bounded numeric counters can accompany it.
    coverage = {k:obj["coverage"][k] for k in ("source_pages", "extracted_pages", "omitted_body_characters",
                "selected_characters") if type(obj["coverage"].get(k)) is int
                and 0 <= obj["coverage"][k] <= MAX_INPUT_BYTES}
    if model == PRIMARY_MODEL:
        settings = SimpleNamespace(provider="google", model=model)
        return ctx, "google", request_payload(role, settings, ctx, coverage)
    if model not in (MINI, NANO):
        raise ValueError("unapproved benchmark model")
    # Use the same manuscript, prompt and compact coverage as the independent
    # role. Remove every provider-specific parameter before dispatch.
    settings = SimpleNamespace(provider="openrouter", model=ADJUDICATOR_MODEL)
    original = request_payload(role, settings, ctx, coverage)
    body = dict(model=model, messages=original["messages"], response_format=original["response_format"],
                store=False, reasoning_effort="low", max_completion_tokens=MAX_OUTPUT_TOKENS)
    openai_schema(body["response_format"]["json_schema"]["schema"])
    if len(json.dumps(body).encode()) > MAX_INPUT_BYTES:
        raise ValueError("oversized benchmark request")
    return ctx, "openai", body


def review(ledger, obj, model, role, get_key):
    """Single request. The caller must checkpoint a fresh exclusive day claim first."""
    ctx, provider, payload = payload_for(obj, model, role)
    provider_suspension.check(provider)
    wire = json.dumps(payload).encode()
    reference = "blind-v1-" + sha256(wire).hexdigest()
    api_key = get_key(provider)
    if not api_key:
        raise ValueError("credential unavailable")
    req = Request(URL[provider], wire, {"Authorization": "Bearer " + api_key, "Content-Type":"application/json"})
    ledger.reserve(reference, provider, payload, benchmark=True)
    started = monotonic()
    report = dict(model=model, role=role, status="invalid", paper=ctx.canonical_id,
                  context_id=ctx.context_id, reference=reference)
    result, usage, limits = {}, {}, {}
    wrong = False
    try:
        if ledger.day != daily_budget.utc_day():
            ledger.settle(reference, {}, unsent=True)
            raise RuntimeError("reservation expired")
        with build_opener(_NoRedirect).open(req, timeout=100) as response:
            # Account-specific limits go to the operator only, never the public results.
            limits = {k:int(v) for k,v in response.headers.items()
                      if k.lower() in ("x-ratelimit-limit-requests","x-ratelimit-limit-tokens") and v.isdigit()}
            data = json.load(response)
        if not isinstance(data, dict):
            raise ValueError
        usage = _reported_usage(data)
        wrong = ("model" in data or not data.get("error")) and data.get("model") != model
        if data.get("error"):
            raise RuntimeError("embedded_provider_error")
        choice, = data["choices"]
        if wrong or choice.get("finish_reason") != "stop" or choice["message"].get("refusal"):
            raise ValueError
        result = parse_response(choice["message"]["content"], role, ctx)
        report.update(status="valid", decision=result.get("decision", result.get("promotion_decision")),
                      concern=result["evaluation_independence"]["concern"], evidence=len(result["evidence_ids"]))
    except RuntimeError as exc:
        if str(exc) != "embedded_provider_error":
            raise
        report["status"] = "provider_error"
    except HTTPError as exc:
        report["status"] = "http_" + str(exc.code)
        try:
            with exc:
                body = json.loads(exc.read(65536))
            if isinstance(body, list) and len(body) == 1:
                body = body[0]
            if isinstance(body, dict):
                usage = _reported_usage(body)
                wrong = "model" in body and body["model"] != model
        except (OSError, ValueError, RecursionError):
            pass
    except OSError:
        report["status"] = "transport"
    except ResponseContractError as exc:
        report["status"] = exc.reason if exc.reason in ("identity", "schema", "syntax") else "contract"
    except (KeyError, ValueError, TypeError):
        report["status"] = "invalid"
    report.update(seconds=round(monotonic()-started, 3), prompt=usage.get("prompt_tokens"),
                  completion=usage.get("completion_tokens"), cached=usage.get("cached_prompt_tokens"))
    # Keep only verified judgments in the private experiment table. It cannot
    # participate in the scientific tables, candidate selection or publication.
    with closing(sqlite3.connect(ledger.path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS operational_benchmark_reviews(
            reference TEXT PRIMARY KEY, summary TEXT NOT NULL, judgment TEXT NOT NULL,
            usage TEXT NOT NULL, wrong_model INTEGER NOT NULL)""")
        db.execute("INSERT INTO operational_benchmark_reviews VALUES(?,?,?,?,?)",
                   (reference, json.dumps(report), json.dumps(result), json.dumps(usage), int(wrong)))
    report["debit"] = ledger.settle(reference, usage, wrong_model=wrong)
    return report, limits
