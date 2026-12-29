"""Runs the approved gate trial after the day's production. It decides nothing about any paper.

    python -m experiments.gate_trial.trial open|run|close|status

Money. The owner approved at most $8.70 for the whole trial, inside unchanged daily limits. A run first
holds an amount for each provider in the private ledger, and that hold is saved before anything is sent.
Every request moves its largest possible cost out of the hold and gives back what it did not use. A run
that never closes counts as having spent its whole hold. The trial starts only after the day's scientific
walk. It leaves the scientific reserve, the recovery reserve and the unused share of the reading list and
of historical scoring alone.

Identity. Only requests whose bytes match manifest.json can be sent, and only once. One retry is
allowed, after a broken output format or a failure in transport. It always waits for a later run, when
the first receipt is safely stored, so a lost run can never lead to a third request.

Logs are public, so nothing here prints a paper, an answer or a decision.
"""
from contextlib import closing
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
from http.client import HTTPException
import json
import math
import os
from pathlib import Path
import sqlite3
import sys
import time
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import uuid4

from experiments.gate_trial import form, sample
from paper_scout import daily_budget, interest_budget, provider_budget, provider_suspension
from paper_scout.operational_preflight import CostCeilingExceeded, RunBudget
from paper_scout.promotion_protocol import PROVIDERS, context_from_dict
from paper_scout.provider_budget import LIMIT, USD
from paper_scout.quality_llm import _reported_usage

HERE = Path(__file__).parent
STATE = "data/paper_scout.sqlite3"
CAP = 870 * USD // 100
FIRST, LAST = date(2026, 12, 27), date(2027, 1, 5)
#: DeepSeek papers per UTC day. The owner approved about seven days.
ROUTER_PER_DAY = 10
#: Gemini requests per run. A run that is lost counts its planned requests as tried, so it plans no more than it can pay.
GOOGLE_PER_RUN = 30
#: The most that one run may hold. Unused money returns when it closes.
HOLD = {"google": 5 * USD // 4, "openrouter": 4 * USD // 5}
LIFETIME = timedelta(minutes=55)
LATEST_HOUR = 22
#: One answer may take this long in all, so that a slow response cannot hold the shared lock.
ANSWER_SECONDS = 240
STOP_AFTER = 3
RETRY = {"transport", "provider_error", "envelope", *(f"http_{c}" for c in (401, 402, 403, 408, 429, 500, 502, 503, 504))}


def now():
    return datetime.now(UTC)


def manifest():
    """The frozen plan. Refuses to run if any frozen file changed."""
    frozen = json.loads((HERE / "FROZEN.json").read_text(encoding="utf-8"))
    for name, expected in frozen["files"].items():
        if sha256((HERE / name).read_bytes()).hexdigest() != expected:
            raise ValueError("a frozen file changed: " + name)
    return json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))


def queue(plan):
    """Every wanted answer in sending order: all first readings, then the repeats."""
    cases = plan["cases"]
    return [(c["case"], 0) for c in cases] + [(c["case"], 1) for c in cases if c["repeat"]]


def tables(db):
    db.execute("""CREATE TABLE IF NOT EXISTS gate_trial_runs_v1(
        owner TEXT PRIMARY KEY NOT NULL, day TEXT NOT NULL, expires TEXT NOT NULL, closed TEXT, outcome TEXT,
        google_hold INTEGER NOT NULL, google_left INTEGER NOT NULL,
        openrouter_hold INTEGER NOT NULL, openrouter_left INTEGER NOT NULL, planned TEXT NOT NULL)""")
    db.execute("""CREATE TABLE IF NOT EXISTS gate_trial_calls_v1(
        reference TEXT PRIMARY KEY NOT NULL, owner TEXT NOT NULL, day TEXT NOT NULL, case_id TEXT NOT NULL,
        role TEXT NOT NULL, repeat INTEGER NOT NULL, attempt INTEGER NOT NULL, wire TEXT, provider TEXT NOT NULL,
        maximum INTEGER NOT NULL, debit INTEGER, status TEXT NOT NULL, detail TEXT, seconds REAL, usage TEXT,
        host TEXT, response TEXT, CHECK(debit IS NULL OR debit BETWEEN 0 AND maximum))""")


def committed(db):
    """Nanodollars the trial has used or could still use. An interrupted run counts its whole hold."""
    settled, = db.execute("""SELECT COALESCE(SUM(COALESCE(c.debit,c.maximum)),0) FROM gate_trial_calls_v1 c
                             JOIN gate_trial_runs_v1 r USING(owner) WHERE r.outcome='complete'""").fetchone()
    held, = db.execute("""SELECT COALESCE(SUM(google_hold+openrouter_hold),0) FROM gate_trial_runs_v1
                          WHERE outcome IS NOT 'complete'""").fetchone()
    return settled + held


def pending(db, plan, role, today):
    """Answers still wanted from one reviewer, each with its next attempt number."""
    calls = {}
    for case, repeat, status, detail, day in db.execute(
            "SELECT case_id,repeat,status,detail,day FROM gate_trial_calls_v1 WHERE role=? ORDER BY attempt", (role,)):
        calls.setdefault((case, repeat), []).append((status, detail, day))
    result = []
    for case, repeat in queue(plan):
        done = calls.get((case, repeat), [])
        if len(done) >= 2 or done and not (done[0][0] in ("format_failure", "lost") or done[0][1] in RETRY):
            continue
        first = calls.get((case, 0), [])
        # A repeat is a separate reading on a later day, so it measures what a rerun would change.
        if repeat and not (first and max(d for _, _, d in first) < str(today)):
            continue
        result.append((case, repeat, len(done) + 1))
    return result


def _hold_reference(owner):
    return "gate-trial-hold-" + owner


def _end_interrupted(db, moment):
    """An unclosed run keeps its hold as spent. Its planned requests may have been sent, so they count as tried."""
    for owner, day, expires, planned in db.execute(
            "SELECT owner,day,expires,planned FROM gate_trial_runs_v1 WHERE closed IS NULL").fetchall():
        if datetime.fromisoformat(expires) > moment:
            return False
        for role, case, repeat, attempt in json.loads(planned):
            db.execute("""INSERT OR IGNORE INTO gate_trial_calls_v1(reference,owner,day,case_id,role,repeat,attempt,
                provider,maximum,debit,status) VALUES(?,?,?,?,?,?,?,?,0,0,'lost')""",
                       (_reference(case, role, repeat, attempt), owner, day, case, role, repeat, attempt,
                        form.PROVIDER[role]))
        db.execute("UPDATE gate_trial_runs_v1 SET closed=?,outcome='interrupted' WHERE owner=?",
                   (moment.isoformat(), owner))
    return True


def _reference(case, role, repeat, attempt):
    return f"{form.VERSION}-{case}-{role}-{repeat}-{attempt}"


def _google_room(db, day, observed=0):
    """What production leaves on Google today, after every reserve and the reading list's unused share."""
    used = provider_budget._totals(db, day)
    science, = db.execute("""SELECT COALESCE(SUM(COALESCE(debit,maximum)),0) FROM operational_provider_calls
                             WHERE benchmark=0 AND provider='google' AND day=?""", (str(day),)).fetchone()
    lane, = db.execute("""SELECT COALESCE(SUM(COALESCE(debit,maximum)),0) FROM operational_provider_calls
                          WHERE benchmark=? AND ? BETWEEN day AND ended""", (interest_budget.LANE, str(day))).fetchone()
    # OpenRouter's $3 always belongs to the scientific walk, and the shared key can have used more than that.
    spent, = db.execute("SELECT spent FROM operational_daily_budget WHERE day=?", (str(day),)).fetchone()
    combined = (sum(map(provider_budget.allowance, LIMIT)) - max(LIMIT["openrouter"], math.ceil(max(spent, observed) * USD))
                - sum(used.values()))
    return min(combined, provider_budget.allowance("google") - used.get("google", 0)) - (
        max(0, interest_budget.SCIENCE - science) + max(0, interest_budget.share(day) - lane) + interest_budget.RECOVERY)


def largest(contexts, day):
    """The most that one planned request could cost."""
    def cost(role, case, repeat, attempt):
        context, coverage, _ = contexts[case]
        return bound(form.PROVIDER[role], form.request(role, context, coverage, retry=attempt > 1), day)
    return cost


def open_run(path, plan, cost, *, router_usage=None, reasons=None):
    """Hold money for today's requests, or return nothing and say why. ``cost`` gives a request's largest cost."""
    def refuse(reason):
        if reasons is not None:
            reasons.append(reason)
    moment = now()
    day = moment.date()
    if not FIRST <= day <= LAST:
        return refuse("outside_the_approved_days")
    if moment.hour >= LATEST_HOUR:
        return refuse("too_late_today")
    if any(provider_suspension.suspended(p) for p in form.PROVIDER.values()):
        return refuse("provider_suspended")
    with closing(sqlite3.connect(path, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        tables(db)
        if not _end_interrupted(db, moment):
            return refuse("trial_run_active")
        row = db.execute("SELECT spent,owner,attempts FROM operational_daily_budget WHERE day=?", (str(day),)).fetchone()
        if row is None or not row[2]:
            return refuse("science_has_not_run_today")
        if row[1] is not None or db.execute("SELECT 1 FROM operational_daily_budget WHERE owner IS NOT NULL AND day>=?",
                                            (str(day - timedelta(days=1)),)).fetchone():
            return refuse("science_reservation_open")
        if db.execute("SELECT 1 FROM interest_runs_v1 WHERE closed IS NULL AND expires>?", (moment.isoformat(),)).fetchone():
            return refuse("interest_run_active")   # Its unused share is left alone below, whether or not it ran.
        if db.execute("SELECT 1 FROM operational_provider_calls WHERE basis='disputed'").fetchone():
            return refuse("provider_bill_disputed")
        wanted = {role: pending(db, plan, role, day) for role in form.MODELS}
        sent, = db.execute("""SELECT COUNT(*) FROM gate_trial_calls_v1 WHERE provider='openrouter' AND day=?
                              AND attempt=1""", (str(day),)).fetchone()
        wanted["adjudicator"] = wanted["adjudicator"][:max(0, ROUTER_PER_DAY - sent)]
        wanted["primary"] = wanted["primary"][:GOOGLE_PER_RUN]
        nothing = not any(wanted.values())

        def affordable(role, held):
            """A request above the whole hold can never be sent. Holding money for it would only count it as tried."""
            wanted[role] = [item for item in wanted[role] if cost(role, *item) <= held]
            return held if wanted[role] else 0
        left = CAP - committed(db)
        google = min(HOLD["google"], _google_room(db, day, router_usage[0] if router_usage else 0), left) if wanted["primary"] else 0
        google = affordable("primary", google)
        router = 0
        if wanted["adjudicator"] and router_usage is not None:
            observed, available = router_usage
            router = min(HOLD["openrouter"], left - google,
                         LIMIT["openrouter"] - math.ceil(max(row[0], observed) * USD),
                         *([] if available is None else [math.floor(available * USD)]))
            router = affordable("adjudicator", router)
            # The random order still picks the day's papers. Among the day's first readings the longest goes first,
            # because each request has to fit into what the earlier ones left. Otherwise only long papers would stay
            # unread. Repeats and retries stay behind the first readings.
            wanted["adjudicator"].sort(key=lambda item: (item[1], item[2], -cost("adjudicator", *item)))
        if not google and not router:
            return refuse("nothing_pending" if nothing else "no_money_left_today")
        owner = uuid4().hex
        planned = [(role, *item) for role, held in (("primary", google), ("adjudicator", router)) if held
                   for item in wanted[role]]
        # Persist only a plan that fits the remaining shared request slots,
        # even if a later restore must treat every planned request as sent.
        used = row[2] + daily_budget.benchmark_attempts(db, day)
        if used + len(planned) > daily_budget.MAX_PAPERS_PER_DAY:
            return refuse("daily_paper_limit_reached")
        db.execute("INSERT INTO gate_trial_runs_v1 VALUES(?,?,?,NULL,NULL,?,?,?,?,?)",
                   (owner, str(day), (moment + LIFETIME).isoformat(), google, google, router, router, json.dumps(planned)))
        if google:
            db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,'google',?,?,0,1,?,?,'reserved')",
                       (_hold_reference(owner), owner, str(day), form.MODELS["primary"], google, str(day), google))
        if router:
            db.execute("UPDATE operational_daily_budget SET spent=spent+? WHERE day=?", (router / USD, str(day)))
        return owner


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *_):
        return None


def send(provider, body, timeout=120):
    spec = PROVIDERS[provider]
    key = next(os.environ[n] for n in spec["credential_env"] if os.environ.get(n, "").strip())
    request = Request(spec["base_url"] + "/chat/completions", body,
                      {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    until, parts = time.monotonic() + ANSWER_SECONDS, []
    with build_opener(_NoRedirect).open(request, timeout=timeout) as response:
        while part := response.read1(1 << 16):
            parts.append(part)
            if time.monotonic() > until or sum(map(len, parts)) > 1 << 21:
                raise TimeoutError("answer took too long")
    return b"".join(parts)


def bound(provider, payload, day):
    if provider == "google":
        return provider_budget.bound("google", payload, day)[0]
    return math.ceil(RunBudget.openrouter_request_bound(payload) * USD)


def debit(provider, payload, day, usage, maximum):
    if provider == "google":
        return provider_budget.charge("google", payload["model"], day, usage, payload["max_tokens"], maximum)[0]
    cost = usage.get("cost_usd")
    if cost is None:
        return maximum
    if math.ceil(cost * USD) > maximum:
        raise CostCeilingExceeded("inconsistent_token_bound")
    return math.ceil(cost * USD)


class Runner:
    def __init__(self, path, owner, plan, transport=send):
        self.path, self.owner, self.transport = path, owner, transport
        self.cases = {c["case"]: c for c in plan["cases"]}
        with closing(sqlite3.connect(path)) as db:
            row = db.execute("SELECT day,expires,planned FROM gate_trial_runs_v1 WHERE owner=? AND closed IS NULL",
                             (owner,)).fetchone()
        if row is None:
            raise ValueError("no open trial run")
        self.day, self.expires, self.planned = date.fromisoformat(row[0]), datetime.fromisoformat(row[1]), json.loads(row[2])
        self.failures, self.stopped = {}, {}

    def _write(self):
        db = sqlite3.connect(self.path, timeout=30)
        db.execute("BEGIN IMMEDIATE")
        return closing(db)

    def _reserve(self, reference, provider, item, body, maximum):
        role, case, repeat, attempt = item
        with self._write() as db:
            if now() >= self.expires or daily_budget.utc_day() != self.day:
                raise CostCeilingExceeded("trial_run_expired")
            left, = db.execute(f"SELECT {provider}_left FROM gate_trial_runs_v1 WHERE owner=? AND closed IS NULL",
                               (self.owner,)).fetchone()
            if maximum > left:
                raise CostCeilingExceeded("hold_used_up")
            db.execute(f"UPDATE gate_trial_runs_v1 SET {provider}_left={provider}_left-? WHERE owner=?",
                       (maximum, self.owner))
            db.execute("""INSERT INTO gate_trial_calls_v1(reference,owner,day,case_id,role,repeat,attempt,wire,provider,
                maximum,status) VALUES(?,?,?,?,?,?,?,?,?,?,'sent')""",
                       (reference, self.owner, str(self.day), case, role, repeat, attempt, sha256(body).hexdigest(),
                        provider, maximum))
            if provider == "google":
                self._move(db, -maximum)
                db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,'google',?,?,?,1,?,?,'pending')",
                           (reference, self.owner, str(self.day), form.MODELS[role], maximum, form.MAX_OUTPUT_TOKENS,
                            str(self.day), maximum))
            db.commit()

    def _move(self, db, amount):
        db.execute("UPDATE operational_provider_calls SET maximum=maximum+?,debit=debit+? WHERE reference=?",
                   (amount, amount, _hold_reference(self.owner)))

    def _settle(self, reference, provider, maximum, paid, *, disputed=False, **fields):
        with self._write() as db:
            db.execute("UPDATE gate_trial_calls_v1 SET debit=?," + ",".join(k + "=?" for k in fields)
                       + " WHERE reference=?", (paid, *fields.values(), reference))
            db.execute(f"UPDATE gate_trial_runs_v1 SET {provider}_left={provider}_left+? WHERE owner=?",
                       (maximum - paid, self.owner))
            if provider == "google":
                db.execute("UPDATE operational_provider_calls SET debit=?,ended=?,basis=? WHERE reference=?",
                           (paid, str(daily_budget.utc_day()),
                            "disputed" if disputed else "estimated" if paid < maximum else "reserved", reference))
                self._move(db, maximum - paid)
            db.commit()

    def ask(self, item, context, coverage, raw):
        """Send one frozen request and store its receipt."""
        role, case, repeat, attempt = item
        provider = form.PROVIDER[role]
        with closing(sqlite3.connect(self.path)) as db:
            earlier = db.execute("""SELECT status FROM gate_trial_calls_v1 WHERE case_id=? AND role=? AND repeat=?
                                    AND attempt=?""", (case, role, repeat, attempt - 1)).fetchone()
        fixed = bool(earlier) and earlier[0] == "format_failure"   # Only a broken format changes the wording.
        payload = form.request(role, context, coverage, retry=fixed)
        body = sample.wire(payload)
        if sample.tag(raw, body) != self.cases[case]["requests"][f"{role}-{2 if fixed else 1}"]:
            raise ValueError("the request differs from the frozen one")
        maximum, reference = bound(provider, payload, self.day), _reference(case, role, repeat, attempt)
        self._reserve(reference, provider, item, body, maximum)
        started, usage, text, host, status, detail, disputed = time.monotonic(), {}, None, None, "failed", None, False
        try:
            data = json.loads(self.transport(provider, body))
            data = data[0] if isinstance(data, list) and data else data
            usage = _reported_usage(data)
            host = str(data.get("provider") or "")[:40] or None if provider == "openrouter" else None
            if data.get("error"):
                detail = "provider_error"
            elif data.get("model") != payload["model"]:
                detail, disputed = "wrong_model", data.get("model") is not None
            else:
                choice, = data["choices"]
                text = choice["message"].get("content") or ""
                if choice.get("finish_reason") != "stop" or choice["message"].get("refusal"):
                    status, detail = "format_failure", "finish_" + str(choice.get("finish_reason"))[:20]
                else:
                    form.parse(text, context)
                    status = "answered"
        except form.FormError as exc:
            status, detail = "format_failure", str(exc)
        except HTTPError as exc:
            detail = f"http_{exc.code}"
        except (OSError, HTTPException):
            detail = "transport"
        except (KeyError, ValueError, TypeError, AttributeError):
            detail = "envelope"
        try:
            paid = maximum if disputed else debit(provider, payload, self.day, usage, maximum)
        except CostCeilingExceeded:
            paid, disputed = maximum, True
        self._settle(reference, provider, maximum, paid, disputed=disputed, status=status, detail=detail,
                     seconds=round(time.monotonic() - started, 1), usage=json.dumps(usage), host=host, response=text)
        self.failures[provider] = 0 if status != "failed" else self.failures.get(provider, 0) + 1
        if disputed or self.failures[provider] >= STOP_AFTER or detail in ("http_401", "http_402", "http_403"):
            self.stopped[provider] = "bill_disputed" if disputed else "provider_unavailable"

    def run(self, contexts):
        for role, case, repeat, attempt in self.planned:
            provider = form.PROVIDER[role]
            if provider in self.stopped:
                continue
            try:
                self.ask((role, case, repeat, attempt), *contexts[case])
            except CostCeilingExceeded as exc:
                # A shorter paper may still fit into what is left of the hold.
                if str(exc) != "hold_used_up":
                    self.stopped[provider] = str(exc)


def close(path, owner):
    """Return unused money and record what was used."""
    with closing(sqlite3.connect(path, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        day, router = db.execute("SELECT day,openrouter_hold FROM gate_trial_runs_v1 WHERE owner=? AND closed IS NULL",
                                 (owner,)).fetchone()
        db.execute("UPDATE gate_trial_calls_v1 SET debit=maximum,status='lost' WHERE owner=? AND debit IS NULL", (owner,))
        db.execute("UPDATE operational_provider_calls SET basis='reserved' WHERE owner=? AND basis='pending'", (owner,))
        db.execute("UPDATE operational_provider_calls SET debit=0,basis='unsent',benchmark=0 WHERE reference=?",
                   (_hold_reference(owner),))
        used, = db.execute("""SELECT COALESCE(SUM(debit),0) FROM gate_trial_calls_v1 WHERE owner=?
                              AND provider='openrouter'""", (owner,)).fetchone()
        db.execute("UPDATE operational_daily_budget SET spent=spent-? WHERE day=?", ((router - used) / USD, day))
        # scout_router stays production's own figure. The site compares it with production's reports.
        db.execute("UPDATE gate_trial_runs_v1 SET closed=?,outcome='complete' WHERE owner=?", (now().isoformat(), owner))


def load(root, plan):
    """Each case's manuscript, coverage and receipt. Every other receipt is only hashed, never parsed."""
    wanted, found = {c["receipt"]: c["case"] for c in plan["cases"]}, {}
    for path in sample.STATES:
        with closing(sqlite3.connect((Path(root) / path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='paper_quality_assessments'").fetchone():
                continue
            for raw, in db.execute("SELECT payload_json FROM paper_quality_assessments"):
                case = wanted.get(sample.receipt(raw))
                if case:
                    payload = json.loads(raw)
                    found[case] = context_from_dict(payload["execution"]["context"]), payload["coverage"], raw
    if len(found) != len(wanted):
        raise ValueError("a frozen manuscript is missing from the private state")
    return found


def status(path, plan):
    """Technical counts and money only."""
    with closing(sqlite3.connect(path)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='gate_trial_calls_v1'").fetchone():
            return dict(started=False)
        # The technical checks cost money but are outside the frozen panel.
        slots = set(queue(plan))
        wanted = {role: len(slots) for role in form.MODELS}
        received = db.execute("""SELECT DISTINCT role,case_id,repeat FROM gate_trial_calls_v1
                               WHERE status='answered'""").fetchall()
        answered = {role: sum(r == role and (case, repeat) in slots for r, case, repeat in received)
                    for role in form.MODELS}
        problems = [list(r) for r in db.execute("""SELECT role,status,detail,COUNT(*) FROM gate_trial_calls_v1
            WHERE status!='answered' GROUP BY 1,2,3""")]
        money = dict(db.execute("SELECT provider,SUM(debit) FROM gate_trial_calls_v1 GROUP BY provider"))
        return dict(started=True, wanted=wanted, answered=answered, problems=problems,
                    spent_usd={k: round((v or 0) / USD, 6) for k, v in money.items()},
                    committed_usd=round(committed(db) / USD, 6), cap_usd=CAP / USD)


def main(command, path=STATE):
    plan = manifest()
    if command == "open":
        reasons = []
        try:
            usage = daily_budget.provider_daily_budget()
        except (OSError, KeyError, ValueError, TypeError, StopIteration):
            usage = None   # Without the provider's own figure DeepSeek waits for another day.
            print("::notice::OpenRouter's usage could not be read, so no DeepSeek request is planned.", file=sys.stderr)
        owner = open_run(path, plan, largest(load(".", plan), now().date()), router_usage=usage, reasons=reasons)
        if reasons:
            print(f"::notice::Gate trial: {reasons[0]}", file=sys.stderr)
        print("owner=" + (owner or ""))
    elif command == "run":
        runner = Runner(path, os.environ["GATE_TRIAL_RUN"], plan)
        runner.run(load(".", plan))
        print(json.dumps(dict(stopped=runner.stopped, **status(path, plan))))
    elif command == "close":
        close(path, os.environ["GATE_TRIAL_RUN"])
        print(json.dumps(status(path, plan)))
    elif command == "status":
        print(json.dumps(status(path, plan)))
    else:
        raise SystemExit("unknown command")


if __name__ == "__main__":
    main(*sys.argv[1:])
