"""Fictional statuses and costs only. No user database or network."""
from contextlib import closing
from datetime import datetime, UTC
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import gemini_diagnostic as diag, gemini_observation as obs
from paper_scout import interest_run, interest_budget, interest_history

DAY = "2027-01-02"
START = int(datetime.fromisoformat(DAY).replace(tzinfo=UTC).timestamp() * 1_000_000)
OWNER = "f" * 32
CANARY = "DO_NOT_RETURN_ME"


class Diagnostic(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "fixture.sqlite"
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        interest_budget._tables(self.db)
        self.db.executescript(interest_run.TABLES)
        self.db.execute(interest_history.REPORTS)
        self.db.executescript("""
            CREATE TABLE operational_daily_budget(day TEXT,spent REAL);
            CREATE TABLE operational_provider_days(day TEXT,scout_router REAL);
            CREATE TABLE sealed(secret TEXT);
        """)
        for table, amount in (("operational_daily_budget", 1.1), ("operational_provider_days", .7)):
            self.db.execute(f"INSERT INTO {table} VALUES(?,?)", (DAY, amount))
        self.db.commit()

    def insert(self, key, lane=2, basis="estimated", debit=9000, day=DAY, maximum=50_000_000):
        self.db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                        (key, OWNER, day, "google", obs.MODEL, maximum, 4096, lane, DAY, debit, basis))

    def calls(self):
        # Four types of failure and one accepted response. Identical counts are
        # possible for entirely different incidents. These are not live receipts.
        report = dict(requests=5, scored=2, failed=4, stopped="interest_share_exhausted")
        self.db.execute("INSERT INTO interest_history_v1 VALUES(?,?,?)", (OWNER, DAY, json.dumps(report)))
        for j, status in enumerate(("http_503", "complete", "http_429", "finish_length", "invalid")):
            key = f"interest-v1-{OWNER}-{2 if j==1 else 1}-{j:064x}"
            usage = (dict(prompt_tokens=1, completion_tokens=1, total_tokens=2,
                          reasoning_tokens=0, cached_prompt_tokens=0) if j in (1, 3) else {})
            if usage:
                self.insert(key)
            else:
                self.insert(key, basis="reserved", debit=50_000_000)
            group = [CANARY + str(max(1, j)), CANARY]
            self.db.execute("INSERT INTO interest_calls_v1 VALUES(?,?,?,?,?,?,?,?,?)",
                            (key, OWNER, DAY, "score", json.dumps(group), status, 1, json.dumps(usage), CANARY))
            if j == 1:
                for name in group:
                    self.db.execute("INSERT INTO interest_scores_v1 VALUES(?,?,?,?,?,?)",
                                    (name, "interest-v1", "score", DAY, key, CANARY))
        self.db.commit()

    def observed(self, prefix=0):
        self.insert("science", 0)
        self.db.execute(obs.SCHEMA)
        fields = dict(prior=prefix, items=1, extra=0, requested="standard", version=CANARY, returned=obs.MODEL,
                      served=CANARY, prompt=1, completion=1, total=2, reasoning=0, cached=0,
                      reported_nano=None, response_ok=True)
        self.db.execute("INSERT INTO gemini_observations_v1 VALUES(?,?,?,?,?,?,?,?,?)",
                        (obs.ticket("science"), DAY, "science", START, START+1, 50_000_000,
                         9000, "estimated", json.dumps(fields)))
        self.db.commit()

    def read(self):
        result = diag.summarize(self.path, DAY)
        self.assertNotIn(CANARY, json.dumps(result))
        self.assertNotIn(OWNER, json.dumps(result))
        self.assertNotIn(obs.ticket("science"), json.dumps(result))
        self.assertNotIn("unavailable", result)
        return result

    def test_legacy_and_later_full_group_recovery(self):
        self.calls()
        out = self.read()
        self.assertEqual(out["coverage"]["gaps"], 5)
        self.assertFalse(out["coverage"]["table_present"])
        h = out["history"]
        self.assertTrue(h["matched_report"])
        self.assertEqual(h["summary"]["noncomplete"], 4)
        g = h["by_status"]
        self.assertEqual(g["server_503"]["attempts_with_later_same_run_full_group"], 1)
        self.assertEqual(g["server_503"]["requested_flex"], 1)
        self.assertEqual(g["rate_limit_429"]["retry_rule_permits"], 1)
        self.assertEqual(g["complete"]["retry_calls"], 1)
        self.assertEqual(g["truncated"]["counts_toward_answer_limit"], 1)
        self.assertEqual(g["invalid_envelope"]["missing_usage"], 1)
        self.assertEqual(sum(r["policy_match"] for r in g.values()), 5)
        self.assertEqual(out["exposure"]["unresolved_nano"], 150_000_000)

    def test_usage_missingness_and_shadow_limits(self):
        self.observed(7_500_000_000)
        out = self.read()
        self.assertEqual(out["coverage"]["matched"], 1)
        counts = out["lanes"]["science"]
        self.assertEqual((counts["missing_cost"], counts["served_unknown"], counts["version_other"]), (1,1,1))
        self.assertEqual((counts["flat_usage_nano"], counts["matched_debit_nano"]), (9000,9000))
        self.assertEqual(counts["cached"], 0)
        self.assertEqual(out["exposure"]["sampled_google_peak_nano"], 7_550_000_000)
        self.assertEqual([r["observed_prefix"]["science"]["admitted"] for r in out["shadow"]], [1,1,1,0,0,1])
        self.assertTrue(all(r["incremental_router_work"] is None for r in out["shadow"]))

    def test_missing_and_conflicting_calls(self):
        self.observed()
        self.insert("missing", 0)
        self.db.commit()
        self.assertEqual(self.read()["shadow"][3]["observed_prefix"]["science"]["unknown"], 1)
        self.db.execute("UPDATE gemini_observations_v1 SET debit=0")
        self.db.commit()
        out = self.read()
        self.assertEqual(out["coverage"]["conflicts"], 1)
        self.assertEqual(out["coverage"]["matched"], 0)
        self.assertFalse(out["lanes"])

    def test_exclude_holds_unsent_and_other_populations_include_carry(self):
        self.insert("interest-hold-x", basis="reserved", debit=100)
        self.insert("trial", 1)
        self.insert("prior", 0, "reserved", 50_000_000, "2027-01-01")
        self.insert("unsent", 2, "unsent", 0)
        self.db.commit()
        out = self.read()
        self.assertEqual(out["coverage"]["calls"], 0)
        self.assertEqual(out["exposure"]["google_nano"], 50_009_100)
        self.assertEqual(out["exposure"]["carry_nano"], 50_000_000)
        self.assertEqual(out["exposure"]["hold_nano"], 100)
        self.assertEqual(out["exposure"]["shared_router_nano"], 1_100_000_000)

    def test_tier_echo_and_discrepancy(self):
        self.calls()
        self.db.execute("""UPDATE interest_calls_v1 SET usage=json_set(usage,'$.service_tier','flex')
                           WHERE status='complete'""")
        self.db.commit()
        row = self.read()["history"]["by_status"]["complete"]
        self.assertEqual((row["served_flex"], row["tier_rule_applied"], row["check_bill"]), (1,1,1))

    def test_no_write_no_side_output_and_no_personal_columns(self):
        self.calls()
        before = self.path.read_bytes()
        with patch("builtins.print") as output:
            self.read()
            output.assert_not_called()
        self.assertEqual(before, self.path.read_bytes())
        with closing(sqlite3.connect(self.path)) as db:
            db.set_authorizer(diag._guard)
            for sql in ("SELECT * FROM sealed", "SELECT paper FROM interest_scores_v1",
                        "SELECT response FROM interest_calls_v1", "SELECT result FROM interest_scores_v1",
                        "SELECT title FROM interest_papers_v1", "DELETE FROM operational_provider_calls",
                        "ATTACH DATABASE ':memory:' AS other"):
                with self.assertRaises(sqlite3.DatabaseError):
                    db.execute(sql)

    def test_unknown_text_malformed_content_and_wrong_paths(self):
        self.calls()
        self.db.execute("UPDATE interest_calls_v1 SET status=? WHERE status='invalid'", (CANARY,))
        self.db.commit()
        self.assertIn("unknown", self.read()["history"]["by_status"])
        self.db.execute("UPDATE interest_calls_v1 SET usage=?", (CANARY,))
        self.db.commit()
        for source, day in ((self.path, DAY), (self.path, CANARY), (self.path.parent / CANARY, DAY)):
            self.assertEqual(diag.summarize(source, day), {"unavailable": True})
        self.assertFalse((self.path.parent / CANARY).exists())

    def test_sidecars_and_incomplete_schema(self):
        for suffix in ("-wal", "-shm", "-journal"):
            path = Path(str(self.path) + suffix)
            path.touch()
            self.assertEqual(diag.summarize(self.path, DAY), {"unavailable": True})
            path.unlink()
        self.db.execute("DROP TABLE interest_history_v1")
        self.db.commit()
        self.assertEqual(diag.summarize(self.path, DAY), {"unavailable": True})

    def test_bad_numeric_fields_fail_closed(self):
        self.calls()
        for bad in ("1e999989", 1e105, {}, ["field"], -0.5):
            self.db.execute("UPDATE interest_calls_v1 SET usage=?", (json.dumps({"cost_usd":bad}),))
            self.db.commit()
            self.assertEqual(diag.summarize(self.path, DAY), {"unavailable": True})
        self.db.execute("UPDATE interest_calls_v1 SET usage='{}'")
        self.db.execute("UPDATE operational_daily_budget SET spent=?", (CANARY,))
        self.db.commit()
        self.assertEqual(diag.summarize(self.path, DAY), {"unavailable": True})

    def test_offline_wal_copy_creates_no_files(self):
        path = self.path.parent / "offline.sqlite"
        with closing(sqlite3.connect(path)) as copy:
            self.db.backup(copy)
            copy.execute("PRAGMA journal_mode=WAL")
        before = set(path.parent.iterdir())
        self.assertNotIn("unavailable", diag.summarize(path, DAY))
        self.assertEqual(before, set(path.parent.iterdir()))

    def test_different_owners_cannot_offset_missing_receipts(self):
        self.calls()
        self.db.execute("UPDATE interest_history_v1 SET report=json_set(report,'$.requests',4)")
        self.db.execute("INSERT INTO interest_history_v1 VALUES(?,?,?)",
                        ("a"*32, DAY, json.dumps(dict(requests=1,failed=0,scored=0))))
        self.db.commit()
        h = self.read()["history"]
        self.assertFalse(h["matched_report"])
        self.assertEqual(h["summary"]["report_mismatches"], 2)

    def test_tier_floor_disagreement_is_not_savings(self):
        self.calls()
        self.db.execute("""UPDATE interest_calls_v1 SET usage=json_set(usage,'$.service_tier','flex',
                           '$.cost_usd',0.012) WHERE status='finish_length'""")
        self.db.execute("""UPDATE operational_provider_calls SET debit=6000000 WHERE reference IN
                           (SELECT reference FROM interest_calls_v1 WHERE status='finish_length')""")
        self.db.commit()
        g = self.read()["history"]["by_status"]["truncated"]
        self.assertEqual((g["policy_match"],g["below_reported_nano"]), (1,6000000))

    def test_sender_recovery_requires_same_run_valid_ledger(self):
        self.calls()
        self.db.execute("""DELETE FROM operational_provider_calls WHERE reference IN
                           (SELECT reference FROM interest_calls_v1 WHERE status='complete')""")
        self.db.commit()
        h = self.read()["history"]
        self.assertFalse(h["matched_report"])
        self.assertEqual(h["by_status"]["server_503"]["recovery_unknown"], 1)

    def test_short_dispute_blocks_alternatives_and_does_not_change_debit(self):
        self.observed()
        self.insert("dispute", 0, "disputed", 10)
        self.db.commit()
        out = self.read()
        self.assertTrue(out["exposure"]["frozen"])
        self.assertTrue(out["coverage"]["alternatives_blocked"])
        self.assertEqual(out["exposure"]["google_nano"], 9010)
        self.assertEqual(out["exposure"]["conservative_nano"], 50_009_000)

    def test_latest_date_is_not_allowed_to_supply_a_past_settlement(self):
        self.observed()
        self.db.execute("UPDATE gemini_observations_v1 SET settled_us=?", (START+86400000000,))
        self.db.commit()
        self.assertEqual(diag.summarize(self.path, DAY), {"unavailable": True})

    def test_real_interest_shape_and_bad_hold(self):
        self.calls()
        self.db.execute(obs.SCHEMA)
        rows = self.db.execute("SELECT reference,maximum,debit,basis FROM operational_provider_calls").fetchall()
        for j, (key, mx, debit, basis) in enumerate(rows):
            fields = dict(prior=0, run=obs.ticket(OWNER), hold=500_000_000, left=500_000_000-j*50_000_000,
                          last=DAY, keep=0, minimum=250_000_000, leave_bound=0, items=2, protected=5_000_000_000,
                          science_floor=4_500_000_000, recovery=500_000_000)
            self.db.execute("INSERT INTO gemini_observations_v1 VALUES(?,?,?,?,?,?,?,?,?)",
                            (obs.ticket(key), DAY, "historical", START+2*j, START+2*j+1,
                             mx, debit, basis, json.dumps(fields)))
        self.db.commit()
        out = self.read()
        self.assertEqual(out["coverage"]["matched"], 5)
        self.assertEqual(out["exposure"]["sampled_google_peak_nano"], 500_000_000)
        self.assertEqual(out["shadow"][3]["observed_prefix"]["historical"]["unknown"], 5)
        self.assertFalse(out["coverage"]["alternatives_blocked"])
        self.db.execute("UPDATE gemini_observations_v1 SET metadata=json_set(metadata,'$.left',500000000)")
        self.db.commit()
        self.assertTrue(self.read()["coverage"]["alternatives_blocked"])
        self.db.execute("UPDATE gemini_observations_v1 SET metadata=json_set(metadata,'$.protected',0)")
        self.db.commit()
        self.assertEqual(diag.summarize(self.path, DAY), {"unavailable": True})

    def test_existing_runtime_through_closed_synthetic_copy(self):
        from paper_scout import daily_budget as daily, interest, provider_budget as pb
        path = self.path.parent / "runtime.sqlite"
        now = datetime.fromisoformat(DAY).replace(tzinfo=UTC, hour=8)
        self.enterContext(patch.object(daily, "utc_day", lambda: now.date()))
        self.enterContext(patch.object(interest_budget, "now", lambda: now))
        self.enterContext(patch.object(obs.time, "time_ns", lambda: int(now.timestamp()) * 10**9))
        self.enterContext(patch.object(obs, "ENABLED", True))
        owner = daily.reserve_day(path, now.date(), needs_router=False)
        daily.start_day(path, now.date(), owner)
        pb.ProviderLedger(path, now.date(), owner)
        interest_run.prepare(path)
        dispatched = []
        def transport(wire):
            dispatched.append(json.loads(wire).get("service_tier"))
            if len(dispatched) == 1:
                raise TimeoutError(CANARY)
            return json.dumps(dict(model=obs.MODEL, modelVersion=obs.MODEL + "-002",
                                   usage=dict(prompt_tokens=20,completion_tokens=10,total_tokens=30,
                                              completion_tokens_details=dict(reasoning_tokens=2)),
                                   choices=[dict(message=dict(content=CANARY),finish_reason="stop")]))
        run = interest_budget.open_run(path)
        client = interest_run.Client(path, run, transport, 0, tier=interest_budget.FLEX)
        client.score_lane = "historical"
        ref, _ = client.call("score", interest.payload("score", CANARY), [CANARY])
        client.ledger.close()
        with closing(sqlite3.connect(path)) as db, db:
            db.execute(interest_history.REPORTS)
            db.execute("INSERT INTO interest_history_v1 VALUES(?,?,?)",
                       (run, DAY, json.dumps(dict(requests=2, failed=1, scored=1))))
            db.execute("INSERT INTO interest_scores_v1 VALUES(?,?,?,?,?,?)",
                       (CANARY, "interest-v1", "score", DAY, ref, CANARY))
        result = diag.summarize(path, DAY)
        self.assertEqual(dispatched, ["flex", None])
        self.assertTrue(result["history"]["matched_report"])
        self.assertEqual(result["coverage"]["matched"], 2)
        self.assertEqual(result["lanes"]["historical"]["version_gemini-3.8-flash-002"], 1)
        self.assertEqual(result["history"]["by_status"]["transport"]["attempts_with_later_same_run_full_group"], 1)
        self.assertEqual(result["exposure"]["unresolved_nano"], result["ledger"]["unresolved_maximum_nano"])
        for secret in (CANARY, run, owner, ref):
            self.assertNotIn(secret, json.dumps(result))
