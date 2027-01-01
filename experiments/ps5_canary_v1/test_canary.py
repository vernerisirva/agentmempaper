from datetime import date,timedelta
from dataclasses import replace
import os
from unittest.mock import patch
import unittest

from experiments.ps5_canary_v1 import policy as p, results
from paper_scout.operational_run import OperationalCandidate
from paper_scout.operational_eligibility import RetryState

START=date(2030,1,7)


def inputs(percent=10,arm="D",*,treatment=True,locked=False,day=None):
    trial=p.Trial(arm,percent,START,14 if percent==10 else 28,130890,"rev","score","provider","era")
    i=trial.calendar().index(treatment) if day is None else day
    d=START+timedelta(days=i)
    pool=[]
    for n in range(140):
        key="fiction-"+str(n)
        retry=RetryState(key,False,int(locked and n==2),None,None,True,"never_assessed")
        c=OperationalCandidate(key,"one",n,"fictional",retry,identities=("canonical:"+key,),
            fresh_core=locked and n==0,core_debt=locked and n==1)
        if locked and n==3:
            c=replace(c,retry=replace(retry,reason="adjudication_deferred"))
        pool.append((START,c,("version",)))
    selected=tuple(c for _,c,_ in pool)
    known={c.canonical_id:(25+i*.5,"topic",0) for i,c in enumerate(selected)}
    proof=p.Proof(d,(str(d),str(900+i),"1"),"rev","score","provider","era",
                  True,True,True,True,True,True,True,True,True,False,
                  frozenset(p.q.binding(c,rev) for _,c,rev in pool),frozenset())
    state=p.Record(trial.commitment(),d)
    return trial,state,proof,pool,selected,known,0,0,0


def proposal(args):
    trial,state,proof,pool,selected,*_=args
    batch=p.prepare(*args)
    pos=batch.offers[0].position
    return (trial,batch,proof,pos,selected[pos-1:],{(c.track,c.canonical_id):rev for _,c,rev in pool},
            batch.baseline[:pos-1],frozenset())


class Canary(unittest.TestCase):
    def test_calendar_limits_and_off(self):
        for rate,cap in ((10,2),(25,11),(50,22)):
            for policy in ("D","H"):
                args=inputs(rate,policy)
                trial,batch,proof,pos,lane,*other=proposal(args)
                # H keeps the higher-ranked incumbent at position 40.
                self.assertEqual(len(batch.offers),cap-int(policy=="H" and rate>10))
                self.assertTrue(all(i*100<=rate*o.position for i,o in enumerate(batch.offers,1)))
                cal=trial.calendar()
                self.assertTrue(all(cal[i]!=cal[i+7] for i in range(len(cal)) if i%14<7))
                with patch.dict(os.environ,PS5_CANARY="1"):
                    self.assertIs(p.live_lane(trial,batch,proof,pos,lane,*other),lane)
                out=p.transpose(trial,batch,proof,pos,lane,*other)
                self.assertNotEqual(out[0],lane[0])
                self.assertEqual(set(out),set(lane))
                self.assertEqual(len(out),len(lane))
                control=proposal(inputs(rate,policy,treatment=False))
                self.assertEqual(p.transpose(*control),control[4])

    def test_keep_higher_ranked_incumbent(self):
        for arm in ("D","H"):
            args=inputs(arm=arm)
            args[5][args[4][9].canonical_id]=(100,"topic",0)
            batch=p.prepare(*args)
            self.assertNotIn(10,[o.position for o in batch.offers])

    def test_guards(self):
        args=inputs(50,locked=True)
        batch=p.prepare(*args)
        self.assertTrue(all(x.position>4 for x in batch.offers))
        self.assertEqual(batch.opportunities,41)
        for key in ["gate_closed","base_study_closed","sole_ordinary_owner","receipts_balanced",
                    "reservation_matches","unchanged_limits","provider_bounds_held","priority_capacity_held","clock_safe"]:
            with self.assertRaises(p.Halt):
                p.prepare(*args[:2],replace(args[2],**{key:False}),*args[3:])
        for overrides in (dict(kill=True),dict(routing="changed"),dict(pricing="changed"),dict(profile="other")):
            with self.assertRaises(p.Halt):
                p.prepare(*args[:2],replace(args[2],**overrides),*args[3:])
        for rate in (100,0,1,75):
            with self.assertRaises(p.Halt):
                replace(args[0],percent=rate).calendar()
        self.assertFalse(p.prepare(*args[:2],replace(args[2],approved_copies=frozenset()),*args[3:]).offers)

    def test_late_change_and_cancellation(self):
        args=inputs()
        call=proposal(args)
        t,b,proof,pos,lane,rev,*rest=call
        for replacement in (replace(proof,kill=True),replace(proof,protected_works=frozenset([b.offers[0].promoted]))):
            with self.assertRaises(p.Halt):
                p.transpose(t,b,replacement,*call[3:])
        self.assertEqual(p.transpose(t,b,proof,pos,lane[1:],rev,*rest),lane[1:])
        rev[(lane[0].track,lane[0].canonical_id)]=("changed",)
        with self.assertRaises(p.Halt):
            p.transpose(*call)
        for settled,incident,mature in ((False,False,True),(True,True,True),(True,False,False)):
            paused=p.close(t,args[1],b,b.offers,settled=settled,incident=incident,mature_safety=mature)
            self.assertTrue(paused.stopped)
            with self.assertRaises(p.Halt):
                p.prepare(t,paused,*args[2:])

    def test_seal(self):
        args=inputs()
        trial,batch,*rest=proposal(args)
        altered=replace(batch,offers=(replace(batch.offers[0],position=1),))
        with self.assertRaises(p.Halt):
            p.transpose(trial,altered,*rest)
        with self.assertRaises(p.Halt):
            p.close(trial,args[1],altered,(),settled=True,incident=False,mature_safety=True)

    def test_measurement(self):
        t=inputs()[0]
        days=[]
        for i in range(t.days):
            b=p.prepare(*inputs(day=i))
            outcome=results.Outcome(b.baseline[i],"id",True,True,False,True,(True,None),"a")
            days.append(results.Day(b,(),(outcome,),100000000,10000000,(200000000,50000000),
                                     (1,1),(3,2),1,1,True,True))
        report=results.analyze(t,days)
        a=report["by_arm"]["A"]
        self.assertEqual(a["counts"]["assigned"],7)
        self.assertAlmostEqual(a["families"][0]["cost_usd_per_useful"],.11)
        self.assertIsNone(a["families"][1]["cost_usd_per_useful"])
        with self.assertRaises(p.Halt):
            results.analyze(t,days[:-1])
        offered=next(d for d in days if d.batch.treatment)
        o=offered.batch.offers[0]
        d=date.fromisoformat(o.owner[0])
        logged=replace(offered,realized=(o,))
        self.assertEqual(results.displacement([logged],{},{},d+timedelta(days=9))[0]["served"],[False,None])

    def test_journal_crash_and_stop(self):
        from experiments.ps5_canary_v1.journal import Journal
        import tempfile
        for fail in (True,False):
            with tempfile.TemporaryDirectory() as root:
                trial,state,*_=inputs(day=0)
                log=Journal(root,trial,initialize=True)
                for i in range(14):
                    args=inputs(day=i)
                    batch=p.prepare(*args)
                    log.pin(batch)
                    if batch.treatment:
                        offer=batch.offers[0]
                        log.intend(batch,offer)
                        restarted=Journal(root,trial)
                        with self.assertRaises(p.Halt):
                            restarted.intend(batch,offer)
                        actual=results.Outcome(offer.promoted,offer.new_binding,True,not fail,fail,
                                               not fail,(None,None),None)
                        def apply():
                            restarted.settle(batch,offer,actual,receipt_ok=True,deadline_safe=True,
                                             route_ok=True,position=offer.position)
                        if fail:
                            with self.assertRaises(p.Halt):
                                apply()
                            with self.assertRaises(p.Halt):
                                log.intend(batch,batch.offers[1])
                        else:
                            apply()
                            new=log.finish(batch,state,balanced=True,incident=False,safe=True)
                            self.assertEqual(new.changes,1)
                        break
                    state=log.finish(batch,state,balanced=True,incident=False,safe=True)

    def test_controller_and_rollback(self):
        from experiments.ps5_canary_v1.journal import Journal
        import tempfile
        for response in ("stop","lost","changed","accepted"):
            with tempfile.TemporaryDirectory() as root:
                args=inputs(day=0)
                for seed in range(32):
                    t=replace(args[0],seed=seed)
                    if t.calendar()[0]:
                        break
                state=replace(args[1],commitment=t.commitment())
                call=proposal((t,state,*args[2:]))
                batch,lane=call[1],call[4]
                journal=Journal(root,t,initialize=True)
                journal.pin(batch)
                def ack(seal,offer):
                    self.assertEqual(seal,batch.seal)
                    if response=="stop":
                        journal.halt()
                    if response=="changed":
                        call[5][lane[0].track,lane[0].canonical_id]=("late-revision",)
                    return response!="lost"
                if response!="accepted":
                    with self.assertRaises(p.Halt):
                        p.guarded_offer(*call,journal=journal,acknowledge=ack)
                    with self.assertRaises(p.Halt):
                        journal.intend(batch,batch.offers[1])
                else:
                    changed=p.guarded_offer(*call,journal=journal,acknowledge=ack)
                    self.assertNotEqual(changed,lane)
                    consumed={p.ref(changed[0])}
                    restored=p.rollback(lane,changed[1:],consumed,reconciled=True,ordinary_safe=True)
                    self.assertEqual(restored,tuple(c for c in lane if p.ref(c) not in consumed))
                    with self.assertRaises(p.Halt):
                        p.rollback(lane,changed[1:],consumed,reconciled=False,ordinary_safe=True)
                    with self.assertRaises(p.Halt):
                        p.rollback(lane,changed,consumed,reconciled=True,ordinary_safe=True)
