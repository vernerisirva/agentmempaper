"""Score the historical library by interest, with what the day's reading list leaves of its share.

The owner approved this second rollout stage on 23 December 2026. It adds no money: every
request comes out of the reading list's own share of the day (``interest_budget.share``),
after that day's list is finished. A score is written once to ``interest_scores_v1`` and
never replaced. That table is also the progress: the next run asks for whatever has no score
yet. No assessment, receipt, queue or library row is changed, and nothing found here reaches
a public page.
"""
import argparse
from contextlib import closing
from functools import partial
from hashlib import sha256
import json
import os
from pathlib import Path
import sqlite3
import time
from datetime import timedelta

from paper_scout import interest, interest_budget
from paper_scout.batch_population import identities
from paper_scout.interest_run import (BATCH, SCORE_DAYS, SMALL_BATCH, Client, announce, chunks, connect, first_scores,
                                      now, prepare, reserved, send)
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.runtime_snapshot import STATE_PATHS

#: The library's own topic decisions, best first. Papers its filter rejected are a separate decision.
GROUPS = ("relevant", "maybe")
#: The archived computer vision library, which comes last in STATE_PATHS, is not part of this.
LIBRARIES = STATE_PATHS[:3]
#: A paper that this many answers left out is asked about alone, so it cannot spoil its
#: neighbours' answer, and after TRIES it is not asked about again.
ALONE, TRIES = 2, 4
#: Left for a second reading list when arXiv did not return every recent day in the morning.
SECOND_LIST = interest_budget.USD // 2
#: No request starts after this many minutes, and none lasts longer than ANSWER seconds.
#: Together they end well before the workflow's own limit.
MINUTES, ANSWER = 25, 540
EXPECTED = {"todays_list_comes_first", "too_late_today", "history_is_complete", "interest_share_unavailable"}
REPORTS = """CREATE TABLE IF NOT EXISTS interest_history_v1(
    owner TEXT PRIMARY KEY NOT NULL, day TEXT NOT NULL, report TEXT NOT NULL)"""


def _aliases(paper):
    return identities(paper["paper"], title=paper["title"], arxiv_id=paper["arxiv"], url=paper["url"])


def _library(root):
    for path in LIBRARIES:
        if not (root / path).is_file():
            continue
        with closing(sqlite3.connect((root / path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            if db.execute("PRAGMA table_info(papers)").fetchone():
                for key, aid, title, abstract, url, published, group in db.execute(
                        """SELECT canonical_key,arxiv_id,title,abstract,url,published_date,relevance_decision
                           FROM papers WHERE relevance_decision IN (?,?)""", GROUPS):
                    yield dict(paper="arxiv:" + aid if aid else key, arxiv=aid, title=(title or "").strip(),
                               abstract=(abstract or "").strip(), url=url, published=published, group=group)


def library(root, today):
    """Every historical paper once, in scoring order, with what happened to it so far.

    ``state`` is scored, waiting, no_abstract, unanswered or reserved. A paper of the current
    reading list is left out, because the daily run scores it."""
    prepare(root / STATE_PATHS[0])
    window, hidden = str(today - timedelta(days=SCORE_DAYS)), reserved(root)
    with connect(root / STATE_PATHS[0]) as db:
        scored = {r[0] for r in db.execute("SELECT paper FROM interest_scores_v1 WHERE version=? AND step='score'",
                                           (interest.VERSION,))}
        feed = [dict(r) for r in db.execute("SELECT * FROM interest_papers_v1")]
        tries = dict(db.execute("""SELECT e.value,COUNT(*) FROM interest_calls_v1 c, json_each(c.papers) e
            WHERE c.step='score' AND c.reference LIKE ? AND (c.status='complete' OR c.status LIKE 'finish_%')
            GROUP BY 1""", (interest.VERSION + "-%",)).fetchall())
    current = {a for p in feed if p["first_seen"] >= window for a in _aliases(p)}
    rows = [p | dict(group=GROUPS[0]) for p in feed if p["first_seen"] < window] + list(_library(root))
    # One paper can have several records. A scored one stands for all of them, then one with an abstract.
    # Newest month first. Inside a month the order is arbitrary, so each request holds a mixture of papers.
    rows.sort(key=lambda p: sha256(p["paper"].encode()).hexdigest())
    rows.sort(key=lambda p: (p["published"] or "")[:7], reverse=True)
    rows.sort(key=lambda p: (p["paper"] not in scored, not p["abstract"], GROUPS.index(p["group"])))
    seen, result = set(), []
    for paper in rows:
        aliases = set(_aliases(paper))
        if aliases & current or aliases & seen:
            continue
        seen |= aliases
        paper["state"] = ("scored" if paper["paper"] in scored else "reserved" if hidden(paper) else
                          "no_abstract" if not paper["abstract"] else
                          "unanswered" if tries.get(paper["paper"], 0) >= TRIES else "waiting")
        paper["tries"] = tries.get(paper["paper"], 0)
        result.append(paper)
    return result


def waiting(papers):
    return [p for p in papers if p["state"] == "waiting"]


def progress(papers):
    counts = {}
    for paper in papers:
        group = counts.setdefault(paper["group"], {})
        group[paper["state"]] = group.get(paper["state"], 0) + 1
    return counts


def left_by_the_list(root, today):
    """New papers come first. What the history must leave today, or nothing if it has to wait.

    The day's own run must have made a list and scored its papers. It can end normally and
    still leave many unscored, because it keeps money for the explanations."""
    with connect(root / STATE_PATHS[0]) as db:
        last = db.execute("SELECT report FROM interest_reports_v1 WHERE day=? ORDER BY rowid DESC LIMIT 1",
                          (str(today),)).fetchone()
    last = json.loads(last["report"]) if last else {}
    if last.get("stopped") or not last.get("listed") or last.get("unscored", 0) >= SMALL_BATCH:
        return None
    return 0 if last["listings"]["complete"] else SECOND_LIST


def open_run(root, reasons):
    moment, path = now(), root / STATE_PATHS[0]
    today = moment.date()
    prepare(path)
    leave = left_by_the_list(root, today)
    if (moment + interest_budget.LIFETIME + interest_budget.GRACE).date() != today:
        reasons.append("too_late_today")   # If such a run died, its hold would count tomorrow as well.
    elif leave is None:
        reasons.append("todays_list_comes_first")
    elif not waiting(library(root, today)):
        reasons.append("history_is_complete")
    else:
        try:
            return interest_budget.open_run(path, reasons=reasons, leave=leave)
        except CostCeilingExceeded as exc:
            reasons.append(str(exc))
    return None


def score(root, owner, *, transport=partial(send, timeout=ANSWER), pause=20, minutes=MINUTES):
    """Spend one hold on the next papers. Each answer is saved before the next request."""
    path, today, started = root / STATE_PATHS[0], now().date(), time.monotonic()
    papers = waiting(library(root, today))
    todo, stuck = [p for p in papers if p["tries"] < ALONE], [p for p in papers if p["tries"] >= ALONE]
    client = Client(path, owner, transport, pause, tier=interest_budget.FLEX, until=started + 60 * minutes)
    # One request first. If the cheaper tier is refused, only that one is charged for nothing.
    done = first_scores(client, todo[:BATCH], today)
    done |= first_scores(client, todo[BATCH:], today)
    done |= client.grouped("score", chunks(stuck, 1), today=today)
    with connect(path) as db:
        calls = [dict(r) for r in db.execute("""SELECT i.status,i.seconds,json_extract(i.usage,'$.service_tier') tier,
            COALESCE(c.debit,c.maximum) debit FROM interest_calls_v1 i JOIN operational_provider_calls c USING(reference)
            WHERE i.owner=?""", (owner,))]
    times = sorted(c["seconds"] or 0 for c in calls)
    return dict(version=interest.VERSION, day=str(today), scored=len(done), stopped=client.stopped,
                seconds=round(time.monotonic() - started), usd=round(sum(c["debit"] for c in calls) / 1e9, 6),
                requests=len(calls), half_price=sum(c["tier"] == interest_budget.FLEX for c in calls),
                failed=sum(c["status"] != "complete" for c in calls),
                answer_seconds=[times[len(times) // 2], times[-1]] if times else [],
                progress=progress(library(root, today)))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("open", "score", "progress"))
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args(argv)
    if args.step == "open":
        reasons = []
        announce(open_run(args.root, reasons), reasons, EXPECTED)
    elif args.step == "score":
        owner = os.environ["PAPER_SCOUT_INTEREST_RUN"]
        report = score(args.root, owner)
        with connect(args.root / STATE_PATHS[0]) as db, db:
            db.execute(REPORTS)
            db.execute("INSERT OR REPLACE INTO interest_history_v1 VALUES(?,?,?)", (owner, report["day"], json.dumps(report)))
        print(json.dumps(report))   # Counts only. Titles stay private.
    else:
        print(json.dumps(progress(library(args.root, now().date()))))


if __name__ == "__main__":
    main()
