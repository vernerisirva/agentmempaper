"""Synthetic, offline checks for the research digest and subject-tier publication."""
from datetime import UTC, datetime, timedelta
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import radar, reading
from paper_scout.radar_digest import daily_digest, manuscript_url
from paper_scout.runtime_snapshot import STATE_PATHS


NOW = datetime(2026, 12, 19, 17, tzinfo=UTC)
DAY = NOW.date()


def paper(n, **kwargs):
    row = dict(detail=f"papers/paper-{n:03}.html", published=DAY.isoformat(),
               tier=1, priority=1, status="queued",
               manuscript=f"https://arxiv.org/pdf/2612.{n:05}v1",
               review=dict(date=DAY.isoformat(), evidence=[dict(ref="block", quote="Text", page="1")]))
    return {**row, **kwargs}


class ReadingDigestTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.previous = self.root / "prior.json"

    def test_links_are_owned_version_specific_and_safe(self):
        self.assertEqual(manuscript_url("arxiv:2612.11111", "2612.11111v2"),
                         "https://arxiv.org/pdf/2612.11111v2")
        self.assertEqual(manuscript_url("doi:10.48550/arXiv.2612.11111"), "https://arxiv.org/pdf/2612.11111")
        self.assertEqual(manuscript_url("doi:10.1234/EXAMPLE"), "https://doi.org/10.1234/example")
        self.assertFalse(manuscript_url("arxiv:2612.11111", "2612.22222v1"))
        for key in ("arxiv:2612.11111?token=x", "https://example.org/", "doi:10.1234/../a",
                    "doi:10.1234/x?token=donotcopy", "arxiv:javascript:alert(1)", None):
            self.assertFalse(manuscript_url(key))

    def test_prefers_fresh_reviewed_core_and_excludes_ineligible_material(self):
        rows = [paper(1, priority=0, tier=3), paper(2, priority=1, tier=1),
                paper(3, priority=0, published="2024-01-01"), paper(4, review=None),
                paper(5, manuscript=""), paper(6, status="held"), paper(7, priority=4),
                paper(8, status="details"), paper(9, status="revised"), paper(10, review=dict(evidence=[])),
                paper(11, published="2026-12-20")]
        data = daily_digest(rows, DAY, self.previous)
        self.assertEqual(data["digest"], [rows[i]["detail"] for i in [1, 0, 2]])
        self.assertEqual(data, daily_digest(rows[::-1], DAY, self.previous))
        self.assertEqual(data, daily_digest([dict(row, trend=99-i) for i, row in enumerate(rows)], DAY, self.previous))

    def test_repeat_builds_aliases_and_next_day(self):
        rows = [paper(i) for i in range(12)]
        first = daily_digest(rows, DAY, self.previous)
        self.assertEqual(len(first["digest"]), 8)
        self.previous.write_text(json.dumps(first))
        rows.append(paper(12, priority=0))
        self.assertEqual(daily_digest(rows, DAY, self.previous), first)
        rows.extend([paper(13, manuscript="https://arxiv.org/pdf/2612.00001v2"),
                     paper(14, manuscript="https://doi.org/10.48550/arXiv.2612.00012")])
        next_day = daily_digest(rows, DAY + timedelta(days=1), self.previous)
        self.assertTrue(set(first["digest"]).isdisjoint(next_day["digest"]))
        self.assertEqual(len(next_day["digest"]), 5)
        self.assertNotIn(rows[13]["detail"], next_day["digest"])
        self.previous.write_text(json.dumps(next_day))
        self.assertEqual(daily_digest(rows, DAY + timedelta(days=2), self.previous)["digest"], [])
        self.assertEqual(daily_digest([paper(1, status="details")], DAY, self.previous)["digest_history"], {})

    def test_partial_build_between_complete_runs_preserves_selection(self):
        root = self.root
        (root / "data").mkdir(exist_ok=True)
        previous = root / "data/radar.json"
        day_one = daily_digest([paper(1)], DAY, previous)
        previous.write_text(json.dumps(day_one))
        (root / "radar.html").write_text("Full publication")
        with patch.dict("os.environ", {"PAPER_SCOUT_RADAR_NOTES": ""}):
            radar.publish(root, [], NOW, root / "no.sqlite", "", partial=True)
        self.assertEqual("Full publication", (root / "radar.html").read_text())
        self.assertEqual(day_one, daily_digest([paper(1)], DAY, previous))
        tomorrow = daily_digest([paper(1), paper(2)], DAY + timedelta(days=1), previous)
        self.assertEqual(tomorrow["digest"], [paper(2)["detail"]])

    def test_invalid_prior_snapshot_has_no_authority(self):
        self.previous.write_text('{"digest":["papers/missing.html"],"digest_history":"invalid"}')
        self.assertEqual(daily_digest([], DAY, self.previous), {"digest": [], "digest_history": {}})

    def test_timing_tier_and_reviewer_origin_do_not_change_science_or_reading(self):
        for path in STATE_PATHS:
            dest = self.root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.touch()
        key = "arxiv:2612.11111"
        detail = "papers/a.html"
        source = (self.root / detail).with_suffix(".json")
        source.parent.mkdir()
        source.write_text(json.dumps(dict(canonical_id=key, detail_page=detail)))
        entry = dict(detail=detail, status_key="queued", title="Agentic memory",
                     radar_key=key, radar_aliases=[key], topics=["Agentic memory"],
                     publication_date="2026-12-17", radar_abstract="We present a benchmark.",
                     first_seen_at="2026-12-18T19:31:25+02:00", assessed_at=NOW.isoformat())
        index = {"canonical:" + key: "group", key: "group"}
        note = dict(problem="Question", contribution="Approach", method="Method", findings="Results",
                    support="Scope", limitations="Limits", opportunity="Follow-up",
                    evidence=[dict(ref="block", quote="Text", page="1")], model="fictional",
                    revision="2612.11111v1")
        for origin, status in [("pilot", "queued"), ("preliminary", "queued"), ("production", "screened")]:
            with patch.object(radar, "exclusion_index", return_value=(index, set(), set())), \
                    patch.object(radar, "lookup", return_value=(dict(note, origin=origin), NOW.isoformat())):
                data, observations = radar.build(self.root, [dict(entry, status_key=status)],
                                                NOW, self.root, publish_notes=True)
            row, = data["papers"]
            self.assertEqual(row["status"], status)
            self.assertEqual(row["tier"], 1)
            self.assertEqual(row["priority"], reading.recommend(entry["title"], entry["radar_abstract"],
                                                                entry["topics"])["priority"])
            self.assertEqual(row["seen_at"], "2026-12-18T17:31:25+00:00")
            self.assertEqual(row["review"]["reviewed_at"], NOW.isoformat())
            self.assertEqual(data["digest"], [detail])
            self.assertEqual(observations[0][4:], (1, "2026-12-17", detail, origin,
                                                   NOW if status == "screened" else None))
        with patch.object(radar, "exclusion_index", return_value=(index, {"group"}, set())), \
                patch.object(radar, "lookup", side_effect=AssertionError):
            data, observations = radar.build(self.root, [dict(entry, status_key="screened")],
                                            NOW, self.root, publish_notes=True)
            self.assertEqual(data["digest"], [])
            self.assertNotIn("manuscript", data["papers"][0])
            self.assertEqual(observations[0][-2:], (None, None))
            self.assertEqual(observations[0][0], "details")
