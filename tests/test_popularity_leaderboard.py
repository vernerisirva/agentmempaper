from datetime import UTC, datetime, timedelta
from pathlib import Path
import json
import sqlite3
import tempfile
import unittest
from unittest.mock import Mock

from paper_scout.attention_sources import SCHEMA, collect_attention, marked_links, reference, repository_confirms
from paper_scout.feed import feed_entries
from paper_scout.leaderboard import leaderboard, load_evidence, score_paper
from paper_scout.leaderboard_site import write_leaderboards
from paper_scout.models import ClassificationResult
from paper_scout.research import settings
from paper_scout.state import PaperStore
from paper_scout.trending import record

END = datetime(2026,12,5,12,tzinfo=UTC)
CFG = settings()["leaderboard"]
KEY = "arxiv:2001.12345"


def scored(samples=(), events=(), days=2):
    return score_paper(samples,events,END-timedelta(days=days),END,days,CFG)


def post(item="1", author="a", age=0, likes=20):
    created = END-timedelta(days=age)
    return ("hackernews",item,END,created,author,likes,None,1)


class LeaderboardTests(unittest.TestCase):
    def test_strict_windows_and_baselines(self):
        old = END-timedelta(days=3)
        self.assertIsNone(scored([("hf_upvotes",old,200),("hf_upvotes",END,50000)]))
        self.assertIsNone(scored([("hf_rank",END,1)]))
        self.assertTrue(scored([("hf_rank",END,1)],days=7))
        self.assertIsNone(scored([("hf_upvotes",old,10),("hf_upvotes",END,10)],days=7))
        self.assertIsNone(scored(events=[post(age=3)]))
        self.assertIsNotNone(scored(events=[post(age=3)],days=7))
        start=END-timedelta(days=2)
        self.assertGreater(scored([("hf_upvotes",start,100),("hf_upvotes",END,115)])["score"],0)
        self.assertIsNone(scored([("hf_upvotes",start-timedelta(seconds=1),100),("hf_upvotes",END,115)]))

    def test_a_weak_second_source_adds_little_and_trivial_attention_is_unranked(self):
        start = END-timedelta(hours=20)
        votes = [("hf_upvotes",start,10),("hf_upvotes",END,60)]
        alone = scored(votes)
        one_star = scored(votes + [("github_stars/a/b",start,100),("github_stars/a/b",END,101)])
        many_stars = scored(votes + [("github_stars/a/b",start,100),("github_stars/a/b",END,400)])
        self.assertLess(one_star["score"] - alone["score"], 5)  # previously 12 points of bonus alone
        self.assertGreater(many_stars["score"] - alone["score"], 100*CFG["breadth_bonus"])
        self.assertIsNone(scored([("hf_upvotes",start,10),("hf_upvotes",END,11)]))

    def test_a_window_longer_than_the_observation_history_is_flagged(self):
        samples = {KEY: [("hf_upvotes",END-timedelta(days=2),5)]}
        board = leaderboard([], (samples, {}, {}), END, CFG)["windows"]
        self.assertEqual(board["48h"]["history"], dict(first_observation="2026-12-03", days=2, complete=True))
        self.assertEqual(board["7d"]["history"], dict(first_observation="2026-12-03", days=3, complete=False))
        with tempfile.TemporaryDirectory() as tmp:
            write_leaderboards(Path(tmp), leaderboard([], (samples, {}, {}), END, CFG), "")
            self.assertNotIn("Short history", (Path(tmp)/"leaderboard-48h.html").read_text())
            self.assertIn("this window currently reflects 3 of its 7 days",
                          (Path(tmp)/"leaderboard.html").read_text())
            self.assertNotIn("$history", (Path(tmp)/"leaderboard-14d-age-30.html").read_text())

    def test_only_new_increments_become_fresh(self):
        def series(vals):
            return [("hf_upvotes",END-timedelta(days=d),v) for d,v in vals]
        first=scored(series([(13,0),(12,1000),(0,1000)]),days=14)["score"]
        small=scored(series([(13,0),(12,1000),(0,1001)]),days=14)["score"]
        fresh=scored(series([(13,0),(12,0),(0,1000)]),days=14)["score"]
        self.assertLess(small,first*1.01)
        self.assertGreater(fresh,small*2)
        self.assertEqual(first,scored(series([(13,0),(12,1000),(5,100),(0,1000)]),days=14)["score"])

    def test_repeated_posts_and_correlated_citation_indexes(self):
        popular=post(likes=100000)
        baseline=scored(events=[popular],days=14)["score"]
        self.assertEqual(baseline,scored(events=[popular,popular,post("2",age=7,likes=1)],days=14)["score"])
        self.assertGreater(scored(events=[popular,post("2","b",likes=5)],days=14)["score"],baseline)
        series=[("openalex_citations",END-timedelta(days=1),1),("openalex_citations",END,10)]
        self.assertEqual(scored(series)["score"],scored(series+[("semantic_scholar_citations",t,v) for _,t,v in series])["score"])

    def test_verified_links_and_manuscript_identity(self):
        for url in ["https://arxiv.org/abs/2001.12345v2","https://doi.org/10.48550/arXiv.2001.12345",
                    "https://huggingface.co/papers/2001.12345"]:
            self.assertEqual(reference(url),KEY)
        for url in ["https://arxiv.org.evil.test/abs/2001.12345","https://arxiv.org@evil.test/abs/2001.12345",
                    "https://arxiv.org/abs/2001.12345/other"]:
            self.assertIsNone(reference(url))
        self.assertEqual(marked_links("See arXiv:2001.12345v2. https://other.test/arxiv:9999.99999"),["https://arxiv.org/abs/2001.12345"])
        self.assertEqual(marked_links("doi:10.1234/abcd"),["https://doi.org/10.1234/abcd"])
        self.assertTrue(repository_confirms("Paper https://arxiv.org/pdf/2001.12345v2.pdf","2001.12345","Short"))
        self.assertFalse(repository_confirms("Collection https://arxiv.org/abs/2001.12345 plus https://arxiv.org/abs/2012.22222","2001.12345","Short"))
        row=dict(canonical_id="doi:10.1234/own",arxiv_id="2001.12345",feed_identities=["doi:10.1234/own"],title="Shared title",authors=[],
                 sources=[],detail_page="papers/own.html",research_topics=["Agentic AI"],relevance_decision="relevant",
                 library_admission="review",relevance_score=80,scholarly_quality={"status":"not_assessed"})
        [entry]=feed_entries([[("agent_memory",row)]],{},attention_keys={KEY})
        self.assertEqual(entry["manuscript"],"https://doi.org/10.1234/own")
        self.assertFalse(entry["attention_eligible"])
        self.assertFalse(entry["passed"])

    def test_samples_preserve_intraday_history_and_exact_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            store=PaperStore(Path(tmp)/"s.db")
            with store._connect() as db:
                db.executescript(SCHEMA)
                for ago,value in [(49,15),(10,22),(1,25)]:
                    record(db,KEY,(END-timedelta(hours=ago)).isoformat(),{"hf_upvotes":value})
                record(db,KEY,(END-timedelta(hours=1)).isoformat(),{"hf_upvotes":25})
                snapshot=load_evidence(db,END)
            self.assertEqual(len(snapshot[0][KEY]),3)
            entries=[dict(title=f"Paper {i}",detail=f"{i}.html",original_publication="2026-11-01",topics=[],status="Discovered",
                          manuscript="https://arxiv.org/abs/2001.12345",attention_eligible=True,attention_keys=[KEY]) for i in range(24)]
            board=leaderboard(entries,snapshot,END,CFG)
            self.assertEqual(board["windows"]["48h"]["coverage"]["huggingface"]["sample_dates"],1)
            for w in board["windows"].values():
                self.assertEqual([p["rank"] for p in w["papers"]],list(range(1,21)))
                self.assertEqual(w["papers"][0]["status"],"Discovered")
                self.assertIn("Search X",w["papers"][0]["links"])
            write_leaderboards(Path(tmp),board,"")
            self.assertEqual(len(list(Path(tmp).glob("leaderboard*.html"))),9)

    def test_zero_match_queries_still_count_as_collection(self):
        runs={"bluesky":[(END-timedelta(days=i),"sampled",0,"No matching papers.") for i in range(6,-1,-1)]}
        window=leaderboard([],({}, {},runs),END,CFG)["windows"]["7d"]
        c=window["coverage"]["bluesky"]
        self.assertEqual((c["collection_dates"],c["sample_dates"],c["largest_gap_hours"]),(7,0,24))

    def test_social_discovery_hydrates_unknown_old_paper_and_survives_outage(self):
        class Public:
            def get_text(self,url,params=None,headers=None):
                if "huggingface.co" in url:return "[]"
                if "bsky" in url:raise ValueError("unavailable")
                if "algolia" in url:
                    return json.dumps({"hits":[dict(objectID="48",author="user",created_at=END.isoformat(),
                                            url="https://arxiv.org/abs/2001.12345",title="Announcement",points=8,num_comments=2)]})
                if "export.arxiv.org" in url:
                    return '<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>https://arxiv.org/abs/2001.12345</id><title>Distinctive research</title><published>2020-01-01T00:00:00Z</published><summary>A study.</summary></entry></feed>'
                raise AssertionError(url)
        screen=Mock()
        screen.classify.return_value=ClassificationResult(40,"maybe","",[],classifier="research")
        screen.broad_ai.return_value=True
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"s.db"
            for _ in range(2):
                result=collect_attention(path,observed=END,http=Public(),screen=screen)
            self.assertEqual(result["new_from_discussions"],0)
            self.assertEqual(result["sources"]["bluesky"]["status"],"unavailable")
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute("select broad_ai,published_date from papers").fetchone(),(1,"2020-01-01"))
                self.assertEqual(db.execute("select count(*) from attention_posts").fetchone()[0],1)
                self.assertEqual(db.execute("select count(*) from paper_quality_assessments").fetchone()[0],0)
