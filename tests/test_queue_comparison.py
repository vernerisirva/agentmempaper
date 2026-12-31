from contextlib import closing
from datetime import date, datetime, timedelta, UTC
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import private_shadow as ps, queue_comparison as q, daily_budget, daily_run, interest
from paper_scout.operational_run import OperationalCandidate
from paper_scout.operational_eligibility import RetryState

TODAY = date(2026,12,30)
NOW = datetime(2026,12,30,tzinfo=UTC)
NORMAL = dict(NORMAL_DAILY="true", PAPER_SCOUT_WORKLOAD="science", PAPER_SCOUT_ASSESSMENT_IDS="automatic",
              GITHUB_RUN_ID="111", GITHUB_RUN_ATTEMPT="1")


def row(i,track="x",second=False,core=False,age=1,queue="recent"):
    key = f"work{i}"
    retry=RetryState(key,False,0,None,None,True,"adjudication_deferred" if second else "never_assessed")
    c=OperationalCandidate(key,track,i,"Never record this title",retry,queue=queue,
                           identities=("canonical:"+key, "title:same"),fresh_core=core,core_wait_seconds=i)
    return TODAY-timedelta(days=age),c,("v1",)


def setup(db):
    db.execute(daily_run.SCHEMA)
    db.execute("INSERT INTO normal_daily_runs VALUES(?,?,?,?,?,?,?)",(str(TODAY),"111","1","clock","start",None,0))
    db.execute("CREATE TABLE operational_daily_budget(day,attempts,owner)")
    db.execute("CREATE TABLE interest_scores_v1(paper,result,day,version,step)")


class Comparison(unittest.TestCase):
    def test_retained_exploration_does_not_change_nomination_order(self):
        rows = [row(i) for i in range(120)]
        points = {f"work{i}": (97, "topic", 1) for i in range(120)}
        for known, expected in ((points, 2), ({}, 0)):
            flags = {}
            args = rows, [r[1] for r in rows], known, TODAY
            original = q.compare(*args)
            self.assertEqual(original, q.compare(*args, flags=flags))
            self.assertEqual(sum(f[4] for f in flags["B"][:40]), expected)
            self.assertEqual(sum(f[4] for f in flags["A"] + flags["D"]), 0)
            self.assertGreater(sum(f[4] for f in flags["J"]), 0)
            if expected:
                self.assertEqual([i for i,f in enumerate(flags["B"][:40]) if f[4]], [15,35])
        flags = {}
        q.compare(rows, [], points, TODAY, flags=flags, limit=15)
        self.assertEqual(sum(f[4] for f in flags["B"]), 0)


    def test_deadlines_pending_overflow_and_rotation(self):
        rows=[row(1,second=True),row(2,core=True),row(2,"y",core=True)]
        items=q.frame(rows,{})
        turns=list(q.rotate(items,"J","seed",limit=1))
        self.assertEqual([(t[1].track,t[4]) for t in turns],[("x","second"),("y","deadline")])
        self.assertEqual(turns[-1][3],0)
        rows=[row(i,age=i) for i in range(120)]
        points={f"work{i}":(98,"topic",1) for i in range(100)}
        items=q.frame(rows,points)
        picks=list(q.rotate(items,"J","seed",turns=40))
        self.assertEqual(picks,list(q.rotate(items,"J","seed",turns=40)))
        self.assertEqual(len({t[0].ref for t in picks}),40)
        lanes=[t[4] for t in picks]
        self.assertEqual([lanes.count(k) for k in ("explore","oldest","senior","unknown")],[2,1,4,1])
        self.assertEqual(picks[-1][3],40)
        self.assertEqual(next(q.rotate(items,"J","x",offset=15))[4],"oldest")
        with self.assertRaises(ValueError):
            list(q.rotate(items,"J","s",threshold=True))

    def test_turn_proxy_and_sensitivity(self):
        rows=[row(i,queue="backlog" if i<2 else "recent") for i in range(8)]
        selected=[c for _,c,_ in rows]
        self.assertEqual([c.rank for c in q.production(selected,0)],[0,2,3,4,1,5,6,7])
        self.assertEqual(next(q.production(selected,3)).rank,2)
        result=q.compare(rows,selected,{c.canonical_id:(84,"topic",1) for c in selected},TODAY)
        self.assertEqual(set(result["refs"]),set("ABDJ"))
        self.assertEqual(result["eligible"]["high"],[8,0,0,0])
        self.assertNotIn("work0",json.dumps(result))
        self.assertEqual(q.compare(rows,selected,{},TODAY)["stats"]["40"]["D"]["unknown"],8)

    def test_malformed_or_future_scores_are_unscored(self):
        with closing(sqlite3.connect(":memory:")) as db:
            setup(db)
            good=dict.fromkeys((*interest.PARTS,"relevance","novelty","impact","credibility"),50)
            good.update(idea="synthetic idea for fixture",topic=interest.TOPICS[0],terms_only=False)
            for i, v in enumerate([99,True,-1,50.0,101,50]):
                db.execute("INSERT INTO interest_scores_v1 VALUES(?,?,?,?,?)",
                           (str(i),json.dumps(dict(good,novelty=v)),str(TODAY+timedelta(days=int(i==5))),interest.VERSION,"score"))
            self.assertEqual(set(q.scores(db,TODAY,set("012345"))),{"0"})

    def test_plan_cannot_change_when_observation_fails(self):
        with patch.dict(os.environ,NORMAL,clear=True), \
             patch("paper_scout.operational_run.select_operational_candidates",return_value=([row(1)[1]],{})), \
             patch.object(ps,"observe",side_effect=RuntimeError("private")) as observe, \
             patch("sys.stderr") as err:
            self.assertEqual(daily_budget.plan_workflow_batch()["aliases"],["canonical:work1","title:same"])
            observe.assert_called_once()
            self.assertNotIn("private",str(err.mock_calls))

    def test_private_idempotent_normal_plan_only(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,NORMAL,clear=True), \
             patch.object(ps,"safe_pool",side_effect=lambda p,_:p):
            path=Path(tmp)/"test.db"
            with closing(sqlite3.connect(path)) as db,db:
                setup(db)
            for changes in (dict(NORMAL_DAILY="false"),dict(GITHUB_RUN_ID="9"),
                            dict(PAPER_SCOUT_DAILY_RESERVATION="1"),dict(PAPER_SCOUT_WORKLOAD="experiment")):
                with patch.dict(os.environ,changes):
                    ps.observe(path,NOW,[row(1)],[],300)
            with closing(sqlite3.connect(path)) as db:
                self.assertFalse(db.execute("PRAGMA table_info(queue_shadow_v1)").fetchone())
            ps.observe(path,NOW,[row(1)],[],300)
            ps.observe(path,NOW,[row(2)],[],300)
            with closing(sqlite3.connect(path)) as db:
                [(raw,)]=db.execute("SELECT report FROM queue_shadow_v1").fetchall()
                self.assertNotIn("Never record",raw)
                self.assertNotIn("work1",raw)
                self.assertEqual(db.execute("SELECT count(*) FROM operational_daily_budget").fetchone()[0],0)

    def test_compare_tracks_actual_copy_and_original_fallback(self):
        rows=[row(1,queue="backlog"),row(1,"y"),row(2,second=True)]
        r=q.compare(rows,[rows[1][1]],{"work2":(97,"topic",1)},TODAY)
        self.assertTrue(r["original_fallback"])
        self.assertEqual(r["stats"]["30"]["A"]["historical"],0)
        self.assertFalse(q.compare(rows[2:],[],{},TODAY)["original_fallback"])

    def test_collection_leaves_real_selection_publication_and_summaries_identical(self):
        from test_automatic_assessment import AutomaticSelection, paper
        from types import SimpleNamespace
        batch = {t:[paper(t+str(n),"2026-10-15 01:00:00") for n in range(24)] for t in "ab"}
        batch["b"].append(batch["a"][0])
        with patch("paper_scout.operational_run.SemanticScreen") as screen, \
             patch("paper_scout.operational_run._paper_to_candidate",side_effect=lambda p:p):
            screen.return_value.classify.return_value = SimpleNamespace(decision="relevant",score=94,tags=["Agentic AI"])
            pool,before,after = [],{},{}
            select = AutomaticSelection().select
            a = select(batch,screen_automatic=True,walk_limit=4,publication=before)
            b = select(batch,screen_automatic=True,walk_limit=4,publication=after,comparison_pool=pool)
            self.assertEqual((a,before),(b,after))
            self.assertEqual((len(pool),len(q.frame(pool,{}))), (49,48))
