"""Generation-numbered private state snapshots: no lost updates, no destructive overwrite."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load_script():
    spec = importlib.util.spec_from_file_location("paper_scout_state", ROOT / ".github/scripts/paper_scout_state.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Result:
    def __init__(self, returncode=0, stdout="", stderr=""):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


class FakeRelease:
    """Just enough of `gh` for the transport: view, upload, download and delete-asset."""

    def __init__(self, assets=None, *, fail_upload=False, corrupt_download=False):
        self.assets = dict(assets or {})
        self.fail_upload, self.corrupt_download = fail_upload, corrupt_download
        self.calls = []
        self.pending = {}
        self.timeouts = 0
        self.race = False
        self.bytes_sent = []

    def __call__(self, args, token, check=True):
        self.calls.append(args)
        if args[:3] == ["gh", "repo", "view"]:
            return Result(stdout='{"isPrivate": true, "visibility": "PRIVATE"}')
        if args[:2] == ["gh", "api"]:
            self.assert_patch(args)
            source = self.pending[1]
            name = args[-1].removeprefix("name=")
            if name in self.assets:
                raise AssertionError("existing generation cannot be replaced")
            self.assets[name] = self.assets.pop(source)
            return Result(stdout=json.dumps({"id": 1, "name": name, "state": "uploaded"}))
        verb = args[2]
        if verb == "view":
            return Result(stdout=json.dumps({"assets": [{"name": n, "state": "uploaded",
                            "apiUrl": "https://api.github.com/repos/owner/state/releases/assets/1"}
                            for n in self.assets]}))
        if verb == "upload":
            # Real gh semantics: the asset is named after the file's basename, and any
            # "#text" suffix only sets its display label. An earlier fake read "#name" as
            # the asset name, which hid the 9 December 2026 production failure.
            source = args[4].split("#", 1)[0]
            name = Path(source).name
            self.bytes_sent.append(Path(source).read_bytes())
            if self.timeouts:
                self.timeouts -= 1
                return Result(1, stderr="HTTP 408: Upload body timed out due to inactivity")
            if "--clobber" in args:
                raise AssertionError("the transport must never clobber a snapshot")
            if self.fail_upload or name in self.assets:
                return Result(1, stderr="HTTP 422: asset already exists" if name in self.assets else "network")
            self.assets[name] = Path(source).read_bytes()
            self.pending[1] = name
            if self.race:
                self.assets["paper-scout-state-g00000005.tar.gz"] = b"other writer"
            return Result()
        if verb == "download":
            name = args[args.index("--pattern") + 1]
            if name not in self.assets:
                return Result(1, stderr="no assets match the file pattern")
            target = Path(args[args.index("--dir") + 1]) / name
            target.write_bytes(b"garbled" if self.corrupt_download else self.assets[name])
            return Result()
        if verb == "delete-asset":
            self.assets.pop(args[4], None)
            return Result()
        raise AssertionError(f"unexpected gh call {args}")

    def assert_patch(self, args):
        if args[2:6] != ["--method", "PATCH", "repos/owner/state/releases/assets/1", "-f"]:
            raise AssertionError("unexpected private asset operation")


class StateGenerations(unittest.TestCase):
    def setUp(self):
        self.module = load_script()
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.env = patch.dict("os.environ", {"PAPER_SCOUT_STATE_REPO": "owner/state",
                                             "PAPER_SCOUT_STATE_TOKEN": "synthetic",
                                             "RUNNER_TEMP": str(self.tmp)}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)

    def snapshot_stubs(self, payload=b"snapshot-bytes"):
        def pack(archive, **_):
            Path(archive).write_bytes(payload)
            return {"version": 2, "databases": [], "sha256": {}, "row_counts": {}}
        return (patch.object(self.module, "pack_snapshot", side_effect=pack),
                patch.object(self.module, "restore_snapshot", return_value=None))

    def persist(self, release):
        pack, restore = self.snapshot_stubs()
        with patch.object(self.module, "_run", side_effect=release), patch.object(self.module.time, "sleep"), pack, restore:
            return self.module.persist("tag", report_path=None)

    def restore(self, release, allow=False):
        _, restore = self.snapshot_stubs()
        with patch.object(self.module, "_run", side_effect=release), restore:
            return self.module.restore("tag", allow_initialize=allow, report_path=None)

    def marker(self):
        return json.loads((self.tmp / self.module.GENERATION_MARKER).read_text())["generation"]

    def test_restore_takes_the_newest_generation_and_records_it(self):
        release = FakeRelease({"paper-scout-state.tar.gz": b"legacy",
                               "paper-scout-state-g00000002.tar.gz": b"two",
                               "paper-scout-state-g00000010.tar.gz": b"ten"})
        self.assertEqual(self.restore(release), 0)
        self.assertEqual(self.marker(), 10)
        downloaded = [c for c in release.calls if c[2] == "download"]
        self.assertEqual(downloaded[0][downloaded[0].index("--pattern") + 1], "paper-scout-state-g00000010.tar.gz")
        self.assertFalse(list(self.tmp.glob("*.tar.gz")), "plaintext archive left on the runner")

    def test_the_legacy_asset_is_generation_zero_and_is_never_overwritten(self):
        release = FakeRelease({"paper-scout-state.tar.gz": b"legacy"})
        self.restore(release)
        self.assertEqual(self.marker(), 0)
        self.persist(release)
        self.assertEqual(release.assets["paper-scout-state.tar.gz"], b"legacy")
        self.assertEqual(release.assets["paper-scout-state-g00000001.tar.gz"], b"snapshot-bytes")
        self.assertEqual(self.marker(), 1)

    def test_persist_refuses_to_replace_state_that_advanced_after_restore(self):
        release = FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"})
        self.restore(release)
        release.assets["paper-scout-state-g00000005.tar.gz"] = b"another run"
        with self.assertRaises(self.module.StateError) as caught:
            self.persist(release)
        self.assertIn("advanced since this job restored it", str(caught.exception))
        self.assertEqual(set(release.assets), {"paper-scout-state-g00000004.tar.gz",
                                               "paper-scout-state-g00000005.tar.gz"})

    def test_a_failed_upload_leaves_the_previous_generation_current(self):
        release = FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"})
        self.restore(release)
        release.fail_upload = True
        with self.assertRaises(self.module.StateError) as caught:
            self.persist(release)
        self.assertIn("nothing was replaced", str(caught.exception))
        self.assertEqual(release.assets, {"paper-scout-state-g00000004.tar.gz": b"four"})
        self.assertEqual(self.marker(), 4)
        self.assertFalse(list(self.tmp.glob("*.tar.gz")))

    def test_an_upload_that_does_not_read_back_intact_is_never_published(self):
        release = FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"})
        self.restore(release)
        release.corrupt_download = True
        with self.assertRaises(self.module.StateError):
            self.persist(release)
        self.assertEqual(self.module.latest_snapshot(release.assets)[0], 4)
        self.assertFalse(any(c[1] == "api" for c in release.calls))

    def test_timeout_retries_identical_bytes_under_a_fresh_non_generation_name(self):
        release = FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"})
        self.restore(release)
        release.timeouts = 1
        self.persist(release)
        self.assertEqual(release.bytes_sent, [b"snapshot-bytes"] * 2)
        names = [Path(c[4]).name for c in release.calls if c[2] == "upload"]
        self.assertEqual(len(set(names)), 2)
        self.assertIsNone(self.module.latest_snapshot(names))
        self.assertEqual(release.assets["paper-scout-state-g00000005.tar.gz"], b"snapshot-bytes")
        self.assertEqual(self.marker(), 5)

    def test_repeated_timeout_keeps_the_previous_generation(self):
        release = FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"})
        self.restore(release)
        release.timeouts = 5
        with self.assertRaises(self.module.StateError):
            self.persist(release)
        self.assertEqual(len(release.bytes_sent), 3)
        self.assertEqual(self.marker(), 4)
        self.assertEqual(release.assets, {"paper-scout-state-g00000004.tar.gz": b"four"})

    def test_writer_advancing_during_upload_wins(self):
        release = FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"})
        self.restore(release)
        release.race = True
        with self.assertRaisesRegex(self.module.StateError, "advanced during upload"):
            self.persist(release)
        self.assertEqual(release.assets["paper-scout-state-g00000005.tar.gz"], b"other writer")
        self.assertEqual(self.marker(), 4)

    def test_two_persists_in_one_job_advance_one_generation_each_and_prune_old_ones(self):
        release = FakeRelease({f"paper-scout-state-g{g:08d}.tar.gz": b"old" for g in range(1, 7)})
        self.restore(release)
        self.persist(release)   # the pre-dispatch reservation checkpoint
        self.persist(release)   # the final persist
        generations = sorted(self.module._asset_generation(n) for n in release.assets)
        self.assertEqual(generations, [4, 5, 6, 7, 8])
        self.assertEqual(self.marker(), 8)

    def test_persist_without_a_restore_in_this_job_is_refused(self):
        with self.assertRaises(self.module.StateError) as caught:
            self.persist(FakeRelease({"paper-scout-state-g00000004.tar.gz": b"four"}))
        self.assertIn("persist only after a restore", str(caught.exception))

    def test_a_release_without_any_snapshot_fails_closed_even_when_initializing(self):
        for allow in (False, True):
            with self.subTest(allow_initialize=allow):
                with self.assertRaises(self.module.StateError):
                    self.restore(FakeRelease({"unrelated.txt": b"x"}), allow=allow)

    def test_first_initialization_then_persist_creates_generation_one(self):
        release = FakeRelease()
        missing = Result(1, stderr="release not found (HTTP 404)")
        calls = iter([Result(stdout='{"isPrivate": true}'), missing])
        cwd = Path.cwd()
        try:
            import os
            os.chdir(self.tmp)
            with patch.object(self.module, "_run", side_effect=lambda *a, **k: next(calls)):
                self.module.restore("tag", allow_initialize=True, report_path=None)
        finally:
            os.chdir(cwd)
        self.assertIsNone(self.marker())
        sequence = iter([Result(stdout='{"isPrivate": true}'), missing, Result()])

        def first_run(args, token, check=True):
            if not release.assets and args[2] in ("view", "create"):
                return next(sequence)
            return release(args, token, check)
        self.persist(first_run)
        self.assertEqual(list(release.assets), ["paper-scout-state-g00000001.tar.gz"])

    def test_generation_names_are_parsed_strictly(self):
        parse = self.module._asset_generation
        self.assertEqual(parse("paper-scout-state-g00000012.tar.gz"), 12)
        self.assertEqual(parse("paper-scout-state.tar.gz"), 0)
        for name in ("paper-scout-state-g12.tar.gz", "paper-scout-state-g00000012.tar.gz.bak", "x"):
            self.assertIsNone(parse(name))


if __name__ == "__main__":
    unittest.main()
