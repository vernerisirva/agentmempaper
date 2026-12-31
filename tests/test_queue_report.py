import json
import sqlite3
import unittest
from datetime import date, timedelta
from dataclasses import replace
from paper_scout.queue_report import CAPS, Checkpoint, Execution, Settlement, report_day, window

DAY = "2026-12-31"
RUN = "99123456789"


def ts(n):
    return DAY + "T06:%02d:00Z" % n


CUT = Checkpoint(999, "2027-01-01T04:00:00Z", True, DAY)
RUN_DATA = Execution(DAY, RUN, "1", "clock", "science", ts(4), ts(20), 58, 11, 47, 43, 20, True)
HOLD = Settlement(DAY, RUN, "1", 999, ts(3), 47, 0, True, True)


def plan():
    def row(n):
        return dict(
            n=n,
            urgent=1,
            second=1,
            unknown=2,
            historical=10,
            history85=3,
            retry=2,
            topics=4,
            median_days=2,
            oldest_days=7,
            high=[11, 8, 7, 3],
        )

    x = dict(
        kind="nomination_proxy",
        original_fallback=False,
        capacity=45,
        before=0,
        after=43,
        eligible=row(100),
        refs={k: ["%064x" % j for j in range(100)] for k in "ABDJ"},
        stats={},
    )
    for n in CAPS:
        x["stats"][str(n)] = {
            k: dict(
                row(n),
                overlap={p: n for p in "ABDJ"},
                exposure_if_paid_usd={
                    "google": round(n * ((2.34412425 + 2.3468655) / 95 * 2), 4),
                    "openrouter": round(n * ((2.2738848 + 2.2343698) / 95), 4),
                },
            )
            for k in "ABDJ"
        }
    return x


class Audit(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
          CREATE TABLE normal_daily_runs(day,run_id,attempt,trigger,claimed_at,completed_at,takeovers);
          CREATE TABLE queue_shadow_v1(day,run,attempt,observed,report);
          CREATE TABLE operational_daily_budget(day,attempts,owner,started,candidates);
        """)
        self.db.execute(
            "INSERT INTO normal_daily_runs VALUES(?,?,?,?,?,?,?)",
            (DAY, RUN, "1", "clock", ts(1), ts(21), 0),
        )
        self.db.execute(
            "INSERT INTO queue_shadow_v1 VALUES(?,?,?,?,?)", (DAY, RUN, "1", ts(2), json.dumps(plan()))
        )
        self.db.execute("INSERT INTO operational_daily_budget VALUES(?,?,NULL,0,NULL)", (DAY, 47))

    def result(self, cut=CUT, runs=(RUN_DATA,), settled=(HOLD,)):
        self.db.commit()
        self.db.execute("PRAGMA query_only=ON")
        self.db.execute("BEGIN")
        before = self.db.total_changes
        r = report_day(self.db, DAY, cut, runs, settled)
        self.assertEqual(self.db.total_changes, before)
        self.db.rollback()
        self.db.execute("PRAGMA query_only=OFF")
        return r

    def test_valid(self):
        r = self.result()
        self.assertTrue(r["valid"], r["status"])
        self.assertEqual(len(r["nomination_proxy"]["prefixes"]), 7)
        self.assertEqual(r["observed"]["completed"], 43)
        self.assertEqual(r["nomination_proxy"]["frame"]["high"], [11, 8, 7, 3])
        self.assertNotIn(RUN, json.dumps(r))

    def test_private_fields_never_copied(self):
        v = plan()
        v["raw"] = "NEVER"
        v["eligible"]["title"] = "NEVER"
        v["stats"]["40"]["A"]["extra"] = "NEVER"
        self.db.execute("UPDATE queue_shadow_v1 SET report=?", (json.dumps(v),))
        out = json.dumps(self.result())
        for s in ("NEVER", RUN, "refs", "00000000000000000", "before", "after"):
            self.assertNotIn(s, out)

    def test_plan_failures(self):
        examples = [
            ("DELETE FROM queue_shadow_v1", "missing_row"),
            ("DROP TABLE queue_shadow_v1", "absent_table"),
            ("INSERT INTO queue_shadow_v1 SELECT * FROM queue_shadow_v1", "duplicate"),
            ("UPDATE queue_shadow_v1 SET attempt='2'", "owner_mismatch"),
            ("UPDATE queue_shadow_v1 SET run='1'", "owner_mismatch"),
            ("UPDATE queue_shadow_v1 SET observed='2027-01-01T06:10:00Z'", "malformed"),
        ]
        for sql, label in examples:
            with self.subTest(case=label):
                self.setUp()
                self.db.execute(sql)
                r = self.result()
                self.assertEqual(r["collection"], label)
                self.assertFalse(r["valid"])

    def test_owner_failures(self):
        for sql in (
            "DELETE FROM normal_daily_runs",
            "DROP TABLE normal_daily_runs",
            "UPDATE normal_daily_runs SET takeovers=1",
            "UPDATE normal_daily_runs SET attempt='2'",
            "UPDATE normal_daily_runs SET trigger='manual'",
            "UPDATE normal_daily_runs SET completed_at=NULL",
            "INSERT INTO normal_daily_runs SELECT * FROM normal_daily_runs",
        ):
            with self.subTest(sql=sql):
                self.setUp()
                self.db.execute(sql)
                self.assertFalse(self.result()["valid"])

    def test_bad_json(self):
        for text in ('{"x":1,"x":2}', "NaN", "x" * 140000, "[" * 1100, "null", '{"kind":"OTHER"}'):
            self.db.execute("UPDATE queue_shadow_v1 SET report=?", (text,))
            self.assertEqual(self.result()["collection"], "malformed")

    def test_malformed_stats(self):
        mutations = [
            lambda x: x["stats"].pop("100"),
            lambda x: x["stats"]["30"].pop("J"),
            lambda x: x["eligible"].update(high=[7, 8, 4, 0]),
            lambda x: x["eligible"].update(high=[99, 0, 0, 0]),
            lambda x: x["eligible"].update(unknown=True),
            lambda x: x.update(after=51),
            lambda x: x["refs"]["D"].__setitem__(1, x["refs"]["D"][0]),
            lambda x: x["stats"]["30"]["D"]["overlap"].update(A=29),
            lambda x: x["stats"]["60"]["J"].update(topics=1),
            lambda x: x["stats"]["75"]["B"].update(median_days=float("inf")),
            lambda x: x["stats"]["100"]["B"].update(history85=11),
            lambda x: x["stats"]["55"]["A"]["exposure_if_paid_usd"].update(google=0),
        ]
        for change in mutations:
            v = plan()
            change(v)
            self.db.execute("UPDATE queue_shadow_v1 SET report=?", (json.dumps(v),))
            self.assertEqual(self.result()["collection"], "malformed")

    def test_execution(self):
        for field in (
            dict(paid=0),
            dict(purpose="recovery"),
            dict(trigger="schedule"),
            dict(run="1"),
            dict(attempt="2"),
            dict(start=ts(1)),
            dict(end=ts(22)),
            dict(completed=48),
            dict(skipped=10),
            dict(succeeded=False),
            dict(day="2027-01-01"),
        ):
            self.assertFalse(self.result(runs=(replace(RUN_DATA, **field),))["valid"])
        for values in ((), (RUN_DATA, RUN_DATA)):
            self.assertFalse(self.result(runs=values)["valid"])

    def test_binding_and_settlement(self):
        for kw in (
            dict(ordinary_link_verified=False),
            dict(receipts_balanced=False),
            dict(generation=998),
            dict(run="11"),
            dict(attempt="2"),
            dict(reserved=ts(1)),
            dict(run_attempts=46),
            dict(other_daily_attempts=1),
        ):
            self.assertFalse(self.result(settled=(replace(HOLD, **kw),))["valid"])
        for batch in ((), (HOLD, HOLD)):
            self.assertFalse(self.result(settled=batch)["valid"])
        self.db.execute("UPDATE operational_daily_budget SET attempts=52")
        self.assertTrue(self.result(settled=(replace(HOLD, other_daily_attempts=5),))["valid"])
        self.db.execute("UPDATE operational_daily_budget SET owner='NEVER',started=1,attempts=47")
        self.assertEqual(self.result()["settlement"], "held")

    def test_cutoff(self):
        for c in (
            None,
            replace(CUT, verified=False),
            replace(CUT, closed_through=None),
            replace(CUT, captured=ts(10)),
            replace(CUT, closed_through="2027-01-01"),
            replace(CUT, captured="2026-12-30T00:00:00Z", closed_through=None),
        ):
            self.assertFalse(self.result(cut=c)["valid"])
        self.assertFalse(report_day(self.db, DAY, CUT, [RUN_DATA], [HOLD])["valid"])

    def test_invalid_frame(self):
        for change in (
            lambda x: x["refs"].update(J=[]),
            lambda x: x.update(capacity=0, after=0),
            lambda x: x.update(after=39),
            lambda x: x["stats"]["40"]["A"].update(high=[10, 8, 7, 3]),
            lambda x: x["stats"]["30"]["D"].update(high=[11, 7, 7, 3]),
            lambda x: x["eligible"].update(high=[15, 15, 12, 10]),
        ):
            v = plan()
            change(v)
            self.db.execute("UPDATE queue_shadow_v1 SET report=?", (json.dumps(v),))
            self.assertFalse(self.result()["valid"])

    def test_mixed_and_invalid_days(self):
        first = date.fromisoformat(DAY)
        second = first + timedelta(days=1)
        good = self.result()
        invalid = self.result(runs=(replace(RUN_DATA, start="bad"),))
        self.assertEqual(invalid["day"], DAY)
        self.assertEqual(window(first, second, [invalid, dict(good, day=str(second))])["days"], 1)
        self.assertIsNone(
            window(first, second, [good, dict(good, day=str(second), generation=112)])["days"]
        )

    def test_window(self):
        start = date(2027, 1, 4)
        end = start + timedelta(days=27)
        good = self.result()
        days = [dict(good, day=str(start + timedelta(days=j))) for j in range(28)]
        self.assertEqual(
            window(start, end, days),
            dict(days=28, full_weeks=4, gaps={}, rotation_unverified=28, mixed_generations=False),
        )
        self.assertEqual(
            window(start, end, days[:-1] + [days[0]]),
            dict(
                days=26,
                full_weeks=2,
                gaps=dict(duplicate=1, unavailable=1),
                rotation_unverified=26,
                mixed_generations=False,
            ),
        )


if __name__ == "__main__":
    unittest.main()
