"""Private-state admission with synthetic ledgers, fabricated Actions metadata and no network."""
from contextlib import chdir, closing
from datetime import datetime, UTC, timedelta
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

from paper_scout import interest_budget, recovery_accounting as a, runtime_snapshot
from test_private_finance import MemoryChannel

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("jan1_preflight", ROOT / ".github/scripts/jan1_preflight.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
NOW = datetime(2027, 1, 1, 16, tzinfo=UTC)
SHA = "a" * 40


class Admission(unittest.TestCase):
    def setUp(self):
        self.home = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.tmp = self.home / "scratch"
        self.tmp.mkdir()
        self.enterContext(patch.dict(os.environ, {"RUNNER_TEMP": str(self.tmp)}, clear=True))
        self.paths = [self.home / name for name in a.STATE_PATHS]
        for path in self.paths:
            path.parent.mkdir(parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as db, db:
                db.executescript("""
                    CREATE TABLE papers(id INTEGER);
                    CREATE TABLE runs(id INTEGER);
                    CREATE TABLE notifications(id INTEGER);
                    CREATE TABLE paper_quality_assessments(id INTEGER PRIMARY KEY,canonical_id TEXT,
                        assessed_at TEXT,payload_json TEXT);
                    INSERT INTO paper_quality_assessments VALUES(1,'old','2026-12-31T12:00:00Z','{}');
                """)
        with closing(sqlite3.connect(self.paths[0])) as db, db:
            interest_budget._tables(db)
            db.executescript("""
                CREATE TABLE normal_daily_runs(day TEXT);
                CREATE TABLE operational_daily_budget(day TEXT PRIMARY KEY,spent REAL DEFAULT 0,
                    owner TEXT,started INTEGER DEFAULT 0,attempts INTEGER DEFAULT 0,candidates TEXT);
                INSERT INTO operational_daily_budget(day,attempts) VALUES('2026-12-31',47);
                CREATE TABLE operational_provider_days(day TEXT PRIMARY KEY,scout_router REAL);
                CREATE TABLE gate_trial_runs_v1(day TEXT,owner TEXT,closed TEXT,outcome TEXT,
                    openrouter_hold INTEGER,planned TEXT);
                CREATE TABLE gate_trial_calls_v1(owner TEXT,day TEXT,provider TEXT,case_id TEXT,repeat INTEGER,
                    status TEXT,debit INTEGER,maximum INTEGER);
                CREATE TABLE operational_receipt_gaps(run_id TEXT,day TEXT,canonical_id TEXT,aliases TEXT);
                INSERT INTO operational_receipt_gaps VALUES('49053480136','2026-12-13','arxiv:2611.39546','["gap","canonical:arxiv:2611.39546"]');
                INSERT INTO operational_provider_calls VALUES('i','f','2027-01-01','google','gemini-3.8-flash',
                    2000000000,4096,2,'2027-01-01',1800000000,'estimated');
                INSERT INTO operational_provider_calls VALUES('j','f','2026-12-31','google','gemini-3.8-flash',
                    100000000,4096,2,'2027-01-01',100000000,'reserved');
            """)

    def sql(self, stmt, track=0):
        with closing(sqlite3.connect(self.paths[track])) as db, db:
            db.executescript(stmt)

    def test_numeric_preflight_and_no_mutation(self):
        before = [p.read_bytes() for p in self.paths]
        balance, _, hold = a.inspect(self.home)
        self.assertEqual(hold, .50)
        self.assertEqual(a.room(balance, .2, None, hold), (8100000000, 2300000000, 300))
        self.assertEqual(a.room(balance, .2, .75, hold)[1], 250000000)
        self.assertEqual(before, [p.read_bytes() for p in self.paths])
        with a.readonly(self.paths[0]) as db, self.assertRaises(sqlite3.OperationalError):
            db.execute("DELETE FROM operational_provider_calls")

    def test_held_or_unknown_prohibits_recovery(self):
        for sql in [
            "UPDATE operational_daily_budget SET owner='prior'",
            "UPDATE operational_daily_budget SET candidates='[]'",
            "INSERT INTO operational_daily_budget(day,owner) VALUES('2027-01-01','owned')",
            "INSERT INTO operational_daily_budget(day,started) VALUES('2027-01-01',1)",
            "INSERT INTO operational_daily_budget(day,attempts) VALUES('2027-01-01',NULL)",
            "INSERT INTO operational_daily_budget(day,attempts) VALUES('2027-01-01',1)",
            "INSERT INTO normal_daily_runs VALUES('2027-01-01')",
            "UPDATE operational_provider_calls SET benchmark=0",
            "UPDATE operational_provider_calls SET basis='disputed'",
            "UPDATE operational_provider_calls SET debit=NULL",
            "UPDATE operational_provider_calls SET debit=0 WHERE basis='estimated'",
            "INSERT INTO gate_trial_calls_v1 VALUES('orphan','2027-01-01','openrouter','test',1,'x',350000000,400000000)",
            "UPDATE operational_provider_calls SET ended=NULL",
            "UPDATE operational_provider_calls SET provider='openai'",
            "UPDATE operational_provider_calls SET debit=0 WHERE basis='reserved'",
            "INSERT INTO interest_runs_v1 VALUES('open','2027-01-01','x','x',NULL,NULL)",
            "INSERT INTO gate_trial_runs_v1 VALUES('2027-01-01','active',NULL,NULL,0,'[]')",
        ]:
            with self.subTest(sql=sql), closing(sqlite3.connect(self.paths[0])) as db:
                db.execute(sql)
                with self.assertRaises(ValueError):
                    a.money(db)

    def test_previous_router_development_hold_and_experiment_slot(self):
        self.sql("""CREATE TABLE router_development_v1(day TEXT,debit INTEGER,maximum INTEGER);
            INSERT INTO router_development_v1 VALUES ('2026-12-31',NULL,100000000);""")
        with self.assertRaises(ValueError):
            a.inspect(self.home)
        self.sql("""UPDATE router_development_v1 SET debit=100000000;
            INSERT INTO operational_daily_budget(day,spent) VALUES ('2027-01-01',.3);
            INSERT INTO router_development_v1 VALUES ('2027-01-01',300000000,500000000);
            INSERT INTO operational_provider_calls VALUES('g','gate','2027-01-01','google','gemini-3.8-flash',
                50000000,4000,1,'2027-01-01',50000000,'estimated');
""")
        balance, _, hold = a.inspect(self.home)
        self.assertEqual(a.room(balance, .1, None, hold), (8050000000, 2200000000, 298))
        self.sql("UPDATE operational_daily_budget SET spent=.2")
        with self.assertRaises(ValueError):
            a.inspect(self.home)

    def test_caps_and_key_limits(self):
        balance, _, hold = a.inspect(self.home)
        for name, value in (("google", 10*a.USD), ("slots", 300), ("shared", 2450000001)):
            with self.assertRaises(ValueError):
                a.room(dict(balance, **{name:value}), 0, None, hold)
        for usage, left in ((2.46,None),(0,.54),(-1,None),(0,float("nan"))):
            with self.assertRaises(ValueError):
                a.room(balance, usage, left, hold)

    def test_same_day_receipts_any_track_and_gap_alias(self):
        for aliases in ([],["gap"],["a","a"]):
            with self.assertRaises(ValueError):
                a.inspect(self.home, plan=dict(day=a.TODAY, aliases=aliases))
        self.sql("UPDATE paper_quality_assessments SET assessed_at='2027-01-01T04:00:00Z'", 3)
        with self.assertRaises(ValueError):
            a.inspect(self.home)

    def test_verified_restore_and_changed_generation(self):
        source = dict(repository=gate.PUBLIC, ref="refs/heads/main", run_id="17", run_attempt="1", sha=SHA)
        archive = self.tmp / "fake.tar.gz"
        with patch.object(runtime_snapshot, "datetime", wraps=datetime) as clock:
            clock.now.return_value = NOW.replace(hour=0)
            runtime_snapshot.pack_snapshot(archive, self.home, source=source)
        info = {}
        runtime_snapshot.restore_snapshot(archive, root=self.home, report=info)
        (self.tmp / "state-restore.json").write_text(json.dumps(dict(info,restored=True,generation=7)))
        gate.finance.state._write_marker(7)
        channel = MemoryChannel()
        os.environ["CHECKPOINT"] = gate.ticket(channel.inventory()[0])
        with chdir(self.home), patch.object(gate.finance, "Channel", return_value=channel), \
                patch.object(gate.finance, "datetime", wraps=datetime) as now:
            now.now.return_value = NOW
            gate.checkpoint(self.tmp, False)
            gate.checkpoint(self.tmp, True, again=True)
            channel.files[12]["digest"] = "sha256:" + "1"*64
            with self.assertRaises(ValueError):
                gate.checkpoint(self.tmp, True, again=True)
            channel.new(13, gate.finance.state.generation_asset(8), b"changed")
            with self.assertRaises(ValueError):
                gate.checkpoint(self.tmp, True, again=True)
        self.assertFalse(channel.calls)

    def test_reading_work_and_history_must_be_accounted_for(self):
        self.sql("""CREATE TABLE interest_reports_v1(owner TEXT,day TEXT);
            CREATE TABLE interest_history_v1(owner TEXT,day TEXT);
            CREATE TABLE interest_calls_v1(owner TEXT,day TEXT,reference TEXT);
            INSERT INTO interest_history_v1 VALUES('h','2027-01-01');""")
        with closing(sqlite3.connect(self.paths[0])) as db,db:
            for n,cost in [(15,530787000),(33,828280500)]:
                db.execute("INSERT INTO interest_runs_v1 VALUES(?,?,'x','x','x','complete')",(str(n),a.TODAY))
                db.execute("INSERT INTO interest_reports_v1 VALUES(?,?)",(str(n),a.TODAY))
                for i in range(n):
                    key = f"synthetic-{n}-{i}"
                    db.execute("INSERT INTO interest_calls_v1 VALUES(?,?,?)",(str(n),a.TODAY,key))
                    db.execute("""INSERT INTO operational_provider_calls VALUES(?,?,?,'google','x',?,4,2,?,?,
                                'estimated')""",(key,str(n),a.TODAY,cost,a.TODAY,cost-n+1 if not i else 1))
            a.check_list(db)
            db.execute("DELETE FROM operational_provider_calls WHERE reference='synthetic-33-2'")
            with self.assertRaises(ValueError):
                a.check_list(db)

    def test_reconciles_paid_receipts_and_rejects_mismatched_promotions(self):
        from test_gemini_promotion_pair import PairModels, run_gate
        record = run_gate(PairModels())
        for i in range(4):
            self.sql("ALTER TABLE paper_quality_assessments ADD COLUMN assessor_type TEXT DEFAULT 'llm'", i)
        with closing(sqlite3.connect(self.paths[0])) as db,db:
            db.execute("INSERT INTO paper_quality_assessments VALUES(2,?,?,?,'llm')",
                       (record.canonical_id,a.TODAY,json.dumps(record.to_dict())))
        metrics=dict(budget=dict(reservation_day_utc=a.TODAY),assessment=dict(
            papers_attempted=1,papers_successfully_assessed=1,promoted=1))
        a.verify_counts(self.home,metrics,1)
        for key in metrics["assessment"]:
            with patch.dict(metrics["assessment"],{key:0}),self.assertRaises(ValueError):
                a.verify_counts(self.home,metrics,1)

    def test_reconciles_verified_persist_roundtrip(self):
        from test_gemini_promotion_pair import PairModels, run_gate
        record = run_gate(PairModels())
        for i in range(4):
            self.sql("ALTER TABLE paper_quality_assessments ADD COLUMN assessor_type TEXT DEFAULT 'llm'", i)
        before,prior,_=a.inspect(self.home)
        with closing(sqlite3.connect(self.paths[0])) as db,db:
            db.execute("INSERT INTO paper_quality_assessments VALUES(2,?,?,?,'llm')",
                       (record.canonical_id,a.TODAY,json.dumps(record.to_dict())))
        self.sql("""INSERT INTO operational_daily_budget(day,spent,attempts) VALUES('2027-01-01',.0042,1);
            INSERT INTO operational_provider_days VALUES('2027-01-01',.0042);
            INSERT INTO operational_provider_calls VALUES('science','s','2027-01-01','google','gemini-3.8-flash',
                    50000000,4000,0,'2027-01-01',20000000,'estimated');""")
        meta=dict(repository=gate.PUBLIC, ref="refs/heads/main", run_id="17", run_attempt="1", sha=SHA)
        os.environ.update(GITHUB_RUN_ID="17",GITHUB_RUN_ATTEMPT="1",GITHUB_SHA=SHA)
        tar=self.tmp/"test.tar.gz"
        with patch.object(runtime_snapshot, "datetime", wraps=datetime) as clock:
            clock.now.return_value = NOW.replace(hour=0)
            manifest=runtime_snapshot.pack_snapshot(tar,self.home,source=meta)
        proof={}
        runtime_snapshot.restore_snapshot(tar,root=self.home,report=proof)
        gate.finance.state._write_marker(9)
        report=dict(cost=dict(unknown_cost_calls=0,unattributed_calls=0),
            assessment=dict(papers_attempted=1,papers_successfully_assessed=1,promoted=1),
            budget=dict(prior_daily_attempts=0,papers_assessed_total=1,reservation_day_utc=a.TODAY),
            provider_ledger=dict(day=a.TODAY,benchmark_attempts=0,combined_limit_usd=13,
                providers=dict(google=dict(used_usd=1.92,run_usd=.02),openrouter=dict(run_usd=.0042))),
            origin=dict(event="workflow_dispatch",purpose="recovery",run_id="17",attempt="1"))
        for name,value in [("jan1-before",[before,prior]),("discovery-assessment",report),
                           ("state-restore",dict(generation=7)),("state-persist",dict(
                               generation=9,persisted=True,manifest=manifest,roundtrip=proof["verification"]))]:
            (self.tmp / (name+".json")).write_text(json.dumps(value))
        with chdir(self.home), patch.object(gate, "check_list"), patch.object(gate.finance, "datetime", wraps=datetime) as clock:
            clock.now.return_value=NOW
            gate.settlement(self.tmp)
            gate.finance.state._write_marker(8)
            with self.assertRaises(ValueError):
                gate.settlement(self.tmp)

    def test_settlement_and_prior_history_binding(self):
        before, prior, _ = a.inspect(self.home)
        self.sql("""INSERT INTO operational_daily_budget(day,spent,attempts) VALUES ('2027-01-01',.08,1);
            INSERT INTO operational_provider_days VALUES ('2027-01-01',.08);
            INSERT INTO paper_quality_assessments VALUES(2,'new','2027-01-01T12:00:00Z','{}');""")
        after, retained, _ = a.inspect(self.home, settled=True)
        self.assertEqual(prior, retained)
        self.assertEqual(after["attempts"], before["attempts"]+1)
        self.sql("UPDATE paper_quality_assessments SET payload_json='changed' WHERE id=1", 2)
        self.assertNotEqual(prior, a.inspect(self.home, settled=True)[1])


class Identity(unittest.TestCase):
    def setUp(self):
        self.env = dict(GITHUB_REPOSITORY=gate.PUBLIC,GITHUB_ACTIONS="true",
            GITHUB_WORKFLOW_REF=gate.PUBLIC+"/"+gate.SCOUT+"@refs/heads/main",
            GITHUB_REF="refs/heads/main",GITHUB_ACTOR=gate.finance.OWNER,GITHUB_TRIGGERING_ACTOR=gate.finance.OWNER,
            GITHUB_EVENT_NAME="workflow_dispatch",GITHUB_RUN_ATTEMPT="1",GITHUB_RUN_ID="11",GITHUB_SHA=SHA,
            PAPER_SCOUT_TRIGGER="manual",NORMAL_DAILY="false",PAPER_SCOUT_WORKLOAD="recovery",JAN1_PROOF="10")
        self.runs = {k:dict(id=k,path=gate.SCOUT,conclusion=v,run_attempt=1) for k,v in gate.PRIOR.items()}
        common = dict(head_sha=SHA,head_branch="main",event="workflow_dispatch",actor=dict(login=gate.finance.OWNER),
                      run_attempt=1)
        self.runs[10]=dict(common,id=10,path=gate.CHECK,display_title=gate.TITLE+"0"*64,status="completed",
                           conclusion="success",updated_at=NOW.isoformat())
        self.runs[11]=dict(common,id=11,path=gate.SCOUT,status="in_progress")
        self.runs[gate.CLOCK]=dict(id=gate.CLOCK,path="clock",status="waiting",
                                   display_title="Paper Scout clock · target 2027-01-02T05:30Z")
        self.others=[]

    def fetch(self, endpoint):
        if endpoint == "/commits/main":
            return dict(sha=SHA)
        if "created=" in endpoint:
            return dict(total_count=len(self.runs),workflow_runs=list(self.runs.values()))
        if endpoint.endswith("/jobs"):
            return dict(total_count=1,jobs=[dict(conclusion="success",steps=[
                dict(name="Verify admission",conclusion="success")])])
        return dict(total_count=len(self.others),workflow_runs=self.others)

    def test_wrong_identity_and_boundary(self):
        gate.context(self.env, NOW, True)
        for key in self.env:
            with self.subTest(key=key),self.assertRaises(ValueError):
                gate.context(dict(self.env, **{key:"invalid"}), NOW, True)
        with self.assertRaises(ValueError):
            gate.context(self.env, NOW+timedelta(days=1), True)

    def test_replay_stale_changes_clock_and_pending(self):
        def check(now=NOW):
            gate.operations(self.fetch,self.env,"0"*64,now,True)
        check()
        for rid,key,value in [(10,"display_title","other"),(10,"conclusion","skipped"),(11,"head_sha","b"*40),
                              (10,"run_attempt",2),(gate.CLOCK,"status","in_progress"),(53134190525,"run_attempt",2)]:
            with patch.dict(self.runs[rid],{key:value}),self.assertRaises(ValueError):
                check()
        with self.assertRaises(ValueError):
            check(NOW+timedelta(hours=1))
        with self.assertRaises(ValueError):
            check(gate.CUTOFF)
        self.others=[dict(id=999)]
        with self.assertRaises(ValueError):
            check()
        self.others=[]
        self.runs[12]=dict(self.runs[11],id=12)
        with self.assertRaises(ValueError):
            check()

    def test_standalone(self):
        del self.runs[11]
        self.runs[10].update(status="in_progress",conclusion=None)
        gate.operations(self.fetch,dict(self.env,GITHUB_RUN_ID="10"),"0"*64,NOW,False)

    def test_read_only_and_recovery_only_wiring(self):
        def flow(path):
            return yaml.load((ROOT/path).read_text(),Loader=yaml.BaseLoader)
        check, scout = flow(gate.CHECK), flow(gate.SCOUT)
        self.assertEqual(check["concurrency"],scout["concurrency"])
        self.assertEqual(list(check["on"]),["workflow_dispatch"])
        self.assertEqual(check["permissions"],{"actions":"read","contents":"read"})
        for forbidden in (" persist","upload-artifact","GEMINI_API_KEY }}","operational-assess","--claim","--allow-initialize"):
            self.assertNotIn(forbidden,str(check))
        self.assertIn("inputs.jan1_preflight == ''", scout["jobs"]["claim"]["if"])
        steps = scout["jobs"]["scout"]["steps"]
        names = [s.get("name") for s in steps]
        i=names.index("Reserve daily assessment budget in private state")
        self.assertIn("jan1_preflight.py recheck",steps[i-1]["run"])
        self.assertLess(steps[i]["run"].index("jan1_preflight.py current"),steps[i]["run"].index("--claim"))
        self.assertLess(names.index("Persist private Paper Scout state"), names.index("Reconcile January 1 receipts and settlement"))
        for step in check["jobs"]["verify"]["steps"]:
            if "run" in step:
                subprocess.run(["bash","-n"],input=step["run"],text=True,check=True)
            if "PAPER_SCOUT_STATE_TOKEN" in step.get("env",{}):
                self.assertNotIn("OPENROUTER_API_KEY",step["env"])
