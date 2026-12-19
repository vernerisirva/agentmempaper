import gzip
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest

from paper_scout.config import TRACK_SITES
from paper_scout.export_index import convert
from paper_scout.pages_site import _chunks, _json, build


REV = "b" * 40


class PublicSiteTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.root = self.directory / "docs"
        self.card = dict(canonical_id="arxiv:0000.00000", title="A <title> & markup",
                         abstract_summary="<script>bad()</script>", assessment_label="Passed",
                         url="javascript:bad()", detail_page="papers/p.html", detail_json="papers/p.json",
                         scholarly_quality=dict(evidence=[{"text": "δ"}], coverage="all", status="ok"))
        for _, name in TRACK_SITES.values():
            base = self.root / name
            (base / "data").mkdir(parents=True)
            (base / "papers").mkdir()
            (base / "papers/p.json").write_text(json.dumps(self.card))
            (base / "papers/p.html").write_text('<main class="page"><a href="p.json">JSON</a></main>')
            (base / "data/papers.json").write_text(json.dumps([self.card]))
            (base / "index.html").write_text('<nav></nav><a href="data/papers.json">JSON</a>')
            (base / "data/papers.bib").write_text("@article")
            (base / "data/papers.csv").write_text("a,b")
            (base / "style.css").write_text("body {}")
        self.pages = self.directory / "pages"
        self.downloads = self.directory / "downloads"

    def test_build_keeps_urls_and_ordered_complete_data(self):
        expected = build(self.root, REV)
        size = build(self.root, REV, self.pages, self.downloads)
        self.assertEqual(size, expected)
        self.assertEqual(size, sum(p.stat().st_size for p in self.pages.rglob("*") if p.is_file()))
        manifest = json.loads((self.downloads / "manifest.json").read_bytes())
        self.assertEqual(len(manifest["parts"]), len(TRACK_SITES))
        landing = (self.pages / "downloads.html").read_text()
        self.assertIn("Agent Memory data", landing)
        for track, (_, name) in TRACK_SITES.items():
            if name != ".":
                self.assertIn(f'href="{name}/downloads.html"', landing)
            dest, original = self.pages / name, self.root / name
            html = (dest / "papers/p.html").read_text()
            self.assertIn("A &lt;title&gt; &amp; markup", html)
            self.assertNotIn("<script>bad", html)
            self.assertNotIn("javascript:", html)
            self.assertIn(sha256((original / "papers/p.html").read_bytes()).hexdigest(), html)
            self.assertIn("downloads.html", (dest / "index.html").read_text())
            self.assertTrue((dest / "paper.js").exists())
            pointer = json.loads((dest / "papers/p.json").read_bytes())
            self.assertEqual(pointer["canonical_id"], self.card["canonical_id"])
            self.assertIn(pointer["url"], html)
            self.assertTrue(pointer["url"].endswith(str(Path(REV) / "docs" / name / "papers/p.json")))
            self.assertEqual(pointer["sha256"], sha256((original / "papers/p.json").read_bytes()).hexdigest())
            self.assertEqual(json.loads((original / "papers/p.json").read_bytes()), self.card)
            part, = json.loads((dest / "data/papers.json").read_bytes())["parts"]
            self.assertIn(part["url"], (dest / "downloads.html").read_text())
            self.assertIn(track, part["name"])
            self.assertIn(REV, part["url"])
            data = (self.downloads / part["name"]).read_bytes()
            self.assertEqual(part["sha256"], sha256(data).hexdigest())
            self.assertEqual(json.loads(gzip.decompress(data)), [self.card])
            self.assertEqual((dest / "data/papers.csv").read_text(), "a,b")

    def test_radar_compression_and_pinned_fallback(self):
        source = b'{"papers":[]}'
        (self.root / "data/radar.json").write_bytes(source)
        (self.root / "radar.html").write_text('<div data-index="data/radar.json"></div>')
        build(self.root, REV, self.pages, self.downloads)
        self.assertFalse((self.pages / "data/radar.json").exists())
        self.assertEqual(source, gzip.decompress((self.pages / "data/radar.json.gz").read_bytes()))
        html = (self.pages / "radar.html").read_text()
        self.assertIn(REV + "/docs/data/radar.json", html)
        self.assertIn("data/radar.json.gz", html)

    def test_deploy_only_reproduces_compact_and_full_indexes(self):
        path = self.root / "data/papers.json"
        convert(path, for_git=True, threshold=0)
        build(self.root, REV, self.pages, self.downloads)
        convert(path, for_git=False)
        other = self.directory / "other"
        build(self.root, REV, self.directory / "restored", other)
        for part in self.downloads.iterdir():
            self.assertEqual(part.read_bytes(), (other / part.name).read_bytes())

    def test_static_caption_preserves_hold_and_reconciled_receipt_link(self):
        caption = ('Paper Scout assessment · Assessment claim held · '
                   '<a href="../../engram/papers/p.html">Current research card and receipt</a>')
        (self.root / "papers/p.html").write_text(
            f'<main class="page"><p class="eyebrow">{caption}</p><a href="p.json">JSON</a></main>')
        build(self.root, REV, self.pages, self.downloads)
        html = (self.pages / "papers/p.html").read_text()
        self.assertIn(caption, html)
        self.assertNotIn("Passed", html)

    def test_chunk_boundary_and_bad_numbers(self):
        rows = [dict(id="π"), dict(id=chr(0xd800)), dict(id="π")]
        limit = len(_json(rows[:2]))
        chunks = list(_chunks(rows, limit))
        self.assertEqual([count for count, _ in chunks], [2, 1])
        self.assertEqual([x for _, raw in chunks for x in json.loads(raw)], rows)
        self.assertEqual(list(_chunks([])), [(0, b"[]")])
        with self.assertRaises(ValueError):
            list(_chunks(rows, 5))
        with self.assertRaises(ValueError):
            list(_chunks([{"n": float("nan")}]))

    def test_no_private_files_links_or_stale_destinations(self):
        bad = self.root / "db.sqlite3"
        bad.touch()
        with self.assertRaises(ValueError):
            build(self.root, REV)
        bad.unlink()
        (self.root / "alias").symlink_to(self.root / "index.html")
        with self.assertRaises(ValueError):
            build(self.root, REV)
        with self.assertRaises(ValueError):
            build(self.root, REV, self.root / "copy", self.downloads)
        self.pages.mkdir()
        with self.assertRaises(FileExistsError):
            build(self.root, REV, self.pages, self.downloads)

    def test_mismatched_download_or_missing_original_stops_publication(self):
        path = self.root / "papers/p.json"
        path.write_text(json.dumps(dict(self.card, detail_page="papers/different.html")))
        with self.assertRaises(ValueError):
            build(self.root, REV)
        path.write_text(json.dumps(self.card))
        path.with_suffix(".html").write_text("<main></main>")
        with self.assertRaises(ValueError):
            build(self.root, REV)
