from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from paper_scout.dates import earliest_publication, leaderboard_publication, reliable_publication
from paper_scout.discovery_metrics import changes
from paper_scout.fetchers.arxiv import ArxivFetcher
from paper_scout.http import HttpRequestError
from paper_scout.leaderboard import leaderboard
from paper_scout.models import ClassificationResult, PaperCandidate
from paper_scout.monitor import run_monitor
from paper_scout.research import settings
from paper_scout.state import PaperStore


class RecentDiscoveryTests(unittest.TestCase):
    def test_age_comes_from_earliest_public_evidence(self):
        for source in ("revision","crossref-deposited","crossref-created","unknown"):
            self.assertIsNone(reliable_publication("2026-12-01",source))
        self.assertIsNone(reliable_publication("2026-02-31","arxiv"))
        self.assertEqual(earliest_publication("2023","2023-08","2023-12-01"),"2023")
        self.assertEqual(leaderboard_publication(["2026-12-01"],["arxiv:2309.06180"]),"2023-09")
        self.assertIsNone(leaderboard_publication([],["arxiv:2612.00001"]))
        with TemporaryDirectory() as tmp:
            store=PaperStore(Path(tmp)/"s.db")
            for day in ("2026-11-11","2023-05-10","2026-12-01"):
                p=PaperCandidate("A title",[],"","openalex","W1",doi="10.1/abc",published_date=day)
                store.upsert_paper(p,ClassificationResult(90,"relevant","ok"))
            with store._connect() as db:
                self.assertEqual(db.execute("SELECT original_publication FROM papers").fetchone()[0],"2023-05-10")

    def test_age_applied_before_top_twenty(self):
        end=datetime(2026,12,7,tzinfo=UTC)
        entries=[]
        samples={}
        for i, age in enumerate([91]*25+[90]*20+[60,30,0,-1,None]):
            key=str(i)
            published=(end.date()-timedelta(days=age)).isoformat() if age is not None else None
            entries.append(dict(title=key, detail=key, attention_eligible=True, attention_keys=[key],
                                original_publication=published, manuscript="", topics=[],status="Discovered"))
            samples[key]=[("hf_upvotes",end-timedelta(hours=1),0),("hf_upvotes",end,100-i)]
        board=leaderboard(entries,(samples,{},{}),end,settings()["leaderboard"])
        for w in board["windows"].values():
            self.assertEqual((w["eligible"],len(w["papers"])),(23,20))
            self.assertEqual(w["publication_filters"]["60"]["eligible"],3)
            self.assertEqual(w["publication_filters"]["30"]["eligible"],2)
            self.assertTrue(all(p["max_age_days"]==90 for p in w["papers"]))

    def test_partial_pages_caps_duplicates_and_failure(self):
        def atom(ids,total):
            return ('<feed xmlns="http://www.w3.org/2005/Atom" xmlns:o="http://a9.com/-/spec/opensearch/1.1/">'
                    f'<o:totalResults>{total}</o:totalResults>'+''.join(
                f'<entry><id>https://arxiv.org/abs/2612.{i:05}</id><title>Paper {i}</title>'
                '<published>2026-12-01</published></entry>' for i in ids)+'</feed>')
        for pages, limit, expected in [
            ([atom([1],3),atom([2,3],3)],4,(3,False,False)),
            ([atom([1,2],3)],1,(2,True,True)),
            ([atom([1,2],3),atom([2],3)],4,(2,True,False)),
            ([atom([1,2],3),HttpRequestError("http","arxiv","test")],4,(2,True,False))]:
            http=Mock()
            http.get_text.side_effect=pages
            r=ArxivFetcher(http).submission_day(date(2026,12,1),2,limit)
            self.assertEqual((len(r.candidates),r.incomplete,r.page_limit_reached),expected)
            self.assertEqual(r.available,3)
            if len(pages)>1:
                self.assertEqual(http.get_text.call_args.kwargs["params"]["start"],1 if expected[0]==3 else 2)

    def test_cached_negative_results_and_changed_abstract(self):
        end=datetime(2026,12,1,tzinfo=UTC)
        with TemporaryDirectory() as tmp, patch("paper_scout.monitor.SemanticScreen") as model:
            model.return_value.classify.return_value=ClassificationResult(10,"irrelevant","out")
            for abstract,hits in [("A",0),("A",1),("B",0)]:
                p=PaperCandidate("Title",[],abstract,"arxiv","2612.00001",published_date="2026-12-01")
                report=run_monitor(Path(tmp)/"s.db",1,routes=[("arxiv","day",lambda:(1,[p]))],observed=end)
                self.assertEqual(report["unchanged_screen_results_reused"],hits)
            self.assertEqual(model.return_value.classify.call_count,2)

    def test_queue_flow_counts_aliases_and_retry_departures(self):
        initial={"papers":[[["a"],True],[["b"],False]]}
        after={"papers":[[["a","aa"],True],[["b"],True],[["c"],True]]}
        final={"papers":[[["a","aa"],False],[["b"],True],[["c"],False]]}
        report=changes(initial,after,final)
        self.assertEqual((report["newly_discovered_unique"],report["new_assessment_eligible"],
                          report["backlog_before_assessment"],report["backlog_change"]),(1,2,3,0))
