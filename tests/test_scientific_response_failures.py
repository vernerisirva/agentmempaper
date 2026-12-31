"""Synthetic response shapes only. No claims about any individual failed response."""

import json
from unittest import TestCase
from unittest.mock import patch

from paper_scout.cli import _role_usage
from paper_scout.promotion_gate import resume_adjudication
from paper_scout.promotion_protocol import validate_deferred_receipt, ADJUDICATOR_MODEL
from test_conditional_adjudication import RoleModels, gate, roundtrip
from test_promotion_gate import ENV


class Fault(RoleModels):
    def __init__(self, role, defect):
        super().__init__()
        self.role, self.defect = role, defect

    def post_json(self, url, payload, headers):
        data = json.loads(super().post_json(url, payload, headers))
        second = payload["model"] == ADJUDICATOR_MODEL
        if second == self.role:
            choice = data["choices"][0]
            m = choice["message"]
            if self.defect == "nonobject":
                data["choices"] = [None]
            elif self.defect == "null":
                choice["message"] = None
            elif self.defect == "list":
                choice["message"] = []
            elif self.defect == "numeric":
                m["content"] = 42
            elif self.defect == "absent":
                del choice["message"]
            elif self.defect == "missing":
                del m["content"]
            elif self.defect == "length":
                choice["finish_reason"] = "length"
            elif self.defect == "duplicate":
                m["content"] = '{"canonical_id":"conflict",' + m["content"][1:]
            elif self.defect == "schema":
                obj = json.loads(m["content"])
                del obj["evidence_ids"]
                m["content"] = json.dumps(obj)
            else:
                raise AssertionError
        return json.dumps(data)


class ScientificFailures(TestCase):
    def test_primary_defect_never_invokes_an_adjudicator(self):
        for defect, reason in (("schema", "schema"), ("duplicate", "json")):
            with self.subTest(defect=defect):
                model = Fault(False, defect)
                result = roundtrip(gate(model))
                r = result.execution
                self.assertEqual(len(model.payloads), 1)
                self.assertEqual(r["outcome"], "protocol_failure")
                self.assertEqual(_role_usage(result)["gemini_calls"], 1)
                self.assertNotEqual(result.quality_status, "pass")
                (c,) = r["calls"]
                self.assertEqual(
                    (c["status"], c["contract_error"], c["finish_reason"]),
                    ("contract_failure", reason, "stop"),
                )
                self.assertTrue(c["attempt_binding_sha256"])
                self.assertNotIn("DO NOT RETAIN", json.dumps(r))

    def test_two_rejections_preserve_primary_and_every_paid_turn(self):
        for defect in ("schema", "duplicate"):
            model = Fault(True, defect)
            result = roundtrip(gate(model))
            original = result.execution
            validate_deferred_receipt(result)
            self.assertEqual(original["adjudication"]["deferred_kind"], "technical")
            self.assertEqual(_role_usage(result)["openrouter_calls"], 2)
            self.assertEqual(
                [x["status"] for x in original["calls"]],
                ["success", "contract_failure", "contract_failure"],
            )
            self.assertNotEqual(result.quality_status, "pass")
            saved = json.dumps(original, sort_keys=True)
            again = Fault(True, defect)
            with patch.dict("os.environ", ENV, clear=True):
                pending = roundtrip(resume_adjudication(result, http=again))
            self.assertEqual(saved, json.dumps(result.execution, sort_keys=True))
            self.assertEqual(len(again.payloads), 1)
            self.assertEqual(_role_usage(pending)["gemini_calls"], 0)
            self.assertEqual(_role_usage(pending)["openrouter_calls"], 1)
            self.assertEqual(pending.execution["primary"], original["primary"])
            self.assertEqual(pending.execution["deferred_attempts"][0]["calls"], original["calls"][1:])
            validate_deferred_receipt(pending)

    def test_bad_envelope_is_not_retryable_contract_json(self):
        for second in (False, True):
            for defect in ("nonobject", "absent", "missing", "length", "null", "list", "numeric"):
                with self.subTest(second=second, defect=defect):
                    model = Fault(second, defect)
                    result = roundtrip(gate(model))
                    r = result.execution
                    self.assertEqual(len(model.payloads), 1 + second)
                    self.assertEqual(r["error_type"], "ValueError")
                    self.assertEqual(
                        r["outcome"], "adjudication_deferred" if second else "protocol_failure"
                    )
                    self.assertNotEqual(result.quality_status, "pass")
                    call = r["calls"][-1]
                    self.assertEqual(call["status"], "failed")
                    if defect == "length":
                        self.assertEqual(call["finish_reason"], "length")
                    self.assertNotIn("contract_error", call)
                    self.assertNotIn("raw_content", call)
                    self.assertEqual(call["usage"]["cost_usd"], 0.001)
                    if second:
                        validate_deferred_receipt(result)
