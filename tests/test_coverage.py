from datetime import date, timedelta
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from paper_scout.coverage import calendar, daily, estimate, measure, observed_days, publish
from paper_scout.feed import feed_entries, navigation
from paper_scout.history import SCHEMA


TODAY = date(2026, 12, 15)


def flow(day, after, attempts=4, completed=3, run="a"):
    return {"run_id":day+run, "attempt":1, "as_of_utc":day+"T13:00:00Z", "backlog_after":after,
            "new_assessment_eligible":1, "attempted_assessments":attempts, "completed_assessments":completed}


class CoverageTests(unittest.TestCase):
    def test_movements_require_complete_observations(self):
        day = TODAY.isoformat()
        observed = dict(flow(day, 7), queue_arrivals=3, queue_departures=2)
        row = daily([observed], {day: 4})[0]
        self.assertEqual((row["arrivals"], row["queue_arrivals"], row["departures"]), (1, 3, 2))
        mixed = daily([observed, flow(day, 8, run="b")], {day: 8})[0]
        self.assertIsNone(mixed["queue_arrivals"])
        self.assertIsNone(mixed["departures"])

    def test_scans_overlap_and_counts_are_never_extrapolated(self):
        day = "2026-02-10"
        result = dict(route=day, retrieved_unique=100, available=100, screened=100, raw=100,
                      relevant_unique=20, incomplete=False)
        row = dict(flow(day,71), arxiv_days=[result])
        second = dict(flow("2026-02-11",78), arxiv_days=[
            dict(result, relevant_unique=21), dict(result,route="2026-02-11",available=112),
            {"route":"2026-02-09","error":"timeout"}])
        months = calendar(observed_days([row,second]),TODAY)
        self.assertEqual(len(months),12)
        self.assertEqual(sum(len(m["days"]) for m in months),365)
        feb = months[1]
        self.assertEqual((feb["scanned"],feb["incomplete"],feb["unscanned"]),(1,2,25))
        self.assertEqual((feb["retrieved"],feb["eligible"],feb["added"]),(100,21,None))
        self.assertEqual(months[-1]["future"],16)
        self.assertIsNone(months[0]["retrieved"])

    def test_failed_refresh_does_not_erase_a_mature_verified_day(self):
        day = "2026-12-15"
        result = dict(route=day, retrieved_unique=100, available=100, screened=100, raw=100,
                      relevant_unique=20, incomplete=False)
        good = dict(flow("2026-12-22",71), arxiv_days=[result])
        bad = dict(flow("2026-12-23",71), arxiv_days=[dict(result, error="timeout", incomplete=True)])
        self.assertEqual(observed_days([good,bad])[day]["retrieved"],100)
        fresh = dict(flow(day,71), arxiv_days=[result])
        self.assertFalse(observed_days([fresh,bad])[day]["complete"])

    def test_known_zero_is_distinct_from_unknown_and_private_values_are_excluded(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"state.db"
            with sqlite3.connect(path) as db:
                db.executescript(SCHEMA)
                db.execute("INSERT INTO arxiv_scan_days VALUES('2026-02-10','2026-12-15',2,1,100,100,25,4,NULL)")
                db.execute("INSERT INTO arxiv_scan_days VALUES('2026-01-31','2026-12-15',1,1,0,0,0,0,NULL)")
                db.execute("INSERT INTO arxiv_revision_runs VALUES('2026-12-15',NULL,NULL,NULL,NULL,NULL,'PRIVATE')")
                db.execute("CREATE TABLE operational_daily_budget(day,attempts,owner)")
                db.execute("INSERT INTO operational_daily_budget VALUES('2026-12-15',5,'PRIVATE')")
            data = measure([],path,TODAY,[flow("2026-12-15",0)],False)
            self.assertIsNone(data["queued"])
            self.assertEqual(data["months"][0]["retrieved"],0)
            self.assertEqual(data["months"][1]["known"],21)
            self.assertEqual(data["daily"][0]["attempts"],4)
            self.assertEqual(data["daily"][0]["budget_debits"],5)
            self.assertFalse(data["daily"][0]["reconciled"])
            publish(Path(temp),[],path,TODAY,navigation(""),False)
            for name in ("data/coverage.json","coverage.html"):
                self.assertNotIn("PRIVATE",(Path(temp)/name).read_text())

    def test_latest_observations_capture_expiry_and_gaps_are_unknown(self):
        a,b,c = flow("2026-12-12",80), flow("2026-12-13",101), flow("2026-12-13",95,run="b")
        rows = daily([a,b,b,c,flow("2026-12-15",120)],{})
        self.assertEqual((rows[1]["growth"], rows[1]["attempts"], rows[1]["completed"]), (15,8,6))
        self.assertIsNone(rows[-1]["growth"])

    def test_incomplete_recovery_attempts_and_partial_revision_progress_are_visible(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"state.db"
            with sqlite3.connect(path) as db:
                db.executescript(SCHEMA)
                db.executemany("INSERT INTO arxiv_scan_days VALUES(?,'2026-12-15',?,0,NULL,10,NULL,NULL,'PRIVATE')",
                               [("2026-10-15", 1), ("2026-10-16", 3)])
                db.execute("INSERT INTO arxiv_scan_days VALUES('2026-10-17','2026-12-15',4,1,7,7,1,1,NULL)")
                db.execute("INSERT INTO arxiv_revision_runs VALUES('2026-12-15',12,6,4,2,0,'PRIVATE')")
            publish(Path(temp), [], path, TODAY, navigation(""), False)
            page = (Path(temp)/"coverage.html").read_text()
            raw = (Path(temp)/"data/coverage.json").read_text()
            self.assertNotIn("PRIVATE", raw+page)
            october = json.loads(raw)["months"][9]
            self.assertEqual((october["retrieved"], october["eligible"], october["added"]), (7,1,1))
            self.assertEqual(october["days"][15]["attempts"], 3)
            self.assertIn("Submission dates awaiting retry (2) · Repeated failures (1)", page)
            self.assertLess(page.index("2026-10-16 · 3 attempts"), page.index("2026-10-15 · 1 attempt"))
            self.assertIn("Partial sweep. 12 older updates checked, 4 papers added and 2 records refreshed.", page)
            with sqlite3.connect(path) as db:
                db.execute("UPDATE arxiv_scan_days SET complete=1, eligible=1, added=0 WHERE complete=0")
            publish(Path(temp), [], path, TODAY, navigation(""), False)
            self.assertNotIn("awaiting retry", (Path(temp)/"coverage.html").read_text())

    def test_clearance_requires_sustained_scientific_progress(self):
        days = [flow((TODAY-timedelta(days=i)).isoformat(),100+i*2) for i in range(15,0,-1)]
        ledger = {d["as_of_utc"][:10]:4 for d in days}
        rows = daily(days,ledger)
        self.assertEqual(estimate(rows,TODAY,100)[0],50)
        self.assertIsNone(estimate(daily(days,{}),TODAY,100)[0])
        missing = [dict(d,attempted_assessments=None) for d in days]
        self.assertIsNone(estimate(daily(missing,{}),TODAY,100)[0])
        self.assertIsNone(estimate(daily(missing,ledger),TODAY,100)[0])
        self.assertIsNone(estimate(rows[2:],TODAY,100)[0])
        self.assertIsNone(estimate([dict(r,completed=0) for r in rows],TODAY,100)[0])
        self.assertIsNone(estimate([dict(r,growth=1) for r in rows],TODAY,100)[0])
        self.assertIsNone(estimate([*rows[:-1],dict(rows[-1],growth=20)],TODAY,100)[0])

    def test_incomplete_legacy_observations_do_not_imply_zero(self):
        self.assertEqual(observed_days([{"arxiv_days":None},{"arxiv_days":[None]}]),{})
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"state.db"
            with sqlite3.connect(path) as db:
                db.execute("CREATE TABLE operational_daily_budget(day,spent)")
            data = measure([],path,TODAY,[flow("2026-12-15",0)],False)
            self.assertIsNone(data["held"])
            self.assertIsNone(data["daily"][0]["budget_debits"])
            self.assertFalse(data["daily"][0]["reconciled"])

    def test_deduplicated_queue_uses_priority_alias_and_excludes_holds(self):
        paper = dict(canonical_id="arxiv:2611.12345", title="Example", authors=[], sources=["arxiv"],
                     relevance_decision="relevant", library_admission="review", relevance_score=88,
                     detail_page="papers/result.html", scholarly_quality={"status":"not_assessed"})
        group = [("agent_memory",paper),("engram",paper)]
        states = {(t,paper["canonical_id"]):{"queued":True,"queue":q}
                  for t,q in (("agent_memory","backlog"),("engram","trending"))}
        entries = feed_entries([group],{},states) + [{"status_key":"held"},{"status_key":"screened"}]
        data = measure(entries,Path("nonexistent"),TODAY,[],True)
        self.assertEqual((data["queued"],data["recent"],data["historical"]),(1,1,0))
        self.assertEqual((data["completed"],data["promoted"],data["held"]),(1,1,1))
