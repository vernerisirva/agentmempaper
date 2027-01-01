"""Plan-only daily observations in the existing private root database. No executor."""
from contextlib import closing
from datetime import timedelta
import json
import os
from pathlib import Path
import sqlite3

from paper_scout import queue_comparison as q
from paper_scout.daily_budget import benchmark_attempts

TABLE = """CREATE TABLE IF NOT EXISTS queue_shadow_v1(
 day TEXT NOT NULL, run TEXT NOT NULL, attempt TEXT NOT NULL, observed TEXT NOT NULL,
 report TEXT NOT NULL, PRIMARY KEY(day,run,attempt))"""


def normal():
    return (os.getenv("NORMAL_DAILY") == "true" and os.getenv("PAPER_SCOUT_WORKLOAD") == "science"
            and os.getenv("PAPER_SCOUT_ASSESSMENT_IDS") == "automatic"
            and not os.getenv("PAPER_SCOUT_DAILY_RESERVATION")
            and all(os.getenv(k,"").isdigit() for k in ("GITHUB_RUN_ID","GITHUB_RUN_ATTEMPT")))


def owner(db, day):
    if not normal():
        return None
    ids = str(day), os.environ["GITHUB_RUN_ID"], os.environ["GITHUB_RUN_ATTEMPT"]
    row = db.execute("""SELECT 1 FROM normal_daily_runs WHERE day=? AND run_id=?
                     AND attempt=? AND completed_at IS NULL""", ids).fetchone()
    if not row:
        return None
    if db.execute("PRAGMA table_info(operational_daily_budget)").fetchone():
        if db.execute("SELECT 1 FROM operational_daily_budget WHERE day>=? AND owner IS NOT NULL",
                      (str(day - timedelta(days=1)),)).fetchone():
            return None
    return ids


def safe_pool(pool, root):
    # Existing exclusion service only. Never copy assignments or judgments.
    from paper_scout.preliminary_pilot import exclusion_index
    index, blocked, _ = exclusion_index(root, claims=False)
    return [row for row in pool if all(index.get(a,a) not in blocked for a in row[1].identities)]


def annotate(report, day):
    # Mean debits per paid turn on 29-30 Dec. No predictions of manuscript outcomes.
    # January protection starts on Dec 31. No provider discounts or settlement assumptions.
    rate = (2.34412425+2.3468655)/95 * (2 if str(day)>="2026-12-31" else 1)
    router = (2.2738848+2.2343698)/95
    for cap, options in report["stats"].items():
        for stats in options.values():
            stats["nominal_fill"] = round(stats["n"]/int(cap),4)
            stats["exposure_if_paid_usd"] = dict(google=round(stats["n"]*rate,4),
                                                   openrouter=round(stats["n"]*router,4))
            stats["median_wait_difference_days"] = (
                stats["median_days"]-options["A"]["median_days"]
                if stats["median_days"] is not None and options["A"]["median_days"] is not None else None)


def observe(path, at, pool, selected, maximum):
    if not normal() or not maximum:
        return
    path = Path(path).resolve()
    day = at.date()
    try:
        source = getattr(pool, "ps5_ranked", None)
    except Exception:
        source = None
    with closing(sqlite3.connect(path.as_uri()+"?mode=ro", uri=True, timeout=.25)) as db:
        db.execute("BEGIN")
        ids = owner(db,day)
        if not ids:
            return
        prev = None
        if db.execute("PRAGMA table_info(queue_shadow_v1)").fetchone():
            if db.execute("SELECT 1 FROM queue_shadow_v1 WHERE day=? AND run=? AND attempt=?",ids).fetchone():
                return
            prev = db.execute("SELECT report FROM queue_shadow_v1 WHERE day<? ORDER BY observed DESC LIMIT 1",
                              (str(day),)).fetchone()
        cursor = json.loads(prev[0])["after"] if prev else 0
        row = db.execute("SELECT attempts FROM operational_daily_budget WHERE day=?", (str(day),)).fetchone()
        prior = (row[0] if row else 0) + benchmark_attempts(db,day)
        pool = safe_pool(pool,path.parent.parent)
        known = q.scores(db,day,{k for _,c,_ in pool for k in q.names(c)})
    report = q.compare(pool,selected,known,day,prior,cursor,q.token(ids),maximum*2,
                       min(45,maximum,max(0,300-prior)))
    annotate(report,day)
    encoded = json.dumps(report,allow_nan=False,separators=(",",":"))
    with closing(sqlite3.connect(path.as_uri()+"?mode=rw", uri=True, timeout=.25)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        if owner(db,day) == ids:
            db.execute(TABLE)
            inserted = db.execute("INSERT OR IGNORE INTO queue_shadow_v1 VALUES(?,?,?,?,?)",
                                  (*ids,at.isoformat(),encoded)).rowcount
        else:
            inserted = 0
    if inserted:
        try:
            from paper_scout.queue_trace import inventory
            inventory(path,at,pool,known,selected,prior,cursor,q.token(ids),maximum,report)
        except Exception:
            pass  # The independent observer never changes the original plan or reservation.
        # Tee only after the existing observation and trace have finished.
        try:
            from paper_scout.ps5_capture import capture
            capture(at, pool, selected, known, ids, prior, maximum, report, source)
        except Exception:
            pass  # The independent study owns its gaps.
