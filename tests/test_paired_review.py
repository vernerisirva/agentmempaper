import json
from unittest import TestCase
from unittest.mock import patch, MagicMock

from experiments.provider_review import benchmark as bench
from paper_scout import daily_budget
from paper_scout.provider_budget import MINI, NANO
from test_conditional_adjudication import gate, RoleModels
import test_provider_budget as budget_tests


class PairedReview(TestCase):
    def setUp(self):
        self.b = budget_tests.DirectBudgetTests()
        self.addCleanup(self.b.doCleanups)
        self.b.setUp()
        self.obj = gate(RoleModels()).to_dict()

    def test_blind_full_evidence_and_unmodified_runtime_schema(self):
        self.obj["coverage"]["private"] = {"prior":"secret-verdict"}
        self.obj["coverage"]["source_pages"] = ["secret-verdict"]
        for model in (MINI, NANO, bench.PRIMARY_MODEL):
            ctx, provider, payload = bench.payload_for(self.obj, model, "adjudicator")
            content = json.loads(payload["messages"][1]["content"])
            self.assertEqual(content["manuscript"], ctx.text)
            self.assertNotIn("secret-verdict", str(payload))
            self.assertFalse({"primary","adjudicator","assessment","decision"} & content.keys())
            if provider == "openai":
                self.assertFalse(payload["store"])
                self.assertNotIn("provider", payload)
                self.assertNotIn("uniqueItems", str(payload))
            else:
                self.assertIn("uniqueItems", str(payload))
        with self.assertRaises(ValueError):
            bench.payload_for(self.obj, "rolling-model", "primary")

    def test_exact_frozen_receipt_and_typed_embedded_errors(self):
        public = dict(canonical_id=self.obj["canonical_id"], scholarly_quality=self.obj)
        self.assertTrue(bench.matched(self.obj, public))
        for field in ("assessed_at", "canonical_id", "source_content_hash"):
            self.assertFalse(bench.matched(dict(self.obj, **{field:"stale"}), public))
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = b'{"error":{"code":429}}'
        with patch.object(bench, "build_opener") as opener:
            opener.return_value.open.return_value = response
            row, _ = bench.review(self.b.ledger, self.obj, MINI, "primary", lambda _: "fixture")
            self.assertEqual(row["status"], "provider_error")
            self.assertGreater(row["debit"], 0)

    def test_malformed_billed_result_never_promotes_or_replays(self):
        import sqlite3
        reply = dict(model=MINI, choices=[dict(finish_reason="length")],
                     usage=dict(prompt_tokens=123,completion_tokens=13,total_tokens=136))
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = json.dumps(reply)
        with patch.object(bench, "build_opener") as opener:
            opener.return_value.open.return_value = response
            row, _ = bench.review(self.b.ledger, self.obj, MINI, "primary", lambda _: "fixture")
            self.assertEqual(row["status"], "invalid")
            self.assertGreater(row["debit"], 0)
            with self.assertRaises(sqlite3.IntegrityError):
                bench.review(self.b.ledger, self.obj, MINI, "primary", lambda _: "fixture")
            self.assertEqual(opener.return_value.open.call_count, 1)
        self.assertEqual(daily_budget.attempts_used(self.b.path, budget_tests.DAY), 1)
