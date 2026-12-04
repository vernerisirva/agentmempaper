import json
import os
from dataclasses import replace
from datetime import UTC, date, datetime
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

import numpy as np

from paper_scout.config import load_config
from paper_scout.feed import feed_entries, grouped_exports
from paper_scout.fetchers.huggingface import DailyPapers
from paper_scout.fetchers.openalex import parse_openalex_works
from paper_scout.http import HttpRequestError
from paper_scout.models import ClassificationResult, PaperCandidate
from paper_scout.monitor import run_monitor
from paper_scout.operational_run import select_operational_candidates
from paper_scout.research import SemanticScreen
from paper_scout.runtime_snapshot import STATE_PATHS, pack_snapshot, restore_snapshot
from paper_scout.site import _load_library_papers, _refresh_rule_classifications
from paper_scout.state import PaperStore
from paper_scout.trending import record, trending_scores


FIXTURES = json.loads((Path(__file__).parent / "fixtures/research_relevance.json").read_text())
DAY = datetime(2026, 11, 20, 12, tzinfo=UTC)


def candidate(row):
    return PaperCandidate(row["title"], [], row["abstract"], "huggingface", row.get("arxiv", "fixture"),
                          arxiv_id=row.get("arxiv"), published_date="2026-11-16")


class ResearchMonitoringTests(unittest.TestCase):
    @unittest.skipUnless(os.getenv("PAPER_SCOUT_SCREEN_MODEL") or os.getenv("PAPER_SCOUT_VALIDATE_ENCODER"),
                         "needs pinned public embedding weights")
    def test_pinned_semantic_screen(self):
        screen = SemanticScreen()
        for row in FIXTURES:
            with self.subTest(row["title"]):
                paper = candidate(row)
                result = screen.classify(paper)
                if "topic" in row or "topics" in row:
                    self.assertEqual(result.decision, "relevant")
                    self.assertTrue(set(row.get("topics") or [row["topic"]]).issubset(result.tags))
                else:
                    self.assertNotEqual(result.decision, "relevant")
                popular = replace(paper, raw={"upvotes": 30000, "citationCount": 1000})
                self.assertEqual(result, screen.classify(popular))

    def test_daily_route_discovers_self_edits_and_survives_another_provider_outage(self):
        http = Mock()
        item = {"id": "2611.21885v3", "title": FIXTURES[0]["title"], "summary": FIXTURES[0]["abstract"],
                "publishedAt": "2026-11-16", "submittedOnDailyAt": "2026-11-20", "upvotes": 5}
        http.get_text.return_value = json.dumps([
            {"paper": {**item, "id": "2611.00001", "submittedOnDailyAt": "2026-10-01"}}, {"paper": item}])
        api = DailyPapers(http)
        listed = lambda: api.listing({"sort": "trending", "limit": 50}, date(2026, 11, 14), DAY.date())
        offline = Mock(side_effect=HttpRequestError("http", "test", "unavailable"))
        # No model download in the offline test. This forces the short-metadata path.
        encoder = Mock()
        encoder.encode.side_effect = lambda texts: np.zeros((len(texts), 2))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "monitor.db"
            for _ in range(2):
                report = run_monitor(path, 7, screen=SemanticScreen(encoder), observed=DAY,
                    routes=[("arxiv", "category_sweep", offline), ("huggingface", "trending", listed)])
            self.assertTrue(report["ok"])
            self.assertEqual(report["queries"][0]["error"], "http")
            self.assertEqual(report["new_relevant"], 0)
            store = PaperStore(path)
            self.assertEqual(store.paper_count(), 1)
            with store._connect() as db:
                rows = db.execute("SELECT signal,value FROM popularity").fetchall()
                self.assertEqual(dict(rows), {"hf_upvotes": 5, "hf_rank": 2})
                self.assertEqual(db.execute("SELECT COUNT(*) FROM paper_quality_assessments").fetchone()[0], 0)
            [paper] = _refresh_rule_classifications(_load_library_papers(path))
            self.assertEqual((paper.decision, paper.research_topics, paper.quality_status),
                             ("relevant", ["Self-improving AI"], "not_assessed"))
            self.assertGreaterEqual(paper.score, 85)

    def test_provider_aliases_and_manuscript_provenance(self):
        hf = candidate(FIXTURES[0])
        oa = parse_openalex_works(json.dumps({"results": [{"id": "https://openalex.org/W123",
            "title": hf.title, "doi": "https://doi.org/10.48550/arXiv.2611.21885",
            "publication_date": hf.published_date, "open_access": {"oa_url": "https://example.test/full"}}]}))[0]
        match = ClassificationResult(91, "relevant", "Topical fit", ["Self-improving AI"], classifier="research")
        for first, second in [(hf, oa), (oa, hf)]:
            with self.subTest(first.source), tempfile.TemporaryDirectory() as tmp:
                store = PaperStore(Path(tmp) / "papers.db")
                key = store.upsert_paper(first, match)
                self.assertEqual(key, store.upsert_paper(second, match))
                store.upsert_paper(replace(hf, arxiv_id=hf.arxiv_id + "v3"), match)
                self.assertEqual(store.paper_count(), 1)
                self.assertIn("open_access", store.candidate_by_key(key).raw)
                # A legacy memory search classifies this paper differently.
                store.upsert_paper(hf, ClassificationResult(10, "irrelevant", "Memory screen"))
                [paper] = _refresh_rule_classifications(_load_library_papers(store.path))
                self.assertEqual((paper.decision, paper.score), ("relevant", 91))

    def test_signal_history_decays_and_survives_a_snapshot_with_archived_cv(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in STATE_PATHS:
                store = PaperStore(root / name)
                key = store.upsert_paper(candidate(FIXTURES[0]), ClassificationResult(90, "relevant", "fixture"))
            store = PaperStore(root / STATE_PATHS[0])
            with store._connect() as db:
                self.assertEqual(trending_scores(db, DAY.date()), {})
                record(db, key, "2026-11-18T12:00:00Z", {"openalex_citations": 2})
                self.assertEqual(trending_scores(db, DAY.date()), {})
                record(db, key, "2026-11-20T12:00:00Z", {"openalex_citations": 6, "hf_upvotes": 8})
                result = trending_scores(db, DAY.date())[key]
                self.assertGreater(result["contributions"]["citation_growth"], 0)
                self.assertLess(trending_scores(db, date(2026, 11, 27))[key]["score"], result["score"])
            archive = root / "snapshot.tar.gz"
            pack_snapshot(archive, root)
            restored = root / "restored"
            restore_snapshot(archive, restored)
            self.assertEqual((root / STATE_PATHS[-1]).read_bytes(), (restored / STATE_PATHS[-1]).read_bytes())
            with PaperStore(restored / STATE_PATHS[0])._connect() as db:
                self.assertEqual(trending_scores(db, DAY.date())[key], result)

    def test_trending_follows_the_oldest_reserved_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = PaperStore(Path(tmp) / "papers.db")
            cfg = replace(load_config(track_id="agent_memory"), sqlite_path=store.path)
            keys = []
            for n in range(3):
                p = replace(candidate(FIXTURES[0]), title="Independent manuscript " + str(n),
                            arxiv_id=f"2611.1000{n}", source_id=str(n))
                keys.append(store.upsert_paper(p, ClassificationResult(90, "relevant", "fit")))
            with store._connect() as db:
                record(db, keys[2], DAY.isoformat(), {"hf_rank": 1})
            papers = _load_library_papers(store.path)
            papers = [replace(p, first_seen_at="2026-11-20" if p.canonical_id != keys[0] else "2026-11-01")
                      for p in sorted(papers, key=lambda p: p.canonical_id)]
            with patch("paper_scout.operational_run.ranked_candidates", return_value=(papers, "2026-11-20")):
                order, _ = select_operational_candidates({"agent_memory": cfg}, DAY.isoformat())
            self.assertEqual([(c.canonical_id, c.queue) for c in order],
                             [(keys[0], "backlog"), (keys[2], "recent"), (keys[1], "recent")])

    def test_a_shared_title_cannot_transfer_an_unrelated_promotion(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for directory, key in [("", "arxiv:2611.00001"), ("engram", "arxiv:2611.00002")]:
                path = root / directory / "data/papers.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps([{"canonical_id": key, "title": "Identical but unrelated manuscripts"}]))
            self.assertEqual(len(grouped_exports(root, allow_partial=True)), 2)

    def test_cross_track_quality_and_suppression(self):
        row = dict(canonical_id="arxiv:2611.12345", title="Research result", authors=[], sources=["arxiv"],
                   relevance_decision="relevant", library_admission="review", relevance_score=88,
                   detail_page="papers/result.html", scholarly_quality={"status": "not_assessed"})
        assessed = dict(row, relevance_decision="maybe", scholarly_quality={"status": "pass",
                        "assessed_at": "2026-11-13", "assessment_scope": "full_text", "assessor_type": "llm"})
        group = [("agent_memory", row), ("deep_research", assessed)]
        [entry] = feed_entries([group], {})
        self.assertTrue(entry["passed"])
        self.assertEqual(entry["detail"], "deep-research/papers/result.html")
        self.assertEqual(entry["trend"], {})
        assessed["scholarly_quality"]["suppressed"] = True
        self.assertEqual(feed_entries([group], {}), [])
