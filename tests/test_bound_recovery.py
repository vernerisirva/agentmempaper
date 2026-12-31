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


class Recovery(unittest.TestCase):
    def test_exact_pins_converge_without_network_fallback(self):
        for prefix in ("arxiv.org/html/", "export.arxiv.org/pdf/", "doi.org/10.48550/arXiv."):
            raw = {"locations": [{"landing_page_url": "https://" + prefix + "2609.12345v2#details"}]}
            c = replace(paper, url=None, raw=raw)
            with patch.object(m, "_read", return_value=(pdf, "application/pdf")) as read, patch.object(
                m, "extract_large_pdf", side_effect=document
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
