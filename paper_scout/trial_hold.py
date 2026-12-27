"""Keeps part of OpenRouter's daily $3 for the approved gate trial. Fresh Tier 1 papers never pay for it.

The owner approved the trial on 27 December 2026 inside the unchanged daily limits, with fresh Tier 1
papers first. Ordinary reviews therefore stop earlier on these days, and fresh Tier 1 papers may still use
the whole limit. The hold ends by itself after seven days, or as soon as every answer has arrived.
"""
from contextlib import closing
from datetime import date
from pathlib import Path
import sqlite3

DAYS = (date(2026, 12, 28), date(2027, 1, 3))
USD = 0.50
#: 60 papers and 10 repeats.
ANSWERS = 70


def usd(path, day):
    """What ordinary reviews must leave today. Zero outside the trial."""
    if not DAYS[0] <= day <= DAYS[1] or not Path(path).is_file():
        return 0.0
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("PRAGMA table_info(gate_trial_calls_v1)").fetchone():
            return USD   # The trial has not started yet.
        done, = db.execute("""SELECT COUNT(*) FROM (SELECT 1 FROM gate_trial_calls_v1 WHERE provider='openrouter'
            AND case_id LIKE 'G%' GROUP BY case_id,repeat HAVING MAX(status='answered') OR COUNT(*)>=2)""").fetchone()
    return USD if done < ANSWERS else 0.0
