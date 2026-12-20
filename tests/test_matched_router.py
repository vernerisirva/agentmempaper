"""An offline route pair is a benchmark, never another science completion."""
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path
import sqlite3
import tempfile
import unittest

from paper_scout import daily_budget as daily, radar_metrics, provider_budget


class RouterPairs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "day.sqlite"
        self.day = date(2026, 12, 20)
        owner = daily.reserve_day(self.path, self.day)
        daily.start_day(self.path, self.day, owner)
        provider_budget.ProviderLedger(self.path, self.day, owner)
        daily.settle_day(self.path, self.day, owner, 0, 2.5, self.day, attempts=299)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("CREATE TABLE router_development_v1(day TEXT,debit INTEGER,maximum INTEGER)")
            db.execute("INSERT INTO router_development_v1 VALUES(?,NULL,200000000)", (str(self.day),))
            db.execute("UPDATE operational_daily_budget SET spent=2.7")

    def test_capacity_reserved_once_and_scientific_spend_unmodified(self):
        self.assertEqual(daily.attempts_used(self.path, self.day), 300)
        self.assertIsNone(daily.reserve_day(self.path, self.day))
        r = radar_metrics.costs(self.path, self.day, [
            dict(day=str(self.day),openrouter_reported_usd=2.5,dual=10,providers=dict(google=dict(calls=1)))])
        self.assertEqual(r["experimental_slots"], 1)
        self.assertEqual(r["providers"]["openrouter"]["remaining_usd"], .3)
        self.assertEqual(r["providers"]["openrouter"]["state"], "includes holds")

    def test_unreconciled_slot_is_never_released_on_timeout(self):
        tomorrow = self.day + timedelta(days=1)
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertEqual(daily.benchmark_attempts(db, tomorrow), 1)
            db.execute("UPDATE router_development_v1 SET debit=200000000")
            self.assertEqual(daily.benchmark_attempts(db, tomorrow), 0)
            self.assertEqual(daily.benchmark_attempts(db, self.day), 1)
            self.assertEqual(db.execute("SELECT scout_router FROM operational_provider_days").fetchone()[0],2.5)

    def test_unknown_cost_is_funded_once_on_the_next_date(self):
        day = self.day + timedelta(days=1)
        for _ in range(2):
            token = daily.reserve_day(self.path, day)
            start = daily.start_day(self.path, day, token)
            self.assertEqual(start, .2)
            daily.settle_day(self.path, day, token, start, 0, day)
