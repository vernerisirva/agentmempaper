from contextlib import closing
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from experiments.preliminary_reviews import diagnostics, evidence_candidate as simple, evidence_first as first
from paper_scout import daily_budget as daily, provider_budget as pb, preliminary
from test_evidence_candidate import source, fields, reply, MODEL, LIMIT, METHOD
from test_evidence_first import MAIN, OTHER, anchor, observations
from test_preliminary import response


DAY = date(2026, 12, 20)


class DiagnosticTests(unittest.TestCase):
    def test_literal_wrapper_only_and_original_immutable(self):
        src = source()
        result = response(src)
        msg = result["choices"][0]["message"]
        data = json.loads(msg["content"])
        for x in data.values():
            x["block"] = "[" + x["block"] + "]"
        msg["content"] = json.dumps(data)
        before = deepcopy(result)
        with self.assertRaises(ValueError):
            preliminary.parse(src, result)
        replay = diagnostics.citation_replay(src, result, result["model"])
        self.assertEqual(result, before)
        self.assertEqual(replay["bracket_pairs"], 7)
        self.assertFalse(replay["publishable"])
        self.assertNotIn("text", replay)
        self.assertEqual(len(replay["local_refs"]), 7)
        for bad in ("[[E123]]", "B0002", "[E0000000000000000-B0002]", "2", "[2]", "wrong"):
            data["method"]["block"] = bad
            msg["content"] = json.dumps(data)
            with self.assertRaises(ValueError):
                diagnostics.citation_replay(src, result, result["model"])

    def test_missing_negative_sign_in_archived_note(self):
        src = source(" － 5％ against tasks.")
        raw = response(src)
        msg = raw["choices"][0]["message"]
        obj = json.loads(msg["content"])
        for value, missing in (("5%", 1), ("−5%", 0)):
            obj["findings"] = dict(text=value + " against tasks.", block=src["context"]["blocks"][-1]["evidence_id"])
            msg["content"] = json.dumps(obj)
            self.assertEqual(diagnostics.citation_replay(src, raw, raw["model"])["fields_missing_numeric_tokens"],
                             missing)

    def test_agreement_preserves_disagreement_and_undefined_kappa(self):
        result = diagnostics.agreement([("A", "A"), ("C", "A"), ("A", "C"), ("C", "C")])
        self.assertEqual((result["same"], result["kappa"]), (2, 0))
        self.assertIsNone(diagnostics.agreement([("A", "A")])["kappa"])
        for bad in ([], ["AB", "BA"], [(None, None)], [("", "A")]):
            with self.assertRaises(ValueError):
                diagnostics.agreement(bad)

    def test_price_projections_and_interrupted_experiment_are_separate(self):
        src = source()
        bounds = diagnostics.bound_pair(src, "google", preliminary.PRIMARY_MODEL, DAY)
        later = diagnostics.bound_pair(src, "google", preliminary.PRIMARY_MODEL, date(2027, 1, 1))
        self.assertEqual(later, {k: 2*v for k, v in bounds.items()})
        with tempfile.TemporaryDirectory() as root:
            with patch.object(daily, "utc_day", return_value=DAY):
                path = Path(root) / "offline.db"
                owner = daily.reserve_day(path, DAY, needs_router=False)
                daily.start_day(path, DAY, owner)
                ledger = pb.ProviderLedger(path, DAY, owner)
                ref, body, _ = first.request(src)
                body.update(model=preliminary.PRIMARY_MODEL, temperature=0, reasoning_effort="low")
                ledger.reserve(ref, "google", body, benchmark=True)
                with self.assertRaises(sqlite3.IntegrityError):
                    ledger.reserve(ref, "google", body, benchmark=True)
                with closing(sqlite3.connect(path)) as db:
                    tomorrow = date(2026, 12, 21)
                    self.assertEqual(daily.benchmark_attempts(db, tomorrow), 1)
                    self.assertEqual(pb._totals(db, tomorrow)["google"], bounds["extract"])
                self.assertIsNone(daily.reserve_day(path, DAY, needs_router=False))


class MatchedControls(unittest.TestCase):
    """Fixed single-manuscript controls. These measure validators and abstention, never model accuracy."""
    def test_paired_perturbations(self):
        src = source(" " + MAIN + " " + OTHER)
        ref = first.request(src)[0]
        simple_ref = simple.request(src)[0]
        # Check both true controls before testing bad candidates.
        base = fields()
        for key in ("contribution", "support", "findings"):
            base[key] = dict(text=MAIN, anchors=[anchor(MAIN)])
        base["opportunity"] = dict(text="Would this transfer?", anchors=[anchor(LIMIT)])
        outcomes = {}
        for case in ("unchanged", "wrong ref", "digit", "sign", "percent", "dataset", "model",
                     "metric", "swapped arms", "other configuration", "missing limitation", "unmarked inference"):
            candidate = deepcopy(base)
            extraction = observations()
            claim = candidate["findings"]
            row = extraction["comparisons"][0]
            if case == "wrong ref":
                claim["anchors"][0]["ref"] = 1
                row["source"]["ref"] = 1
            if case in {"digit", "sign", "percent"}:
                score = {"digit": "54.97%", "sign": "−54.87%", "percent": "54.87"}[case]
                claim["text"] = MAIN.replace("54.87%", score)
                row["treatment"]["score"] = score
            if case in ("dataset", "model", "metric"):
                value = {"dataset": "Set-B", "model": "Orion-9B", "metric": "Precision"}[case]
                claim["text"] = MAIN.replace(row[case], value)
                row[case] = value
            if case == "swapped arms":
                claim["text"] = MAIN.replace("Agent", "X").replace("Fixed", "Agent").replace("X", "Fixed")
                row["treatment"]["label"], row["baseline"]["label"] = "Fixed", "Agent"
            if case == "other configuration":
                # Both numbers are in the supplied same-block quote, in different experiments.
                claim["anchors"] = [anchor(MAIN + " " + OTHER)]
                claim["text"] = MAIN.replace("54.87%", "46.92%")
                row["treatment"]["score"] = "46.92%"
            if case == "missing limitation":
                candidate["limitations"] = dict(text=METHOD, anchors=[anchor(METHOD, 3)])
                extraction.update(author_limit=[], reading_question="")
                # Both retain the same design constraint but omit the explicit transfer caveat.
                candidate["opportunity"] = dict(text="Would this transfer?", anchors=[anchor(METHOD, 3)])
            if case == "unmarked inference":
                candidate["opportunity"]["text"] = "It transfers to all agents."
                extraction["reading_question"] = "It transfers to all agents."
            try:
                simple.parse(src, reply(candidate), expected_model=MODEL, expected_reference=simple_ref)
                a = True
            except ValueError:
                a = False
            try:
                summary = first.brief(src, json.dumps(extraction), expected_reference=ref)
                b = not summary["missing"]
            except ValueError:
                b = False
            outcomes[case] = a, b
        self.assertEqual(outcomes.pop("unchanged"), (True, True))
        self.assertEqual([k for k, (a, _) in outcomes.items() if not a],
                         ["wrong ref", "digit", "sign", "percent", "unmarked inference"])
        # Literal matching alone does not establish semantic completeness.
        self.assertEqual([k for k, (_, b) in outcomes.items() if b], ["missing limitation"])
