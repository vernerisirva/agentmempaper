"""One interest-feed run: collect new papers, score them, choose and explain the day's list.

Every step writes only its own ``interest_*_v1`` tables in the private root database.
Assessments, receipts, queues and the library are read, never changed. Reserved papers
are recognised by identity alone and are never sent, scored, explained or recommended.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
from http.client import HTTPException
import json
import os
from pathlib import Path
import sqlite3
import sys
import threading
import time
from urllib.error import HTTPError
from urllib.request import Request, build_opener

from paper_scout import authors, daily_run, interest, interest_budget, gemini_observation as observer
from paper_scout.batch_population import identities
from paper_scout.deduplication import normalize_text
from paper_scout.http import _NoRedirect
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.promotion_protocol import reviewer_directed_text
from paper_scout.provider_budget import bound, prices
from paper_scout.quality_llm import _reported_usage
from paper_scout.runtime_snapshot import STATE_PATHS

ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
CORE, NEIGHBOUR, LIBRARY = "arxiv", "neighbour", "library"
NEIGHBOURS = "(cat:cs.CV OR cat:cs.RO OR cat:cs.NE OR cat:cs.SE OR cat:cs.CR OR cat:stat.ML OR cat:q-bio.NC)"
LISTING_DAYS = 5        # arXiv can list a paper up to four days after submission
CATCH_UP_DAYS = 10
NEIGHBOUR_LIMIT = 40
WAIT_DAYS = 14          # how long a paper may wait for an abstract
SCORE_DAYS = 7          # an unscored paper is retried this long
PICK_DAYS = 7           # an unread good paper stays eligible for the list this long
BATCH, SMALL_BATCH = 24, 12
FINALISTS, WILD_POOL = 36, 60
PICKS, RESERVES, SPARE = 5, 5, 2
TOPIC_CAP = 2
SAME_STORY = .80
WORKERS = 4
#: Percent of the hold that scoring leaves for the comparison and the explanations. The second
#: value is for the days when Google's price has doubled. Unscored papers are tried again for a week.
TAIL, DEAR_TAIL = 35, 55
#: This many requests in a row must fail twice before the run gives up on the provider.
STOP_AFTER = 6
RETRY = ("http_429", "http_500", "http_502", "http_503", "http_504", "transport")
REFUSED = ("http_401", "http_403", "http_404")

TABLES = """
CREATE TABLE IF NOT EXISTS interest_papers_v1(paper TEXT PRIMARY KEY NOT NULL, arxiv TEXT, title TEXT NOT NULL,
  abstract TEXT NOT NULL, url TEXT, published TEXT, origin TEXT NOT NULL, first_seen TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS interest_listings_v1(day TEXT NOT NULL, origin TEXT NOT NULL, available INTEGER,
  retrieved INTEGER NOT NULL, complete INTEGER NOT NULL, error TEXT, checked TEXT NOT NULL, PRIMARY KEY(day,origin));
CREATE TABLE IF NOT EXISTS interest_scores_v1(paper TEXT NOT NULL, version TEXT NOT NULL, step TEXT NOT NULL,
  day TEXT NOT NULL, reference TEXT NOT NULL, result TEXT NOT NULL, PRIMARY KEY(paper,version,step));
CREATE TABLE IF NOT EXISTS interest_texts_v1(paper TEXT NOT NULL, version TEXT NOT NULL, day TEXT NOT NULL,
  verified INTEGER NOT NULL, text TEXT, attempts TEXT NOT NULL, PRIMARY KEY(paper,version));
CREATE TABLE IF NOT EXISTS interest_calls_v1(reference TEXT PRIMARY KEY NOT NULL, owner TEXT NOT NULL,
  day TEXT NOT NULL, step TEXT NOT NULL, papers TEXT NOT NULL, status TEXT NOT NULL, seconds REAL,
  usage TEXT, response TEXT);
CREATE TABLE IF NOT EXISTS interest_reports_v1(owner TEXT PRIMARY KEY NOT NULL, day TEXT NOT NULL,
  report TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS interest_feeds_v1(day TEXT PRIMARY KEY NOT NULL, version TEXT NOT NULL,
  created TEXT NOT NULL, feed TEXT NOT NULL);
"""


def now():
    return datetime.now(UTC)


def connect(path):
    db = sqlite3.connect(path, timeout=30)
    db.row_factory = sqlite3.Row
    return closing(db)


def prepare(path):
    with connect(path) as db, db:
        db.executescript(TABLES)


# --- Intake ---------------------------------------------------------------------------

def store(db, papers, origin, today):
    """Keep every listed paper, whatever the topic filter thinks of it."""
    added = 0
    for paper in papers:
        aid = paper.arxiv_id
        key = "arxiv:" + aid if aid else None
        # The feed is for new papers. A long search window must not bring in the backlog.
        if not key or not paper.title.strip() or (paper.published_date or "") < str(today - timedelta(days=WAIT_DAYS)):
            continue
        added += db.execute("INSERT OR IGNORE INTO interest_papers_v1 VALUES(?,?,?,?,?,?,?,?)",
                            (key, aid, paper.title.strip(), paper.abstract.strip(),
                             "https://arxiv.org/abs/" + aid, paper.published_date, origin, str(today))).rowcount
        # A neighbouring sample can also be a core listing. Core papers are always scored.
        if origin == CORE:
            db.execute("UPDATE interest_papers_v1 SET origin=? WHERE paper=? AND origin=?", (CORE, key, NEIGHBOUR))
    return added


def share_listing(path, day, result, today):
    """The research monitor's own arXiv answer, so one request serves both. Its backfill asks for older dates too."""
    prepare(path)
    day = date.fromisoformat(str(day))
    with connect(path) as db:
        asked = db.execute("SELECT 1 FROM interest_listings_v1 WHERE day=? AND origin=?", (str(day), CORE)).fetchone()
    return record_listing(path, day, result, today=today) if asked or (today - day).days < LISTING_DAYS else 0


def record_listing(path, day, result, *, origin=CORE, today=None, papers=None):
    moment = now()
    prepare(path)
    with connect(path) as db, db:
        added = store(db, result.candidates if papers is None else papers, origin, today or moment.date())
        db.execute("INSERT OR REPLACE INTO interest_listings_v1 VALUES(?,?,?,?,?,?,?)",
                   (str(day), origin, result.available, len(result.candidates), int(not result.incomplete),
                    result.page_error, moment.isoformat()))
    return added


def _due(path, today):
    """Recent dates still change. Older ones are finished once one answer was complete."""
    with connect(path) as db:
        seen = {r["day"]: r for r in db.execute("SELECT * FROM interest_listings_v1 WHERE origin=?", (CORE,))}
    for offset in range(CATCH_UP_DAYS):
        day = today - timedelta(days=offset)
        row = seen.get(str(day))
        if offset < LISTING_DAYS:
            fresh = row and row["complete"] and now() - datetime.fromisoformat(row["checked"]) < timedelta(hours=3)
            if not fresh:
                yield day
        elif row and not row["complete"]:
            yield day


def _library(root, today):
    """New library papers from any source, and later abstracts for papers that wait for one."""
    since = str(today - timedelta(days=2))
    with connect(root / STATE_PATHS[0]) as db:   # New papers that the word filter hid (interest_history.recover).
        there = db.execute("PRAGMA table_info(interest_recovered_v1)").fetchone()
        hidden = {r[0]: json.loads(r[1]) for r in db.execute(
            "SELECT library,json_group_object(record,paper) FROM interest_recovered_v1 GROUP BY 1")} if there else {}
    for path in STATE_PATHS[:3]:
        if not (root / path).is_file():
            continue
        with closing(sqlite3.connect((root / path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            if not db.execute("PRAGMA table_info(papers)").fetchone():
                continue
            names = hidden.get(str(path), {})
            for key, aid, *rest in db.execute("""SELECT canonical_key,arxiv_id,title,abstract,url,published_date FROM papers
                WHERE (first_seen_at>=? AND (relevance_decision IN ('relevant','maybe')
                                             OR canonical_key IN (SELECT value FROM json_each(?))))
                   OR canonical_key IN (SELECT value FROM json_each(?))""",
                                              (since, json.dumps(list(names)), json.dumps(_waiting(root)))):
                # The name it has in that list, so the history and the reading list cannot both score it.
                name = names.get(key, "")
                yield key, aid or (name.removeprefix("arxiv:") if name.startswith("arxiv:") else None), *rest


def _waiting(root):
    with connect(root / STATE_PATHS[0]) as db:
        return [r[0] for r in db.execute("SELECT paper FROM interest_papers_v1 WHERE abstract=''")]


def intake(root, *, fetcher=None, today=None):
    from paper_scout.fetchers import ArxivFetcher
    path, today = root / STATE_PATHS[0], today or now().date()
    prepare(path)
    fetcher, failures = fetcher or ArxivFetcher(), 0
    for day in list(_due(path, today)):
        if failures == 2:  # arXiv is refusing. Tomorrow's run asks for the same dates again.
            break
        result = fetcher.submission_day(day, 250, 4)
        record_listing(path, day, result, today=today)
        failures = failures + 1 if result.page_error else 0
    # A Friday paper is announced on Monday evening in New York, so each date is sampled once it is complete.
    day = today - timedelta(days=LISTING_DAYS - 1)
    with connect(path) as db:
        sampled = db.execute("SELECT complete FROM interest_listings_v1 WHERE day=? AND origin=?",
                             (str(day), NEIGHBOUR)).fetchone()
        votes = _votes(db)
    if failures < 2 and not (sampled and sampled[0]):
        result = fetcher.submission_day(day, 250, 4, categories=NEIGHBOURS)
        ranked = sorted(result.candidates, key=lambda p: (-votes.get("arxiv:" + p.arxiv_id, 0),
                                                          sha256(p.arxiv_id.encode()).hexdigest()))
        record_listing(path, day, result, origin=NEIGHBOUR, today=today, papers=ranked[:NEIGHBOUR_LIMIT])
    rows = list(_library(root, today))
    with connect(path) as db, db:
        titles = {" ".join(t.lower().split()) for t, in db.execute(
            "SELECT title FROM interest_papers_v1 WHERE first_seen>=?", (str(today - timedelta(days=30)),))}
        for key, aid, title, abstract, url, published in rows:
            key, abstract, name = "arxiv:" + aid if aid else key, (abstract or "").strip(), " ".join(title.lower().split())
            # The paper's week starts when it can be read.
            if abstract and db.execute("UPDATE interest_papers_v1 SET abstract=?,first_seen=? WHERE paper=? AND abstract=''",
                                       (abstract, str(today), key)).rowcount:
                continue
            # Older discoveries belong to the backlog stage. "2026-12" counts as its month, and no date as unknown.
            published = published or ""
            if name not in titles and published >= str(today - timedelta(days=WAIT_DAYS))[:len(published)]:
                titles.add(name)
                db.execute("INSERT OR IGNORE INTO interest_papers_v1 VALUES(?,?,?,?,?,?,?,?)",
                           (key, aid, title.strip(), abstract, url, published or None, LIBRARY, str(today)))
    return coverage(path, today)


def coverage(path, today):
    """Whether the recent arXiv dates were listed completely, for the run report and the page."""
    since = str(today - timedelta(days=LISTING_DAYS - 1))
    with connect(path) as db:
        days = [dict(r) for r in db.execute("""SELECT day,available,retrieved,complete,error FROM interest_listings_v1
                WHERE origin=? AND day>=? ORDER BY day""", (CORE, since))]
        waiting, = db.execute("SELECT COUNT(*) FROM interest_papers_v1 WHERE abstract='' AND first_seen>=?",
                              (str(today - timedelta(days=WAIT_DAYS)),)).fetchone()
        added = dict(db.execute("SELECT origin,COUNT(*) FROM interest_papers_v1 WHERE first_seen=? GROUP BY 1",
                                (str(today),)).fetchall())
    return dict(days=days, complete=len(days) == LISTING_DAYS and all(d["complete"] for d in days),
                added=added, waiting_for_abstract=waiting)


def _votes(db):
    if not db.execute("PRAGMA table_info(attention_samples)").fetchone():
        return {}
    return dict(db.execute("""SELECT canonical_key,MAX(value) FROM attention_samples
                              WHERE signal='hf_upvotes' GROUP BY 1""").fetchall())


# --- Provider -------------------------------------------------------------------------

def send(wire, timeout=120):
    request = Request(ENDPOINT, wire, {"Authorization": "Bearer " + os.environ["GEMINI_API_KEY"],
                                       "Content-Type": "application/json"})
    with build_opener(_NoRedirect).open(request, timeout=timeout) as response:
        return response.read(1 << 20)


class Client:
    """Dispatches ledgered requests. Each has one reservation, one receipt and one settlement."""

    score_lane = "score"
    history_meter = None

    def _measure(self, action, attempt, reason=None):
        try:
            self.history_meter.record(action, attempt, reason)
        except Exception:
            try:
                self.history_meter.valid = False
            except Exception:
                pass
            self.history_meter = None

    def __init__(self, path, owner, transport=send, pause=20, *, tier=None, until=None):
        self.path, self.owner, self.transport, self.pause = path, owner, transport, pause
        self.tier, self.until = tier, until   # a cheaper tier to try first, and when to stop asking
        self.ledger = interest_budget.InterestLedger(path, owner)
        self.lock, self.stopped, self.failures = threading.Lock(), None, 0

    def call(self, step, body, papers, *, keep=0, attempt=1):
        """Return the model's text, or nothing. A failure never raises and never repeats silently."""
        tier = self.tier
        wire = json.dumps(body | dict(service_tier=tier) if tier else body).encode()
        reference = f"{interest.VERSION}-{self.owner}-{attempt}-{sha256(wire).hexdigest()}"
        with self.lock:
            prior_stop = self.stopped
            if self.until and time.monotonic() >= self.until:
                self.stopped = self.stopped or "time_is_up"
            if self.stopped:
                if self.history_meter is not None and attempt == 2:
                    self._measure("shared" if prior_stop else "direct", attempt, self.stopped)
                return None
            try:
                self.ledger.reserve(reference, json.loads(wire), keep=keep)
            except CostCeilingExceeded as exc:
                # Running out of the scoring share must not end the steps it was kept for.
                if not (keep and str(exc) == "interest_share_exhausted"):
                    self.stopped = str(exc)
                if self.history_meter is not None:
                    self._measure("direct", attempt, self.stopped)
                return None
            except sqlite3.IntegrityError:
                if self.history_meter is not None:
                    self._measure("duplicate", attempt)
                return None  # The same request was already paid for in this run.
            with connect(self.path) as db, db:
                db.execute("INSERT INTO interest_calls_v1 VALUES(?,?,?,?,?,'dispatching',NULL,NULL,NULL)",
                           (reference, self.owner, str(self.ledger.day), step, json.dumps(papers)))
            sample = None
            if observer.ENABLED:
                sample = observer.begin(self.ledger, reference, self.score_lane if step == "score" else step,
                                        tier or "standard", len(papers), keep, until=self.until)
            if self.history_meter is not None:
                self._measure("sent", attempt)
        raw = None
        started, usage, text, wrong, status = time.monotonic(), {}, None, False, "invalid"
        try:
            raw = self.transport(wire)
            data = json.loads(raw)
            if sample is None:
                raw = None
            data = data[0] if isinstance(data, list) and data else data
            usage = _reported_usage(data) | (dict(service_tier=str(data.get("service_tier"))[:20]) if tier else {})
            if data.get("error"):
                status = "provider_error"
            else:
                # Only a named other model is a billing dispute. An answer without a name is rejected and stays charged.
                wrong = data.get("model") not in (None, body["model"])
                choice, = data["choices"]
                text = interest.clean(choice["message"].get("content") or "")
                status = "unnamed_model" if data.get("model") is None else "complete" if choice.get("finish_reason") == "stop" else "finish_" + str(choice.get("finish_reason"))
        except HTTPError as exc:
            status = "http_" + str(exc.code)
        except (OSError, HTTPException):
            status = "transport"
        except (KeyError, ValueError, TypeError, AttributeError):
            status = "invalid"
        with self.lock:
            with connect(self.path) as db, db:
                db.execute("UPDATE interest_calls_v1 SET status=?,seconds=?,usage=?,response=? WHERE reference=?",
                           (status, round(time.monotonic() - started, 2), json.dumps(usage), text, reference))
            try:
                self.ledger.settle(reference, usage, wrong_model=wrong, tier=usage.get("service_tier"))
            except CostCeilingExceeded as exc:
                self.stopped = str(exc)
            finally:
                if sample is not None:
                    observer.finish(sample, self.ledger, reference, raw, status == "complete" and not wrong)
            answered = status == "complete" or status.startswith("finish_")
            again = attempt == 1 and (status in RETRY or bool(tier) and not answered)
            if tier and not answered:
                self.tier = None   # Refusals are charged in full, so the rest of the run pays the normal price.
            if answered:
                self.failures = 0   # The provider answers. A truncated answer is this request's own problem.
            elif not again:
                self.failures += 1
            if self.failures >= STOP_AFTER or status in REFUSED and not again:
                self.stopped = self.stopped or "provider_unavailable"
            if self.history_meter is not None:
                self._measure("finished", attempt, again)
        if status == "complete" and not wrong:
            return reference, text
        if again:
            time.sleep(self.pause)
            return self.call(step, body, papers, keep=keep, attempt=2)
        return None

    def grouped(self, step, groups, *, keep=0, today=None):
        """Score lists of papers in parallel. Each answer is saved at once. Returns {paper: (reference, entry)}."""
        def one(group):
            try:
                answer = self.call(step, interest.payload(step, interest.listing(group)), [p["paper"] for p in group], keep=keep)
                entries = interest.parse_list(step, answer[1], len(group)) if answer else {}
                found = {group[n - 1]["paper"]: (answer[0], item) for n, item in entries.items()}
                if found and today:
                    with self.lock, connect(self.path) as db, db:
                        save(db, step, found, today)
                return found
            except Exception as exc:  # One unusable answer must not cost the others.
                print(f"::warning::One {step} answer was not used ({type(exc).__name__}).", file=sys.stderr)
                return {}
        result = {}
        with ThreadPoolExecutor(WORKERS) as pool:
            if keep and step == "score" and self.ledger.day > interest_budget.RAISED_DAYS[1]:
                # Admit the newest prefix whose *maxima* fit together. Settle each
                # wave before using the released funds. Otherwise a cheaper, later
                # batch can displace an earlier one just because a worker was busy.
                # This is scheduling only. Every call still reserves atomically.
                start = 0
                while start < len(groups) and not self.stopped:
                    left = self.ledger.remaining() - keep
                    wave = []
                    for group in groups[start:start + WORKERS]:
                        body = interest.payload(step, interest.listing(group))
                        maximum, _ = bound(interest_budget.PROVIDER, body, self.ledger.day)
                        if maximum > left:
                            break
                        wave.append(group)
                        left -= maximum
                    if not wave:
                        break  # first_scores can still try a smaller group
                    for part in pool.map(one, wave):
                        result.update(part)
                    start += len(wave)
            else:
                for part in pool.map(one, groups):
                    result.update(part)
        return result


def first_scores(client, papers, today, *, keep=0):
    """Score papers in groups, then the ones left over in smaller groups. Returns what was scored."""
    # An abstract that addresses its reviewer is judged alone, so it cannot influence the other papers.
    alone = [p for p in papers if reviewer_directed_text(p["title"] + ". " + p["abstract"])]
    rest = [p for p in papers if p not in alone]
    done = client.grouped("score", chunks(rest, BATCH) + chunks(alone, 1), keep=keep, today=today)
    todo = [p for p in rest if p["paper"] not in done]
    return done | client.grouped("score", chunks(todo, min(SMALL_BATCH, max(1, len(todo) // 2))), keep=keep, today=today)


# --- Selection ------------------------------------------------------------------------

def reserved(root):
    """Alias test for papers that must never be read here. Judgments are never opened."""
    from paper_scout.preliminary_pilot import exclusion_index
    index, blocked, _ = exclusion_index(root, claims=False)

    def test(paper):
        aliases = identities(paper["paper"], title=paper["title"], arxiv_id=paper["arxiv"], url=paper["url"])
        return any(index.get(a, a) in blocked for a in aliases)
    return test


def pending(db, today):
    rows = db.execute("""SELECT p.* FROM interest_papers_v1 p LEFT JOIN interest_scores_v1 s
        ON s.paper=p.paper AND s.version=? AND s.step='score'
        WHERE s.paper IS NULL AND p.abstract!='' AND p.first_seen>=?
        ORDER BY p.origin=?, p.published DESC, p.paper""",
                      (interest.VERSION, str(today - timedelta(days=SCORE_DAYS)), NEIGHBOUR))
    return [dict(r) for r in rows]


def save(db, step, results, today):
    db.executemany("INSERT OR IGNORE INTO interest_scores_v1 VALUES(?,?,?,?,?,?)",
                   [(p, interest.VERSION, step, str(today), ref, json.dumps(item)) for p, (ref, item) in results.items()])


def chunks(rows, size):
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def spread(rows, size):
    """Groups that each contain the whole range, so side-by-side comparison has contrast."""
    count = max(1, -(-len(rows) // size))
    return [rows[i::count] for i in range(count)]


def candidates(db, today, reference):
    """Scored papers of the last week that no earlier list contained, with their ranks."""
    since = str(today - timedelta(days=PICK_DAYS))
    shown = set()
    for row in db.execute("SELECT day,feed FROM interest_feeds_v1 WHERE day<=?", (str(today),)):
        feed = json.loads(row["feed"])
        # A second run of today makes today's list anew. The reviewed papers below it stay.
        shown |= {p["paper"] for p in (feed["papers"] if row["day"] < str(today) else []) + feed.get("reviewed", [])}
    votes, result = _votes(db), {}
    steps = {}
    for row in db.execute("SELECT paper,step,day,result FROM interest_scores_v1 WHERE version=?", (interest.VERSION,)):
        steps.setdefault(row["paper"], {})[row["step"]] = json.loads(row["result"]) | dict(day=row["day"])
    for row in db.execute("SELECT * FROM interest_papers_v1 WHERE first_seen>=?", (since,)):
        paper, step = dict(row), steps.get(row["paper"], {})
        if row["paper"] in shown or "score" not in step:
            continue
        item = step["score"]
        paper.update(item=item, votes=votes.get(row["paper"], 0), outside=interest.outside(item), steps=step,
                     ranks={k: interest.standing(reference[k], v) for k, v in interest.scales(item).items()})
        result[row["paper"]] = paper
    return result


def value(paper):
    return interest.total(paper["ranks"], paper["votes"], paper["item"]["terms_only"])


def choose(pool, count, *, taken=(), similar=None, cap=TOPIC_CAP):
    """Best first, at most ``cap`` per topic, and no second paper about the same story."""
    chosen, topics = [], Counter()
    for paper in sorted(pool, key=lambda p: (-value(p), p["paper"])):
        if len(chosen) == count:
            break
        if topics[paper["item"]["topic"]] >= cap:
            continue
        if similar and any(similar(paper, other) >= SAME_STORY for other in [*taken, *chosen]):
            continue
        chosen.append(paper)
        topics[paper["item"]["topic"]] += 1
    return chosen


def recent_wildcards(db, today):
    fields, theory = set(), False
    for row in db.execute("SELECT feed FROM interest_feeds_v1 WHERE day<? AND day>=?",
                          (str(today), str(today - timedelta(days=6)))):
        for paper in json.loads(row["feed"])["papers"]:
            if paper["place"] == "wildcard":
                fields.add(paper["wildcard"]["field"])
                theory |= paper["wildcard"]["theory"]
    return fields, theory


def choose_wildcard(pool, fields, theory, count=1):
    ranked = []
    for paper in pool:
        item = paper["steps"].get("wildcard")
        worth = interest.wildcard_value(item) if item else None
        if worth is None or item["field"] in fields or (theory and item["theory"]):
            continue
        ranked.append((-(worth + .2 * paper["ranks"]["novelty"]), paper["paper"], paper))
    return [p for *_, p in sorted(ranked, key=lambda r: r[:2])[:count]]


def similarity(papers):
    """Cosine similarity of title and abstract. The local encoder is free."""
    from paper_scout.research import load_encoder
    try:
        encoder = load_encoder()
    except Exception as exc:  # A failed download must not cost the day its list.
        print(f"::warning::Near-duplicate check compares titles only ({type(exc).__name__}).", file=sys.stderr)
        return lambda a, b: float(normalize_text(a["title"]) == normalize_text(b["title"]))
    vectors = encoder.encode([p["title"][:600] + ". " + p["abstract"][:3500] for p in papers])
    place = {p["paper"]: i for i, p in enumerate(papers)}
    return lambda a, b: float(vectors[place[a["paper"]]] @ vectors[place[b["paper"]]])


# --- Explanations ---------------------------------------------------------------------

def _checked(client, paper, text, keep):
    """The receipt of the check, the words it rejected and its reasons. No answer and an unreadable one give no verdict."""
    for quick in (False, True):
        body, parts = interest.check_request(paper, text, quick=quick)
        answer = client.call("check", body, [paper["paper"]], keep=keep)
        if answer:
            try:
                return answer[0], interest.refused(answer[1], text), interest.verdict_problems(answer[1], parts)
            except (AttributeError, KeyError, ValueError, TypeError):
                pass
    return None


def explain(client, paper, today, *, keep=0):
    """Write, check and repair once. The result is copied from the abstract by code, never written by a model.

    A statement that fails twice is left out. Without a quotation that can stand alone there is no card.
    A rejection is always recorded, even if a later answer never comes. Otherwise the next run
    would ask about the same words again until a check agrees."""
    consequence = paper["steps"].get("wildcard", {}).get("affected", "") if paper.get("place") == "wildcard" else ""
    attempts, problems = [], ()
    judged = lambda: any("check" in a for a in attempts)

    def examine(attempt):
        """Whether a check gave its verdict. What one rejected stays rejected, even if the next one lets it pass."""
        text = attempt["text"]
        verdict = _checked(client, paper, {k: v for k, v in text.items() if k not in attempt["dropped"]}, keep)
        attempt["asked"] = True
        if not verdict:
            return False
        before = interest.repeated(text, [w for a in attempts for w in a.get("refused", ())])
        again = ["quoted"] if interest.misquoted(text, attempts) else []
        attempt.update(check=verdict[0], refused=verdict[1], problems=attempt["problems"] + verdict[2] + [
            f"{k}: the same words were rejected before" for k in [*sorted(before), *again]])
        return True

    for last in (False, True):
        body = interest.write_request(paper, consequence=consequence, rejected=problems)
        if today > interest_budget.RAISED_DAYS[1]:
            # At the higher price, do not buy a draft when there is not even
            # room for the minimum possible check. This is a conservative
            # admission floor, not a smaller charge or a waiver of validation.
            # Reserving the floor also stops concurrent drafts consuming it.
            check_floor, _ = bound(interest_budget.PROVIDER, interest.payload("check", ""), client.ledger.day)
            answer = client.call("write", body, [paper["paper"]], keep=keep + check_floor)
        else:
            answer = client.call("write", body, [paper["paper"]], keep=keep)
        if not answer and judged():
            break
        if not answer:
            return None  # Nothing was judged, so nothing is recorded. A later run asks again.
        try:
            text = interest.parse_text(answer[1], paper["abstract"])
        except (KeyError, ValueError, TypeError) as exc:
            problems = [*problems, str(exc)]
            continue
        if judged() and all(text[k] == attempts[-1]["text"][k] for k in interest.CARD):
            break  # The rejected text again. Asking until a check agrees would be no check.
        problems = interest.mechanical(text, paper["title"], paper["abstract"])
        dropped = sorted({p.split()[0] for p in problems})
        attempt = dict(write=answer[0], text=text, dropped=dropped, problems=problems, wording=interest.WORDING)
        attempts.append(attempt)
        if problems and not last:
            continue
        if not examine(attempt) or not attempt["problems"]:
            break
        problems = attempt["problems"]
    if attempts and not judged() and "asked" not in attempts[-1]:
        examine(attempts[-1])   # The repair was unusable. The first draft may still hold good statements.
    if attempts and not judged():
        return None
    final = interest.approved(attempts)
    if attempts:
        with client.lock, connect(client.path) as db, db:
            db.execute("INSERT OR IGNORE INTO interest_texts_v1 VALUES(?,?,?,?,?,?)",
                       (paper["paper"], interest.VERSION, str(today), int(final is not None),
                        json.dumps(final) if final else None, json.dumps(attempts)))
    return final


def texts(db):
    """What a card may show of each explanation. One without words has only the abstract to show."""
    known = {}
    for row in db.execute("""SELECT paper,verified,text,abstract FROM interest_texts_v1 JOIN interest_papers_v1 USING(paper)
                             WHERE version=?""", (interest.VERSION,)):
        text = json.loads(row["text"]) if row["verified"] else None
        known[row["paper"]] = None if interest.withdrawal(text) else interest.shown(text, row["abstract"])
    return known


# --- The run --------------------------------------------------------------------------

def finished(root, today):
    """A complete list for the day exists and no paper waits, so another run would only spend."""
    with connect(root / STATE_PATHS[0]) as db:
        row = db.execute("SELECT feed FROM interest_feeds_v1 WHERE day=?", (str(today),)).fetchone()
        if not row or not {p["paper"] for p in json.loads(row["feed"])["papers"]} <= texts(db).keys():
            return False
        waiting = pending(db, today)
    if not waiting:
        return True
    hidden = reserved(root)
    return all(map(hidden, waiting))


def early(path, moment):
    """Whether a scheduled run ended before the day's normal run began.

    GitHub can start yesterday's schedule hours late. That must not take today's list. The clock is never early."""
    return moment.hour < 6 and not daily_run.read(path, str(moment.date()))


def score(root, owner, *, transport=send, today=None, similar=similarity, reference=None, pause=20):
    """Spend the reservation on today's papers. Whatever was paid for is saved at once."""
    path, today, started = root / STATE_PATHS[0], today or now().date(), time.monotonic()
    prepare(path)
    client = Client(path, owner, transport, pause)
    hidden = reserved(root)
    reference = reference or interest.load_reference()
    with connect(path) as db:
        waiting = pending(db, today)
    waiting = [p for p in waiting if not hidden(p)]
    dear = prices(interest_budget.PROVIDER, interest_budget.MODEL, client.ledger.day)[1] > 3750
    tail = client.ledger.remaining() * (DEAR_TAIL if dear else TAIL) // 100
    done = first_scores(client, waiting, today, keep=tail)
    left = [p for p in waiting if p["paper"] not in done]

    def pool():
        with connect(path) as db:
            return {k: p for k, p in candidates(db, today, reference).items() if not hidden(p)}

    everyone = pool()
    fresh = [p for p in everyone.values() if not p["outside"] and "compare" not in p["steps"]]
    # A paper compared once keeps that place. Only new finalists are compared again.
    bar = sorted((value(p) for p in everyone.values() if "compare" in p["steps"]), reverse=True)[:PICKS + RESERVES]
    fresh, uncompared = sorted(fresh, key=lambda p: (-value(p), p["paper"]))[:FINALISTS], set()
    if fresh and (len(bar) < PICKS + RESERVES or value(fresh[0]) > bar[-1] - 15):
        compared = client.grouped("compare", spread(fresh, SMALL_BATCH), keep=tail // 2, today=today)
        # Without the second look, a finalist keeps the ranks of the first.
        uncompared = {p["paper"] for p in fresh} - compared.keys()
    outer = sorted((p for p in everyone.values() if p["outside"] and "wildcard" not in p["steps"]),
                   key=lambda p: (-(p["ranks"]["impact"] + min(p["votes"], 30)), p["paper"]))[:WILD_POOL]
    if outer:
        client.grouped("wildcard", chunks(outer, 20), keep=tail // 2, today=today)
    feed = select(path, today, pool(), similar, uncompared)
    with connect(path) as db:
        known = texts(db)
    missing = [p for p in feed if p["paper"] not in known]
    with ThreadPoolExecutor(WORKERS) as workers:
        # Keep the Dec 30 behavior until the approved transition. At the dear
        # price every main recommendation gets its turn before optional cards.
        if dear:
            for place in ("pick", "wildcard", "reserve"):
                list(workers.map(lambda p: _explained(client, p, today),
                                 [p for p in missing if p["place"] == place]))
        else:
            list(workers.map(lambda p: _explained(client, p, today), missing))
    result = write_feed(path, today, feed, stopped=client.stopped)
    # A paper that waited its whole week is dropped after this run, and the page says so.
    result.update(owner=owner, seconds=round(time.monotonic() - started), stopped=client.stopped, waiting=len(waiting),
                  scored=len(done), unscored=len(left),
                  dropped=sum(p["first_seen"] <= str(today - timedelta(days=SCORE_DAYS)) for p in left))
    return result


def _explained(client, paper, today):
    try:
        return explain(client, paper, today)
    except Exception as exc:  # The authors' own abstract is shown instead.
        print(f"::warning::One explanation was not used ({type(exc).__name__}).", file=sys.stderr)


def ordered(pool):
    """Blend the side-by-side pass into the ranks of papers that had one."""
    days = {}
    for paper in pool.values():
        if "compare" in paper["steps"]:
            days.setdefault(paper["steps"]["compare"]["day"], []).append(paper)
    for group in days.values():
        # The second pass returns no topic, and ``interest.raised`` needs the one from the first.
        second = {p["paper"]: p["steps"]["compare"] | dict(topic=p["item"]["topic"]) for p in group}
        ranks = interest.blend({p["paper"]: p["ranks"] for p in group}, second)
        for paper in group:
            paper["ranks"] = ranks[paper["paper"]]
    return pool


def select(path, today, pool, similar, uncompared=()):
    pool = ordered(pool)
    inner = [p for p in pool.values() if not p["outside"] and ("compare" in p["steps"] or p["paper"] in uncompared)]
    inner = sorted(inner, key=lambda p: (-value(p), p["paper"]))[:FINALISTS * 2]
    with connect(path) as db:
        fields, theory = recent_wildcards(db, today)
        earlier = [dict(r) for r in db.execute("""SELECT p.* FROM interest_papers_v1 p WHERE p.paper IN (
            SELECT json_extract(e.value,'$.paper') FROM interest_feeds_v1 f, json_each(f.feed,'$.papers') e
            WHERE f.day<? AND f.day>=?)""", (str(today), str(today - timedelta(days=14))))]
    wild = choose_wildcard([p for p in pool.values() if p["outside"]], fields, theory, 2)
    compare = similar([*inner, *earlier]) if inner else None
    chosen = choose(inner, PICKS + RESERVES + SPARE, taken=earlier, similar=compare)
    for i, paper in enumerate(chosen):
        paper["place"] = "pick" if i < PICKS else "reserve" if i < PICKS + RESERVES else "spare"
    for i, paper in enumerate(wild):
        paper["place"] = "wildcard" if i == 0 else "spare"
    return [p for p in chosen + wild if p["place"] != "spare"]


def write_feed(path, today, feed, *, stopped=None):
    with connect(path) as db, db:
        known, papers = texts(db), []
        for paper in feed:
            row = dict(paper=paper["paper"], title=paper["title"], url=paper["url"], published=paper["published"],
                       place=paper["place"], topic=paper["item"]["topic"], second=paper["item"]["second"],
                       terms_only=paper["item"]["terms_only"], score=round(value(paper), 1),
                       ranks={k: round(v) for k, v in paper["ranks"].items()}, votes=paper["votes"],
                       text=known.get(paper["paper"]))
            if not row["text"]:
                row["abstract"] = authors.opening(paper["abstract"])
            if paper["place"] == "wildcard":
                row["wildcard"] = {k: paper["steps"]["wildcard"][k] for k in ("field", "theory")}
            papers.append(row)
        if papers:
            # A later run brings better papers, so its list wins unless the run was cut short or found fewer.
            old = db.execute("SELECT feed FROM interest_feeds_v1 WHERE day=?", (str(today),)).fetchone()
            old = json.loads(old["feed"]) if old else {}
            before = old.get("papers")
            if not before or (not stopped and len(papers) >= len(before)):
                db.execute("INSERT OR REPLACE INTO interest_feeds_v1 VALUES(?,?,?,?)",
                           (str(today), interest.VERSION, now().isoformat(),
                            json.dumps(old | dict(papers=papers, raised=interest.RAISED))))
    return dict(day=str(today), listed=len(papers), explained=sum(bool(p["text"]) for p in papers),
                partly=sum(bool(p["text"]) and not p["text"].keys() >= set(interest.STATEMENTS) for p in papers),
                wildcard=any(p["place"] == "wildcard" for p in papers))


def metrics(path, owner, result, covered):
    with connect(path) as db:
        calls = {r["step"]: dict(calls=r["n"], complete=r["ok"], seconds=round(r["s"] or 0), usd=(r["d"] or 0) / 1e9)
                 for r in db.execute("""SELECT i.step,COUNT(*) n,SUM(i.status='complete') ok,SUM(i.seconds) s,
                     SUM(COALESCE(c.debit,c.maximum)) d FROM interest_calls_v1 i
                     JOIN operational_provider_calls c USING(reference) WHERE i.owner=? GROUP BY 1""", (owner,))}
    return dict(version=interest.VERSION, listings=covered, steps=calls,
                usd=round(sum(c["usd"] for c in calls.values()), 6), **{k: v for k, v in result.items() if k != "owner"})


#: Reasons to skip a run that need nobody's attention.
EXPECTED = {"todays_normal_run_has_not_started", "todays_list_is_complete", "interest_share_unavailable"}


def announce(owner, reasons, expected=frozenset(EXPECTED)):
    """Pass the run identifier to the next workflow step, or say why there is none."""
    if not owner:
        print(f"::warning::Interest scoring skipped ({reasons[0]})", file=sys.stderr)
    # stdout becomes a step output. It carries the run identifier and nothing else.
    print("owner=" + (owner or ""), flush=True)
    if not owner and not set(reasons) & expected:
        sys.exit("Interest scoring needs attention.")  # A red run, so the owner hears about it.


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("intake", "open", "score", "reviewed", "close", "publish"))
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args(argv)
    path = args.root / STATE_PATHS[0]
    if args.step == "intake":
        print(json.dumps(intake(args.root)))
    elif args.step == "open":
        reasons, owner = [], None
        try:
            if os.environ.get("PAPER_SCOUT_STARTED_BY") == "schedule" and early(path, now()):
                reasons.append("todays_normal_run_has_not_started")
            elif finished(args.root, now().date()):
                reasons.append("todays_list_is_complete")
            else:
                owner = interest_budget.open_run(path, reasons=reasons)
        except CostCeilingExceeded as exc:
            reasons = [str(exc)]
        announce(owner, reasons)
    elif args.step == "score":
        owner, today = os.environ["PAPER_SCOUT_INTEREST_RUN"], now().date()
        result = score(args.root, owner, today=today)
        report = metrics(path, owner, result, coverage(path, today))
        with connect(path) as db, db:
            db.execute("INSERT OR REPLACE INTO interest_reports_v1 VALUES(?,?,?)", (owner, str(today), json.dumps(report)))
        print(json.dumps(report))
    elif args.step == "reviewed":
        # A step of its own in the workflow. Whatever happens here, the list is made and will be published.
        try:
            from paper_scout.interest_reviewed import run
            print(json.dumps(run(args.root, os.environ["PAPER_SCOUT_INTEREST_RUN"], now().date())))
        except Exception as exc:
            print(f"::warning::The list has no new reviewed papers today ({type(exc).__name__}).", file=sys.stderr)
    elif args.step == "close":
        try:
            interest_budget.InterestLedger(path, os.environ["PAPER_SCOUT_INTEREST_RUN"]).close()
        except ValueError:
            print("The run was already closed.")
    else:
        from paper_scout.interest_page import publish
        print(json.dumps(publish(args.root)))


if __name__ == "__main__":
    main()
