"""Score the historical library by interest, with what the day's reading list leaves of its share.

The owner approved this second rollout stage on 23 December 2026. It adds no money: every
request comes out of the reading list's own share of the day (``interest_budget.share``),
after that day's list is finished. A score is written once to ``interest_scores_v1`` and
never replaced. That table is also the progress: the next run asks for whatever has no score
yet. No assessment, receipt, queue or library row is changed, and nothing is published here.

A third population comes last. Keyword discovery stored tens of thousands of papers as
irrelevant by word patterns alone. ``recover`` shows the topic classifier every one that has
an abstract, locally and for free, and lists those it admits in ``interest_recovered_v1``.
They are scored after the library's own papers. Their library rows keep the old decision, so
they reach neither the public library nor the paid review queue. Only the reading list takes
from this table, and only papers found in the last two days. It uses a score that exists already.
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

from paper_scout import history_measurement, interest, interest_budget
from paper_scout.batch_population import _row_identities, identities
from paper_scout.interest_run import (BATCH, SCORE_DAYS, SMALL_BATCH, Client, announce, chunks, connect, first_scores,
                                      finished, now, prepare, reserved, send)
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.runtime_snapshot import STATE_PATHS
from paper_scout.trending import attended_keys, attention_gated

#: The library's own topic decisions, best first, then what its word filter hid and the classifier
#: admits. In a blind sample of December 2026, 27 of 40 hidden arXiv papers fitted the topics and 25 of 40
#: relevant ones of the library. Of 25 hidden records from other sources 16 fitted, and 8 had little substance.
DECIDED = ("relevant", "maybe")
GROUPS = DECIDED + ("recovered", "recovered_other")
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


RECOVERED = """CREATE TABLE IF NOT EXISTS interest_recovered_v1(
    paper TEXT PRIMARY KEY NOT NULL, library TEXT NOT NULL, record TEXT NOT NULL, topics TEXT NOT NULL,
    score INTEGER NOT NULL, hidden_because TEXT NOT NULL, classifier TEXT NOT NULL, day TEXT NOT NULL)"""


def _aliases(paper):
    return paper.get("aliases") or identities(paper["paper"], title=paper["title"], arxiv_id=paper["arxiv"], url=paper["url"])


def _records(root, wanted, values):
    """Rows of the three libraries, each with the name of its library."""
    for path in LIBRARIES:
        if not (root / path).is_file():
            continue
        with closing(sqlite3.connect((root / path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            if db.execute("PRAGMA table_info(papers)").fetchone():
                for row in db.execute(f"SELECT * FROM papers WHERE {wanted}", values(str(path))):
                    yield str(path), row


def _arxiv(row):
    """The paper's arXiv number, also when only its address or DOI carries it."""
    return row["arxiv_id"] or next((a.removeprefix("arxiv:") for a in _row_identities(row) if a.startswith("arxiv:")), None)


def recover(root, today, *, screen=None):
    """List the papers that the word filter hid and the current classifier admits. Nothing is paid or sent.

    A paper that the library already holds under another record is not listed. Listed papers stay
    listed, so the population can be followed, and a paper hidden tomorrow is added tomorrow."""
    path = root / STATE_PATHS[0]
    prepare(path)
    with connect(path) as db, db:
        db.execute(RECOVERED)
        listed = {r[0] for r in db.execute("SELECT paper FROM interest_recovered_v1")}
        attended = attended_keys(db)   # a likely paper with public attention is admitted, as in the monitor
    known = {a for _, row in _records(root, "relevance_decision IN (?,?)", lambda _: DECIDED) for a in _row_identities(row)}
    # One paper can have several hidden records. The one with an arXiv number and the longer abstract stands for all.
    rows = [(library, row, _arxiv(row)) for library, row in _records(
        root, "relevance_decision='irrelevant' AND TRIM(COALESCE(abstract,''))<>''", lambda _: ())]
    rows.sort(key=lambda r: (not r[2], -len(r[1]["abstract"]), r[1]["canonical_key"]))
    if screen is None:
        from paper_scout.research import SemanticScreen
        screen = SemanticScreen()
    matches = screen.classify_all([(row["title"] or "", row["abstract"]) for _, row, _ in rows])
    seen, added, counts = set(known), [], dict(examined=len(rows), admitted=0, maybe=0, held=0, repeated=0)
    for (library, row, aid), match in zip(rows, matches):
        if library == str(LIBRARIES[0]) and row["canonical_key"] in attended:
            match = attention_gated(match)
        counts["maybe"] += match.decision == "maybe"
        if match.decision != "relevant":
            continue
        counts["admitted"] += 1
        aliases = set(_row_identities(row))
        if aliases & known:
            counts["held"] += 1
        elif aliases & seen:
            counts["repeated"] += 1
        else:
            seen |= aliases
            paper = "arxiv:" + aid if aid else row["canonical_key"]
            if paper not in listed:
                added.append((paper, library, row["canonical_key"], json.dumps(match.tags), match.score,
                              row["relevance_reason"] or "", screen.name, str(today)))
    with connect(path) as db, db:
        db.executemany("INSERT OR IGNORE INTO interest_recovered_v1 VALUES(?,?,?,?,?,?,?,?)", added)
        counts.update(added=len(added), listed=db.execute("SELECT COUNT(*) FROM interest_recovered_v1").fetchone()[0])
    return counts


def _library(root):
    for _, row in _records(root, "relevance_decision IN (?,?)", lambda _: DECIDED):
        yield _paper(row, row["arxiv_id"], row["relevance_decision"])
    with connect(root / STATE_PATHS[0]) as db:
        if not db.execute("PRAGMA table_info(interest_recovered_v1)").fetchone():
            return
        listed = db.execute("SELECT library,json_group_array(record) FROM interest_recovered_v1 GROUP BY 1").fetchall()
    listed = {library: records for library, records in listed}
    # A paper that the library admits later is one of its own from then on.
    for _, row in _records(root, "relevance_decision='irrelevant' AND canonical_key IN (SELECT value FROM json_each(?))",
                           lambda library: (listed.get(library, "[]"),)):
        aid = _arxiv(row)
        yield _paper(row, aid, GROUPS[2] if aid else GROUPS[3])


def _paper(row, aid, group):
    return dict(paper="arxiv:" + aid if aid else row["canonical_key"], arxiv=aid, title=(row["title"] or "").strip(),
                abstract=(row["abstract"] or "").strip(), url=row["url"], published=row["published_date"], group=group,
                aliases=_row_identities(row))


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
    # A record can be known under another key later, when the library admits it or adds its arXiv number.
    paid = scored | {"canonical:" + key for key in scored}
    current = {a for p in feed if p["first_seen"] >= window for a in _aliases(p)}
    rows = [p | dict(group=GROUPS[0]) for p in feed if p["first_seen"] < window] + list(_library(root))
    # One paper can have several records. A scored one stands for all of them, then one with an abstract.
    # Newest month first. Inside a month the order is arbitrary, so each request holds a mixture of papers.
    rows.sort(key=lambda p: sha256(p["paper"].encode()).hexdigest())
    rows.sort(key=lambda p: (p["published"] or "")[:7], reverse=True)
    rows.sort(key=lambda p: (paid.isdisjoint(_aliases(p)), not p["abstract"], GROUPS.index(p["group"])))
    seen, result = set(), []
    for paper in rows:
        aliases = set(_aliases(paper))
        if aliases & current or aliases & seen:
            continue
        seen |= aliases
        paper["state"] = ("scored" if paid & aliases else "reserved" if hidden(paper) else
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
    # Starting with the regular $2.50 share, check the actual queue and the
    # published list's text receipts, not only the previous run's aggregate.
    # A fresh intake can arrive after that report. A checked rejection counts
    # as finished (abstract fallback), an unsent or unchecked draft does not.
    if today > interest_budget.RAISED_DAYS[1] and not finished(root, today):
        return None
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


def score(root, owner, *, transport=partial(send, timeout=ANSWER), pause=20, minutes=MINUTES, meter=None):
    """Spend one hold on the next papers. Each answer is saved before the next request."""
    path, today, started = root / STATE_PATHS[0], now().date(), time.monotonic()
    papers = waiting(library(root, today))
    client = Client(path, owner, transport, pause, tier=interest_budget.FLEX, until=started + 60 * minutes)
    client.history_meter = meter
    done = {}
    for own in (True, False):   # every paper of the library before the first recovered one
        client.score_lane = "historical" if own else "recovered"
        part = [p for p in papers if (p["group"] in DECIDED) == own]
        todo, stuck = [p for p in part if p["tries"] < ALONE], [p for p in part if p["tries"] >= ALONE]
        # One request first. If the cheaper tier is refused, only that one is charged for nothing.
        first = 0 if done else BATCH
        done |= first_scores(client, todo[:first], today)
        done |= first_scores(client, todo[first:], today)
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
    parser.add_argument("step", choices=("recover", "open", "score", "progress"))
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args(argv)
    if args.step == "recover":
        try:
            print(json.dumps(recover(args.root, now().date())))   # Counts only. Titles stay private.
        except Exception as exc:  # A failed download of the classifier must not hold up the scoring.
            print(f"::warning::Hidden papers were not looked for today ({type(exc).__name__}).")
    elif args.step == "open":
        reasons = []
        announce(open_run(args.root, reasons), reasons, EXPECTED)
    elif args.step == "score":
        owner = os.environ["PAPER_SCOUT_INTEREST_RUN"]
        try:
            meter = history_measurement.Meter()
        except Exception:
            meter = None
        report = score(args.root, owner, meter=meter)
        private = json.dumps(report)
        if meter is not None:
            try:
                counters = meter.private()
                if history_measurement.valid(counters, report["requests"]):
                    private = json.dumps(dict(report, retry_v1=counters))
            except Exception:
                pass
        with connect(args.root / STATE_PATHS[0]) as db, db:
            db.execute(REPORTS)
            db.execute("INSERT OR REPLACE INTO interest_history_v1 VALUES(?,?,?)", (owner, report["day"], private))
        print(json.dumps(report))   # Counts only. Titles stay private.
    else:
        print(json.dumps(progress(library(args.root, now().date()))))


if __name__ == "__main__":
    main()
