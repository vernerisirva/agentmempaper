"""Offline preliminary review study. No provider, scientific receipt or publication writes."""
from __future__ import annotations

from collections import Counter
from datetime import date
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
from statistics import median

from paper_scout import preliminary
from paper_scout.provider_budget import USD


PROTOCOL = "preliminary-study-v1"
ROUTES = ("gemini-standard-low", "mini-low", "nano-low")
AUDIT_N, MATCHED_N = 24, 12
CRITERIA = dict(min_panel=50, max_panel=100, audit_size=AUDIT_N, matched_size=MATCHED_N,
                min_audited=22, min_completion_pct=90, min_grounded_pct=90, min_central_pct=90,
                min_useful_pct=85, min_priority_pct=80, max_missed_pct=10, max_unsupported_pct=5,
                max_critical=0, max_mean_debit=USD // 10, max_p90_seconds=120)
FLAGS = ("assessed", "limited", "difficult", "table", "math", "appendix")
KEYS = {"canonical_id", "context_id", "revision", "published", "tier", "priority",
        "pages", "topics", "flags"}
HEX = re.compile("[0-9a-f]{64}")


def _wire(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def _digest(obj):
    return sha256(_wire(obj)).hexdigest()


def classify_flags(text):
    """Content cues for stratification only. Readers check the actual equations and tables."""
    cues = {"table": r"\btable\s+[A-Z]?\.?\d+\b",
            "math": r"[∑∫∏∇∂∀∈≤≥]|\b[a-z]\s*(?:\([a-z, ]+\))?\s*=\s*[a-z0-9α-ω]",
            "appendix": r"\b(?:appendix|appendices|supplementary material)\b"}
    return [k for k, pattern in cues.items() if re.search(pattern, text, re.I)]


def _rows(rows, day):
    """Check direct split membership again after upstream transitive alias exclusion."""
    blocked = preliminary.protected()
    seen, contexts, revisions = set(), set(), set()
    clean = []
    for row in rows:
        if not isinstance(row, dict) or set(row) != KEYS:
            raise ValueError("unexpected study metadata")
        key, cid, revision = (row[k] for k in ("canonical_id", "context_id", "revision"))
        if (not isinstance(key, str) or not re.fullmatch(r"arxiv:\d{4}\.\d{4,5}", key)
                or not isinstance(cid, str) or not HEX.fullmatch(cid)
                or not isinstance(revision, str)
                or not (re.fullmatch(re.escape(key[6:]) + r"v[1-9]\d*", revision)
                        or re.fullmatch("sha256:[0-9a-f]{64}", revision))):
            raise ValueError("invalid study source binding")
        aliases = set(preliminary.identities(key))
        if (aliases & (seen | blocked) or cid in contexts or revision in revisions):
            raise ValueError("duplicate or excluded manuscript")
        seen.update(aliases)
        contexts.add(cid)
        revisions.add(revision)
        if any(type(row[k]) is not int or row[k] not in allowed for k, allowed in
               (("tier", range(1, 4)), ("priority", range(5)), ("pages", range(1, 100000)))):
            raise ValueError("invalid manuscript stratum")
        if (not isinstance(row["published"], str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["published"])
                or date.fromisoformat(row["published"]) > day):
            raise ValueError("unverified publication date")
        for field in ("topics", "flags"):
            if not isinstance(row[field], list) or not all(
                    isinstance(item, str) and item.strip() for item in row[field]):
                raise ValueError("expected list of sampling characteristics")
        if set(row["flags"]) - set(FLAGS):
            raise ValueError("unknown sampling characteristic")
        clean.append(dict(row, flags=sorted(set(row["flags"])), topics=sorted(set(row["topics"]))))
    return sorted(clean, key=lambda row: row["context_id"])


def _strata(row, day):
    age = (day - date.fromisoformat(row["published"])).days
    return (f'tier-{row["tier"]}', "recent" if age < 7 else "historical",
            "short" if row["pages"] <= 10 else "medium" if row["pages"] <= 25 else "long",
            f'priority-{row["priority"]}', *row["flags"],
            *(() if "assessed" in row["flags"] else ("unassessed",)))


def _counts(rows, day):
    return dict(sorted(Counter(k for row in rows for k in _strata(row, day)).items()))


def _sample(rows, n, day, seed, stage):
    """Cover available marginal strata, then balance tier, age and page count."""
    pool = {r["context_id"]: r for r in rows}
    strata = {k: _strata(row, day) for k, row in pool.items()}
    ranks = {k: _digest([PROTOCOL, stage, seed, k]) for k in pool}
    counts, cells, topics = Counter(), Counter(), Counter()
    chosen = []

    def rank(k):
        labels = strata[k]
        return (-sum(counts[s] == 0 for s in labels), counts[labels[0]], cells[labels[:3]],
                counts[labels[3]], min((topics[t] for t in pool[k]["topics"]), default=len(chosen)), ranks[k])

    for _ in range(n):
        k = min(pool, key=rank)
        row = pool.pop(k)
        chosen.append(row)
        counts.update(strata[k])
        cells[strata[k][:3]] += 1
        topics.update(row["topics"])
    return chosen


def freeze(rows, *, day, target=100, seed=20261219, routes=ROUTES):
    """Freeze already deduplicated and verified manuscript contexts before inference."""
    if isinstance(day, str):
        day = date.fromisoformat(day)
    if (type(day) is not date or type(seed) is not int or type(target) is not int
            or not CRITERIA["min_panel"] <= target <= CRITERIA["max_panel"]
            or tuple(routes) != ROUTES):
        raise ValueError("invalid study parameters")
    pool = _rows(rows, day)
    if len(pool) < CRITERIA["min_panel"]:
        raise ValueError("insufficient verified manuscripts")
    selected = _sample(pool, min(target, len(pool)), day, seed, "main")
    audit = _sample(selected, AUDIT_N, day, seed, "audit")
    matched = _sample(audit, MATCHED_N, day, seed, "matched")
    body = dict(protocol=PROTOCOL, criteria=dict(CRITERIA), seed=seed, day=day.isoformat(),
                pool_size=len(pool), pool_digest=_digest(pool), pool_counts=_counts(pool, day),
                target=target, routes=list(routes), counts=_counts(selected, day), cases=selected,
                audit=[r["context_id"] for r in audit], matched=[r["context_id"] for r in matched])
    return dict(body, panel_id=_digest(body))


def _verify(panel, expected):
    if (not isinstance(panel, dict) or not isinstance(expected, str) or not HEX.fullmatch(expected)
            or panel.get("panel_id") != expected
            or _digest({k: v for k, v in panel.items() if k != "panel_id"}) != expected
            or panel["protocol"] != PROTOCOL or panel["criteria"] != CRITERIA
            or panel["routes"] != list(ROUTES)):
        raise ValueError("wrong panel, criteria or route")
    day, seed = date.fromisoformat(panel["day"]), panel["seed"]
    cases = _rows(panel["cases"], day)
    if not CRITERIA["min_panel"] <= len(cases) <= CRITERIA["max_panel"]:
        raise ValueError("invalid frozen sample size")
    audit = _sample(cases, AUDIT_N, day, seed, "audit")
    matched = _sample(audit, MATCHED_N, day, seed, "matched")
    if (panel["counts"] != _counts(cases, day)
            or panel["audit"] != [r["context_id"] for r in audit]
            or panel["matched"] != [r["context_id"] for r in matched]):
        raise ValueError("invalid frozen strata or audit membership")


def save_panel(path, panel):
    """Create once. Archive the returned pin separately before submitting the first case."""
    _verify(panel, panel["panel_id"])
    with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as stream:
        stream.write(_wire(panel) + b"\n")
        stream.flush()
        os.fsync(stream.fileno())
    return panel["panel_id"]


def load_panel(path, expected_panel_id):
    raw = Path(path).read_bytes()
    panel = json.loads(raw)
    if raw != _wire(panel) + b"\n":
        raise ValueError("noncanonical or damaged panel")
    _verify(panel, expected_panel_id)
    return panel


def note_id(notes):
    """Bind the complete parsed note, including locators, before hiding producer metadata."""
    return _digest(notes)


def _validate_results(panel, results):
    _verify(panel, panel["panel_id"])
    cases = {row["context_id"] for row in panel["cases"]}
    by_task = {}
    for r in results:
        route, cid = r["route"], r["context_id"]
        if (r["panel_id"] != panel["panel_id"] or route not in ROUTES
                or cid not in (cases if route == ROUTES[0] else panel["matched"])
                or (route, cid) in by_task):
            raise ValueError("unplanned or duplicated study task")
        status = r["status"]
        if status not in ("complete", "invalid", "failed", "pending") or type(r["full_coverage"]) is not bool:
            raise ValueError("unrecognized study outcome")
        if status == "complete":
            if not isinstance(r["note_id"], str) or not HEX.fullmatch(r["note_id"]):
                raise ValueError("missing immutable note binding")
        elif r.get("note_id") is not None:
            raise ValueError("incomplete task with a note")
        for field in ("input_tokens", "output_tokens", "debit"):
            if r[field] is not None and (type(r[field]) is not int or r[field] < 0):
                raise ValueError("invalid study usage")
        seconds = r["seconds"]
        if seconds is not None and (type(seconds) not in (int, float) or not math.isfinite(seconds) or seconds < 0):
            raise ValueError("invalid duration")
        by_task[route, cid] = r
    return by_task


def _complete(r):
    return r["status"] == "complete" and r["full_coverage"]


def _blind_id(r):
    return _digest([r[key] for key in ("panel_id", "context_id", "route", "note_id")])


def forms(panel, results):
    """Blank independent inspection records. Share the corresponding masked notes and source."""
    rows = []
    for (_, cid), r in _validate_results(panel, results).items():
        if cid in panel["audit"] and _complete(r):
            rows.append(dict(blind_id=_blind_id(r), context_id=cid, note_id=r["note_id"],
                             reviewer="", family="", pages=[], rationale="",
                             grounded=dict.fromkeys(preliminary.FIELDS), unsupported=None,
                             central=None, missed_limitation=None, useful=None,
                             priority_appropriate=None, critical=None))
    return sorted(rows, key=lambda a: a["blind_id"])


def _validate_audits(panel, tasks, audits):
    pages = {row["context_id"]: row["pages"] for row in panel["cases"]}
    expected = {_blind_id(r): r for (_, cid), r in tasks.items()
                if cid in panel["audit"] and _complete(r)}
    checked = {}
    for a in audits:
        r = expected.pop(a["blind_id"], None)
        if not r or a["context_id"] != r["context_id"] or a["note_id"] != r["note_id"]:
            raise ValueError("unplanned, stale or duplicate inspection")
        if (not isinstance(a["reviewer"], str) or not a["reviewer"].strip()
                or a["family"] not in ("openai", "google", "anthropic", "deepseek", "human")
                or not isinstance(a["rationale"], str) or not a["rationale"].strip()
                or not isinstance(a["pages"], list) or not a["pages"]
                or any(type(p) is not int or not 1 <= p <= pages[a["context_id"]] for p in a["pages"])):
            raise ValueError("reviewer identity or manuscript references missing")
        if (not isinstance(a["grounded"], dict) or set(a["grounded"]) != set(preliminary.FIELDS)
                or any(type(v) is not bool for v in a["grounded"].values())
                or type(a["unsupported"]) is not int or a["unsupported"] < 0
                or any(type(a[k]) is not bool for k in (
                    "central", "missed_limitation", "useful", "priority_appropriate", "critical"))):
            raise ValueError("unresolved or malformed inspection")
        checked[r["route"], r["context_id"]] = a
    return checked


def _fraction(n, d):
    return n / d if d else None


def _metrics(route, cases, audit_ids, tasks, checked):
    rows = [tasks[route, cid] for cid in cases if (route, cid) in tasks]
    finished = [r for r in rows if r["status"] != "pending"]
    valid = [r for r in finished if _complete(r)]
    times = sorted(r["seconds"] for r in finished if r["seconds"] is not None)
    debits = [r["debit"] for r in finished if r["debit"] is not None]
    tokens = [r for r in finished if r["input_tokens"] is not None and r["output_tokens"] is not None]
    n, m = len(cases), len(valid)
    audited = [checked[route, cid] for cid in audit_ids if (route, cid) in checked]
    family = "google" if route == ROUTES[0] else "openai"
    q, total = len(audited), len(audit_ids)
    quality = dict(planned=total, complete=sum(r["context_id"] in audit_ids for r in valid),
                   inspected=q, missing=total-q,
                   distinct_readers=len({a["reviewer"].strip().casefold() for a in audited}),
                   independent_family=sum(a["family"] != family for a in audited),
                   grounded_fields=sum(sum(a["grounded"].values()) for a in audited),
                   inspected_fields=q*len(preliminary.FIELDS), unsupported_claims=sum(a["unsupported"] for a in audited),
                   unsupported_papers=sum(a["unsupported"] > 0 for a in audited))
    for field in ("central", "missed_limitation", "useful", "priority_appropriate", "critical"):
        quality[field] = sum(a[field] for a in audited)
    quality["grounded_rate"] = _fraction(quality["grounded_fields"], quality["inspected_fields"])
    quality["useful_rate_all_assigned"] = _fraction(quality["useful"], total)
    costs_known = len(debits) == n
    return dict(planned=n, recorded=len(rows), pending=len(rows)-len(finished), unobserved=n-len(rows),
                complete=m, completion_rate=_fraction(m, n), technical_failures=len(finished)-m,
                technical_failure_rate=_fraction(len(finished)-m, len(finished)),
                provider_failures=sum(r["status"] == "failed" for r in finished),
                invalid_outputs=sum(r["status"] == "invalid" for r in finished),
                full_coverage=sum(r["full_coverage"] for r in finished),
                full_coverage_rate=_fraction(sum(r["full_coverage"] for r in finished), n),
                missing_usage=len(finished)-len(tokens),
                input_tokens=sum(r["input_tokens"] for r in tokens),
                output_tokens=sum(r["output_tokens"] for r in tokens),
                known_debits_usd=sum(debits)/USD, missing_debits=n-len(debits),
                usd_per_complete=_fraction(sum(debits)/USD, m) if costs_known else None,
                latency_n=len(times), median_seconds=median(times) if times else None,
                p90_seconds=times[math.ceil(.9*len(times))-1] if times else None,
                audit=quality)


def _checks(panel, metrics):
    """Study checks alone never enable a workflow or establish scientific reliability."""
    c, a = panel["criteria"], metrics["audit"]
    planned, q = a["planned"], a["inspected"]
    cost = metrics["usd_per_complete"]
    missing = sorted({"tier-1", "tier-2", "tier-3", "recent", "historical", "short",
                      "medium", "long", "limited", "difficult", "table", "math", "appendix"}
                     - set(panel["counts"]))
    checks = dict(
        panel=metrics["planned"] >= c["min_panel"] and not missing,
        completion=100*metrics["complete"] >= c["min_completion_pct"]*metrics["planned"],
        coverage=metrics["full_coverage"] == metrics["planned"],
        settlement=not metrics["missing_debits"] and not metrics["missing_usage"],
        economic=cost is not None and 0 < cost*USD <= c["max_mean_debit"],
        latency=metrics["latency_n"] == metrics["planned"] and metrics["p90_seconds"] <= c["max_p90_seconds"],
        inspection=(q >= c["min_audited"] and q == a["complete"] == a["independent_family"]
                    and a["distinct_readers"] >= 2),
        critical=a["critical"] <= c["max_critical"],
        grounding=100*a["grounded_fields"] >= c["min_grounded_pct"]*planned*len(preliminary.FIELDS),
        central=100*a["central"] >= c["min_central_pct"]*planned,
        useful=100*a["useful"] >= c["min_useful_pct"]*planned,
        reading_priority=100*a["priority_appropriate"] >= c["min_priority_pct"]*planned,
        limitations=q > 0 and 100*a["missed_limitation"] <= c["max_missed_pct"]*q,
        unsupported=q > 0 and 100*a["unsupported_papers"] <= c["max_unsupported_pct"]*q)
    return dict(checks=checks, missing_strata=missing, criteria_met=all(checks.values()))


def score(panel, results, audits=()):
    """Report partial progress without dropping a frozen case or reassigning missing audits."""
    tasks = _validate_results(panel, results)
    checked = _validate_audits(panel, tasks, audits)
    cases = [r["context_id"] for r in panel["cases"]]
    matched = panel["matched"]
    routes = {route: _metrics(route, matched, matched, tasks, checked) for route in ROUTES}
    primary = _metrics(ROUTES[0], cases, panel["audit"], tasks, checked)
    return dict(panel_id=panel["panel_id"], protocol=panel["protocol"], primary=primary,
                matched=routes, **_checks(panel, primary))
