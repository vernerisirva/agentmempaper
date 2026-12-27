"""Say early that a price or a setting is about to run out.

Information only. The checks that refuse a request are in provider_budget and interest_budget.
The daily run and the coverage page show the notices. A small workflow of its own runs this with
--alert and fails when something needs a person, because GitHub sends an email about a failed run.
"""
from datetime import UTC, date, datetime, timedelta
from html import escape
import os
import sys

from paper_scout import interest_budget, provider_suspension
from paper_scout.provider_budget import EXPIRES, RATES, USD, VERIFIED

EARLY, URGENT = 30, 7
NAMES = {"google": "Gemini", "openai": "OpenAI"}
#: How GitHub marks each level in the run's list of annotations. None of them fails a step.
COMMANDS = {"planned": "notice", "soon": "warning", "urgent": "error"}


def _day(value):
    return f"{value:%-d %B %Y}"


def notices(today, token_ends=None):
    """What runs out within EARLY days, or already has. ``planned`` needs nobody's action."""
    found = []
    if token_ends and (left := (token_ends - today).days) <= EARLY:
        found.append(("urgent" if left <= URGENT else "soon", (
            f"The access token for the private state {'ends' if left >= 0 else 'ended'} on {_day(token_ends)}. Without it every "
            "run stops at its first step. Create a new one with the same access and store it as PAPER_SCOUT_STATE_TOKEN.")))
    for provider, last in EXPIRES.items():
        left = (last - today).days
        if provider_suspension.suspended(provider) or left > EARLY:
            continue
        when = f"are valid through {_day(last)}, {left} more {'day' if left == 1 else 'days'}. After that" if left > 0 else (
            "are valid for the last time today. After that" if not left else f"expired after {_day(last)}. Now")
        found.append(("urgent" if left <= URGENT else "soon", (
            f"The {NAMES.get(provider, provider)} prices were checked on {_day(VERIFIED[provider])} and {when} every such request is "
            "refused. Scoring and assessment that need it stop, while discovery and publication continue. To renew, compare "
            "RATES in paper_scout/provider_budget.py with the provider's price page and move VERIFIED.")))
    for (provider, model), steps in RATES.items():
        for first, *rate in steps[1:]:
            if today < first <= today + timedelta(days=EARLY) and not provider_suspension.suspended(provider):
                found.append(("planned", f"From {_day(first)} the ledger charges {model} at ${rate[0] / 1000:.2f} per million "
                                         f"input tokens and ${rate[1] / 1000:.2f} per million output tokens."))
    first, last = interest_budget.RAISED_DAYS
    if first <= today <= last:
        found.append(("planned", f"The reading list's share of ${interest_budget.RAISED / USD:.2f} a day ends after {_day(last)}. "
                                 f"From the next day it is ${interest_budget.FEED / USD:.2f} again."))
    return [dict(level=level, text=text) for level, text in found]


def render(rows):
    return "".join(f'<p class="notice {r["level"]}">{escape(r["text"])}</p>' for r in rows)


def main(argv=()):
    today, ends = datetime.now(UTC).date(), os.environ.get("PAPER_SCOUT_STATE_TOKEN_ENDS", "")
    rows = notices(today, date.fromisoformat(ends[:10]) if ends else None)
    for row in rows:
        print(f'::{COMMANDS[row["level"]]}::{row["text"]}')
    if rows and os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            print("### Expiring prices and settings\n", *(f'- {row["text"]}' for row in rows), "", sep="\n", file=summary)
    if "--alert" in argv:   # every day in the last week, and on Mondays before that
        return int(any(r["level"] == "urgent" or r["level"] == "soon" and not today.weekday() for r in rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
