"""Opt-in ordinary workflow order. Never used by discovery, publication or manual runs."""
from contextlib import closing
from datetime import date
import json
import os
from pathlib import Path
import sqlite3

from paper_scout import private_shadow, queue_comparison as q, trial_hold

POLICY = Path(__file__).parent.parent / "config/queue_policy.json"
APPROVALS = ("owner_approved","blind_test_passed","trial_closed","shadow_review_passed")
SCHEMA = """CREATE TABLE IF NOT EXISTS rotation_claims_v1(
    owner TEXT PRIMARY KEY, day TEXT NOT NULL, plan TEXT NOT NULL, settled_cursor INTEGER)"""


def setting(day):
    try:
        cfg = json.loads(POLICY.read_bytes())
        threshold = cfg["threshold"]
        if (day > trial_hold.DAYS[1] and cfg["policy"] == "rotation"
                and all(cfg[k] is True for k in APPROVALS) and type(threshold) is int
                and 0 <= threshold <= 100):
            return threshold
    except (OSError, KeyError, TypeError, ValueError):
        pass
    return None


def cursor(db):
    if db.execute("PRAGMA table_info(rotation_claims_v1)").fetchone():
        return db.execute("SELECT COALESCE(MAX(settled_cursor),0) FROM rotation_claims_v1").fetchone()[0]
    return 0


def bind_sources(pool,root):
    """Distinguish revision observations even when the displayed URL did not change."""
    from paper_scout.config import load_config
    versions = {}
    for track in {c.track for _,c,_ in pool}:
        path = root/load_config(track_id=track).sqlite_path
        with closing(sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)) as db:
            if db.execute("PRAGMA table_info(arxiv_versions)").fetchone():
                for key,rev,updated in db.execute("""SELECT canonical_key, MAX(revision), MAX(updated)
                                                    FROM arxiv_versions GROUP BY canonical_key"""):
                    versions[track,key] = (rev,updated)
    return [(seen,c,(rev,versions.get((c.track,c.canonical_id)),q.token(c.title),c.retry.reason,
                     c.retry.last_attempt_at)) for seen,c,rev in pool]


def freeze(path, at, pool, limit):
    """No claim yet. The workflow runner stores this only in its private temporary plan."""
    day = at.date()
    threshold = setting(day)
    if threshold is None or not private_shadow.normal() or not limit:
        return None
    with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
        db.execute("BEGIN")
        ids = private_shadow.owner(db,day)
        if not ids:
            return None
        pool = private_shadow.safe_pool(pool,Path(path).resolve().parent.parent)
        pool = bind_sources(pool,Path(path).resolve().parent.parent)
        known = q.scores(db,day,{k for _,c,_ in pool for k in q.names(c)})
        offset = cursor(db)
    items = q.frame(pool,known)
    ordinary = [w for w in items if not w.second and not w.c.fresh_core]
    if sum(w.score is not None for w in ordinary)*2 < len(ordinary):
        return None
    picks = list(q.rotate(items,"J",q.token(ids),threshold=threshold,offset=offset,
                          limit=limit,turns=min(1800,3*limit)))
    if not picks:
        return None
    from paper_scout import owner_requests
    cmd = owner_requests.prepare(path,day)
    priority = None
    if cmd:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            remaining = owner_requests.remaining(db,day,limit//2)
        picks,priority = owner_requests.promote(picks,cmd,remaining,offset,items)
    turns = [[q.binding(c,rev),n] for _,c,rev,n,_ in picks]
    aliases = sorted({a for _,c,_,_,_ in picks for a in c.identities})
    return dict(ids=list(ids),threshold=threshold,start=offset,turns=turns,
                aliases=aliases,version=1,priority=priority)


def claim(db,owner,day,plan,candidates):
    """Called under the existing financial writer lock. Any change rolls both claims back."""
    ids = db.execute("SELECT day,run_id,attempt FROM normal_daily_runs WHERE day=? AND completed_at IS NULL",
                     (str(day),)).fetchone()
    expected = [str(day),os.getenv("GITHUB_RUN_ID"),os.getenv("GITHUB_RUN_ATTEMPT")]
    if (os.getenv("NORMAL_DAILY")!="true" or os.getenv("PAPER_SCOUT_WORKLOAD")!="science"
            or os.getenv("PAPER_SCOUT_ASSESSMENT_IDS","automatic")!="automatic"
            or not ids or list(ids)!=expected or plan["ids"]!=expected
            or plan["version"]!=1 or setting(day) is None or setting(day)!=plan["threshold"]
            or plan["start"]!=cursor(db) or not plan["turns"] or len(plan["turns"])>1800
            or sorted(candidates)!=plan["aliases"]):
        raise ValueError("invalid private nomination")
    seen=set()
    n=plan["start"]
    for key,after in plan["turns"]:
        if key in seen or len(key)!=64 or type(after) is not int or after not in (n,n+1):
            raise ValueError("invalid private turn")
        n=after
        seen.add(key)
    if plan.get("priority"):
        from paper_scout import owner_requests
        owner_requests.claim(db,plan["priority"],owner,day,plan["turns"])
    plan = {k:v for k,v in plan.items() if k != "aliases"}
    db.execute(SCHEMA)
    db.execute("INSERT INTO rotation_claims_v1 VALUES(?,?,?,NULL)",
               (owner,str(day),json.dumps(plan,separators=(",",":"))))


def load(path,owner):
    if not owner or not owner.startswith("rotation-"):
        return None
    if not Path(path).exists():
        raise ValueError("missing private reservation")
    with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
        if not db.execute("PRAGMA table_info(rotation_claims_v1)").fetchone():
            raise ValueError("missing private plan")
        row=db.execute("""SELECT r.plan FROM rotation_claims_v1 r JOIN operational_daily_budget b
                          ON b.owner=r.owner AND b.day=r.day WHERE r.owner=? AND r.settled_cursor IS NULL""",
                       (owner,)).fetchone()
        plan = json.loads(row[0]) if row else None
        if not plan or not plan["turns"]:
            raise ValueError("missing private turns")
        return plan


def restore(plan,pool,day):
    """Revalidate the exact owners after the automatic gates, before any walk truncation."""
    if (plan["version"]!=1 or plan["ids"]!=[str(day),os.getenv("GITHUB_RUN_ID"),os.getenv("GITHUB_RUN_ATTEMPT")]
            or os.getenv("NORMAL_DAILY")!="true" or os.getenv("PAPER_SCOUT_WORKLOAD")!="science"
            or os.getenv("PAPER_SCOUT_ASSESSMENT_IDS")!="automatic"
            or setting(day) is None or setting(day)!=plan["threshold"]):
        return [],{}
    if plan.get("priority"):
        from paper_scout import owner_requests
        if not owner_requests.enabled():
            return [],{}
    available = {q.binding(c,rev):c for _,c,rev in pool if q.strong(c)}
    ordered, steps, used = [],{},set()
    previous=plan["start"]
    for key,n in plan["turns"]:
        delta, previous = n-previous,n
        c=available.get(key)
        if c is None or not set(q.strong(c)).isdisjoint(used):
            continue
        ordered.append(c)
        used.update(q.strong(c))
        steps[(c.track,c.canonical_id)]=delta
    return ordered,steps


def settle(db,owner,progress,request_status="not_reached"):
    if progress is None:
        return
    row=db.execute("SELECT plan FROM rotation_claims_v1 WHERE owner=? AND settled_cursor IS NULL",
                   (owner,)).fetchone()
    if not row:
        raise ValueError("missing private nomination")
    plan=json.loads(row[0])
    if not plan["start"] <= progress <= plan["turns"][-1][1]:
        raise ValueError("invalid private cursor")
    if plan.get("priority"):
        from paper_scout import owner_requests
        owner_requests.finish(db,owner,request_status)
    db.execute("UPDATE rotation_claims_v1 SET settled_cursor=? WHERE owner=?",(progress,owner))
