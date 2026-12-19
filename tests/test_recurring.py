"""Synthetic, isolated planning tests. No provider, real split or private state."""
from contextlib import closing
from dataclasses import replace
from datetime import date, timedelta
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import call, patch

from paper_scout import daily_budget, preliminary, preliminary_pilot, provider_budget, recurring
from paper_scout.provider_budget import USD
from paper_scout.runtime_snapshot import STATE_PATHS
from test_promotion_gate import fixture


DAY = date(2026, 12, 21)
FIRST = "2612.11111"
SECOND = "2612.11112"


class RecurringTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.radar = self.root / "docs/data/radar.json"
        self.radar.parent.mkdir(parents=True)
        self.rows = []
        self.paths = [self.root / p for p in STATE_PATHS]
        self.main = self.paths[0]
        self.enterContext(patch.dict(os.environ, {recurring.FLAG: preliminary.VERSION}))
        self.enterContext(patch.object(recurring, "APPROVED_ROUTE",
                                       (preliminary.VERSION, preliminary.PRIMARY_MODEL, "low")))
        self.day = self.enterContext(patch.object(daily_budget, "utc_day", return_value=DAY))
        self.blocked = set()
        self.enterContext(patch.object(preliminary_pilot, "protected", side_effect=self.blocked.copy))
        self.sleep = self.enterContext(patch.object(recurring.time, "sleep"))
        template, document, _, _ = fixture()
        self.enterContext(patch.object(preliminary, "fetch_and_extract_pdf",
            side_effect=lambda url, *a, **k: replace(document, source_url=url)))
        acquire = preliminary.acquire
        self.fetch = self.enterContext(patch.object(preliminary, "acquire", side_effect=lambda paper, version:
            acquire(replace(template, arxiv_id=paper.arxiv_id), version)))
        for path in self.paths:
            path.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as db:
                db.executescript("""CREATE TABLE papers(canonical_key TEXT PRIMARY KEY,title,doi,arxiv_id,
                    openalex_id,semantic_scholar_id,url,authors_json,abstract,raw_json,research_topics,
                    published_date,updated_date,original_publication,relevance_decision DEFAULT 'relevant');
                    CREATE TABLE paper_quality_assessments(canonical_id);
                    CREATE TABLE operational_receipt_gaps(aliases);
                    CREATE TABLE quality_suppressions(canonical_key,active);""")
        owner = daily_budget.reserve_day(self.main, DAY)
        daily_budget.start_day(self.main, DAY, owner)
        provider_budget.ProviderLedger(self.main, DAY, owner)
        self.charge("science", USD, benchmark=0)
        daily_budget.settle_day(self.main, DAY, owner, 0, 1.5, DAY, attempts=60)
        self.paper(FIRST)

    def sql(self, stmt, params=(), *, track=0):
        with closing(sqlite3.connect(self.paths[track])) as db, db:
            db.execute(stmt, params)

    def charge(self, reference, amount, *, benchmark=1, provider="google", basis="estimated"):
        self.sql("""INSERT INTO operational_provider_calls VALUES(
            ?, 'fixture', ?, ?, ?, ?, 4096, ?, ?, ?, ?)""",
            (reference, str(DAY), provider, preliminary.PRIMARY_MODEL, amount, benchmark, str(DAY), amount, basis))

    def paper(self, aid, *, track=0, published=DAY, tier=1, seen=DAY, revision="v1", key=None):
        title = "Synthetic memory experiment " + aid
        self.sql("""INSERT INTO papers(canonical_key,title,arxiv_id,authors_json,abstract,raw_json,
                    research_topics,published_date,updated_date) VALUES(?,?,?,'[]','Test',?,?,?,?)""",
                    (key or "arxiv:" + aid, title, aid,
                     json.dumps({"entry_id": "https://arxiv.org/abs/" + aid + revision}),
                     '["Agentic memory"]', str(published), str(published)), track=track)
        prefix = ("", "deep-research/", "engram/", "computer-vision/")[track]
        self.rows.append(dict(detail=prefix+"papers/"+aid+".html", status="queued", title=title,
                              manuscript="https://arxiv.org/pdf/"+aid, seen=str(seen),
                              published=str(published), tier=tier, priority=1))

    def plan(self, limit=8, *, snapshot=DAY, **options):
        self.radar.write_text(json.dumps(dict(as_of=str(snapshot), snapshot_utc=str(snapshot)+"T08:00:00Z",
                                              papers=self.rows)))
        return recurring.prepare_recurring(self.root, DAY, limit, **options)

    def test_flag_disabled_stale_or_invalid(self):
        with patch.object(recurring, "APPROVED_ROUTE", None):
            self.assertEqual(self.plan(), [])
        with patch.dict(os.environ, {recurring.FLAG: ""}):
            self.assertEqual(self.plan(), [])
        self.assertEqual(self.plan(0), [])
        for limit in [-1, True, 25, "8"]:
            with self.assertRaises(ValueError):
                self.plan(limit)
        self.assertEqual(self.plan(snapshot=DAY-timedelta(days=1)), [])
        self.day.return_value = DAY+timedelta(days=1)
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()

    def test_manual_pilot_before_daily_science_needs_known_clear_ledger(self):
        self.sql("DELETE FROM operational_daily_budget")
        self.sql("DELETE FROM operational_provider_days")
        self.assertEqual(preliminary_pilot.prepare(self.root, [FIRST]), [])
        self.sql("DELETE FROM operational_provider_calls")
        self.assertEqual(self.plan(), [])
        self.assertEqual(len(preliminary_pilot.prepare(self.root, [FIRST, FIRST])), 1)
        with patch.dict(os.environ, PAPER_SCOUT_RECOVERY_GOOGLE_USD="4"):
            self.assertEqual(preliminary_pilot.prepare(self.root, [FIRST]), [])

    def test_manual_limit_and_study_protection_without_radar(self):
        self.paper(SECOND)
        self.paper("2612.11113")
        self.paper("2612.11114")
        self.sql("CREATE TABLE preliminary_study_jobs(canonical,revision,status)")
        self.sql("INSERT INTO preliminary_study_jobs VALUES('arxiv:2612.11111','2612.11111v1','complete')")
        ids = [FIRST, SECOND, "2612.11113", "2612.11114"]
        planned = preliminary_pilot.prepare(self.root, ids)
        self.assertEqual([s["revision"] for s in planned], [SECOND+"v1", "2612.11113v1"])
        with patch.dict(os.environ, PAPER_SCOUT_PILOT_LIMIT="3"):
            self.assertEqual(len(preliminary_pilot.prepare(self.root, ids)), 3)

    def test_main_track_v1_unique_verified_stageable_read_only(self):
        self.paper(FIRST, track=1)
        self.paper(SECOND, track=2)
        self.paper("2612.11113", revision="v2")
        self.rows.append(self.rows[0])
        before = self.main.read_bytes()
        sources = self.plan()
        self.assertEqual(before, self.main.read_bytes())
        self.assertEqual([s["revision"] for s in sources], [FIRST+"v1"])
        self.assertEqual(self.fetch.call_count, 1)
        self.sleep.assert_called_once_with(3.2)
        preliminary_pilot.stage(self.main, sources)
        self.assertEqual(daily_budget.attempts_used(self.main, DAY), 61)

    def test_live_queue_and_current_metadata_required(self):
        original = self.rows[0]
        for item in (dict(status="details"), dict(status="held"), dict(review={}), dict(title="changed"),
                     dict(manuscript="https://example.test/2612.11111"),
                     dict(published="2026-02-01"), dict(detail="engram/papers/test.html")):
            self.rows = [original | item]
            self.assertEqual(self.plan(), [])
        self.rows = [original]
        self.sql("UPDATE papers SET relevance_decision='irrelevant'")
        self.assertEqual(self.plan(), [])
        self.sql("UPDATE papers SET relevance_decision='relevant',research_topics='[]'")
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()

    def test_registered_unstaged_case_never_opened(self):
        self.sql("CREATE TABLE preliminary_study_inputs(manifest)")
        self.sql("""INSERT INTO preliminary_study_inputs VALUES('{"cases":[{"canonical_id":"arxiv:2612.11111"}]}')""")
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()

    def test_protected_alias_suppressed_receipt_gap_prior_and_study_never_opened(self):
        self.paper(FIRST, track=1, key="doi:10.0000/linked")
        self.blocked.add("doi:10.0000/linked")
        for n in range(2, 6):
            self.paper("2612.1111"+str(n))
        self.sql("INSERT INTO quality_suppressions VALUES('arxiv:2612.11112',1)", track=3)
        self.sql("""INSERT INTO operational_receipt_gaps VALUES('["arxiv:2612.11113"]')""", track=1)
        self.sql("INSERT INTO paper_quality_assessments VALUES('arxiv:2612.11114')", track=2)
        self.sql("CREATE TABLE preliminary_study_jobs(canonical,revision,status)")
        self.sql("INSERT INTO preliminary_study_jobs VALUES('doi:10.0000/study','2612.11115v1','uncertain')")
        with patch.object(recurring, "candidate") as metadata:
            self.assertEqual(self.plan(), [])
            metadata.assert_not_called()
        self.fetch.assert_not_called()

    def test_revision_on_other_track_vetoes_primary(self):
        self.paper(FIRST, track=2, key="doi:10.0000/linked")
        self.sql("UPDATE papers SET updated_date='2026-12-22'", track=2)
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()

    def test_same_day_revision_or_version_observation_vetoes_v1(self):
        self.paper(FIRST, track=1, revision="v2")
        self.assertEqual(self.plan(), [])
        self.sql("DELETE FROM papers", track=1)
        self.sql("CREATE TABLE arxiv_versions(canonical_key,revision)", track=2)
        self.sql("INSERT INTO arxiv_versions VALUES('arxiv:2612.11111',2)", track=2)
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()

    def test_old_alias_publication_never_uses_fresh_lane(self):
        self.paper(FIRST, track=1)
        self.sql("UPDATE papers SET original_publication='2026-02-01'", track=1)
        self.plan()
        queued, = recurring._queue(self.root, DAY)
        self.assertEqual(queued["published"], "2026-02-01")
        self.assertEqual(queued["seen"], str(DAY))

    def test_tier_ordering_uses_publication_and_discovery_separately(self):
        self.rows[0]["tier"] = 3
        self.paper(SECOND)
        for n in range(9):
            self.paper("2602.1000"+str(n), published=date(2026,2,1), seen=DAY-timedelta(days=n))
        for n in range(9):
            self.paper("2612.2000"+str(n))
        revisions = [s["revision"] for s in self.plan(10)]
        self.assertEqual(len(revisions), 10)
        self.assertIn(SECOND+"v1", revisions)
        self.assertNotIn(FIRST+"v1", revisions)
        self.assertEqual([s for s in revisions if s.startswith("2602")], ["2602.10008v1"])

    def test_ordinary_and_experiment_slot_accounting_and_floor(self):
        self.paper(SECOND)
        self.charge("experiment", 100)
        self.sql("UPDATE operational_daily_budget SET attempts=290")
        self.assertEqual(len(self.plan()), 1)
        self.assertEqual(self.plan(science_slots=291), [])
        self.assertEqual(self.plan(recovery_slots=9), [])
        self.sql("UPDATE operational_daily_budget SET attempts=299")
        self.assertEqual(self.plan(recovery_slots=0), [])

    def test_previous_paid_note_occupies_slot_and_blocks_duplicate(self):
        self.paper(SECOND)
        self.charge("note", 100)
        self.sql(preliminary_pilot.TABLE)
        self.sql("""INSERT INTO discovery_notes_v1(reference,canonical,revision,source,status)
                  VALUES ('note','arxiv:2612.11111','2612.11111v1','{}','invalid')""")
        self.assertEqual(self.plan(1), [])
        self.assertEqual([s["revision"] for s in self.plan(2)], [SECOND+"v1"])

    def test_only_confirmed_unsent_can_reenter(self):
        self.sql(preliminary_pilot.TABLE)
        self.sql("""INSERT INTO discovery_notes_v1(reference,canonical,revision,source,status)
                  VALUES ('note','arxiv:2612.11111','2612.11111v1','{}','unsent')""")
        self.assertEqual(self.plan(1), [])
        self.charge("note", 0, benchmark=0, basis="unsent")
        self.assertEqual([s["revision"] for s in self.plan(1)], [FIRST+"v1"])

    def test_incomplete_or_wrong_acquisition_cannot_be_staged(self):
        source, = self.plan(1)
        self.fetch.side_effect = None
        self.fetch.return_value = dict(source, coverage={**source["coverage"], "extraction_complete": False})
        self.assertEqual(self.plan(1), [])
        self.fetch.return_value = dict(source, revision=SECOND+"v1")
        self.assertEqual(self.plan(1), [])

    def test_initial_limit_and_bounded_expansion(self):
        for n in range(24):
            self.paper(f"2612.{20000+n}")
        self.assertEqual(len(self.plan()), 8)
        self.assertEqual(len(self.plan(24)), 24)

    def test_cost_reserves_apply_to_cumulative_maximum(self):
        self.paper(SECOND)
        maximum, _ = provider_budget.bound("google", preliminary.request(self.plan(1)[0])[1], DAY)
        self.charge("experiment", 3*USD + USD//2 - maximum)
        self.assertEqual(len(self.plan()), 1)
        self.assertEqual(self.plan(science_google=6*USD+1), [])
        self.assertEqual(self.plan(recovery_google=USD//2+1), [])
        self.assertEqual(len(self.plan(recovery_google=0)), 2)

    def test_router_unknown_unsettled_or_unavailable_costs_skip_before_download(self):
        for statement, revert in (
                ("UPDATE operational_daily_budget SET owner='hold'", "UPDATE operational_daily_budget SET owner=NULL"),
                ("UPDATE operational_daily_budget SET attempts=0", "UPDATE operational_daily_budget SET attempts=60"),
                ("UPDATE operational_provider_days SET scout_router=NULL", "UPDATE operational_provider_days SET scout_router=1.5"),
                ("UPDATE operational_provider_calls SET benchmark=1", "UPDATE operational_provider_calls SET benchmark=0"),
                ("UPDATE operational_provider_calls SET debit=NULL", "UPDATE operational_provider_calls SET debit=100")):
            self.sql(statement)
            self.assertEqual(self.plan(), [])
            self.sql(revert)
        for basis in ("reserved", "legacy_unknown", "disputed", "pending_batch", "other"):
            self.charge("blocked", 100, provider="openai", basis=basis)
            self.assertEqual(self.plan(), [])
            self.sql("DELETE FROM operational_provider_calls WHERE reference='blocked'")
        with patch.object(provider_budget, "TOTAL", 9*USD):
            self.assertEqual(self.plan(), [])
        self.charge("overspend", 5*USD+1, provider="openai")
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()

    def test_held_until_next_day_and_pending_even_after_expiry(self):
        self.sql("INSERT INTO operational_daily_budget(day,owner,started) VALUES ('2026-12-20','held',1)")
        self.assertEqual(self.plan(), [])
        self.sql("UPDATE operational_daily_budget SET day='2026-12-19' WHERE owner='held'")
        self.charge("batch", USD, provider="openai", basis="pending_batch")
        self.sql("UPDATE operational_provider_calls SET debit=NULL,ended=NULL,day='2026-12-19' WHERE reference='batch'")
        self.assertEqual(self.plan(), [])
        self.fetch.assert_not_called()
        self.sql("UPDATE operational_provider_calls SET debit=10,ended=day,basis='estimated' WHERE reference='batch'")
        self.assertEqual(len(self.plan()), 1)

    def test_bounded_walk_skips_bad_sources_and_refuses_rollover(self):
        for n in range(5):
            self.paper("2612.2000"+str(n))
        self.fetch.side_effect = TimeoutError
        self.assertEqual(self.plan(1), [])
        self.assertEqual(self.sleep.call_args_list, [call(3.2)]*3)
        self.fetch.reset_mock()
        self.day.return_value = DAY
        self.sleep.side_effect = lambda _: setattr(self.day, "return_value", DAY+timedelta(days=1))
        self.assertEqual(self.plan(1), [])
        self.fetch.assert_not_called()

    def test_recheck_ledger_after_download(self):
        original = self.fetch.side_effect

        def claim(*args):
            self.sql("UPDATE operational_daily_budget SET owner='other'")
            return original(*args)

        self.fetch.side_effect = claim
        self.assertEqual(self.plan(), [])
        self.fetch.assert_called_once()
