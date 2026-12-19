"""Public operational measurements. Never copy free text, credentials, or account data."""
from __future__ import annotations

from collections import defaultdict
from datetime import UTC, datetime, timedelta
from html import escape
import json
from statistics import median

from paper_scout.promotion_protocol import MODEL_PROVIDERS


PROVIDERS = {"google": "Google", "openai": "OpenAI", "openrouter": "OpenRouter"}


def _time(value):
    """SQLite stores first_seen_at in UTC without an offset. Date-only entries lack precision."""
    if not isinstance(value, str) or value[10:11] not in ("T", " "):
        return None
    try:
        stamp = datetime.fromisoformat(value)
        return stamp.astimezone(UTC) if stamp.tzinfo else stamp.replace(tzinfo=UTC)
    except (ValueError, OverflowError):
        return None


def first_discovery(timestamps):
    """Wait begins when any active track first saw the deduplicated paper."""
    first = min(filter(None, map(_time, timestamps)), default=None)
    return first.isoformat() if first else None


def _runs(folder, days):
    """Only back up a flow observation with reports from the same UTC reservation day."""
    by_day = defaultdict(dict)
    if folder:
        for path in folder.glob("operational-metrics-*.json"):
            day = path.name.removeprefix("operational-metrics-")[:10]
            if day not in days:
                continue
            try:
                run = json.loads(path.read_text())
                start, end = _time(run["started_at"]), _time(run["completed_at"])
                if (start and end and start <= end and start.date().isoformat() == end.date().isoformat()
                        == run["budget"]["reservation_day_utc"] == day):
                    # The per-manuscript selection history dominates the size of
                    # a report. Retain only the summaries needed across runs.
                    run = {key: run.get(key) for key in ("budget", "assessment", "adjudication",
                                                        "cost", "preflight", "provider_ledger")}
                    # Only one writer may own a reservation. Conflicting copies are ambiguous.
                    runs = by_day[day]
                    if runs.setdefault(start, run) != run:
                        runs[start] = None
            except (OSError, ValueError, TypeError, KeyError, RecursionError):
                continue
    return by_day


def _number(value, *, money=False):
    if (type(value) is int or (money and type(value) is float)) and 0 <= value < 2**53:
        return value


def _total(values):
    return sum(values) if all(v is not None for v in values) else None


def _ratio(value, denominator):
    return round(value / denominator, 8) if value is not None and denominator else None


def _field(run, section, key):
    fields = run.get(section)
    return fields.get(key) if isinstance(fields, dict) else None


def _count(runs, section, key):
    return _total([_number(_field(run, section, key)) for run in runs])


def _ledger(run, day, provider):
    snapshot = run.get("provider_ledger")
    if isinstance(snapshot, dict) and snapshot.get("day") == day:
        entry = _field(snapshot, "providers", provider)
        if isinstance(entry, dict):
            return entry
    return {}


def _model(run, provider):
    roles = _field(run, "preflight", "roles")
    expected = {"google": "primary", "openrouter": "adjudicator"}.get(provider)
    for role in roles if isinstance(roles, list) else ():
        if isinstance(role, dict) and role.get("provider") == provider and role.get("role") == expected:
            name = role.get("model")
            if isinstance(name, str) and MODEL_PROVIDERS.get(name) == provider:
                return name


def _provider(runs, day, provider):
    """Sum run deltas once. The last ledger snapshot already includes all earlier debits."""
    entries = [_ledger(run, day, provider) for run in runs]
    usage = {k: _number(entries[-1].get(k), money=True)
             for k in ("limit_usd", "used_usd", "remaining_usd")}
    limit, used, left = usage["limit_usd"], usage["used_usd"], usage["remaining_usd"]
    # Do not publish a lower, account-specific allowance from a provider.
    if limit is None or used is None or (left is not None and abs(left - max(0, limit-used)) > 1e-8):
        usage["remaining_usd"] = None
    usage["run_usd"] = _total([_number(entry.get("run_usd"), money=True) for entry in entries])
    if used is not None and usage["run_usd"] is not None and usage["run_usd"] > used + len(runs) * 1e-8:
        usage.update(run_usd=None, used_usd=None, remaining_usd=None)
    key = {"google": "gemini", "openrouter": "deepseek", "openai": "openai"}[provider]
    calls = _count(runs, "cost", key + "_calls")
    models = {_model(run, provider) for run in runs if _field(run, "cost", key + "_calls")}
    model = models.pop() if len(models) == 1 else None
    valid = None
    # The current pair records primary judgments and completed independent reviews,
    # including resumptions. A contract retry is an additional call for one review.
    if provider == "google" and model:
        valid = _count(runs, "adjudication", "primary_assessments")
    elif provider == "openrouter" and model:
        valid = _count(runs, "adjudication", "dual_model_assessments")
    if calls is None or valid is None or valid > calls:
        valid = None
    tokens = {}
    for kind in ("input_tokens", "output_tokens"):
        n = _count(runs, "cost", key + "_" + kind)
        # Legacy reports accumulate only reported token counts. A rejected request
        # without a usage object can leave the counter at zero.
        tokens[kind] = None if calls is None or (calls and n == 0) else n
    return dict(model=model, calls=calls, valid_reviews=valid, reviews_per_call=_ratio(valid, calls),
                **tokens, **usage)


def _outcomes(row, reports):
    if not row["reconciled"] or not reports:
        return None
    runs = [reports[start] for start in sorted(reports)]
    attempts = 0
    for run in runs:
        if not run:
            return None
        # Benchmarks debit the shared attempt cap separately from the production
        # assessment counter. They never represent completed scientific outcomes.
        benchmarks = _field(run, "provider_ledger", "benchmark_attempts")
        benchmarks = _number(benchmarks) if benchmarks is not None else 0
        if benchmarks is None or _number(_field(run, "budget", "prior_daily_attempts")) != attempts + benchmarks:
            return None
        attempted = _number(_field(run, "assessment", "papers_attempted"))
        completed = _number(_field(run, "assessment", "papers_successfully_assessed"))
        promoted = _number(_field(run, "assessment", "promoted"))
        if None in (attempted, completed, promoted) or not promoted <= completed <= attempted:
            return None
        attempts += attempted
    if attempts != row["attempts"] or _count(runs, "assessment", "papers_successfully_assessed") != row["completed"]:
        return None

    providers = {name: _provider(runs, row["day"], name) for name in PROVIDERS}
    router = None
    if _count(runs, "cost", "unknown_cost_calls") == _count(runs, "cost", "unattributed_calls") == 0:
        router = _total([_number(_field(run, "cost", "deepseek_cost_usd"), money=True) for run in runs])
    else:
        # A stopped run can report a partial OpenRouter debit. The remaining
        # allowance is unavailable until reconciliation, even if a limit is known.
        providers["openrouter"].update(run_usd=None, used_usd=None, remaining_usd=None)
    # Never present a known partial charge as an all-provider cost.
    nominal = _total([p["run_usd"] for p in providers.values()])
    basis = "nominal" if nominal is not None else "openrouter" if router is not None else None
    amount = nominal if nominal is not None else router
    promoted = _count(runs, "assessment", "promoted")
    dual = _count(runs, "adjudication", "dual_model_assessments")
    mismatches = _total([_count(runs, "adjudication", key) for key in ("audit_disagreements", "adjudicator_vetoes")])
    if dual is None or dual > row["completed"] or (mismatches is not None and mismatches > dual):
        dual = mismatches = None
    return dict(day=row["day"], completed=row["completed"], promoted=promoted,
                promotion_rate=_ratio(promoted, row["completed"]), dual=dual, disagreements=mismatches,
                disagreement_rate=_ratio(mismatches, dual), technical=_count(runs, "assessment", "technical_failures"),
                deferred=_count(runs, "adjudication", "adjudications_deferred"), providers=providers,
                openrouter_reported_usd=router, nominal_usd=nominal, cost_basis=basis,
                cost_per_completed_usd=_ratio(amount, row["completed"]), cost_per_promoted_usd=_ratio(amount, promoted))


def operations(history, today, completed_entries, folder):
    """Calendar windows exclude today. Sample sizes make partial measurement visible."""
    rows = {r["day"]: r for r in history}
    windows = []
    for length in (7, 30):
        days = [(today - timedelta(days=i)).isoformat() for i in range(1, length + 1)]
        measured = [rows[d] for d in days if d in rows and rows[d]["reconciled"]]
        windows.append(dict(days=length, reconciled_days=len(measured),
                            attempts=sum(r["attempts"] for r in measured) if measured else None,
                            completed=sum(r["completed"] for r in measured) if measured else None))
    days = [(today - timedelta(days=i)).isoformat() for i in range(30)]
    runs = _runs(folder, days)
    delays = defaultdict(list)
    for entry in completed_entries:
        seen, end = _time(entry.get("first_seen_at")), _time(entry.get("assessed_at"))
        if seen and end and seen <= end:
            delays[end.date().isoformat()].append((end - seen).total_seconds() / 3600)
    outcomes = []
    for day in days:
        if day in rows and (result := _outcomes(rows[day], runs.get(day))):
            sample = delays[day]
            result["latency_n"] = len(sample)
            result["median_hours"] = round(median(sample), 2) if sample else None
            outcomes.append(result)
    return dict(windows=windows, days=outcomes)


def _fmt(value, spec=","):
    if spec == ".1%" and value is not None and 0 < value < .001:
        return "&lt;0.1%"
    return "—" if value is None else format(value, spec)


def _money(value):
    if value is not None and 0 < value < .00001:
        return "&lt;$0.00001"
    return "—" if value is None else f"${value:.5f}"


def _row(label, values):
    return f'<tr><th scope="row">{label}</th>' + "".join(f"<td>{value}</td>" for value in values) + "</tr>"


def render_operations(data):
    windows = []
    for window in data["windows"]:
        counts = [_fmt(window[key]) for key in ("reconciled_days", "attempts", "completed")]
        windows.append(_row(f'Last {window["days"]} days', counts))

    outcomes, providers, budgets = [], [], []
    for r in data["days"]:
        day = r["day"]
        basis = {"nominal": "All · estimate", "openrouter": "OpenRouter only", None: "—"}[r["cost_basis"]]
        delay = "—"
        if r["latency_n"]:
            hours = r["median_hours"]
            duration = f"{hours:,.1f} h" if hours < 48 else f"{hours/24:,.1f} d"
            delay = f'{duration} ({r["latency_n"]})'
        outcomes.append(_row(day, [_fmt(r["promoted"]), _fmt(r["promotion_rate"], ".1%"),
            _fmt(r["disagreement_rate"], ".1%"), _fmt(r["dual"]), _fmt(r["technical"]), _fmt(r["deferred"]),
            delay, _money(r["cost_per_completed_usd"]), _money(r["cost_per_promoted_usd"]), basis]))
        for name, usage in r["providers"].items():
            if usage["calls"] is not None:
                providers.append(_row(day, [PROVIDERS[name], escape(usage["model"] or "—"), _fmt(usage["calls"]),
                    _fmt(usage["valid_reviews"]), _fmt(usage["reviews_per_call"], ".1%"),
                    _fmt(usage["input_tokens"]), _fmt(usage["output_tokens"])]))
        combined = {k: _total([p[k] for p in r["providers"].values()])
                    for k in ("limit_usd", "used_usd", "remaining_usd")}
        for name, usage in {**r["providers"], "combined": combined}.items():
            if usage["limit_usd"] is not None:
                label = PROVIDERS.get(name, "Combined")
                rate = _ratio(usage["used_usd"], usage["limit_usd"])
                bar = (f'<meter aria-label="{label} utilization" value="{rate}" max="1"></meter> '
                       if rate is not None and rate <= 1 else "")
                budgets.append(_row(day, [label, _money(usage["limit_usd"]), _money(usage["used_usd"]),
                                        bar + _fmt(rate, ".1%"), _money(usage["remaining_usd"])]))
    return dict(windows="".join(windows),
                outcomes="".join(outcomes) or '<tr><td colspan="11">No reconciled assessment reports</td></tr>',
                providers="".join(providers) or '<tr><td colspan="8">No reconciled provider reports</td></tr>',
                budgets="".join(budgets) or '<tr><td colspan="6">No daily provider ledger available</td></tr>')
