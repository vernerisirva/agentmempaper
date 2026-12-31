"""Private rotation gates, reservation integrity, execution and interruption behavior."""
from contextlib import closing
from dataclasses import replace
from datetime import datetime, UTC, timedelta
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import daily_budget as budget, daily_run, interest_queue as order
from paper_scout.operational_preflight import RunBudget
from test_queue_comparison import NORMAL, row
import test_operational_eligibility as operational_tests

NOW = datetime(2027,1,7,tzinfo=UTC)
DAY = NOW.date()
ON = dict(policy="rotation",threshold=85,**dict.fromkeys(order.APPROVALS,True))


class Rotation(unittest.TestCase):
    def setUp(self):
        self.home=Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.path=self.home/"state"
        self.cfg=self.home/"switch"
        self.enterContext(patch.object(order,"POLICY",self.cfg))
        self.enterContext(patch.dict(os.environ,NORMAL,clear=True))
        self.enterContext(patch.object(order,"bind_sources",side_effect=lambda p,_:p))
        self.enterContext(patch.object(order.private_shadow,"safe_pool",side_effect=lambda p,_:p))
        self.enterContext(patch.object(order.q,"scores",return_value={f"work{i}":(97-i,"topic",40) for i in range(100)}))
        self.cfg.write_text(json.dumps(ON))
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute(daily_run.SCHEMA)
            db.execute("INSERT INTO normal_daily_runs VALUES(?,?,?,?,?,?,?)",(str(DAY),"111","1","clock","now",None,0))
        self.rows=[row(93,core=True),row(95,second=True),*[row(i) for i in range(49)]]

    def plan(self):
        return order.freeze(self.path,NOW,self.rows,60)

    def test_gate_and_rollback(self):
        self.assertEqual(order.setting(DAY),85)
        self.assertIsNone(order.setting(order.trial_hold.DAYS[1]))
        for cfg in [ON|{k:1} for k in order.APPROVALS]+[ON|dict(threshold=True),ON|dict(policy="current"),{}]:
            self.cfg.write_text(json.dumps(cfg))
            self.assertIsNone(self.plan())
        self.cfg.write_text("invalid")
        self.assertIsNone(self.plan())
        for threshold in (80,85,90,95):
            self.cfg.write_text(json.dumps(ON|dict(threshold=threshold)))
            self.assertEqual(self.plan()["threshold"],threshold)
        with patch.dict(os.environ,NORMAL_DAILY="false"):
            self.assertIsNone(self.plan())
        with patch.object(order.q,"scores",return_value={}):
            self.assertIsNone(self.plan())

    def test_restart_revalidates_subset_never_transfers_or_reorders(self):
        plan=self.plan()
        self.assertEqual(plan,self.plan())
        owner=budget.reserve_day(self.path,DAY,plan["aliases"],rotation=plan)
        restored=order.load(self.path,owner)
        self.assertEqual(restored,{k:v for k,v in plan.items() if k!="aliases"})
        self.assertIsNone(order.load(self.path,"other"))
        picked,steps=order.restore(restored,list(reversed(self.rows)),DAY)
        self.assertEqual([p.canonical_id for p in picked[:3]],["work95","work93","work0"])
        changed=[row(93,"y",core=True),(*row(0)[:2],("v2",)),row(1),row(3),row(2),row(55)]
        again,_=order.restore(restored,changed,DAY)
        allowed={p.canonical_id for p in again}
        self.assertEqual(allowed,{"work1","work2","work3"})
        self.assertEqual(again,[p for p in picked if p.canonical_id in allowed])
        self.assertEqual(order.restore(restored,changed,DAY+timedelta(days=1)),([],{}))
        self.assertIsNone(budget.reserve_day(self.path,DAY))
        budget.start_day(self.path,DAY,owner)
        with self.assertRaises(ValueError):
            budget.start_day(self.path,DAY,owner)
        progress=steps["x","work0"]
        budget.settle_day(self.path,DAY,owner,0,0,DAY,rotation_progress=progress)
        self.assertEqual(self.plan()["start"],progress)
        with self.assertRaises(ValueError):
            order.load(self.path,owner)

    def test_transaction_aborts_and_holds_survive(self):
        plan=self.plan()
        for bad in (dict(start=3),dict(ids=[]),dict(turns=[]),dict(aliases=[])):
            with self.assertRaises(ValueError):
                budget.reserve_day(self.path,DAY,plan["aliases"],rotation=plan|bad)
        owner=budget.reserve_day(self.path,DAY,plan["aliases"],rotation=plan)
        budget.start_day(self.path,DAY,owner)
        budget.settle_day(self.path,DAY,owner,0,0,DAY,hold=True,rotation_progress=3)
        self.assertIsNone(budget.reserve_day(self.path,DAY))
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(order.cursor(db),0)

    def test_walk_preserves_order_advances_only_on_reached_turns(self):
        h=operational_tests.AcquisitionWalk()
        nominees=[replace(h.nominee("t",i,str(i)),queue=q) for i,q in enumerate(("recent","recent","backlog","recent","backlog"))]
        b=RunBudget(max_per_run=3)
        b.rotation_progress=0
        b.rotation_steps={("t",str(i)):1 for i in range(5)}
        results={str(i):h.fake_assessment("success",gemini=1,openrouter=1,cost=.03,status="pass") for i in range(5)}
        metrics,_,seen,_=h.walk(nominees,results,b)
        self.assertEqual(seen,["0","1","2"])
        self.assertEqual(b.rotation_progress,3)
        self.assertNotIn("rotation",json.dumps(metrics.to_dict()))
        self.assertNotIn("rotation",json.dumps(b.to_dict()))

    def test_claim_step_lacks_scope_and_lost_plan_cannot_fallback(self):
        plan=self.plan()
        del os.environ["PAPER_SCOUT_ASSESSMENT_IDS"]
        owner=budget.reserve_day(self.path,DAY,plan["aliases"],rotation=plan)
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("DELETE FROM rotation_claims_v1")
        with self.assertRaises(ValueError):
            order.load(self.path,owner)

    def test_skipped_turns_do_not_advance(self):
        selected,steps=order.restore(self.plan(),[row(3),row(8)],DAY)
        self.assertEqual(len(selected),2)
        self.assertEqual(sum(steps.values()),2)

class Revision(unittest.TestCase):
    def test_revision_observation_and_role_are_frozen(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            path=root/"data/paper_scout.sqlite3"
            path.parent.mkdir()
            rows=[row(7,"agent_memory")]
            with closing(sqlite3.connect(path)) as db,db:
                db.execute("CREATE TABLE arxiv_versions(canonical_key,revision,updated)")
                db.execute("INSERT INTO arxiv_versions VALUES('work7',1,'now')")
            first=order.bind_sources(rows,root)
            with closing(sqlite3.connect(path)) as db,db:
                db.execute("UPDATE arxiv_versions SET revision=2")
            second=order.bind_sources(rows,root)
            self.assertNotEqual(first,second)
            self.assertNotEqual(second[0][2],order.bind_sources([row(7,"agent_memory",second=True)],root)[0][2])
