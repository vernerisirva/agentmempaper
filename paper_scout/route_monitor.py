"""Aggregate ordinary DeepSeek traffic only. No decisions, policy changes or extra requests."""
from collections import Counter, defaultdict
from datetime import date
from math import sqrt

from paper_scout.promotion_protocol import ADJUDICATION_POLICY, ADJUDICATOR_MODEL

ROUTES = ("Baidu", "Wafer", "DigitalOcean", "DeepInfra", "DeepSeek", "Inworld",
          "Alibaba", "CoreWeave", "Nebius", "Parasail", "Pearl Research")
LANES = ("recent", "trending", "backlog")
CELLS = tuple(f"{lane}_{size}" for lane in LANES for size in ("short", "long"))
DECISIONS = ("required", "vetoes", "audits", "audit_disagreements")
RESPONSES = ("calls", "success", "contract_failures", "other_failures", "elapsed_ms", "unpriced",
             "prompt_tokens", "known_cost_usd")
MIN_CURRENT, MIN_HISTORY = 15, 50


def route_name(name):
    """Use a fixed vocabulary for both public reports. No arbitrary response text."""
    return name if name in ROUTES else "other" if name else "unattributed"


def record_judgment(rows, execution, lane):
    """Attribute a completed pair only to its successful adjudicator. Never a failed retry."""
    calls = [c for c in execution.get("calls") or () if c.get("kind") == "adjudicator"
             and c.get("provider") == "openrouter" and c.get("model") == ADJUDICATOR_MODEL
             and c.get("status") == "success"]
    call = calls[0] if len(calls) == 1 else {}
    name = route_name(call.get("openrouter_provider"))
    row = rows.setdefault(name, dict.fromkeys(DECISIONS, 0))
    plan = execution["adjudication"]
    if plan.get("mode") == "audit":
        row["audits"] += 1
        row["audit_disagreements"] += bool(plan.get("disagreement"))
    elif plan.get("mode") == "required":
        row["required"] += 1
        row["vetoes"] += bool(plan.get("disagreement"))
        tokens = (call.get("usage") or {}).get("prompt_tokens")
        if lane in LANES and type(tokens) is int and tokens > 0:
            cell = lane + ("_short" if tokens < 32768 else "_long")
            row[cell] = row.get(cell, 0) + 1
            row[cell + "_vetoes"] = row.get(cell + "_vetoes", 0) + int(bool(plan.get("disagreement")))


def _valid(value, money=False):
    return (type(value) is int or (money and type(value) is float)) and 0 <= value < 2**53


def _counts(source, fields):
    if not isinstance(source, dict) or not all(_valid(source.get(k), k == "known_cost_usd") for k in fields):
        raise ValueError("unavailable counters")
    return Counter({k: source[k] for k in fields})


def _judgments(source):
    row = _counts(source, DECISIONS)
    for cell in CELLS:
        if cell in source or cell + "_vetoes" in source:
            row.update(_counts(source, (cell, cell + "_vetoes")))
            if row[cell + "_vetoes"] > row[cell]:
                raise ValueError("invalid stratum")
    size = sum(row[k] for k in CELLS)
    held = sum(row[k + "_vetoes"] for k in CELLS)
    if not (held <= row["vetoes"] <= row["required"] and
            size - held <= row["required"] - row["vetoes"] and row["audit_disagreements"] <= row["audits"]):
        raise ValueError("invalid judgment counts")
    return row


def _run(run):
    """Accept an entire run's response breakdown or none of it. Historic judgments stay pooled."""
    cost, plan = run["cost"], run["adjudication"]
    calls = _counts(cost, ("deepseek_calls", "route_rejections_before_inference"))
    papers = _counts(run["assessment"], ("papers_successfully_assessed", "papers_attempted"))
    judgments = _counts(plan, ("required_adjudications", "adjudicator_vetoes",
                                "audit_adjudications", "audit_disagreements", "dual_model_assessments"))
    total = _judgments(dict(required=judgments["required_adjudications"], vetoes=judgments["adjudicator_vetoes"],
                            audits=judgments["audit_adjudications"], audit_disagreements=judgments["audit_disagreements"]))
    table = run["budget"]["router_responses"]
    if not isinstance(table, dict) or not calls["deepseek_calls"]:
        raise ValueError("no response breakdown")
    details = plan.get("route_judgments_v1")
    if details is not None and (not isinstance(details, dict) or not set(details) <= set(table)):
        raise ValueError("unknown routes")
    routes = {}
    for key, fields in table.items():
        name = key if key == "unattributed" else route_name(key)
        row = _counts(fields, RESPONSES)
        if (row["success"] + row["contract_failures"] + row["other_failures"] != row["calls"]
                or row["unpriced"] > row["calls"]):
            raise ValueError("inconsistent response counts")
        if details is not None:
            if key in details:
                row.update(_judgments(details[key]))
            if row["required"] + row["audits"] > row["success"]:
                raise ValueError("judgments exceed successful calls")
        routes.setdefault(name, Counter()).update(row)
    dual = judgments["dual_model_assessments"]
    if (sum(r["calls"] for r in routes.values()) != calls["deepseek_calls"]
            or dual != total["required"] + total["audits"]
            or not dual <= papers["papers_successfully_assessed"] <= papers["papers_attempted"]
            or dual > sum(r["success"] for r in routes.values())
            or calls["route_rejections_before_inference"] > sum(r["other_failures"] for r in routes.values())
            or (details is not None and any(sum(r[k] for r in routes.values()) != total[k] for k in DECISIONS))):
        raise ValueError("inconsistent totals")
    return routes, total, calls["route_rejections_before_inference"]


def _pool(records):
    rows, total, rejects = defaultdict(Counter), Counter(), 0
    for routes, decisions, refusals in records:
        rejects += refusals
        total.update(decisions)
        for name, row in routes.items():
            rows[name].update(row)
            total.update({k: v for k, v in row.items() if k not in DECISIONS})
    return rows, total, rejects


def _rate(k, n):
    if not n:
        return None
    p, z = k/n, 1.96
    center = p + z*z/(2*n)
    radius = z * sqrt((p*(1-p)+z*z/(4*n))/n)
    return dict(events=k, n=n, rate=round(p, 5), low=round((center-radius)/(1+z*z/n), 5),
                high=round((center+radius)/(1+z*z/n), 5))


def _summary(row, calls):
    n = row["calls"]
    return dict(calls=n, share=round(n/calls, 5) if calls else None, failed=n-row["success"],
                unpriced=row["unpriced"], contract_failures=row["contract_failures"],
                mean_usd=round(row["known_cost_usd"]/n, 7) if n and not row["unpriced"] else None,
                mean_seconds=round(row["elapsed_ms"]/1000/n, 2) if n else None,
                mean_prompt_tokens=round(row["prompt_tokens"]/n) if n else None,
                objection=_rate(row["vetoes"], row["required"]),
                disagreement=_rate(row["vetoes"]+row["audit_disagreements"], row["required"]+row["audits"]))


def _compare(name, current, previous, now, past):
    today, prior = _summary(current, now["calls"]), _summary(previous, past["calls"])
    flags = []
    if now["calls"] >= MIN_CURRENT and past["calls"] >= MIN_HISTORY:
        if abs(today["share"] - prior["share"]) >= .30:
            flags.append("Response share shifted")
        elif prior["share"] >= .15 and not today["calls"]:
            flags.append("No observed responses")
    if today["calls"] >= MIN_CURRENT and prior["calls"] >= MIN_HISTORY:
        for field, label in (("mean_usd", "Cost per call"), ("mean_seconds", "Mean latency")):
            before, after = prior[field], today[field]
            if before and after is not None and (after >= before*2 or after <= before/2):
                flags.append(label + " changed")
    if name not in ROUTES and name != "All" and today["calls"]:
        flags.append("Check provider attribution")
    # Use a same-host baseline where possible. New hosts have only a historical mix comparator.
    baseline = previous if name in ROUTES and previous["required"] >= MIN_HISTORY else past
    old = _rate(baseline["vetoes"], baseline["required"])
    new = today["objection"]
    if old and new and new["n"] >= MIN_CURRENT and old["n"] >= MIN_HISTORY:
        if abs(new["rate"] - old["rate"]) >= .15 and (new["low"] > old["high"] or old["low"] > new["high"]):
            flags.append("Objection rate shifted")
    # Standardize historical rates to today's queue × input-length distribution on common support.
    cells = [k for k in CELLS if baseline[k] >= 5 and current[k]]
    matched = sum(current[k] for k in cells)
    mix = dict(matched=matched, observed=sum(current[k+"_vetoes"] for k in cells),
               expected=round(sum(current[k]*baseline[k+"_vetoes"]/baseline[k] for k in cells), 2)) if matched else None
    return dict(route=name, current=today, prior=prior, comparison="pooled" if baseline is past else "same route",
                reference=old, matched=mix, alerts=flags)


def monitor(days):
    """days contains newest-first reconciled automatic runs for the pinned model pair."""
    eligible = []
    for day, runs in days:
        if not runs:
            continue
        try:
            rows = [_run(r) for r in runs if r["adjudication"]["policy"] == ADJUDICATION_POLICY]
            if len(rows) == len(runs):
                eligible.append((day, rows))
        except (KeyError, TypeError, ValueError):
            if not eligible:
                return dict(day=day, unavailable=True)
    if not eligible:
        return None
    day, latest = eligible[0]
    prior = [(d, rows) for d, rows in eligible[1:] if 0 < (date.fromisoformat(day) - date.fromisoformat(d)).days <= 14]
    routes, total, rejected = _pool(latest)
    before, base, _ = _pool(r for _, rows in prior for r in rows)
    result = [_compare("All", total, base, total, base)]
    if rejected:
        result[0]["alerts"].append("Check offers within price caps")
    for name in sorted(routes.keys() | before.keys()):
        result.append(_compare(name, routes[name], before[name], total, base))
    return dict(day=day, prior_dates=[d for d, _ in prior], rejected=rejected, rows=result)
