"""Synthetic-only transport, isolated worker, empty owner and activation tests."""

from contextlib import closing
from datetime import datetime, UTC
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import yaml
import test_private_finance as old
from paper_scout import runtime_snapshot, daily_run
from paper_scout.private_shadow import TABLE

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github/scripts/private_queue.py"
spec = importlib.util.spec_from_file_location("private_queue", SCRIPT)
queue = importlib.util.module_from_spec(spec)
spec.loader.exec_module(queue)


class Fake(queue.Channel):
    def __init__(self):
        self.base = old.MemoryChannel()
        self.token = "synthetic"
        self.repo = self.base.repo
        self.entries = {}
        self.bytes = {}
        self.created = False
        self.name = queue.TAG
        self.damaged = False

    def get(self, suffix=""):
        if suffix == "/releases/tags/" + queue.TAG:
            if not self.created:
                raise subprocess.CalledProcessError(1, "synthetic", stderr=b"HTTP 404")
            return dict(
                name=self.name, tag_name=queue.TAG, id=99, draft=False, assets=list(self.entries.values())
            )
        if suffix == "/releases/99/assets?per_page=100":
            return list(self.entries.values())
        return self.base.get(suffix)

    def cli(self, *args):
        if "POST" in args:
            assert ("tag_name=" + queue.TAG) in args and not self.created
            self.created = True
        elif "PATCH" in args:
            assert ("name=" + queue.VERIFIED) in args and args[3].endswith("/releases/99")
            self.name = queue.VERIFIED
            return json.dumps(self.get("/releases/tags/" + queue.TAG)).encode()
        elif args[:2] == ("release", "upload"):
            assert args[2] == queue.TAG and "--clobber" not in args
            f = Path(args[3])
            assert queue.REPORT.fullmatch(f.name)
            data = f.read_bytes()
            k = max([200, *self.bytes]) + 1
            self.entries[k] = dict(
                name=f.name,
                size=len(data),
                id=k,
                state="uploaded",
                digest="sha256:" + sha256(data).hexdigest(),
            )
            self.bytes[k] = data
        else:
            k = int(next(a for a in args if a.startswith("repos/")).split("/")[-1])
            assert k in self.entries
            if "DELETE" in args:
                del self.entries[k]
                return b""
            return b"damaged" if self.damaged else self.bytes[k]
        return b""


class PrivateQueue(unittest.TestCase):
    def setUp(self):
        self.work = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.ch = Fake()
        self.binding = self.ch.inventory()[0]

    def test_isolation_bootstrap_retention(self):
        with self.assertRaises(queue.Failure):
            self.ch.send(self.binding, b"fixture", self.work, False)
        self.assertFalse(self.ch.created)
        self.ch.send(self.binding, b"fixture", self.work, True)
        self.ch.send(self.binding, b"fixture", self.work, False)
        for g in (8, 9):
            self.ch.base.new(g + 90, queue.state.generation_asset(g), b"dummy")
            self.binding = self.ch.inventory()[0]
            self.ch.send(self.binding, b"fixture", self.work, False)
        self.assertEqual(len(self.ch.entries), 2)
        self.assertEqual(len(self.ch.base.files), 3)
        self.assertFalse(self.ch.base.calls)

    def test_visibility_immutability_and_receipt(self):
        self.ch.base.people.append({"id": 33})
        with self.assertRaises(queue.Failure):
            self.ch.send(self.binding, b"fixture", self.work, True)
        self.ch.base.people.pop()
        self.ch.damaged = True
        with self.assertRaises(queue.Failure) as ctx:
            self.ch.send(self.binding, b"fixture", self.work, True)
        self.assertEqual(ctx.exception.status, queue.Status.READBACK_VERIFICATION)
        self.assertFalse(self.ch.active())
        with self.assertRaises(queue.Failure):
            self.ch.send(self.binding, b"fixture", self.work, False)
        self.ch.damaged = False
        with self.assertRaises(queue.Failure):
            self.ch.send(self.binding, b"changed", self.work, True)
        next(iter(self.ch.entries.values()))["name"] = queue.state.generation_asset(7)
        with self.assertRaises(queue.Failure):
            self.ch.send(self.binding, b"fixture", self.work, True)

    def test_workflow(self):
        jobs = yaml.safe_load((ROOT / ".github/workflows/paper-scout-backfill.yml").read_text())["jobs"]
        for job in ("private-finance", "backfill"):
            self.assertIn("!inputs.queue_only", jobs[job]["if"])
        q = jobs["private-queue"]
        self.assertEqual(q["permissions"], {"contents": "read"})
        for key in (
            "inputs.queue_only == true",
            "!inputs.financial_only",
            "github.run_attempt == 1",
            "github.triggering_actor",
            "!inputs.history_only",
            "!inputs.allow_state_initialize",
            "!inputs.december_repair",
            "refs/heads/main",
        ):
            self.assertIn(key, q["if"])
        self.assertFalse(q["steps"][0]["with"]["persist-credentials"])
        for word in (
            "API_KEY",
            "deploy-pages",
            "--allow-initialize",
            "--clobber",
            "private_finance.py",
            " persist ",
        ):
            self.assertNotIn(word, str(q))
        self.assertEqual(
            [s for s in q["steps"] if "PAPER_SCOUT_STATE_TOKEN" in s.get("env", {})], [q["steps"][-1]]
        )
        self.assertIn(">/dev/null 2>&1", q["steps"][-1]["run"])

    def test_owner_only_checkpoint_and_isolated_worker(self):
        base = self.work / "fake"
        temp = self.work / "tmp"
        temp.mkdir()
        for rel in runtime_snapshot.STATE_PATHS:
            p = base / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(p)) as db, db:
                for name in ("papers", "runs", "notifications"):
                    db.execute(f"CREATE TABLE {name}(id INTEGER)")
                db.execute(daily_run.SCHEMA)
                db.execute(TABLE)
        meta = dict(
            repository=queue.state.PUBLIC_REPO,
            ref="refs/heads/main",
            run_id="17",
            run_attempt="1",
            sha="a" * 40,
        )
        tar = self.work / "fixture.tar.gz"
        manifest = runtime_snapshot.pack_snapshot(tar, base, source=meta)

        def restore(root, receipt, env):
            result = {}
            runtime_snapshot.restore_snapshot(tar, root, report=result)
            for x in (manifest, result["verification"]):
                x["created_at"] = "2026-12-31T12:00:00+00:00"
            receipt.write_text(
                json.dumps(
                    dict(
                        generation=7, restored=True, manifest=manifest, verification=result["verification"]
                    )
                )
            )
            (receipt.parent / queue.state.GENERATION_MARKER).write_text('{"generation":7}')

        env = dict(
            GITHUB_ACTIONS="true",
            GITHUB_REPOSITORY=meta["repository"],
            GITHUB_REF=meta["ref"],
            GITHUB_WORKFLOW_REF=meta["repository"]
            + "/.github/workflows/paper-scout-backfill.yml@refs/heads/main",
            GITHUB_ACTOR=queue.finance.OWNER,
            GITHUB_TRIGGERING_ACTOR=queue.finance.OWNER,
            QUEUE_ONLY="true",
            GITHUB_EVENT_NAME="workflow_dispatch",
            GITHUB_RUN_ATTEMPT="1",
            RUNNER_TEMP=str(temp),
        )

        class Clock(datetime):
            @classmethod
            def now(cls, tz=None):
                return cls(2027, 1, 1, tzinfo=tz)

        mask = os.umask(0o077)
        self.addCleanup(os.umask, mask)
        with patch.dict(os.environ, env), patch.object(
            queue.finance, "restore", side_effect=restore
        ), patch.object(queue, "Channel", return_value=self.ch), patch.object(
            queue.finance, "datetime", Clock
        ):
            queue.publish(True)
            for field in ("QUEUE_ONLY", "GITHUB_ACTOR", "GITHUB_RUN_ATTEMPT", "GITHUB_REF"):
                with patch.dict(os.environ, {field: "other"}), self.assertRaises(queue.Failure):
                    queue.publish(True)
        body = json.loads(next(iter(self.ch.bytes.values())))
        self.assertEqual(body["generation"], 7)
        self.assertEqual(body["records"][0]["owner"], "missing_row")
        self.assertFalse(list(temp.iterdir()))
