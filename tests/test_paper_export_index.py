import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.export_index import MARKER, ROW_MARKER, check_pages_size, convert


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
            steps = next(iter(workflow["jobs"].values()))["steps"]
            upload = next(s for s in steps if s.get("name") == "Upload reports and logs")
            self.assertEqual(upload["if"], "success()")
            actions = "\n".join(s.get("run", s.get("uses", "")) for s in steps)
            self.assertLess(actions.index("export_index git"), actions.index("check_generated_file_sizes.py"))
            self.assertLess(actions.index("git push"), actions.rindex("export_index pages"))
            self.assertLess(actions.rindex("export_index pages"), actions.index("actions/upload-pages-artifact"))
            if name == "paper-scout.yml":
                self.assertLess(actions.index("export_index pages"), actions.index("check_paper_scout_site.py"))
            else:
                self.assertLess(actions.index("export_index measure"), actions.index("export_index git"))
                self.assertLess(actions.index("check_generated_file_sizes.py"), actions.index("paper_scout_state.py persist"))
