"""Private observation checks. Synthetic inputs under explicit fake workflow identities only."""
from contextlib import closing
from copy import deepcopy
from datetime import date, datetime, UTC, timedelta
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import sys
import unittest
from unittest.mock import patch

from paper_scout import ps5_capture as tap, ps5_study as study, ps5_wire as wire
from paper_scout import queue_trace as trace, queue_comparison as q
from experiments.queue_observer_v1 import observer as obs
import test_queue_integration as fixture
from test_queue_comparison import row

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("private_ps5", ROOT/".github/scripts/private_ps5.py")
sender = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sender)


class TestCapture(unittest.TestCase):
    def setUp(self):
        path = os.environ.get("PATH",os.defpath)
        fixture.Day.setUp(self)
        os.environ["PATH"] = path

    def simulate(self, day=wire.START):
        os.environ.update(GITHUB_WORKFLOW_REF=tap.FLOW, RUNNER_TEMP=str(self.home),
                          PAPER_SCOUT_PS5_TAP="v1")
        def snap(*args):
            tap.save("plan", study.snapshot(*args))
        old_claim, old_finish = trace.claim, trace.finish
        def claim(*args):
            old_claim(*args)
            with patch.object(tap, "datetime") as clock:
                clock.now.return_value = fixture.at(day, 3)
                tap.claim(*args)
        def finish(path, day, owner, metrics, budget):
            old_finish(path, day, owner, metrics, budget)
            with patch.object(tap, "datetime") as clock:
                clock.now.return_value = fixture.at(day, 9)
                tap.walk(day, owner, metrics, budget)
        with patch.object(tap, "capture", side_effect=snap), patch.object(
                trace, "claim", side_effect=claim), patch.object(trace,"finish",side_effect=finish):
            fixture.Day.build(self, day)
        self.args = (self.path, self.home, fixture.at(day, 12).isoformat(), 222,
                     [str(day),os.environ["GITHUB_RUN_ID"],"1"], "clock", [0,0])

    def record(self):
        private, s = study.project(*self.args)
        item = dict(s, day=self.args[4][0], run=self.args[4][1], attempt="1",
                    event="clock", source="1"*40, checkout="2"*40, version=1,
                    generation=222, captured=self.args[2], binding=sha256(sender.encode(private)).hexdigest())
        wire.validate([item])
        wire.check_private(private,item)
        for text in ("work0", "Never record",fixture.CANARY,"version-one"):
            self.assertNotIn(text, json.dumps([private,item]))
        return item

    def test_overlap_and_wire(self):
        self.simulate()
        before = self.path.read_bytes()
        s = self.record()
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual((s["paid"],s["technical"],s["completed"]),(1,1,1))
        self.assertEqual(set(s["prefixes"]["45"]),set("ABDJH"))
        for k,v in (("binding","bad"),("paid",True),("attempt","2"),("end",[0,0]),
                    ("other","private"),("checkout","bad"),("version",2)):
            with self.subTest(field=k),self.assertRaises(ValueError):
                wire.validate([s|{k:v}])
        with self.assertRaises(ValueError):
            wire.validate([s,s])
        bad = deepcopy(s)
        bad["prefixes"]["45"]["H"]["text"] = "leak"
        with self.assertRaises(ValueError):
            wire.validate([bad])
        self.assertEqual(wire.continuity([s],wire.START)[str(wire.START)],"matched")
        self.assertEqual(wire.continuity([s],wire.START+timedelta(days=1))["2027-01-05"],"missing")
        self.assertEqual(wire.incoming(s,wire.START+timedelta(days=1)),s["end"])
        self.assertEqual(wire.incoming(s,wire.START+timedelta(days=2)),[0,0])

    def test_after_expiry(self):
        self.simulate(date(2027,2,3))
        self.record()
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertFalse(db.execute("PRAGMA table_info(queue_trace_v1)").fetchall())
            db.execute("UPDATE operational_provider_calls SET debit=0")
        with self.assertRaises(ValueError):
            study.project(*self.args)

    def test_reject_bad_execution(self):
        self.simulate()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE normal_daily_runs SET takeovers=1")
        with self.assertRaises(ValueError):
            study.project(*self.args)

    def test_last_day_and_binding(self):
        self.simulate(wire.LAST)
        self.record()
        data = study.read("claim")
        data["binding"] = "a"*64
        tap.location("claim").write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            study.project(*self.args)

    def test_worker_outside_source(self):
        self.simulate()
        (self.home/"scratch").mkdir()
        (self.home/"scratch/checkpoint.sqlite").write_bytes(self.path.read_bytes())
        root = self.home/"worker"
        (root/"reports/paper_scout").mkdir(parents=True)
        for package in ("paper_scout","experiments","config"):
            (root/package).symlink_to(ROOT/package, target_is_directory=True)
        for p in self.home.glob("operational-metrics*.json"):
            (root/"reports/paper_scout"/p.name).write_bytes(p.read_bytes())
        with patch.object(sender,"ROOT",root):
            actual = sender.project(self.home/"scratch/checkpoint.sqlite",*self.args[2:],self.home)
        self.assertEqual(list(study.project(*self.args)),actual)

    def test_only_ordinary_step_and_only_supported_dates(self):
        os.environ.update(GITHUB_WORKFLOW_REF=tap.FLOW, RUNNER_TEMP=str(self.home),
                          PAPER_SCOUT_PS5_TAP="v1")
        for day in (wire.FIRST,wire.START,trace.LAST,trace.LAST+timedelta(days=1),wire.LAST):
            with patch.object(tap,"datetime") as clock:
                clock.now.return_value = fixture.at(day, 1)
                self.assertTrue(tap.enabled())
                with patch.dict(os.environ, GITHUB_EVENT_NAME="schedule",PAPER_SCOUT_TRIGGER=""):
                    self.assertTrue(tap.enabled())
                for k,v in (("PAPER_SCOUT_TRIGGER",""),("PAPER_SCOUT_WORKLOAD","recovery"),
                            ("GITHUB_RUN_ATTEMPT","2"),("NORMAL_DAILY","false"),
                            ("GITHUB_REF","refs/pull/172/merge"),("PAPER_SCOUT_PS5_TAP","")):
                    with patch.dict(os.environ,{k:v}):
                        self.assertFalse(tap.enabled())
        for day in (wire.FIRST-timedelta(days=1),wire.LAST+timedelta(days=1)):
            with patch.object(tap,"datetime") as clock:
                clock.now.return_value = fixture.at(day,1)
                self.assertFalse(tap.enabled())

    def test_all_states_match_direct_observer(self):
        pool = [row(i,core=i<3,queue="backlog" if i%7==0 else "recent") for i in range(130)]
        selected = [r[1] for r in pool]
        day=wire.START
        ids=(str(day),"111","1")
        scores={c.canonical_id:(i%101,"test",0) for i,c in enumerate(selected)}
        report=q.compare(pool,selected,scores,day,0,45,q.token(ids),600,45)
        data=study.snapshot(fixture.at(day,1),pool,selected,scores,ids,0,300,report)
        for i in range(40):
            start=list(divmod(i,10))
            direct=obs.observe(pool,selected,scores,day=day,profile=data["profile"],owner=ids,
                 prior=0,maximum=300,original=report,state=obs.State(day,data["profile"],*start))
            rows,end=study.materialize(data,start)
            self.assertEqual(rows["H"],[study.entry(x) for x in direct.prefix(100)["H"]])
            self.assertEqual(end,[direct.successor.phase,direct.successor.tenths])

        data["variants"][0][0][1][0]="a"*64
        with self.assertRaises(ValueError):
            study.materialize(data,[0,0])

    def test_failed_tap_leaves_original_plan_and_receipts(self):
        with patch.object(tap,"capture",side_effect=OSError()):
            fixture.Day.build(self,wire.START)
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM queue_shadow_v1").fetchone()[0],1)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM queue_trace_v1").fetchone()[0],3)
            self.assertEqual(db.execute("SELECT attempts,owner FROM operational_daily_budget").fetchone(),(1,None))

    def test_hash_exact_text_only(self):
        from types import SimpleNamespace
        items = q.frame([row(0),row(1)],{})
        paper = SimpleNamespace(canonical_id="work0",title="  A title",screening_abstract="Method.  Result.",
                                abstract_summary="short")
        texts,cases = study.text_index(items,{"x":[paper]},True)
        self.assertEqual(list(texts.values()),[q.token("A title","Method. Result.")])
        self.assertEqual(len(cases),2)
        self.assertNotIn("Method",str(cases))
        paper.abstract_summary = paper.screening_abstract
        self.assertFalse(study.text_index(items,{"x":[paper]},False)[0])

    def test_private_release_roundtrip_and_rejection(self):
        self.simulate()
        state = (222,1,7,10,"d",())
        ids = {wire.VAULT:2,wire.REPORT:3}
        storage = {k:{} for k in ids}
        writes=[]
        blobs={}
        class Channel(sender.Channel):
            def __init__(self):
                self.repo = "fake/private"

            def inventory(self):
                return state, {}

            def get(self, suffix=""):
                if "/tags/" in suffix:
                    tag=suffix.split("/")[-1]
                    return dict(name=tag,tag_name=tag,id=ids[tag],draft=False,assets=list(storage[tag].values()))
                tag, = [k for k,v in ids.items() if f"/{v}/assets" in suffix]
                return list(storage[tag].values())

            def cli(self,*args):
                if args[0]=="api":
                    return blobs[int(args[1].split("/")[-1])]
                assert args[:2]==("release","upload") and args[2] in ids
                tag,path=args[2],Path(args[3])
                ident=70+len(writes)
                assert path.name not in storage[tag]
                blobs[ident]=path.read_bytes()
                storage[tag][path.name]=dict(id=ident,name=path.name,size=len(blobs[ident]),
                    digest="sha256:"+sha256(blobs[ident]).hexdigest(),state="uploaded")
                writes.append(tag)

        (self.home/"state-persist.json").write_text(json.dumps(dict(generation=222,
                manifest=dict(created_at=self.args[2]))))
        (self.home/sender.finance.state.GENERATION_MARKER).write_text('{"generation":222}')
        def projected(*a):
            return study.project(*self.args)
        with patch.object(sender,"Channel",Channel),patch.object(sender,"datetime",wraps=datetime) as clock, \
             patch.object(tap,"enabled",return_value=True),patch.object(sender,"project",projected), \
             patch.object(sender.finance,"checked_copy",return_value=(self.path,wire.START)), \
             patch.object(sender.subprocess,"check_output",side_effect=[b"1"*40,b""]*2), \
             patch.object(sender.os,"umask"),patch.dict(os.environ,GITHUB_SHA="a"*40):
            clock.now.return_value=fixture.at(wire.START,14)
            sender.publish()
            self.assertEqual(writes,[wire.VAULT,wire.REPORT])
            self.assertNotIn(b'"orders"',blobs[71])
            self.assertNotIn(b'"walk"',blobs[71])
            wire.validate(json.loads(blobs[71]))
            with self.assertRaises(ValueError):
                sender.publish()
            self.assertEqual(writes,[wire.VAULT,wire.REPORT])
        with self.assertRaises(ValueError):
            Channel().index("unrelated",state)
        storage[wire.REPORT]["extra"]=dict(id=9,name="unrelated",state="uploaded")
        with self.assertRaises(ValueError):
            Channel().index(wire.REPORT,state)

    @unittest.skipUnless(sys.platform=="linux","production child uses Linux")
    def test_real_private_child(self):
        import time
        os.environ.update(GITHUB_WORKFLOW_REF=tap.FLOW, RUNNER_TEMP=str(self.home),
                          PAPER_SCOUT_PS5_TAP="v1")
        with patch.object(tap,"datetime") as clock:
            clock.now.return_value=fixture.at(wire.START,1)
            fixture.Day.build(self,wire.START)
        path=tap.location("plan")
        for _ in range(100):
            if path.exists() and path.stat().st_size:
                try:
                    study.verify(study.read("plan"))
                    break
                except json.JSONDecodeError:
                    pass
            time.sleep(.05)
        else:
            self.fail("private synthetic child did not deliver a verified snapshot")
