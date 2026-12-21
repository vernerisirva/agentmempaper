"""Report invocation provenance without changing eligibility, retries or budget decisions."""
from __future__ import annotations

import os
import re

# "clock" is a workflow_dispatch sent by paper-scout-clock.yml for the normal daily run.
EVENTS = {"schedule": "Scheduled", "clock": "Daily clock", "workflow_dispatch": "Manual dispatch",
          "workflow_run": "Workflow follow-up",
          "local": "Local", "unknown": "Unknown trigger"}
PURPOSES = {"science": "Scientific assessment", "recovery": "Recovery",
            "preliminary": "Recurring preliminary reviews",
            "experiment": "Experimental", "discovery": "Discovery only",
            "backfill": "Backfill", "deploy": "Deployment only", "unknown": "Unknown purpose"}


def current(env=None):
    """Only Actions supplies the trigger. Intent comes separately from the workflow."""
    env = os.environ if env is None else env
    event = "local"
    if env.get("GITHUB_ACTIONS") == "true":
        event = env.get("GITHUB_EVENT_NAME")
        if event not in {"schedule", "workflow_dispatch", "workflow_run"}:
            event = "unknown"
        elif event == "workflow_dispatch" and env.get("PAPER_SCOUT_TRIGGER") == "clock":
            event = "clock"
    origin = dict(event=event, purpose=env.get("PAPER_SCOUT_WORKLOAD", "unknown"))
    if origin["purpose"] not in PURPOSES:
        origin["purpose"] = "unknown"
    if event in {"schedule", "clock", "workflow_dispatch", "workflow_run"}:
        run, attempt = env.get("GITHUB_RUN_ID", ""), env.get("GITHUB_RUN_ATTEMPT", "")
        if not (re.fullmatch("[1-9][0-9]{0,19}", run) and re.fullmatch("[1-9][0-9]{0,8}", attempt)):
            origin["event"] = "unknown"
        else:
            origin.update(run_id=run, attempt=attempt)
    return origin


def label(origin):
    trigger = EVENTS[origin["event"]]
    if origin.get("attempt", "1") != "1":
        trigger = f"Rerun of {trigger.lower()} event"
    return f'{trigger} · {PURPOSES[origin["purpose"]]}'


def summary():
    origin = current()
    ref = f' · Run {origin["run_id"]}, attempt {origin["attempt"]}' if "run_id" in origin else ""
    return f'### {label(origin)}{ref}'


def experimental(report):
    origin = report.get("origin") if isinstance(report, dict) else None
    return isinstance(origin, dict) and origin.get("purpose") == "experiment"


def scientific_origin(value, suffix):
    """Only export allowlisted metadata consistent with the report filename."""
    if isinstance(value, dict) and value.get("purpose") in ("science", "recovery"):
        event = value.get("event")
        if event == "local" and suffix.startswith("local-"):
            return dict(event=event, purpose=value["purpose"])
        if event in ("schedule", "clock", "workflow_dispatch"):
            run, attempt = value.get("run_id"), value.get("attempt")
            if (isinstance(run, str) and re.fullmatch("[1-9][0-9]{0,19}", run)
                    and isinstance(attempt, str) and re.fullmatch("[1-9][0-9]{0,8}", attempt)
                    and suffix == f"{run}-{attempt}"):
                return dict(event=event, purpose=value["purpose"], run_id=run, attempt=attempt)
    return dict(event="unknown", purpose="unknown")


if __name__ == "__main__":
    print(summary())
