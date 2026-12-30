import copy
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, UTC
from io import BytesIO
import hashlib
import json
from types import SimpleNamespace
import unittest
from unittest.mock import patch, Mock
from urllib.error import HTTPError

from paper_scout import manuscript_access as m
from paper_scout.full_text import ExtractedPage, FullTextDocument, ManuscriptTooLarge
from paper_scout.models import PaperCandidate
from paper_scout.operational_eligibility import retry_state
from paper_scout.config import load_config

paper = PaperCandidate("Updating virtual agents", [], "", "arxiv", "2609.12345",
                       arxiv_id="2609.12345", url="https://arxiv.org/abs/2609.12345v2")
other = PaperCandidate(paper.title, [], "", "openalex", "example", doi="10.5281/zenodo.234")
settings = load_config(track_id="agent_memory").quality.full_text
pdf = b"%PDF-1.6 test"
link = "https://zenodo.org/api/records/234/files/Paper%20one.pdf/content"
record = {"id": 234, "doi": other.doi, "conceptrecid": 233, "conceptdoi": "10.5281/zenodo.233",
          "status": "published", "submitted": True,
          "metadata": {"access_right": "open", "license": {"id": "cc-by-4.0"},
                       "title": paper.title, "resource_type": {"type": "publication", "subtype": "preprint"}},
          "files": [{"key": "Paper one.pdf", "size": len(pdf), "links": {"self": link},
                     "checksum": "md5:" + hashlib.md5(pdf, usedforsecurity=False).hexdigest()}]}


def document(payload, url, *_):
    return FullTextDocument(url, [ExtractedPage(1, paper.title)], hashlib.sha256(payload).hexdigest(), True)


class Access(unittest.TestCase):
    def test_exact_revision_and_no_other_source(self):
        for raw in ({}, {"entry_id": paper.url}):
            with patch.object(m, "_read", return_value=(pdf, "application/pdf")) as read, \
                 patch.object(m, "extract_large_pdf", side_effect=document):
                doc, reason = m.acquire(replace(paper, raw=raw), settings, None, None, False)
                self.assertIsNone(reason)
                self.assertEqual(doc.source_url, "https://arxiv.org/pdf/2609.12345v2")
                self.assertEqual(read.call_count, 1)
        for changed in (replace(paper, arxiv_id="2610.12345"),
                        replace(paper, raw={"entry_id": paper.url[:-1]+"3"})):
            with patch.object(m, "_read") as read:
                self.assertEqual(m.acquire(changed, settings, None, None, False), (None, "version_mismatch"))
                read.assert_not_called()

    def test_exact_version_wrong_bytes_or_title(self):
        for mismatch, reason in (("Different title", "identity_mismatch"),
                                 (paper.title + " arXiv:2609.12345v3", "version_mismatch")):
            doc = replace(document(pdf, "https://arxiv.org/pdf/2609.12345v2"), pages=[ExtractedPage(1,mismatch)])
            with patch.object(m, "_read", return_value=(pdf, "application/pdf")), \
                 patch.object(m, "extract_large_pdf", return_value=doc):
                self.assertEqual(m.acquire(paper, settings, None, None, False), (None, reason))

    def test_public_doi_exact_path_and_file(self):
        for payload in (pdf, pdf[:-1]+b"x"):
            with patch.object(m, "_read", side_effect=[(json.dumps(record).encode(),"application/json"),
                                                        (payload,"application/pdf")]) as read, \
                 patch.object(m, "extract_large_pdf", side_effect=document):
                doc, reason = m.acquire(other, settings, None, None, False)
                self.assertEqual([x.args[0] for x in read.call_args_list],
                                 ["https://zenodo.org/api/records/234", link])
                if payload == pdf:
                    self.assertEqual(doc.source_url, link)
                else:
                    self.assertEqual(reason, "unverified_file")
                    self.assertIsNone(doc)

    def test_refuse_mutable_or_ambiguous_source(self):
        for change in ({"id": 1}, {"doi": "10.5281/zenodo.233"}, {"status":"draft"}, {"conceptrecid":234},
                       {"submitted":False}, {"files":record["files"]*2}, {"files":[]},
                       {"files":[dict(record["files"][0], links={"self":"https://example.com/other.pdf"})]},
                       {"files":[dict(record["files"][0], size=500)]}):
            with self.assertRaises(m.Refusal):
                m.zenodo_source(other,record | change,250)
        for key,value in (("title","other"), ("access_right","restricted"),("license",{}),
                          ("resource_type",{"type":"dataset"})):
            with self.assertRaises(m.Refusal):
                m.zenodo_source(other,record | {"metadata":record["metadata"] | {key:value}},250)

    def test_restrictions_and_dedup(self):
        plain = replace(paper,url=None)
        loc = ["https://arxiv.org/pdf/2609.12345", "https://arxiv.org/pdf/2609.12345.pdf"]
        for code, why in ((429,"rate_limited"),(403,"access_restricted"),(404,"obsolete_link"),
                          (503,"transient_network"),(302,"unverified_redirect")):
            get = Mock(side_effect=HTTPError("test",code,"private details",{},None))
            self.assertEqual(m.acquire(plain,settings,lambda:loc,get,False),(None,why))
            self.assertEqual(get.call_count,1)
        self.assertEqual(m.acquire(plain,settings,lambda:[],None,False),(None,"missing_url"))
        fetch=Mock(side_effect=ManuscriptTooLarge())
        self.assertEqual(m.acquire(plain,settings,lambda:list("abcde"),fetch,False),(None,"pdf_size"))
        self.assertEqual(fetch.call_count,3)

    def test_no_truncated_or_redirected_payloads(self):
        for path, size, error in ((link,15,TimeoutError),(link,16,m.Refusal),("https://example.com",1,m.Refusal)):
            res=BytesIO(b"short")
            res.status=200
            res.geturl=lambda:path
            res.headers={"Content-Length":str(size)}
            with patch.object(m,"build_opener") as op, self.assertRaises(error):
                op.return_value.open.return_value=res
                m._read(link,15,10)
        res=BytesIO(b"unbounded")
        res.status=200
        res.geturl=lambda:link
        res.headers={}
        with patch.object(m,"build_opener") as op, self.assertRaises(m.Refusal):
            op.return_value.open.return_value=res
            m._read(link,4,10)

    def test_cooldown_does_not_reset_budget(self):
        now=datetime(2026,12,30,tzinfo=UTC)
        def trial(reason,hours,attempts=1):
            row=dict(assessed_at=(now-timedelta(hours=hours)).isoformat(),assessment_scope="metadata",
                     execution={"outcome":"manuscript_unavailable","access_failure":reason,"calls":[]})
            return retry_state("test",[row]*attempts,now=now)
        self.assertTrue(trial("transient_network",21).eligible)
        self.assertFalse(trial("transient_network",19).eligible)
        self.assertFalse(trial("missing_url",36).eligible)
        self.assertTrue(trial("missing_url",72).eligible)
        self.assertFalse(trial("access_restricted",96).eligible)
        self.assertEqual(trial("missing_url",200,3).reason,"retry_budget_exhausted")
        self.assertTrue(trial(None,21).eligible)

    def test_no_scientific_receipt_changes(self):
        @dataclass
        class Example:
            execution: dict
        for execution in ({"outcome":"success"},{"outcome":"integrity_failure","calls":[{}]},
                          {"outcome":"adjudication_deferred"},{"outcome":"manuscript_unavailable","budget_stop":"stop"}):
            x=Example(execution)
            self.assertIs(m.annotate(x,"missing_url"),x)
        x=Example({"outcome":"text_coverage_failure"})
        self.assertEqual(m.annotate(x,None).execution["access_failure"],"insufficient_coverage")

    def test_conflicting_locations_and_visible_version(self):
        for candidate, urls in [(paper, [paper.url[:-1]+"3.pdf?download=1"]),
                                 (paper,[paper.url[:-1]+"3#page=1"]), (other, [paper.url]),
                                (paper,[paper.url.replace("2609","2610")])]:
            self.assertEqual(m.acquire(candidate,settings,lambda:urls,None,False),(None,"version_mismatch"))
        for label in ("arXiv: 2609.12345 v3", "arXiv: 2610.12345"):
            doc = replace(document(pdf, paper.url.replace("abs","pdf")),
                          pages=[ExtractedPage(1,paper.title+" "+label)])
            with patch.object(m, "_read", return_value=(pdf,"application/pdf")), \
                 patch.object(m, "extract_large_pdf", return_value=doc):
                self.assertEqual(m.acquire(paper,settings,None,None,False),(None,"version_mismatch"))

    def test_unavailable_stored_before_any_provider(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from paper_scout.state import PaperStore
        from paper_scout.models import ClassificationResult
        from paper_scout.quality_service import assess_and_store_candidate
        from test_promotion_gate import ENV
        with patch.dict("os.environ", ENV, clear=True), TemporaryDirectory() as tmp, patch.object(m,"acquire",return_value=(None,"obsolete_link")), \
             patch("paper_scout.quality_service.credential_preflight",return_value=SimpleNamespace(ok=True)), \
             patch("paper_scout.promotion_gate.HttpClient") as provider:
            store=PaperStore(Path(tmp)/"test.sqlite3")
            assess_and_store_candidate(load_config(track_id="agent_memory").quality,store,paper,"test",
                                       ClassificationResult(90,"relevant","fixture"),operational_access=True)
            run=store.get_current_quality_assessment("test").execution
            self.assertEqual(run["outcome"],"manuscript_unavailable")
            self.assertEqual(run["access_failure"],"obsolete_link")
            self.assertFalse(run.get("calls"))
            self.assertFalse(provider.return_value.mock_calls)
