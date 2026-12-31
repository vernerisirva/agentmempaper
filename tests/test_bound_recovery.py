"""Synthetic exact-revision metadata and isolated extraction regressions."""

from dataclasses import replace
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from paper_scout import full_text as ft, manuscript_access as m
from test_manuscript_access import paper, settings, document, pdf

TEXT = "We evaluated paired synthetic cases under identical settings. " * 4


class Page(dict):
    def __init__(self, fallback, ordinary="", images=False):
        super().__init__({"/Resources": {"/Font": 1, "/XObject": int(images)}})
        self.plain = ordinary
        self.fallback = fallback
        self.calls = []

    def extract_text(self, **kw):
        self.calls.append(kw)
        return self.fallback if kw else self.plain


def pinned(payload, url, *_):
    doc = document(payload, url)
    return replace(doc, pages=[ft.ExtractedPage(1, paper.title + " arXiv:2609.12345v2")])


class Recovery(unittest.TestCase):
    def test_exact_pins_converge_without_network_fallback(self):
        for prefix in ("arxiv.org/html/", "export.arxiv.org/pdf/", "doi.org/10.48550/arXiv."):
            raw = {"locations": [{"landing_page_url": "https://" + prefix + "2609.12345v2#details"}]}
            c = replace(paper, url=None, raw=raw)
            with patch.object(m, "_read", return_value=(pdf, "application/pdf")) as read, patch.object(
                m, "extract_large_pdf", side_effect=pinned
            ) as extract:
                doc, reason = m.acquire(c, settings, None, None, False)
            self.assertIsNone(reason)
            self.assertEqual(read.call_count, 1)
            extract.assert_called_once()
            self.assertIs(extract.call_args.args[-1], True)
            self.assertEqual(doc.source_url, "https://arxiv.org/pdf/2609.12345v2")

    def test_conflicts_refused_and_no_latest_guess(self):
        for suffix in ("2609.12345v3", "2609.12346v2"):
            c = replace(
                paper, raw={"primary_location": {"pdf_url": "https://export.arxiv.org/pdf/" + suffix}}
            )
            with patch.object(m, "_read") as read:
                self.assertEqual(m.acquire(c, settings, None, None, False), (None, "version_mismatch"))
                read.assert_not_called()
        for url in (
            "https://arxiv.org/html/2609.12345",
            "https://export.arxiv.org.evil.test/pdf/2609.12345v3",
        ):
            self.assertIsNone(m.arxiv_revision(replace(paper, url=url)))

    def test_doi_conflict_cannot_be_overwritten(self):
        for doi in (
            "10.48550/arXiv.2609.12345v3",
            "10.48550/arXiv.2609.12346v2",
            "10.48550/arXiv.2609.12345v0",
        ):
            c = replace(paper, doi=doi, url="https://arxiv.org/html/2609.12345v2")
            with patch.object(m, "_read") as read:
                self.assertEqual(m.acquire(c, settings, None, None, False), (None, "version_mismatch"))
                read.assert_not_called()

    def extract(self, pages, limit, count=20, normalize=True):
        with patch("pypdf.PdfReader", return_value=SimpleNamespace(pages=pages)):
            return ft._extract_pdf(
                pdf, "https://arxiv.org/pdf/2609.12345v2", count, limit, normalize_crlf=normalize
            )

    def test_lossless_only_when_every_canonical_page_fits(self):
        raw = TEXT + "\r\n" + TEXT + "\r\n"
        pages = [Page("", raw), Page("", raw)]
        large = self.extract(pages, 5000)
        limit = len(raw) * 2 - 4
        self.assertFalse(self.extract(pages, limit, normalize=False).complete)
        compact = self.extract(pages, limit)
        self.assertEqual(large.content_hash, compact.content_hash)
        self.assertTrue(compact.complete)
        self.assertEqual(compact.coverage["before_line_normalization"], len(raw) * 2)
        self.assertEqual(
            [ft.canonical_manuscript_text(p.text) for p in large.pages], [p.text for p in compact.pages]
        )
        self.assertFalse(self.extract(pages, limit - 1).complete)
        self.assertFalse(self.extract(pages, limit, 1).complete)

    def test_empty_or_partially_decoded_never_repaired(self):
        for defect in ("\ufffd", "\ud800", "(cid:4)", ft.EXTRACTION_GAP, "\x00"):
            raw = TEXT + defect + "\r\n"
            self.assertFalse(self.extract([Page("", raw)], len(raw) - 1).complete)
        # A layout header could conceal inline images or unknown glyphs. Never
        # substitute it for empty text, including pages without /XObject.
        for images in (False, True):
            bad = Page(TEXT, images=images)
            doc = self.extract([bad, Page("", TEXT + "\r\n")], len(TEXT) + 1)
            self.assertFalse(doc.complete)
            self.assertEqual(doc.coverage["unreadable_pages"], [1])
            self.assertEqual(bad.calls, [{}])

    def test_new_revision_requires_matching_document_version(self):
        c = replace(paper, url="https://arxiv.org/html/2609.12345v2")
        for label in (
            "",
            " arXiv:2609.12345",
            " arXiv:2609.12345v1",
            " arXiv:2609.12345v2 arXiv:2609.12345v3",
        ):

            def example(data, url, *_):
                return replace(document(data, url), pages=[ft.ExtractedPage(1, paper.title + label)])

            with patch.object(m, "_read", return_value=(pdf, "application/pdf")) as read, patch.object(
                m, "extract_large_pdf", side_effect=example
            ):
                note = {}
                self.assertEqual(
                    m.acquire(c, settings, None, None, False, observations=note), (None, "version_mismatch")
                )
                self.assertTrue(note["added_pin"])
                self.assertEqual(read.call_count, 1)

    def test_bad_metadata_never_falls_through_to_another_version(self):
        for c in (
            replace(paper, source_id="2609.12345v1"),
            replace(paper, raw={"entry_id": "https://arxiv.org/pdf/2609.12345v1/"}),
            replace(paper, raw={"entry_id": "https://arxiv.org/pdf/2609.12345v0"}),
            replace(paper, raw={"locations": [{"pdf_url": "https://arxiv.org/pdf/2609.12345v3"}]}),
        ):
            with patch.object(m, "_read") as read:
                self.assertEqual(m.acquire(c, settings, None, None, False), (None, "version_mismatch"))
                read.assert_not_called()

    def test_missing_page_and_lossy_character_cap_prevent_dispatch(self):
        from test_promotion_gate import fixture, ENV, Models
        from paper_scout.promotion_gate import assess_promotion
        from paper_scout.promotion_protocol import identity_from_document

        candidate, reference, _, seed = fixture()
        raw = reference.text.replace("\n", "\r\n")
        for missing, margin in ((True, 0), (False, -1), (False, 0)):
            pages = [Page("", raw)] + ([Page("")] if missing else [])
            doc = self.extract(pages, len(reference.text) + margin)
            selected = ft.select_assessment_text(candidate, doc, max_prompt_characters=30000)
            identity = identity_from_document(candidate, doc)
            self.assertTrue(identity["verified"])
            selected = replace(selected, coverage={**selected.coverage, "manuscript_identity": identity})
            bound = replace(seed, full_text_url=doc.source_url, source_content_hash=doc.content_hash)
            models = Models()
            with patch.dict("os.environ", ENV, clear=True):
                result = assess_promotion(candidate, selected, bound, "llm", http=models)
            if missing or margin:
                self.assertEqual(models.payloads, [])
                self.assertEqual(result.execution["outcome"], "text_coverage_failure")
                self.assertIn("extraction_incomplete", result.execution["coverage_gate"]["reasons"])
            else:
                self.assertEqual(result.execution["outcome"], "success")
                self.assertEqual(len(models.payloads), 2)

    def test_passive_counts_are_fixed_and_independent_of_publication(self):
        from paper_scout.operational_run import OperationalMetrics

        stats = OperationalMetrics()
        note = dict(added_pin=True, normalized=True, retrieved=True, other="must never leave")
        m.measure_access(stats.access_recovery, note, "manuscript_unavailable", "success", 2)
        m.measure_access(
            stats.access_recovery,
            dict(retrieved=False, conflict=True),
            "text_coverage_failure",
            "manuscript_unavailable",
            0,
        )
        data = stats.to_dict()["access_recovery_v1"]
        self.assertEqual(
            (data["observed"], data["prior_access_completed"], data["prior_coverage_completed"]), (2, 1, 0)
        )
        self.assertEqual(
            (data["added_pin_dispatched"], data["normalized_completed"], data["conflict"]), (1, 1, 1)
        )
        self.assertTrue(all(type(v) is int for v in data.values()))
        self.assertNotIn("other", data)

    def test_only_exact_legacy_links_can_omit_new_version_proof(self):
        for url in (paper.url + "/", " " + paper.url, paper.url + " "):
            c = replace(paper, url=url)
            with patch.object(m, "_read", return_value=(pdf, "application/pdf")), patch.object(
                m, "extract_large_pdf", side_effect=document
            ):
                note = {}
                self.assertEqual(
                    m.acquire(c, settings, None, None, False, observations=note), (None, "version_mismatch")
                )
                self.assertTrue(note["added_pin"])

    def test_external_pins_survive_versionless_normalization(self):
        import json
        from paper_scout.fetchers.semantic_scholar import parse_semantic_scholar_results

        for key in ("ArXiv", "ARXIV", "DOI", "doi"):
            record = dict(
                paperId="fake",
                title=paper.title,
                openAccessPdf={"url": "https://export.arxiv.org/pdf/2609.12345v2"},
            )
            ext = {"ArXiv": paper.arxiv_id}
            if key == "doi":
                record["doi"] = "https://doi.org/10.48550/arXiv.2609.12345v1"
            else:
                ext[key] = ("10.48550/arXiv." if key == "DOI" else "") + "2609.12345v1"
            record["externalIds"] = ext
            (c,) = parse_semantic_scholar_results(json.dumps(dict(data=[record])))
            for item in (c, replace(c, source="openalex", doi=None)):
                with patch.object(m, "_read") as read:
                    self.assertEqual(
                        m.acquire(item, settings, lambda: ft.locate_full_text_urls(item), None, False),
                        (None, "version_mismatch"),
                    )
                    read.assert_not_called()
