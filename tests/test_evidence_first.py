"""Offline adversarial controls for the extractive architecture and its abstentions."""
from copy import deepcopy
import json
import unittest

from experiments.preliminary_reviews import evidence_candidate as simple, evidence_first as first
from test_evidence_candidate import source, METHOD, LIMIT


MAIN = "Atlas-9B held-out Recall on Set-A at 2048 MB, Agent: 54.87% versus Fixed: 53.28%."
OTHER = "Atlas-9B held-out Recall on Set-A at 640 MB, Agent: 46.92% versus Fixed: 53.28%."
ABLATION = "Atlas-9B held-out Delta on Set-A at 2048 MB, Removed: − 5% versus Kept: +2%."


def anchor(quote, ref=6):
    return dict(ref=ref, quote=quote)


def comparison(line=MAIN):
    return dict(kind="comparison", source=anchor(line), dataset="Set-A", model="Atlas-9B",
                configuration="2048 MB", protocol="held-out", metric="Recall",
                treatment=dict(label="Agent", score="54.87%"), baseline=dict(label="Fixed", score="53.28%"))


def observations():
    return dict(question=[anchor("We study temporal retrieval.", 2)], contribution=[anchor(METHOD, 3)],
                method=[anchor(METHOD, 3)], finding=[anchor(MAIN), anchor(OTHER)],
                author_limit=[anchor(LIMIT)], design_constraint=[anchor(METHOD, 3)],
                comparisons=[comparison()], reading_question="Would the method transfer to new tasks?")


class EvidenceFirstTest(unittest.TestCase):
    def setUp(self):
        self.src = source(" " + MAIN + " " + OTHER + " " + ABLATION)
        self.ref, self.body, _ = first.request(self.src)
        self.obj = observations()

    def brief(self):
        return first.brief(self.src, json.dumps(self.obj), expected_reference=self.ref)

    def test_extract_synthesize_and_recheck_uses_identical_input(self):
        self.assertEqual(self.body["messages"][1], simple.request(self.src)[1]["messages"][1])
        result = self.brief()
        self.assertFalse(result["publishable"])
        self.assertEqual(MAIN, result["manuscript_excerpts"]["finding"])
        self.assertEqual(2, len(result["evidence"]["passages"]["finding"]))
        self.assertIn("comparisons", result["needs_check"])
        self.assertIn("design_constraint", result["needs_check"])
        self.assertNotIn("question", result["needs_check"])
        self.assertNotIn("reviewer_question", result["manuscript_excerpts"])
        self.assertTrue(result["reviewer_question"].endswith("?"))
        self.assertNotEqual(self.ref, simple.request(self.src)[0])

    def test_no_model_or_dataset_substitution_or_joining_arms(self):
        for k, v in (("configuration", "640 MB"), ("dataset", "Set-B"), ("model", "Atlas-1B"),
                     ("metric", "F1"), ("protocol", "development"), ("dataset", "Atlas-9B"),
                     ("baseline", dict(label="Agent", score="53.28%")),
                     ("baseline", dict(label="Fixed", score="54.87%")),
                     ("treatment", dict(label="Agent", score="46.92%")),
                     ("source", anchor(MAIN + " " + OTHER))):
            self.obj["comparisons"] = [comparison() | {k: v}]
            with self.subTest(field=k), self.assertRaises(ValueError):
                self.brief()

    def test_ablation_requires_full_signed_quantity(self):
        row = dict(comparison(ABLATION), kind="ablation", metric="Delta",
                   treatment=dict(label="Removed", score="− 5%"), baseline=dict(label="Kept", score="+2%"))
        self.obj["comparisons"] = [row]
        self.assertEqual("ablation", self.brief()["evidence"]["comparisons"][0]["kind"])
        for bad in ("5%", "− 5", "5", "+5%", "− 5.0%", "− 50%"):
            row["treatment"]["score"] = bad
            with self.subTest(score=bad), self.assertRaises(ValueError):
                self.brief()

    def test_mixed_comparisons_and_clipped_signs(self):
        for extra in ("on Set-B Fixed:", "on Set-B at 640 MB Fixed:"):
            line = MAIN.replace("Fixed:", extra)
            self.src = source(" " + MAIN + " " + OTHER + " " + line)
            self.ref = first.request(self.src)[0]
            self.obj["comparisons"] = [comparison(line)]
            with self.assertRaises(ValueError):
                self.brief()
        self.src = source(" " + MAIN + " " + OTHER)
        self.ref = first.request(self.src)[0]
        for x, y in (("treatment", "baseline"), ("model", "dataset")):
            row = comparison()
            row[x], row[y] = row[y], row[x]
            self.obj["comparisons"] = [row]
            with self.assertRaises(ValueError):
                self.brief()
        for sign in "–—﹣－−-":
            self.src = source(" " + MAIN + " " + OTHER + " " + sign + " 5% against tasks.")
            self.ref = first.request(self.src)[0]
            self.obj = observations() | {"finding": [anchor("5% against tasks.")]}
            with self.assertRaisesRegex(ValueError, "figure"):
                self.brief()

    def test_incomplete_manuscript_duplicate_keys_and_invalid_anchors(self):
        bad = deepcopy(self.src)
        bad["context"]["blocks"] = bad["context"]["blocks"][:-1]
        with self.assertRaises(ValueError):
            first.request(bad)
        for ref in (0, 1, 2, 6.0, False, 65000):
            self.obj["author_limit"] = [anchor(LIMIT, ref)]
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                self.brief()
        raw = json.dumps(observations())
        for broken in (None, "{}", raw[:-1], '{"method":[],' + raw[1:], "NaN", "x"*64001):
            with self.assertRaises(ValueError):
                first.extract(self.src, broken, expected_reference=self.ref)

    def test_clipped_and_duplicate_quotes(self):
        for bad in ([anchor(MAIN[2:])], [anchor(MAIN), anchor(MAIN)], [anchor(MAIN.replace("54", "53"))],
                    [anchor(MAIN.split("87%")[0])], [anchor("Accuracy was 95% against 90% on fixed tasks.", 4)]):
            self.obj["finding"] = bad
            with self.assertRaises(ValueError):
                self.brief()

    def test_abstain_without_limits_and_reject_unanchored_questions(self):
        self.obj.update(author_limit=[], design_constraint=[])
        with self.assertRaises(ValueError):
            self.brief()
        self.obj["reading_question"] = ""
        self.assertIn("consequential_limit", self.brief()["missing"])
        with self.assertRaises(ValueError):
            first.verification_request(self.src, json.dumps(self.obj), expected_reference=self.ref)
        for bad in ("The result is scientifically verified.", "Could gains reach 50%?", "Read now!",
                    "Could this transfer? It certainly will."):
            self.obj = observations() | {"reading_question": bad}
            with self.assertRaises(ValueError):
                self.brief()

    def test_unflagged_context_still_requires_independent_review(self):
        # A qualifier like "nested" changes the meaning without a digit or superlative.
        text = "The four experimental conditions were nested."
        self.src = source(" " + MAIN + " " + OTHER + " " + text)
        self.ref = first.request(self.src)[0]
        self.obj["method"] = [anchor(text)]
        self.assertNotIn("method", self.brief()["needs_check"])
        raw = json.dumps(self.obj)
        partial, body, _ = first.verification_request(self.src, raw, expected_reference=self.ref, targeted=True)
        full, complete, _ = first.verification_request(self.src, raw, expected_reference=self.ref)
        data = json.loads(body["messages"][1]["content"])
        self.assertNotIn("method", data["fields"])
        self.assertIn("method", json.loads(complete["messages"][1]["content"])["fields"])
        self.assertNotEqual(partial, full)
        result = {"record": data["record"]}
        for key in data["fields"]:
            pointers = self.obj[key] if key in first.PASSAGES else [anchor(LIMIT)]
            if key == "comparisons":
                pointers = [anchor(MAIN)]
            result[key] = dict(status="supported", reason="Synthetic context.", pointer=pointers)
        checked = first.verify(self.src, raw, json.dumps(result), expected_reference=self.ref,
                               expected_check=partial, targeted=True)
        self.assertTrue(checked["hold"])
        for ref in (partial, full):
            with self.assertRaises(ValueError):
                first.verify(self.src, raw, json.dumps(result), expected_reference=self.ref, expected_check=ref)
        with self.assertRaises(ValueError):
            first.verification_request(self.src, raw, expected_reference=self.ref, targeted="false")

    def test_verifier_cannot_reuse_old_extraction_or_certify_publication(self):
        raw = json.dumps(self.obj)
        ref, body, _ = first.verification_request(self.src, raw, expected_reference=self.ref)
        payload = json.loads(body["messages"][1]["content"])
        self.assertEqual(payload["manuscript"], json.loads(self.body["messages"][1]["content"]))
        checks = {"record": payload["record"]}
        for name in payload["fields"]:
            pointers = self.obj.get(name, [anchor(LIMIT)])
            if name == "comparisons":
                pointers = [anchor(MAIN)]
            if name == "reading_question":
                pointers = [anchor(LIMIT)]
            checks[name] = dict(status="supported", reason="Synthetic context.", pointer=pointers)

        def verify():
            return first.verify(self.src, json.dumps(self.obj), json.dumps(checks),
                                expected_reference=self.ref, expected_check=ref)
        self.assertFalse(verify()["publishable"])
        self.assertFalse(verify()["hold"])
        checks["material_coverage"].update(status="contradicted", pointer=[anchor(METHOD, 3)])
        self.assertTrue(verify()["hold"])
        checks["author_limit"]["pointer"] = [anchor(MAIN)]
        with self.assertRaisesRegex(ValueError, "not tied"):
            verify()
        checks["author_limit"]["status"] = "uncertain"
        self.assertTrue(verify()["hold"])
        checks["finding"]["pointer"] = []
        with self.assertRaises(ValueError):
            verify()
        checks["finding"]["pointer"] = [anchor(MAIN)]
        self.obj["finding"].reverse()
        with self.assertRaisesRegex(ValueError, "stale"):
            verify()
        ref = first.verification_request(self.src, json.dumps(self.obj), expected_reference=self.ref)[0]
        with self.assertRaisesRegex(ValueError, "schema"):
            verify()
