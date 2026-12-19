from contextlib import chdir
from datetime import datetime, timedelta
import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.coverage import measure, publish, render
from paper_scout.feed import feed_entries


NOW = datetime.fromisoformat("2026-12-19T12:00:00+00:00")
TODAY = NOW.date()


def queued(hours, lane="recent"):
    return dict(status_key="queued", queue=lane, first_seen_at=(NOW-timedelta(hours=hours)).isoformat())


class WaitingLatencyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def coverage(self, entries, available=True, snapshot=NOW):
        return measure(entries, self.root/"absent", TODAY, [], available, snapshot=snapshot)

    def test_followup_includes_waiting_and_other_statuses_without_counting_early_successes(self):
        start = "2026-12-16 12:00:00"
        entries = [
            dict(status_key="screened", first_seen_at=start, assessed_at="2026-12-18T14:00:00+02:00"),
            dict(status_key="inconclusive", first_seen_at=start, assessed_at="2026-12-18T13:00:00Z"),
            dict(status_key="insufficient", first_seen_at=start, assessed_at="2026-12-18"),
            dict(status_key="screened", first_seen_at="2026-12-19T11:00:00Z", assessed_at=NOW.isoformat()),
            dict(queued(48), assessed_at="2026-12-17T15:00:00Z"), queued(47), queued(72, "backlog"),
            *[dict(status_key=s, first_seen_at=start) for s in ("held", "unavailable", "revised", "discovered")],
        ]
        recent = self.coverage(entries)["latency"]["recent"]
        self.assertEqual((recent["papers"], recent["other"]), (11, 4))
        self.assertEqual(recent["completed"], dict(papers=4, measured=3, unknown=1, unit="hours",
                                                   median=48, p90=49, over_48h=1))
        self.assertEqual(recent["waiting"], dict(papers=3, measured=3, unknown=0, unit="hours",
                                                 median=48, p90=72, over_48h=1))
        self.assertEqual(recent["aged_48h"], dict(papers=9, completed_within_48h=1, completed_later=1,
                                                  unknown_completion_time=1, waiting=2, other=4, unverified=0))

    def test_utc_discovery_window_and_all_date_lanes_keep_unknown_times(self):
        entries = [queued(h) for h in range(10)]
        entries += [queued(156, "backlog"), queued(156.01, "backlog")]
        entries += [dict(queued(0), first_seen_at=t) for t in (None, "bad", "2026-12-19", "2026-12-19T12:01Z")]
        entries += [dict(status_key="screened", first_seen_at="2026-12-18T01:00Z", assessed_at=t)
                    for t in ("2026-12-18T00:00Z", "2026-12-19T12:01Z")]
        data = self.coverage(entries, snapshot=datetime.fromisoformat("2026-12-20T01:00:00+13:00"))
        result = data["latency"]
        self.assertEqual(result["snapshot_utc"], NOW.isoformat())
        self.assertEqual(result["unknown_discovery"], 4)
        self.assertEqual(result["recent"]["waiting"]["papers"], 11)
        self.assertEqual(result["recent"]["completed"]["unknown"], 2)
        self.assertIsNone(result["recent"]["completed"]["median"])
        self.assertEqual(result["queue"]["recent"], dict(papers=14, measured=10, unknown=4, unit="hours",
                                                        median=4.5, p90=8, over_48h=0))
        self.assertEqual(result["queue"]["backlog"]["over_48h"], 2)

    def test_day_only_fallback_never_invents_a_snapshot_hour(self):
        for stamp in (None, NOW.replace(tzinfo=None), NOW-timedelta(days=1)):
            data = self.coverage([queued(13)], snapshot=stamp)
            result = data["latency"]
            self.assertIsNone(result["snapshot_utc"])
            self.assertIsNone(result["recent"]["aged_48h"])
            wait = result["recent"]["waiting"]
            self.assertEqual((wait["unit"], wait["median"], wait["over_48h"]), ("utc_days", 1, None))
            self.assertIn("Only the snapshot date is available", render(data, ""))

    def test_unverified_queue_is_distinct_from_an_empty_queue(self):
        for data in (self.coverage([queued(50)], False), self.coverage([queued(50, None)]),
                     self.coverage([queued(50, "PRIVATE")])):
            self.assertIsNone(data["latency"]["queue"])
            self.assertIsNone(data["latency"]["recent"]["waiting"])
            self.assertIsNone(data["latency"]["recent"]["aged_48h"]["waiting"])
            self.assertEqual(data["latency"]["recent"]["aged_48h"]["unverified"], 1)
            self.assertIn("eligible queue could not be verified", render(data, ""))
            self.assertNotIn("PRIVATE", json.dumps(data))
        empty = self.coverage([])["latency"]["recent"]["waiting"]
        self.assertEqual(empty["papers"], 0)
        self.assertIsNone(empty["median"])

    def test_publication_uses_one_card_and_earliest_active_discovery_without_exporting_it(self):
        paper = dict(canonical_id="arxiv:2612.22222", title="PRIVATE", authors=[], sources=["arxiv"],
                     relevance_decision="relevant", library_admission="review", relevance_score=88,
                     first_seen_at="2026-12-17T08:30:00Z", detail_page="papers/result.html",
                     scholarly_quality={"status":"not_assessed"})
        group = [("agent_memory", paper), ("engram", dict(paper, first_seen_at=NOW.isoformat()))]
        states = {(track, paper["canonical_id"]): dict(queued=True, queue=lane)
                  for track, lane in (("agent_memory", "backlog"), ("engram", "trending"))}
        entries = feed_entries([group], {}, states)
        with chdir(self.root):
            publish(self.root, entries, self.root/"absent", TODAY, "", True, snapshot=NOW)
        raw = (self.root/"data/coverage.json").read_text()
        page = (self.root/"coverage.html").read_text()
        for private in (paper["title"], paper["canonical_id"], paper["first_seen_at"]):
            self.assertNotIn(private, raw + page)
        lanes = json.loads(raw)["latency"]["queue"]
        self.assertEqual((lanes["recent"]["papers"], lanes["backlog"]["papers"]), (1, 0))
        self.assertIn("51.5 h", page)
        self.assertIn("Still queued", page)
