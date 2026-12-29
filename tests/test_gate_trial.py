"""The gate trial's money, identity and order, with a scripted provider and a temporary private ledger."""
from contextlib import closing, redirect_stderr, redirect_stdout
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
import io
import json
from pathlib import Path
import random
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

import yaml

from experiments.gate_trial import form, sample, trial
from paper_scout import interest_budget, provider_budget, trial_hold
from paper_scout.evidence_context import build_evidence_context
from paper_scout.provider_budget import USD
from test_paper_scout_scientific_gate import manuscript

ROOT = Path(__file__).parent.parent
WORKFLOW = ROOT / ".github/workflows/gate-trial.yml"
DAY = date(2026, 12, 28)


def answer(context, **changes):
    first, second = [f"B{b.sequence:04d}" for b in context.blocks[:2]]
    calm = lambda value: dict(answer=value, note="", evidence_ids=[first])
    value = dict(context_id=context.context_id, effects=[], scorer=calm("objective"), support=calm("confirms"),
                 consistency=dict(calm("agrees"), evidence_ids=[first, second]), selection=calm("no"),
                 comparison=calm("matched"),
                 reuse=dict(evaluator="", signal_reuse="not_applicable", corroboration="not_applicable",
                            direction="not_applicable", note="", evidence_ids=[]),
                 reasons=[], overall=dict(answer="well_supported", note=""))
    return value | changes


class Provider:
    """Answers each request from a script and remembers every wire body."""

    def __init__(self, context, script=()):
        self.context, self.script, self.sent = context, list(script), []

    def __call__(self, provider, body):
        self.sent.append((provider, body))
        step = self.script.pop(0) if self.script else "good"
        if isinstance(step, Exception):
            raise step
        payload = json.loads(body)
        text = step if isinstance(step, str) and step != "good" else json.dumps(answer(self.context))
        usage = dict(prompt_tokens=3000, completion_tokens=900, total_tokens=3900, cost=0.02)
        if provider == "google":
            usage.pop("cost")
        data = dict(model=payload["model"], provider="Wafer", usage=usage,
                    choices=[dict(finish_reason="stop", message=dict(content=text))])
        return json.dumps(data | (step if isinstance(step, dict) else {})).encode()


class TrialCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "state.sqlite3"
        self.context = build_evidence_context('fixture', manuscript()[0])
        self.coverage = dict(words=1000)
        requests = {f"{r}-{a}": sample.tag("raw", sample.wire(form.request(r, self.context, self.coverage, retry=a == 2)))
                    for r in form.MODELS for a in (1, 2)}
        self.plan = dict(cases=[dict(case=c, receipt=c, repeat=c == "G01", requests=requests)
                                for c in ("G01", "G02", "G03")])
        self.contexts = {c["case"]: (self.context, self.coverage, "raw") for c in self.plan["cases"]}
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("""CREATE TABLE operational_daily_budget(day TEXT PRIMARY KEY, spent REAL NOT NULL DEFAULT 0,
                owner TEXT, started INTEGER NOT NULL DEFAULT 0, attempts INTEGER NOT NULL DEFAULT 0, candidates TEXT)""")
            db.execute("CREATE TABLE operational_provider_days(day TEXT PRIMARY KEY, scout_router REAL)")
            interest_budget._tables(db)
        self.production(DAY)
        self.clock(DAY)

    def clock(self, day, hour=9):
        moment = datetime(day.year, day.month, day.day, hour, tzinfo=UTC)
        for target, value in (("experiments.gate_trial.trial.now", moment), ("paper_scout.daily_budget.utc_day", day)):
            patcher = patch(target, lambda value=value: value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def production(self, day, router=2.4, google=4.6, interest=4.0):
        """A finished scientific walk and finished interest scoring."""
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO operational_daily_budget VALUES(?,?,NULL,0,90,NULL)", (str(day), router))
            db.execute("INSERT INTO operational_provider_days VALUES(?,?)", (str(day), router))
            for kind, usd in ((0, google), (interest_budget.LANE, interest)):
                db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,'google','m',?,1,?,?,?,'estimated')",
                           (f"{day}-{kind}", "p", str(day), int(usd * USD), kind, str(day), int(usd * USD)))

    def rows(self, query, *values):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute(query, values).fetchall()

    def open(self, usage=(0, None)):
        self.reasons = []
        contexts = {c["case"]: (self.context, self.coverage, "raw") for c in self.plan["cases"]}
        return trial.open_run(self.path, self.plan, trial.largest(contexts, trial.now().date()),
                              router_usage=usage, reasons=self.reasons)

    def cycle(self, provider, usage=(0, None)):
        owner = self.open(usage)
        self.assertIsNotNone(owner, self.reasons)
        runner = trial.Runner(self.path, owner, self.plan, provider)
        runner.run(self.contexts)
        trial.close(self.path, owner)
        return runner

    def google(self, day=DAY):
        with closing(sqlite3.connect(self.path)) as db:
            return provider_budget._totals(db, day).get("google", 0)

    def router(self, day=DAY):
        return self.rows("SELECT spent FROM operational_daily_budget WHERE day=?", str(day))[0][0]


class MoneyTests(TrialCase):
    def test_the_hold_is_booked_before_any_request_and_the_rest_returns(self):
        before, router = self.google(), self.router()
        owner = self.open()
        google, held = self.rows("SELECT google_hold,openrouter_hold FROM gate_trial_runs_v1")[0]
        self.assertEqual(self.google() - before, google)
        self.assertAlmostEqual(self.router() - router, held / USD)
        self.assertLessEqual(self.router(), 3.0 + 1e-9)
        trial.Runner(self.path, owner, self.plan, Provider(self.context)).run(self.contexts)
        trial.close(self.path, owner)
        spent = dict(self.rows("SELECT provider,SUM(debit) FROM gate_trial_calls_v1 GROUP BY provider"))
        self.assertEqual(self.google() - before, spent["google"])
        self.assertAlmostEqual(self.router() - router, spent["openrouter"] / USD)
        # Production's own figure and its allowance checks see nothing unusual.
        self.assertEqual(self.rows("SELECT scout_router FROM operational_provider_days"), [(router,)])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM operational_provider_calls WHERE basis='unsent' AND benchmark=1"), [(0,)])
        self.assertEqual(spent["openrouter"], 3 * int(0.02 * USD))
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(trial.committed(db), sum(spent.values()))

    def test_status_counts_panel_answers_only_but_charges_all_checks(self):
        plan = self.plan
        self.plan = dict(cases=[dict(plan["cases"][1], case="check")])
        self.contexts["check"] = self.contexts["G02"]
        self.cycle(Provider(self.context))
        report = trial.status(self.path, plan)
        self.assertEqual(report["answered"], {"primary": 0, "adjudicator": 0})
        self.assertGreater(report["committed_usd"], 0)
        self.plan = plan
        self.cycle(Provider(self.context))
        report = trial.status(self.path, plan)
        self.assertEqual(report["answered"], {"primary": 3, "adjudicator": 3})
        self.assertAlmostEqual(report["spent_usd"]["openrouter"], 0.08)

    def test_shared_slots_count_a_plan_once_then_only_issued_requests(self):
        day = trial.daily_budget
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_daily_budget SET attempts=294")
        owner = self.open()
        self.assertTrue(owner)
        self.assertEqual(day.attempts_used(self.path, DAY), 300)
        runner = trial.Runner(self.path, owner, self.plan, Provider(self.context))
        runner.planned = runner.planned[:1]   # One actual request, the remaining work stops.
        runner.run(self.contexts)
        self.assertEqual(day.attempts_used(self.path, DAY), 300)
        trial.close(self.path, owner)
        self.assertEqual(day.attempts_used(self.path, DAY), 295)
        self.cycle(Provider(self.context))
        self.assertEqual(day.attempts_used(self.path, DAY), 300)

    def test_insufficient_shared_slots_leave_money_unheld(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_daily_budget SET attempts=294")
            db.execute("""INSERT INTO operational_provider_calls VALUES(
                       'other','owner',?,'google','m',1,1,1,?,1,'estimated')""", (str(DAY), str(DAY)))
        before = self.google(), self.router()
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["daily_paper_limit_reached"])
        self.assertEqual((self.google(), self.router()), before)
        self.assertEqual(self.rows("SELECT count(*) FROM gate_trial_runs_v1"), [(0,)])

    def test_interrupted_trial_counts_the_plan_without_double_counting_the_hold(self):
        self.open()
        tomorrow = DAY + timedelta(days=1)
        self.production(tomorrow)
        self.clock(tomorrow)
        self.assertIsNotNone(self.open())
        self.assertEqual(trial.daily_budget.attempts_used(self.path, DAY), 96)

    def test_the_reserves_of_production_are_left_alone(self):
        for google, interest, room in ((4.6, 4.0, 0.9), (2.0, 4.0, 1.0), (4.6, 1.0, 0.9), (7.0, 4.0, 0)):
            with self.subTest(google=google, interest=interest), closing(sqlite3.connect(self.path)) as db:
                db.execute("DELETE FROM operational_provider_calls")
                for kind, usd in ((0, google), (interest_budget.LANE, interest)):
                    db.execute("INSERT INTO operational_provider_calls VALUES(?,'p',?,'google','m',?,1,?,?,?,'estimated')",
                               (str(kind), str(DAY), int(usd * USD), kind, str(DAY), int(usd * USD)))
                self.assertAlmostEqual(max(0, trial._google_room(db, DAY)) / USD, room)

    def test_openrouter_use_above_its_limit_counts_against_the_combined_limit(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_daily_budget SET spent=4.0")
            self.assertAlmostEqual(trial._google_room(db, DAY) / USD, -0.1)
        self.assertIsNone(self.open())
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE operational_daily_budget SET spent=2.4")
        self.assertIsNone(self.open((4.0, None)))   # Other use of the shared key, known only to OpenRouter.

    def test_it_never_commits_more_than_the_approved_total(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            trial.tables(db)
            db.execute("INSERT INTO gate_trial_runs_v1 VALUES('old','2026-12-27','2026-12-27T10:00:00+00:00','x','interrupted',?,0,0,0,'[]')",
                       (trial.CAP - USD // 10,))
        self.open()
        self.assertEqual(self.rows("SELECT SUM(google_hold+openrouter_hold) FROM gate_trial_runs_v1"), [(trial.CAP,)])
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE gate_trial_runs_v1 SET closed='x',outcome='interrupted'")
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["no_money_left_today"])

    def test_no_course_of_events_can_spend_more_than_the_approved_total(self):
        """Every allowed day, three runs a day, expensive requests, failures and lost runs. The need is far above the cap."""
        self.plan["cases"] = [dict(self.plan["cases"][1], case=f"G{i:02d}", repeat=i <= 10) for i in range(1, 61)]
        self.contexts = {c["case"]: (self.context, self.coverage, "raw") for c in self.plan["cases"]}
        empty, highest = self.path.read_bytes(), 0
        for seed in range(12):
            rng, billed = random.Random(seed), []
            self.path.write_bytes(empty)

            def debit(provider, payload, day, usage, maximum):
                billed.append(maximum if rng.random() < .5 else rng.randint(1, maximum))
                return billed[-1]

            def provider(name, body):
                if rng.random() < .15:
                    raise HTTPError("u", 503, "busy", {}, None)
                return Provider(self.context)(name, body)
            with patch.object(trial, "bound", lambda *a: rng.randint(USD // 10, USD // 2)), patch.object(trial, "debit", debit):
                for day in (trial.FIRST + timedelta(days=i) for i in range((trial.LAST - trial.FIRST).days + 1)):
                    if day != DAY:
                        self.production(day, router=rng.uniform(1, 2.6), google=rng.uniform(1, 5), interest=rng.uniform(0, 4))
                    for hour in (8, 11, 15):
                        self.clock(day, hour)
                        owner = self.open((rng.uniform(0, 2.6), None))
                        with closing(sqlite3.connect(self.path)) as db:
                            self.assertLessEqual(trial.committed(db), trial.CAP)
                        if owner:
                            saved = self.path.read_bytes()
                            trial.Runner(self.path, owner, self.plan, provider).run(self.contexts)
                            if rng.random() < .2:
                                self.path.write_bytes(saved)   # The run is lost, but its requests were billed.
                            else:
                                trial.close(self.path, owner)
                        self.assertLessEqual(sum(billed), trial.CAP)
                        self.assertLessEqual(self.google(day), 10 * USD)
                        self.assertLessEqual(self.router(day), 3 + 1e-9)
                    with closing(sqlite3.connect(self.path)) as db:
                        highest = max(highest, trial.committed(db))
        self.assertGreater(highest, trial.CAP * .95)   # The cap was really what stopped it.

    def test_the_days_outside_the_reservation_have_no_money_of_their_own(self):
        self.assertEqual((trial.FIRST, trial.LAST), (date(2026, 12, 27), date(2027, 1, 5)))
        self.assertEqual(trial_hold.DAYS, (date(2026, 12, 28), date(2027, 1, 3)))
        for day in (date(2026, 12, 27), date(2027, 1, 4), date(2027, 1, 5)):
            with self.subTest(day):
                self.assertEqual(trial_hold.usd(self.path, day), 0)
                self.production(day, router=2.9, google=9.4, interest=0)
                self.clock(day)
                owner = self.open()
                self.assertEqual(self.rows("SELECT google_hold,openrouter_hold FROM gate_trial_runs_v1 WHERE owner=?", owner),
                                 [(0, 10 ** 8)])   # Ten cents that production left, and nothing on Google.
                trial.close(self.path, owner)

    def test_a_request_that_does_not_fit_is_not_sent(self):
        owner = self.open()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE gate_trial_runs_v1 SET google_left=1,openrouter_left=1")
        provider = Provider(self.context)
        trial.Runner(self.path, owner, self.plan, provider).run(self.contexts)
        self.assertEqual(provider.sent, [])

    def test_a_late_run_holds_nothing_for_requests_it_could_never_send(self):
        """On 27 December a delayed second run held 18 cents for 36 requests that all cost more than that at most."""
        self.production(DAY + timedelta(days=1), google=5.45, router=2.95)   # Five cents are left on each provider.
        self.clock(DAY + timedelta(days=1), 20)
        before = self.path.read_bytes()
        with patch.object(trial, "bound", lambda *a: USD // 20 + 1):
            self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["no_money_left_today"])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM gate_trial_runs_v1"), [(0,)])
        # A paper that is short enough is still read, and only that one can count as tried if the run is lost.
        costs = {"G01": USD, "G02": USD // 20, "G03": USD}
        self.path.write_bytes(before)
        owner = trial.open_run(self.path, self.plan, lambda role, case, *_: costs[case], router_usage=(0, None))
        self.assertEqual(self.rows("SELECT planned FROM gate_trial_runs_v1 WHERE owner=?", owner),
                         [(json.dumps([["primary", "G02", 0, 1], ["adjudicator", "G02", 0, 1]]),)])

    def test_the_random_order_picks_the_days_papers_and_the_longest_is_read_first(self):
        self.plan["cases"] = [dict(self.plan["cases"][1], case=f"G{i:02d}") for i in range(1, 13)]
        cents = dict(zip((c["case"] for c in self.plan["cases"]), (5, 9, 30, 7, 9, 58, 6, 8, 10, 12, 59, 40)))
        owner = trial.open_run(self.path, self.plan, lambda role, case, *_: cents[case] * USD // 100, router_usage=(0, None))
        planned = json.loads(self.rows("SELECT planned FROM gate_trial_runs_v1 WHERE owner=?", owner)[0][0])
        self.assertEqual([p[1] for p in planned if p[0] == "adjudicator"],   # Equal ones keep the random order.
                         ["G06", "G03", "G10", "G09", "G02", "G05", "G08", "G04", "G07", "G01"])
        self.assertEqual([p[1] for p in planned if p[0] == "primary"], [f"G{i:02d}" for i in range(1, 13)])

    def test_a_long_retry_or_repeat_waits_for_the_first_readings(self):
        self.plan["cases"] = self.plan["cases"][:2]
        self.cycle(Provider(self.context))
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE gate_trial_calls_v1 SET status='format_failure' WHERE case_id='G02' AND role='adjudicator'")
        self.plan["cases"].append(dict(self.plan["cases"][1], case="G04"))
        tomorrow = DAY + timedelta(days=1)
        self.production(tomorrow)
        self.clock(tomorrow)
        cents = dict(G01=50, G02=40, G04=10)   # G02 is a retry and G01 a repeat. They cost more, and still go later.
        owner = trial.open_run(self.path, self.plan, lambda role, case, *_: cents[case] * USD // 100, router_usage=(0, None))
        planned = json.loads(self.rows("SELECT planned FROM gate_trial_runs_v1 WHERE owner=?", owner)[0][0])
        self.assertEqual([p[1:] for p in planned if p[0] == "adjudicator"], [["G04", 0, 1], ["G02", 0, 2], ["G01", 1, 1]])

    def test_the_largest_cost_uses_the_days_price_and_the_longer_retry(self):
        now, later = (trial.largest(self.contexts, day) for day in (date(2026, 12, 30), date(2026, 12, 31)))
        self.assertEqual(later("primary", "G01", 0, 1), 2 * now("primary", "G01", 0, 1))
        for role in form.MODELS:
            self.assertGreater(now(role, "G01", 0, 2), now(role, "G01", 0, 1))
            payload = form.request(role, self.context, self.coverage)
            self.assertEqual(now(role, "G01", 0, 1), trial.bound(form.PROVIDER[role], payload, date(2026, 12, 30)))

    def test_the_workflow_step_compares_the_real_costs_with_the_hold(self):
        with (patch.object(trial, "manifest", lambda: self.plan), patch.object(trial, "load", lambda *_: self.contexts),
              patch.object(trial.daily_budget, "provider_daily_budget", lambda: (0, None)), redirect_stderr(io.StringIO())):
            for maximum, held in ((2 * USD, False), (USD // 100, True)):
                with patch.object(trial, "bound", lambda *a: maximum), redirect_stdout(io.StringIO()) as out:
                    trial.main("open", self.path)
                self.assertEqual(out.getvalue() != "owner=\n", held)

    def test_a_second_trigger_on_the_same_day_asks_nothing_twice(self):
        provider = Provider(self.context)
        self.cycle(provider)
        sent, paid = len(provider.sent), self.google()
        for hour in (13, 20, 21):
            self.clock(DAY, hour)
            self.assertIsNone(self.open())
            self.assertEqual(self.reasons, ["nothing_pending"])
        self.assertEqual((len(provider.sent), self.google()), (sent, paid))
        for moment in (22, 23):
            self.clock(DAY, moment)
            self.assertIsNone(self.open())
            self.assertEqual(self.reasons, ["too_late_today"])
        self.clock(DAY + timedelta(days=1), 0)   # It crossed midnight, and the new day's production has not run.
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["science_has_not_run_today"])

    def test_an_interrupted_run_counts_its_whole_hold_and_its_requests_as_tried(self):
        self.open()
        held = self.rows("SELECT google_hold+openrouter_hold FROM gate_trial_runs_v1")[0][0]
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["trial_run_active"])
        tomorrow = DAY + timedelta(days=1)
        self.production(tomorrow)
        self.clock(tomorrow)
        self.assertIsNotNone(self.open())
        with closing(sqlite3.connect(self.path)) as db:
            self.assertGreater(trial.committed(db), held)
        self.assertEqual({r[0] for r in self.rows("SELECT status FROM gate_trial_calls_v1")}, {"lost"})
        planned = json.loads(self.rows("SELECT planned FROM gate_trial_runs_v1 WHERE closed IS NULL")[0][0])
        self.assertEqual({p[3] for p in planned if p[2] == 0}, {2})

    def test_missing_usage_keeps_the_largest_possible_cost(self):
        self.cycle(Provider(self.context, [dict(usage=None)] * 6))
        self.assertEqual(self.rows("SELECT COUNT(*) FROM gate_trial_calls_v1 WHERE debit!=maximum"), [(0,)])

    def test_a_bill_above_the_bound_or_from_another_model_stops_that_provider(self):
        for step in (dict(model="another"), dict(usage=dict(prompt_tokens=9 ** 9, completion_tokens=1, total_tokens=9 ** 9 + 1))):
            with self.subTest(step):
                self.setUp()
                provider = Provider(self.context, [step])
                runner = self.cycle(provider)
                self.assertEqual(runner.stopped, dict(google="bill_disputed"))
                self.assertEqual([p for p, _ in provider.sent].count("google"), 1)
                self.assertIsNone(self.open())
                self.assertEqual(self.reasons, ["provider_bill_disputed"])

    def test_deepseek_waits_when_openrouters_own_usage_is_unknown_or_high(self):
        for usage, held in ((None, 0), ((2.95, None), 0.05), ((0, 0.01), 0.01)):
            with self.subTest(usage):
                self.setUp()
                with patch.object(trial, "bound", lambda *a: USD // 100):
                    self.open(usage)
                self.assertAlmostEqual(self.rows("SELECT openrouter_hold FROM gate_trial_runs_v1")[0][0] / USD, held)


class OrderTests(TrialCase):
    def test_it_waits_for_production(self):
        cases = {"science_has_not_run_today": "UPDATE operational_daily_budget SET attempts=0",
                 "science_reservation_open": "UPDATE operational_daily_budget SET owner='x'",
                 "interest_run_active": "INSERT INTO interest_runs_v1 VALUES('i','2026-12-28','a','2026-12-28T09:30:00+00:00',NULL,NULL)"}
        for reason, change in cases.items():
            with self.subTest(reason):
                self.setUp()
                with closing(sqlite3.connect(self.path)) as db, db:
                    db.execute(change)
                self.assertIsNone(self.open())
                self.assertEqual(self.reasons, [reason])

    def test_it_only_runs_on_the_approved_days_and_not_near_midnight(self):
        self.clock(date(2027, 1, 6))
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["outside_the_approved_days"])
        self.clock(DAY, hour=22)
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["too_late_today"])

    def test_a_suspended_provider_stops_the_trial(self):
        with patch("paper_scout.provider_suspension.suspended", lambda p: p == "openrouter"):
            self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["provider_suspended"])

    def test_a_repeat_is_the_same_request_on_a_later_day(self):
        first = Provider(self.context)
        self.cycle(first)
        self.assertEqual(len(first.sent), 6)
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["nothing_pending"])
        tomorrow = DAY + timedelta(days=1)
        self.production(tomorrow)
        self.clock(tomorrow)
        again = Provider(self.context)
        self.cycle(again)
        self.assertEqual(len(again.sent), 2)
        self.assertLessEqual(set(again.sent), set(first.sent))
        self.assertIsNone(self.open())

    def test_deepseek_reads_at_most_ten_papers_a_day(self):
        self.plan["cases"] = [dict(self.plan["cases"][1], case=f"G{i:02d}") for i in range(1, 13)]
        self.contexts = {c["case"]: (self.context, self.coverage, "raw") for c in self.plan["cases"]}
        provider = Provider(self.context)
        self.cycle(provider)
        self.assertEqual([p for p, _ in provider.sent].count("openrouter"), 10)
        self.assertEqual([p for p, _ in provider.sent].count("google"), 12)
        self.assertIsNone(self.open())


class IdentityTests(TrialCase):
    def test_a_changed_request_is_refused(self):
        owner = self.open()
        self.coverage["added"] = 1
        provider = Provider(self.context)
        with self.assertRaisesRegex(ValueError, "differs from the frozen"):
            trial.Runner(self.path, owner, self.plan, provider).run(self.contexts)
        self.assertEqual(provider.sent, [])

    def test_one_retry_in_a_later_run_and_then_no_more(self):
        self.plan["cases"] = self.plan["cases"][1:2]
        first, second = (Provider(self.context, ["not json", "not json"]) for _ in range(2))
        self.cycle(first)
        self.cycle(second)
        self.assertEqual([p for p, _ in first.sent + second.sent], ["google", "openrouter"] * 2)
        self.assertIn(form.RETRY.split(".")[0], json.loads(second.sent[0][1])["messages"][0]["content"])
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["nothing_pending"])

    def test_a_transport_failure_resends_the_same_bytes_and_other_failures_do_not(self):
        self.plan["cases"] = self.plan["cases"][1:2]
        first, second = Provider(self.context, [HTTPError("u", 503, "busy", {}, None), HTTPError("u", 400, "bad", {}, None)]), Provider(self.context)
        self.cycle(first)
        self.cycle(second)
        self.assertEqual(second.sent, first.sent[:1])
        rows = self.rows("SELECT provider,attempt,status,detail,debit=maximum FROM gate_trial_calls_v1 ORDER BY provider,attempt")
        self.assertEqual([r[:4] for r in rows], [("google", 1, "failed", "http_503"), ("google", 2, "answered", None),
                                                 ("openrouter", 1, "failed", "http_400")])
        self.assertEqual([r[4] for r in rows], [1, 0, 1])

    def test_a_lost_run_after_a_failure_never_leads_to_a_third_request(self):
        self.plan["cases"] = self.plan["cases"][1:2]
        busy = HTTPError("u", 503, "busy", {}, None)
        self.cycle(Provider(self.context, [busy, busy]))
        saved = self.path.read_bytes()
        owner = self.open()
        opened = self.path.read_bytes()
        trial.Runner(self.path, owner, self.plan, Provider(self.context)).run(self.contexts)
        self.path.write_bytes(opened)   # The second run dies before it can save.
        self.assertNotEqual(saved, opened)
        tomorrow = DAY + timedelta(days=1)
        self.production(tomorrow)
        self.clock(tomorrow)
        self.assertIsNone(self.open())
        self.assertEqual(self.reasons, ["nothing_pending"])

    def test_a_lost_run_plans_no_more_than_it_can_pay(self):
        self.plan["cases"] = [dict(self.plan["cases"][1], case=f"G{i:02d}") for i in range(1, 61)]
        self.open()
        planned = json.loads(self.rows("SELECT planned FROM gate_trial_runs_v1")[0][0])
        self.assertEqual([p[0] for p in planned].count("primary"), trial.GOOGLE_PER_RUN)

    def test_a_refused_key_stops_that_provider_at_once(self):
        provider = Provider(self.context, [HTTPError("u", 403, "no", {}, None)])
        runner = self.cycle(provider)
        self.assertEqual(runner.stopped, dict(google="provider_unavailable"))
        self.assertEqual([p for p, _ in provider.sent].count("google"), 1)

    def test_the_frozen_files_have_not_changed(self):
        plan = trial.manifest()
        self.assertTrue(plan["cases"])
        frozen = json.loads((trial.HERE / "FROZEN.json").read_text())["files"]
        self.assertEqual(set(frozen), {p.name for p in trial.HERE.iterdir() if p.is_file()} - sample.UNFROZEN)
        with patch.object(trial, "sha256", lambda raw: sha256(raw + b" ")), self.assertRaisesRegex(ValueError, "frozen file"):
            trial.manifest()

    def test_the_public_manifest_names_no_paper(self):
        text = (trial.HERE / "manifest.json").read_text()
        self.assertNotRegex(text, r"arxiv|doi|title|stratum|decision|pass|hold")
        for c in json.loads(text)["cases"]:
            self.assertEqual(set(c), {"case", "receipt", "repeat", "requests"})

    def test_the_order_depends_on_private_receipts_only(self):
        papers = [dict(receipt=str(i), stratum=s, context_id="same", decision="x", paper=f"{s}{i}")
                  for s in sample.QUOTA for i in range(40)]
        drawn = sample.draw(papers)
        self.assertEqual((len(drawn), sum(p["repeat"] for p in drawn)), (60, 10))
        self.assertEqual({s: sum(p["stratum"] == s for p in drawn) for s in sample.QUOTA}, {s: n for s, (n, _) in sample.QUOTA.items()})
        self.assertEqual(sample.draw(papers[::-1]), drawn)
        other = sample.draw([dict(p, receipt="x" + p["receipt"]) for p in papers])
        self.assertNotEqual([p["paper"] for p in other], [p["paper"] for p in drawn])

    def test_the_public_manifest_cannot_be_matched_with_public_data(self):
        """The site publishes context identifiers with titles, and a paper's text could rebuild its requests."""
        published = (ROOT / "docs/data/papers.json").read_text(encoding="utf-8")
        for case in json.loads((trial.HERE / "manifest.json").read_text())["cases"]:
            self.assertNotIn(case["receipt"], published)
        body = sample.wire(form.request("primary", self.context, self.coverage))
        tag = sample.tag("raw", body)
        self.assertEqual(tag, self.plan["cases"][0]["requests"]["primary-1"])
        self.assertNotIn(tag, (sha256(body).hexdigest(), sample.tag("other", body)))
        self.assertNotEqual(sample.receipt("raw"), sha256(b"raw").hexdigest())


class FormTests(TrialCase):
    def test_both_reviewers_get_the_same_questions_and_text(self):
        one, two = (form.request(r, self.context, self.coverage) for r in form.MODELS)
        self.assertEqual(one["messages"], two["messages"])
        self.assertEqual(one["response_format"], two["response_format"])
        self.assertNotRegex(json.dumps(one["messages"][1]), r'\\"(?:decision|promotion|stratum)\\":')

    def test_an_answer_needs_known_passages_where_it_accuses(self):
        good = answer(self.context)
        self.assertEqual(form.parse(json.dumps(good), self.context)["consistency"]["evidence_ids"],
                         [b.sequence for b in self.context.blocks[:2]])
        one = good["scorer"]["evidence_ids"]
        effect = dict({n: "" for n in form.NUMBERS}, claim="c", says="difference", stated_as="fact", spread_kind="none",
                      paired="not_stated", own_numbers="oppose", evidence_ids=[])
        wrong = {"schema": [dict(extra=1), dict(overall=dict(answer="fine", note=""))],
                 "identity": [dict(context_id="other")],
                 "unknown_passage": [dict(scorer=dict(answer="objective", note="", evidence_ids=["B9999"]))],
                 "missing_passage": [
                     dict(consistency=dict(answer="contradicted", note="", evidence_ids=one)),
                     dict(consistency=dict(answer="contradicted", note="", evidence_ids=one * 2)),
                     dict(selection=dict(answer="denied_or_hidden", note="", evidence_ids=one)),
                     dict(support=dict(answer="fails_in_part", note="", evidence_ids=[])),
                     dict(scorer=dict(answer="model", note="", evidence_ids=[])),
                     dict(reasons=[dict(kind="proof_gap", note="", evidence_ids=[])]),
                     dict(effects=[effect]),
                     dict(reuse=dict(good["reuse"], signal_reuse="materially_reused"))]}
        for code, changes in wrong.items():
            for change in changes:
                with self.subTest(change), self.assertRaisesRegex(form.FormError, code):
                    form.parse(json.dumps(good | change), self.context)


class HoldTests(TrialCase):
    def test_the_hold_lasts_seven_days_or_until_every_answer_arrived(self):
        self.assertEqual((trial_hold.DAYS[1] - trial_hold.DAYS[0]).days, 6)
        self.assertEqual(trial_hold.usd(self.path, DAY), trial_hold.USD)
        self.assertEqual(trial_hold.usd(self.path, date(2026, 12, 27)), 0)
        self.assertEqual(trial_hold.usd(self.path, date(2027, 1, 4)), 0)
        self.assertEqual(trial_hold.usd(self.path.with_name("missing"), DAY), 0)
        self.cycle(Provider(self.context))
        self.assertEqual(trial_hold.usd(self.path, DAY), trial_hold.USD)
        with patch.object(trial_hold, "ANSWERS", 3):
            self.assertEqual(trial_hold.usd(self.path, DAY), 0)


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.flow = yaml.safe_load(WORKFLOW.read_text())
        self.steps = {s.get("name"): s for s in self.flow["jobs"]["read"]["steps"]}

    def test_it_shares_the_one_state_lock_and_can_write_nothing_public(self):
        other = yaml.safe_load((WORKFLOW.parent / "interest-history.yml").read_text())
        self.assertEqual(self.flow["concurrency"], other["concurrency"])
        self.assertEqual(self.flow["permissions"], dict(contents="read"))
        self.assertNotRegex(WORKFLOW.read_text(), r"git push|upload-artifact|deploy-pages|OPENAI")

    def test_the_hold_is_saved_before_a_key_can_spend(self):
        names = list(self.steps)
        order = ["Restore private state", "Hold money that production left", "Save the hold before any request",
                 "Ask the frozen questions", "Return the unused money and save every receipt"]
        self.assertEqual(sorted(order, key=names.index), order)
        self.assertEqual(self.steps[order[3]]["if"], "steps.checkpoint.outcome == 'success'")
        self.assertEqual(self.steps[order[4]]["if"], "always() && steps.checkpoint.outcome == 'success'")
        self.assertEqual([n for n, s in self.steps.items() if "GEMINI_API_KEY" in s.get("env", {})], [order[3]])
        self.assertLess(trial.LIFETIME, timedelta(minutes=self.flow["jobs"]["read"]["timeout-minutes"] - 10))
        self.assertIn(str(trial.LAST), WORKFLOW.read_text())

    def test_production_never_imports_the_experiment(self):
        for path in (ROOT / "paper_scout").rglob("*.py"):
            self.assertNotRegex(path.read_text(encoding="utf-8"), r"experiments[./]gate_trial(?! ?\))|from experiments", str(path))


if __name__ == "__main__":
    unittest.main()
