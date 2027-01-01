from contextlib import closing
import sqlite3
from datetime import datetime, UTC, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import call, patch
import json
from dataclasses import replace
import unittest

import test_scientific_priority as fixture
import test_automatic_assessment as automatic
from paper_scout import deadlines


class DeadlineTests(unittest.TestCase):
    def test_deadline_pool_precedes_walk_cap_preserving_ordinary_turns(self):
        papers = [fixture.paper("key"+str(i), title="Agentic Memory "+str(i))
                  for i in range(10)] + [fixture.paper("ordinary")]
        publication = {}
        with patch("paper_scout.operational_run.SemanticScreen") as screen:
            screen.return_value.classify.return_value = SimpleNamespace(
                decision="relevant", score=65, tags=[])
            selected, _ = automatic.AutomaticSelection().select(
                {"t":papers}, screen_automatic=True, walk_limit=2, publication=publication)
        self.assertEqual(len(selected),2)
        self.assertEqual(sum(bool(x.get("deadline_nomination")) for x in publication.values()),10)
        self.assertEqual(sum(c.fresh_core for c in selected),1)

    def test_one_alias_across_tracks_and_no_manual_uplift(self):
        p = fixture.paper("core", title="Agentic Memory and Experience")
        sel = fixture.ScientificPriority().select
        self.assertEqual(len(sel({"first":[p],"second":[p]})),1)
        self.assertFalse(sel({"first":[p]}, manual=frozenset({"core"}))[0].fresh_core)

    def test_missing_telemetry_and_pilot_cannot_count_as_science(self):
        now = datetime(2026,12,20,12,tzinfo=UTC)
        seen = now-timedelta(hours=48)
        def obs(status, origin):
            return (status,seen,seen+timedelta(hours=24),False,1,"2026-12-17",
                    "papers/a.html",origin,seen+timedelta(hours=24) if status=="screened" else None)
        entries=[dict(radar_key=k,queue="recent")for k in ("a","b","c","d")]
        entries[0]["radar_aliases"]=["doi:aliased"]
        flow=dict(as_of_utc=now.isoformat(),queue_arrivals=4,queue_departures=1,
                  origin=dict(purpose="backfill"),history_only=True,
                  deadline_nominations=[dict(at=(seen+timedelta(hours=24)).isoformat(),
                                             pool=[deadlines.tokens(["doi:aliased"])])])
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/"operational-metrics-2026-12-18-123-1.json"
            walk=dict(started_at=seen.isoformat(),budget=dict(reservation_day_utc="2026-12-18"),
                      selection=dict(tracks=dict(main=dict(nominated=[dict(canonical_id=k) for k in ("a","b")]))))
            path.write_text(json.dumps(walk))
            rows=[obs("screened","production"),obs("queued","pilot"),obs("details",None),obs("queued",None)]
            db=path.parent/"queue.db"
            db.touch()
            point=dict(at=(seen+timedelta(hours=24)).isoformat(), deadline_pool=[deadlines.tokens(["doi:aliased"])])
            deadlines.record(db,point)
            deadlines.record(db,point)
            data=deadlines.measure(entries,rows,now,path.parent,[flow, flow, dict(flow,origin="bad")],db)
            hidden=deadlines.measure(entries[:1],[obs("screened",None)],now,path.parent,[],db)
            self.assertEqual(hidden["cohorts"]["fresh"]["science48"],1)
            self.assertEqual(hidden["cohorts"]["fresh"]["visible48"],0)
            self.assertNotIn("aliased",json.dumps(data))
            c=data["cohorts"]["fresh"]
            self.assertEqual([c[k]for k in ("mature24","either24","pool24","walk24","mature48","science48")],
                             [4,2,1,2,4,1])
            self.assertEqual(data["misses"],dict(walk=1,unknown=2))
            # Every paper here was first seen before pool records began, so none can show a
            # complete first-24-hour record. They stay out of that measurement.
            self.assertEqual(data["pool_since"], (seen+timedelta(hours=24)).isoformat())
            self.assertEqual((c["pool_mature24"], c["pool_since24"]), (0, 0))
            later = deadlines.measure(entries[:1], [obs("queued", None)], now, path.parent, [], db)
            self.assertEqual(later["pool_since"], data["pool_since"])
            self.assertIsNone(deadlines.measure(entries, rows, now, path.parent, [], None)["pool_since"])
            self.assertEqual(data["movement"]["history"]["entered"],4)
            self.assertEqual(deadlines.tokens(["title:do not publish","https://example.com"]),[])
            walk["origin"]=dict(purpose="experiment")
            path.write_text(json.dumps(walk))
            self.assertFalse(deadlines.events(path.parent,now)[1])

    def test_pool_coverage_counts_only_papers_seen_after_records_began(self):
        now = datetime(2026, 12, 23, 12, tzinfo=UTC)
        began, after = now - timedelta(hours=60), now - timedelta(hours=30)

        def obs(seen):
            return ("queued", seen, None, False, 1, seen.date().isoformat(), "papers/x.html", None, None)
        entries = [dict(radar_key=k, queue="recent") for k in ("before", "pooled", "missed")]
        with TemporaryDirectory() as tmp:
            db = Path(tmp) / "queue.db"
            db.touch()
            deadlines.record(db, dict(at=began.isoformat(), deadline_pool=[deadlines.tokens(["canonical:before"])]))
            deadlines.record(db, dict(at=(after + timedelta(hours=2)).isoformat(),
                                      deadline_pool=[deadlines.tokens(["canonical:pooled"])]))
            data = deadlines.measure(entries, [obs(now - timedelta(hours=70)), obs(after), obs(after)],
                                     now, Path(tmp), [], db)
        c = data["cohorts"]["fresh"]
        self.assertEqual((c["mature24"], c["pool_mature24"], c["pool_since24"]), (3, 2, 1))
        page = dict(deadlines=data, as_of_utc=now.isoformat(), operations=dict(days=[], windows=[]))
        self.assertIn("1/2 (50.0%) 24-hour-old papers first seen after pool records began "
                      f"({began.isoformat()[:16].replace('T', ' ')} UTC) have a pool record",
                      deadlines.render(page))
        young = dict(data, cohorts=dict(data["cohorts"], fresh=dict(c, pool_mature24=0, pool_since24=0)))
        self.assertIn("no paper first seen since then is 24 hours old yet", deadlines.render(dict(page, deadlines=young)))
        self.assertIn("Full pool data unavailable", deadlines.render(dict(page, deadlines=dict(data, pool_since=None))))

    def test_bridge_and_noncore_alias_reserve_only_one_slot(self):
        a = replace(fixture.paper("a",title="Agentic Memory First"),doi="10.1000/x")
        b = replace(fixture.paper("b",title="Agentic Memory Second"),doi=a.doi,arxiv_id="2610.12345")
        c = replace(fixture.paper("c",title="Ordinary"),arxiv_id=b.arxiv_id)
        picked = fixture.ScientificPriority().select({"one":[a],"two":[b],"three":[c]})
        self.assertEqual(len(picked),1)
        self.assertTrue({"canonical:a","canonical:b","canonical:c"} <= set(picked[0].identities))

    def test_fresh_on_discovery_even_when_old_at_first_walk(self):
        p = fixture.paper("core",seen="2026-10-15 22:00:00",published="2026-10-09",title="Agentic memory")
        decisions = {}
        with patch("paper_scout.operational_run.SemanticScreen") as screen:
            screen.return_value.classify.return_value = SimpleNamespace(decision="relevant",score=95,tags=[])
            selected, _ = automatic.AutomaticSelection().select(
                {"t":[p]}, screen_automatic=True, publication=decisions)
        self.assertTrue(decisions["t","core"]["deadline_nomination"])
        self.assertEqual(selected[0].queue,"backlog")

    def _writer_case(self, day, event, enabled, **overrides):
        from paper_scout import discovery_metrics as metrics, private_shadow, queue_trace

        now = datetime.fromisoformat(day + "T08:30:00+00:00")

        class Clock(datetime):
            @classmethod
            def now(cls, tz=None):
                return now.astimezone(tz)

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = root / "data" / "budget.db"
            db.parent.mkdir()
            db.touch()
            env = dict(
                RUNNER_TEMP=tmp, HOME=tmp, GITHUB_ACTIONS="true",
                GITHUB_REPOSITORY="vernerisirva/agentmempaper", GITHUB_REF="refs/heads/main",
                GITHUB_RUN_ID="101", GITHUB_RUN_ATTEMPT="1", NORMAL_DAILY="true",
                GITHUB_EVENT_NAME="workflow_dispatch" if event == "clock" else event,
                PAPER_SCOUT_TRIGGER="clock" if event == "clock" else "",
                PAPER_SCOUT_WORKLOAD="science",
            )
            env.update(overrides)
            alias = "canonical:synthetic"
            aliases = (alias, "canonical:excluded")
            private = [(now, SimpleNamespace(identities=(key,)), "synthetic-revision") for key in aliases]
            deadlines_by_phase = iter(("private-before", "private-discovered"))

            def snapshot(*, measurement=None):
                if measurement is not None:
                    self.assertEqual(measurement, [])
                    measurement.extend(private)
                return dict(at=now.isoformat(), papers=[[[key], True] for key in aliases] if measurement else [],
                            deadline_pool=[[next(deadlines_by_phase)]])

            with (patch.dict(metrics.os.environ, env, clear=True),
                  patch.object(queue_trace, "datetime", Clock),
                  patch.object(metrics, "load_config", return_value=SimpleNamespace(sqlite_path=db)),
                  patch.object(metrics, "snapshot", autospec=True, side_effect=snapshot) as capture,
                  patch.object(private_shadow, "safe_pool", autospec=True, return_value=private[:1]) as safe_pool):
                for phase in ("before", "discovered"):
                    metrics.main(phase)
                    raw = (root / f"discovery-{phase}.json").read_text()
                    self.assertNotIn("deadline_pool", raw)
                    self.assertNotIn("private-", raw)
                    self.assertNotIn("synthetic-revision", raw)
                    stamps = deadlines.events(root, now, db)[0]
                    if env["GITHUB_ACTIONS"] == "true" and env["PAPER_SCOUT_WORKLOAD"] != "recovery":
                        self.assertEqual(stamps["private-before"], {now})
                        if phase == "discovered":
                            self.assertEqual(stamps["private-discovered"], {now})
                    else:
                        self.assertFalse(stamps)

                self.assertEqual(capture.call_args_list, [call(), call(measurement=private) if enabled else call()])
                if enabled:
                    safe_pool.assert_called_once_with(private, root.resolve())
                else:
                    safe_pool.assert_not_called()

            # A swallowed observer error must not pass as a successful private write.
            with closing(sqlite3.connect(db)) as conn:
                present = conn.execute("PRAGMA table_info(queue_trace_v1)").fetchone()
                if not enabled:
                    self.assertIsNone(present)
                    return
                rows = conn.execute("SELECT day,run,attempt,stage,payload FROM queue_trace_v1").fetchall()
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0][:4], (day, "101", "1", "arrival"))
            payload = json.loads(rows[0][4])
            expected = "recovery" if env.get("HISTORY_ONLY") == "true" else "ordinary"
            self.assertEqual(payload, dict(at=now.isoformat(), lane=expected,
                                           works=[queue_trace.q.token((alias,))]))

    def test_both_writer_snapshots_private(self):
        for event in ("clock", "schedule"):
            for day, enabled in (("2026-12-30", False), ("2026-12-31", True),
                                 ("2027-01-01", True), ("2027-01-02", True), ("2027-01-03", True),
                                 ("2027-02-02", True), ("2027-02-03", False)):
                with self.subTest(event=event, day=day):
                    self._writer_case(day, event, enabled)

    def test_discovery_observation_requires_the_trusted_context(self):
        for change in (dict(GITHUB_ACTIONS="false"), dict(GITHUB_REPOSITORY="other/repo"),
                       dict(GITHUB_REF="refs/pull/42/merge"), dict(NORMAL_DAILY="false"),
                       dict(PAPER_SCOUT_WORKLOAD="recovery"), dict(GITHUB_RUN_ATTEMPT=""),
                       dict(PAPER_SCOUT_TRIGGER="manual"), dict(GITHUB_EVENT_NAME="pull_request")):
            with self.subTest(change=change):
                self._writer_case("2027-01-01", "clock", False, **change)

    def test_scheduled_historical_writer_records_only_private_arrivals(self):
        self._writer_case("2027-01-01", "schedule", True, NORMAL_DAILY="false",
                          PAPER_SCOUT_WORKLOAD="backfill", HISTORY_ONLY="true")


    def test_generic_copy_cannot_erase_an_eligible_core_deadline(self):
        generic = replace(fixture.paper("a",title="Generic"),doi="10.1000/x")
        core = replace(generic,canonical_id="b",title="Agentic Memory")
        picked = fixture.ScientificPriority().select({"one":[fixture.paper("ordinary"),generic],"two":[core]})
        self.assertEqual(len(picked),2)
        self.assertTrue(picked[0].fresh_core)

    def test_attention_cannot_be_borrowed_from_a_transitive_alias(self):
        a = replace(fixture.paper("a",title="Agentic Memory for Solving Hard Problems"),arxiv_id="2610.54321")
        b = replace(a,canonical_id="b",arxiv_id="2610.12345",decision="irrelevant")
        with (patch("paper_scout.operational_run.SemanticScreen") as screen,
              patch("paper_scout.operational_run._attended",return_value={"arxiv:2610.12345"})):
            from paper_scout.models import ClassificationResult
            screen.return_value.classify.return_value = ClassificationResult(55,"maybe","Potential",["Agentic AI"],classifier="research")
            selected,_ = automatic.AutomaticSelection().select({"one":[a],"two":[b]},screen_automatic=True)
            self.assertEqual(selected,[])

    def test_title_collision_must_not_transfer_core_status(self):
        a = replace(fixture.paper("a",title="Analysis of Feedback",published=None),doi="10.1000/a")
        b = replace(fixture.paper("b",title=a.title,summary="We introduce an algorithm for agentic memory."),
                    doi="10.1000/b")
        picked = fixture.ScientificPriority().select({"one":[a],"two":[b]})
        self.assertEqual([x.canonical_id for x in picked if x.fresh_core],["b"])

    def test_title_cannot_age_an_unrelated_deadline(self):
        a = replace(fixture.paper("a",title="Analysis of Feedback",seen="2026-10-14 18:00:00"),doi="10.1000/a")
        b = replace(fixture.paper("b",title=a.title,summary="We introduce an algorithm for agentic memory.",
                                  seen="2026-10-15 19:00:00"),doi="10.1000/b")
        picked = fixture.ScientificPriority().select({"one":[a],"two":[b]})
        self.assertEqual(next(x for x in picked if x.fresh_core).core_wait_seconds,5*3600)

    def test_dashboard_donated_arxiv_id_cannot_transfer_priority(self):
        a = replace(fixture.paper("doi:10.1000/a",title="Analysis of Feedback",published=None),
                    arxiv_id="2610.12345",feed_identities=("canonical:doi:10.1000/a","doi:10.1000/a"))
        b = replace(fixture.paper("arxiv:2610.12345",title=a.title,
                                  summary="We introduce an algorithm for agentic memory."),arxiv_id=a.arxiv_id)
        picked = fixture.ScientificPriority().select({"one":[a],"two":[b]})
        self.assertEqual([x.canonical_id for x in picked if x.fresh_core],[b.canonical_id])
