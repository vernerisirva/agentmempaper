import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.export_index import MARKER, ROW_MARKER, check_pages_size, convert



def _main_job(workflow):
    """The job that restores, assesses and persists: paper-scout.yml's first job is the
    daily-run claim, which only reads state."""
    jobs = workflow["jobs"]
    return jobs["scout"] if "scout" in jobs else next(iter(jobs.values()))

class PublicExportTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.path = root / "data/papers.json"
        self.card = root / "papers/a.json"
        self.path.parent.mkdir()
        self.card.parent.mkdir()
        self.paper = {"canonical_id": "id-a", "detail_json": "papers/a.json",
                      "scholarly_quality": {"status": "uncertain", "coverage": {"n": 2},
                                            "evidence": [{"excerpt": "α" * 2000}]}}
        self.card.write_text(json.dumps(dict(self.paper, schema_version="extra")))
        skipped = {"canonical_id": "id-b", "scholarly_quality": {"evidence": [], "coverage": {}}}
        self.path.write_text(json.dumps([skipped, self.paper], indent=2, sort_keys=True))

    def test_round_trip_preserves_every_field_and_order(self):
        original = self.path.read_bytes()
        convert(self.path, for_git=True)
        self.assertEqual(self.path.read_bytes(), original)
        convert(self.path, for_git=True, threshold=1)
        index = self.path.read_bytes()
        self.assertLess(len(index), len(original))
        quality = json.loads(index)[1]["scholarly_quality"]
        self.assertIn(MARKER, quality)
        self.assertNotIn("evidence", quality)
        convert(self.path, for_git=True, threshold=1)
        self.assertEqual(self.path.read_bytes(), index)
        convert(self.path, for_git=False)
        convert(self.path, for_git=False)
        self.assertEqual(self.path.read_bytes(), original)

    def test_mismatched_card_cannot_replace_the_export(self):
        before = self.path.read_bytes()
        self.card.write_text(json.dumps(dict(self.paper, canonical_id="other")))
        with self.assertRaisesRegex(ValueError, "identity"):
            convert(self.path, for_git=True, threshold=1)
        self.assertEqual(self.path.read_bytes(), before)

    def test_large_metadata_index_roundtrip_and_stale_record_protection(self):
        extra = dict(self.paper, canonical_id="id-b", detail_json="papers/b.json", title="β",
                     scholarly_quality={"status":"not_assessed","evidence":[],"coverage":{}})
        self.card.with_name("b.json").write_text(json.dumps(extra))
        original = json.dumps([extra,self.paper],indent=2,sort_keys=True).encode()
        self.path.write_bytes(original)
        convert(self.path,for_git=True,threshold=1,row_threshold=1)
        before = self.path.read_bytes()
        self.assertTrue(all(ROW_MARKER in row for row in json.loads(before)))
        convert(self.path,for_git=True,threshold=1,row_threshold=1)
        self.assertEqual(before,self.path.read_bytes())
        convert(self.path,for_git=False)
        self.assertEqual(self.path.read_bytes(),original)
        self.path.write_bytes(before)
        self.card.with_name("b.json").write_text(json.dumps(dict(extra,title="wrong")))
        with self.assertRaisesRegex(ValueError,"differs"):
            convert(self.path,for_git=False)
        self.assertEqual(self.path.read_bytes(),before)

    def test_no_evidence_round_trip_and_cli_lookup(self):
        from argparse import Namespace
        from paper_scout.cli import _explain_paper
        from paper_scout.config import load_config
        row = dict(self.paper, title="Example paper", arxiv_id="2602.09789",
                   doi="10.1234/abc", scholarly_quality={})
        self.card.write_text(json.dumps(row))
        original = json.dumps([row], indent=2, sort_keys=True).encode()
        self.path.write_bytes(original)
        convert(self.path, for_git=True, threshold=1, row_threshold=len(original))
        self.assertIn(ROW_MARKER, json.loads(self.path.read_bytes())[0])
        for key in ("title", "doi", "arxiv_id"):
            query = Namespace(data_path=self.path, title=None, doi=None, arxiv_id=None)
            setattr(query, key, row[key])
            self.assertEqual(_explain_paper(query, load_config()), 0)
        convert(self.path, for_git=False)
        self.assertEqual(self.path.read_bytes(), original)

    def test_equal_but_differently_typed_card_cannot_advance_history(self):
        row = dict(self.paper, count=1)
        original = json.dumps([row], indent=2, sort_keys=True).encode()
        self.path.write_bytes(original)
        for different in (True, 1.0):
            self.card.write_text(json.dumps(dict(row, count=different)))
            with self.assertRaisesRegex(ValueError, "differs"):
                convert(self.path, for_git=True, threshold=1, row_threshold=1)
            self.assertEqual(self.path.read_bytes(), original)

    def test_pages_pack_is_lossless_idempotent_and_matches_read_only_measurement(self):
        root = self.path.parent.parent
        for path, obj in ((self.path, [dict(self.paper, number=1.0, flags=[1, True, None])]),
                          (self.card, dict(self.paper, excerpt="α\n  a  b", lone=chr(0xd800)))):
            path.write_text(json.dumps(obj, indent=2))
        page = root / "index.html"
        page.write_text("<pre>  preserve  whitespace  </pre>")
        other = self.path.with_name("coverage.json")
        other.write_text('{"keep":  1}')
        files = [self.path, self.card, page, other]
        before = [f.read_bytes() for f in files]
        expected = check_pages_size(root)
        self.assertEqual(before, [f.read_bytes() for f in files])
        self.assertLess(expected, sum(map(len, before)))
        self.assertEqual(expected, check_pages_size(root, pack=True))
        after = [f.read_bytes() for f in files]
        self.assertEqual(expected, sum(map(len, after)))
        self.assertEqual(before[2:], after[2:])
        for old, new in zip(before[:2], after[:2]):
            self.assertEqual(json.dumps(json.loads(old)), json.dumps(json.loads(new)))
        self.assertEqual(expected, check_pages_size(root, pack=True))
        self.assertEqual(after, [f.read_bytes() for f in files])

    def test_pack_refuses_unexpanded_or_ambiguous_downloads(self):
        convert(self.path, for_git=True, threshold=1)
        with self.assertRaisesRegex(ValueError, "expanded"):
            check_pages_size(self.path.parent, pack=True)
        for bad in ([{ROW_MARKER: "x"}], [{"value": float("nan")}]):
            self.path.write_text(json.dumps(bad))
            with self.assertRaises(ValueError):
                check_pages_size(self.path.parent, pack=True)
        self.path.write_text('[{"a":1,"a":2}]')
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            check_pages_size(self.path.parent, pack=True)
        self.path.write_text("[]")
        self.path.with_name("unexpected").symlink_to(self.card)
        with self.assertRaisesRegex(ValueError, "symbolic"):
            check_pages_size(self.path.parent, pack=True)

    def test_card_must_be_complete_and_numbers_cannot_lose_precision(self):
        for value in (json.dumps({ROW_MARKER: "x"}),
                      json.dumps({"scholarly_quality": {MARKER: "x"}}),
                      '{"fraction":1.00000000000000001}', '{"fraction":1e-500}',
                      '{"fraction":1e500}', '[]'):
            self.card.write_text(value)
            for pack in (False, True):
                with self.assertRaises(ValueError):
                    check_pages_size(self.card.parent, pack=pack)
                self.assertEqual(value, self.card.read_text())

    def test_only_ordinary_card_indentation_changes(self):
        from paper_scout.export_index import _compact_card_html
        path = self.card.with_suffix(".html")
        original = b'<!doctype html>\n   <p>first\n  second</p>\n    <a href="keep">next</a>'
        expected = b'<!doctype html>\n<p>first\n  second</p>\n<a href="keep">next</a>'
        path.write_bytes(original)
        check_pages_size(path.parent)
        self.assertEqual(path.read_bytes(), original)
        check_pages_size(path.parent, pack=True)
        self.assertEqual(path.read_bytes(), expected)
        self.assertEqual(_compact_card_html(expected), expected)
        for sensitive in (b"<PRE>", b"<script>", b"<svg>", b"<code>", b"<textarea>",
                          b"<p style='white-space:pre'>", b'<div\n class="x">', b"<!-- note -->"):
            self.assertEqual(_compact_card_html(original + sensitive), original + sensitive)

    def test_oversized_expanded_site_cannot_advance_history(self):
        with self.path.open("wb") as stream:
            stream.truncate(1_000_000_000)
        with self.assertRaisesRegex(ValueError,"capacity"):
            check_pages_size(self.path.parent)

    def test_stale_evidence_blocks_publication(self):
        convert(self.path, for_git=True, threshold=1)
        index = self.path.read_bytes()
        self.paper["scholarly_quality"]["evidence"] = []
        self.card.write_text(json.dumps(self.paper))
        with self.assertRaisesRegex(ValueError, "original export"):
            convert(self.path, for_git=False)
        self.assertEqual(self.path.read_bytes(), index)

    def test_detail_path_cannot_leave_track(self):
        self.paper["detail_json"] = "../papers/other.json"
        self.path.write_text(json.dumps([self.paper]))
        with self.assertRaisesRegex(ValueError, "detail path"):
            convert(self.path, for_git=True, threshold=1)

    def test_both_writers_index_before_the_guard_and_restore_before_upload(self):
        import yaml
        root = Path(__file__).resolve().parents[1]
        for name in ("paper-scout.yml", "paper-scout-backfill.yml"):
            workflow = yaml.safe_load((root / ".github/workflows" / name).read_text())
            steps = _main_job(workflow)["steps"]
            upload = next(s for s in steps if s.get("name") == "Upload reports and logs")
            self.assertEqual(upload["if"], "success()")
            self.assertEqual(upload["with"]["path"].splitlines(), ["reports/paper_scout/", "*.log"])
            pages = next(s for s in steps if "actions/upload-pages-artifact" in s.get("uses", ""))
            self.assertEqual(pages["with"]["path"], "${{ runner.temp }}/scout-pages")
            actions = "\n".join(s.get("run", s.get("uses", "")) for s in steps)
            self.assertLess(actions.index("export_index git"), actions.index("check_generated_file_sizes.py"))
            self.assertLess(actions.index("git push"), actions.index("pages_site stage"))
            self.assertLess(actions.index("pages_site stage"), actions.index("public_release"))
            self.assertLess(actions.index("public_release"), actions.index("actions/upload-pages-artifact"))
            stage, release = [s for s in steps if "pages_site stage" in s.get("run", "")
                              or "public_release" in s.get("run", "")]
            self.assertNotIn("if", stage)
            self.assertNotIn("if", release)
            self.assertNotIn("env", stage)
            self.assertEqual(release["env"], {"GH_TOKEN": "${{ github.token }}"})
            self.assertIn('"$RUNNER_TEMP/scout-downloads"', release["run"])
            if name == "paper-scout.yml":
                self.assertLess(actions.index("export_index pages"), actions.index("check_paper_scout_site.py"))
            else:
                self.assertLess(actions.index("pages_site measure"), actions.index("export_index git"))
                self.assertLess(actions.index("check_generated_file_sizes.py"), actions.index("paper_scout_state.py persist"))
