"""Manual and recurring discovery notes. Each request consumes a shared attempt."""
from contextlib import closing
from datetime import UTC, date, datetime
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
from paper_scout.preliminary import FLAG, VERSION, PILOT_LIMIT, parse, protected, request
from paper_scout.promotion_protocol import PRIMARY_MODEL
from paper_scout.provider_budget import ProviderLedger, bound
from paper_scout.quality_llm import _reported_usage
from paper_scout.runtime_snapshot import STATE_PATHS


ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
TABLE = """CREATE TABLE IF NOT EXISTS discovery_notes_v1 (
    reference TEXT PRIMARY KEY, canonical TEXT NOT NULL, revision TEXT NOT NULL,
    source TEXT NOT NULL, status TEXT NOT NULL, response TEXT, ended TEXT,
    seconds REAL, usage TEXT, origin TEXT NOT NULL DEFAULT 'pilot',
    workflow_run TEXT, upstream_run TEXT, released INTEGER NOT NULL DEFAULT 0)"""


def readonly(path):
    return closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True))


def exclusion_index(root, *, claims=True):
    """Transitive identity groups across active and archived tracks, without reading judgments.

    ``claims`` also blocks papers of an unsettled scientific run and papers whose receipt
    was lost, so that no full review is paid for twice. The interest feed reads abstracts
    only and turns it off: an open scientific claim must not hide a day's papers from it.
    """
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
        if claims:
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
    from paper_scout import recurring
    return recurring.prepare_manual(root, daily_budget.utc_day(), ids, **recurring.allocation(manual=True))


def stage(path, sources, *, origin="pilot", workflow_run=None, upstream_run=None,
          limit=PILOT_LIMIT, planned_day=None):
    """Persist all maximum debits before exposing credentials to the inference step."""
    from paper_scout.recurring import MAX_NOTES, route_enabled
    if not 1 <= len(sources) <= limit <= MAX_NOTES:
        raise ValueError("no eligible work or pilot too large")
    day = daily_budget.utc_day()
    if planned_day is not None and planned_day != day:
        raise ValueError("allocation date changed before staging")
    if (origin not in ("pilot", "preliminary") or (origin == "preliminary") != bool(upstream_run)
            or (origin == "preliminary" and (not workflow_run or not route_enabled()))):
        raise ValueError("unbound preliminary workload")
    items = [(request(s), s) for s in sources]
    aliases = {a for _, s in items for a in identities(s["context"]["canonical_id"])}
    owner = daily_budget.reserve_day(path, day, candidates=aliases, needs_router=False)
    if not owner:
        raise ValueError("no free reservation")
    prior = daily_budget.start_day(path, day, owner)
    try:
        _reserve_notes(path, day, owner, items, origin, workflow_run, upstream_run, limit)
    except Exception:
        # The note transaction rolled back and no request could have been sent.
        daily_budget.settle_day(path, day, owner, prior, 0, day)
        raise
    return owner


def _reserve_notes(path, day, owner, items, origin, workflow_run, upstream_run, limit):
    from paper_scout.recurring import allocation
    ledger = ProviderLedger(path, day, owner)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute(TABLE)
        columns = {r[1] for r in db.execute("PRAGMA table_info(discovery_notes_v1)")}
        for field in ("origin TEXT NOT NULL DEFAULT 'pilot'", "workflow_run TEXT", "upstream_run TEXT",
                      "released INTEGER NOT NULL DEFAULT 0"):
            if field.split()[0] not in columns:
                db.execute("ALTER TABLE discovery_notes_v1 ADD COLUMN " + field)
                if field.startswith("released ") and "origin" not in columns:
                    # Preserve the original, already published two-note pilot only.
                    db.execute("UPDATE discovery_notes_v1 SET released=1 WHERE status='complete'")
        settings = allocation(manual=origin == "pilot")
        n, = db.execute("""SELECT count(*) FROM discovery_notes_v1 n JOIN operational_provider_calls c
            USING(reference) WHERE c.benchmark=1 AND (c.day=? OR c.ended=? OR c.debit IS NULL)""",
                        (str(day), str(day))).fetchone()
        if n + len(items) > limit or db.execute("""SELECT 1 FROM operational_provider_calls
            WHERE debit IS NULL OR basis='disputed'""").fetchone():
            raise ValueError("unavailable preliminary allocation")
        if db.execute("""SELECT 1 FROM discovery_notes_v1 WHERE workflow_run=? OR upstream_run=?""",
                      (workflow_run, upstream_run)).fetchone():
            raise ValueError("workflow already staged")
        db.execute("""CREATE UNIQUE INDEX IF NOT EXISTS discovery_one_dispatch_v1
                      ON discovery_notes_v1(canonical) WHERE status!='unsent'""")
        for (reference, body, _), source in items:
            reference += "-" + owner
            ledger.reserve_in_transaction(db, reference, "google", body, benchmark=True, batch=False,
                                          preliminary=settings)
            db.execute("""INSERT INTO discovery_notes_v1(reference,canonical,revision,source,status,
                          origin,workflow_run,upstream_run) VALUES(?,?,?,?,'prepared',?,?,?)""",
                       (reference, source["context"]["canonical_id"], source["revision"], json.dumps(source),
                        origin, workflow_run, upstream_run))


def _send(wire):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise ValueError("credential unavailable")
    req = Request(ENDPOINT, wire, {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with build_opener(_NoRedirect).open(req, timeout=150) as response:
        return json.load(response)


def run(path, owner, *, origin="pilot", workflow_run=None, upstream_run=None, references=None):
    from paper_scout.recurring import MAX_NOTES, route_enabled
    if origin == "preliminary" and not route_enabled():
        raise ValueError("unapproved recurring route")
    day = daily_budget.reservation_day(path, owner)
    ledger = ProviderLedger(path, day, owner)
    with readonly(path) as db:
        rows = db.execute("""SELECT n.reference,n.source,c.maximum,c.output_limit,n.canonical,n.revision
            FROM discovery_notes_v1 n
            JOIN operational_provider_calls c USING(reference)
            WHERE c.owner=? AND c.basis='pending' AND c.benchmark=1 AND c.provider='google'
            AND c.model=? AND n.status='prepared' AND c.debit IS NULL AND c.day=?
            AND n.origin=? AND n.workflow_run IS ? AND n.upstream_run IS ? ORDER BY n.rowid""",
            (owner, PRIMARY_MODEL, str(day), origin, workflow_run, upstream_run)).fetchall()
        total, = db.execute("SELECT COUNT(*) FROM operational_provider_calls WHERE owner=?", (owner,)).fetchone()
        prior, = db.execute("SELECT spent FROM operational_daily_budget WHERE owner=?", (owner,)).fetchone()
    if (not 1 <= len(rows) <= MAX_NOTES or total != len(rows)
            or (references is not None and [row[0] for row in rows] != references)):
        raise ValueError("invalid pilot checkpoint")
    # Verify the entire ordered checkpoint before the first network call.
    jobs = []
    for reference, raw, maximum, output, key, revision in rows:
        source = json.loads(raw)
        expected, body, wire = request(source)
        if (source["context"]["canonical_id"] != key or source["revision"] != revision
                or expected + "-" + owner != reference or (maximum, output) != bound("google", body, day)):
            raise ValueError("altered checkpoint")
        jobs.append((reference, source, wire))
    stop = False
    valid = 0
    for reference, source, wire in jobs:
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
                    # Missing token provenance retains the maximum. Preserve
                    # reported cost so a contradictory debit freezes the provider.
                    usage = {"cost_usd": usage.get("cost_usd")}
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
    if origin == "preliminary" and valid == len(jobs) and route_enabled():
        with closing(sqlite3.connect(path)) as db, db:
            released = db.execute("""UPDATE discovery_notes_v1 SET released=1
                 WHERE workflow_run=? AND upstream_run=? AND origin='preliminary' AND status='complete'
                 AND reference IN (SELECT reference FROM operational_provider_calls
                 WHERE owner=? AND basis='estimated' AND debit>0)""", (workflow_run, upstream_run, owner))
            if released.rowcount != valid:
                raise ValueError("incomplete batch release")
    return valid


def _park(path, owner):
    """Close the staging lock. Each pending request keeps its full cross-day debit and slot."""
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""UPDATE operational_daily_budget SET owner=NULL, started=0, candidates=NULL
                      WHERE owner=? AND started=1 AND EXISTS (
                      SELECT 1 FROM discovery_notes_v1 n JOIN operational_provider_calls c USING(reference)
                      WHERE c.owner=? AND c.provider='google')""", (owner, owner))


def _resume_local(path, saved, planned):
    """Only the live runner has the ephemeral claim. A restore alone never authorizes a send."""
    owner = saved["owner"]
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        pending = [row[0] for row in db.execute("""SELECT reference FROM discovery_notes_v1 n
            JOIN operational_provider_calls c USING(reference) WHERE c.owner=? AND c.day=?
            AND c.benchmark=1 AND c.basis='pending' AND c.debit IS NULL AND n.status='prepared'
            ORDER BY n.rowid""", (owner, str(planned)))]
        if (not pending or pending != saved["references"] or not db.execute("""
            UPDATE operational_daily_budget SET owner=?,started=1
            WHERE day=? AND owner IS NULL AND started=0""", (owner, str(planned))).rowcount):
            raise ValueError("unavailable preliminary claim")


def close_checkpoint(path, temp, workflow_run):
    """Run separately after dispatch, including on process death. Never settle an inference here."""
    claim = temp / "discovery-pilot.consumed"
    if not claim.exists():
        claim = temp / "discovery-pilot.json"
    saved = json.loads(claim.read_bytes())
    owner = saved["owner"]
    if not workflow_run or workflow_run != saved["invocation"]["workflow_run"]:
        raise ValueError("unrelated checkpoint")
    with readonly(path) as db:
        refs = [row[0] for row in db.execute("""SELECT reference FROM discovery_notes_v1 n
            JOIN operational_provider_calls c USING(reference)
            WHERE c.owner=? AND n.workflow_run=? AND c.day=? ORDER BY n.rowid""",
            (owner, workflow_run, saved["day"]))]
    if not refs or refs != saved["references"]:
        raise ValueError("incomplete checkpoint")
    _park(path, owner)
    with readonly(path) as db:
        if db.execute("SELECT 1 FROM operational_daily_budget WHERE owner=?", (owner,)).fetchone():
            raise ValueError("refusing to persist live preliminary owner")


def _invocation(root, day):
    from paper_scout import recurring
    if os.environ.get(FLAG) != VERSION:
        raise ValueError("preliminary review disabled")
    env = os.environ
    if env.get("GITHUB_ACTIONS") != "true":
        if env.get("GITHUB_EVENT_NAME") == "workflow_run":
            return None
        return dict(origin="pilot", workflow_run=None, upstream_run=None)
    run = env.get("GITHUB_RUN_ID", "")
    if (env.get("GITHUB_REF") != "refs/heads/main" or env.get("GITHUB_REPOSITORY") != recurring.REPOSITORY
            or env.get("GITHUB_RUN_ATTEMPT") != "1" or not re.fullmatch(r"[1-9][0-9]{0,19}", run)):
        return None
    if env.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        return dict(origin="pilot", workflow_run=run, upstream_run=None)
    prior = recurring.scheduled_run(root, day)
    if prior:
        return dict(origin="preliminary", workflow_run=run, upstream_run=prior)
    return None


def _output(key, value):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            print(f"{key}={value}", file=out)


def verify_publication(root, invocation, completed):
    """Require every new persisted receipt to be visible with matching provenance."""
    if invocation["origin"] != "preliminary" or completed <= 0:
        raise ValueError("no recurring receipts")
    with readonly(root / STATE_PATHS[0]) as db:
        revisions = {rev for rev, in db.execute("""SELECT n.revision FROM discovery_notes_v1 n
            JOIN operational_provider_calls c USING(reference)
            WHERE n.origin='preliminary' AND n.workflow_run=? AND n.upstream_run=?
            AND n.status='complete' AND n.released=1 AND c.provider='google' AND c.model=? AND c.benchmark=1
            AND c.basis='estimated' AND c.debit>0""",
            (invocation["workflow_run"], invocation["upstream_run"], PRIMARY_MODEL))}
    radar = json.loads((root / "docs/data/radar.json").read_bytes())
    coverage = json.loads((root / "docs/data/coverage.json").read_bytes())
    visible = {r["review"]["revision"] for r in radar["papers"]
               if r.get("review", {}).get("origin") == "preliminary" and r["status"] == "queued"
               and r["manuscript"] == "https://arxiv.org/pdf/"+r["review"]["revision"]}
    if (len(revisions) != completed or not revisions <= visible or coverage.get("as_of_utc") != radar["as_of"]
            or type(coverage.get("queued")) is not int or coverage["queued"] < completed):
        raise ValueError("incomplete publication or unavailable scientific queue")


def main():
    from paper_scout import recurring
    if sys.argv[1:] == ["close-checkpoint"]:
        close_checkpoint(STATE_PATHS[0], Path(os.environ["RUNNER_TEMP"]), os.environ["GITHUB_RUN_ID"])
        return
    root = Path(".")
    day = daily_budget.utc_day()
    invocation = _invocation(root, day)
    if sys.argv[1:] == ["authorize"]:
        _output("allowed", "true" if invocation else "false")
        print("Preliminary workload admitted" if invocation else "No approved preliminary workload")
        return
    if sys.argv[1:] == ["verify"] and invocation:
        verify_publication(root, invocation, int(os.environ["COMPLETED_NOTES"]))
        return
    if not invocation and sys.argv[1:] != ["send"]:
        raise ValueError("preliminary workflow not admitted")
    temp = Path(os.environ["RUNNER_TEMP"])
    claim = temp / "discovery-pilot.json"
    generation = json.loads((temp / "paper-scout-state-generation.json").read_text())["generation"]
    if type(generation) is not int or generation < 0:
        raise ValueError("unverified private state generation")
    if sys.argv[1:] == ["stage"]:
        manual = invocation["origin"] == "pilot"
        settings = recurring.allocation(manual)
        if manual:
            sources = recurring.prepare_manual(root, day, os.environ["PILOT_PAPERS"].split(), **settings)
        else:
            sources = recurring.prepare_recurring(root, day, **settings)
        if not sources:
            print("No eligible manuscripts or insufficient verified capacity")
            return
        owner = stage(STATE_PATHS[0], sources, limit=settings["limit"], planned_day=day, **invocation)
        _park(STATE_PATHS[0], owner)
        references = [request(s)[0] + "-" + owner for s in sources]
        claim.write_text(json.dumps(dict(owner=owner, generation=generation, day=str(day),
                                         invocation=invocation, references=references)))
        _output("prepared", "true")
        print("Prepared", len(sources), "full manuscripts")
    elif sys.argv[1:] == ["send"]:
        if not claim.is_file():
            raise ValueError("missing single-use dispatch claim")
        saved = json.loads(claim.read_text())
        # A UTC rollover after checkpointing must still settle proven unsent calls.
        planned = date.fromisoformat(saved["day"])
        invocation = _invocation(root, planned)
        if not invocation or invocation != saved["invocation"] or generation != saved["generation"] + 1:
            raise ValueError("reservation checkpoint was not persisted or invocation changed")
        claim.rename(claim.with_suffix(".consumed"))
        _resume_local(STATE_PATHS[0], saved, planned)
        try:
            count = run(STATE_PATHS[0], saved["owner"], references=saved["references"], **invocation)
        finally:
            # Never unlock a provider commitment or change its attribution on an exception.
            _park(STATE_PATHS[0], saved["owner"])
        print("Completed preliminary reviews", count)
        if count != len(saved["references"]):
            raise SystemExit("Incomplete reviews. Inspect the persisted commitments.")
        _output("completed", count)
    else:
        raise ValueError("unknown step")


if __name__ == "__main__":
    main()
