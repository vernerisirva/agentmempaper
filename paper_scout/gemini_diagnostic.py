"""Private, aggregate-only diagnostics for an existing, trusted offline SQLite copy.

No CLI, logger, network, writes or credentials. The trusted backfill reporting
worker supplies a stationary copy. Never run on live data or obtain an archive.
"""
from collections import Counter, defaultdict
from contextlib import closing
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
import re
import sqlite3
import time

from paper_scout import gemini_observation as obs, interest_budget as ib, provider_budget as pb

# Restrict even accidental future SELECTs. Group size and equality stay in SQLite.
_READ = {
    "sqlite_master": "name type sql",
    "operational_provider_calls": "reference owner provider model day benchmark maximum output_limit ended debit basis",
    "operational_daily_budget": "day spent",
    "operational_provider_days": "day scout_router",
    "interest_history_v1": "owner day report",
    "interest_calls_v1": "ROWID owner day step reference status seconds usage papers",
    "interest_scores_v1": "reference step day version",
    obs.TABLE: "ticket day lane reserved_us settled_us maximum debit basis metadata",
}
_BASES = {"estimated", "pending", "reserved", "disputed"}
_COUNTERS = ("prompt", "completion", "total", "cached", "reasoning")
_PAIRS = ((10, 3), (9, 3), (8, 3), (7, 3), (7, 4), (8, 4))


def _guard(action, table, column, database, caller):
    if not caller:
        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_FUNCTION and column in {
                "count", "sum", "coalesce", "like", "json_array_length", "json_extract", "length"}:
            return sqlite3.SQLITE_OK
        if (action == sqlite3.SQLITE_READ and table in _READ and database in ("main", None)
                and (column == "" or column in _READ[table].split())):
            return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def _num(value, maximum=100 * pb.USD):
    if type(value) is not int or not 0 <= value <= maximum:
        raise ValueError
    return value


def _parse(text):
    if not isinstance(text, str) or len(text) > 4096:
        raise ValueError
    def unique(items):
        if len(dict(items)) != len(items):
            raise ValueError
        return dict(items)
    obj = json.loads(text, object_pairs_hook=unique)
    if not isinstance(obj, dict):
        raise ValueError
    return obj


def _ledger(counts, row):
    basis, mx, debit = row["basis"], _num(row["maximum"]), row["debit"]
    if basis not in _BASES or not mx or (basis == "estimated" and debit is None):
        raise ValueError
    paid = mx if debit is None else _num(debit, mx)
    counts["calls"] += 1
    counts[basis] += 1
    counts["maxima_nano"] += mx
    counts["booked_nano"] += paid
    if basis == "estimated":
        counts["bound_minus_estimate_nano"] += mx - paid
    else:
        counts["unresolved_maximum_nano"] += mx
        counts["short_reservation"] += paid != mx
        counts["shortfall_nano"] += mx - paid


def _usage(counts, m, rates):
    for k in _COUNTERS:
        if m.get(k) is None:
            counts["missing_" + k] += 1
        else:
            counts[k] += _num(m[k], 10**8)
    cost = m.get("reported_nano")
    if cost is not None:
        counts["cost_fields"] += 1
        counts["response_cost_nano"] += _num(cost)
    else:
        counts["missing_cost"] += 1
    p, c, n, cache, thinking = (m.get(k) for k in _COUNTERS)
    if None in (p, c, n):
        counts["missing_usage"] += 1
    elif (not p or n < p + c or (cache is not None and cache > p)
          or (thinking is not None and thinking > n - p)):
        counts["contradictory_usage"] += 1
    else:
        if n != p + c:
            counts["unexplained_tokens"] += n - p - c
        # Flat internal rates. Do not double-count cached input or reasoning.
        return rates[0] * p + rates[1] * (n - p)
    return None


def _gap(counts, cost, row):
    if row["basis"] == "estimated" and cost is not None and row["debit"] < cost:
        counts["below_reported"] += 1
        counts["below_reported_nano"] += cost - row["debit"]


def _sample(counts, row, m, rates):
    _ledger(counts, row)
    requested, served = obs._tier(m.get("requested")), obs._tier(m.get("served"))
    counts["requested_" + requested] += 1
    counts["served_" + served] += 1
    for name in ("returned", "version"):
        value = obs._model(m.get(name)) or "missing"
        counts[name + "_" + value] += 1
    counts["invalid_envelope"] += m.get("envelope") == "invalid"
    counts["not_successful"] += m.get("response_ok") is not True
    counts["invalid_money"] += m.get("money") == "invalid"
    _gap(counts, m.get('reported_nano'), row)
    proxy = _usage(counts, m, rates)
    if proxy is not None and row["basis"] == "estimated":
        counts["comparable"] += 1
        counts["matched_debit_nano"] += row["debit"]
        counts["flat_usage_nano"] += proxy
    if served == "flex" and row["basis"] == "estimated":
        counts["flex_estimates"] += 1


def _shadow(events, gaps, day):
    """Fixed-path support only. No credit for dropped calls or larger Router limits."""
    times = Counter(r["reserved_us"] for r, _ in events)
    answers = []
    for g, router in _PAIRS:
        cap = g * pb.USD
        stops, uncertain, runs = set(), set(), {}
        totals, supporting = defaultdict(Counter), defaultdict(Counter)
        for row, m in events:
            lane, mx = row["lane"], row["maximum"]
            family = ("science" if lane == "science" else
                      "history" if lane in ("historical", "recovered") else "list")
            prior = _num(m["prior"])
            guaranteed = True
            if family == "science":
                fits = prior + mx + _num(m["extra"]) <= cap
                if g == 10 and not fits:
                    raise ValueError
            else:
                hold, left = _num(m["hold"]), _num(m["left"])
                need = hold - left + _num(m["keep"]) + mx
                key = m["run"]
                if (not re.fullmatch("[0-9a-f]{64}", key) or mx > left or left > hold
                        or need > hold or _num(m["minimum"]) != pb.USD // 4
                        or not ib.MINIMUM <= hold <= ib.share(date.fromisoformat(day))
                        or not 0 <= (date.fromisoformat(m["last"]) - date.fromisoformat(day)).days <= 1
                        or _num(m["science_floor"]) != ib.SCIENCE or _num(m["recovery"]) != ib.RECOVERY
                        or _num(m["protected"]) < max(prior, ib.SCIENCE) + ib.RECOVERY
                        or prior + hold > 10 * pb.USD):
                    raise ValueError
                available = cap - m["protected"] - _num(m["leave_bound"] if family == "history" else 0)
                original, earlier = runs.setdefault(key, (hold, hold))
                if original != hold:
                    raise ValueError
                usable = min(available, earlier)
                runs[key] = (hold, usable)
                fits = max(m["minimum"], need) <= usable
                guaranteed = max(m["minimum"], need) <= hold - (10 - g) * pb.USD
            depends = {family, "list"} if family == "history" else {family}
            if g == 10:
                action = "admitted"
            elif gaps or times[row["reserved_us"]] > 1 or depends & uncertain:
                action = "unknown"
                uncertain.add(family)
            elif depends & stops:
                action = "skipped"
            elif not fits:
                action = "deferred"
                stops.add(family)
            elif not guaranteed:
                action = "unknown"
                uncertain.add(family)
            else:
                action = "admitted"
            totals[lane][action] += 1
            # Join outcomes only AFTER the admission classification. These are
            # observed supports, never predictions or a source of further credit.
            if action == "admitted":
                accepted = supporting[lane]
                accepted["calls"] += 1
                accepted["attempted_slots"] += m["items"]
                accepted["response_ok"] += m.get("response_ok") is True
                if row["basis"] == "estimated":
                    accepted["booked_nano"] += row["debit"]
                else:
                    accepted["unresolved_maximum_nano"] += mx
                if lane in ("score", "historical", "recovered"):
                    accepted["saved_scores"] += m["_saved"]
        answers.append(dict(gemini=g, router=router, observed_prefix=dict(totals),
                            observed_support=dict(supporting),
                            incremental_router_work=None, realized_savings=None))
    return answers


def _classify(status):
    if re.fullmatch("http_[1-5][0-9]{2}", status):
        code = int(status[-3:])
        kind = {429: "rate_limit", 401: "authorization", 403: "authorization", 404: "endpoint",
                408: "timeout"}.get(code, "server" if code >= 500 else "other_http")
        return kind, code
    kind = {"complete": "complete", "invalid": "invalid_envelope", "unnamed_model": "unnamed_model",
            "finish_length": "truncated", "finish_max_tokens": "truncated", "transport": "transport",
            "dispatching": "interrupted", "provider_error": "provider_error"}.get(status)
    return kind or ("other_finish" if status.startswith("finish_") else "unknown"), None


# No identities, prompts, response texts or score values in the result. Repeated
# identical groups can be recognized inside SQLite even if a tier changes. Never
# infer recovery for split groups, reordered lists, different versions or aliases.
_HISTORY = """
SELECT i.owner,i.reference,i.status,i.seconds,i.usage,c.maximum,c.debit,c.basis,c.output_limit,
       json_array_length(i.papers) AS size,
       (SELECT count(*) FROM interest_scores_v1 s WHERE s.reference=i.reference
        AND s.day=i.day AND s.step='score' AND s.version='interest-v1') AS saved,
       NOT EXISTS(SELECT 1 FROM interest_calls_v1 a WHERE a.owner=i.owner AND a.rowid<i.rowid) AS first_call,
       EXISTS(SELECT 1 FROM interest_calls_v1 b JOIN operational_provider_calls p
         ON b.reference=p.reference AND b.owner=p.owner AND b.day=p.day
         WHERE b.rowid>i.rowid AND b.step='score' AND b.owner=i.owner AND b.reference LIKE 'interest-v1-%'
         AND p.provider='google' AND p.model=c.model AND p.benchmark=2 AND p.basis='estimated'
         AND b.day=i.day AND b.papers=i.papers AND b.status='complete'
         AND (SELECT count(*) FROM interest_scores_v1 s WHERE s.reference=b.reference
             AND s.step='score' AND s.day=b.day AND s.version='interest-v1')=json_array_length(i.papers)
             ) AS recovered
FROM interest_calls_v1 i JOIN interest_history_v1 h ON h.owner=i.owner AND h.day=i.day
JOIN operational_provider_calls c ON i.reference=c.reference AND i.owner=c.owner AND c.day=i.day
WHERE i.day=? AND i.step='score' AND c.provider='google' AND c.model=? AND c.benchmark=2
    AND c.basis!='unsent' AND i.reference LIKE 'interest-v1-%'
"""


def _history(db, day, rates, metadata, events, blocked):
    meters, flags = {}, {}
    totals, groups = Counter(), defaultdict(Counter)
    reports, matched = {}, defaultdict(lambda: [0, 0, 0])
    for row in db.execute("""SELECT owner,json_extract(report,'$.requests'),json_extract(report,'$.failed'),
                            json_extract(report,'$.scored'),json_extract(report,'$.stopped'),
                            json_extract(report,'$.retry_v1'),json_extract(report,'$.seconds')
                            FROM interest_history_v1 WHERE day=?""", (day,)):
        totals["runs"] += 1
        if not re.fullmatch("[0-9a-f]{32}", row[0]):
            raise ValueError
        reports[row[0]] = list(row[1:4])
        if row[5] is not None:
            try:
                meters[obs.ticket(row[0])] = (_parse(row[5]), row[6], row[1])
            except Exception:
                pass
        for key, value in zip(("requests", "failed", "scored"), row[1:4]):
            totals[key] += _num(value, 100000)
        totals["exhausted_runs"] += row[4] == "interest_share_exhausted"

    for r in db.execute(_HISTORY, (day, obs.MODEL)):
        kind, code = _classify(r["status"])
        counts = groups[kind if code is None else kind + "_" + str(code)]
        _ledger(counts, r)
        totals["matched"] += 1
        complete = kind == "complete"
        totals["noncomplete"] += not complete
        size, saved = _num(r["size"], 24), _num(r["saved"], 24)
        if not size or saved > size or (saved and not complete):
            raise ValueError
        totals["saved"] += saved
        owner = matched[r["owner"]]
        owner[0] += 1
        owner[1] += not complete
        owner[2] += saved
        counts["items"] += size
        counts["scores_saved"] += saved
        if complete:
            counts["complete_with_missing_scores"] += saved < size
        else:
            counts["attempts_with_later_same_run_full_group"] += bool(r["recovered"])
            counts["recovery_unknown"] += not r["recovered"]
        counts["counts_toward_answer_limit"] += complete or r["status"].startswith("finish_")
        if r["seconds"] is not None and 0 <= r["seconds"] <= 86400:
            counts["elapsed_ms"] += round(1000 * r["seconds"])
        else:
            counts["missing_elapsed"] += 1

        # The legacy client included a tier key only on a parsed Flex request.
        # Errors without an envelope need direct observation or first-call evidence.
        m = metadata.get(obs.ticket(r["reference"]), {})
        u = _parse(r["usage"] or "{}")
        attempt = re.fullmatch("interest-v1-" + r["owner"] + "-([12])-[0-9a-f]{64}", r["reference"])
        if not attempt:
            raise ValueError
        requested = obs._tier(m.get("requested"))
        if requested == "unknown":
            if attempt[1] == "2":
                requested = "standard"
            elif r["first_call"] or "service_tier" in u:
                requested = "flex"
            elif "prompt_tokens" in u:
                requested = "standard"
            counts["legacy_tier_inferred"] += requested != "unknown"
        counts["requested_" + requested] += 1
        served = obs._tier(m.get("served", u.get("service_tier")))
        counts["served_" + served] += 1
        legacy = obs._tier(u.get("service_tier"))
        counts["tier_uncorroborated"] += bool(m) and legacy != "unknown" and served != legacy
        counts["legacy_flex_echo"] += legacy == "flex"
        if meters:
            retryable = (not complete and not r["status"].startswith("finish_")
                         and (requested == "flex" or code in (429, 500, 502, 503, 504) or kind == "transport"))
            if (kind in ("unknown", "interrupted") or (requested == "unknown" and not retryable
                    and not complete and not r["status"].startswith("finish_"))):
                retryable = None
            flags[obs.ticket(r["reference"])] = (obs.ticket(r["owner"]), attempt[1] == "2",
                                                 attempt[1] == "1" and retryable)
        if attempt[1] == "2":
            counts["retry_calls"] += 1
        elif kind in ("interrupted", "unknown"):
            counts["retry_rule_unknown"] += 1
        elif not complete and not r["status"].startswith("finish_"):
            if requested == "flex" or code in (429, 500, 502, 503, 504) or kind == "transport":
                counts["retry_rule_permits"] += 1
            elif requested == "unknown":
                counts["retry_rule_unknown"] += 1

        # Replay the existing bill, including its response-tier rule. Never issue
        # a credit or claim a verified discount. Missing receipts stay uncertain.
        money = u.get("cost_usd")
        if money is not None and (type(money) not in (int, float) or not 0 <= money <= 100
                                  or abs(Decimal(str(money)).as_tuple().exponent) > 80):
            raise ValueError
        usage = dict(prompt=u.get("prompt_tokens"), completion=u.get("completion_tokens"),
                     total=u.get("total_tokens"), cached=u.get("cached_prompt_tokens"),
                     reasoning=u.get("reasoning_tokens"), reported_nano=None if money is None else
                     obs._cost(Decimal(str(money))))
        for field in _COUNTERS:
            if type(usage[field]) is float:
                usage[field] = None  # The legacy client can retain nonintegral metadata.
                counts["noninteger_counters"] += 1
        _gap(counts, usage["reported_nano"], r)
        proxy = _usage(counts, usage, rates)
        if proxy is not None and r["basis"] == "estimated":
            counts["flat_usage_nano"] += proxy
            counts["matched_debit_nano"] += r["debit"]
        try:
            bill, basis = pb.charge("google", obs.MODEL, date.fromisoformat(day), u,
                                    _num(r["output_limit"], 4096), r["maximum"])
        except pb.CostCeilingExceeded:
            counts["cannot_price"] += 1
            continue
        if u.get("service_tier") == "flex" and basis == "estimated":
            bill = (bill + 1) // 2
            counts["tier_rule_applied"] += 1
        if r["basis"] in ("pending", "disputed"):
            counts["needs_reconciliation"] += 1
        else:
            counts["policy_match" if (r["debit"], r["basis"]) == (bill, basis) else "check_bill"] += 1
    totals["report_mismatches"] = sum(matched[owner] != values for owner, values in reports.items())
    reconciled = totals["runs"] > 0 and not totals["report_mismatches"]
    result = dict(summary=totals, matched_report=reconciled, by_status=dict(groups))
    if reconciled and len(meters) == len(reports):
        try:
            from paper_scout import history_waves
            result["measurement_v1"] = history_waves.compare(meters, events, flags, blocked)
        except Exception:
            pass  # An optional diagnostic cannot invalidate ordinary financial evidence.
    return result


def _exposure(db, day):
    # Shared financial counters only, including carried and still-open amounts.
    total, unresolved, prior, hold, disputes, pending, bound = db.execute("""
        SELECT sum(coalesce(debit,maximum)),
        sum(CASE WHEN basis NOT IN ('estimated','unsent') AND reference NOT LIKE 'interest-hold-%'
                 THEN maximum ELSE 0 END),
        sum(CASE WHEN day<? THEN coalesce(debit,maximum) ELSE 0 END),
        sum(CASE WHEN reference LIKE 'interest-hold-%' THEN coalesce(debit,maximum) ELSE 0 END),
        sum(basis='disputed'),sum(basis IN ('pending','pending_batch')),
        sum(CASE WHEN basis IN ('estimated','unsent') THEN debit ELSE maximum END) FROM operational_provider_calls WHERE provider='google'
        AND day<=? AND (ended>=? OR debit IS NULL OR basis='disputed')""", (day, day, day)).fetchone()
    def dollars(query):
        row = db.execute(query, (day,)).fetchone()
        if not row or row[0] is None:
            return None
        if type(row[0]) not in (int, float) or not 0 <= row[0] <= 100:
            raise ValueError
        return _num(round(row[0] * pb.USD))
    return dict(google_nano=_num(total or 0), conservative_nano=_num(bound or 0),
                pending=_num(pending or 0), frozen=bool(disputes), unresolved_nano=_num(unresolved or 0),
                carry_nano=_num(prior or 0), hold_nano=_num(hold or 0), disputes=_num(disputes or 0),
                shared_router_nano=dollars("SELECT spent FROM operational_daily_budget WHERE day=?"),
                scout_router_nano=dollars("SELECT scout_router FROM operational_provider_days WHERE day=?"))


def _saved(db, row, day, size):
    # No paper IDs, score values or response fields cross the SQL boundary.
    match = db.execute("""SELECT status, json_array_length(papers),
                      (SELECT COUNT(*) FROM interest_scores_v1 s WHERE s.reference=i.reference
                       AND s.day=i.day AND s.step='score' AND s.version='interest-v1')
                      FROM interest_calls_v1 i WHERE i.reference=? AND i.owner=? AND i.day=?
                      AND i.step='score' AND i.reference LIKE 'interest-v1-%'""",
                       (row["reference"], row["owner"], day)).fetchone()
    if not match or match[1] != size or (match[2] and match[0] != "complete"):
        raise ValueError
    return _num(match[2], size)


def _snapshot(db, day):
    rates = pb.prices("google", obs.MODEL, date.fromisoformat(day))
    coverage = obs._coverage(db, day)
    present = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (obs.TABLE,)).fetchone()
    actual, lanes, financial = {}, defaultdict(Counter), Counter()
    for r in db.execute("""SELECT reference,owner,maximum,debit,basis,benchmark FROM operational_provider_calls
            WHERE provider='google' AND model=? AND day=? AND benchmark IN (0,2)
            AND reference NOT LIKE 'interest-hold-%' AND basis!='unsent'""", (obs.MODEL, day)):
        actual[obs.ticket(r["reference"])] = r
        _ledger(financial, r)
    if len(actual) != coverage["calls"]:
        raise ValueError
    events, metadata, peak = [], {}, None
    if present:
        for r in db.execute("""SELECT ticket,lane,reserved_us,settled_us,maximum,debit,basis,metadata
                FROM gemini_observations_v1 WHERE day=? ORDER BY reserved_us""", (day,)):
            a, lane = actual.get(r["ticket"]), r["lane"]
            if not a or any(a[k] != r[k] for k in ("maximum", "debit", "basis")):
                continue
            if lane not in obs.LANES or (lane == "science") != (a["benchmark"] == 0):
                raise ValueError
            if (_num(r["reserved_us"], 10**16) > _num(r["settled_us"], 10**16)
                    or r["reserved_us"] // 86400000000 != (date.fromisoformat(day) - date(1970, 1, 1)).days):
                raise ValueError
            m = _parse(r["metadata"])
            if (r["settled_us"] // 86400000000 != r["reserved_us"] // 86400000000
                    or not _num(m["items"], 1 if lane == "science" else 24)):
                raise ValueError
            if lane in ("score", "historical", "recovered"):
                m["_saved"] = _saved(db, a, day, m["items"])
            _sample(lanes[lane], r, m, rates)
            balance = _num(m["prior"]) + (r["maximum"] if lane == "science" else _num(m["hold"]))
            peak = max(peak or 0, balance)
            metadata[r["ticket"]] = m
            events.append((r, m))
    coverage["matched"] = len(events)
    coverage["table_present"] = bool(present)
    exposure = _exposure(db, day)
    exposure["sampled_google_peak_nano"] = peak
    bad = any(coverage[k] for k in ("gaps", "conflicts", "unmatched"))
    blocked = bad or any(exposure[k] for k in ("frozen", "pending", "hold_nano"))
    blocked |= exposure["conservative_nano"] != exposure["google_nano"]
    blocked |= exposure["conservative_nano"] > 10 * pb.USD
    # Lower bound on amounts definitely already spent. An interest run's own
    # prior transfers are part of its hold and must not be added a second time.
    for event, meta in events:
        outside = own = group = 0
        for other, fields in events:
            paid = other["debit"] if other["basis"] == "estimated" else other["maximum"]
            same = event["lane"] != "science" and fields.get("run") == meta["run"]
            if same:
                group += paid
            if other["settled_us"] < event["reserved_us"]:
                if same:
                    own += paid
                else:
                    outside += paid
        blocked |= meta["prior"] < outside
        if event["lane"] != "science":
            blocked |= own > meta["hold"] - meta["left"] or group > meta["hold"]
    coverage["alternatives_blocked"] = bool(blocked)
    return dict(schema=1, day=day, coverage=coverage, rates_nano=list(rates),
                ledger=financial, lanes=dict(lanes), exposure=exposure,
                history=_history(db, day, rates, metadata, events, blocked), shadow=_shadow(events, blocked, day))


def summarize(path, day):
    """Return one private UTC aggregate or a fixed failure marker. Caller verifies provenance and closure."""
    try:
        if type(day) is not str or date.fromisoformat(day).isoformat() != day:
            raise ValueError
        source = Path(path)
        if source.is_symlink() or not source.is_file():
            raise ValueError
        source = source.resolve(strict=True)
        for suffix in ("-wal", "-shm", "-journal"):
            related = source.with_name(source.name + suffix)
            if related.exists() or related.is_symlink():
                raise ValueError
        # The caller MUST supply a verified, stationary copy isolated from all
        # writers. SQLite's ordinary read-only mode can create WAL sidecars.
        uri = source.as_uri() + "?mode=ro&immutable=1"
        with closing(sqlite3.connect(uri, uri=True, timeout=0)) as db:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA query_only=ON")
            db.execute("PRAGMA trusted_schema=OFF")
            db.execute("PRAGMA temp_store=MEMORY")
            db.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 2**20)
            db.execute("BEGIN")
            end = time.monotonic() + 5
            db.set_progress_handler(lambda: time.monotonic() > end, 4096)
            db.set_authorizer(_guard)
            return _snapshot(db, day)
    except Exception:
        # Never pass through provider text, paths, SQL exceptions or partial evidence.
        return {"unavailable": True}
