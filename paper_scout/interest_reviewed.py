"""Up to three papers a day that already have a full-text review, beside the day's new ones.

Nothing is reviewed here. Only results that the public Radar shows already are used, so a paper
that is reserved for an experiment has none. Choosing sends no request. The explanation of a card
is written and checked like every other one, from what the day's list left of its share and never
for more than SHARE.

This is a step of its own in the workflow, after the list of new papers and its report are stored.
Whatever goes wrong here, even a killed process, the list is published and the library's scoring starts.
"""
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from paper_scout import authors, interest
from paper_scout.deduplication import normalize_text
from paper_scout.interest_budget import RAISED_DAYS, USD
from paper_scout.interest_run import SAME_STORY, WORKERS, Client, _votes, connect, explain, finished, metrics, reserved, send, value
from paper_scout.runtime_snapshot import STATE_PATHS

COUNT = 3
#: Reading relevance that a paper needs. A shorter section is better than a weak one.
FLOOR = 80
#: One of the two that a disputed paper needs as well: novelty or reusable ideas among the best fifth.
INTEREST = 80
#: Points by which a disputed paper may trail the one whose place it takes. Scores are no more exact than this.
CLOSE = 3
#: Explanations of one day, at most. Three cost about $0.09, and twice that once Google's price doubles.
SHARE = USD // 4
#: Marks this section's requests, so that every run of a day counts against the same SHARE.
STEP = "reviewed_"
#: No request starts after this many seconds. After a list that took longer than LATE none is sent at all.
#: Both keep the job far from its own limit, which would end the list's publication with it.
TIME, LATE = 180, 25 * 60
#: Similar enough to be called related, and how many are named.
RELATED, NAMED = .6, 3
HELD = Path(__file__).parents[1] / "config/interest_held.json"
RADAR = "docs/data/radar.json"

NAMES = dict(passed="Passed", disputed="Disputed", failed="Did not pass", unclear="No clear result",
             awaiting="Awaiting assessment")
#: What each of the two readers did: passed it, was not convinced, has read it without a public verdict, has not read it.
YES, NO, OPEN, NONE = "yes", "no", "open", "none"


def assessment(row):
    """The Radar's scientific status, what it rests on, and what each reader did.

    ``awaiting`` means that evidence is missing. ``failed`` and ``disputed`` are findings. They must never merge."""
    status, review = row.get("status"), row.get("review") or {}
    state, note, readers = "awaiting", "not read in full yet", (NONE, NONE)
    if review.get("origin") not in (None, "production"):
        note = "only a preliminary note exists, the scientific review has not started"
    elif status == "screened":
        agreed = review.get("second") and review.get("agreement") == "agree"
        state, readers = "passed", (YES, YES) if agreed else (YES,)
        note = "both AI readers agreed" if agreed else "an older review whose notes are not public"
    elif status == "inconclusive" and review.get("agreement") == "disagree":
        state, note, readers = "disputed", "the two AI readers disagreed", (YES, NO)
    elif status == "inconclusive" and review.get("agreement") == "agree":
        state, note, readers = "failed", "neither AI reader was convinced", (NO, NO)
    elif status == "inconclusive" and review:
        state, note, readers = "failed", "the first AI reader was not convinced, and no second one has read it", (NO, NONE)
    elif status == "inconclusive":
        state, note, readers = "unclear", "an older review whose reasons are not public", (OPEN,)
    elif status == "insufficient":
        state, note, readers = "failed", "the evidence was judged insufficient", (NO,)
    elif status == "queued" and review:
        note, readers = "one AI reader has read it, the second has not", (OPEN, NONE)
    elif status in WAITING:
        note = WAITING[status]
    return dict(state=state, name=NAMES[state], note=note, readers=list(readers))


WAITING = dict(revised="an earlier version was reviewed, the current one has not been read",
               unavailable="the last attempt could not be completed", held="on hold for a technical reason",
               historical="an old review is no longer used", details="no current full-text review")


def _exact_detail(root,row):
    """Preserve direct OpenAlex reviews without a PDF link. Never rely on a title."""
    detail = row.get("detail") or ""
    review = row.get("review") or {}
    if (not re.fullmatch(r"(?:(?:deep-research|engram|computer-vision)/)?papers/[\w.-]+\.html", detail)
            or review.get("origin")!="production" or not review.get("reviewed_at")):
        return None
    try:
        public = json.loads((root/"docs"/detail).with_suffix(".json").read_bytes())
        key, quality = public["canonical_id"],public["scholarly_quality"]
        if (re.fullmatch(r"openalex:W[0-9]+",key) and key in public["feed_identities"]
                and public["detail_page"]=="papers/"+Path(detail).name
                and not public.get("assessment_earlier_revision") and not quality.get("suppressed")
                and quality.get("full_text_assessed") is True and not quality.get("manual_override")
                and quality.get("full_text_url") and quality.get("source_content_hash")
                and quality.get("assessed_at")==review["reviewed_at"]
                and quality.get("status")=={"screened":"pass","inconclusive":"uncertain",
                                             "insufficient":"insufficient"}[row["status"]]):
            return key
    except (OSError,ValueError,TypeError,KeyError,AttributeError):
        return None


def radar(root):
    """Only an unambiguous exact public identifier can convey a full review."""
    ids = {}
    path = root / RADAR
    for row in json.loads(path.read_text())["papers"] if path.is_file() else ():
        url = row.get("manuscript") or ""
        aid = re.fullmatch(r"https://arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})(?:v[1-9][0-9]*)?(?:\.pdf)?",url)
        doi = re.fullmatch(r"https://doi\.org/(10\.[0-9]{1,9}/[^\s?#]+)",url)
        key = "arxiv:"+aid[1] if aid else "doi:"+doi[1].lower() if doi else _exact_detail(root,row) if not url else None
        if not key:
            continue
        if key in ids and ids[key] != row:
            ids[key] = {}
        else:
            ids[key] = row
    return lambda paper: ids.get(paper["paper"], {})


def held():
    """Papers that wait outside this section for now. The file holds short prefixes and names nobody."""
    prefixes = set(json.loads(HELD.read_text())["prefixes"]) if HELD.is_file() else set()
    return lambda paper: sha256(paper["paper"].encode()).hexdigest()[:3] in prefixes


def library(root, db):
    """Every paper with an abstract that a card could show, the reading list's own record first."""
    from paper_scout.interest_history import DECIDED, _paper, _records
    seen = set()
    own = (dict(r) for r in db.execute("SELECT paper,arxiv,title,abstract,url,published FROM interest_papers_v1"))
    for paper in [*own, *(_paper(row, row["arxiv_id"], None) for _, row in
                          _records(root, "relevance_decision IN (?,?)", lambda _: DECIDED))]:
        if paper["abstract"] and paper["paper"] not in seen:
            seen.add(paper["paper"])
            yield paper


def featured(db, today, find):
    """The last earlier list that showed a paper, the row it had there and the state it had then, under each of its names."""
    result = {}
    for day, created, feed in db.execute(
            "SELECT day,created,feed FROM interest_feeds_v1 WHERE day<? ORDER BY day", (str(today),)):
        for paper in shown(json.loads(feed)):
            row = find(paper)
            result |= dict.fromkeys(_names(paper, row), dict(day=day, row=paper, state=then(paper, row, created)))
    return result


def shown(feed):
    return feed["papers"] + feed.get("reviewed", [])


def _key(paper, row):
    """One name for all records of a paper: its page on this site."""
    return row.get("detail") or paper["paper"]


def _names(paper, row):
    """Keep the paper key and the verified public page across title changes."""
    return {_key(paper, row), paper["paper"]}


def _closed(papers, find, *tests):
    """What the tests block, under every name, so that a second record of the same paper is blocked as well."""
    blocked = lambda paper: any(test(paper) for test in tests)
    names = {name for p in papers if blocked(p) for name in _names(p, find(p))}
    # A title may conservatively withhold a duplicate, never grant it a verdict.
    titles = {normalize_text(p["title"]) for p in papers if blocked(p)}
    return lambda paper: (blocked(paper) or normalize_text(paper["title"]) in titles
                          or not names.isdisjoint(_names(paper, find(paper))))


def then(paper, row, created):
    """The state a card showed. Lists from before 29 December 2026 did not store it, but reviews are dated."""
    if paper.get("assessment"):
        return paper["assessment"]
    return "awaiting" if ((row.get("review") or {}).get("reviewed_at") or "") > created else assessment(row)["state"]


def pool(papers, scores, votes, before, today, find, blocked, reference):
    """Reviewed papers that are relevant enough and that no earlier list showed in the state they have now."""
    listed, result = {name for p in today for name in _names(p, find(p))}, {}
    for paper in papers:
        row, item = find(paper), scores.get(paper["paper"])
        state = assessment(row)["state"]
        key, names = _key(paper, row), _names(paper, row)
        if (state not in ("passed", "disputed") or not (row.get("review") or {}).get("second") or not item
                or interest.outside(item) or names & listed or key in result):
            continue
        last = max((before[n] for n in names & before.keys()), key=lambda x: x["day"], default=None)
        if last and last["state"] == state or blocked(paper):
            continue
        paper = paper | dict(item=item, votes=votes.get(paper["paper"], 0), steps={}, place="reviewed", state=state,
                             ranks={k: interest.standing(reference[k], v) for k, v in interest.scales(item).items()})
        # A paper that comes back keeps the numbers its card had, which include the comparison of that day.
        paper.update(score=value(paper), returned=None)
        if last:
            paper.update(score=last["row"]["score"], ranks=last["row"]["ranks"], returned=dict(day=last["day"], state=last["state"]))
        if paper["score"] >= FLOOR and (state == "passed" or max(paper["ranks"][k] for k in ("novelty", "inspiration")) >= INTEREST):
            result[key] = paper
    return list(result.values())


def choose(papers, taken=(), similar=None):
    """Best first, each on its own topic. At most one is disputed, and at most one was in a list before.

    Few disputed papers are the very best fit of a day, so one of them gets the last place when it fits almost as well."""
    def best(chosen, pool):
        for paper in pool:
            if any(p["item"]["topic"] == paper["item"]["topic"] or p["state"] == paper["state"] == "disputed"
                   or p["returned"] and paper["returned"] for p in chosen):
                continue
            if similar and any(p["paper"] != paper["paper"] and similar(paper, p) >= SAME_STORY for p in [*taken, *chosen]):
                continue
            return paper
    ranked, chosen = sorted(papers, key=lambda p: (-p["score"], p["paper"])), []
    while len(chosen) < COUNT and (paper := best(chosen, ranked)):
        if len(chosen) == COUNT - 1:
            disputed = best(chosen, [p for p in ranked if p["state"] == "disputed"])
            if disputed and disputed["score"] >= paper["score"] - CLOSE:
                paper = disputed
        chosen.append(paper)
    return chosen


class Vectors:
    """Titles and abstracts in the local encoder's space. It is free. Without it no paper is called related."""

    def __init__(self, papers, encode=None):
        self.place, self.papers, self.matrix = {p["paper"]: i for i, p in enumerate(papers)}, papers, None
        try:
            if encode is None:
                from paper_scout.research import load_encoder
                encode = load_encoder().encode
            self.matrix = encode([p["title"][:600] + ". " + p["abstract"][:3500] for p in papers])
        except Exception as exc:
            print(f"::warning::Related papers were not looked for ({type(exc).__name__}).", file=sys.stderr)

    def similar(self, a, b):
        if self.matrix is None or not {a["paper"], b["paper"]} <= self.place.keys():
            return float(normalize_text(a["title"]) == normalize_text(b["title"]))
        return float(self.matrix[self.place[a["paper"]]] @ self.matrix[self.place[b["paper"]]])

    def related(self, paper, find, hidden):
        """The nearest other papers, each once. A near-copy is the same story and not a related one."""
        if self.matrix is None or paper["paper"] not in self.place:
            return []
        near, seen, found = self.matrix @ self.matrix[self.place[paper["paper"]]], {_key(paper, find(paper))}, []
        for i in sorted((i for i, x in enumerate(near) if RELATED <= x < SAME_STORY), key=lambda i: -near[i]):
            other = self.papers[i]
            key = _key(other, find(other))   # one paper can have several records
            if len(found) < NAMED and key not in seen and not hidden(other):
                seen.add(key)
                found.append(dict(paper=other["paper"], title=other["title"]))
        return found


def _text(db, paper):
    """A stored explanation in the form a card may show, and whether one was ever made."""
    row = db.execute("SELECT verified,text FROM interest_texts_v1 WHERE paper=? AND version=?",
                     (paper["paper"], interest.VERSION)).fetchone()
    text = json.loads(row["text"]) if row and row["verified"] else None
    return (None if interest.withdrawal(text) else interest.shown(text, paper["abstract"])), row is not None


def _row(paper, text):
    return dict(paper=paper["paper"], title=paper["title"], url=paper["url"], published=paper["published"], place="reviewed",
                topic=paper["item"]["topic"], second=paper["item"]["second"], terms_only=paper["item"]["terms_only"],
                score=round(paper["score"], 1), ranks={k: round(v) for k, v in paper["ranks"].items()}, votes=paper["votes"],
                text=text, abstract=authors.opening(paper["abstract"]), assessment=paper["state"], returned=paper["returned"])


def _for_the_list(root, today):
    """What stays free while the day's own list may need a second run."""
    from paper_scout.interest_history import SECOND_LIST, left_by_the_list
    return 0 if left_by_the_list(root, today) == 0 and finished(root, today) else SECOND_LIST


class _Client(Client):
    def call(self, step, *args, **kwargs):
        return super().call(STEP + step.removeprefix(STEP), *args, **kwargs)   # a repeat arrives with the full name

    def spent(self, today):
        with connect(self.path) as db:
            return db.execute("""SELECT COALESCE(SUM(COALESCE(c.debit,c.maximum)),0) FROM interest_calls_v1 i
                                 JOIN operational_provider_calls c USING(reference) WHERE i.day=? AND i.step GLOB ?""",
                              (str(today), STEP + "*")).fetchone()[0]


def add(root, owner, today, *, stopped=None, transport=send, encode=None, reference=None, pause=20):
    """Choose, explain and store the section in the day's list. Returns counts only.

    A second run of the day keeps the papers that the first one chose. ``stopped`` says why nothing may be asked."""
    path, reference = root / STATE_PATHS[0], reference or interest.load_reference()
    find, hidden = radar(root), reserved(root)
    with connect(path) as db:
        stored = db.execute("SELECT feed FROM interest_feeds_v1 WHERE day=?", (str(today),)).fetchone()
        if not stored:
            return dict(chosen=0, explained=0)
        feed, before = json.loads(stored["feed"]), featured(db, today, find)
        everyone = {p["paper"]: p for p in library(root, db) if find(p)}
        blocked = _closed(everyone.values(), find, hidden, held())
        scores = {r["paper"]: json.loads(r["result"]) for r in db.execute(
            "SELECT paper,result FROM interest_scores_v1 WHERE version=? AND step='score'", (interest.VERSION,))}
        found = pool(everyone.values(), scores, _votes(db), before, feed["papers"], find, blocked, reference)
        vectors = Vectors([*everyone.values()], encode)
        rows = [r for r in feed.get("reviewed", []) if r["paper"] in everyone and not blocked(everyone[r["paper"]])]
        rows = rows or [_row(p, None) for p in choose(found, [*feed["papers"], *(x["row"] for x in before.values())], vectors.similar)]
        new = []
        for row in rows:
            row["text"], asked = _text(db, everyone[row["paper"]])
            new += [] if asked else [row]
    secret = _closed(everyone.values(), find, hidden)
    for row in [*feed["papers"], *rows]:
        row["related"] = vectors.related(row, find, secret)
    for row in feed["papers"]:
        row["assessment"] = assessment(find(row))["state"]

    lock = threading.Lock()

    def store():
        with lock, connect(path) as db, db:
            db.execute("UPDATE interest_feeds_v1 SET feed=? WHERE day=?", (json.dumps(feed | dict(reviewed=rows)), str(today)))
    store()   # If the run ends early, the choice and every finished text are kept.
    client = _Client(path, owner, transport, pause, until=time.monotonic() + TIME)
    client.stopped = stopped
    # Never zero: an empty share must not count as a failed provider.
    keep = max(1, client.ledger.remaining() - max(0, SHARE - client.spent(today)), _for_the_list(root, today))

    def write(row):
        paper = everyone[row["paper"]]
        try:
            row["text"] = interest.shown(explain(client, paper, today, keep=keep), paper["abstract"])
            store()
        except Exception as exc:   # The authors' own abstract is shown instead.
            print(f"::warning::One explanation was not used ({type(exc).__name__}).", file=sys.stderr)
    with ThreadPoolExecutor(WORKERS) as workers:
        list(workers.map(write, new))
    return dict(eligible=len(found), chosen=len(rows), disputed=sum(r["assessment"] == "disputed" for r in rows),
                returned=sum(bool(r["returned"]) for r in rows), explained=sum(bool(r["text"]) for r in rows),
                stopped=client.stopped)


def run(root, owner, today):
    """Add the section and what it cost to the report of the run. What the list wrote there stays as it is."""
    path = root / STATE_PATHS[0]
    with connect(path) as db:
        report = json.loads(db.execute("SELECT report FROM interest_reports_v1 WHERE owner=?", (owner,)).fetchone()["report"])
    reason = report["stopped"] or ("time_is_up" if report["seconds"] > LATE else None)
    if not reason and today > RAISED_DAYS[1] and not finished(root, today):
        # Keep the section, cached checks and authors' abstracts. Spend nothing
        # on older explanations while fresh scores or checks are still missing.
        reason = "todays_list_comes_first"
    result = add(root, owner, today, stopped=reason)
    paid = metrics(path, owner, {}, None)
    result["usd"] = round(sum(x["usd"] for step, x in paid["steps"].items() if step.startswith(STEP)), 6)
    report |= dict(steps=paid["steps"], usd=paid["usd"], reviewed=result)
    with connect(path) as db, db:
        db.execute("UPDATE interest_reports_v1 SET report=? WHERE owner=?", (json.dumps(report), owner))
    return result
