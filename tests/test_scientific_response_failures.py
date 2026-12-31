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
            raw = json.dumps(data)
            if self.defect == "duplicate_tokens":
                return raw.replace('"prompt_tokens":', '"prompt_tokens": 10, "prompt_tokens":', 1).replace(
                    '"cost": 0.001', '"cost": 123.0'
                )
            if self.defect == "duplicate_cost":
                return raw.replace('"cost":', '"cost": 123.0, "cost":', 1)
            if self.defect == "duplicate_usage":
                return raw.replace('"usage":', '"usage": {}, "usage":', 1)
            if self.defect == "duplicate_model":
                return raw.replace('"model":', '"model": "unexpected", "model":', 1)
            if self.defect == "metadata":
                return '{"metadata":{"content":"a","content":"b"},' + raw[1:]
            if self.defect == "invalid":
                return '{"choices":'
            if self.defect == "root":
                return "[]"
            if self.defect == "outer_duplicate":
                return json.dumps(data).replace('"content":', '"content": "ambiguous", "content":', 1)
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
            for defect in (
                "outer_duplicate",
                "nonobject",
                "absent",
                "missing",
                "length",
                "null",
                "list",
                "numeric",
            ):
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

    def test_usage_and_exact_reservation_survive_envelope_rejection(self):
        from unittest.mock import Mock
        from paper_scout.operational_preflight import RunBudget

        for defect in ("outer_duplicate", "numeric", "list", "missing", "schema", "length"):
            with self.subTest(defect=defect):
                ledger = Mock()
                model = Fault(False, defect)
                budget = RunBudget(ledger=ledger)
                result = gate(model, budget=budget)
                (call,) = result.execution["calls"]
                ref = call["budget_reference"]
                ledger.reserve.assert_called_once_with(ref, "google", model.payloads[0])
                ledger.settle.assert_called_once_with(ref, call["usage"], unsent=False, wrong_model=False)
                self.assertEqual(call["usage"]["cost_usd"], 0.001)
                self.assertEqual(len(model.payloads), 1)
                self.assertEqual(result.execution["outcome"], "protocol_failure")
                self.assertEqual(bool(call.get("malformed_envelope")), defect not in ("length", "schema"))

    def test_monitor_counts_current_calls_only_and_leaves_receipts_unchanged(self):
        from paper_scout.operational_run import OperationalMetrics
        from paper_scout.response_observation import count_responses

        for defect in ("schema", "numeric"):
            stats = OperationalMetrics()
            prior = roundtrip(gate(Fault(True, defect)))
            with patch.dict("os.environ", ENV, clear=True):
                result = roundtrip(resume_adjudication(prior, http=RoleModels()))
            before = json.dumps([prior.execution, result.execution], sort_keys=True)
            count_responses(stats.response_recovery, prior.execution, None)
            count_responses(stats.response_recovery, result.execution, "adjudication_deferred")
            self.assertEqual(before, json.dumps([prior.execution, result.execution], sort_keys=True))
            data = stats.to_dict()["response_recovery_v1"]
            self.assertEqual(data["primary"], 1)
            self.assertEqual(data["adjudicator"], 3 if defect == "schema" else 2)
            group = "after_contract" if defect == "schema" else "after_malformed"
            self.assertEqual((data[group], data[group + "_completed"]), (1, 1))
            self.assertTrue(all(type(v) is int for v in data.values()))

    def test_accounting_ambiguity_fails_closed_without_a_retry(self):
        from unittest.mock import Mock
        from paper_scout.operational_preflight import RunBudget

        for defect in ("duplicate_usage", "duplicate_cost", "duplicate_model", "invalid", "root"):
            for second in (False, True):
                ledger = Mock()
                model = Fault(second, defect)
                budget = RunBudget(ledger=ledger)
                result = gate(model, budget=budget)
                self.assertEqual(len(model.payloads), 1 + second)
                self.assertEqual(
                    result.execution["outcome"], "adjudication_deferred" if second else "protocol_failure"
                )
                call = result.execution["calls"][-1]
                self.assertTrue(
                    call["invalid_envelope_json" if defect == "invalid" else "malformed_envelope"]
                )
                self.assertEqual(
                    call["usage"]["cost_usd"],
                    (
                        0.001
                        if defect == "duplicate_model"
                        else (
                            None
                            if second
                            else {"duplicate_cost": 123.0, "duplicate_usage": 0.001}.get(defect)
                        )
                    ),
                )
                ledger.reserve.assert_called_once()
                ledger.settle.assert_called_once()
                self.assertEqual(ledger.reserve.call_args.args[0], ledger.settle.call_args.args[0])
                self.assertFalse(ledger.settle.call_args.kwargs["unsent"])
                self.assertEqual(
                    ledger.settle.call_args.kwargs["wrong_model"],
                    not second and defect == "duplicate_model",
                )
                if second and defect != "duplicate_model":
                    self.assertGreater(_role_usage(result)["unknown_cost_calls"], 0)
        self.assertEqual(gate(Fault(False, "metadata")).execution["outcome"], "success")

    def test_conflicting_google_usage_retains_bound_and_any_over_quote(self):
        from datetime import date
        from paper_scout.provider_budget import charge
        from paper_scout.promotion_protocol import PRIMARY_MODEL as GEMINI
        from paper_scout.operational_preflight import CostCeilingExceeded

        for defect in ("duplicate_tokens", "duplicate_cost", "duplicate_usage"):
            model = Fault(False, defect)
            result = gate(model)
            self.assertEqual(len(model.payloads), 1)
            (call,) = result.execution["calls"]
            self.assertIsNone(call["usage"]["prompt_tokens"])
            args = ("google", GEMINI, date(2026, 12, 31), call["usage"], 4096, 10000000)
            if defect == "duplicate_usage":
                self.assertEqual(charge(*args), (10000000, "reserved"))
            else:
                self.assertEqual(call["usage"]["cost_usd"], 123.0)
                with self.assertRaises(CostCeilingExceeded):
                    charge(*args)
