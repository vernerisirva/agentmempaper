from datetime import date, timedelta
import json
import unittest

from paper_scout.coverage_stock import stage, inventory, render


class Inventory(unittest.TestCase):
    def test_all_open_and_unknown_are_retained(self):
        rows = [{"status_key": s} for s in ("queued","screened","revised","historical","held","discovered")]
        rows.extend([dict(status_key="queued", recovery=True, access_stage=stage([dict(retry="adjudication_deferred")],None)),
                     dict(status_key="unavailable", access_stage=stage([], "text_coverage_failure")),
                     dict(status_key="queued", recovery=True, access_stage=stage([], "manuscript_unavailable"))])
        rows[-1]["private"] = "SECRET"
        s = inventory(rows, [], date.today(), True, 99)
        self.assertEqual((s["unresolved"],s["outside"],s["retries"]), (8,5,1))
        self.assertEqual(s["unavailable"]["coverage"], 1)
        self.assertEqual([s["queue"][k] for k in ("unknown","verification","retrieval")], [1,1,1])
        page=render(dict(inventory=s, papers=9, queued=3, held=1, revised=1))
        self.assertNotIn("SECRET",page+json.dumps(s))
        self.assertIsNone(inventory(rows,[],date.today(),False)["queue"])
        self.assertEqual(stage([dict(retry="retry_cooldown", outcome="adjudication_deferred")],None),"verification")
        self.assertEqual(stage([{"outcome":"arbitrary"}],None),"unknown")

    def test_missing_and_incomplete_days_do_not_imply_zero(self):
        today = date(2026,12,30)
        history = [dict(day=(today-timedelta(days=i)).isoformat(), discovered=6, arrivals=4,
                        completed=2, growth=1, reconciled=i!=12) for i in range(15)]
        a,b = inventory([],history,today,True)["weeks"]
        self.assertEqual((a["growth"],a["completed"],a["arrivals"]), (1,2,4))
        self.assertEqual(b["days"],6)
        self.assertNotIn("growth",b)
