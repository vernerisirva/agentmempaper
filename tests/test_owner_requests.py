from contextlib import closing
from datetime import timedelta
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import owner_requests as r, interest_queue as order, daily_budget as budget, queue_comparison as q
from test_queue_comparison import row
from test_interest_queue import DAY
import test_interest_queue


class Requests(unittest.TestCase):
    def setUp(self):
        self.home=Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.db=self.enterContext(closing(sqlite3.connect(":memory:")))
        self.cmd=r.event(DAY,1,"1"*64,"2"*64,"request")

    def test_real_signatures_expiry_and_unauthorized_changes(self):
        self.assertFalse(r.enabled())
        key=self.home/"key"
        subprocess.run(["ssh-keygen","-q","-t","ed25519","-f",str(key),"-N",""],check=True)
        signer=" ".join(key.with_suffix(".pub").read_text().split()[:2])
        envelope=r.sign(self.cmd,key)
        self.assertEqual(self.cmd,r.verify(envelope,signer,DAY))
        message,proof=json.loads(r.base64.b64decode(envelope))
        fake=r.base64.b64encode(r.wire([message|dict(operation="cancel"),proof])).decode()
        for value,s,d in ((fake,signer,DAY),(envelope,signer+" extra",DAY),(envelope,signer,DAY+timedelta(days=7)),
                          (envelope,signer,DAY-timedelta(days=1)),("?"*5000,signer,DAY)):
            with self.assertRaises(ValueError):
                r.verify(value,s,d)
        for changes in (dict(sequence=True),dict(audience="other"),dict(budget=1),dict(binding="arbitrary")):
            with self.assertRaises(ValueError):
                r.validate(self.cmd|changes,DAY)

    def test_durable_sequence_and_cancellation(self):
        path=self.home/"inbox.sqlite3"
        with closing(sqlite3.connect(path)) as db,db:
            self.assertTrue(r.accept(db,self.cmd,DAY))
            self.assertTrue(r.accept(db,self.cmd,DAY))
            self.assertFalse(r.accept(db,self.cmd|dict(operation="cancel"),DAY))
        with closing(sqlite3.connect(path)) as db,db:
            self.assertFalse(r.accept(db,self.cmd|dict(operation="cancel",sequence=2),DAY))
            self.assertFalse(r.accept(db,self.cmd,DAY))
            self.assertEqual(list(db.execute("SELECT status FROM owner_mailbox_v1")),[("cancelled",),("cancelled",)])

    def test_no_second_position_or_repeat_after_interruption(self):
        self.assertTrue(r.accept(self.db,self.cmd,DAY))
        turns=[[self.cmd["binding"],0]]
        with patch.object(r,"incoming",return_value=self.cmd):
            r.claim(self.db,self.cmd,"owner",DAY,turns)
            with self.assertRaises(ValueError):
                r.claim(self.db,self.cmd,"other",DAY,turns)
        self.assertFalse(r.accept(self.db,self.cmd|dict(sequence=2),DAY))
        second=self.cmd|dict(sequence=3,ref="3"*64)
        with patch.object(r,"incoming",return_value=second), self.assertRaises(sqlite3.IntegrityError):
            r.claim(self.db,second,"next",DAY,turns)
        r.finish(self.db,"owner","access_failed")
        self.assertEqual(self.db.execute("SELECT status FROM owner_mailbox_v1 WHERE sequence=1").fetchone()[0],"access_failed")

    def test_owner_is_behind_deadlines_and_outside_cap_can_enter(self):
        rows=[row(1,second=True),row(2,core=True),*[row(i) for i in range(3,60)]]
        items=q.frame(rows,{f"work{i}":(98-i,"topic",40) for i in range(60)})
        picks=list(q.rotate(items,"J","fixed",turns=12))
        target=next(w for w in reversed(items) if w.ref not in {p[0].ref for p in picks})
        cmd=self.cmd|dict(ref=target.ref,binding=q.binding(target.c,target.copies[0][1]))
        self.assertEqual(r.promote(picks,cmd,30,0,items),(picks,None))
        new,chosen=r.promote(picks,cmd,45,0,items)
        self.assertEqual(chosen,cmd)
        self.assertEqual(len(new),len(picks))
        self.assertEqual([x[-1] for x in new[:3]],["second","deadline","owner"])
        self.assertEqual(new[2][0],target)
        self.assertEqual(r.promote(picks,cmd|dict(binding="0"*64),45,0,items),(picks,None))

    def test_claim_and_settlement_share_the_existing_owner(self):
        fixture=test_interest_queue.Rotation()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        item=next(w for w in q.frame(fixture.rows,{}) if w.c.canonical_id=="work40")
        cmd=self.cmd|dict(ref=item.ref,binding=q.binding(item.c,item.copies[0][1]))
        with patch.object(r,"incoming",return_value=cmd),patch.object(r,"enabled",return_value=True):
            from test_interest_queue import NOW
            plan=order.freeze(fixture.path,NOW,fixture.rows,90)
            self.assertEqual(plan["priority"],cmd)
            with patch.object(r,"incoming",return_value=cmd|dict(operation="cancel")):
                with self.assertRaises(ValueError):
                    budget.reserve_day(fixture.path,DAY,plan["aliases"],rotation=plan)
            owner=budget.reserve_day(fixture.path,DAY,plan["aliases"],rotation=plan)
            budget.start_day(fixture.path,DAY,owner)
            restored=order.load(fixture.path,owner)
            selected,_=order.restore(restored,fixture.rows,DAY)
            self.assertEqual(selected[2].canonical_id,"work40")
            budget.settle_day(fixture.path,DAY,owner,0,0,DAY,rotation_progress=0,request_status="not_reached")
            self.assertIsNone(r.prepare(fixture.path,DAY))

    def test_out_of_order_cancel_cannot_resurrect(self):
        self.assertTrue(r.accept(self.db,self.cmd,DAY))
        b=self.cmd|dict(ref="3"*64,sequence=2)
        self.assertFalse(r.accept(self.db,b|dict(operation="cancel",sequence=3),DAY))
        self.assertFalse(r.accept(self.db,b,DAY))
        self.assertEqual(self.db.execute("SELECT ref,status FROM owner_mailbox_v1").fetchall(),[(self.cmd["ref"],"pending")])

    def test_residual_capacity_is_checked_inside_claim(self):
        self.db.execute("CREATE TABLE operational_daily_budget(day,attempts)")
        self.db.execute("INSERT INTO operational_daily_budget VALUES(?,261)",(str(DAY),))
        with patch.object(r,"incoming",return_value=self.cmd), self.assertRaises(ValueError):
            r.claim(self.db,self.cmd,"owner",DAY,[[self.cmd["binding"],0]])
