import sqlite3
import unittest

from paper_scout.review_capacity import measure, render, STUDY_DAY, USD


class ReviewCapacityTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
          CREATE TABLE operational_provider_calls(reference,provider,day,ended,debit,maximum,basis,benchmark);
          CREATE TABLE discovery_notes_v1(reference);
          CREATE TABLE preliminary_study_jobs(reference,route,status);
        """)
        self.tables = {"discovery_notes_v1", "preliminary_study_jobs"}

    def call(self, ref, charge=USD//20, benchmark=1):
        self.db.execute("INSERT INTO operational_provider_calls VALUES (?,?,?,?,?,?,?,?)",
                        (ref, "google", str(STUDY_DAY), str(STUDY_DAY), charge, USD,
                         "pending" if charge is None else "estimated", benchmark))

    def result(self, disputed=()):
        return measure(self.db, self.tables, STUDY_DAY, disputed)

    def test_pilot_and_other_experiments_sum_with_holds_across_schema_upgrade(self):
        self.call("paid")
        self.call("held", None)
        self.call("pilot")
        self.call("science", benchmark=0)
        self.db.execute("INSERT INTO discovery_notes_v1 VALUES('pilot')")
        self.assertEqual(self.result()["direct"]["experimental"]["google"], dict(calls=3, usd=1.1))
        self.db.execute("ALTER TABLE discovery_notes_v1 ADD COLUMN origin DEFAULT 'pilot'")
        self.assertEqual(1.1, self.result()["direct"]["experimental"]["google"]["usd"])
        self.db.execute("UPDATE discovery_notes_v1 SET origin='preliminary'")
        self.assertEqual(1, self.result()["direct"]["preliminary"]["google"]["calls"])
        self.assertIsNone(self.result({"google"})["direct"]["science"]["google"]["usd"])

    def test_reconciled_study_includes_invalid_output_cost_and_never_credits_science(self):
        for i in range(76):
            self.call(i)
            self.db.execute("INSERT INTO preliminary_study_jobs VALUES (?,'gemini-standard-low',?)",
                            (i, "complete" if i else "invalid"))
        data = self.result()
        self.assertNotIn("science", data["direct"])
        row = data["study"]["gemini-standard-low"]
        self.assertAlmostEqual(row["unit"], 3.8/75)
        self.assertEqual((69, 34), (row["december"], row["january"]))
        self.assertIn("75 of 76 valid", render(data))
        self.assertFalse(self.result({"google"})["study"])
        self.db.execute("UPDATE operational_provider_calls SET debit=NULL WHERE reference=2")
        self.assertFalse(self.result()["study"])
