"""Frozen development and synthetic responses only. No external provider access."""
from copy import deepcopy
from dataclasses import replace
import json
import os
import unittest
from unittest.mock import MagicMock, patch

from experiments.selective_validation import criteria, replay
from paper_scout import selective as policy
from paper_scout.evidence_context import build_evidence_context, digest
from paper_scout.promotion_protocol import PRIMARY_MODEL, ADJUDICATOR_MODEL, FIELDS, canonical_json
from paper_scout.provider_budget import MINI
from test_promotion_gate import fixture, INDEPENDENT


class ShadowTests(unittest.TestCase):
    def setUp(self):
        flag = patch.dict(os.environ, {policy.FLAG: policy.VERSION})
        flag.start()
        self.addCleanup(flag.stop)
        text = fixture()[2]
        self.ctx = build_evidence_context("fixture", text)
        self.coverage = {**text.coverage, **self.ctx.metadata()}
        self.ids = [b.evidence_id for b in self.ctx.blocks][:3]

    def response(self, model, category="B", decision="pass", **changes):
        request = policy.task(self.ctx, self.coverage, model)
        discovery = dict(category=category, claim="Improved retrieval", contribution="Higher measured accuracy",
                         limitation="Single domain", unsupported="Transfer across tasks",
                         opportunity="Test new task families", confidence="medium", risks=[], anchor=self.ids[0])
        discovery.update(changes)
        vote = {k: request[k] for k in ("canonical_id", "source_content_hash", "context_id")}
        vote.update(discovery=discovery, evidence_ids=self.ids, evaluation_independence=INDEPENDENT)
        if model == PRIMARY_MODEL:
            vote.update({k: "Controlled study" for k in FIELDS}, decision=decision)
        else:
            vote.update(promotion_decision=decision, blocking_reasons=[] if decision == "pass" else ["Weak evidence"])
        return dict(version=policy.VERSION, request=digest(canonical_json(request)), provider=request["provider"],
                    model=model, finish_reason="stop", content=json.dumps(vote))

    def pair(self, *args, **kwargs):
        return {k: self.response(k, *args, **kwargs) for k in (PRIMARY_MODEL, MINI)}

    def evaluate(self, responses, **kwargs):
        return policy.evaluate(self.ctx, self.coverage, responses, **kwargs)

    def test_explicit_opt_in_and_blinding(self):
        for model in policy.ROLES:
            request = policy.task(self.ctx, self.coverage, model)
            self.assertEqual(self.ctx.text, request["manuscript"])
            self.assertTrue({"assessments", "popularity", "other_vote", "rank"}.isdisjoint(request))
        del os.environ[policy.FLAG]
        self.assertEqual("disabled", self.evaluate({}).state)
        with self.assertRaises(ValueError):
            policy.task(self.ctx, self.coverage, MINI)
        os.environ[policy.FLAG] = "live"
        with self.assertRaises(ValueError):
            self.evaluate({})

    def test_categories_versioned_but_never_production(self):
        for label in "ABCD":
            pair = self.pair(label, "pass" if label in "AB" else "uncertain")
            original = deepcopy(pair)
            result = self.evaluate(pair)
            self.assertEqual((result.category, result.state, result.version), (label, "shadow_only", policy.VERSION))
            self.assertEqual(pair, original)
        for label, decision in (("A", "uncertain"), ("D", "pass"), ("C", "pass")):
            self.assertEqual("human_review", self.evaluate(self.pair(label, decision)).state)

    def test_missing_coverage_revision_and_holds_outrank_category(self):
        reviews = self.pair()
        for state in policy.ADMIN:
            self.assertEqual(policy.Result(state), self.evaluate(reviews, administrative_state=state))
        for name, val in (("extraction_truncated", True), ("extracted_pages", 0), ("status", "gap"),
                          ("failure_reasons", ["incomplete"]), ("canonical_id", "old"),
                          ("missing_page_indices", [1]), ("assessment_input_sha256", "stale"),
                          ("scientific_body_pages", []), ("selected_instead_of_full_text", True),
                          ("omitted_body_characters", 1), ("manuscript_identity", None),
                          ("omitted_body_characters", False), ("extracted_pages", True),
                          ("extracted_page_indices", [True]), ("pages_omitted", [2]),
                          ("source_content_hash", "changed"), ("evidence_context_id", "changed")):
            with patch.dict(self.coverage, {name: val}):
                self.assertEqual("incomplete_coverage", self.evaluate(reviews).state)
                with self.assertRaises(ValueError):
                    policy.task(self.ctx, self.coverage, PRIMARY_MODEL)
        with patch.object(policy, "reviewer_directed_text", return_value=["test"]):
            self.assertEqual("integrity_hold", self.evaluate(reviews).state)

    def test_limited_category_needs_all_evidence_and_reviews(self):
        for field in ("contribution", "limitation", "unsupported", "opportunity", "claim", "anchor"):
            self.assertEqual("technical_failure", self.evaluate(self.pair(**{field: "  "})).state)
        for change in (dict(anchor=self.ctx.blocks[-1].evidence_id), dict(contribution="n/a"),
                       dict(limitation="https://invalid"), dict(unsupported="none")):
            self.assertIsNone(self.evaluate(self.pair(**change)).category)
        pair = self.pair()
        self.assertEqual("awaiting_primary", self.evaluate({}).state)
        pair.pop(MINI)
        pair[ADJUDICATOR_MODEL] = self.response(ADJUDICATOR_MODEL)
        self.assertEqual("awaiting_adjudication", self.evaluate(pair).state)

    def test_self_consistent_but_partial_context_is_rejected(self):
        source = fixture()[2]
        partial = replace(source, sections=source.sections[:1])
        context = build_evidence_context("fixture", partial)
        coverage = {**source.coverage, **context.metadata()}
        self.assertFalse(policy.complete(context, coverage))
        with self.assertRaises(ValueError):
            policy.task(context, coverage, MINI)

    def test_an_excluded_secondary_citation_invalidates_review(self):
        source = fixture()[2]
        sections = list(source.sections)
        sections[-1] = replace(sections[-1], heading="References")
        ctx = build_evidence_context("fixture", replace(source, sections=sections))
        self.assertFalse(ctx.blocks[-1].eligible)
        with self.assertRaises(ValueError):
            policy.check_citations(ctx, {"evidence_ids": [ctx.blocks[0].evidence_id, ctx.blocks[-1].evidence_id]})

    def test_dispute_requires_third_then_human_even_with_two_votes(self):
        for choice in (self.response(MINI, category="A"), self.response(MINI, decision="uncertain"),
                       self.response(MINI, anchor=self.ids[1]), self.response(MINI, confidence="low"),
                       *(self.response(MINI, risks=[r]) for r in policy.RISKS)):
            pair = self.pair()
            pair[MINI] = choice
            self.assertEqual("awaiting_adjudication", self.evaluate(pair).state)
            pair[ADJUDICATOR_MODEL] = self.response(ADJUDICATOR_MODEL)
            self.assertEqual("human_review", self.evaluate(pair).state)

    def test_stable_audit_cannot_ignore_objection(self):
        self.assertEqual(policy.audit("a"*64), policy.audit("a"*64))
        sample = sum(policy.audit(digest(str(x))) for x in range(1000))
        self.assertTrue(25 < sample < 80)
        with patch.object(policy, "audit", return_value=True):
            pair = self.pair()
            self.assertIn("audit", self.evaluate(pair).reasons)
            self.assertIsNone(self.evaluate(pair).category)
            pair[ADJUDICATOR_MODEL] = self.response(ADJUDICATOR_MODEL, decision="uncertain")
            self.assertEqual("human_review", self.evaluate(pair).state)
            pair[ADJUDICATOR_MODEL] = self.response(ADJUDICATOR_MODEL)
            self.assertEqual("B", self.evaluate(pair).category)

    def test_wrong_role_provider_identity_contract_or_request_fails_closed(self):
        for key in ("provider", "model", "request", "version", "finish_reason", "refusal", "error"):
            pair = self.pair()
            pair[MINI][key] = "unexpected"
            self.assertEqual("technical_failure", self.evaluate(pair).state)
        for key, value in (("canonical_id", "wrong"), ("source_content_hash", "wrong"),
                           ("blocking_reasons", ["inconsistent"]), ("evidence_ids", ["missing"])):
            pair = self.pair()
            pair[MINI]["content"] = json.dumps(dict(json.loads(pair[MINI]["content"]), **{key: value}))
            self.assertEqual("technical_failure", self.evaluate(pair).state)
        pair = self.pair()
        pair[MINI] = pair[PRIMARY_MODEL]
        self.assertEqual("technical_failure", self.evaluate(pair).state)
        pair[MINI] = self.response(MINI)
        pair[MINI]["content"] = '{"canonical_id":"fixture",' + pair[MINI]["content"][1:]
        self.assertEqual("technical_failure", self.evaluate(pair).state)

    def test_replay_does_not_invent_missing_reviews(self):
        self.assertEqual(109, len(replay.panel()))
        def legacy(model):
            value = json.loads(self.response(model)["content"])
            value.pop("discovery")
            return value
        primary, mini = legacy(PRIMARY_MODEL), legacy(MINI)
        mini["promotion_decision"] = "uncertain"
        row = dict(primary=primary, mini=mini, deepseek=None, mini_nanos=100, router_usd=None)
        result = replay.compare([row, dict(row, mini=None)])
        self.assertEqual(result["counts"]["technical_failures"], 1)
        self.assertEqual(result["modes"]["selective"]["missing"], 1)
        self.assertEqual(result["modes"]["selective"]["available"], 0)
        self.assertEqual(result["counts"]["mini_nanos"], 200)

    def test_inconsistent_private_summary_is_rejected(self):
        mini = json.loads(self.response(MINI)["content"])
        mini.pop("discovery")
        base = dict(reference="blind-v1-" + digest("{}"), paper=self.ctx.canonical_id,
                    context_id=self.ctx.context_id, model=MINI, role="adjudicator", status="valid",
                    decision="pass", concern="none", evidence=len(self.ids))
        ledger = MagicMock()
        with patch.object(replay, "payload_for", return_value=(self.ctx, "openai", {})):
            for change in ({}, {"concern": "major"}, {"evidence": 5}):
                ledger.execute.return_value.fetchall.return_value = [
                    (json.dumps(dict(base, **change)), json.dumps(mini), 10)]
                if change:
                    with self.assertRaises(ValueError):
                        replay._independent(ledger, {})
                else:
                    self.assertEqual(replay._independent(ledger, {}), (mini, 10))

    def test_exact_bounds_and_missing_denominators(self):
        self.assertAlmostEqual(criteria.upper(0, 59), 1 - .05 ** (1 / 59))
        self.assertEqual(criteria.upper(1, 1), 1)
        self.assertEqual(criteria.evaluate({})["misgrounded"]["status"], "unmeasured")
        self.assertEqual(criteria.evaluate({"invalid_primary": (0, 100)})["invalid_mini"]["status"], "unmeasured")
        with self.assertRaises(ValueError):
            criteria.evaluate({"invalid_response": (0, 100)})
        for errors, n, status in ((0, 58, "inconclusive"), (0, 59, "met"), (4, 59, "failed")):
            result = criteria.evaluate({"false_support": (errors, n)})
            self.assertEqual(status, result["false_support"]["status"])
        for bad in ((-1, 20), (1, 0), (False, 50), (100, 1001)):
            with self.assertRaises(ValueError):
                criteria.upper(*bad)
