"""Synthetic-only tests. No real channels, credentials, snapshots or network calls."""
from contextlib import closing
from copy import deepcopy
from datetime import date
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml
from paper_scout import runtime_snapshot
import test_gemini_diagnostic as fixtures

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github/scripts/private_finance.py"
spec = importlib.util.spec_from_file_location("private_finance", SCRIPT)
finance = importlib.util.module_from_spec(spec)
spec.loader.exec_module(finance)
DAY = date(2026, 12, 31)
CANARY = fixtures.CANARY


class MemoryChannel(finance.Channel):
    def __init__(self):
        self.repo = "vernerisirva/fixture"
        self.owner = dict(id=14, type="User", login=finance.OWNER)
        self.details = dict(id=21, full_name=self.repo, owner=self.owner, private=True,
                            visibility="private", fork=False, archived=False, disabled=False)
        self.people = [self.owner]
        self.files, self.data, self.calls = {}, {}, []
        self.new(12, finance.state.generation_asset(7), b"dummy")
        self.corrupt, self.change = False, False

    def new(self, i, name, data):
        self.data[i] = data
        self.files[i] = dict(id=i, name=name, digest="sha256:"+sha256(data).hexdigest(),
                             state="uploaded", size=len(data))

    def get(self, suffix=""):
        if not suffix:
            return self.details
        if suffix == "/collaborators?per_page=2":
            return self.people
        if suffix == "/releases/tags/" + finance.TAG:
            return dict(tag_name=finance.TAG, id=43, draft=False, assets=[
                f for f in self.files.values() if f["state"] == "uploaded"])
        if suffix == "/releases/43/assets?per_page=100":
            return list(self.files.values())
        raise AssertionError("unexpected path")

    def cli(self, *args):
        self.calls.append(args[0])
        if args[:2] == ("release", "upload"):
            assert "--clobber" not in args and args[2] == finance.TAG
            path = Path(args[3])
            self.new(123, path.name, path.read_bytes())
            if self.change:
                self.new(45, finance.state.generation_asset(8), b"new")
            return b""
        i = int(next(v for v in args if v.startswith("repos/")).split("/")[-1])
        assert finance.REPORT.fullmatch(self.files[i]["name"])
        if args[1] == "--method":
            assert args[2] == "DELETE"
            del self.files[i], self.data[i]
            return b""
        return b"damaged" if self.corrupt else self.data[i]


class PrivateFinance(unittest.TestCase):
    def setUp(self):
        self.tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(self.tmp)
        self.source = self.root / "source"
        self.work = self.root / "work"
        self.work.mkdir()
        case = fixtures.Diagnostic()
        case.setUp()
        self.addCleanup(case.doCleanups)
        case.calls()
        case.observed()
        self.today = date.fromisoformat(fixtures.DAY)
        self.rows = finance.generate(case.path, self.today)
        self.channel = MemoryChannel()
        self.binding = self.channel.inventory()[0]
        self.case = case

    def test_numeric_only_rejects_unexpected_return_data(self):
        finance.validate(self.rows, self.today)
        self.assertNotIn(CANARY, json.dumps(self.rows))
        self.assertNotIn(fixtures.OWNER, json.dumps(self.rows))
        for keys in (("bad",), ("coverage","id"), ("history","summary","calls"),
                     ("ledger","prompt"), ("lanes","science","version_secret"),
                     ("history","by_status",CANARY), ("shadow",0,"realized_savings")):
            rows = deepcopy(self.rows)
            obj = rows[-1]
            for k in keys[:-1]:
                obj = obj[k]
            obj[keys[-1]] = CANARY
            with self.assertRaises(ValueError):
                finance.validate(rows, self.today)

    def test_no_credit_for_gaps_or_invented_outcomes(self):
        record = self.rows[-1]
        self.assertEqual(record["coverage"]["gaps"], 5)
        for row in record["shadow"]:
            self.assertIsNone(row["realized_savings"])
            self.assertIsNone(row["incremental_router_work"])
            if row["gemini"] == 10:
                self.assertEqual(row["observed_support"]["science"]["calls"],1)
            else:
                self.assertEqual(row["observed_prefix"]["science"]["unknown"],1)
                self.assertFalse(row["observed_support"])

    def test_contradictory_evidence_is_withheld(self):
        for kind in ("missing_support", "inflated_cost", "mismatched", "blocked_support"):
            rows = json.loads(json.dumps(self.rows))
            day = rows[-1]
            if kind == "missing_support":
                day["shadow"][0]["observed_support"] = {}
            elif kind == "inflated_cost":
                day["shadow"][0]["observed_support"]["science"]["booked_nano"] += 1
            elif kind == "mismatched":
                day["coverage"]["matched"] = 0
            else:
                day["shadow"][1]["observed_prefix"] = day["shadow"][0]["observed_prefix"]
                day["shadow"][1]["observed_support"] = day["shadow"][0]["observed_support"]
            with self.assertRaises(ValueError):
                finance.validate(rows, self.today)

    def test_closed_projection_and_snapshot_guard(self):
        for name in runtime_snapshot.STATE_PATHS:
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as db,db:
                if name == finance.PRIMARY:
                    self.case.db.backup(db)
                for table in ("papers","runs","notifications"):
                    db.execute(f"CREATE TABLE {table}(id INTEGER)")
        meta = dict(repository=finance.state.PUBLIC_REPO, ref="refs/heads/main", run_id="17",
                    run_attempt="1", sha="a"*40)
        tar = self.root / "test.tar.gz"
        manifest = runtime_snapshot.pack_snapshot(tar, self.source, source=meta)
        report = {}
        runtime_snapshot.restore_snapshot(tar, self.root / "copy", report=report)
        info = dict(generation=7, persisted=True, manifest=manifest, roundtrip=report["verification"])
        # A fixed synthetic cutoff also exercises both legacy and observed days.
        for value in (manifest, report["verification"]):
            value["created_at"] = "2026-12-31T00:00:00+00:00"
        env = dict(GITHUB_ACTIONS="true", GITHUB_REPOSITORY=finance.state.PUBLIC_REPO, GITHUB_REF=meta["ref"],
                   GITHUB_WORKFLOW_REF=finance.state.PUBLIC_REPO+"/.github/workflows/paper-scout-backfill.yml@refs/heads/main",
                   GITHUB_EVENT_NAME="schedule", GITHUB_RUN_ATTEMPT="1", GITHUB_RUN_ID="17",
                   GITHUB_SHA=meta["sha"], RUNNER_TEMP=str(self.work))
        with patch.dict(os.environ,env), patch.object(finance.Path,"cwd",return_value=self.source):
            (self.work/"state-persist.json").write_text(json.dumps(info))
            (self.work/finance.state.GENERATION_MARKER).write_text('{"generation":7}')
            original = (self.source/finance.PRIMARY).read_bytes()
            # Supply a fixed test clock independent of the host's calendar.
            class Clock(finance.datetime):
                @classmethod
                def now(cls, tz=None):
                    return cls(2027,1,1,tzinfo=tz)
            with patch.object(finance,"Channel",return_value=self.channel), patch.object(finance,"datetime",Clock):
                finance.publish(False)
                self.assertEqual((self.source/finance.PRIMARY).read_bytes(),original)
                self.assertEqual(json.loads(self.channel.data[123])["generation"],7)
                self.assertNotIn(CANARY.encode(), self.channel.data[123])
                self.assertEqual(len(list(self.work.iterdir())),2)
                for side in ("-wal","-shm","-journal"):
                    blocked = Path(str(self.source/finance.PRIMARY)+side)
                    blocked.touch()
                    with self.assertRaises(ValueError):
                        finance.publish(False)
                    blocked.unlink()
                with self.assertRaises(ValueError):
                    finance.checked_copy(self.source,self.work,info,8,False)
                with (self.source/finance.PRIMARY).open("ab") as out:
                    out.write(b"altered")
                with self.assertRaises(ValueError):
                    finance.publish(False)
                self.assertEqual(self.channel.calls.count("release"),1)

    def test_channel_refuses_unsafe_or_ambiguous_destinations(self):
        for key, value in (("private",False),("visibility","public"),("full_name","other/fixture"),
                           ("fork",True),("archived",True),("disabled",True)):
            with patch.dict(self.channel.details,{key:value}),self.assertRaises(ValueError):
                self.channel.inventory()
        self.channel.people.append(dict(id=20))
        with self.assertRaises(ValueError):
            self.channel.inventory()
        self.channel.people.pop()
        self.channel.new(17,"paper-scout-finance-v1-g00000005.json",b"old")
        self.channel.files[17]["id"]=12
        with self.assertRaises(ValueError):
            self.channel.inventory()
        self.assertFalse(self.channel.calls)

    def test_overfull_release_is_left_alone(self):
        for i in range(20,40):
            self.channel.new(i,f"unrelated-{i}",b"old")
        with self.assertRaises(ValueError):
            self.channel.publish(self.binding,self.rows,self.today,self.work)
        self.assertFalse(self.channel.calls)

    def test_namespace_pruning_and_idempotent_readback(self):
        for i in (4,6):
            self.channel.new(i,f"paper-scout-finance-v1-g{i:08d}.json",b"old")
        self.channel.new(35,"unrelated.json",b"old")
        self.binding = self.channel.inventory()[0]
        for _ in range(2):
            self.channel.publish(self.binding,self.rows,self.today,self.work)
        self.assertEqual(set(self.channel.files),{6,12,35,123})
        self.assertEqual(self.channel.calls.count("release"),1)
        self.assertEqual(self.channel.inventory()[0],self.binding)
        self.assertEqual(finance.state.latest_snapshot(a["name"] for a in self.channel.files.values())[0],7)

    def test_stale_before_during_and_damaged_readback(self):
        with self.assertRaises(ValueError):
            self.channel.publish((6,*self.binding[1:]),self.rows,self.today,self.work)
        self.assertFalse(self.channel.calls)
        for change in (True, False):
            ch=MemoryChannel()
            ch.change, ch.corrupt = change, not change
            for i in (2,3):
                ch.new(i,f"paper-scout-finance-v1-g{i:08d}.json",b"old")
            with self.assertRaises(ValueError):
                ch.publish(self.binding,self.rows,self.today,self.work)
            self.assertTrue({2,3,12}.issubset(ch.files))
            self.assertEqual(ch.calls.count("release"),1)

    def test_list_only_starters_are_never_read_or_pruned(self):
        for i, name in enumerate(("obsolete", "pending-fixture-paper-scout-state-g00000003.tar.gz"), 43):
            self.channel.files[i] = dict(id=i, name=name, state="starter", size=140, digest=None,
                                         updated_at="2026-12-15T12:15:00Z")
        original = deepcopy(self.channel.files)
        self.channel.new(4, "paper-scout-finance-v1-g00000004.json", b"old")
        self.channel.new(5, "paper-scout-finance-v1-g00000005.json", b"old")
        binding, _ = self.channel.inventory(uploading=True)
        self.assertNotEqual(binding, self.binding)
        self.channel.publish(binding, self.rows, self.today, self.work)
        self.assertEqual(self.channel.inventory()[0], binding)
        self.assertEqual(set(self.channel.files), {12, 43, 44, 5, 123})
        for k, item in original.items():
            self.assertEqual(item, self.channel.files[k])
        self.assertEqual(self.channel.calls, ["release", "api", "api"])

    def test_starter_exception_is_bounded_and_fail_closed(self):
        base = dict(id=45, name="unused", state="starter", size=1, digest=None,
                    updated_at="2026-12-30T00:00:00Z")
        for mutation in (dict(name=finance.state.generation_asset(9)),
                         dict(name="paper-scout-finance-v1-g00000009.json"),
                         dict(name="paper-scout-state.tar.gz"), dict(id=12),
                         dict(state="processing"), dict(digest="sha256:" + "1"*64),
                         dict(updated_at="2026-12-31T00:00:00Z")):
            with patch.dict(self.channel.files, {45: {**base, **mutation}}):
                with self.assertRaises(finance.Failure) as failure:
                    self.channel.inventory()
                self.assertEqual(failure.exception.status, finance.Status.INVENTORY)
        for i in range(3):
            self.channel.files[45+i] = dict(base, id=45+i, name=f"unused{i}")
        with self.assertRaises(finance.Failure):
            self.channel.inventory()
        self.assertFalse(self.channel.calls)

    def test_both_release_views_must_still_agree(self):
        row = self.channel.files[12]
        for other in ([], [row, row], [dict(row, id=13)], [dict(row, size=1)],
                      [dict(row, digest=None)], [dict(row, state="starter")]):
            with self.assertRaises(ValueError):
                finance.reconcile([row], other)
        self.channel.new(40, "unrelated", b"x")
        with self.assertRaises(finance.Failure) as failure:
            self.channel.publish(self.binding, self.rows, self.today, self.work)
        self.assertEqual(failure.exception.status, finance.Status.INVENTORY)
        self.assertFalse(self.channel.calls)

    def test_phase_labels_are_fixed_and_failures_are_private(self):
        shell = SCRIPT.with_name("finance_status.sh")
        codes = [(str(int(s)), s.name) for s in finance.Status]
        for code, label in codes + [("124", "TIMEOUT"), ("137", "TIMEOUT"), (CANARY, "INTERNAL")]:
            for mode, level, result in (("scheduled", "warning", 0), ("manual", "error", 1)):
                task = subprocess.run(["bash", str(shell), code, mode], env={}, capture_output=True)
                self.assertEqual(task.returncode, result)
                self.assertEqual(task.stdout, f"::{level} title=Private finance status::FINANCE_{label}\n".encode())
                self.assertFalse(task.stderr)
        task = subprocess.run([sys.executable, "-IB", str(SCRIPT), "manual"],
                              env=finance.python_env(), capture_output=True)
        self.assertEqual(task.returncode, finance.Status.AUTH_CONTEXT)
        self.assertFalse(task.stdout or task.stderr)

    def test_categories_survive_nested_failures(self):
        for trigger, code in ((ValueError(CANARY), finance.Status.MANIFEST_VERIFICATION),
                              (sqlite3.DatabaseError(CANARY), finance.Status.DATABASE_INTEGRITY),
                              (OSError(CANARY), finance.Status.CHECKPOINT_RESTORE)):
            error = finance.state.StateError(CANARY)
            error.__cause__ = trigger
            with patch.object(finance.state, "restore", side_effect=error):
                self.assertEqual(finance.restore_checkpoint(self.work / "receipt"), code)
        for group, code in (([], finance.Status.VALIDATION), (self.rows, finance.Status.UPLOAD)):
            with patch.object(self.channel, "cli", side_effect=RuntimeError(CANARY)):
                with self.assertRaises(finance.Failure) as failure:
                    self.channel.publish(self.binding, group, self.today, self.work)
            self.assertEqual(str(failure.exception), code.name)
        self.channel.corrupt = True
        with tempfile.TemporaryDirectory() as work, self.assertRaises(finance.Failure) as failure:
            self.channel.publish(self.binding, self.rows, self.today, Path(work))
        self.assertEqual(failure.exception.status, finance.Status.READBACK_VERIFICATION)

    def test_scheduled_warning_never_overrides_persistence(self):
        workflow = yaml.safe_load((ROOT/".github/workflows/paper-scout-backfill.yml").read_text())
        step = next(s for s in workflow["jobs"]["backfill"]["steps"] if s.get("id") == "persist-backfill-state")
        # No gh, network, runtime token, actual snapshot or model in this test.
        prefix = ('python() { echo persist; return "$RESULT"; }\n'
                  'timeout() { echo "$CANARY"; echo "$CANARY" >&2; return 29; }\n')
        for status, event, attempt, warned in (("0", "schedule", "1", True), ("0", "schedule", "2", False),
                                               ("0", "workflow_dispatch", "1", False), ("7", "schedule", "1", False)):
            run = subprocess.run(["bash", "-e", "-c", prefix + step["run"]], cwd=ROOT, capture_output=True,
                                 env=dict(RESULT=status, CANARY=CANARY, GITHUB_EVENT_NAME=event,
                                          GITHUB_RUN_ATTEMPT=attempt))
            self.assertEqual(run.returncode, int(status))
            self.assertEqual(run.stdout, b"persist\n" + (
                b"::warning title=Private finance status::FINANCE_AGGREGATE_COMPUTATION\n"
                b"::warning title=Private queue status::QUEUE_AGGREGATE_COMPUTATION\n" if warned else b""))
            self.assertFalse(run.stderr)

    def test_manual_job_is_disjoint_and_no_schedule_added(self):
        workflow=yaml.safe_load((ROOT/".github/workflows/paper-scout-backfill.yml").read_text())
        self.assertEqual(len(workflow[True]["schedule"]),2)
        self.assertFalse(workflow[True]["workflow_dispatch"]["inputs"]["financial_only"]["default"])
        ordinary=workflow["jobs"]["backfill"]
        self.assertIn("!inputs.financial_only",ordinary["if"])
        step=next(s for s in ordinary["steps"] if s.get("id")=="persist-backfill-state")
        self.assertLess(step["run"].index("paper_scout_state.py persist"),step["run"].index("private_finance.py"))
        self.assertIn("||",step["run"])
        job=workflow["jobs"]["private-finance"]
        self.assertEqual(job["permissions"],{"contents":"read"})
        for guard in ("github.repository ==", "github.triggering_actor ==", "github.actor ==",
                      "inputs.financial_only == true", "github.run_attempt == 1", "refs/heads/main"):
            self.assertIn(guard,job["if"])
        self.assertFalse(job["steps"][0]["with"]["persist-credentials"])
        for word in ("API_KEY","upload-artifact","deploy-pages","--allow-initialize","--clobber"," persist "):
            self.assertNotIn(word,str(job))
        self.assertEqual([s for s in job["steps"] if "PAPER_SCOUT_STATE_TOKEN" in s.get("env",{})],
                         [job["steps"][-1]])
        self.assertIn(">/dev/null 2>&1",job["steps"][-1]["run"])
