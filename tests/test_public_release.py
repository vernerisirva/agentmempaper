"""Offline publication checks. No real credentials, releases, downloads or Git mutations."""
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import public_release as publisher


REVISION = "a" * 40
TAG = "scout-data-" + REVISION
ROOT = f"/repos/{publisher.REPOSITORY}/"


class PublicReleaseTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name) / "scout-downloads"
        self.directory.mkdir()
        self.manifest = self.directory / "manifest.json"
        self.rows = {
            "agent_memory": [{"canonical_id": "id-1", "score": 1},
                             {"canonical_id": "id-2", "title": "δ", "scholarly_quality": {"evidence": [1]}}],
            "deep_research": [{"canonical_id": "id-3", "title": chr(0xd800)}],
            "engram": [],
            "computer_vision": [{"canonical_id": "id-4", "review": "public"}],
        }
        self.indexes = {k: list(v) for k, v in self.rows.items()}
        second = self.rows["agent_memory"][1]
        self.indexes["agent_memory"][1] = dict(second, scholarly_quality={
            publisher.MARKER: publisher._fingerprint(second["scholarly_quality"])})
        self.indexes["deep_research"] = [{publisher.ROW_MARKER: publisher._fingerprint(self.rows["deep_research"][0])}]
        self.stage()
        self.start(patch.object(publisher, "_public_index", side_effect=lambda rev, t: self.indexes[t]))
        self.start(patch.object(publisher.subprocess, "check_output", return_value=REVISION + "\n"))
        self.start(patch.object(publisher.time, "sleep"))
        self.connection = self.start(patch.object(publisher.http.client, "HTTPSConnection"))
        self.connection.return_value.request.side_effect = self.request
        self.release = None
        self.assets = {}
        self.writes = []
        self.head = REVISION
        self.tag = None
        self.delay = self.asset_delay = self.anonymous_reads = 0
        self.fail_upload = self.duplicate = self.redirect = False

    def start(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def stage(self):
        self.parts = []
        for track, rows in self.rows.items():
            groups = [[row] for row in rows] or [[]]
            for i, group in enumerate(groups, 1):
                name = f"{track}-{i:04d}.json.gz"
                data = gzip.compress(json.dumps(group).encode(), compresslevel=5, mtime=0)
                (self.directory / name).write_bytes(data)
                self.parts.append(dict(name=name, rows=len(group), bytes=len(data),
                                       sha256=hashlib.sha256(data).hexdigest()))
        self.save_manifest()

    def save_manifest(self, **changes):
        manifest = dict(format=publisher.FORMAT, revision=REVISION, parts=self.parts)
        self.manifest.write_text(json.dumps({**manifest, **changes}))

    def run_publisher(self, directory=None, **changes):
        env = dict(GITHUB_ACTIONS="true", GITHUB_REPOSITORY=publisher.REPOSITORY,
                   GITHUB_REF="refs/heads/main", GH_TOKEN="unit-test", RUNNER_TEMP=str(self.directory.parent),
                   GITHUB_SHA="b" * 40)
        with patch.object(os, "environ", {**env, **changes}):
            publisher.publish(directory or self.directory)

    def request(self, method, url, data, headers):
        self.assertTrue(url.startswith(ROOT))
        path = url.removeprefix(ROOT)
        host = self.connection.call_args.args[0]
        upload = path.startswith("releases/17/assets?name=")
        self.assertEqual(host, "uploads.github.com" if upload else "api.github.com")
        if "Authorization" in headers:
            self.assertEqual(headers["Authorization"], "Bearer unit-test")
        else:
            self.assertEqual(method, "GET")
            self.anonymous_reads += 1
        status = 200
        if method != "GET":
            self.writes.append(path)
        if self.redirect:
            status, result = 302, {"error": "must not follow"}
        elif path.startswith("git/ref/"):
            ref = path.removeprefix("git/ref/")
            self.assertIn(ref, ("heads/main", "tags/" + TAG))
            sha = self.head if ref == "heads/main" else self.tag
            status = 200 if sha else 404
            result = dict(ref="refs/" + ref, object=dict(type="commit", sha=sha))
        elif path == "releases?per_page=100&page=1":
            result = [self.release] if self.release else []
            if self.duplicate:
                result.append(dict(self.release, id=18))
        elif method == "POST" and path == "releases":
            self.assertIsNone(self.release)
            self.release = dict(json.loads(data), id=17)
            self.assertIs(self.release["draft"], True)
            self.assertIs(self.release["prerelease"], True)
            self.assertEqual(self.release["target_commitish"], REVISION)
            self.assertEqual(self.release["make_latest"], "false")
            status, result = 201, self.release
        elif upload:
            self.assertEqual(method, "POST")
            self.assertTrue(self.release["draft"])
            name = path.split("=")[1]
            self.assertNotIn(name, self.assets)
            self.assertEqual(data, (self.directory / name).read_bytes())
            self.assets[name] = dict(id=len(self.assets) + 1, name=name, size=len(data), state="uploaded",
                                     digest="sha256:" + hashlib.sha256(data).hexdigest(),
                                     browser_download_url=f"{publisher.PUBLIC_URL}/{TAG}/{name}")
            if self.fail_upload:
                raise TimeoutError("response lost after upload")
            status, result = 201, self.assets[name]
        elif path == "releases/17/assets?per_page=100&page=1":
            result = list(self.assets.values())
            if "Authorization" not in headers and self.asset_delay > 0:
                status = 404
                self.asset_delay -= 1
        elif path == "releases/17":
            if method == "PATCH":
                self.assertEqual(json.loads(data), dict(draft=False, prerelease=True, make_latest="false"))
                self.assertEqual(set(self.assets), set(os.listdir(self.directory)))
                self.tag = self.release["target_commitish"]
                self.release.update(json.loads(data))
            result = self.release
        elif path == "releases/tags/" + TAG:
            self.assertNotIn("Authorization", headers)
            if self.delay > 0:
                status = 404
                self.delay -= 1
            result = self.release
        else:
            self.fail(f"unexpected API call to {path}")
        response = io.BytesIO(gzip.compress(json.dumps(result).encode()))
        response.getheader = lambda key: "gzip" if key == "Content-Encoding" else None
        response.status = status
        self.connection.return_value.getresponse.return_value = response

    def test_published_once_even_after_lost_response_and_delayed_visibility(self):
        self.fail_upload = True
        with self.assertRaises(TimeoutError):
            self.run_publisher()
        self.assertTrue(self.release["draft"])
        self.assertEqual(len(self.assets), 1)
        self.fail_upload = False
        self.delay = 2
        self.asset_delay = 1
        self.run_publisher()
        self.assertEqual(self.anonymous_reads, 6)
        self.assertFalse(self.release["draft"])
        self.assertEqual(len(self.writes), len(self.assets) + 2)
        self.writes.clear()
        self.run_publisher()
        self.assertFalse(self.writes)

    def test_paginated_listing_and_ambiguous_page(self):
        page = [dict(id=i) for i in range(1, 101)]
        with patch.object(publisher, "_request", side_effect=[page, [dict(id=101)]]) as request:
            self.assertEqual(len(list(publisher._pages("unit-test", "releases"))), 101)
            self.assertEqual(request.call_args.args[1], "releases?per_page=100&page=2")
        with patch.object(publisher, "_request", side_effect=[page, page]):
            with self.assertRaisesRegex(ValueError, "Ambiguous"):
                list(publisher._pages("unit-test", "releases"))

    def test_unavailable_or_incomplete_public_release_blocks_pages(self):
        self.delay = 100
        with self.assertRaisesRegex(RuntimeError, "not yet visible"):
            self.run_publisher()
        self.assertEqual(self.anonymous_reads, 5)
        self.writes.clear()
        self.delay = 0
        asset = self.assets.pop("manifest.json")
        with self.assertRaisesRegex(RuntimeError, "incomplete"):
            self.run_publisher()
        self.assets["manifest.json"] = dict(asset, browser_download_url="https://invalid.example")
        with self.assertRaisesRegex(ValueError, "asset"):
            self.run_publisher()
        self.assertFalse(self.writes)

    def test_ambiguous_or_damaged_draft_cannot_be_modified(self):
        self.fail_upload = True
        with self.assertRaises(TimeoutError):
            self.run_publisher()
        self.writes.clear()
        self.duplicate = True
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            self.run_publisher()
        self.duplicate = False
        name, asset = next(iter(self.assets.items()))
        for change in (dict(size=0), dict(digest=None), dict(digest="sha256:wrong"), dict(state="starter"),
                       dict(name="unrelated.db")):
            self.assets[name] = {**asset, **change}
            with self.assertRaisesRegex(ValueError, "asset"):
                self.run_publisher()
        self.release.update(target_commitish="main")
        with self.assertRaisesRegex(ValueError, "identity"):
            self.run_publisher()
        self.assertFalse(self.writes)

    def test_untrusted_context_rejected_before_publication(self):
        for env in (dict(GITHUB_REF="refs/heads/test"), dict(GITHUB_ACTIONS="false"),
                    dict(GITHUB_REPOSITORY="other/repo"), dict(GH_TOKEN="")):
            with self.assertRaises(ValueError):
                self.run_publisher(**env)
        with self.assertRaises(ValueError):
            self.run_publisher(directory=self.directory.parent)
        self.connection.assert_not_called()
        self.head = "b" * 40
        with self.assertRaisesRegex(ValueError, "main"):
            self.run_publisher()
        self.head, self.tag = REVISION, self.head
        with self.assertRaisesRegex(ValueError, "tags"):
            self.run_publisher()
        self.redirect = True
        with self.assertRaisesRegex(RuntimeError, "302"):
            self.run_publisher()
        self.assertFalse(self.writes)

    def test_untrusted_files_never_go_to_github(self):
        for edit in (dict(revision="b" * 40), dict(extra="private"), dict(parts=self.parts[:-1]),
                     dict(parts=self.parts * 2), dict(parts=[dict(self.parts[0], name="../index.json")]),
                     dict(parts=[dict(self.parts[0], sha256="wrong"), *self.parts[1:]])):
            self.save_manifest(**edit)
            with self.assertRaises(ValueError):
                self.run_publisher()
        self.save_manifest()
        with patch.object(publisher, "PART_LIMIT", 4), self.assertRaisesRegex(ValueError, "oversized"):
            self.run_publisher()
        extra = self.directory / "other.db"
        extra.write_bytes(b"fixture")
        with self.assertRaisesRegex(ValueError, "Unexpected files"):
            self.run_publisher()
        part = self.directory / self.parts[0]["name"]
        part.replace(extra)
        part.symlink_to(extra)
        with self.assertRaises(OSError):
            self.run_publisher()
        self.connection.assert_not_called()

    def test_valid_digests_cannot_hide_changes_to_committed_public_records(self):
        for track, index, change in (("agent_memory", 0, dict(score=True)),
                                     ("agent_memory", 1, dict(scholarly_quality={"evidence": [2]})),
                                     ("deep_research", 0, dict(private_state="unexpected"))):
            original = self.rows[track][index]
            self.rows[track][index] = {**original, **change}
            self.stage()
            with self.assertRaisesRegex(ValueError, "differs"):
                self.run_publisher()
            self.rows[track][index] = original
        self.connection.assert_not_called()
