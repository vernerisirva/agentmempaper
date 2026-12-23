"""Report commitments separately from quality and eligibility. No dispatch decisions here."""
from paper_scout import interest_budget
from paper_scout.provider_budget import LIMIT, STUDY_DAY, USD

ROUTES = {"gemini-standard-low": "Gemini 3.8 Flash", "mini-low": "GPT-5.4 mini", "nano-low": "GPT-5.4 nano"}


def measure(db, tables, day, disputed):
    """Use the same charged dates and holds as the direct-provider ledger."""
    has_notes = "discovery_notes_v1" in tables
    note = "LEFT JOIN discovery_notes_v1 n USING(reference)" if has_notes else ""
    kind = "0"
    if has_notes:
        columns = {r[1] for r in db.execute("PRAGMA table_info(discovery_notes_v1)")}
        if "origin" in columns:
            kind = "CASE WHEN n.origin='preliminary' THEN 1 ELSE 0 END"
    counts = {}
    for provider, benchmark, origin, calls, debit in db.execute(f"""
            SELECT c.provider, c.benchmark, {kind}, COUNT(*), SUM(COALESCE(c.debit,c.maximum))
            FROM operational_provider_calls c {note}
            WHERE (? BETWEEN c.day AND c.ended OR c.debit IS NULL) AND c.basis!='unsent'
            GROUP BY 1,2,3""", (str(day),)):
        if provider not in ("google", "openai"):
            continue
        purpose = ("science" if not benchmark else "interest" if benchmark == interest_budget.LANE
                   else "preliminary" if origin else "experimental")
        counts.setdefault(purpose, {})[provider] = dict(
            calls=calls, usd=None if provider in disputed else debit / USD)
    result = dict(direct=counts, study={})
    if "preliminary_study_jobs" not in tables:
        return result
    for route, provider, n, complete, unknown, cost in db.execute("""
        SELECT j.route,c.provider,COUNT(*),SUM(j.status='complete'),
               SUM(c.debit IS NULL OR c.basis!='estimated' OR j.status NOT IN ('complete','invalid','failed')),
               SUM(c.debit)
        FROM preliminary_study_jobs j JOIN operational_provider_calls c USING(reference)
        WHERE c.day=? AND c.benchmark=1 GROUP BY 1,2""", (str(STUDY_DAY),)):
        if route not in ROUTES or provider in disputed or unknown:
            continue
        row = dict(calls=n, complete=complete, usd=cost/USD,
                   unit=cost/USD/complete if complete else None)
        if route == "gemini-standard-low" and provider == "google" and n == 76 and complete and cost:
            # Price-only counterfactual. No additional authorization, quality or throughput implied.
            free = LIMIT["google"] - 6*USD - USD//2
            row.update(december=min(192, free*complete//cost), january=min(192, free*complete//(2*cost)))
        result["study"][route] = row
    return result


def render(data):
    lines = []
    for key, label in (("science", "Science including recovery"), ("interest", "Interest feed"),
                       ("preliminary", "Recurring notes"),
                       ("experimental", "Experiments including manual pilots")):
        values = []
        for provider, name in (("google", "Gemini"), ("openai", "OpenAI")):
            item = data.get("direct", {}).get(key, {}).get(provider)
            if item:
                amount = "disputed" if item["usd"] is None else f"${item['usd']:.4f}"
                values.append(f"{name} {item['calls']} calls or holds ({amount})")
        if values:
            lines.append(f'{label} · {", ".join(values)}')
    html = "<p>" + "<br>".join(lines) + "</p>" if lines else ""
    study = data.get("study", {})
    if not study:
        return html
    html += "<h3>December 19 manual study · experimental only</h3>"
    for key, name in ROUTES.items():
        row = study.get(key)
        if row:
            rate = f"${row['unit']:.4f} per valid note" if row["unit"] is not None else "no valid notes"
            html += f"<p>{name} · {row['complete']} of {row['calls']} valid · ${row['usd']:.4f} · {rate}</p>"
    gemini = study.get("gemini-standard-low", {})
    if "december" in gemini:
        html += f"""<p>Daily Gemini price scenario at the experimental mean · December 2026
        {gemini['december']} valid notes, January 2027 {gemini['january']} at double the token price.
        This assumes $3.50 for notes after $6 for science and $0.50 for recovery, with at most
        192 free slots. Holds, eligibility and run limits can reduce throughput.</p>"""
    return html + """<p class="note">These technical counts include no scientific credit.
    A valid response can still have inaccurate claims or weak citations. Experimental notes stay private.
    These projections do not establish readiness, daily capacity or a useful review.</p>"""
