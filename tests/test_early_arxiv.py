"""A dated listing can lag a current arXiv search even when the API returned a complete paper."""
from dataclasses import replace
from datetime import datetime, UTC, timedelta
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from paper_scout import cli, early_arxiv, research
from paper_scout.config import ScoutConfig, DiscoveryQuery
from paper_scout.fetchers.arxiv import parse_arxiv_feed
from paper_scout.models import ClassificationResult
from paper_scout.operational_preflight import RunBudget
from paper_scout.operational_run import OperationalMetrics, select_operational_candidates
from paper_scout.scout import run_scout
from paper_scout.site import _load_library_papers, _refresh_rule_classifications
from paper_scout.state import PaperStore


YES = ClassificationResult(91, "relevant", "In scope", ["Agentic AI"], classifier="research")
NO = ClassificationResult(2, "irrelevant", "Outside this specialist track")


class EarlyListingTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        self.cfg = ScoutConfig(terms=["agent"], discovery_queries={"arxiv": (DiscoveryQuery("agent"),)},
                               query_budgets={"arxiv": 1}, sqlite_path=root/"papers.db",
                               digest_dir=root/"digests", report_dir=root/"reports", relevance_llm_enabled=False)
        self.db = PaperStore(self.cfg.sqlite_path)
        self.day = datetime.now(UTC).date()
        self.paper, = parse_arxiv_feed(f"""<feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <id>https://arxiv.org/abs/2612.11111v1</id><category term="cs.RO"/><category term="cs.AI"/>
          <title>Evaluating tools for online interaction</title><author><name>Test</name></author>
          <published>{self.day}T00:00:00Z</published><updated>{self.day}T00:00:00Z</updated>
          <summary>Evaluation of interactive systems.</summary></entry></feed>""")
        self.notify = Mock(return_value=True)
        self.loader = self.enterContext(patch.object(research, "load_encoder"))
        self.screen = self.enterContext(patch.object(research, "SemanticScreen")).return_value
        self.screen.classify.return_value = YES
        self.rules = self.enterContext(patch("paper_scout.scout.classify_with_rules", return_value=NO))

    def collect(self, *, enabled=True, track="agent_memory"):
        fetcher = Mock(spec=["source", "search"], source="arxiv")
        fetcher.search.return_value = [self.paper, self.paper]
        result = run_scout(replace(self.cfg, track_id=track), fetchers=[fetcher], digest_date=str(self.day),
                           notifier=self.notify, no_llm=True, early_listing=enabled)
        fetcher.search.assert_called_once()
        return json.loads((self.cfg.report_dir/f"discovery-run-{result.run_id}.json").read_text())

    def library(self):
        return _refresh_rule_classifications(_load_library_papers(self.cfg.sqlite_path))

    def test_atom_category_and_exact_identity_are_required_within_the_monitor_window(self):
        self.assertTrue(early_arxiv.in_window(self.paper, self.day, 7))
        for change in (dict(arxiv_categories=()), dict(arxiv_categories=("cs.RO",)),
                       dict(source="openalex"), dict(source_id="2612.11112"), dict(raw={}),
                       dict(url="https://arxiv.org/abs/2612.11111v2"),
                       dict(url="https://arxiv.org/abs/2612.11112"), dict(abstract=""), dict(authors=[]),
                       dict(updated_date=str(self.day+timedelta(days=1))), dict(published_date="2026-02-31"),
                       dict(published_date=str(self.day-timedelta(days=7))), dict(publication_date_precision="month")):
            with self.subTest(change=change):
                self.assertFalse(early_arxiv.in_window(replace(self.paper, **change), self.day, 7))

    def test_positive_enters_the_existing_screen_without_extra_digest_or_day_coverage(self):
        first = self.collect()
        self.assertEqual(first["early_arxiv"], {"screened": 1, "relevant": 1})
        self.assertFalse(first["coverage_complete"])
        self.assertEqual(self.collect()["early_arxiv"]["screened"], 0)
        self.loader.assert_called_once_with(local_only=True)
        self.screen.classify.assert_called_once()
        self.notify.assert_not_called()
        item, = self.library()
        self.assertEqual((item.decision, item.research_topics, item.research_score), ("relevant", YES.tags, 91))
        with self.db._connect() as db:
            self.assertEqual(tuple(db.execute("SELECT relevance_decision,research_topics FROM papers").fetchone()),
                             ("irrelevant", None))
            for table in ("notifications", "paper_quality_assessments"):
                self.assertEqual(db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0], 0)
        # A second scientific topical screen still decides admission using the normal configuration.
        with patch("paper_scout.operational_run.SemanticScreen") as classifier:
            for match, n in [(NO, 0), (YES, 1)]:
                classifier.return_value.classify.return_value = match
                chosen, _ = select_operational_candidates({"agent_memory": self.cfg}, self.day.isoformat(),
                                                          screen_automatic=True)
                self.assertEqual(len(chosen), n)

    def test_nominated_positive_reaches_normal_acquisition_only_with_valid_signature(self):
        self.collect()
        key = "arxiv:" + self.paper.arxiv_id
        self.assertEqual(self.db.quality_candidates(paper_id=key), [])
        self.assertEqual(self.db.quality_candidates(early_listing=True), [])
        assessment = replace(self.cfg.quality.assessment, assess_maybe_relevant=False)
        quality = replace(self.cfg.quality, enabled=True, assessment=assessment)
        configs = {"agent_memory": replace(self.cfg, quality=quality)}
        with patch("paper_scout.operational_run.SemanticScreen") as classifier:
            classifier.return_value.classify.return_value = YES
            chosen, summaries = select_operational_candidates(configs, self.day.isoformat(), screen_automatic=True)
        self.assertEqual([x.canonical_id for x in chosen], [key])
        budget, metrics = RunBudget(), OperationalMetrics()
        with patch("paper_scout.manuscript_access._read", side_effect=OSError) as acquire, \
                patch("paper_scout.quality_service.credential_preflight", return_value=Mock(
                    ok=False, reason="offline", missing_roles=[])), \
                patch("paper_scout.quality_service.assess_with_optional_quality_llm") as infer:
            cli._assess_selected(chosen, configs, budget, metrics, summaries)
            acquire.assert_called_once()
            self.assertEqual(acquire.call_args.args[0], "https://arxiv.org/pdf/2612.11111v1")
            infer.assert_not_called()
        self.assertEqual(metrics.nominees_missing_from_store, 0)
        self.assertEqual(metrics.credential_skipped, 1)
        self.assertEqual(budget.assessed_per_track, {})
        self.assertEqual(self.db.quality_candidates(paper_id=key), [])
        with patch.object(research, "screen_version", return_value=b"different"):
            self.assertEqual(self.db.quality_candidates(paper_id=key, early_listing=True), [])

    def test_specialist_maybe_is_relevant_only_for_the_exact_nominated_match(self):
        self.rules.return_value = replace(NO, decision="maybe")
        self.collect()
        key = "arxiv:" + self.paper.arxiv_id
        self.assertEqual(self.db.quality_candidates(paper_id=key)[0][2], "maybe")
        self.assertEqual(self.db.quality_candidates(paper_id=key, early_listing=True)[0][2], "relevant")
        self.assertEqual(self.db.quality_candidates(paper_id="arxiv:2612.11112", early_listing=True), [])

    def test_updates_and_classifier_changes_retire_stale_matches(self):
        self.collect()
        with patch.object(research, "screen_version", return_value=b"different"):
            self.assertEqual(self.library(), [])
        self.db.upsert_paper(replace(self.paper, abstract="A changed abstract."), NO)
        self.assertEqual(self.library(), [])

    def test_later_normal_monitor_replaces_early_match(self):
        self.collect()
        self.db.upsert_paper(self.paper, replace(YES, score=75, tags=["Language models"]))
        item, = self.library()
        self.assertEqual((item.research_topics, item.research_score), (["Language models"], 75))

    def test_previous_topic_paper_and_notifications_remain_ordinary(self):
        self.db.upsert_paper(self.paper, YES)
        self.collect()
        self.collect()
        self.loader.assert_not_called()
        self.notify.assert_called_once()
        item, = self.library()
        self.assertEqual(item.research_topics, YES.tags)

    def test_other_tracks_and_non_scheduled_invocations_do_not_screen(self):
        self.assertNotIn("early_arxiv", self.collect(track="engram"))
        self.assertNotIn("early_arxiv", self.collect(enabled=False))
        self.loader.assert_not_called()

    def test_incomplete_classifier_or_maybe_does_not_change_the_library(self):
        self.screen.classify.return_value = replace(YES, decision="maybe")
        self.assertEqual(self.collect()["early_arxiv"]["relevant"], 0)
        self.assertFalse(self.library())

    def test_cache_miss_does_not_break_discovery_or_request_inference(self):
        self.loader.side_effect = OSError("no local model")
        self.assertEqual(self.collect()["early_arxiv"], {"unavailable": True})
        self.assertEqual(self.db.paper_count(), 1)
        self.notify.assert_not_called()
        self.assertFalse(self.library())
