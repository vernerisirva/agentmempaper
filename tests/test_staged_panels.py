import unittest
from unittest.mock import patch

from experiments.preliminary_reviews import paired_verification as p, staged
from paper_scout import provider_suspension


class TestStagedPanel(unittest.TestCase):
    def setUp(self):
        # Selection order and bounds, as a resumption would use them.
        lift = patch.object(provider_suspension, "SUSPENDED", frozenset())
        lift.start()
        self.addCleanup(lift.stop)
        self.items = [dict(wire=p.digest(n), upper_inputs=90000+n, output_limit=4096,
                           maximum=(90000+n)*10000+4096*40000) for n in range(9)]
        self.lock = dict(protocol=p.protocol_pin(), cases={
            str(i): dict(verified=x) for i,x in enumerate(self.items)})
        self.pin = p.digest(self.lock)

    def choose(self, prior=(), amount=5_000_000_000, slots=1):
        return staged.next_request(self.lock,self.pin,prior,amount,slots)

    def test_exact_reservations_release_only_unused_committed_cost(self):
        prior = []
        balance = 2_493_220_000
        for item in reversed(self.items):
            if balance < item["maximum"]:
                self.assertIsNone(self.choose(prior,balance))
                balance = 5_000_000_000
            self.assertEqual(self.choose(prior,balance),item["wire"])
            prior.append(dict(item,status="invalid" if not prior else "complete",debit=330_000_000))
            balance -= prior[-1]["debit"]
        self.assertIsNone(self.choose(prior))

    def test_no_smaller_substitution_or_overcommit(self):
        self.assertIsNone(self.choose(amount=self.items[-1]["maximum"]-1))
        self.assertEqual(self.choose(amount=self.items[-1]["maximum"]),self.items[-1]["wire"])
        self.assertIsNone(self.choose(slots=0))
        for bad in [True,-1,None,0.5]:
            with self.assertRaises(ValueError):
                self.choose(amount=bad)

    def test_missing_repeated_wrong_or_interrupted_receipts(self):
        row = dict(self.items[-1],status="complete",debit=5)
        for changes in (dict(debit=None),dict(debit=0),dict(debit=True),dict(debit=10**11),
                        dict(maximum=1),dict(status="dispatching"),dict(status="disputed"),
                        dict(status="unknown"),dict(status="failed"),dict(wire=self.items[0]["wire"])):
            with self.assertRaises(ValueError):
                self.choose([dict(row,**changes)])
        with self.assertRaises(ValueError):
            self.choose([row,row])

    def test_fixed_population_and_rate_horizon(self):
        for change in (dict(maximum=1),dict(wire=self.items[0]["wire"]),
                       dict(output_limit=2048),dict(upper_inputs=200001)):
            self.setUp()
            self.items[1].update(change)
            with self.assertRaises(ValueError):
                self.choose()
            self.pin=p.digest(self.lock)
            with self.assertRaises(ValueError):
                self.choose()
        del self.lock["cases"]["8"]
        self.pin=p.digest(self.lock)
        with self.assertRaises(ValueError):
            self.choose()
