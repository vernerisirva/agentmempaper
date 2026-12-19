"""Manual discovery pilot. Every provider request consumes a shared benchmark slot."""
from contextlib import closing
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import time
from urllib.request import build_opener, Request

import jsonschema

from paper_scout import daily_budget
from paper_scout.batch_population import identities
from paper_scout.http import _NoRedirect
from paper_scout.models import PaperCandidate
from paper_scout.preliminary import FLAG, VERSION, PILOT_LIMIT, acquire, parse, protected, request
from paper_scout.promotion_protocol import PRIMARY_MODEL
from paper_scout.provider_budget import ProviderLedger, bound
from paper_scout.quality_llm import _reported_usage
from paper_scout.runtime_snapshot import STATE_PATHS


ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
TABLE = """CREATE TABLE IF NOT EXISTS discovery_notes_v1 (
    reference TEXT PRIMARY KEY, canonical TEXT NOT NULL, revision TEXT NOT NULL,
    source TEXT NOT NULL, status TEXT NOT NULL, response TEXT, ended TEXT,
    seconds REAL, usage TEXT)"""


def readonly(path):
    return closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True))


def exclusion_index(root):
    """Transitive identity groups across active and archived tracks, without reading judgments."""
    parents = {}

    def representative(key):
        while parents.setdefault(key, key) != key:
            parents[key] = parents[parents[key]]
            key = parents[key]
        return key

    blocked = protected()
    assessed = set()
    for path in STATE_PATHS:
        with readonly(root / path) as db:
            for k, *values in db.execute("""SELECT canonical_key,title,doi,arxiv_id,openalex_id,
                                             semantic_scholar_id,url FROM papers"""):
                aliases = identities(k, **dict(zip(("title", "doi", "arxiv_id", "openalex_id",
                                                   "semantic_scholar_id", "url"), values)))
                for a in aliases:
                    parents[representative(a)] = representative("canonical:" + k)
            for k, in db.execute("SELECT DISTINCT canonical_id FROM paper_quality_assessments"):
                assessed.update(identities(k))
            if db.execute("PRAGMA table_info(quality_suppressions)").fetchone():
                for k, in db.execute("SELECT canonical_key FROM quality_suppressions WHERE active=1"):
                    blocked.update(identities(k))
            if db.execute("PRAGMA table_info(discovery_notes_v1)").fetchone():
                for k, in db.execute("""SELECT canonical FROM discovery_notes_v1 n WHERE status!='unsent'
                        OR NOT EXISTS (SELECT 1 FROM operational_provider_calls c WHERE c.reference=n.reference
                                       AND c.basis='unsent' AND c.debit=0 AND c.benchmark=0)"""):
                    assessed.update(identities(k))
        blocked.update(daily_budget.missing_receipt_aliases(root / path))
        blocked.update(daily_budget.assessment_claims(root / path, None)[0])
    return ({k: representative(k) for k in parents},
            {representative(k) for k in blocked}, {representative(k) for k in assessed})


def candidate(db, key):
    row = db.execute("""SELECT title,authors_json,abstract,raw_json,arxiv_id,research_topics,
                               published_date,updated_date FROM papers WHERE canonical_key=?""", (key,)).fetchone()
    if not row:
        raise ValueError("not discovered")
    title, authors, abstract, raw, aid, topics, published, updated = row
    if not aid or key != "arxiv:" + aid or not topics or not json.loads(topics) or published != updated:
        raise ValueError("pilot requires a topical original")
    entry = json.loads(raw).get("entry_id", "")
    if not re.fullmatch(r"https?://arxiv\.org/abs/" + re.escape(aid) + "v1", entry):
        raise ValueError("unverified metadata revision")
    return PaperCandidate(title, json.loads(authors), abstract, "arxiv", aid, arxiv_id=aid,
                          published_date=published, updated_date=updated), aid + "v1"


def prepare(root, ids):
    if not 1 <= len(ids) <= 8 or any(not re.fullmatch(r"\d{4}\.\d{4,5}", i) for i in ids):
        raise ValueError("supply one to eight arXiv identifiers")
    index, blocked, seen = exclusion_index(root)
    forbidden = blocked | seen
    sources = []
    with readonly(root / STATE_PATHS[0]) as db:
        for i in ids:
            key = "arxiv:" + i
            group = index.get("canonical:" + key)
            if not group or group in forbidden:
                continue
            try:
                paper, revision = candidate(db, key)
                time.sleep(3.2)
                source = acquire(paper, revision)
                request(source)
            except Exception as exc:
                print("Skipped candidate during acquisition or coverage checks", type(exc).__name__)
                continue
            sources.append(source)
            forbidden.add(group)
            if len(sources) == PILOT_LIMIT:
                break
    return sources


def stage(path, sources):
    """Persist all maximum debits before exposing credentials to the inference step."""
    if not 1 <= len(sources) <= PILOT_LIMIT:
        raise ValueError("no eligible work or pilot too large")
    day = daily_budget.utc_day()
    items = [(request(s), s) for s in sources]
    aliases = {a for _, s in items for a in identities(s["context"]["canonical_id"])}
    owner = daily_budget.reserve_day(path, day, candidates=aliases, needs_router=False)
    if not owner:
        raise ValueError("no free reservation")
    daily_budget.start_day(path, day, owner)
    ledger = ProviderLedger(path, day, owner)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute(TABLE)
        db.execute("""CREATE UNIQUE INDEX IF NOT EXISTS discovery_one_dispatch_v1
                      ON discovery_notes_v1(canonical) WHERE status!='unsent'""")
        for (reference, body, _), source in items:
            reference += "-" + owner
            ledger.reserve_in_transaction(db, reference, "google", body, benchmark=True, batch=False)
            db.execute("""INSERT INTO discovery_notes_v1(reference,canonical,revision,source,status)
                       VALUES(?,?,?,?,'prepared')""", (reference, source["context"]["canonical_id"],
                                                       source["revision"], json.dumps(source)))
    return owner


def _send(wire):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise ValueError("credential unavailable")
    req = Request(ENDPOINT, wire, {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with build_opener(_NoRedirect).open(req, timeout=150) as response:
        return json.load(response)


def run(path, owner):
    day = daily_budget.reservation_day(path, owner)
    ledger = ProviderLedger(path, day, owner)
    with readonly(path) as db:
        rows = db.execute("""SELECT n.reference,n.source,c.maximum,c.output_limit FROM discovery_notes_v1 n
            JOIN operational_provider_calls c USING(reference)
            WHERE c.owner=? AND c.basis='pending' AND c.benchmark=1 AND c.provider='google'
            AND c.model=? AND n.status='prepared' AND c.debit IS NULL""", (owner, PRIMARY_MODEL)).fetchall()
        prior, = db.execute("SELECT spent FROM operational_daily_budget WHERE owner=?", (owner,)).fetchone()
    if not 1 <= len(rows) <= PILOT_LIMIT:
        raise ValueError("invalid pilot checkpoint")
    stop = False
    valid = 0
    for reference, raw, maximum, output in rows:
        source = json.loads(raw)
        expected, body, wire = request(source)
        if expected + "-" + owner != reference or (maximum, output) != bound("google", body, day):
            raise ValueError("altered checkpoint")
        with closing(sqlite3.connect(path)) as db, db:
            if not db.execute("""UPDATE discovery_notes_v1 SET status='dispatching'
                              WHERE reference=? AND status='prepared'""", (reference,)).rowcount:
                raise ValueError("duplicate dispatch")
        response, usage = None, {}
        start = time.monotonic()
        if stop or day != daily_budget.utc_day() or not os.environ.get("GEMINI_API_KEY"):
            ledger.settle(reference, {}, unsent=True)
            status = "unsent"
        else:
            try:
                response = _send(wire)
            except Exception:
                # The connection may have reached the provider. Retain the full commitment.
                response = None
            if isinstance(response, dict):
                usage = _reported_usage(response)
                if response.get("model") and response["model"] != PRIMARY_MODEL:
                    ledger.settle(reference, usage, wrong_model=True)
                if response.get("error") or response.get("model") != PRIMARY_MODEL:
                    usage = {}
            debit = ledger.settle(reference, usage)
            with readonly(path) as db:
                basis, = db.execute("SELECT basis FROM operational_provider_calls WHERE reference=?",
                                    (reference,)).fetchone()
            status = "invalid"
            if basis == "estimated" and isinstance(response, dict):
                try:
                    parse(source, response)
                    status = "complete"
                    valid += 1
                except (KeyError, TypeError, ValueError, RecursionError, jsonschema.ValidationError):
                    pass
            else:
                status = "reserved"
            stop = status != "complete"
            print(f"Preliminary {status}, USD {debit:.6f}, input {usage.get('prompt_tokens')}, "
                  f"output {usage.get('completion_tokens')}")
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""UPDATE discovery_notes_v1 SET status=?,ended=?,response=?,seconds=?,usage=?
                       WHERE reference=?""", (status, datetime.now(UTC).isoformat(),
                                               json.dumps(response) if status == "complete" else None,
                                               time.monotonic()-start, json.dumps(usage), reference))
    # Every sent request already counted in operational_provider_calls, including invalid ones.
    daily_budget.settle_day(path, day, owner, prior, 0, daily_budget.utc_day())
    return valid


def main():
    if os.environ.get(FLAG) != VERSION:
        raise ValueError("manual preliminary review disabled")
    root = Path(".")
    temp = Path(os.environ["RUNNER_TEMP"])
    claim = temp / "discovery-pilot.json"
    generation = json.loads((temp / "paper-scout-state-generation.json").read_text())["generation"]
    if sys.argv[1:] == ["stage"]:
        sources = prepare(root, os.environ["PILOT_PAPERS"].split())
        owner = stage(STATE_PATHS[0], sources)
        claim.write_text(json.dumps(dict(owner=owner, generation=generation)))
        print("Prepared", len(sources), "full manuscripts")
    elif sys.argv[1:] == ["send"]:
        saved = json.loads(claim.read_text())
        if generation != saved["generation"] + 1:
            raise ValueError("reservation checkpoint was not persisted")
        count = run(STATE_PATHS[0], saved["owner"])
        print("Completed preliminary reviews", count)
        if not count:
            raise SystemExit("No complete reviews. Inspect the persisted commitments.")
    else:
        raise ValueError("unknown step")


if __name__ == "__main__":
    main()
