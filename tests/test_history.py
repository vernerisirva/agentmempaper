import tempfile
import unittest
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from http.client import IncompleteRead
from io import BytesIO
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.error import HTTPError, URLError

from paper_scout.config import TRACK_SITES
from paper_scout.fetchers.arxiv import ArxivFetcher
from paper_scout.history import Catalog, plan_days, recover, SCHEMA
from paper_scout.http import HttpClient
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


def feed(key, submitted, *, total=1, updated=None):
    return BytesIO(f"""<feed xmlns="http://www.w3.org/2005/Atom" xmlns:o="http://a9.com/-/spec/opensearch/1.1/">
        <o:totalResults>{total}</o:totalResults><entry>
        <id>https://arxiv.org/abs/{key}v{2 if updated else 1}</id>
        <title>Study of retaining feedback and learning from experience {key}</title>
        <author><name>Test</name></author><summary>Abstract of {key}</summary>
        <published>{submitted}T10:00:00Z</published><updated>{updated or submitted}T11:00:00Z</updated>
        </entry></feed>""".encode())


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

    def test_december_repair_is_add_only_and_restarts_independently_of_history(self):
        from paper_scout.history import repair_december, GAPS
        from paper_scout.coverage import read_private
        self.scan()
        with self.main._connect() as db:
            cursor = list(db.execute("SELECT * FROM arxiv_scan_days"))
        known = self.stores["deep_research"]
        key = known.upsert_paper(item(), YES)
        before = known.candidate_by_key(key)
        def batch(d, *_):
            old = replace(item(v=2), published_date=str(d), updated_date=str(d))
            new = replace(old, title=f"Separate December submission on multiple models and signals {d}",
                          arxiv_id=f"2612.111{d.day}", url=None)
            return SourceFetchResult(2, [old, new], available=2)
        self.fetch.submission_day.side_effect = batch
        def run(day, **kw):
            return repair_december(self.paths, observed=datetime(2026, 12, day, tzinfo=UTC),
                                   fetcher=self.fetch, screen=self.screen, **kw)
        self.assertEqual([x["added"] for x in run(30)], [1]*5)
        self.assertEqual(known.candidate_by_key(key), before)
        self.assertEqual(run(30), [])
        self.assertEqual(run(31), [])
        with self.main._connect() as db:
            self.assertEqual(list(db.execute("SELECT * FROM arxiv_scan_days")), cursor)
            self.assertEqual(db.execute("SELECT count(*) FROM arxiv_gap_checks").fetchone()[0], 5)
            self.assertEqual(plan_days(db, date(2026, 12, 31), 2)[0], GAPS[0])
            self.assertNotIn(GAPS[0], plan_days(db, date(2026, 12, 31), 2, verified={GAPS[0]}))
        seen = {}
        read_private(self.paths["agent_memory"], seen)
        self.assertEqual(seen[str(GAPS[0])]["checked"], "2026-12-30")

    def test_december_unavailable_is_never_an_empty_verified_day(self):
        from paper_scout.history import repair_december, GAPS
        later = NOW.replace(day=30)
        def run(when):
            return repair_december(self.paths, observed=when, fetcher=self.fetch, screen=self.screen,
                                   verified=set(GAPS[:-1]))
        self.assertEqual(run(later)[0]["issue"], "pending_indexing")
        self.assertEqual(run(later + timedelta(days=1)), [])
        def mature(n):
            return recover(self.paths, 1, observed=later + timedelta(days=n), fetcher=self.fetch,
                           screen=self.screen, verified=set(GAPS[:-1]))["days"][0]
        self.fetch.submission_day.return_value = SourceFetchResult(0, [], available=0, page_error="timeout")
        self.assertIsNone(mature(7)["eligible"])
        self.fetch.submission_day.return_value = SourceFetchResult(0, [], available=0)
        self.assertEqual(mature(8)["day"], str(GAPS[-1]))
        self.assertNotEqual(mature(9)["day"], str(GAPS[-1]))

    def test_drifting_or_missing_page_totals_do_not_certify_an_apparent_match(self):
        for last in ("<o:totalResults>1</o:totalResults>", ""):
            http = Mock()
            http.get_text.side_effect = [
                feed("2611.00001", "2026-11-15", total=2).read().decode(),
                feed("2611.00002", "2026-11-15", total=2).read().decode().replace(
                    "<o:totalResults>2</o:totalResults>", last)]
            result = ArxivFetcher(http).submission_day(date(2026, 11, 15), 1, 2)
            self.assertTrue(result.incomplete)
            self.assertEqual(result.page_error, "ValueError")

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

    def test_december_incomplete_dates_are_recovered_as_they_mature(self):
        dates = {date(2026, 12, d) for d in (24, 25, 26, 28, 30)}
        seen = []
        def result(day, *_):
            candidate = replace(item(key=f"2612.{day.day:05d}", title=f"Unique dated study {day.day}"), published_date=str(day),
                                updated_date=str(day))
            if day in dates:
                seen.append(day)
                return SourceFetchResult(1, [candidate], available=1)
            return SourceFetchResult(0, [], available=0)
        self.fetch.submission_day.side_effect = result
        for offset in range(8):
            now = datetime(2026, 12, 30, 13, tzinfo=UTC) + timedelta(days=offset)
            recover(self.paths, 2, observed=now, fetcher=self.fetch, screen=self.screen,
                    incomplete=dates, run_id=str(offset))
        self.assertEqual(seen, sorted(dates))
        self.assertEqual(self.main.paper_count(), 5)
        with self.main._connect() as db:
            rows = db.execute("SELECT day,complete,added FROM arxiv_scan_days WHERE day>= '2026-12-24'").fetchall()
            self.assertEqual({(r[0],r[1],r[2]) for r in rows}, {(str(d),1,1) for d in dates})
            self.assertEqual(db.execute("SELECT COUNT(*) FROM paper_quality_assessments").fetchone()[0], 0)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM notifications").fetchone()[0], 0)
        # Reusing a completed plan does not send new requests or insert copies.
        count = self.fetch.submission_day.call_count
        recover(self.paths, 2, observed=now, fetcher=self.fetch, screen=self.screen,
                incomplete=dates, run_id=str(offset))
        self.assertEqual(self.fetch.submission_day.call_count, count)

    def test_recent_failed_date_respects_backoff_and_mature_verification(self):
        day = date(2026,12,24)
        with self.main._connect() as db:
            db.executescript(SCHEMA)
            db.execute("INSERT INTO arxiv_scan_days VALUES(?,?,2,0,NULL,0,NULL,NULL,'timeout')",
                       (str(day), "2026-12-31T12:00:00Z"))
            self.assertNotIn(day, plan_days(db,date(2027,1,1),2,incomplete={day}))
            self.assertIn(day, plan_days(db,date(2027,1,7),2,incomplete={day}))
            self.assertNotIn(day, plan_days(db,date(2027,1,7),2,verified={day},incomplete={day}))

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

    def http(self, responses):
        for field in ("_provider_last", "_retry_until"):
            self.enterContext(patch.object(HttpClient, field, {}))
        self.enterContext(patch("paper_scout.http.time.monotonic", return_value=100.0))
        self.pause = self.enterContext(patch("paper_scout.http.time.sleep"))
        return self.enterContext(patch("paper_scout.http.urlopen", side_effect=responses))

    def test_october_timeout_preserves_success_and_checks_revisions_then_reruns_only_failed_work(self):
        today = datetime(2026, 12, 29, tzinfo=UTC)
        verified = {date(2026, 10, 18) + timedelta(days=i) for i in range(43)}
        send = self.http([feed("2610.17001", "2026-10-17"), TimeoutError(),
                          feed("2502.00001", "2025-02-01", updated="2026-12-27"),
                          feed("2610.16001", "2026-10-16")])
        def attempt(n):
            return recover(self.paths, observed=today + timedelta(hours=n), run_id="52412610242",
                           verified=verified, screen=self.screen)
        first = attempt(0)
        self.assertEqual([(r["day"], r["issue"]) for r in first["days"]],
                         [("2026-10-17", None), ("2026-10-16", "timeout")])
        self.assertEqual(first["revisions"]["added"], 1)
        self.assertIn("sortBy=lastUpdatedDate", send.call_args.args[0].full_url)
        self.assertEqual(self.pause.call_count, 2)
        self.assertTrue(all(call.args[0] >= 3 for call in self.pause.call_args_list))
        second = attempt(1)
        self.assertEqual([r["day"] for r in second["days"]], ["2026-10-16"])
        self.assertTrue(second["revisions"]["previously_completed"])
        self.assertEqual(attempt(2)["days"], [])
        self.assertEqual((send.call_count, self.screen.classify.call_count, self.main.paper_count()), (4,3,3))
        with self.main._connect() as db:
            self.assertEqual([tuple(r) for r in db.execute(
                "SELECT attempts,complete FROM arxiv_scan_days ORDER BY day")], [(2,1), (1,1)])
            self.assertEqual(db.execute("SELECT COUNT(*) FROM arxiv_revision_runs").fetchone()[0], 1)

    def test_throttle_stops_both_and_next_attempt_observes_shared_retry_after(self):
        send = self.http([HTTPError("https://export.arxiv.org", 429, "slow down", {"Retry-After":"60"}, None)])
        for issue in ("http", "retry_after"):
            result = recover(self.paths, observed=NOW, run_id="101", screen=self.screen)
            self.assertEqual([d["issue"] for d in result["days"]], [issue])
            self.assertEqual(result["revisions"]["error"], "skipped_after_provider_error")
        send.assert_called_once()

    def test_wrapped_reset_still_allows_throttled_revision_request(self):
        send = self.http([URLError(ConnectionResetError()), feed("2412.01234", "2024-12-11", updated="2026-12-14")])
        report = recover(self.paths, observed=NOW, run_id="102", screen=self.screen)
        self.assertEqual(report["days"][0]["issue"], "connection_error")
        self.assertEqual(report["revisions"]["added"], 1)
        self.assertEqual(send.call_count, 2)
        self.pause.assert_called_once()

    def test_revision_pages_require_unique_identities_stable_totals_and_order(self):
        def revision(key, total=2, updated="2026-12-13"):
            return feed(key, "2024-12-10", total=total, updated=updated).getvalue().decode()
        first = revision("2412.01234")
        second = revision("2412.01235")
        http = Mock()
        for invalid in [first, revision("2412.01235", 1), revision("2412.01235", 3),
                        revision("2412.01235", updated="2026-12-14"),
                        second.replace("<entry>", "<o:startIndex>0</o:startIndex><entry>")]:
            with self.subTest(page=invalid):
                http.get_text.side_effect = [first, invalid]
                result = ArxivFetcher(http).revisions(date(2026,12,8), date(2026,12,12), page_size=1)
                self.assertTrue(result.incomplete and result.page_error)
                self.assertEqual((result.page_count, result.raw_count), (1,1))
                self.assertEqual([x.arxiv_id for x in result.candidates], ["2412.01234"])
        http.get_text.side_effect = [first, second]
        result = ArxivFetcher(http).revisions(date(2026,12,8), date(2026,12,12), page_size=1)
        self.assertFalse(result.incomplete)
        self.assertEqual(len(result.candidates), 2)

    def test_empty_or_unverified_short_feed_does_not_close_the_workflow(self):
        empty = b'<feed xmlns="http://www.w3.org/2005/Atom"/>'
        short = feed("2412.01234", "2024-12-11", updated="2026-12-14").getvalue()
        unknown = short.replace(b"<o:totalResults>1</o:totalResults>", b"")
        send = self.http([feed("2611.15001", "2026-11-15"), BytesIO(empty), BytesIO(unknown), BytesIO(short)])
        def run(n):
            return recover(self.paths, 1, observed=NOW+timedelta(hours=n), run_id="406", screen=self.screen)
        self.assertEqual(run(0)["revisions"], {"error":"unverified_revision_total"})
        partial = run(1)["revisions"]
        self.assertEqual((partial["error"], partial["added"]), ("unverified_revision_total", 1))
        with self.main._connect() as db:
            self.assertEqual(db.execute("SELECT revisions_complete FROM arxiv_recovery_plans").fetchone()[0], 0)
        self.assertEqual(run(2)["revisions"]["added"], 0)
        self.assertTrue(run(3)["revisions"]["previously_completed"])
        self.assertEqual((send.call_count,self.main.paper_count()), (4,2))

    def test_interrupted_submission_is_all_or_nothing_but_finished_revision_pages_survive(self):
        def revised(total):
            return feed("2412.01234", "2024-12-11", updated="2026-12-14", total=total)
        send = self.http([feed("2611.15001", "2026-11-15", total=2), IncompleteRead(b"<feed"),
                          revised(2), ConnectionResetError(), feed("2611.15001", "2026-11-15"), revised(1)])
        first = recover(self.paths, 1, observed=NOW, run_id="302", screen=self.screen)
        self.assertEqual((first["days"][0]["retrieved"], first["days"][0]["added"]), (1, None))
        self.assertEqual(first["days"][0]["issue"], "incomplete_response")
        self.assertEqual(first["revisions"]["error"], "connection_error")
        self.assertEqual(first["revisions"]["added"], 1)
        self.assertEqual(self.main.paper_count(), 1)
        self.assertIsNone(self.main.candidate_by_key("arxiv:2611.15001"))
        retry = recover(self.paths, 1, observed=NOW+timedelta(hours=1), run_id="302", screen=self.screen)
        self.assertEqual((retry["days"][0]["added"], retry["revisions"]["added"]), (1,0))
        self.assertEqual((send.call_count, self.main.paper_count()), (6,2))
        with self.main._connect() as db:
            self.assertEqual([tuple(r) for r in db.execute(
                "SELECT examined,error FROM arxiv_revision_runs ORDER BY checked_at")],
                [(1,"connection_error"), (1,None)])

    def test_retry_after_a_gap_overlaps_last_complete_sweep_and_respects_page_limit(self):
        with self.main._connect() as db:
            db.executescript(SCHEMA)
            db.execute("INSERT INTO arxiv_revision_runs VALUES('2026-12-09',1,1,1,0,0,NULL)")
            db.execute("INSERT INTO arxiv_revision_runs VALUES('2026-12-13',1,1,1,0,1,NULL)")
            db.execute("INSERT INTO arxiv_revision_runs VALUES('2026-12-14',NULL,NULL,NULL,NULL,NULL,'http')")
        self.fetch.revisions.return_value = SourceFetchResult(0, [], incomplete=True, page_limit_reached=True)
        result = recover(self.paths, 1, observed=NOW, fetcher=self.fetch, screen=self.screen, run_id="404")
        self.fetch.revisions.assert_called_once_with(date(2026,12,8),date(2026,12,9))
        self.assertTrue(result["revisions"]["capped"])
        self.fetch.revisions.return_value = SourceFetchResult(0, [])
        retry = recover(self.paths, 1, observed=NOW+timedelta(hours=1), fetcher=self.fetch,
                        screen=self.screen, run_id="404")
        self.assertEqual(retry["days"], [])
        self.assertFalse(retry["revisions"]["capped"])
        self.assertEqual(self.fetch.revisions.call_count, 2)
        self.fetch.submission_day.assert_called_once()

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
