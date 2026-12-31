"""Measure library and automatic queue changes across one discovery execution."""
from collections import Counter
from contextlib import closing
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import sqlite3
import sys

from paper_scout.batch_population import _row_identities
from paper_scout.config import ACTIVE_TRACKS, TRACK_SITES, load_config
from paper_scout.operational_run import select_operational_candidates
from paper_scout.workload import current


def snapshot(*, measurement=None):
    configs = {t:load_config(track_id=t) for t in TRACK_SITES}
    publication = {}
    now = datetime.now(UTC)
    select_operational_candidates({t:configs[t] for t in ACTIVE_TRACKS}, now.date().isoformat(),
        assessment_sources={t:c.sqlite_path for t,c in configs.items()}, publication=publication,
        screen_automatic=True, now=now, comparison_pool=measurement)
    # Union across active stores; a later metadata record can bridge two previous aliases.
    groups = {}
    deadlines = set()
    run_ids = {}
    for track in ACTIVE_TRACKS:
        with closing(sqlite3.connect(configs[track].sqlite_path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            run_ids[track] = db.execute("SELECT COALESCE(MAX(id),0) FROM runs").fetchone()[0]
            for row in db.execute("SELECT canonical_key,arxiv_id,doi,openalex_id,semantic_scholar_id,url FROM papers"):
                aliases = set(_row_identities(row))
                decision = publication.get((track,row["canonical_key"]), {})
                queued = decision.get("queued",False)
                if queued and decision.get("deadline_nomination"):
                    deadlines.update(aliases)
                for key in list(aliases):
                    if key in groups:
                        others, was_queued = groups[key]
                        aliases.update(others)
                        queued |= was_queued
                for key in aliases:
                    groups[key] = aliases, queued
    from paper_scout.deadlines import tokens
    papers = [[sorted(a), q] for k, (a, q) in groups.items() if k == min(a)]
    pool = [tokens(keys) for keys, queued in papers if queued and not deadlines.isdisjoint(keys)]
    return {"at": now.isoformat(), "run_ids": run_ids, "papers": papers,
            "deadline_pool": sorted(group for group in pool if group)}


def population(snap, queued=False):
    return [set(keys) for keys,eligible in snap["papers"] if not queued or eligible]


def added(previous, current):
    keys = set().union(*previous)
    return sum(keys.isdisjoint(group) for group in current)


def changes(before, discovered, final):
    initial, peak, end = [population(s, True) for s in (before, discovered, final)]
    arrivals = added(initial,peak)
    newly_found_eligible = added(population(before),peak)
    return dict(discovered_total=len(population(final)),
                newly_discovered_and_eligible=newly_found_eligible,
                previously_known_entering_queue=arrivals-newly_found_eligible,
                queue_departures=added(peak, initial) + added(end, peak),
                queue_arrivals=arrivals + added(peak, end),
                newly_discovered_unique=added(population(before),population(discovered)),
                new_assessment_eligible=arrivals, backlog_before=len(initial),
                backlog_before_assessment=len(peak), backlog_after=len(end), backlog_change=len(end)-len(initial))


def read_json(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def assessment_health(assessment, *, requested, skip=None, failed=False):
    """Distinguish normal exhaustion from an operational failure, even with no metrics."""
    if not requested:
        return "not_requested", "discovery_only"
    if failed:
        return "failed", "assessment_step_failed"
    if not assessment:
        return "skipped", skip or "assessment_metrics_missing"
    work = assessment["assessment"]
    severity = "degraded" if work["papers_successfully_assessed"] else "failed"
    cost = assessment["cost"]
    if cost["unknown_cost_calls"] or cost["unattributed_calls"]:
        return severity, "unknown_model_cost"
    reason = assessment["budget"]["stopped_reason"]
    if reason and reason not in {"daily_paper_limit_reached", "run_paper_limit_reached",
                                 "openrouter_ceiling_reached", "openrouter_projection_exceeds_ceiling"}:
        return severity, reason
    attempted = work.get("papers_attempted", 0)
    if not work["papers_successfully_assessed"]:
        if attempted:
            return "failed", "no_completed_assessments"
        return "skipped", reason or "no_completed_assessments"
    if cost.get("route_rejections_before_inference"):
        return "degraded", "route_rejection"
    if attempted > work["papers_successfully_assessed"]:
        return "partial", "incomplete_assessments"
    return "completed", reason or "walk_finished"


def write_health(tmp):
    assessment = read_json(tmp / "discovery-assessment.json")
    skip = read_json(tmp / "assessment-skip.json") or {}
    reason = "credential_preflight_failed" if os.environ.get("PREFLIGHT_OK") == "false" else skip.get("reason")
    status, reason = assessment_health(assessment, requested=os.environ.get("RUN_ASSESSMENT") == "true",
                                       skip=reason, failed=os.environ.get("ASSESS_OUTCOME") == "failure")
    issue = (status in {"failed", "degraded", "skipped"} and reason not in {
        "no_eligible_batch", "daily_paper_limit_reached", "run_paper_limit_reached",
        "openrouter_ceiling_reached", "openrouter_projection_exceeds_ceiling"})
    message = f"Scientific assessment **{status}** ({reason})"
    (tmp / "assessment-health.json").write_text(json.dumps({"status": status, "reason": reason}))
    print(("::warning::" if issue or status == "partial" else "::notice::") + message)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
        print("### " + message, file=summary)
        if assessment:
            work = assessment["assessment"]
            health = assessment["budget"].get("provider_health", {})
            print(f"{work.get('papers_attempted', 0)} attempted, {work['papers_successfully_assessed']} completed, "
                  f"{work.get('promoted', 0)} promoted, {work.get('skipped_before_model', 0)} skipped before dispatch.",
                  file=summary)
            if health.get("counts"):
                print("\nProvider events (tokens estimated at four input characters per token)", file=summary)
                print(", ".join(f"{key} × {count}" for key, count in sorted(health["counts"].items())), file=summary)
                print("\n|Paper|Provider and model|HTTP|Provider code|Detail|Category|Bytes|Est. tokens|Role attempt|Retry|\n"
                      "|---|---|---|---|---|---|---|---|---|---|", file=summary)
                for event in health["examples"]:
                    print("|{manuscript}|{provider} {model}|{http_status}|{provider_code}|{reason}|{category}|{request_bytes}|"
                          "{estimated_input_tokens}|{attempt}|{retry}|".format(**event), file=summary)
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print("issue=" + str(issue).lower(), file=output)


def main(phase):
    tmp = Path(os.environ["RUNNER_TEMP"])
    if phase == "health":
        return write_health(tmp)
    if phase in ("before","discovered"):
        measure = None
        try:
            from paper_scout import queue_trace
            if phase == "discovered" and queue_trace.enabled(discovery=True):
                measure = []
        except Exception:
            pass
        point = snapshot(measurement=measure) if measure is not None else snapshot()
        if measure is not None:
            try:
                queue_trace.arrivals(load_config(track_id="agent_memory").sqlite_path,
                                     read_json(tmp/"discovery-before.json"), point, measure)
            except Exception:
                pass
        if os.environ.get("GITHUB_ACTIONS") == "true" and current()["purpose"] in (
                "science", "backfill", "discovery"):
            from paper_scout.deadlines import record
            record(load_config(track_id="agent_memory").sqlite_path, point)
        point.pop("deadline_pool", None)
        (tmp/f"discovery-{phase}.json").write_text(json.dumps(point))
        return
    before, mid = (read_json(tmp/f"discovery-{p}.json") for p in ("before","discovered"))
    monitor = read_json(Path("research-monitor.log"))
    attention = read_json(Path("research-attention.log"))
    assessment = read_json(tmp/"discovery-assessment.json")
    report = {"run_id":os.environ["GITHUB_RUN_ID"], "attempt":os.environ["GITHUB_RUN_ATTEMPT"],
              "origin":current(),
              "assessment_health": read_json(tmp / "assessment-health.json"),
              "workflow":os.environ["GITHUB_WORKFLOW"], "as_of_utc":datetime.now(UTC).isoformat(),
              "attempted_assessments": assessment["assessment"]["papers_attempted"] if assessment else 0,
              "completed_assessments": assessment["assessment"]["papers_successfully_assessed"] if assessment else 0,
              "monitor_available": bool(monitor and monitor["ok"]), "attention_available": bool(attention)}
    if before and mid:
        report.update(changes(before, mid, snapshot() if assessment else mid))
        report["history_only"] = os.environ.get("HISTORY_ONLY") == "true"
        specialist = {}
        for track in ACTIVE_TRACKS:
            config = load_config(track_id=track)
            queries = []
            for run_id in range(before["run_ids"][track]+1, mid["run_ids"][track]+1):
                record = read_json(config.report_dir/f"discovery-run-{run_id}.json")
                if record and record["track"] == track:
                    queries.extend(record["query_diagnostics"])
            specialist[track] = dict(queries=len(queries),
                capped_queries=sum(q["status"] == "incomplete_window" for q in queries),
                source_failures=dict(Counter(q["source"] for q in queries if q["status"] == "failed")))
        report["specialist_discovery"] = specialist
    if monitor:
        if monitor.get("requested_paper"):
            report["requested_paper"] = monitor["requested_paper"]
        report.update(arxiv_days=[q for q in monitor["queries"] if q["source"]=="arxiv"],
                      retrieved_unique=monitor["unique"], relevant_candidates=monitor["decisions"].get("relevant",0),
                      capped_queries=monitor["capped_queries"], source_failures=monitor["source_failures"],
                      local_texts=monitor["screened_texts"], unchanged_results_reused=monitor["unchanged_screen_results_reused"])
    if attention:
        report["attention_status"] = {k:v["status"] for k,v in attention["sources"].items()}
        report["attention_lookup_errors"] = attention["lookup_errors"]
    out = Path("reports/paper_scout") / f'discovery-flow-{report["run_id"]}-{report["attempt"]}.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(out.read_text())


if __name__ == "__main__":
    main(sys.argv[1])
