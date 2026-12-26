import tempfile
import unittest
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from unittest.mock import Mock

from paper_scout.config import TRACK_SITES
from paper_scout.fetchers.arxiv import ArxivFetcher
from paper_scout.history import Catalog, plan_days, recover, SCHEMA
from paper_scout.models import ClassificationResult, PaperCandidate, SourceFetchResult
from paper_scout.revisions import previous_manuscripts
from paper_scout.state import PaperStore

NOW = datetime(2026, 12, 15, 13, tzinfo=UTC)
YES = ClassificationResult(96, "relevant", "topic", ["Foundational advances"], classifier="research")
NO = ClassificationResult(20, "irrelevant", "other", classifier="research")


def item(key="2611.12345", title="A lengthy title about language models retaining experience", v=1):
    return PaperCandidate(title, ["A. Author"], "A question about experience.", "arxiv", key,
                          arxiv_id=key, published_date="2026-11-15", publication_date_precision="day",
                          updated_date="2026-11-15" if v == 1 else "2026-12-14",
                          url=f"https://arxiv.org/abs/{key}v{v}")


class HistoryTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.paths = {t:Path(temp.name)/t for t in TRACK_SITES}
        self.stores = {t:PaperStore(p) for t,p in self.paths.items()}
        self.main = self.stores["agent_memory"]
        self.fetch = Mock()
        self.fetch.submission_day.return_value = SourceFetchResult(0, [], available=0)
        self.fetch.revisions.return_value = SourceFetchResult(0, [])
        self.screen = Mock()
        self.screen.classify.return_value = YES

    def scan(self, n=1, now=NOW, verified=()):
        return recover(self.paths, n, observed=now, fetcher=self.fetch, screen=self.screen, verified=verified)

    def test_bounds_and_entire_sweep_terminate_across_restarts(self):
        with self.main._connect() as db:
            db.executescript(SCHEMA)
            for bad in [0, 4]:
                with self.assertRaises(ValueError):
                    plan_days(db, NOW.date(), bad)
            today = date(2027, 2, 1)
            for n in range(367):
                first = date(2027, 1, 2) - timedelta(days=n)
                self.assertEqual(plan_days(db, today, 3)[0], first)
                db.execute("INSERT INTO arxiv_scan_days VALUES(?,?,1,1,0,0,0,0,NULL)",
                           (first.isoformat(), NOW.isoformat()))
            self.assertEqual(plan_days(db, today, 3), [])
        self.paths["computer_vision"].unlink()
        with self.assertRaises(ValueError):
            self.scan()

    def test_partial_day_retried_without_partial_insert_or_window_starvation(self):
        self.fetch.submission_day.return_value = SourceFetchResult(1,[item()], incomplete=True,
                                                                   available=2, page_limit_reached=True)
        self.assertFalse(self.scan()["days"][0]["complete"])
        self.assertEqual(self.main.paper_count(), 0)
        self.fetch.submission_day.side_effect = [SourceFetchResult(0, [], available=0),
                                                SourceFetchResult(1, [item()], available=1)]
        # The rolling listing has verified the date that aged out today.
        rows = self.scan(2, NOW+timedelta(days=1), {date(2026,11,16)})["days"]
        self.assertEqual([d["day"] for d in rows], ["2026-11-14", "2026-11-15"])
        self.assertTrue(all(d["complete"] for d in rows))
        self.assertEqual(rows[1]["added"], 1)
        self.assertEqual(self.fetch.submission_day.call_args.args[-1], 8)
        self.assertEqual(self.main.get_unnotified_digest_papers(), [])
        with self.main._connect() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM paper_quality_assessments").fetchone()[0],0)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM notifications").fetchone()[0],0)
            self.assertEqual(plan_days(db, date(2026,12,25), 1)[0].isoformat(),"2026-11-13")

    def test_verified_rolling_window_is_not_repeated(self):
        verified = {date(2026,11,d) for d in range(10,16)}
        with self.main._connect() as db:
            db.executescript(SCHEMA)
            self.assertEqual(plan_days(db,NOW.date(),2,verified), [date(2026,11,9),date(2026,11,8)])

    def test_malformed_day_does_not_stop_revisions_and_provider_error_stops_requests(self):
        self.fetch.submission_day.return_value = SourceFetchResult(0, [], incomplete=True,page_error="ParseError")
        self.assertEqual(len(self.scan(2)["days"]),2)
        self.fetch.revisions.assert_called_once()
        self.fetch.submission_day.return_value = SourceFetchResult(0, [], incomplete=True,page_error="http")
        self.assertEqual(len(self.scan(2)["days"]),1)
        self.fetch.revisions.assert_called_once()

    def test_no_total_duplicate_or_no_abstract_is_not_verified(self):
        for result in [SourceFetchResult(0, []),SourceFetchResult(2,[item(),item()],available=2),
                       SourceFetchResult(1,[replace(item(), abstract="")],available=1)]:
            self.fetch.submission_day.return_value = result
            self.assertFalse(self.scan()["days"][0]["complete"])
        self.screen.classify.assert_not_called()

    def test_cross_track_aliases_and_frozen_store(self):
        for i, track in enumerate(TRACK_SITES):
            record = item(f"2611.1234{i}", title=f"Distinct long manuscript about assessment and memories {i}")
            old = replace(record, arxiv_id=None, source_id="legacy", source="other", url=None,
                          doi=f"10.48550/arXiv.2611.1234{i}")
            self.stores[track].upsert_paper(old, YES)
        catalog = Catalog(self.stores,self.screen)
        for i in range(4):
            self.assertEqual(catalog.ingest([item(f"2611.1234{i}", title=f"new {i}")],NOW.isoformat())[:2],(1,0))
        self.assertEqual([s.paper_count() for s in self.stores.values()],[1]*4)
        self.assertFalse(self.stores["computer_vision"].candidate_by_key("doi:10.48550/arxiv.2611.12343").arxiv_id)

    def test_bridge_alias_and_collision_do_not_create_or_overwrite(self):
        store = self.stores["engram"]
        key = store.upsert_paper(replace(item(), arxiv_id=None, url=None, source="other", doi="10.1234/test"),YES)
        catalog = Catalog(self.stores,self.screen)
        catalog.ingest([replace(item(v=2),doi="10.1234/test")],NOW.isoformat())
        self.assertEqual(catalog.ingest([item(title="changed",v=3)], NOW.isoformat())[1],0)
        catalog.ingest([replace(item("2611.54321",title="unrelated",v=4),doi="10.1234/test")], NOW.isoformat())
        self.assertEqual(store.candidate_by_key(key).title, "changed")
        self.assertEqual(self.main.paper_count(),0)

    def test_old_revisions_pass_normal_screen_and_repeat_is_idempotent(self):
        old = replace(item(v=2), published_date="2025-11-15")
        self.fetch.revisions.return_value = SourceFetchResult(1, [old])
        self.screen.classify.return_value = NO
        self.assertEqual(self.scan()["revisions"]["added"],0)
        self.screen.classify.return_value = YES
        self.assertEqual(self.scan()["revisions"]["added"],1)
        self.assertEqual(self.scan()["revisions"]["added"],0)
        self.assertEqual(self.main.paper_count(),1)
        self.assertEqual(self.main.candidate_by_key("arxiv:2611.12345").published_date,"2025-11-15")

    def test_ordinary_and_historical_updates_keep_receipts_and_deferred_lineage(self):
        for track, ordinary in (("agent_memory",True),("deep_research",False)):
            owner = self.stores[track]
            key = owner.upsert_paper(item(),YES)
            def receipt(db, model):
                db.execute("""INSERT INTO paper_quality_assessments VALUES(
                    NULL,?,'v','r','llm',?,'reviewed-text','2026-12-02',NULL,'r','h','full_text','paper','{}')""",
                           (key,model))
            with owner._connect() as db:
                receipt(db,"deferred")
                before = tuple(db.execute("SELECT * FROM paper_quality_assessments").fetchone())
            revised = replace(item(v=2),abstract="Changed experimental findings.")
            if ordinary:
                owner.upsert_paper(revised,YES)
            Catalog(self.stores,self.screen).ingest([revised],NOW.isoformat())
            owner.upsert_paper(replace(item(),source="openalex",openalex_id="W123"),YES)
            owner.upsert_paper(item(),YES)
            self.assertEqual(owner.candidate_by_key(key).abstract, revised.abstract)
            self.assertEqual(owner.candidate_by_key(key).url, revised.url)
            self.assertEqual(owner.candidate_by_key(key).openalex_id, "W123")
            with owner._connect() as db:
                self.assertEqual(before,tuple(db.execute("SELECT * FROM paper_quality_assessments").fetchone()))
                receipt(db,"resumption")
                self.assertIn((key,"reviewed-text"),previous_manuscripts(db))
                self.assertEqual(tuple(db.execute("SELECT revision,material,prior_url FROM arxiv_versions").fetchone()),
                                 (2,1,item().url))

    def test_revision_listing_uses_updated_order_and_stops_at_bound(self):
        http=Mock()
        http.get_text.return_value = """<feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <id>https://arxiv.org/abs/2502.01234v2</id><title>Updated</title>
          <published>2025-02-14T10:00:00Z</published><updated>2026-12-14T10:00:00Z</updated>
          </entry></feed>"""
        result = ArxivFetcher(http).revisions(date(2026,12,8),date(2026,12,12),page_size=1,max_pages=1)
        self.assertTrue(result.incomplete)
        self.assertEqual(result.candidates[0].arxiv_id,"2502.01234")
        params = http.get_text.call_args.kwargs["params"]
        self.assertEqual(params["sortBy"],"lastUpdatedDate")
        self.assertIn("TO 202612082359",params["search_query"])
