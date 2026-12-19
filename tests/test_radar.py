from contextlib import closing
from datetime import datetime, timedelta, UTC
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import radar, radar_metrics, preliminary_pilot as pilot
from paper_scout.promotion_gate import assess_promotion
from paper_scout.runtime_snapshot import STATE_PATHS
from test_promotion_gate import ENV, Models, fixture
from test_preliminary import manuscript, response, DAY


NOW = datetime(2026, 12, 19, 17, tzinfo=UTC)


class RadarTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / STATE_PATHS[0]
        self.path.parent.mkdir(exist_ok=True)
        self.entry = dict(detail="papers/a.html", status_key="screened", title="Agentic memory",
                          radar_key="fixture", radar_aliases=["canonical:fixture"], topics=["Agentic memory"],
                          publication_date="2026-12-17", radar_abstract="test", first_seen_at=NOW.isoformat())

    def science(self, decision):
        c, _, text, seed = fixture()
        with patch.dict("os.environ", ENV, clear=True):
            result = assess_promotion(c, text, seed, "llm", http=Models(adjudicator=decision))
        obj = result.to_dict()
        public = dict(title=c.title, canonical_id="fixture", scholarly_quality=dict(
            status=result.quality_status, verified_promotion=result.quality_status == "pass",
            source_content_hash=result.source_content_hash, assessed_at=result.assessed_at,
            gate_version=result.quality_gate_version, coverage=result.coverage))
        return obj, public

    def test_science_revalidated_two_positions_no_human_or_new_badge(self):
        for decision, status in (("pass", "screened"), ("uncertain", "inconclusive")):
            obj, public = self.science(decision)
            note, _ = radar.from_science(obj, public, status)
            self.assertEqual("agree" if decision == "pass" else "disagree", note["agreement"])
            self.assertEqual(decision, note["second_position"])
            self.assertNotIn("human", note)
            self.assertNotIn("verified_promotion", note)
            self.assertNotIn("raw_content", json.dumps(note))
            with self.assertRaises(ValueError):
                radar.from_science(obj, public, "screened" if status != "screened" else "inconclusive")
            public["scholarly_quality"]["source_content_hash"] = "stale"
            with self.assertRaises(ValueError):
                radar.from_science(obj, public, status)

    def test_revision_integrity_hold_and_wrong_policy_fail_closed(self):
        obj, public = self.science("pass")
        with self.assertRaises(ValueError):
            radar.from_science(obj, dict(public, assessment_earlier_revision=True), "screened")
        with self.assertRaises(ValueError):
            radar.from_science(dict(obj, quality_gate_version="old"), public, "screened")
        obj["execution"]["injection_scan"]["matches"] = ["directed"]
        with self.assertRaises(ValueError):
            radar.from_science(obj, public, "screened")
        for status in ("held", "historical", "revised", "unavailable"):
            self.assertIsNone(radar.lookup(public, status, [], True))

    def test_reserved_alias_and_disabled_notes_do_not_open_card(self):
        for file in STATE_PATHS:
            p = self.root / file
            p.parent.mkdir(parents=True, exist_ok=True)
            p.touch()
        entry = dict(self.entry, radar_aliases=["arxiv:0000.00000"])
        index = {"canonical:fixture": "other", "arxiv:0000.00000": "protected"}
        for enabled in (False, True):
            with patch.object(radar, "exclusion_index", return_value=(index, {"protected"}, set())), \
                    patch.object(Path, "read_bytes", side_effect=AssertionError):
                result, _ = radar.build(self.root, [entry], NOW, self.root, publish_notes=enabled)
            self.assertEqual("details", result["papers"][0]["status"])
            self.assertNotIn("review", result["papers"][0])

    def test_metadata_only_publication_handles_surrogates(self):
        radar.publish(self.root, [dict(self.entry, title="Bad \\ud800 text".replace("\\\\ud800", chr(0xd800)))],
                      NOW, self.path, "")
        data = json.loads((self.root / "data/radar.json").read_bytes())
        self.assertEqual(len(data["papers"]), 1)
        self.assertNotIn("radar_key", data["papers"][0])
        self.assertNotIn("review", data["papers"][0])

    def test_unsettled_hold_on_discovery_only_day_and_unsent_excluded_from_science(self):
        with patch.object(pilot.daily_budget, "utc_day", return_value=DAY):
            pilot.stage(self.path, [manuscript()])
        costs = radar_metrics.costs(self.path, DAY + timedelta(days=1), [])
        self.assertEqual("includes holds", costs["providers"]["google"]["state"])
        self.assertEqual("unknown", costs["providers"]["openrouter"]["state"])
        self.assertEqual(1, costs["experimental_slots"])
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_provider_calls SET benchmark=0, basis='unsent', debit=0")
            db.execute("UPDATE operational_provider_days SET scout_router=0.05")
        report = dict(day=str(DAY), openrouter_reported_usd=.05, dual=1, promoted=1,
                      completed=1, providers={"google": {"calls": 0}})
        self.assertEqual(.05, radar_metrics.costs(self.path, DAY, [report])["per_assessment"])

    def test_review_timing_windows_and_overlap(self):
        def row(hours, delay, second=False):
            t = NOW - timedelta(hours=hours)
            return ("queued" if delay is None else "screened", t,
                    t + timedelta(hours=delay) if delay is not None else None, second)
        data = radar_metrics.metrics([row(50, 24, True), row(49, 48), row(48, None), row(23, None)],
                                   self.path, NOW, dict(queued=2, completed=2, promoted=2, operations={"days":[]}))
        self.assertEqual((4,2,1,1,0), tuple(data[k] for k in ("discovered","reviewed","single",
                                                             "independent","human_verified")))
        self.assertEqual(1, data["cohorts"]["24"]["reviewed"])
        self.assertEqual(3, data["cohorts"]["48"]["papers"])
        self.assertEqual(2, data["cohorts"]["48"]["reviewed"])
        self.assertEqual(1, data["cohorts"]["48"]["waiting"])
        self.assertEqual(35.5, data["waiting_age"]["median"])
        self.assertIn("66.7%", radar_metrics.render_radar(data))

    def test_explicit_unknown_original_date_does_not_inherit_deposit_date(self):
        data, rows = radar.build(self.root, [dict(self.entry, original_publication=None)], NOW,
                                 self.root, publish_notes=False)
        self.assertEqual("", data["papers"][0]["published"])
        self.assertEqual("", rows[0][5])

    def test_disputed_is_unknown_and_not_billed_at_entire_limit(self):
        with patch.object(pilot.daily_budget, "utc_day", return_value=DAY):
            pilot.stage(self.path, [manuscript()])
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_provider_calls SET basis='disputed'")
        costs = radar_metrics.costs(self.path, DAY, [])
        self.assertIsNone(costs["providers"]["google"]["usd"])
        self.assertNotIn("per_preliminary", costs)

    def test_pilot_reuse_requires_settlement_and_matching_revision(self):
        source = manuscript()
        with patch.object(pilot.daily_budget, "utc_day", return_value=DAY), \
                patch.dict("os.environ", {"GEMINI_API_KEY":"fixture"}):
            owner = pilot.stage(self.path, [source])
            with patch.object(pilot, "_send", return_value=response(source)):
                pilot.run(self.path, owner)
        c = fixture()[0]
        public = dict(canonical_id=source["context"]["canonical_id"], title=c.title, scholarly_quality={})
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertIsNone(radar.from_pilot(db, public))
            db.execute("UPDATE discovery_notes_v1 SET released=1")
        with pilot.readonly(self.path) as db:
            with patch.object(radar, "candidate", return_value=(c, source["revision"])):
                notes, _ = radar.from_pilot(db, public)
                self.assertEqual(notes["origin"], "pilot")
                self.assertNotIn("second", notes)
                self.assertNotIn("decision", notes)
            with patch.object(radar, "candidate", return_value=(c, "2612.11111v2")), self.assertRaises(ValueError):
                radar.from_pilot(db, public)
        with closing(sqlite3.connect(self.path)) as db, db, \
                patch.object(radar, "candidate", return_value=(c, source["revision"])):
            if "origin" not in {r[1] for r in db.execute("PRAGMA table_info(discovery_notes_v1)")}:
                db.execute("ALTER TABLE discovery_notes_v1 ADD COLUMN origin")
            db.execute("UPDATE discovery_notes_v1 SET origin='preliminary'")
            with patch("paper_scout.recurring.route_enabled", return_value=False):
                self.assertIsNone(radar.from_pilot(db, public))
            with patch("paper_scout.recurring.route_enabled", return_value=True):
                note, _ = radar.from_pilot(db, public)
            self.assertEqual("preliminary", note["origin"])
            self.assertNotIn("decision", note)
            db.execute("UPDATE discovery_notes_v1 SET origin='production'")
            with self.assertRaises(ValueError):
                radar.from_pilot(db, public)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_provider_calls SET basis='reserved'")
            self.assertIsNone(radar.from_pilot(db, public))
