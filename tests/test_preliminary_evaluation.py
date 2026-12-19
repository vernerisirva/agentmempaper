"""Synthetic cases only. The test substitutes synthetic holdout membership as well."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from experiments.preliminary_reviews import evaluation as ev


DAY = "2026-12-19"


def fixture(n=125):
    return [dict(canonical_id=f"arxiv:2612.{i:05d}", revision=f"2612.{i:05d}v1",
                 context_id=sha256(str(i).encode()).hexdigest(),
                 published="2026-12-19" if i % 2 else "2026-12-12",
                 tier=i % 3 + 1, priority=i % 5, pages=(8, 15, 32)[(i // 3) % 3],
                 topics=[f"topic-{i%7}"], flags=[ev.FLAGS[i % len(ev.FLAGS)]]) for i in range(n)]


def observations(panel):
    results = []
    for route in ev.ROUTES:
        for row in panel["cases"]:
            cid = row["context_id"]
            if route != ev.ROUTES[0] and cid not in panel["matched"]:
                continue
            results.append(dict(panel_id=panel["panel_id"], context_id=cid, route=route,
                                status="complete", seconds=3, debit=55_000_000, full_coverage=True,
                                input_tokens=1000, output_tokens=400, note_id=ev.note_id([cid, route])))
    return results


def inspections(panel, results):
    audits = ev.forms(panel, results)
    for i, a in enumerate(audits):
        a.update(reviewer=f"reader-{i%2}", family="anthropic", pages=[1], rationale="Checked figure 1.",
                 grounded=dict.fromkeys(a["grounded"], True), unsupported=0, central=True,
                 missed_limitation=False, useful=True, priority_appropriate=True, critical=False)
    return audits


class StudyTests(unittest.TestCase):
    def setUp(self):
        membership = patch.object(ev.preliminary, "protected", return_value={"arxiv:2612.99999"})
        membership.start()
        self.addCleanup(membership.stop)
        self.panel = ev.freeze(fixture(), day=DAY)
        self.results = observations(self.panel)

    def test_strata_fixed_independent_of_source_order(self):
        self.assertEqual(self.panel, ev.freeze(reversed(fixture()), day=DAY))
        self.assertEqual(len(self.panel["cases"]), 100)
        self.assertEqual(len(self.panel["audit"]), 24)
        self.assertEqual(len(self.panel["matched"]), 12)

    def test_missing_telemetry_or_one_reader_cannot_qualify(self):
        audits = inspections(self.panel, self.results)
        for i, a in enumerate(audits):
            a["reviewer"] = " READER" if i % 2 else "reader "
        self.assertFalse(ev.score(self.panel, self.results, audits)["criteria_met"])
        audits = inspections(self.panel, self.results)
        self.results[0]["input_tokens"] = None
        self.assertFalse(ev.score(self.panel, self.results, audits)["criteria_met"])

    def test_rare_unassessed_stratum(self):
        sample = fixture(500)
        for item in sample[4:]:
            item["flags"] = list(set(item["flags"] + ["assessed"]))
        panel = ev.freeze(sample, day=DAY, target=76)
        self.assertGreater(panel["counts"]["unassessed"], 0)
        self.assertTrue(any("assessed" not in row["flags"] for row in panel["cases"]
                            if row["context_id"] in panel["audit"]))
        self.assertLessEqual(set(self.panel["matched"]), set(self.panel["audit"]))
        self.assertEqual(len(ev.freeze(fixture(52), day=DAY)["cases"]), 52)
        self.assertTrue(all(f"priority-{i}" in self.panel["counts"] for i in range(5)))
        self.assertTrue(all(f"tier-{i}" in self.panel["counts"] for i in (1, 2, 3)))
        self.assertTrue(set(ev.FLAGS).issubset(self.panel["counts"]))
        self.assertEqual(set(ev.classify_flags("Appendix C. Table 1 shows a ≤ b.")),
                         {"table", "appendix", "math"})
        self.assertFalse(ev.classify_flags("tableware, meaningless text"))

    def test_invalid_or_duplicate_sources_are_not_silently_removed(self):
        cases = fixture()
        for bad in [dict(tier=True), dict(priority=5), dict(pages=0), dict(decision="pass"),
                    dict(context_id=cases[1]["context_id"]), dict(revision="2612.11111v3"),
                    dict(published="2026-12-20"), dict(canonical_id="arxiv:2612.99999", revision="2612.99999v1"),
                    dict(canonical_id=cases[1]["canonical_id"], revision="2612.00001v3")]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                ev.freeze([dict(cases[0], **bad)] + cases[1:], day=DAY)
        with self.assertRaises(ValueError):
            ev.freeze(cases[:49], day=DAY)

    def test_manifest_integrity_and_exact_source_hash(self):
        rows = fixture(50)
        rows[0]["revision"] = "sha256:" + "f"*64
        panel = ev.freeze(rows, day=DAY)
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "panel.json"
            pin = ev.save_panel(path, panel)
            self.assertEqual(path.stat().st_mode & 0o077, 0)
            self.assertEqual(ev.load_panel(path, pin), panel)
            with self.assertRaises(FileExistsError):
                ev.save_panel(path, panel)
            with self.assertRaises(ValueError):
                ev.load_panel(path, "a"*64)
            panel["cases"][0]["priority"] += 1
            path.write_bytes(ev._wire(panel) + b"\n")
            with self.assertRaises(ValueError):
                ev.load_panel(path, pin)

    def test_blind_inspection_and_technical_coverage(self):
        forms = ev.forms(self.panel, self.results)
        self.assertEqual(len(forms), 48)
        self.assertNotIn("route", json.dumps(forms))
        self.assertNotIn("canonical_id", json.dumps(forms))
        empty = ev.score(self.panel, [])
        self.assertEqual(empty["primary"]["unobserved"], 100)
        self.assertIsNone(empty["primary"]["usd_per_complete"])
        self.assertFalse(empty["criteria_met"])
        self.assertFalse(ev.score(self.panel, self.results)["criteria_met"])
        audited = ev.score(self.panel, self.results, inspections(self.panel, self.results))
        self.assertTrue(audited["criteria_met"])
        self.assertEqual(audited["primary"]["usd_per_complete"], .055)
        self.assertEqual(audited["primary"]["audit"]["grounded_fields"], 24*7)
        self.assertTrue(all(r["planned"] == 12 for r in audited["matched"].values()))
        self.assertTrue(all(r["audit"]["inspected"] == 12 for r in audited["matched"].values()))

    def test_missing_or_unresolved_tasks_never_count_as_success(self):
        self.results[0].update(status="pending", note_id=None, debit=None)
        self.results[1].update(status="invalid", note_id=None)
        self.results[2].update(full_coverage=False)
        data = ev.score(self.panel, self.results, inspections(self.panel, self.results))
        self.assertFalse(data["criteria_met"])
        self.assertEqual(data["primary"]["complete"], 97)
        self.assertIsNone(data["primary"]["usd_per_complete"])
        self.assertEqual(data["primary"]["technical_failures"], 2)
        self.assertEqual(data["primary"]["pending"], 1)

    def test_no_swapped_notes_duplicate_or_post_hoc_inspection(self):
        first = self.results[0]
        for change in (dict(debit=-1), dict(route="invented"), dict(input_tokens=True),
                       dict(note_id=None), dict(panel_id="OTHER"), dict(seconds=float("nan"))):
            with self.assertRaises(ValueError):
                ev.score(self.panel, [dict(first, **change)])
        with self.assertRaises(ValueError):
            ev.score(self.panel, [first, first])
        a = inspections(self.panel, self.results)[0]
        for change in (dict(note_id="x"), dict(central=1), dict(pages=[1000]), dict(rationale="")):
            with self.assertRaises(ValueError):
                ev.score(self.panel, self.results, [dict(a, **change)])
        with self.assertRaises(ValueError):
            ev.score(self.panel, self.results, [a, a])

    def test_acceptance_rejects_critical_errors_and_same_family(self):
        cases = self.results[:100]
        clean = inspections(self.panel, cases)
        for change in (dict(critical=True), dict(family="google")):
            with self.subTest(change=change):
                a = deepcopy(clean)
                a[0].update(change)
                self.assertFalse(ev.score(self.panel, cases, a)["criteria_met"])
        for a in clean[:2]:
            a["unsupported"] = 1
        self.assertFalse(ev.score(self.panel, cases, clean)["checks"]["unsupported"])

    def test_quality_boundaries_and_missing_ratings(self):
        cases = self.results[:100]
        clean = inspections(self.panel, cases)
        tests = [("central", False, 2, "central"), ("useful", False, 3, "useful"),
                 ("missed_limitation", True, 2, "limitations"),
                 ("priority_appropriate", False, 4, "reading_priority"),
                 ("grounded", dict.fromkeys(ev.preliminary.FIELDS, False), 2, "grounding")]
        for field, value, allowed, check in tests:
            with self.subTest(field=field):
                a = deepcopy(clean)
                for item in a[:allowed]:
                    item[field] = value
                self.assertTrue(ev.score(self.panel, cases, a)["criteria_met"])
                a[allowed][field] = value
                self.assertFalse(ev.score(self.panel, cases, a)["checks"][check])
        self.assertFalse(ev.score(self.panel, cases, clean[:-1])["checks"]["inspection"])

    def test_provider_delay_and_unresolved_cost_cannot_be_hidden_in_a_mean(self):
        records = self.results[:100]
        for r in records[:11]:
            r["seconds"] = 121
        records[0]["debit"] = None
        data = ev.score(self.panel, records, inspections(self.panel, records))
        self.assertIsNone(data["primary"]["usd_per_complete"])
        self.assertFalse(data["checks"]["settlement"])
        self.assertFalse(data["checks"]["latency"])
        self.assertEqual(data["primary"]["median_seconds"], 3)
        self.assertEqual(data["primary"]["p90_seconds"], 121)

    def test_cost_and_missing_stratum_gates_are_independent(self):
        panel = ev.freeze([dict(x, tier=1) for x in fixture(50)], day=DAY)
        records = observations(panel)
        records[0]["debit"] += 3_000_000_000
        data = ev.score(panel, records, inspections(panel, records))
        self.assertFalse(data["criteria_met"])
        self.assertFalse(data["checks"]["economic"])
        self.assertEqual(data["missing_strata"], ["tier-2", "tier-3"])
