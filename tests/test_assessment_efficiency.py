"""Regression checks for the production assessment transport and acquisition walk."""
from dataclasses import replace
from io import BytesIO
import json
import unittest
from unittest.mock import Mock, patch

from paper_scout.config import load_config
from paper_scout.evidence_context import build_evidence_context
from paper_scout.full_text import _download_pdf, arxiv_pdf_key, ManuscriptTooLarge
from paper_scout.models import ClassificationResult
from paper_scout.operational_preflight import RunBudget
from paper_scout.promotion_gate import _wire_coverage, request_payload, RoleSettings
from paper_scout.promotion_protocol import ADJUDICATOR_MODEL, PRIMARY_MODEL, schema, validate_receipt
from paper_scout.quality_service import assess_and_store_candidate
from test_conditional_adjudication import gate, RoleModels, roundtrip
from test_promotion_gate import fixture


class TransportTest(unittest.TestCase):
    def test_roundtrip_preserves_every_section_and_blind_context(self):
        _, _, selected, seed = fixture()
        context = build_evidence_context(seed.canonical_id, selected)
        coverage = selected.coverage
        expected = dict(canonical_id=context.canonical_id, source_content_hash=context.source_hash,
                        context_id=context.context_id, coverage=coverage, manuscript=context.text)
        original = json.dumps(expected, ensure_ascii=False)
        primary = RoleSettings("google", PRIMARY_MODEL, "", "")
        self.assertEqual(request_payload("primary", primary, context, coverage)["messages"][1]["content"],
                         original)
        for retry in (True, False):
            settings = RoleSettings("openrouter", ADJUDICATOR_MODEL, "", "")
            payload = request_payload("adjudicator", settings, context, coverage, retry=retry)
            self.assertEqual(payload["response_format"]["json_schema"]["schema"], schema("adjudicator"))
            wire = payload["messages"][1]["content"]
            self.assertLess(len(wire), len(original))
            decoded = json.loads(wire)
            for name in ("sections", "selected_sections"):
                table = decoded["coverage"][name]
                self.assertIsInstance(table, dict)
                decoded["coverage"][name] = [
                    dict(zip(table["columns"], row, strict=True)) for row in table["rows"]]
            self.assertEqual(decoded, expected)
            self.assertEqual(json.dumps(expected, ensure_ascii=False), original)

    def test_irregular_metadata_is_never_projected_onto_first_row(self):
        for rows in ([], [{}], [{"a": 1}, {"b": 2}], [{"a": True}, None],
                     [{"a": 1, "b": 2}, {"b": 2, "a": 1}]):
            self.assertEqual(_wire_coverage({"sections": rows}), {"sections": rows})

    def test_timing_is_aggregate_only_and_excludes_reused_primary(self):
        budget = RunBudget()
        models = RoleModels("pass", "pass")
        with patch("paper_scout.promotion_gate.monotonic", side_effect=[3, 5]):
            result = gate(models, budget=budget)
        validate_receipt(roundtrip(result))
        row, = budget.to_dict()["router_responses"].values()
        self.assertEqual((row["calls"], row["success"], row["elapsed_ms"]), (1, 1, 2000))
        self.assertEqual(row["known_cost_usd"], .001)
        self.assertNotIn("elapsed_ms", json.dumps(result.execution))
        budget.record_router_response({"openrouter_provider": "private name",
            "status": "contract_failure", "usage": {"cached_prompt_tokens": 10}}, 1)
        self.assertNotIn("private name", json.dumps(budget.to_dict()))
        self.assertEqual(budget.router_responses["other"]["contract_failures"], 1)
        self.assertEqual(budget.router_responses["other"]["unpriced"], 1)
        self.assertEqual(budget.router_responses["other"]["cached_prompt_tokens"], 10)

    def test_inworld_has_a_separate_bucket_without_exposing_arbitrary_names(self):
        budget = RunBudget()
        for provider in ("Inworld", "Inworld/private"):
            budget.record_router_response({"openrouter_provider": provider,
                "status": "success", "usage": {"cost_usd": .05}}, 1)
        rows = budget.to_dict()["router_responses"]
        self.assertEqual(set(rows), {"Inworld", "other"})
        self.assertEqual(rows["Inworld"]["known_cost_usd"], .05)
        self.assertEqual(rows["other"]["calls"], 1)
        self.assertEqual(budget.remaining_usd, 3.00)

    def test_anomalous_charge_stays_visible_without_changing_guard(self):
        budget = RunBudget()
        for value in (3.01, float("nan"), -1, True):
            budget.record_router_response({"usage": {"cost_usd": value}}, 0)
        row = budget.router_responses["unattributed"]
        self.assertEqual(row["known_cost_usd"], 3.01)
        self.assertEqual(row["unpriced"], 3)
        self.assertEqual(budget.remaining_usd, 3.00)


class AcquisitionTest(unittest.TestCase):
    def test_both_header_and_stream_limits_have_the_same_typed_failure(self):
        for size in (None, "1048577"):
            response = BytesIO(b"a" * 1048577)
            response.headers = {"Content-Length": size}
            with patch("paper_scout.full_text.build_opener") as opener:
                opener.return_value.open.return_value = response
                with self.assertRaises(ManuscriptTooLarge):
                    _download_pdf("https://arxiv.org/pdf/2612.11111", 10, 1)

    def test_only_exact_same_version_is_deduplicated(self):
        url = "https://arxiv.org/pdf/2612.11111v2"
        self.assertEqual(arxiv_pdf_key(url), arxiv_pdf_key(url + ".pdf"))
        self.assertNotEqual(arxiv_pdf_key(url), arxiv_pdf_key(url[:-1] + "1"))
        for other in (url + "?a=2", url + "/extra", url.replace("arxiv.org", "example.org")):
            self.assertIsNone(arxiv_pdf_key(other))

    def test_skip_alias_on_oversize_only_keep_distinct_fallback(self):
        candidate = replace(fixture()[0], arxiv_id="2612.11111",
                            raw={"openAccessPdf": {"url": "https://example.org/paper.pdf"}})
        config = load_config(track_id="agent_memory").quality
        store = Mock()
        store.get_current_quality_assessment.return_value = None
        for error, alias in ((ManuscriptTooLarge(), False), (TimeoutError(), True),
                             (ValueError("not a PDF"), True)):
            with patch("paper_scout.quality_service.fetch_and_extract_pdf", side_effect=error) as fetch, \
                 patch("paper_scout.quality_service.select_assessment_text", side_effect=StopIteration):
                with self.assertRaises(StopIteration):
                    assess_and_store_candidate(config, store, candidate, "fixture",
                                               ClassificationResult(99, "relevant", "test"))
                url = "https://arxiv.org/pdf/2612.11111"
                self.assertEqual([a.args[0] for a in fetch.call_args_list],
                                 [url] + ([url + ".pdf"] if alias else []) + ["https://example.org/paper.pdf"])
