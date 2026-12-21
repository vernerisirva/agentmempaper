"""Private experimental work only. Never publish from this table or write a scientific vote."""
from contextlib import closing
from datetime import datetime, UTC
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from time import monotonic
from urllib.request import build_opener, Request

import jsonschema

from paper_scout import daily_budget, preliminary, provider_suspension
from paper_scout.http import _NoRedirect
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.preliminary_pilot import exclusion_index, readonly
from paper_scout.provider_budget import MINI, NANO, ProviderLedger, bound
from paper_scout.quality_llm import _reported_usage
from paper_scout.runtime_snapshot import STATE_PATHS
from . import evaluation as ev
from .sources import verified


PIN = "338828153c05e9a973a0ab3f92253ca808412ede2ebd2312b5a6fc9e602496ca"
MODELS = dict(zip(ev.ROUTES, (preliminary.PRIMARY_MODEL, MINI, NANO)))
ENDPOINTS = {"google": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
             "openai": "https://api.openai.com/v1/chat/completions"}
TABLE = """CREATE TABLE IF NOT EXISTS preliminary_study_jobs(
    reference TEXT PRIMARY KEY, panel TEXT NOT NULL, route TEXT NOT NULL, context_id TEXT NOT NULL,
    canonical TEXT NOT NULL, revision TEXT NOT NULL, status TEXT NOT NULL, response TEXT,
    seconds REAL, usage TEXT, ended TEXT, UNIQUE(panel,route,context_id))"""


def task(row, source, route):
    ctx = verified(source)
    model = MODELS[route]
    if (row["context_id"] != ctx.context_id or row["canonical_id"] != ctx.canonical_id
            or row["revision"] != source["revision"] or row["pages"] != source["coverage"]["source_pages"]):
        raise ValueError("unbound experimental source")
    _, body, _ = preliminary.note_request(ctx, source["revision"])
    provider = "google"
    if model != preliminary.PRIMARY_MODEL:
        provider = "openai"
        body = dict(model=model, messages=body["messages"], response_format=body["response_format"],
                    max_completion_tokens=body["max_tokens"], store=False, reasoning_effort="low")
    wire = json.dumps(body, sort_keys=True).encode("ascii")
    if len(wire) > preliminary.MAX_INPUT_BYTES:
        raise ValueError("study request too large")
    ref = "notes-study1-" + sha256(wire).hexdigest()
    return dict(reference=ref, provider=provider, body=body, source=source, route=route, **row)


def tasks(panel, sources, root):
    ev._verify(panel, PIN)
    if ev.score(panel, [])["missing_strata"] or not all(panel["counts"].get(s) for s in ("assessed","unassessed")):
        raise ValueError("unrepresentative panel")
    index, blocked, _ = exclusion_index(root)
    result, groups = [], set()
    for r in panel["cases"]:
        group = index.get("canonical:" + r["canonical_id"])
        if not group or group in blocked or group in groups:
            raise ValueError("changed eligibility")
        groups.add(group)
        source = sources[r["context_id"]]
        for route in ev.ROUTES if r["context_id"] in panel["matched"] else ev.ROUTES[:1]:
            result.append(task(r, source, route))
    if len(result) != 100 or len({t["reference"] for t in result}) != 100:
        raise ValueError("study size or request collision")
    return result


def registry(path, ledger, panel, tasks):
    """Archive the exact private inputs in the checkpoint, separately from any public feed."""
    ev._verify(panel, PIN)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        ledger._claim(db)
        db.execute(TABLE)
        db.execute("""CREATE TABLE IF NOT EXISTS preliminary_study_inputs(
                     panel TEXT PRIMARY KEY, manifest TEXT NOT NULL, sources TEXT NOT NULL)""")
        sources = {t["context_id"]: t["source"] for t in tasks}
        frozen = (ev._wire(panel), ev._wire(sources))
        db.execute("INSERT OR IGNORE INTO preliminary_study_inputs VALUES(?,?,?)", (PIN, *frozen))
        if db.execute("SELECT manifest,sources FROM preliminary_study_inputs WHERE panel=?", (PIN,)).fetchone() != frozen:
            raise ValueError("study inputs changed")


def stage(ledger, tasks, limit, *, closed=()):
    """Atomic reservations under the full wire bounds. Commit remotely before send."""
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("invalid study dispatch limit")
    refs = sorted(t["reference"] for t in tasks)
    staged = []
    with closing(sqlite3.connect(ledger.path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("""SELECT 1 FROM operational_provider_calls WHERE debit IS NULL""").fetchone():
            raise ValueError("pending commitment requires reconciliation")
        for t in tasks:
            ref = t["reference"]
            if t["provider"] in closed or db.execute(
                    "SELECT 1 FROM preliminary_study_jobs WHERE reference=?", (ref,)).fetchone():
                continue
            try:
                ledger.reserve_in_transaction(db, ref, t["provider"], t["body"],
                                              benchmark=True, batch=False, study_refs=refs)
            except CostCeilingExceeded as error:
                if str(error) not in {"google_projection_exceeds_ceiling", "openai_projection_exceeds_ceiling",
                                      "combined_ceiling_reached", "daily_paper_limit_reached"}:
                    raise
                continue
            db.execute("""INSERT INTO preliminary_study_jobs(reference,panel,route,context_id,
                       canonical,revision,status) VALUES(?,?,?,?,?,?,'prepared')""",
                       (ref, PIN, t["route"], t["context_id"], t["canonical_id"], t["revision"]))
            staged.append(t)
            if len(staged) >= limit:
                break
    return staged


def _post(provider, payload, key):
    req = Request(ENDPOINTS[provider], json.dumps(payload, sort_keys=True).encode("ascii"),
                  {"Content-Type":"application/json", "Authorization": "Bearer " + key})
    with build_opener(_NoRedirect).open(req, timeout=150) as response:
        return json.load(response)


def dispatch(ledger, item, get_key):
    """Exactly one local transition. Never retry a timeout or a persisted prepared job."""
    # Before any transition or credential: a suspended job stays prepared and held.
    provider_suspension.check(item["provider"])
    validated = task({k:item[k] for k in ev.KEYS}, item["source"], item["route"])
    if item != validated:
        raise ValueError("task changed")
    provider, body, ref = item["provider"], item["body"], item["reference"]
    maximum, output = bound(provider, body, ledger.day)
    with closing(sqlite3.connect(ledger.path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        ledger._claim(db)
        check = db.execute("""SELECT c.maximum,c.output_limit,c.model,c.provider,n.context_id,n.route
                FROM preliminary_study_jobs n JOIN operational_provider_calls c USING(reference)
                WHERE c.reference=? AND n.panel=? AND c.owner=? AND c.debit IS NULL
                AND c.benchmark=1 AND c.basis='pending' AND n.status='prepared' AND c.day=?""",
                (ref, PIN, ledger.owner, str(ledger.day))).fetchone()
        if check != (maximum, output, body["model"], provider, item["context_id"], item["route"]):
            raise ValueError("missing or duplicate study job")
        db.execute("UPDATE preliminary_study_jobs SET status='dispatching' WHERE reference=?", (ref,))
    start = monotonic()
    key = get_key(provider)
    if not key or daily_budget.utc_day() != ledger.day:
        raise ValueError("no credential or expired day, retain commitment")
    try:
        response = _post(provider, body, key)
    except Exception:
        response = None
    finally:
        del key
    elapsed = monotonic() - start
    usage = {}
    if isinstance(response, dict) and response.get("model") and response["model"] != body["model"]:
        ledger.settle(ref, {}, wrong_model=True)
    if isinstance(response, dict) and response.get("model") == body["model"] and not response.get("error"):
        usage = _reported_usage(response)
    ledger.settle(ref, usage)
    with closing(sqlite3.connect(ledger.path)) as db, db:
        basis, debit = db.execute("SELECT basis,debit FROM operational_provider_calls WHERE reference=?",
                                  (ref,)).fetchone()
        status = "failed"
        if basis == "estimated":
            try:
                preliminary.parse(item["source"], response, expected_model=body["model"])
                status = "complete"
            except (TypeError, ValueError, KeyError, AttributeError, RecursionError, jsonschema.ValidationError):
                status = "invalid"
        db.execute("""UPDATE preliminary_study_jobs SET status=?,response=?,seconds=?,usage=?,ended=?
                      WHERE reference=?""", (status, json.dumps(response) if response else None, elapsed,
                                             json.dumps(usage), datetime.now(UTC).isoformat(), ref))
    return status, debit, elapsed


def results(path, tasks):
    """Revalidate the original typed output and its linked commitment before evaluation."""
    rows, notes = [], {}
    with readonly(path) as db:
        for t in tasks:
            record = db.execute("""SELECT j.status,j.response,j.usage,j.seconds,c.debit,c.basis,c.model,
                    c.provider,j.context_id,j.route,c.benchmark
                    FROM preliminary_study_jobs j JOIN operational_provider_calls c USING(reference)
                    WHERE j.reference=? AND j.panel=?""", (t["reference"], PIN)).fetchone()
            if not record:
                continue
            status, response, usage, seconds, debit, basis, model, provider, cid, route, benchmark = record
            if (status, basis, debit, benchmark) == ("unsent", "unsent", 0, 0):
                continue
            if (model, provider, cid, route, benchmark) != (
                    t["body"]["model"], t["provider"], t["context_id"], t["route"], 1):
                raise ValueError("result identity mismatch")
            usage = json.loads(usage or "{}")
            note = None
            if status == "complete":
                raw = json.loads(response)
                if basis != "estimated" or _reported_usage(raw) != usage:
                    raise ValueError("unsettled note or mismatched usage")
                note = preliminary.parse(t["source"], raw, expected_model=model)
                notes[ev.note_id(note)] = note
            finished = status in ("complete", "invalid", "failed")
            rows.append(dict(panel_id=PIN, context_id=cid, route=route,
                             status=status if finished else "pending", seconds=seconds,
                             debit=debit if basis == "estimated" else None,
                             input_tokens=usage.get("prompt_tokens"), output_tokens=usage.get("completion_tokens"),
                             full_coverage=finished and basis=="estimated",
                             note_id=ev.note_id(note) if note is not None else None))
    return rows, notes


def execute(root, panel, sources, get_key, persist, *, batch_size=12, only=tuple(ENDPOINTS)):
    """Single writer. Never send jobs recovered from an earlier checkpoint.

    persist() must publish the next generation with CAS and verify its bytes.
    A lost acknowledgement leaves the remote commitment intact. Only a
    newly staged request in this process can use a successful checkpoint.
    """
    if not only or not set(only) <= ENDPOINTS.keys() or not 1 <= batch_size <= 32:
        raise ValueError("invalid pilot options")
    path = Path(root) / STATE_PATHS[0]
    work = tasks(panel, sources, root)
    day = daily_budget.utc_day()
    closed = set(ENDPOINTS) - set(only)
    with readonly(path) as db:
        if db.execute("SELECT 1 FROM operational_provider_calls WHERE debit IS NULL").fetchone():
            raise ValueError("unresolved provider commitment")
    owner = daily_budget.reserve_day(path, day, needs_router=False)
    if not owner:
        raise ValueError("day is unavailable")
    prior = daily_budget.start_day(path, day, owner)
    ledger = ProviderLedger(path, day, owner)
    registry(path, ledger, panel, work)
    count = 0
    while daily_budget.utc_day() == day:
        staged = stage(ledger, work, batch_size, closed=closed)
        if not staged:
            break
        if persist() is not True:
            raise RuntimeError("unverified checkpoint")
        try:
            for t in staged:
                if daily_budget.utc_day() != day or t["provider"] in closed:
                    # Only untouched jobs from this same live loop are provably unsent.
                    ledger.settle(t["reference"], {}, unsent=True)
                    with closing(sqlite3.connect(path)) as db, db:
                        db.execute("UPDATE preliminary_study_jobs SET status='unsent' WHERE reference=?",
                                   (t["reference"],))
                    continue
                status, debit, seconds = dispatch(ledger, t, get_key)
                count += 1
                print("Study", count, t["route"], status, round(seconds,2), debit, flush=True)
                if status == "failed":
                    closed.add(t["provider"])
        except Exception:
            # Unknown or partially dispatched jobs stay committed. No release on error.
            persist()
            raise
    daily_budget.settle_day(path, day, owner, prior, 0, daily_budget.utc_day())
    if persist() is not True:
        raise RuntimeError("settlement not verified")
    return count
