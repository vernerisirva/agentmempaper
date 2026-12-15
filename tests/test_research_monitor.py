import json
import os
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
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
from paper_scout.monitor import discovery_routes, run_monitor
from paper_scout.promotion_protocol import ASSESSMENT_VERSION, GATE_VERSION
from paper_scout.operational_run import select_operational_candidates
from paper_scout.research import SemanticScreen, settings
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
                if "known_error" in row:
                    # Documented in the fixture so that a fix shows up as a changed expectation.
                    self.assertEqual(result.decision, "relevant")
                elif "topic" in row or "topics" in row:
                    self.assertEqual(result.decision, "maybe" if "attention_only" in row else "relevant")
                    self.assertTrue(set(row.get("topics") or [row["topic"]]).issubset(result.tags))
                else:
                    self.assertNotEqual(result.decision, "relevant")
                popular = replace(paper, raw={"upvotes": 30000, "citationCount": 1000})
                self.assertEqual(result, screen.classify(popular))

    @unittest.skipUnless(os.getenv("PAPER_SCOUT_SCREEN_MODEL") or os.getenv("PAPER_SCOUT_VALIDATE_ENCODER"),
                         "needs pinned public embedding weights")
    def test_recall_on_two_complete_heldout_arxiv_days(self):
        # Every cs.AI/cs.CL/cs.LG/cs.MA submission of two days, labelled under
        # config/topic_rubric.md by two model families with disagreements adjudicated.
        # The heads never saw these days. Floors sit just under the recorded result.
        path = Path(__file__).parents[1] / "experiments/topic_screen/heldout.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        screen = SemanticScreen()
        truth = admitted = hits = core_truth = core_hits = 0
        core = {"Agentic AI", "Agentic memory", "Deep research", "Self-improving AI"}
        for row in rows:
            result = screen.classify(PaperCandidate(row["title"], [], row["abstract"], "arxiv", row["id"]))
            relevant = result.decision == "relevant"
            truth += bool(row["categories"])
            admitted += relevant
            hits += relevant and bool(row["categories"])
            core_truth += bool(core & set(row["categories"]))
            core_hits += relevant and bool(core & set(row["categories"]))
        self.assertEqual((len(rows), truth), (940, 368))
        self.assertGreaterEqual(hits / truth, 0.65)
        self.assertGreaterEqual(hits / admitted, 0.80)
        self.assertGreaterEqual(core_hits / core_truth, 0.78)

    @unittest.skipUnless(os.getenv("PAPER_SCOUT_SCREEN_MODEL") or os.getenv("PAPER_SCOUT_VALIDATE_ENCODER"),
                         "needs pinned public embedding weights")
    def test_heldout_unfamiliar_terminology(self):
        rows = json.loads((Path(__file__).parent / "fixtures/research_relevance_heldout.json").read_text())["examples"]
        screen = SemanticScreen()
        surfaced = labels = 0
        for row in rows:
            result = screen.classify(candidate(row))
            if row["expected_topics"]:
                surfaced += result.decision == "relevant"
                labels += len(set(row["expected_topics"]) & set(result.tags))
            else:
                self.assertNotEqual(result.decision, "relevant", row["title"])
        # Regression floors from the frozen baseline. Better recall is welcome.
        self.assertGreaterEqual(surfaced, 2)
        self.assertGreaterEqual(labels, 1)

    def test_arxiv_daily_windows_are_bounded_and_contiguous(self):
        end = date(2024, 3, 2)
        for days in (1, 7, 30):
            routes = [(label, fetch) for provider, label, fetch in discovery_routes(end, days, settings()["discovery"])
                      if provider == "arxiv"]
            self.assertEqual(len(routes), days)
            for offset, (label, fetch) in enumerate(routes):
                day = end - timedelta(days=offset)
                self.assertEqual(label, day.isoformat())
                self.assertEqual(fetch.args, (day, 250, 4))

    def test_requested_arxiv_uses_normal_topical_screen_outside_window(self):
        paper = PaperCandidate("Scaling and compression", ["A"], "Reconstruction fidelity",
                               "arxiv", "2602.09789", arxiv_id="2602.09789",
                               published_date="2026-02-10", publication_date_precision="day",
                               updated_date="2026-10-30")
        screen = Mock()
        screen.classify.return_value = ClassificationResult(
            97, "relevant", "Scaling", ["Foundational advances"], classifier="research")
        with tempfile.TemporaryDirectory() as tmp, patch(
                "paper_scout.monitor.ArxivFetcher.fetch_by_id", return_value=paper) as fetch:
            path = Path(tmp) / "monitor.db"
            daily = run_monitor(path, 30, screen=screen, observed=DAY,
                                routes=[("arxiv", "listing", lambda: (1, [paper]))])
            self.assertEqual(daily["unique"], 0)
            screen.classify.assert_not_called()
            for new in (1, 0):
                result = run_monitor(path, paper_id="arxiv:2602.09789", observed=DAY, screen=screen)
                self.assertTrue(result["ok"])
                self.assertEqual(result["new_library_papers"], new)
                fetch.assert_called_with("2602.09789")
                screen.classify.assert_called_with(paper)
            [saved] = _refresh_rule_classifications(_load_library_papers(path))
            self.assertEqual((saved.published_date, saved.research_topics, saved.quality_status),
                             ("2026-02-10", ["Foundational advances"], "not_assessed"))
            with PaperStore(path)._connect() as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM paper_quality_assessments").fetchone()[0], 0)
                self.assertEqual(db.execute("SELECT DISTINCT search_term FROM sightings").fetchone()[0],
                                 "arxiv:2602.09789")

    def test_requested_arxiv_fails_closed_before_assessment(self):
        paper = PaperCandidate("Example", ["A"], "Abstract", "arxiv", "2602.09789",
                               arxiv_id="2602.09789", published_date="2026-02-10",
                               publication_date_precision="day", updated_date="2026-10-30")
        screen = Mock()
        with tempfile.TemporaryDirectory() as tmp, patch("paper_scout.monitor.ArxivFetcher.fetch_by_id") as fetch:
            path = Path(tmp) / "monitor.db"
            for key in ("", "automatic", "arxiv:2602.09789 arxiv:2602.09790", "arxiv:2602.09789v4"):
                with self.assertRaises(ValueError):
                    run_monitor(path, paper_id=key, screen=screen)
            fetch.assert_not_called()
            for wrong in (None, replace(paper, arxiv_id="2602.11111"), replace(paper, abstract=""),
                          replace(paper, updated_date="2027-01-01")):
                fetch.return_value = wrong
                with self.assertRaises(ValueError):
                    run_monitor(path, paper_id="arxiv:2602.09789", screen=screen, observed=DAY)
            screen.classify.assert_not_called()
            fetch.return_value = paper
            screen.classify.return_value = ClassificationResult(5, "irrelevant", "Outside scope")
            self.assertFalse(run_monitor(path, paper_id="arxiv:2602.09789", screen=screen, observed=DAY)["ok"])
            self.assertEqual(PaperStore(path).paper_count(), 0)
            fetch.return_value = replace(paper, doi="10.1234/other")
            screen.classify.return_value = ClassificationResult(91, "relevant", "Scaling")
            self.assertFalse(run_monitor(path, paper_id="arxiv:2602.09789", screen=screen, observed=DAY)["ok"])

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
        encoder.encode.side_effect = lambda texts: np.zeros((len(texts), 256))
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

    def test_public_attention_admits_a_possible_match(self):
        maybe = ClassificationResult(70, "maybe", "Possible match", ["Agentic AI"], classifier="research")
        screen = Mock()
        screen.classify.return_value = maybe
        screen.broad_ai.return_value = False
        listed = [PaperCandidate(title, [], "An abstract.", "huggingface", key, arxiv_id=key,
                                 published_date="2026-11-20", raw={"upvotes": votes})
                  for title, key, votes in (("Voted", "2611.00002", 7), ("Unvoted", "2611.00003", 0))]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "monitor.db"
            report = run_monitor(path, 1, screen=screen, observed=DAY,
                                 routes=[("huggingface", "2026-11-20", lambda: (2, listed))])
            with PaperStore(path)._connect() as db:
                rows = db.execute("SELECT canonical_key, relevance_decision, relevance_reason FROM papers").fetchall()
        self.assertEqual([tuple(r)[:2] for r in rows], [("arxiv:2611.00002", "relevant")])
        self.assertIn("public attention", rows[0][2])
        self.assertEqual(report["new_relevant"], 1)

    def test_attention_is_read_from_both_observation_tables(self):
        import sqlite3
        from paper_scout.trending import attended_keys
        db = sqlite3.connect(":memory:")
        self.assertEqual(attended_keys(db), set())
        db.execute("CREATE TABLE popularity(canonical_key TEXT, signal TEXT, value INTEGER)")
        db.execute("CREATE TABLE attention_samples(canonical_key TEXT, signal TEXT, value INTEGER)")
        db.executemany("INSERT INTO popularity VALUES(?,?,?)",
                       [("old", "hf_upvotes", 3), ("ranked", "hf_rank", 4), ("zero", "openalex_citations", 0)])
        db.execute("INSERT INTO attention_samples VALUES('posted', 'bluesky_engagement', 2)")
        self.assertEqual(attended_keys(db), {"old", "posted"})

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
                other = replace(match, score=61, tags=["Agentic AI"])
                self.assertEqual(key, store.upsert_paper(second, other))
                store.upsert_paper(replace(hf, arxiv_id=hf.arxiv_id + "v3"), match)
                self.assertEqual(store.paper_count(), 1)
                self.assertIn("open_access", store.candidate_by_key(key).raw)
                # A legacy memory search classifies this paper differently.
                store.upsert_paper(hf, ClassificationResult(10, "irrelevant", "Memory screen"))
                [paper] = _refresh_rule_classifications(_load_library_papers(store.path))
                self.assertEqual((paper.decision, paper.score), ("relevant", 91))
                self.assertEqual(paper.research_topics, ["Agentic AI", "Self-improving AI"])
                store.upsert_paper(hf, ClassificationResult(71, "relevant", "Specialist topic", ["specialist"]))
                with PaperStore(store.path)._connect() as db:
                    tags, score = db.execute("SELECT tags_json, research_score FROM papers").fetchone()
                    self.assertEqual((json.loads(tags), score), (sorted([*paper.research_topics, "specialist"]), 91))

    def test_provider_order_keeps_all_positive_topics_in_the_run_audit(self):
        positive = ClassificationResult(85, "relevant", "fit", ["Self-improving AI"], classifier="research")
        first = candidate(FIXTURES[0])
        second = replace(first, source="openalex", abstract="A second provider abstract")
        matches = {first.abstract: positive, second.abstract: replace(positive, score=61, tags=["Agentic AI"])}
        for papers in ((first, second), (second, first)):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                screen = Mock()
                screen.classify.side_effect = lambda paper: matches[paper.abstract]
                routes = [(p.source, "test", lambda item=p: (1, [item])) for p in papers]
                run_monitor(root / "state.db", 7, screen=screen, observed=DAY, routes=routes, audit_path=root / "audit.json")
                [row] = json.loads((root / "audit.json").read_text())
                self.assertEqual((row["score"], row["topics"]), (85, ["Agentic AI", "Self-improving AI"]))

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

    def test_old_trending_work_can_compete_for_a_priority_turn(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = PaperStore(Path(tmp) / "papers.db")
            cfg = replace(load_config(track_id="agent_memory"), sqlite_path=store.path)
            keys = []
            for n in range(4):
                p = replace(candidate(FIXTURES[0]), title=f"Independent study {n}", arxiv_id=f"2611.1000{n}")
                keys.append(store.upsert_paper(p, ClassificationResult(85, "relevant", "fit")))
            with store._connect() as db:
                record(db, keys[-1], DAY.isoformat(), {"hf_rank": 1})
            papers = [replace(p, first_seen_at="2026-10-01") for p in sorted(
                      _load_library_papers(store.path), key=lambda p: p.canonical_id)]
            with patch("paper_scout.operational_run.ranked_candidates", return_value=(papers, DAY.isoformat())):
                order, _ = select_operational_candidates({"agent_memory": cfg}, DAY.isoformat())
            self.assertEqual(order[0].canonical_id, keys[0])
            self.assertEqual([(c.canonical_id, c.queue) for c in order if c.queue != "backlog"],
                             [(keys[-1], "trending")])
            self.assertEqual(len(set(c.canonical_id for c in order)), 4)

    def test_cited_paper_cannot_supply_a_feed_identifier(self):
        from paper_scout.site import _library_paper_to_json, _merge_two_papers
        with tempfile.TemporaryDirectory() as tmp:
            store = PaperStore(Path(tmp) / "papers.db")
            p = replace(candidate(FIXTURES[0]), source="openalex", arxiv_id=None, source_id="W123",
                        openalex_id="W123", raw={"reference": "https://arxiv.org/abs/2611.21885"})
            store.upsert_paper(p, ClassificationResult(91, "relevant", "test"))
            [first] = _load_library_papers(store.path)
            self.assertIsNone(first.arxiv_id)
            foreign = replace(first, canonical_id="arxiv:2611.21885", openalex_id=None,
                              arxiv_id="2611.21885", score=12, quality_verified_promotion=True,
                              quality_assessor_type="llm", quality_scope="full_text")
            merged = _merge_two_papers(first, foreign)
            self.assertFalse(merged.quality_verified_promotion)
            foreign_negative = replace(foreign, quality_status="insufficient", quality_assessed_at="2026-12-05",
                                       quality_promotion={"outcome":"success"})
            self.assertEqual(_merge_two_papers(first,foreign_negative).quality_status, first.quality_status)
            self.assertNotIn("arxiv:2611.21885", _library_paper_to_json(merged)["feed_identities"])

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
        row["research_topics"] = ["Agentic AI"]
        assessed["scholarly_quality"].update(verified_promotion=True, gate_version=GATE_VERSION,
            assessment_version=ASSESSMENT_VERSION, promotion={"outcome": "success"}, full_text_assessed=True)
        group = [("agent_memory", row), ("deep_research", assessed)]
        [entry] = feed_entries([group], {})
        self.assertTrue(entry["passed"])
        self.assertEqual(entry["detail"], "deep-research/papers/result.html")
        self.assertEqual(entry["trend"], {})
        revised = dict(assessed, assessment_earlier_revision=True)
        [updated] = feed_entries([[("agent_memory", row), ("deep_research", revised)]], {})
        self.assertEqual(updated["status_key"], "revised")
        self.assertFalse(updated["passed"])
        baseline = assessed["scholarly_quality"]
        for change in ({"verified_promotion": False}, {"verified_promotion": "true"}, {"gate_version": "scientific-gate-v1"},
                       {"assessment_version": None}, {"assessment_scope": "metadata_only"}, {"full_text_assessed": False},
                       {"assessor_type": "manual_override"}, {"manual_override": True}, {"promotion": {}},
                       {"promotion": {"outcome": "transport_failure"}}, {"assessed_at": None}):
            with self.subTest(change):
                bad = dict(assessed, assessment_label="Passed AI screen", scholarly_quality={**baseline, **change})
                [entry] = feed_entries([[("agent_memory", row), ("deep_research", bad)]], {})
                self.assertFalse(entry["passed"])
                self.assertNotEqual(entry["status"], "Passed AI screen")
                self.assertIsNone(entry["quality"])
        extra = dict(row, research_topics=["Self-improving AI"])
        [entry] = feed_entries([group + [("engram", extra)]], {})
        self.assertEqual(entry["topics"], ["Agentic AI", "Self-improving AI"])
        assessed["scholarly_quality"]["suppressed"] = True
        self.assertEqual(feed_entries([group], {}), [])
