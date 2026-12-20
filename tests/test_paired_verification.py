import unittest
from types import SimpleNamespace

from experiments.preliminary_reviews.paired_verification import FIELDS, compare
from paper_scout.operational_run import _priority_order


class PriorityAndVerificationTests(unittest.TestCase):
    def test_only_fresh_peers_move(self):
        def item(rank, fresh=False, core=False, score=95, deferred=False):
            reason = "adjudication_deferred" if deferred else None
            return SimpleNamespace(rank=rank, fresh_priority=fresh, fresh_core=core,
                                   relevance=score, topics=(), trend=0,
                                   retry=SimpleNamespace(reason=reason))
        pool = [item(0, True), item(1), item(2, True, True), item(3, True, True, 85),
                item(4, deferred=True)]
        self.assertEqual([x.rank for x in _priority_order(pool)], [4, 2, 1, 0, 3])

    def test_paired_cost_and_failure(self):
        good = dict.fromkeys(FIELDS, True)
        note = dict(valid=True, readers={"a": good, "b": good}, astra_usd="0.2")
        bad = dict(note, readers={"a": good, "b": dict(good, configuration=False)})
        cases = {i: dict(flash_usd="0.03", direct=bad, verified=note) for i in range(9)}
        cases[0]["verified"] = dict(valid=False, astra_usd="0.2")
        result = compare(cases, range(9))
        self.assertIsNone(result["direct"]["per_accepted"])
        self.assertEqual(result["verified"]["usd"], "2.07")
        self.assertEqual(result["wins"], 8)
        self.assertEqual(result["paired_p"], 2/256)
        with self.assertRaises(ValueError):
            compare(cases, range(8))
        cases[0]["verified"] = dict(note, readers={"a": good})
        with self.assertRaises(ValueError):
            compare(cases, range(9))
