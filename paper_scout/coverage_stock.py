"""Public counts only. No ranking data, free-text failures or request information."""
from collections import Counter
from datetime import timedelta
from statistics import mean

from paper_scout.coverage_operations import COMPLETED
from paper_scout.operational_eligibility import TECHNICAL_OUTCOMES

ACCESS = {"adjudication_deferred": "verification", "manuscript_unavailable": "retrieval", "text_coverage_failure": "coverage",
          "integrity_failure": "identity"}


def stage(states, outcome):
    if any(s.get("retry") == "adjudication_deferred" for s in states):
        return "verification"
    outcomes = {s.get("outcome") for s in states}
    outcomes.discard(None)
    if not outcomes and outcome:
        outcomes.add(outcome)
    if len(outcomes) == 1:
        key = next(iter(outcomes))
        if key in ACCESS:
            return ACCESS[key]
        if key in TECHNICAL_OUTCOMES:
            return "other"
    return "unknown"


def inventory(entries, history, today, available, discovered=None):
    open_items = [e for e in entries if e["status_key"] not in COMPLETED]
    counts = Counter(e["status_key"] for e in open_items)
    current = [e for e in open_items if e["status_key"] == "queued"]
    outside = [e for e in open_items if e["status_key"] == "unavailable"]
    def breakdown(group):
        if not available:
            return None
        values = Counter(e.get("access_stage") for e in group)
        out = {k: values[k] for k in ("verification", "retrieval", "coverage", "identity", "other")}
        out["unknown"] = len(group) - sum(out.values())
        return out
    by_day = {row["day"]: row for row in history}
    weeks = []
    for offset in (0, 7):
        end = today - timedelta(days=offset + 1)
        rows = [by_day.get((end - timedelta(days=i)).isoformat()) for i in range(7)]
        complete = [r for r in rows if r and r.get("reconciled") and
                    all(r.get(k) is not None for k in ("discovered", "arrivals", "completed", "growth"))]
        week = dict(end=end.isoformat(), days=len(complete))
        if len(complete) == 7:
            for k in ("discovered", "arrivals", "completed", "growth"):
                week[k] = round(mean(r[k] for r in complete), 1)
        weeks.append(week)
    return dict(discovered=discovered, unresolved=len(open_items), queue=breakdown(current),
                unavailable=breakdown(outside), outside=len(open_items)-len(current) if available else None,
                discovery_only=counts["discovered"] if available else None, earlier=counts["historical"],
                retries=sum(bool(e.get("recovery")) and e.get("access_stage") != "verification"
                            for e in current) if available else None, weeks=weeks)


def render(data):
    stock = data.get("inventory")
    if not stock:
        return ""
    def num(value):
        return "—" if value is None else f"{value:,}"
    def cell(value, label):
        return f'<div><strong>{num(value)}</strong>{label}</div>'
    cards = ''.join([cell(stock["discovered"], "Discovered across active stores"),
                     cell(data["papers"], "In the public feed"),
                     cell(stock["unresolved"], "Feed papers without a current assessment"),
                     cell(data["queued"], "In the eligible queue"),
                     cell(stock["outside"], "Outside the queue"),
                     cell(stock["retries"], "Eligible technical retries")])
    rows = ""
    if stock["queue"] is not None:
        for key, label in (("verification", "Awaiting independent review"), ("retrieval", "Manuscript unavailable"),
                           ("coverage", "Insufficient text coverage"), ("identity", "Integrity check failed"),
                           ("other", "Other technical failure"), ("unknown", "Unconfirmed or mixed history")):
            rows += f'<tr><th scope="row">{label}</th><td>{stock["queue"][key]:,}</td><td>{stock["unavailable"][key]:,}</td></tr>'
    if not rows:
        rows = '<tr><td colspan="3">Assessment stages unavailable for this snapshot.</td></tr>'
    weeks = ""
    for w in stock["weeks"]:
        cells = ''.join(f'<td>{num(w.get(k))}</td>' for k in ("discovered", "arrivals", "completed", "growth"))
        weeks += f'<tr><th scope="row">{w["end"]}</th><td>{w["days"]}/7</td>{cells}</tr>'
    return f"""<section id="inventory"><h2>Where assessment stops</h2>
<p>Discovery includes all unique records in active stores at the last measured discovery close. The public feed is a narrower collection. Earlier reviews and revised manuscripts still count as unresolved under the current standard.</p>
<div class="stats">{cards}</div>
<p>Outside the queue are {num(stock['discovery_only'])} discovery-only papers, {num(stock['earlier'])} earlier reviews, {num(data['revised'])} revisions, {num(data['held'])} held and {num(sum(stock['unavailable'].values()) if stock['unavailable'] else None)} unavailable assessments.</p>
<div class="scroll" tabindex="0"><table aria-label="Last assessment stage"><thead><tr><th>Last recorded stage</th><th>Eligible</th><th>Unavailable assessment</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">A pending independent read already has stored evidence. Other papers need a fresh access check. Earlier retrieval failures can resolve. A failed integrity check can also concern a receipt. The accessible total is unknown until full text and evidence pass. Technical retries are included in the eligible column. A dash means unavailable data.</p>
<h3>Daily averages over closed weeks</h3>
<div class="scroll" tabindex="0"><table aria-label="Weekly daily rates"><thead><tr><th>Week ending UTC</th><th>Complete days</th><th>Discovered</th><th>Eligible arrivals</th><th>Completed</th><th>Net queue change</th></tr></thead><tbody>{weeks}</tbody></table></div>
<p class="note">Rates require seven reconciled days. Net change compares consecutive discovery closes. Cooldowns, identity corrections and holds can move this count without a completed review. Feed publication may occur later.</p></section>"""
