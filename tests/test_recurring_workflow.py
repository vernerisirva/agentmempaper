"""Use synthetic events, temporary SQLite checkpoints and a fake provider."""
from contextlib import chdir, closing
from datetime import date
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

from paper_scout import daily_budget, preliminary, preliminary_pilot as pilot, recurring
from paper_scout.provider_budget import USD
from test_preliminary import manuscript, response


DAY = date(2026, 12, 21)
ROUTE = (preliminary.VERSION, preliminary.PRIMARY_MODEL, "low")


class TriggerTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.path = self.root / pilot.STATE_PATHS[0]
        self.path.parent.mkdir(parents=True)
        self.event = self.root / "event.json"
        self.run = dict(id=45, run_attempt=1, name="Paper Scout", event="schedule", conclusion="success",
                        head_repository=dict(full_name=recurring.REPOSITORY), head_branch="main",
                        path=".github/workflows/paper-scout.yml")
        self.event.write_text(json.dumps(dict(action="completed", workflow_run=self.run)))
        self.report = self.root / f"reports/paper_scout/operational-metrics-{DAY}-45-1.json"
        self.report.parent.mkdir(parents=True)
        self.science = dict(origin=dict(event="schedule", purpose="science", run_id="45", attempt="1"),
            completed_at=str(DAY)+"T07:50:00Z", provider_ledger=dict(day=str(DAY)),
            started_at=str(DAY)+"T07:00:00Z", cost=dict(unknown_cost_calls=0, unattributed_calls=0),
            budget=dict(stopped_reason=None, reservation_day_utc=str(DAY)),
            assessment=dict(papers_attempted=2, papers_successfully_assessed=2))
        self.report.write_text(json.dumps(self.science))
        self.radar = self.root / "docs/data/radar.json"
        self.radar.parent.mkdir(parents=True)
        self.snapshot = dict(snapshot_utc=str(DAY)+"T08:00:00Z", as_of=str(DAY), papers=[])
        self.radar.write_text(json.dumps(self.snapshot))
        self.marker = self.root / "paper-scout-state-generation.json"
        self.marker.write_text('{"generation":9}')
        self.output = self.root / "output"
        self.enterContext(patch.dict(os.environ, dict(GITHUB_ACTIONS="true", GITHUB_RUN_ID="51",
            GITHUB_EVENT_NAME="workflow_run", GITHUB_EVENT_PATH=str(self.event), GITHUB_REF="refs/heads/main",
            GITHUB_REPOSITORY=recurring.REPOSITORY, GITHUB_RUN_ATTEMPT="1", GITHUB_OUTPUT=str(self.output),
            RUNNER_TEMP=str(self.root), PAPER_SCOUT_RECURRING=preliminary.VERSION,
            PAPER_SCOUT_PRELIMINARY=preliminary.VERSION, GEMINI_API_KEY="fixture"), clear=True))
        self.enterContext(patch.object(daily_budget, "utc_day", return_value=DAY))
        self.send = self.enterContext(patch.object(pilot, "_send"))

    def command(self, step):
        with chdir(self.root), patch.object(sys, "argv", ["pilot", step]):
            pilot.main()

    def test_flag_cannot_enable_unvalidated_route(self):
        self.assertIsNone(recurring.APPROVED_ROUTE)
        self.command("authorize")
        self.assertEqual(self.output.read_text(), "allowed=false\n")
        with self.assertRaises(ValueError):
            self.command("stage")
        self.assertFalse(self.path.exists())
        self.send.assert_not_called()

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_only_first_successful_main_schedule_can_trigger(self):
        self.assertEqual(pilot._invocation(self.root, DAY),
                         dict(origin="preliminary", workflow_run="51", upstream_run="45"))
        for override in (dict(GITHUB_RUN_ATTEMPT="2"), dict(GITHUB_REPOSITORY="fork/name"),
                         dict(GITHUB_REF="refs/heads/other"), dict(PAPER_SCOUT_RECURRING=""),
                         dict(PAPER_SCOUT_RECURRING=preliminary.VERSION.upper()), dict(GITHUB_EVENT_NAME="push")):
            with patch.dict(os.environ, override):
                self.assertIsNone(pilot._invocation(self.root, DAY))
        for update in (dict(run_attempt=2), dict(event="workflow_dispatch"), dict(conclusion="cancelled"),
                       dict(path="other.yml"), dict(head_branch="dev"), dict(id=0),
                       dict(head_repository=dict(full_name="another/repo"))):
            self.event.write_text(json.dumps(dict(action="completed", workflow_run=self.run | update)))
            self.assertIsNone(pilot._invocation(self.root, DAY))

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_unsettled_failed_or_mislabelled_science_does_not_authorize(self):
        for fields in (dict(completed_at=str(DAY)+"T09:00:00Z"), dict(provider_ledger=dict(day="2026-12-20")),
                       dict(cost=dict(unknown_cost_calls=1, unattributed_calls=0)),
                       dict(assessment=dict(papers_successfully_assessed=0)),
                       dict(budget=dict(stopped_reason="unknown_model_cost")),
                       dict(origin=self.science["origin"] | dict(purpose="recovery"))):
            self.report.write_text(json.dumps(self.science | fields))
            self.assertIsNone(pilot._invocation(self.root, DAY))
        self.report.unlink()
        self.assertIsNone(pilot._invocation(self.root, DAY))

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_hold_until_same_utc_day_science_is_reconciled(self):
        for overrides in (dict(started_at="2026-01-01T22:00:00Z"),
                          dict(budget={"reservation_day_utc": "2026-01-01"})):
            self.report.write_text(json.dumps(self.science | overrides))
            self.assertIsNone(pilot._invocation(self.root, DAY))

    def test_manual_defaults_and_floor_controls(self):
        with patch.dict(os.environ, GITHUB_EVENT_NAME="workflow_dispatch"):
            self.assertEqual(pilot._invocation(self.root, DAY)["origin"], "pilot")
        self.assertEqual(recurring.allocation(manual=True)["limit"], 2)
        self.assertEqual(recurring.allocation()["limit"], 8)
        with patch.dict(os.environ, PAPER_SCOUT_RECURRING_LIMIT="24", PAPER_SCOUT_SCIENCE_SLOTS="1",
                        PAPER_SCOUT_RECOVERY_SLOTS="12", PAPER_SCOUT_SCIENCE_GOOGLE_USD="7.125",
                        PAPER_SCOUT_RECOVERY_GOOGLE_USD="0"):
            self.assertEqual(recurring.allocation(), dict(limit=24, science_slots=100, recovery_slots=12,
                science_google=7_125_000_000, recovery_google=USD//2))
        for bad in (dict(PAPER_SCOUT_RECURRING_LIMIT="25"), dict(PAPER_SCOUT_SCIENCE_SLOTS="-1"),
                    dict(PAPER_SCOUT_SCIENCE_GOOGLE_USD="NaN"), dict(PAPER_SCOUT_RECOVERY_GOOGLE_USD="1e-10")):
            with patch.dict(os.environ, bad), self.assertRaises(ValueError):
                recurring.allocation()

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_expanded_checkpoint_generation_order_provenance_and_publication(self):
        sources = [manuscript("2612.1111"+str(n)) for n in range(3)]
        self.send.side_effect = [response(s) for s in sources]
        with patch.object(recurring, "prepare_recurring", return_value=sources):
            self.command("stage")
        with self.assertRaises(ValueError):
            self.command("send")
        self.marker.write_text('{"generation":10}')
        with patch.dict(os.environ, GITHUB_RUN_ID="52"), self.assertRaises(ValueError):
            self.command("send")
        self.send.assert_not_called()
        self.command("send")
        self.assertEqual(self.send.call_count, 3)
        with self.assertRaises(ValueError):
            self.command("send")
        self.assertEqual(self.send.call_count, 3)
        with pilot.readonly(self.path) as db:
            self.assertEqual(db.execute("""SELECT DISTINCT origin,workflow_run,upstream_run,status
                                            FROM discovery_notes_v1""").fetchall(),
                             [("preliminary", "51", "45", "complete")])
        self.assertEqual(daily_budget.attempts_used(self.path, DAY), 3)
        os.environ["COMPLETED_NOTES"] = "3"
        (self.radar.parent / "coverage.json").write_text(json.dumps(dict(queued=5, as_of_utc=str(DAY))))
        with self.assertRaises(ValueError):
            self.command("verify")
        papers = [dict(review=dict(origin="preliminary", revision=s["revision"]), status="queued",
                       manuscript="https://arxiv.org/pdf/"+s["revision"]) for s in sources]
        self.radar.write_text(json.dumps(dict(self.snapshot, papers=papers)))
        self.command("verify")
        (self.radar.parent / "coverage.json").write_text('{"queued":null}')
        with self.assertRaises(ValueError):
            self.command("verify")

    def test_migration_preserves_existing_pilot_and_verifies_entire_batch_before_send(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(pilot.TABLE.split(", origin TEXT")[0]+")")
            db.execute("""INSERT INTO discovery_notes_v1(reference,canonical,revision,status,source,response)
                VALUES('old','arxiv:2612.11110','2612.11110v1','complete','legacy','untouched')""")
        sources = [manuscript(), manuscript("2612.11112")]
        owner = pilot.stage(self.path, sources)
        with closing(sqlite3.connect(self.path)) as db, db:
            self.assertEqual(db.execute("""SELECT origin,source,response FROM discovery_notes_v1
                                          WHERE reference='old'""").fetchone(), ("pilot", "legacy", "untouched"))
            db.execute("UPDATE discovery_notes_v1 SET revision='bad' WHERE canonical='arxiv:2612.11112'")
        with self.assertRaises(ValueError):
            pilot.run(self.path, owner)
        self.send.assert_not_called()

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_abandoned_checkpoint_preserves_cost_and_duplicate_guard_without_blocking_science(self):
        source = manuscript()
        with patch.object(recurring, "prepare_recurring", return_value=[source]):
            self.command("stage")
        with pilot.readonly(self.path) as db:
            owner, maximum = db.execute("SELECT owner,maximum FROM operational_provider_calls").fetchone()
            self.assertIsNone(db.execute("SELECT owner FROM operational_daily_budget").fetchone()[0])
        with self.assertRaises(ValueError):
            pilot.run(self.path, owner, origin="preliminary", workflow_run="51", upstream_run="45")
        self.send.assert_not_called()
        science = daily_budget.reserve_day(self.path, DAY)
        self.assertTrue(science)
        with pilot.readonly(self.path) as db:
            self.assertEqual((None, maximum, 1), db.execute(
                "SELECT debit,maximum,benchmark FROM operational_provider_calls").fetchone())
        self.assertEqual(1, daily_budget.attempts_used(self.path, DAY))

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_failed_recurring_batch_has_no_publishable_notes(self):
        from paper_scout import radar
        sources = [manuscript(), manuscript("2612.11112")]
        with patch.object(recurring, "prepare_recurring", return_value=sources):
            self.command("stage")
        self.marker.write_text('{"generation":10}')
        self.send.side_effect = [response(sources[0]), TimeoutError()]
        with self.assertRaises(SystemExit):
            self.command("send")
        with pilot.readonly(self.path) as db:
            self.assertEqual(0, db.execute("SELECT sum(released) FROM discovery_notes_v1").fetchone()[0])
            self.assertIsNone(radar.from_pilot(db, dict(canonical_id=sources[0]["context"]["canonical_id"])))

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_error_billing_dispute_retains_hold_and_closes_provider(self):
        from paper_scout.operational_preflight import CostCeilingExceeded
        with patch.object(recurring, "prepare_recurring", return_value=[manuscript()]):
            self.command("stage")
        self.marker.write_text('{"generation":10}')
        self.send.return_value = {"error": "quota", "usage": {"cost": 11.0}}
        with self.assertRaises(CostCeilingExceeded):
            self.command("send")
        with pilot.readonly(self.path) as db:
            self.assertEqual(("disputed", None), db.execute(
                "SELECT basis,debit FROM operational_provider_calls").fetchone())
            self.assertIsNone(db.execute("SELECT owner FROM operational_daily_budget").fetchone()[0])

    @patch.object(recurring, "APPROVED_ROUTE", ROUTE)
    def test_final_step_parks_interrupted_send_without_releasing_unknown_charge(self):
        with patch.object(recurring, "prepare_recurring", return_value=[manuscript()]):
            self.command("stage")
        claim = self.root / "discovery-pilot.json"
        saved = json.loads(claim.read_bytes())
        claim.rename(claim.with_suffix(".consumed"))
        pilot._resume_local(self.path, saved, DAY)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE discovery_notes_v1 SET status='dispatching'")
        with patch.dict(os.environ, GITHUB_RUN_ID="52"), self.assertRaises(ValueError):
            self.command("close-checkpoint")
        self.command("close-checkpoint")
        with pilot.readonly(self.path) as db:
            self.assertEqual((None, 0), db.execute("SELECT owner,started FROM operational_daily_budget").fetchone())
            self.assertEqual(("dispatching", "pending", None, 1), db.execute(
                "SELECT status,basis,debit,benchmark FROM discovery_notes_v1 JOIN operational_provider_calls USING(reference)").fetchone())
        self.send.assert_not_called()

    def test_manual_timeout_holds_bound_and_fails_even_after_one_valid_review(self):
        sources = [manuscript(), manuscript("2612.11112")]
        os.environ.update(GITHUB_EVENT_NAME="workflow_dispatch", PILOT_PAPERS="2612.11111 2612.11112")
        with patch.object(recurring, "prepare_manual", return_value=sources):
            self.command("stage")
        self.marker.write_text('{"generation":10}')
        self.send.side_effect = [response(sources[0]), TimeoutError()]
        with self.assertRaises(SystemExit):
            self.command("send")
        self.assertNotIn("completed=", self.output.read_text())
        self.assertEqual(daily_budget.attempts_used(self.path, DAY), 2)
        with pilot.readonly(self.path) as db:
            self.assertEqual(db.execute("""SELECT origin,maximum=debit FROM discovery_notes_v1
                JOIN operational_provider_calls USING(reference) WHERE basis='reserved'""").fetchone(), ("pilot", 1))


class WorkflowTests(unittest.TestCase):
    def test_permissions_conditions_and_shell_syntax(self):
        flow = yaml.load(Path(".github/workflows/research-pilot.yml").read_text(), Loader=yaml.BaseLoader)
        self.assertEqual(flow["concurrency"], dict(group="paper-scout-refs/heads/main",
                                                   **{"cancel-in-progress": "false", "queue": "max"}))
        self.assertEqual(flow["permissions"], {"contents": "read"})
        self.assertEqual(flow["on"]["workflow_run"], dict(workflows=["Paper Scout"], branches=["main"],
                                                          types=["completed"]))
        pilot_job, publish, deploy = (flow["jobs"][k] for k in ("pilot", "publish", "deploy"))
        self.assertIn("workflow_run.event == 'schedule'", pilot_job["if"])
        self.assertIn("workflow_run.run_attempt == 1", pilot_job["if"])
        steps = {step["id"]: step for step in pilot_job["steps"] if step.get("id")}
        self.assertEqual(steps["review"]["if"], "steps.checkpoint.outcome == 'success'")
        self.assertIn("always()", steps["final"]["if"])
        final = steps["final"]["run"]
        self.assertLess(final.index("close-checkpoint"), final.index("paper_scout_state.py persist"))
        self.assertEqual(publish["needs"], "pilot")
        self.assertEqual(publish["permissions"], {"contents": "write"})
        self.assertIn("needs.pilot.outputs.generation", publish["if"])
        self.assertEqual(deploy["needs"], "publish")
        self.assertEqual(deploy["permissions"], {"contents": "read", "actions": "write"})
        self.assertIn('"deploy_only":"true","run_assessment":"false"', deploy["steps"][0]["run"])
        for job in (pilot_job, publish, deploy):
            self.assertIn("github.run_attempt == 1", job["if"])
            for step in job["steps"]:
                if step.get("uses") == "actions/checkout@v4":
                    self.assertEqual(step["with"], {"ref": "main", "persist-credentials": "false"})
                if "GEMINI_API_KEY" in step.get("env", {}):
                    self.assertEqual(step, steps["review"])
                if "run" in step:
                    self.assertNotIn("${{", step["run"])
                    subprocess.run(["bash", "-n"], input=step["run"], text=True, check=True)
