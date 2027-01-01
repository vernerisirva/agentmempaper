import unittest
from pathlib import Path
from types import SimpleNamespace

from experiments.queue_replay.selection import check_rows, selection_inputs
from paper_scout.batch_population import TRACKS
from paper_scout.config import ACTIVE_TRACKS


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.configs = {name: SimpleNamespace(track_id=name, sqlite_path=Path(name, "fake.sqlite"))
                        for name in reversed(TRACKS)}

    def test_select_active_preserve_history(self):
        args = selection_inputs(self.configs)
        self.assertEqual(tuple(args["configs"]), ACTIVE_TRACKS)
        self.assertNotIn("computer_vision", args["configs"])
        self.assertEqual(args["assessment_sources"],
                         {name: cfg.sqlite_path for name, cfg in self.configs.items()})
        self.assertIn("computer_vision", args["assessment_sources"])
        self.assertEqual(set(self.configs), set(TRACKS))

    def test_no_incomplete_or_mislabelled_source(self):
        for name in TRACKS:
            with self.subTest(name=name), self.assertRaises(ValueError):
                selection_inputs({k:v for k,v in self.configs.items() if k != name})
        self.configs["agent_memory"] = self.configs["computer_vision"]
        with self.assertRaises(ValueError):
            selection_inputs(self.configs)

    def test_unknown_interest_does_not_exclude_active_rows(self):
        rows = [{"track": name, "total": None} for name in ACTIVE_TRACKS]
        check_rows(rows)
        for bad in [{"track": "computer_vision"}, {}, {"track": "unknown"}]:
            with self.subTest(row=bad), self.assertRaises(ValueError):
                check_rows(rows + [bad])
