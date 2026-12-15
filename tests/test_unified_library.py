import os
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path

from paper_scout.config import ACTIVE_TRACKS, load_config
from paper_scout.feed import STATUS, assessment_status, consolidate, feed_entries
from paper_scout.models import PaperCandidate
from paper_scout.monitor import run_monitor
from paper_scout.operational_eligibility import retry_state
from paper_scout.promotion_protocol import ASSESSMENT_VERSION, PRIMARY_MODEL, ADJUDICATOR_MODEL
from paper_scout.research import REVISION, SemanticScreen, settings
from paper_scout.state import PaperStore
from paper_scout.trending import trending_scores


class UnifiedLibraryTests(unittest.TestCase):
    def test_only_the_actual_queue_receives_a_queue_label(self):
        blank = {"status": "not_assessed"}
        tech = {"status": "uncertain", "promotion": {"outcome": "protocol_failure"}}
        self.assertEqual(assessment_status(blank, [])[0], "discovered")
        self.assertEqual(assessment_status(blank, [{"queued": True}])[0], "queued")
        self.assertEqual(assessment_status(tech, [{"queued": True, "retry": "retry_eligible"}]),
                         ("queued", "Eligible for a technical retry"))
        for state, reason in [("retry_cooldown", "cooldown"), ("retry_budget_exhausted", "exhausted")]:
            status, detail = assessment_status(tech, [{"retry": state}])
            self.assertEqual(status, "unavailable")
            self.assertIn(reason, detail)
        scientific = dict(assessed_at="2026-12-01", assessor_type="llm", assessment_scope="full_text",
                          full_text_assessed=True, promotion={"outcome": "scientific"})
        for quality, state in [("uncertain", "inconclusive"), ("insufficient","insufficient")]:
            self.assertEqual(assessment_status(dict(scientific, status=quality), [{"queued":True}])[0], state)
        self.assertFalse(retry_state("x",[dict(scientific,quality_status="not_assessed",
                                               execution={"outcome":"unrecognized"})]).completed)
        self.assertEqual(assessment_status(blank, [{"retry": "interrupted_batch"}])[0], "held")
        self.assertEqual(assessment_status(dict(scientific, status="pass"), [])[0], "historical")
        self.assertEqual(assessment_status(blank, [{"queued": True, "retry": "adjudication_deferred"}]),
                         ("queued", "Awaiting second AI review"))
        self.assertEqual(set(STATUS), {"queued", "discovered", "inconclusive", "insufficient",
                                       "historical", "screened", "unavailable", "held", "revised"})

    def test_redirects_keep_detail_and_archive_urls(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for section in ("deep-research", "engram", "computer-vision"):
                path = root / section
                (path/"papers").mkdir(parents=True)
                for file in ("index.html", "papers/paper.html", "archive.html"):
                    (path/file).write_text('<nav class="top-nav">Old nav</nav><p>Original citation</p>')
            consolidate(root, [])
            self.assertIn('category=Deep+research', (root/'deep-research/index.html').read_text())
            self.assertIn('category=Agentic+memory', (root/'engram/index.html').read_text())
            self.assertIn('url=archive.html', (root/'computer-vision/index.html').read_text())
            for file, target in [('computer-vision/papers/paper.html','../../index.html'),
                                 ('engram/archive.html','../index.html')]:
                self.assertIn(target,(root/file).read_text())
                self.assertIn("Original citation",(root/file).read_text())

    def test_active_tracks_all_use_the_pinned_manuscript_protocol(self):
        self.assertEqual((PRIMARY_MODEL,ADJUDICATOR_MODEL),("gemini-3.8-flash","deepseek/deepseek-v4-pro-0813"))
        self.assertEqual(REVISION, "bf8b056651a2c21b8d2565580b8569da283cab23")
        self.assertEqual(len(settings()["topics"]),8)
        for track in ACTIVE_TRACKS:
            config = load_config(track_id=track)
            self.assertEqual(config.quality.assessment.version, ASSESSMENT_VERSION)
            self.assertTrue(config.quality.full_text.enabled)
            self.assertEqual(config.quality.mode,"auto")

    @unittest.skipUnless(os.getenv("PAPER_SCOUT_SCREEN_MODEL") or os.getenv("PAPER_SCOUT_VALIDATE_ENCODER"),
                         "needs pinned embedding weights")
    def test_broad_trending_discovery_does_not_require_a_specialist_match(self):
        screen = SemanticScreen()
        def candidate(key,title,abstract):
            return PaperCandidate(title, [], abstract, "huggingface", key, arxiv_id=key, raw={"upvotes":18})
        broad = candidate("2607.01230", "Mapping the multilingual geometry of language models",
                          "We probe representations and predict cross-lingual generalization in pretrained foundation language models across 80 languages.")
        training = candidate("2607.01231", "Sparse experts for long-context language model pretraining",
                             "A new routing objective balances experts and lowers pretraining cost while improving language modeling on held-out corpora.")
        distill = candidate("2607.01233","Distilling deliberation on the learner’s own trajectories",
                            "A language model learns a stronger teacher's reasoning policy from feedback on its own sampled outputs, improving held-out mathematical reasoning.")
        vision = candidate("2607.01232", "High-resolution tracking and segmentation of road users",
                           "Our visual detector improves bounding-box and pixel mask precision in vehicle imagery.")
        classroom = candidate("education", "Language model assisted training for second-language learners",
                              "University students practice English through chatbot tutoring. We evaluate a teaching curriculum and student learning outcomes.")
        # Known false positive of the trained screen: "training", "curriculum" and "language
        # model" outweigh the educational setting. Recorded so that a fix changes this line;
        # the held-out arXiv days in tests/test_research_monitor.py bound the overall rate.
        self.assertEqual(screen.classify(classroom).tags, ["LLM training and reasoning"])
        self.assertFalse(screen.broad_ai(classroom))
        self.assertNotEqual(screen.classify(broad).decision, "relevant")
        self.assertTrue(screen.broad_ai(broad))
        self.assertIn("LLM training and reasoning", screen.classify(training).tags)
        self.assertTrue({"Reinforcement learning","LLM training and reasoning"} <= set(screen.classify(distill).tags))
        with tempfile.TemporaryDirectory() as temp:
            now = datetime.now(UTC)
            state = Path(temp)/"root.db"
            run_monitor(state, 1, observed=now, screen=screen,
                        routes=[("huggingface", "trending", lambda:(3,[broad,training,vision]))])
            store = PaperStore(state)
            with store._connect() as db:
                broad_keys = {r[0] for r in db.execute("SELECT canonical_key FROM papers WHERE broad_ai=1")}
                trends = trending_scores(db,now.date())
                self.assertEqual(db.execute("SELECT COUNT(*) FROM paper_quality_assessments").fetchone()[0],0)
            self.assertEqual(broad_keys,{"arxiv:2607.01230","arxiv:2607.01231"})
            row = dict(canonical_id="arxiv:2607.01230",title=broad.title,authors=[],sources=["huggingface"],
                       relevance_decision="maybe",library_admission="not_surfaced",relevance_score=40,
                       detail_page="papers/broad.html",scholarly_quality={"status":"not_assessed"})
            [entry] = feed_entries([[("agent_memory",row)]], trends, {}, broad_keys)
            self.assertTrue(entry["trending_view"])
            self.assertEqual((entry["topics"],entry["status"]),([], "Discovered"))
