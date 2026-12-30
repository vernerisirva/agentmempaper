"""Private signed mailbox. No HTTP, plaintext commands in logs, provider or dispatch."""
import argparse
import base64
from contextlib import closing
from datetime import date, timedelta
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile

from paper_scout import queue_comparison as q

SWITCH=Path(__file__).parent.parent/"config/owner_requests.json"
NAMESPACE="paper-scout-owner-priority-v1"
AUDIENCE="vernerisirva/agentmempaper:main"
PUBLIC_KEY=r"ssh-ed25519 [A-Za-z0-9+/]{68}={0,2}"
COMMANDS="""CREATE TABLE IF NOT EXISTS owner_mailbox_v1(
    sequence INTEGER PRIMARY KEY, ref TEXT NOT NULL, binding TEXT NOT NULL, operation TEXT NOT NULL,
    expires TEXT NOT NULL, status TEXT NOT NULL, envelope TEXT NOT NULL)"""
TURNS="""CREATE TABLE IF NOT EXISTS owner_priority_v1(
    day TEXT PRIMARY KEY, ref TEXT UNIQUE, sequence INTEGER UNIQUE, owner TEXT UNIQUE, binding TEXT NOT NULL)"""


def enabled():
    try:
        return json.loads(SWITCH.read_bytes())["enabled"] is True
    except (OSError,ValueError,TypeError):
        return False


def wire(event):
    return json.dumps(event,separators=(",",":"),sort_keys=True,allow_nan=False).encode("ascii")


def validate(event,day):
    if (type(event) is not dict or set(event)!={"sequence","operation","ref","binding","day","audience"}
            or event["audience"]!=AUDIENCE or type(event["sequence"]) is not int
            or not 1<=event["sequence"]<2**53 or event["operation"] not in ("request","cancel")
            or any(not re.fullmatch("[a-f0-9]{64}",event[k]) for k in ("ref","binding"))
            or event["day"]!=date.fromisoformat(event["day"]).isoformat()
            or not 0 <= (day-date.fromisoformat(event["day"])).days < 7):
        raise ValueError("invalid or stale owner message")


def event(day,sequence,ref,binding,operation):
    result=dict(day=str(day),sequence=sequence,ref=ref,binding=binding,operation=operation,audience=AUDIENCE)
    validate(result,day)
    return result


def sign(message,key):
    """Run on the owner's machine only. The key stays with OpenSSH."""
    proof=subprocess.run(["ssh-keygen","-Y","sign","-f",str(Path(key).resolve()),"-n",NAMESPACE],
                         input=wire(message),capture_output=True,timeout=60,check=True)
    return base64.b64encode(wire([message,proof.stdout.decode("ascii")])).decode("ascii")


def verify(envelope,signer,day):
    if not re.fullmatch(PUBLIC_KEY,signer) or not 1<=len(envelope)<=4096:
        raise ValueError("invalid owner envelope")
    raw=base64.b64decode(envelope,validate=True)
    message,signature=json.loads(raw)
    if not isinstance(signature,str) or raw!=wire([message,signature]):
        raise ValueError("invalid signed envelope")
    validate(message,day)
    with tempfile.TemporaryDirectory() as tmp:
        allowed=Path(tmp)/"allowed"
        sig=Path(tmp)/"sig"
        allowed.write_text("owner "+signer+"\n",encoding="ascii")
        sig.write_text(signature,encoding="ascii")
        verified=subprocess.run(["ssh-keygen","-Y","verify","-f",str(allowed),"-I","owner",
                                 "-n",NAMESPACE,"-s",str(sig)],input=wire(message),capture_output=True,timeout=5)
        if verified.returncode:
            raise ValueError("owner verification failed")
    return message


def incoming(day):
    if not enabled():
        return None
    envelope=os.getenv("PAPER_SCOUT_OWNER_COMMAND","")
    return verify(envelope,os.getenv("PAPER_SCOUT_OWNER_SIGNER",""),day)


def accept(db,cmd,day):
    """One outstanding request. Replays neither resubmit nor undo cancellation."""
    validate(cmd,day)
    db.execute(COMMANDS)
    db.execute(TURNS)
    db.execute("CREATE TABLE IF NOT EXISTS owner_sequence_v1(id INTEGER PRIMARY KEY, high INTEGER, fingerprint TEXT)")
    prior=db.execute("SELECT high,fingerprint FROM owner_sequence_v1 WHERE id=1").fetchone()
    if prior and (cmd["sequence"]<prior[0] or (cmd["sequence"]==prior[0] and q.token(cmd)!=prior[1])):
        return False
    db.execute("INSERT OR REPLACE INTO owner_sequence_v1 VALUES(1,?,?)",(cmd["sequence"],q.token(cmd)))
    latest=db.execute("SELECT sequence,ref,binding,status,envelope FROM owner_mailbox_v1 ORDER BY sequence DESC LIMIT 1").fetchone()
    seq,ref,binding=cmd["sequence"],cmd["ref"],cmd["binding"]
    if latest and latest[0]>=seq:
        return latest[0]==seq and latest[4]==q.token(cmd) and latest[3]=="pending"
    if cmd["operation"]=="cancel":
        state="cancelled"
        if latest and latest[3]=="pending" and tuple(latest[1:3])!=(ref,binding):
            return False
        db.execute("UPDATE owner_mailbox_v1 SET status='cancelled' WHERE ref=? AND binding=? AND status='pending'",(ref,binding))
        if db.execute("SELECT 1 FROM owner_priority_v1 WHERE ref=?",(ref,)).fetchone():
            state="already_claimed"
    else:
        if latest and latest[3]=="pending":
            db.execute("UPDATE owner_mailbox_v1 SET status='superseded' WHERE sequence=?",(latest[0],))
        used=db.execute("SELECT 1 FROM owner_priority_v1 WHERE ref=?",(ref,)).fetchone()
        state="already_claimed" if used else "pending"
    db.execute("INSERT INTO owner_mailbox_v1 VALUES(?,?,?,?,?,?,?)",
               (seq,ref,binding,cmd["operation"],str(date.fromisoformat(cmd["day"])+timedelta(days=6)),state,q.token(cmd)))
    return state=="pending"


def promote(picks,cmd,capacity,offset,items=()):
    """A single conditional position inside a bounded list. Never insert an extra candidate."""
    if not cmd or cmd["operation"]!="request":
        return picks,None
    start=next((i for i,t in enumerate(picks) if t[4] not in ("second","deadline")),len(picks))
    if start>=min(capacity,45) or capacity<40:
        return picks,None
    if all(t[0].ref!=cmd["ref"] for t in picks):
        # A low-scoring paper outside the capped walk can replace an ordinary
        # tail position on its own track, never a protected nomination.
        extra=next(((w,c,rev) for w in items for c,rev,_ in w.copies
                    if w.ref==cmd["ref"] and q.binding(c,rev)==cmd["binding"]
                    and not w.second and not c.fresh_core and not c.retry.attempts
                    and c.retry.reason=="never_assessed"),None)
        if not extra:
            return picks,None
        tail=next((i for i in range(len(picks)-1,start,-1) if picks[i][1].track==extra[1].track),None)
        if tail is None:
            return picks,None
        picks=picks.copy()
        picks[tail]=(*extra,offset,"owner")
    for i,(work,c,rev,_,_) in enumerate(picks):
        if (work.ref!=cmd["ref"] or q.binding(c,rev)!=cmd["binding"] or c.retry.attempts
                or c.retry.reason!="never_assessed" or i<=start):
            continue
        moved=picks.copy()
        moved.insert(start,moved.pop(i))
        # Keep the protected prefix and all relative non-request turns. A priority
        # position takes no discretionary rotation tick.
        n=offset
        result=[]
        for w,copy,revision,_,lane in moved:
            if w.ref==work.ref:
                lane="owner"
            if lane not in ("second","deadline","owner"):
                n+=1
            result.append((w,copy,revision,n,lane))
        return result,cmd
    return picks,None


def prepare(path,day):
    try:
        cmd=incoming(day)
        if cmd:
            with closing(sqlite3.connect(path,timeout=.5)) as db,db:
                db.execute("BEGIN IMMEDIATE")
                if accept(db,cmd,day) and not db.execute("SELECT 1 FROM owner_priority_v1 WHERE day=?",(str(day),)).fetchone():
                    return cmd
    except (OSError,ValueError,TypeError,KeyError,sqlite3.Error,subprocess.SubprocessError):
        return None


def remaining(db,day,maximum):
    from paper_scout.daily_budget import benchmark_attempts,MAX_PAPERS_PER_DAY
    row=None
    if db.execute("PRAGMA table_info(operational_daily_budget)").fetchone():
        row=db.execute("SELECT attempts FROM operational_daily_budget WHERE day=?",(str(day),)).fetchone()
    if row and type(row[0]) is not int:
        return 0
    return max(0,min(maximum,MAX_PAPERS_PER_DAY-(row[0] if row else 0)-benchmark_attempts(db,day)))


def claim(db,cmd,owner,day,turns):
    if (remaining(db,day,300)<40 or cmd!=incoming(day) or cmd["binding"] not in {k for k,_ in turns} or not accept(db,cmd,day)):
        raise ValueError("private request changed")
    db.execute("INSERT INTO owner_priority_v1 VALUES(?,?,?,?,?)",
               (str(day),cmd["ref"],cmd["sequence"],owner,cmd["binding"]))
    db.execute("UPDATE owner_mailbox_v1 SET status='claimed' WHERE sequence=?",(cmd["sequence"],))


def result(assessment):
    from paper_scout.operational_eligibility import is_completed_scientific_assessment
    if not assessment:
        return "preflight_unavailable"
    if is_completed_scientific_assessment(assessment):
        return "completed"
    outcome=assessment.execution.get("outcome")
    return {"manuscript_unavailable":"access_failed","text_coverage_failure":"coverage_failed",
            "adjudication_deferred":"awaiting_second","integrity_failure":"identity_check"}.get(outcome,"incomplete")


def finish(db,owner,status):
    if not db.execute("PRAGMA table_info(owner_priority_v1)").fetchone():
        return
    db.execute("""UPDATE owner_mailbox_v1 SET status=? WHERE sequence=(
                 SELECT sequence FROM owner_priority_v1 WHERE owner=?) AND status='claimed'""",(status,owner))


def resolve(root,paper):
    """Local read-only replica of the ordinary pool. No model, reservation or discovery."""
    from paper_scout import interest_queue,private_shadow
    from paper_scout.config import ACTIVE_TRACKS,TRACK_SITES,load_config
    from paper_scout.operational_run import select_operational_candidates
    from dataclasses import replace
    from datetime import UTC,datetime
    now=datetime.now(UTC)
    configs={t:load_config(track_id=t) for t in TRACK_SITES}
    paths={t:root/c.sqlite_path for t,c in configs.items()}
    if not all(p.is_file() for p in paths.values()):
        raise ValueError("private snapshot unavailable")
    pool=[]
    select_operational_candidates({t:replace(configs[t],sqlite_path=paths[t]) for t in ACTIVE_TRACKS},
        str(now.date()),now=now,assessment_sources=paths,screen_automatic=True,comparison_pool=pool)
    pool=interest_queue.bind_sources(private_shadow.safe_pool(pool,root),root)
    matches=[(w.ref,q.binding(c,rev),c) for w in q.frame(pool,{}) for c,rev,_ in w.copies
             if c.canonical_id==paper and c.retry.reason=="never_assessed" and not c.retry.attempts]
    if len(matches)!=1:
        raise ValueError("no single eligible, unattempted copy")
    return matches[0]


def main():
    from datetime import UTC,datetime
    parser=argparse.ArgumentParser(description="Private Paper Scout mailbox. No submission transport.")
    parser.add_argument("action",choices=("inspect","request","cancel","status"))
    parser.add_argument("--root",type=Path,required=True)
    parser.add_argument("--paper")
    parser.add_argument("--sequence",type=int)
    parser.add_argument("--confirm")
    parser.add_argument("--key",type=Path)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    root=args.root.resolve()
    day=datetime.now(UTC).date()
    if args.action in ("status","cancel"):
        with closing(sqlite3.connect((root/"data/paper_scout.sqlite3").as_uri()+"?mode=ro",uri=True)) as db:
            if not db.execute("PRAGMA table_info(owner_mailbox_v1)").fetchone():
                raise SystemExit("No mailbox record in this snapshot.")
            seq,ref,binding,expires,status=db.execute("""SELECT sequence,ref,binding,expires,status
                    FROM owner_mailbox_v1 ORDER BY sequence DESC LIMIT 1""").fetchone()
            high=db.execute("SELECT high FROM owner_sequence_v1 WHERE id=1").fetchone()[0]
        if args.action=="status":
            print("latest",seq,"next",high+1,ref,binding,expires,"expired" if status=="pending" and expires<str(day) else status)
            return
        if status!="pending" or not args.sequence or args.sequence<=high:
            raise SystemExit("Only a pending request can be cancelled with a newer sequence.")
    else:
        ref,binding,c=resolve(root,args.paper)
        if args.action=="inspect":
            print(json.dumps(dict(title=c.title,key=c.canonical_id,track=c.track,ref=ref,confirm=binding)))
            return
    if args.confirm!=binding or not args.key or not args.out:
        raise SystemExit("Confirm the exact current binding, signing key and new output path.")
    encoded=sign(event(day,args.sequence,ref,binding,args.action),args.key)
    with os.fdopen(os.open(args.out,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),"w") as f:
        f.write(encoded)


if __name__=="__main__":
    main()
