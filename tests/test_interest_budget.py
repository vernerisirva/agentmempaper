"""The interest feed's share. Synthetic ledgers only, no provider is ever contacted."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from paper_scout import daily_budget, interest_budget as lane, provider_budget, provider_suspension, review_capacity
from paper_scout.experiment_allocation import check
from paper_scout.operational_preflight import CostCeilingExceeded, RunBudget
from paper_scout.provider_budget import LIMIT, ProviderLedger, USD

DAY = date(2026, 12, 24)
MORNING = datetime(2026, 12, 24, 7, tzinfo=UTC)
USAGE = dict(prompt_tokens=9000, completion_tokens=1500, total_tokens=11000)


def request(size=20000, output=4096):
    return dict(model=lane.MODEL, max_tokens=output,
                messages=[dict(role=r, content="x" * size) for r in ("system", "user")])


class LaneTests(unittest.TestCase):
    def setUp(self):
        self.path = Path(self.enterContext(tempfile.TemporaryDirectory())) / "private.sqlite3"
        self.moment = MORNING
        self.enterContext(patch.object(lane, "now", lambda: self.moment))
        self.enterContext(patch.object(daily_budget, "utc_day", lambda: self.moment.date()))
        daily_budget.reserve_day(self.path, DAY - timedelta(days=3), needs_router=False)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("DELETE FROM operational_daily_budget")

    def sql(self, query, *args):
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute(query, args).fetchall()

    def used(self, day=DAY):
        with closing(sqlite3.connect(self.path)) as db:
            return provider_budget._totals(db, day).get("google", 0)

    def science(self, amount, *, basis="estimated", settled=True, day=DAY):
        """One scientific Google charge, written as ProviderLedger records it."""
        with closing(sqlite3.connect(self.path)) as db, db:
            lane._tables(db)
            db.execute("INSERT INTO operational_provider_calls VALUES(?,?,?,'google',?,?,4096,0,?,?,?)",
                       (f"science-{amount}-{day}-{basis}", "walk", str(day), lane.MODEL, amount,
                        str(day) if settled else None, amount if settled else None, basis))

    def test_hard_limits_are_unchanged(self):
        self.assertEqual(LIMIT["google"], 10 * USD)
        self.assertEqual(LIMIT["openrouter"], 3 * USD)
        self.assertEqual({p: provider_budget.allowance(p) for p in LIMIT},
                         dict(google=10 * USD, openai=0, openrouter=3 * USD))
        self.assertEqual(sum(map(provider_budget.allowance, LIMIT)), 13 * USD)
        self.assertLessEqual(lane.FEED + lane.SCIENCE + lane.RECOVERY, LIMIT["google"])
        self.assertEqual(lane.FEED, 5 * USD // 2)   # The history shares this. It adds nothing.

    def test_the_larger_share_lasts_from_26_to_30_december_and_ends_by_itself(self):
        days = {DAY + timedelta(days=n): lane.share(DAY + timedelta(days=n)) for n in range(-30, 400)}
        raised = [d for d, amount in days.items() if amount != 5 * USD // 2]
        self.assertEqual(raised, [date(2026, 12, d) for d in (26, 27, 28, 29, 30)])
        self.assertEqual({days[d] for d in raised}, {4 * USD})
        # Both reserves still fit beside it under Google's unchanged limit.
        self.assertLessEqual(max(days.values()) + lane.SCIENCE + lane.RECOVERY, LIMIT["google"])

    def test_each_day_holds_its_own_share(self):
        for day, share in ((25, 2.5), (26, 4), (30, 4), (31, 2.5)):
            self.moment = MORNING.replace(day=day)
            lane.InterestLedger(self.path, lane.open_run(self.path)).close()   # what is unused does not carry over
            lane.open_run(self.path)
            self.assertEqual(self.used(self.moment.date()), share * USD, day)
            self.sql("DELETE FROM interest_runs_v1")

    def test_science_and_recovery_come_before_the_larger_share(self):
        self.moment = MORNING.replace(day=28)
        day = self.moment.date()
        self.science(6 * USD, day=day)
        lane.open_run(self.path)
        self.assertEqual(self.used(day), LIMIT["google"] - lane.RECOVERY)   # 3.50, not 4.00
        self.assertEqual(provider_budget.allowance("openai"), 0)

    def test_the_larger_share_cannot_be_spent_after_30_december(self):
        self.moment = MORNING.replace(day=30, hour=23, minute=30)
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        for day in (30, 31):   # The hold counts on both days, so it is no larger than the smaller share.
            self.assertEqual(self.used(date(2026, 12, day)), lane.FEED)
        self.moment = MORNING.replace(day=31, hour=0, minute=1)
        with self.assertRaisesRegex(CostCeilingExceeded, "interest_run_expired"):
            ledger.reserve("a", request())
        self.moment = MORNING.replace(day=31)
        reasons = []
        self.assertIsNone(lane.open_run(self.path, reasons=reasons))   # interrupted: its hold counts on both days
        self.assertEqual(reasons, ["interest_share_unavailable"])

    def test_a_run_holds_its_whole_share_before_the_first_request(self):
        self.assertTrue(lane.open_run(self.path))
        self.assertEqual(self.used(), lane.FEED)
        # Nothing is left open, so the charge cannot follow the ledger into later days.
        self.assertFalse(self.sql("SELECT 1 FROM operational_provider_calls WHERE debit IS NULL"))

    def test_only_an_answer_that_reports_the_half_price_is_charged_half(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        full = ledger.reserve("full", request()) and ledger.settle("full", USAGE)
        flex = request() | dict(service_tier=lane.FLEX)
        self.assertEqual(ledger.reserve("half", flex), ledger.reserve("silent", request()))   # held at the full price
        self.assertEqual(ledger.settle("half", USAGE, tier="flex"), -(-full // 2))
        self.assertEqual(ledger.settle("silent", USAGE, tier="None"), full)
        maximum = ledger.reserve("standard", flex)
        self.assertEqual(ledger.settle("standard", USAGE, tier="standard"), full)
        ledger.reserve("refused", flex)
        self.assertEqual(ledger.settle("refused", {}, tier="flex"), maximum)   # no usage, so no discount
        with self.assertRaisesRegex(CostCeilingExceeded, "unexpected_tier"):
            ledger.reserve("priority", request() | dict(service_tier="priority"))

    def test_total_never_exceeds_the_hold_and_unused_money_returns(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        maximum = ledger.reserve("a", request())
        self.assertEqual(self.used(), lane.FEED)
        debit = ledger.settle("a", USAGE)
        self.assertLess(debit, maximum)
        self.assertEqual(self.used(), lane.FEED)
        self.assertEqual(ledger.remaining(), lane.FEED - debit)
        self.assertEqual(ledger.close(), debit)
        self.assertEqual(self.used(), debit)
        with self.assertRaises(ValueError):
            ledger.reserve("b", request())

    def test_parallel_requests_stop_at_the_share(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        maximum, _ = provider_budget.bound("google", request(100000), DAY)
        def send(i):
            try:
                ledger.reserve(str(i), request(100000))
                return 1
            except CostCeilingExceeded:
                return 0
        with ThreadPoolExecutor(6) as pool:
            sent = sum(pool.map(send, range(lane.FEED // maximum + 6)))
        self.assertEqual(sent, lane.FEED // maximum)
        self.assertEqual(self.used(), lane.FEED)

    def test_money_can_be_kept_for_later_steps(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        with self.assertRaisesRegex(CostCeilingExceeded, "interest_share_exhausted"):
            ledger.reserve("a", request(), keep=lane.FEED)
        ledger.reserve("a", request(), keep=lane.FEED // 2)

    def test_unknown_cost_stays_at_its_maximum(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        maximum = ledger.reserve("a", request())
        self.assertEqual(ledger.settle("a", {}), maximum)
        ledger.reserve("b", request())
        self.assertEqual(ledger.close(), 2 * maximum)   # never settled, still charged
        self.assertFalse(self.sql("SELECT 1 FROM operational_provider_calls WHERE debit IS NULL"))

    def test_unsent_request_costs_nothing(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        ledger.reserve("a", request())
        self.assertEqual(ledger.settle("a", {}, unsent=True), 0)
        self.assertEqual(ledger.close(), 0)

    def test_science_keeps_its_share(self):
        self.science(3 * USD)
        lane.open_run(self.path)
        # 3.00 spent and 1.50 still reserved for science, 0.50 for recovery.
        self.assertEqual(self.used(), 3 * USD + lane.FEED)
        self.assertLessEqual(self.used() + lane.SCIENCE - 3 * USD + lane.RECOVERY, LIMIT["google"])

    def test_a_large_scientific_day_shrinks_the_feed_and_never_the_limit(self):
        self.science(8 * USD)
        lane.open_run(self.path)
        self.assertEqual(self.used(), LIMIT["google"] - lane.RECOVERY)
        reasons = []
        self.sql("DELETE FROM interest_runs_v1")
        self.science(USD // 2)
        self.assertIsNone(lane.open_run(self.path, reasons=reasons))
        self.assertEqual(reasons, ["interest_share_unavailable"])

    def test_an_open_scientific_hold_counts_but_does_not_block_the_feed(self):
        owner = daily_budget.reserve_day(self.path, DAY, ["arxiv:1"])
        daily_budget.start_day(self.path, DAY, owner)
        self.science(USD, basis="pending", settled=False)
        self.assertTrue(lane.open_run(self.path))
        self.assertEqual(self.used(), USD + lane.FEED)

    def test_an_interrupted_feed_does_not_block_science_or_the_next_morning(self):
        lane.InterestLedger(self.path, lane.open_run(self.path)).reserve("lost", request())
        reasons = []
        self.assertIsNone(lane.open_run(self.path, reasons=reasons))
        self.assertEqual(reasons, ["interest_run_active"])
        # Science can still claim the day, and the ledger still counts the feed's hold.
        owner = daily_budget.reserve_day(self.path, DAY, ["arxiv:1"])
        daily_budget.start_day(self.path, DAY, owner)
        ledger = ProviderLedger(self.path, DAY, owner)
        report = ledger.report(RunBudget(prior_daily_spend_usd=0))["providers"]["google"]
        self.assertEqual((report["used_usd"], report["run_usd"]), (2.5, 0))
        self.moment += timedelta(days=1)
        self.assertTrue(lane.open_run(self.path))
        self.assertEqual(self.used(self.moment.date()), lane.FEED)
        self.assertEqual(self.used(), lane.FEED)
        self.assertEqual(self.sql("SELECT outcome FROM interest_runs_v1 ORDER BY opened"), [("interrupted",), (None,)])

    def test_the_same_day_cannot_be_spent_twice_after_an_interruption(self):
        lane.open_run(self.path)
        self.moment += timedelta(hours=2)
        reasons = []
        self.assertIsNone(lane.open_run(self.path, reasons=reasons))
        self.assertEqual(reasons, ["interest_share_unavailable"])

    def test_a_second_run_uses_only_what_the_first_left(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        ledger.reserve("a", request())
        spent = ledger.settle("a", USAGE)
        ledger.close()
        lane.open_run(self.path)
        self.assertEqual(self.used(), lane.FEED)
        self.assertEqual(self.sql("SELECT debit FROM operational_provider_calls WHERE basis='reserved'"),
                         [(lane.FEED - spent,)])

    def test_expiry_and_midnight_stop_new_requests(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        self.moment += lane.LIFETIME
        with self.assertRaisesRegex(CostCeilingExceeded, "interest_run_expired"):
            ledger.reserve("a", request())

    def test_a_hold_that_can_cross_midnight_counts_on_both_days(self):
        self.moment = datetime(2026, 12, 24, 23, 30, tzinfo=UTC)
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        self.assertEqual(self.used(DAY + timedelta(days=1)), lane.FEED)
        self.moment += timedelta(minutes=31)
        with self.assertRaisesRegex(CostCeilingExceeded, "interest_run_expired"):
            ledger.reserve("a", request())

    def test_wrong_billing_model_closes_the_provider(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        ledger.reserve("a", request())
        with self.assertRaises(CostCeilingExceeded):
            ledger.settle("a", USAGE, wrong_model=True)
        with self.assertRaisesRegex(CostCeilingExceeded, "google_disputed"):
            ledger.reserve("b", request())
        ledger.close()
        self.assertEqual(self.used(), LIMIT["google"])
        self.assertIsNone(lane.open_run(self.path))

    def test_only_the_reviewed_model_and_bounded_text_requests(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        for change in (dict(model="gemini-latest"), dict(tools=[]), dict(max_tokens=4097), dict(messages=[])):
            with self.assertRaises(CostCeilingExceeded):
                ledger.reserve("a", request() | change)
        with patch.object(provider_suspension, "SUSPENDED", frozenset({"google"})):
            with self.assertRaisesRegex(CostCeilingExceeded, "google_suspended"):
                ledger.reserve("a", request())
            self.assertIsNone(lane.open_run(self.path))

    def test_a_stale_price_table_stops_the_run_before_anything_is_held(self):
        last = provider_budget.EXPIRES["google"]
        self.moment = datetime(last.year, last.month, last.day, 7, tzinfo=UTC) + timedelta(days=1)
        with self.assertRaises(CostCeilingExceeded):
            lane.open_run(self.path)
        self.assertFalse(self.sql("SELECT 1 FROM sqlite_master WHERE name='interest_runs_v1'"))

    def test_a_missing_ledger_is_refused(self):
        reasons = []
        self.assertIsNone(lane.open_run(self.path.with_name("other.sqlite3"), reasons=reasons))
        self.assertEqual(reasons, ["private_ledger_missing"])

    def test_requests_in_flight_at_a_crash_never_reach_a_later_day(self):
        """No later feed run is needed to release them."""
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        for i in range(4):
            ledger.reserve(str(i), request(100000))
        self.assertEqual(self.used(), lane.FEED)
        for days in (1, 2, 30):
            self.assertEqual(self.used(DAY + timedelta(days=days)), 0)
        self.moment += timedelta(days=1)
        lane.open_run(self.path)
        self.assertEqual(self.used(), lane.FEED)

    def test_a_request_sent_just_before_expiry_is_charged_on_both_possible_days(self):
        self.moment = datetime(2026, 12, 24, 22, 59, tzinfo=UTC)
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        self.moment = datetime(2026, 12, 24, 23, 58, tzinfo=UTC)
        ledger.reserve("late", request())
        self.assertEqual(self.used(DAY + timedelta(days=1)), lane.FEED)

    def test_a_hold_carried_past_midnight_uses_the_next_days_share(self):
        self.moment = datetime(2026, 12, 24, 23, 30, tzinfo=UTC)
        lane.open_run(self.path)
        self.moment += timedelta(minutes=75)
        self.assertIsNone(lane.open_run(self.path))
        self.assertEqual(self.used(self.moment.date()), lane.FEED)

    def test_openrouter_above_its_share_is_not_given_to_the_feed(self):
        self.science(8 * USD)
        owner = daily_budget.reserve_day(self.path, DAY, needs_router=False)
        daily_budget.start_day(self.path, DAY, owner)
        self.sql("UPDATE operational_daily_budget SET spent=3.75")
        lane.open_run(self.path)
        self.assertEqual(self.used() + 3.75 * USD, 13 * USD)

    def test_a_late_dispute_still_closes_the_provider(self):
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        maximum = ledger.reserve("a", request())
        ledger.reserve("b", request())
        self.moment += timedelta(hours=2)
        lane.open_run(self.path)
        self.assertEqual(ledger.settle("b", USAGE), maximum)  # the closed run keeps the full charge
        with self.assertRaises(CostCeilingExceeded):
            ledger.settle("a", USAGE, wrong_model=True)
        self.assertEqual(self.used(DAY + timedelta(days=5)), LIMIT["google"])

    def test_feed_requests_use_no_experiment_or_paper_slots(self):
        """Nor do they count as science, which would release the reserve for it."""
        ledger = lane.InterestLedger(self.path, lane.open_run(self.path))
        for i in range(5):
            ledger.reserve(str(i), request())
            ledger.settle(str(i), USAGE)
        ledger.close()
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(daily_budget.benchmark_attempts(db, DAY), 0)
            spare = LIMIT["google"] - 6 * USD - USD // 2 - 5 * USD // 4
            check(db, DAY, 0, "google", spare)
            with self.assertRaises(CostCeilingExceeded):
                check(db, DAY, 0, "google", spare + 1)
            tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master")}
            measured = review_capacity.measure(db, tables, DAY, set())
        self.assertEqual(set(measured["direct"]), {"interest"})
        self.assertEqual(measured["direct"]["interest"]["google"]["calls"], 5)
        self.assertIn("Interest feed", review_capacity.render(measured))


if __name__ == "__main__":
    unittest.main()
