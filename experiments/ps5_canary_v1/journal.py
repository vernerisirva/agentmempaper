"""Private ledger for the future adapter. No access to Paper Scout runtime tables.

Use one separately provisioned durable ledger under the single trusted owner lock.
A disposable runner-local database alone is never sufficient for live use.
"""
from contextlib import closing, contextmanager
import json
import os
from pathlib import Path
import sqlite3

from . import policy as p


class Journal:
    def __init__(self, directory, trial, *, initialize=False):
        root=Path(directory).resolve(strict=True)
        p.require(root.stat().st_mode & 0o077 == 0)
        self.trial=trial
        self.key=trial.commitment()
        self.path=root/("ps5-canary-"+self.key+".sqlite3")
        if initialize:
            os.close(os.open(self.path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600))
            with self.transaction() as db:
                db.execute("CREATE TABLE control (id TEXT PRIMARY KEY, stopped INTEGER NOT NULL)")
                db.execute("INSERT INTO control VALUES(?,0)",(self.key,))
                db.execute("""CREATE TABLE journal(
                    day TEXT, slot INTEGER, seal TEXT, owner TEXT, pair TEXT, status TEXT,
                    PRIMARY KEY(day,slot))""")

    @contextmanager
    def transaction(self):
        p.require(self.path.is_file() and not self.path.is_symlink() and self.path.stat().st_mode&0o077==0)
        with closing(sqlite3.connect(self.path.as_uri()+"?mode=rw",uri=True,timeout=0)) as db:
            db.execute("PRAGMA synchronous=FULL")
            with db:
                db.execute("BEGIN IMMEDIATE")
                yield db

    def halt(self):
        with self.transaction() as db:
            p.require(db.execute("UPDATE control SET stopped=1 WHERE id=?",(self.key,)).rowcount==1)

    def pin(self,batch):
        batch.verify(self.trial)
        with self.transaction() as db:
            p.require(db.execute("SELECT stopped FROM control WHERE id=?",(self.key,)).fetchone()==(0,))
            p.require(not db.execute("SELECT 1 FROM journal WHERE status IN ('intent','open')").fetchone())
            index,=db.execute("SELECT count(*) FROM journal WHERE slot=0").fetchone()
            expected=self.trial.start+p.timedelta(days=index)
            p.require(str(expected)==batch.owner[0])
            p.require(not db.execute("SELECT 1 FROM journal WHERE owner=?",(batch.owner[1],)).fetchone())
            db.execute("INSERT INTO journal VALUES(?,0,?,?,NULL,'open')",
                       (batch.owner[0],batch.seal,batch.owner[1]))

    def check_open(self,db,batch):
        batch.verify(self.trial)
        p.require(db.execute("SELECT stopped FROM control WHERE id=?",(self.key,)).fetchone()==(0,))
        p.require(db.execute("SELECT status,seal FROM journal WHERE day=? AND slot=0",
                             (batch.owner[0],)).fetchone()==("open",batch.seal))

    def intend(self,batch,offer):
        with self.transaction() as db:
            self.check_open(db,batch)
            p.require(batch.treatment and offer in batch.offers)
            p.require(not db.execute("SELECT 1 FROM journal WHERE status='intent'").fetchone())
            members=[offer.promoted,offer.displaced]
            for day,slot,raw in db.execute("SELECT day,slot,pair FROM journal WHERE slot>0"):
                p.require(set(members).isdisjoint(json.loads(raw)))
                p.require(day<batch.owner[0] or slot<offer.position)
            db.execute("INSERT INTO journal VALUES(?,?,?,?,?,'intent')",
                       (batch.owner[0],offer.position,batch.seal,batch.owner[1],json.dumps(members)))

    def settle(self,batch,offer,outcome,*,receipt_ok,deadline_safe,route_ok,position):
        with self.transaction() as db:
            self.check_open(db,batch)
            p.require(offer in batch.offers)
            ok=(receipt_ok is True and deadline_safe is True and route_ok is True
                and position==offer.position and outcome.work==offer.promoted
                and outcome.binding==offer.new_binding and outcome.accessible is True
                and outcome.technical is False and outcome.paid is True)
            p.require(db.execute("""UPDATE journal SET status=? WHERE day=? AND slot=?
                      AND seal=? AND status='intent'""",
                      ("settled" if ok else "stopped",batch.owner[0],offer.position,batch.seal)).rowcount==1)
            if not ok:
                db.execute("UPDATE control SET stopped=1")
        p.require(ok)

    def finish(self,batch,state,*,balanced,incident,safe):
        with self.transaction() as db:
            self.check_open(db,batch)
            events=dict(db.execute("SELECT slot,status FROM journal WHERE day=? AND slot>0",(batch.owner[0],)))
            offers=[o for o in batch.offers if o.position in events]
            pending=any(v!="settled" for v in events.values())
            next_state=p.close(self.trial,state,batch,offers,settled=balanced,
                               incident=True if pending else incident,mature_safety=safe)
            if next_state.stopped:
                db.execute("UPDATE control SET stopped=1")
            db.execute("UPDATE journal SET status=? WHERE day=? AND slot=0",
                       ("closed" if not pending and not incident and balanced and safe else "stopped",batch.owner[0]))
            return next_state
