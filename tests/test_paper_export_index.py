import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.export_index import MARKER, convert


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
            actions = "\n".join(s.get("run", s.get("uses", "")) for s in steps)
            self.assertLess(actions.index("export_index git"), actions.index("check_generated_file_sizes.py"))
            self.assertLess(actions.index("git push"), actions.rindex("export_index pages"))
            self.assertLess(actions.rindex("export_index pages"), actions.index("actions/upload-pages-artifact"))
            if name == "paper-scout.yml":
                self.assertLess(actions.index("export_index pages"), actions.index("check_paper_scout_site.py"))
