"""The passage from 2026 to 2027 and to the day the reviewed prices run out. Nothing is sent."""
from contextlib import closing, redirect_stdout
from datetime import UTC, date, datetime, timedelta
import io
import json
import os
from pathlib import Path
import sqlite3
from unittest.mock import Mock, patch

from paper_scout import daily_budget, daily_run, expiry, interest_budget, interest_run, provider_budget
from paper_scout.config import TRACK_SITES
from paper_scout.coverage import observed_days, publish
from paper_scout.history import SCHEMA, plan_days, recover
from paper_scout.models import ClassificationResult, PaperCandidate, SourceFetchResult
from paper_scout.monitor import discovery_routes
from paper_scout.operational_preflight import CostCeilingExceeded
from paper_scout.provider_budget import EXPIRES, LIMIT, TRUSTED_DAYS, USD, VERIFIED, ProviderLedger, prices
from paper_scout.state import PaperStore
from test_interest_run import FakeGemini, FeedCase, paper

FLASH = "gemini-3.8-flash"
OLD, NEW = (750, 3750), (1500, 7500)
LAST = EXPIRES["google"]
DAY = timedelta(days=1)


def scan(day, checked, complete=True):
    """One rolling listing as the daily report records it."""
    return dict(run_id=f"{checked}-{day}", attempt=1, as_of_utc=f"{checked}T06:00:00Z", arxiv_days=[dict(
        route=str(day), retrieved_unique=300, available=300, screened=300, raw=300, relevant_unique=90,
        incomplete=not complete)])


class PriceTests(FeedCase):
    def test_price_and_share_change_on_their_own_days(self):
        for day, rate, share in ((date(2026, 12, 30), OLD, 4), (date(2026, 12, 31), NEW, 2.5), (date(2027, 1, 1), NEW, 2.5),
                                 (date(2027, 1, 2), NEW, 2.5), (date(2027, 1, 31), NEW, 2.5), (date(2027, 2, 1), NEW, 2.5),
                                 (LAST, NEW, 2.5)):
            with self.subTest(day):
                self.assertEqual(prices("google", FLASH, day), rate)
                self.assertEqual(interest_budget.share(day), share * USD)

    def test_a_price_is_trusted_for_a_limited_time_after_a_person_checked_it(self):
        for provider, last in EXPIRES.items():
            self.assertLessEqual(last - VERIFIED[provider], timedelta(days=TRUSTED_DAYS))
        self.assertLessEqual(TRUSTED_DAYS, 90)
        for day in (LAST + DAY, date(2027, 12, 31), date(2030, 1, 1)):
            with self.assertRaisesRegex(CostCeilingExceeded, "google_price_unavailable"):
                prices("google", FLASH, day)

    def test_a_hold_that_can_cross_into_31_december_fits_the_smaller_share(self):
        self.moment = datetime(2026, 12, 30, 23, 20, tzinfo=UTC)
        ledger = interest_budget.InterestLedger(self.path, interest_budget.open_run(self.path))
        self.assertEqual(ledger.remaining(), 5 * USD // 2)

    def test_science_keeps_its_ceiling_on_every_boundary_day_and_stops_when_the_price_expires(self):
        payload = dict(model=FLASH, max_tokens=4096, messages=[dict(role=r, content="x" * 150_000) for r in ("system", "user")])
        usage = dict(prompt_tokens=60_000, completion_tokens=2_000, total_tokens=62_000, reasoning_tokens=500)
        spent = {}
        for day in (date(2026, 12, 30), date(2026, 12, 31), date(2027, 1, 1), date(2027, 2, 1), LAST, LAST + DAY):
            self.moment = datetime(day.year, day.month, day.day, 6, tzinfo=UTC)
            owner = daily_budget.reserve_day(self.path, day, needs_router=False)
            daily_budget.start_day(self.path, day, owner)
            ledger, calls = ProviderLedger(self.path, day, owner), 0
            try:
                while True:
                    ledger.reserve(f"{day}-{calls}", "google", payload)
                    ledger.settle(f"{day}-{calls}", usage)
                    calls += 1
            except CostCeilingExceeded as exc:
                reason = str(exc)
            with closing(sqlite3.connect(self.path)) as db:
                spent[day] = calls, provider_budget._totals(db, day).get("google", 0), reason
            daily_budget.settle_day(self.path, day, owner, 0, 0, day, attempts=1)
        cost = {d: total / calls for d, (calls, total, _) in spent.items() if calls}
        self.assertEqual({d: c / cost[date(2026, 12, 30)] for d, c in cost.items()},
                         {date(2026, 12, 30): 1, date(2026, 12, 31): 2, date(2027, 1, 1): 2, date(2027, 2, 1): 2, LAST: 2})
        self.assertTrue(all(total <= LIMIT["google"] for _, total, _ in spent.values()))
        self.assertEqual(spent[LAST + DAY], (0, 0, "google_price_unavailable"))

    def test_a_costly_science_day_leaves_the_list_less_than_its_share(self):
        """Science runs first. At the 2027 price its busiest days leave part of the $2.50 only."""
        for n, (science, left) in enumerate(((3, 2.5), (5, 2.5), (7, 2.5), (8.26, 1.24), (8.82, .68), (9.5, 0))):
            day = date(2027, 1, 1) + n * DAY
            with closing(sqlite3.connect(self.path)) as db, db:
                interest_budget._tables(db)
                db.execute("INSERT INTO operational_provider_calls VALUES(?,'science',?,'google',?,?,4096,0,?,?,'estimated')",
                           (f"science-{n}", str(day), FLASH, round(science * USD), str(day), round(science * USD)))
                self.assertAlmostEqual(interest_budget.headroom(db, day) / USD, left)

    def test_the_reading_list_is_made_on_every_boundary_day_until_the_price_expires(self):
        for day in (date(2026, 12, 30), date(2026, 12, 31), date(2027, 1, 1), date(2027, 1, 2), date(2027, 1, 31),
                    date(2027, 2, 1), LAST):
            self.moment = datetime(day.year, day.month, day.day, 6, 45, tzinfo=UTC)
            covered = self.intake(*(paper(day.toordinal() % 1000 * 10 + n, title=f"Study {day.toordinal() * 10 + n} of agents",
                                          day=day - DAY) for n in range(8)))
            self.assertEqual([d["day"] for d in covered["days"]], [str(day - i * DAY) for i in (4, 3, 2, 1, 0)])
            self.assertGreater(self.score(FakeGemini())["listed"], 0, day)
            self.assertTrue(all(p["text"] for p in self.feed(day)[:1]))
        self.moment += DAY
        with self.assertRaisesRegex(CostCeilingExceeded, "google_price_unavailable"):
            interest_budget.open_run(self.path)
        with patch.dict(os.environ, {"PAPER_SCOUT_STARTED_BY": ""}), redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
            interest_run.main(["open", "--root", str(self.root)])   # a red run, so the owner hears about it


class DiscoveryTests(FeedCase):
    def test_listing_windows_cross_the_year(self):
        config = dict(hf_limit=1, arxiv_limit=1, arxiv_pages_per_day=1, target_queries=[], scholarly_limit=1)
        for end in (date(2026, 12, 31), date(2027, 1, 1), date(2027, 1, 2), date(2027, 2, 1)):
            days = [route for source, route, _ in discovery_routes(end, 7, config) if source == "arxiv"]
            self.assertEqual(days, [str(end - i * DAY) for i in range(7)])

    def test_the_normal_start_exists_once_on_every_boundary_day(self):
        now, targets = datetime(2026, 12, 29, 12, tzinfo=UTC), []
        while now < datetime(2027, 2, 2, tzinfo=UTC):
            now = daily_run.next_target(now)
            targets.append(now)
        self.assertEqual([t.date() for t in targets], [date(2026, 12, 30) + i * DAY for i in range(35)])
        self.assertEqual({t.time().isoformat() for t in targets}, {"05:30:00"})

    def test_a_missed_date_of_2027_and_the_sweep_of_2026_share_each_run(self):
        with closing(sqlite3.connect(self.path)) as db:
            db.executescript(SCHEMA)
            db.execute("INSERT INTO arxiv_scan_days VALUES('2026-09-10','2026-12-30',1,1,0,0,0,0,NULL)")
            listed = {date(2026, 9, 11) + i * DAY for i in range(112)}   # verified while recent, to 31 December
            for today in (date(2026, 12, 30), date(2027, 1, 2), date(2027, 1, 30)):
                self.assertEqual(plan_days(db, today, 2, listed), [date(2026, 9, 9), date(2026, 9, 8)])
            # 1 January leaves the 30-day window on 31 January. No listing had verified it.
            for today in (date(2027, 1, 31), date(2027, 2, 1), date(2027, 6, 1)):
                self.assertEqual(plan_days(db, today, 2, listed | {date(2027, 1, 2) + i * DAY for i in range(200)}),
                                 [date(2026, 9, 9), date(2027, 1, 1)])
            self.assertEqual(plan_days(db, date(2027, 2, 1), 2, listed | {date(2027, 1, 1), date(2027, 1, 2)}),
                             [date(2026, 9, 9), date(2026, 9, 8)])
            # A date that keeps failing holds one slot, never the sweep or another missed date.
            db.execute("INSERT INTO arxiv_scan_days VALUES('2027-01-01','2027-01-31',9,0,900,250,NULL,NULL,'http')")
            self.assertEqual(plan_days(db, date(2027, 2, 2), 2, listed | {date(2027, 1, 3)}), [date(2026, 9, 9), date(2027, 1, 2)])
            self.assertEqual(plan_days(db, date(2027, 2, 27), 2, listed)[1], date(2027, 1, 28))   # still waiting, so missed ones go on
            self.assertEqual(plan_days(db, date(2027, 2, 28), 2, listed), [date(2026, 9, 9), date(2027, 1, 1)])   # four weeks later
            self.assertEqual(plan_days(db, date(2027, 2, 1), 2, listed | {date(2027, 1, 2)}), [date(2026, 9, 9), date(2027, 1, 1)])

    def test_recovery_stores_a_missed_date_of_2027(self):
        paths = {t: self.root / f"{t}.sqlite3" for t in TRACK_SITES}
        for path in paths.values():
            PaperStore(path)
        found = PaperCandidate("Agents that learn after the new year", ["A"], "Findings.", "arxiv", "2701.00001",
                               arxiv_id="2701.00001", published_date="2027-01-01", updated_date="2027-01-01",
                               publication_date_precision="day", url="https://arxiv.org/abs/2701.00001v1")
        fetcher = Mock()
        fetcher.submission_day.side_effect = lambda day, *_: SourceFetchResult(
            int(day == date(2027, 1, 1)), [found] if day == date(2027, 1, 1) else [], available=int(day == date(2027, 1, 1)))
        fetcher.revisions.return_value = SourceFetchResult(0, [])
        screen = Mock()
        screen.classify.return_value = ClassificationResult(96, "relevant", "topic", ["Agentic AI"], classifier="research")
        report = recover(paths, 1, observed=datetime(2027, 1, 31, 20, tzinfo=UTC), fetcher=fetcher, screen=screen)
        self.assertEqual([(d["day"], d["complete"], d["added"]) for d in report["days"]], [("2027-01-01", True, 1)])


class PublicationTests(FeedCase):
    def page(self, today, reports=()):
        folder = self.root / "reports/paper_scout"
        folder.mkdir(parents=True, exist_ok=True)
        for i, report in enumerate(reports):
            (folder / f"discovery-flow-{i}.json").write_text(json.dumps(report))
        with patch("paper_scout.coverage.Path", side_effect=lambda *a: folder if a == ("reports/paper_scout",) else Path(*a)):
            publish(self.root, [], self.path, today, "", False)
        return (self.root / "coverage.html").read_text(), json.loads((self.root / "data/coverage.json").read_text())

    def test_coverage_shows_both_years(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executescript(SCHEMA)
            db.execute("INSERT INTO arxiv_scan_days VALUES('2026-10-20','2026-12-25',1,1,491,491,166,110,NULL)")
        reports = [scan(date(2026, 12, 31), date(2027, 1, 8)), scan(date(2027, 1, 1), date(2027, 1, 8)),
                   scan(date(2027, 1, 2), date(2027, 1, 8), complete=False), scan(date(2025, 12, 31), date(2026, 1, 3))]
        self.assertEqual(set(observed_days(reports)), {"2026-12-31", "2027-01-01", "2027-01-02"})
        for today, months, first in ((date(2026, 12, 31), 12, "2026"), (date(2027, 1, 1), 13, "2027"),
                                     (date(2027, 1, 31), 13, "2027"), (date(2027, 2, 1), 14, "2027")):
            html, data = self.page(today, reports)
            self.assertEqual(len(data["months"]), months)
            self.assertEqual([(m["year"], m["month"]) for m in data["months"][:12]], [(2026, m) for m in range(1, 13)])
            self.assertEqual(data["months"][9]["added"], 110)
            self.assertTrue(html.index(f"<summary>{first}</summary>") <= html.index("<summary>2026</summary>"))
            self.assertIn('<th scope="row">October 2026</th>', html)
        self.assertEqual([data["months"][i]["scanned"] for i in (9, 11, 12, 13)], [1, 1, 1, 0])
        self.assertEqual(data["months"][12]["incomplete"], 1)

    def test_warnings_grow_louder_and_never_stop_a_page(self):
        def levels(day):
            return [n["level"] for n in expiry.notices(day)]
        self.assertEqual(levels(date(2026, 12, 30)), ["planned", "planned"])   # the price step and the end of the larger share
        for day in (date(2026, 12, 31), date(2027, 1, 1), date(2027, 2, 1), LAST - 31 * DAY):
            self.assertEqual(levels(day), [])
        self.assertEqual([levels(LAST - n * DAY) for n in (30, 8, 7, 0, -1, -300)], [["soon"]] * 2 + [["urgent"]] * 4)
        for day in (LAST - 30 * DAY, LAST, LAST + DAY):
            html, data = self.page(day)
            self.assertIn(f'<p class="notice {data["notices"][0]["level"]}">', html)
        summary, out = self.root / "summary.md", io.StringIO()
        with patch.dict(os.environ, {"GITHUB_STEP_SUMMARY": str(summary)}), patch.object(expiry, "datetime") as clock, \
                redirect_stdout(out):
            clock.now.return_value = datetime(LAST.year, LAST.month, LAST.day, 6, tzinfo=UTC)
            expiry.main()
        self.assertTrue(out.getvalue().startswith("::error::The Gemini prices"))
        self.assertIn("- The Gemini prices", summary.read_text())

    def alert(self, day, ends=""):
        with patch.dict(os.environ, {"GITHUB_STEP_SUMMARY": "", "PAPER_SCOUT_STATE_TOKEN_ENDS": ends}), \
                patch.object(expiry, "datetime") as clock, redirect_stdout(io.StringIO()) as out:
            clock.now.return_value = datetime(day.year, day.month, day.day, 9, tzinfo=UTC)
            return expiry.main(["--alert"]), out.getvalue()

    def test_the_separate_check_fails_only_when_a_person_is_needed(self):
        self.assertEqual(self.alert(date(2026, 12, 30))[0], 0)   # planned changes only
        monday = LAST - (LAST.weekday() + 14) * DAY
        self.assertEqual([self.alert(monday + n * DAY)[0] for n in range(7)], [1] + [0] * 6)
        self.assertEqual({self.alert(LAST - n * DAY)[0] for n in range(-3, 8)}, {1})
        self.assertIn("1 more day.", self.alert(LAST - DAY)[1])
        for ends, code in (("2027-01-10 08:00:00 UTC", 1), ("2027-02-20 08:00:00 +0100", 0), ("", 0), ("2026-12-01", 1)):
            code_seen, text = self.alert(date(2027, 1, 5), ends)
            self.assertEqual((code_seen, "PAPER_SCOUT_STATE_TOKEN" in text), (code, bool(code)))

    def test_a_new_provider_without_a_name_does_not_break_the_page(self):
        with patch.dict(EXPIRES, {"newcomer": date(2027, 1, 3)}), patch.dict(VERIFIED, {"newcomer": date(2026, 12, 1)}):
            self.assertIn("The newcomer prices", self.page(date(2027, 1, 1))[0])
