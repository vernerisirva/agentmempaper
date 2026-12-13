"""Reconcile a single lost final upload against its verified reservation.

Run only on the source job's pre-dispatch checkpoint. Never reconstruct a
scientific decision from aggregate metrics or shorten a reservation.
"""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from paper_scout.batch_population import _row_identities  # noqa: E402
from paper_scout.runtime_snapshot import STATE_PATHS  # noqa: E402

RUN = "49053480136"
DAY = "2026-12-13"
KEY = "arxiv:2611.39546"
REPORT = Path(f"reports/paper_scout/operational-metrics-{DAY}-{RUN}-1.json")


def reconcile(restore, root=Path(".")):
    if restore.get("generation") != 13:
        return
    source = restore["manifest"]["source"]
    if (source["repository"], source["run_id"], source["run_attempt"]) != (
            "vernerisirva/agentmempaper", RUN, "1"):
        raise ValueError("unexpected source for pre-dispatch checkpoint")
    metrics = json.loads(REPORT.read_bytes())
    budget = metrics["budget"]
    attempted = []
    for track, selection in metrics["selection"]["tracks"].items():
        skipped = {(r["canonical_id"], r["rank"]) for r in selection["skipped_before_model"]}
        attempted.extend((track, r["canonical_id"]) for r in selection["nominated"]
                         if (r["canonical_id"], r["rank"]) not in skipped)
    if (attempted != [("deep_research", KEY)] or budget["reservation_day_utc"] != DAY
            or budget["papers_assessed_total"] != 1 or budget["openrouter_calls"] != 1
            or budget["openrouter_spend_usd"] != 0.01692804 or metrics["cost"]["unknown_cost_calls"]
            or metrics["cost"]["unattributed_calls"] or metrics["assessment"]["promoted"] != 0):
        raise ValueError("interrupted run evidence does not reconcile")
    with closing(sqlite3.connect((root / STATE_PATHS[1]).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        aliases = _row_identities(db.execute("SELECT * FROM papers WHERE canonical_key=?", (KEY,)).fetchone())
        if db.execute("SELECT 1 FROM paper_quality_assessments WHERE canonical_id=?", (KEY,)).fetchone():
            raise ValueError("the missing receipt is already present")
    with closing(sqlite3.connect(root / STATE_PATHS[0])) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS operational_receipt_gaps (
            run_id TEXT PRIMARY KEY, day TEXT, canonical_id TEXT, aliases TEXT,
            prior_attempts INTEGER, prior_spend REAL, reported_spend REAL, reserved_spend REAL)""")
        if db.execute("SELECT 1 FROM operational_receipt_gaps WHERE run_id=?", (RUN,)).fetchone():
            return
        row = db.execute("""SELECT attempts, spent, candidates FROM operational_daily_budget
                            WHERE day=? AND owner IS NOT NULL AND started=0""", (DAY,)).fetchone()
        if (not row or row[0] != budget["prior_daily_attempts"] or round(row[1], 8) != budget["prior_daily_spend_usd"]
                or not set(aliases).issubset(json.loads(row[2]))):
            raise ValueError("expected intact reservation and prior counters")
        # The report rounds to eight decimals. Preserve the reported value
        # separately and reserve the upper half-unit of rounding uncertainty.
        cost = budget["openrouter_spend_usd"]
        bound = cost + 0.000000005
        db.execute("INSERT INTO operational_receipt_gaps VALUES (?,?,?,?,?,?,?,?)",
                   (RUN, DAY, KEY, json.dumps(aliases), row[0], row[1], cost, bound))
        db.execute("""UPDATE operational_daily_budget SET attempts=attempts+1, spent=spent+?
                      WHERE day=?""", (bound, DAY))
        print("Accounted for one interrupted attempt. Reservation and scientific history preserved.")


if __name__ == "__main__":
    reconcile(json.loads(Path(sys.argv[1]).read_bytes()))
