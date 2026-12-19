from hashlib import sha256
from pathlib import Path
import json
import re
import tempfile
import unittest
from urllib.parse import parse_qs

from paper_scout.feed import STATUS, settings, write_research_guide
from paper_scout.pages_site import _card


class ResearchPathsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_examples_are_separate_from_real_papers_and_filters_exist(self):
        write_research_guide(self.root)
        html = (self.root / "research.html").read_text()
        self.assertIn("fictional", html)
        self.assertEqual(re.findall('data-example="([A-D])"', html), list("ABCD"))
        links = re.findall('href="index.html\\?([^"]+)"', html)
        self.assertEqual(12, len(links))
        for query in links:
            fields = parse_qs(query.replace("&amp;", "&"))
            self.assertTrue(fields and fields.keys() <= {"category", "search", "status"})
            for topic in fields.get("category", []):
                self.assertIn(topic, settings()["topics"])
            for state in fields.get("status", []):
                self.assertIn(state, STATUS)

    def render(self, label, *, matches=None, earlier=False, block_text="source", **changes):
        primary = dict(canonical_id="id", source_content_hash="same", context_id="ctx", evidence_ids=["block"],
                       scoped_contribution="<img onerror=alert()>", claim_evidence_alignment="Match",
                       limitations="Small sample")
        primary.update(changes)
        scan = dict(version="reviewer-directed-v1", matches=matches or [])
        block = dict(text=block_text, content_hash=sha256(b"source").hexdigest(), evidence_id="block")
        quality = dict(source_content_hash="same",
                       coverage=dict(evidence_context_id="ctx", source_content_hash="same"),
                       evidence=[dict(context_id="ctx", evidence_ids=["block"], source_blocks=[block])],
                       promotion=dict(primary=primary, outcome="success", injection_scan=scan, provenance_status="pass"))
        path = self.root / "p.json"
        path.write_text(json.dumps(dict(canonical_id="id", title="Example", detail_json="papers/p.json",
                                        assessment_earlier_revision=earlier, detail_page="papers/p.html",
                                        scholarly_quality=quality)))
        source = (f'<main class="page"><p class="eyebrow">Paper Scout assessment · {label}</p>'
                  '<a href="p.json">record</a></main>').encode()
        path.with_suffix(".html").write_bytes(source)
        _, html = _card(path, ".", "a" * 40)
        self.assertIn(sha256(source).hexdigest(), html.decode())
        return html.decode()

    def test_notes_preserve_the_actual_decision_and_escape_model_text(self):
        for state in ("screened", "inconclusive", "insufficient"):
            html = self.render(STATUS[state])
            self.assertIn("Primary AI reviewer", html)
            self.assertIn(STATUS[state], html)
            self.assertIn("&lt;img", html)
            self.assertNotIn("<img", html)
            self.assertNotIn("Useful with limitations", html)

    def test_notes_absent_on_holds_aliases_revisions_and_unbound_evidence(self):
        alternate = 'Passed AI screen · <a href="other.html">Current research card and receipt</a>'
        for label in [alternate] + [v for k, v in STATUS.items()
                                    if k not in ("screened", "inconclusive", "insufficient")]:
            self.assertNotIn("reading-notes", self.render(label))
        for change in (dict(canonical_id="other"), dict(source_content_hash="old"),
                       dict(context_id="other"), dict(evidence_ids="block"), dict(evidence_ids=["unknown"]),
                       dict(evidence_ids=[]), dict(limitations=" "), dict(earlier=True), dict(block_text="changed")):
            self.assertNotIn("reading-notes", self.render(STATUS["screened"], **change))

    def test_inconclusive_with_reviewer_directed_text_has_no_notes(self):
        self.assertNotIn("reading-notes", self.render(STATUS["inconclusive"], matches=["instruction"]))
