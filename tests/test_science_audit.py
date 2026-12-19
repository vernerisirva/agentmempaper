"""Public audit logic. Running the test suite never downloads weights or calls a model."""
from collections import Counter
import csv
from io import StringIO
from contextlib import redirect_stdout
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from experiments.science_audit import audit


class ScienceAuditTests(unittest.TestCase):
    def test_stratified_draw_is_order_invariant_and_reserves_all_topic_controls(self):
        frame = [dict(canonical_id=str(i), source=audit.TOPIC if i < 10 else "feed",
                      stratum="control" if i < 10 else "other") for i in range(20)]
        n = {"control": 6, "other": 5}
        selected = audit.sample(frame, n)
        self.assertEqual(selected, audit.sample(reversed(frame), n))
        self.assertEqual(Counter((r["stratum"], r["split"]) for r in selected),
                         {("control", "holdout"): 6, ("other", "holdout"): 1, ("other", "audit"): 4})
        with self.assertRaises(ValueError):
            audit.sample(frame, {"other": 11})
        with self.assertRaises(ValueError):
            audit.sample([frame[0], frame[0]], {"control": 2})

    def test_manifest_and_blind_prompts_are_frozen(self):
        with (audit.HERE / "sample.csv").open() as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(len({r["canonical_id"] for r in rows}), 416)
        self.assertEqual(Counter(r["stratum"] for r in rows), audit.QUOTAS)
        self.assertEqual(Counter(r["split"] for r in rows), {"audit": 285, "holdout": 131})
        self.assertTrue(all(r["split"] == "holdout" for r in rows if r["source"] == audit.TOPIC))
        for task, count in (("scope", 30), ("evidence", 16)):
            prompts = audit.blind_rows(rows, task)
            self.assertEqual(len(prompts), count)
            self.assertTrue(all(r["split"] == "audit" for r in prompts))
            with (audit.HERE / f"{task}.csv").open() as source:
                labels = list(csv.DictReader(source))
            self.assertEqual([(i, r["canonical_id"]) for i, r in enumerate(prompts, 1)],
                             [(int(j["case"]), j["canonical_id"]) for j in labels])
            self.assertEqual(len({j["input_sha256"] for j in labels}), count)

    def test_blind_replay_rejects_case_swaps_and_changed_prompts(self):
        with TemporaryDirectory() as temp, patch.object(audit, "HERE", Path(temp)):
            root = Path(temp)
            rows = [dict(canonical_id=key, detail_json=key + ".json", split="audit", stratum="conflict")
                    for key in ("hidden", "other")]
            selected = audit.blind_rows(rows, "scope")
            with (root / "scope.csv").open("w") as file:
                writer = csv.writer(file)
                writer.writerow(["case", "canonical_id", "input_sha256", "tier"])
                for i, row in enumerate(selected, 1):
                    card = dict(canonical_id=row["canonical_id"], title="Sample", abstract_summary="Excerpt")
                    (root / row["detail_json"]).write_text(json.dumps(card))
                    _, digest = audit.case_input(root, row, "scope", i)
                    writer.writerow([i, row["canonical_id"], digest, "core"])
            with redirect_stdout(StringIO()) as capture:
                audit.blind(root, rows, "scope")
            self.assertEqual(capture.getvalue(), "1\nSample\nExcerpt\n\n2\nSample\nExcerpt\n\n")
            with patch.object(audit, "blind_rows", return_value=selected[::-1]):
                with self.assertRaisesRegex(ValueError, "input mismatch at case 1"):
                    audit.annotations(root, rows)
            card["abstract_summary"] = "Updated content"
            (root / selected[1]["detail_json"]).write_text(json.dumps(card))
            with self.assertRaisesRegex(ValueError, "input mismatch at case 2"):
                audit.annotations(root, rows)

    def test_evidence_digest_covers_prompt_and_follow_up_blocks(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            row = dict(canonical_id="test", detail_json="card.json")
            quality = dict(promotion=dict(primary=dict(evaluation_assessment="Test", limitations="Caveat",
                                                       evidence_ids=["A", "B"])))
            (root / "card.json").write_text(json.dumps(dict(canonical_id="test", scholarly_quality=quality)))
            with patch.object(audit, "blocks", return_value={"A": "One", "B": "Two", "C": "Additional"}):
                original, digest = audit.case_input(root, row, "evidence", 1)
                with patch.object(audit, "excerpt_windows", return_value=["Revised extraction"]):
                    self.assertNotEqual(audit.case_input(root, row, "evidence", 1)[1], digest)
            with patch.object(audit, "blocks", return_value={"A": "One", "B": "Two", "C": "Changed"}):
                prompt, after = audit.case_input(root, row, "evidence", 1)
                self.assertEqual(prompt, original)
                self.assertNotEqual(after, digest)

    def test_attention_floor_is_separate_and_empty_precision_remains_unknown(self):
        base = dict(day="2026-12-03", gemini=True, deepseek=False, tags=["A"])
        cases = [dict(base, prediction="maybe", truth=["A"]), dict(base, prediction="maybe", truth=[])]
        result = audit.topical(cases)
        self.assertIsNone(result["admission"]["precision"])
        self.assertEqual(result["admission"]["fn"], 1)
        self.assertEqual(result["attention_floor_if_all"]["precision"][:3], [1, 2, 0.5])
        self.assertEqual(result["per_topic"]["A"]["correct_label"][:2], [0, 1])

    def test_provenance_failure_invalidates_block(self):
        span = dict(text="x", page=1, section="", section_index=0, start=0, end=1)
        bad = dict(content_hash="wrong", source_spans=[span], evidence_id="E")
        with self.assertRaisesRegex(ValueError, "mismatch"):
            audit.blocks({"evidence": [{"source_blocks": [bad]}]})

    def test_number_screen_normalizes_precision_but_only_uses_cited_blocks(self):
        role = dict(evidence_ids=["A"], evaluation_assessment="99% and 99.0% versus 87%")
        self.assertEqual(audit.percent_screen(role, {"A": "99.00, 187 and 87.6", "B": "87"}), (2, 1))

    def test_missing_or_legacy_second_votes_are_excluded_from_agreement(self):
        def row(vote, status="inconclusive", gate="dual-promotion-v5"):
            def assessment(**fields):
                return dict(evaluation_independence=dict(concern="none", signal_reuse="independent",
                                                        independent_corroboration="present"), **fields)
            promotion = dict(outcome="success", primary=assessment(decision="pass"),
                             adjudicator=assessment(promotion_decision=vote) if vote else None)
            return dict(status=status, quality=dict(gate_version=gate, promotion=promotion))

        result = audit.paired([row(None), row("pass", "screened"), row("uncertain"),
                               row("pass", gate="dual-promotion-v3"), row("pass", status="revised")])
        self.assertEqual(result["veto_given_pass"][:3], [1, 2, 0.5])
        self.assertEqual(result["agreement"][:2], [1, 2])


if __name__ == "__main__":
    unittest.main()
