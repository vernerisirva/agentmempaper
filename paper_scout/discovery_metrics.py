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


def snapshot():
    configs = {t:load_config(track_id=t) for t in TRACK_SITES}
    publication = {}
    now = datetime.now(UTC)
    select_operational_candidates({t:configs[t] for t in ACTIVE_TRACKS}, now.date().isoformat(),
        assessment_sources={t:c.sqlite_path for t,c in configs.items()}, publication=publication,
        screen_automatic=True, now=now)
    # Union across active stores; a later metadata record can bridge two previous aliases.
    groups = {}
    run_ids = {}
    for track in ACTIVE_TRACKS:
        with closing(sqlite3.connect(configs[track].sqlite_path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            run_ids[track] = db.execute("SELECT COALESCE(MAX(id),0) FROM runs").fetchone()[0]
            for row in db.execute("SELECT canonical_key,arxiv_id,doi,openalex_id,semantic_scholar_id,url FROM papers"):
                aliases = set(_row_identities(row))
                queued = publication.get((track,row["canonical_key"]), {}).get("queued",False)
                for key in list(aliases):
                    if key in groups:
                        others, was_queued = groups[key]
                        aliases.update(others)
                        queued |= was_queued
                for key in aliases:
                    groups[key] = aliases, queued
    return {"at":now.isoformat(), "run_ids":run_ids, "papers":[[sorted(a),q] for k,(a,q) in groups.items() if k == min(a)]}


def population(snap, queued=False):
    return [set(keys) for keys,eligible in snap["papers"] if not queued or eligible]


def added(previous, current):
    keys = set().union(*previous)
    return sum(keys.isdisjoint(group) for group in current)


def changes(before, discovered, final):
    initial, peak, end = [population(s, True) for s in (before, discovered, final)]
    arrivals = added(initial,peak)
    newly_found_eligible = added(population(before),peak)
    return dict(newly_discovered_and_eligible=newly_found_eligible,
                previously_known_entering_queue=arrivals-newly_found_eligible,
                newly_discovered_unique=added(population(before),population(discovered)),
                new_assessment_eligible=arrivals, backlog_before=len(initial),
                backlog_before_assessment=len(peak), backlog_after=len(end), backlog_change=len(end)-len(initial))


def read_json(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def main(phase):
    tmp = Path(os.environ["RUNNER_TEMP"])
    if phase in ("before","discovered"):
        (tmp/f"discovery-{phase}.json").write_text(json.dumps(snapshot()))
        return
    before, mid = (read_json(tmp/f"discovery-{p}.json") for p in ("before","discovered"))
    monitor = read_json(Path("research-monitor.log"))
    attention = read_json(Path("research-attention.log"))
    assessment = read_json(tmp/"discovery-assessment.json")
    report = {"run_id":os.environ["GITHUB_RUN_ID"], "attempt":os.environ["GITHUB_RUN_ATTEMPT"],
              "workflow":os.environ["GITHUB_WORKFLOW"], "as_of_utc":datetime.now(UTC).isoformat(),
              "attempted_assessments": assessment["assessment"]["papers_attempted"] if assessment else 0,
              "completed_assessments": assessment["assessment"]["papers_successfully_assessed"] if assessment else 0,
              "monitor_available": bool(monitor and monitor["ok"]), "attention_available": bool(attention)}
    if before and mid:
        report.update(changes(before, mid, snapshot() if assessment else mid))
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
