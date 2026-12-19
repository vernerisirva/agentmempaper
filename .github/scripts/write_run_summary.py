"""Write a bounded Paper Scout run summary to $GITHUB_STEP_SUMMARY.

GitHub drops a step summary larger than 1 MiB outright and marks the job with an error.
The previous inline step pasted every historical operational-metrics file, every log in
full and a listing of the whole site, which reached 5.6 MB. This keeps the same sections,
each with its own bound, and caps the total well below the limit so the credential
preflight and durable-state sections written by other steps still fit.

Nothing here is a source of truth: the full metrics stay committed under
reports/paper_scout and the full logs in the job log.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from paper_scout.workload import summary

#: Total bytes this step may append. Other steps add a few kilobytes; GitHub's limit is
#: 1024 KiB per job summary.
MAX_TOTAL = 600_000
MAX_METRICS = 120_000
MAX_LOG_TAIL = 20_000
MAX_LOGS = 12
MAX_CHANGED_FILES = 200


def _clip(text: str, limit: int, *, tail: bool = False) -> str:
    data = text.encode("utf-8")
    if len(data) <= limit:
        return text
    kept = data[-limit:] if tail else data[:limit]
    note = f"[… {len(data) - limit:,} bytes omitted; full text in the job log]"
    body = kept.decode("utf-8", errors="ignore")
    return f"{note}\n{body}" if tail else f"{body}\n{note}"


def _compact_metrics(payload):
    """Replace per-paper nominee lists with their length; keep every counter."""
    if isinstance(payload, dict):
        return {key: (f"<{len(value)} entries; see the committed report>"
                      if key == "nominated" and isinstance(value, list)
                      else _compact_metrics(value))
                for key, value in payload.items()}
    if isinstance(payload, list):
        return [_compact_metrics(item) for item in payload]
    return payload


def metrics_section(root: Path, run_id: str, attempt: str) -> str:
    """Only this run's metrics file; earlier days' files are history, not this run."""
    pattern = f"operational-metrics-*-{run_id}-{attempt}.json" if run_id else None
    files = sorted((root / "reports" / "paper_scout").glob(pattern)) if pattern else []
    if not files:
        if os.environ.get("ASSESS_OUTCOME") in {"success", "failure", "cancelled"}:
            return '{"note": "assessment metrics missing, verify execution and ledger before retrying"}'
        return '{"note": "assessment stage did not run"}'
    parts = []
    for path in files:
        try:
            text = json.dumps(_compact_metrics(json.loads(path.read_text())), indent=2)
        except (OSError, ValueError) as exc:
            text = f'{{"note": "unreadable metrics file {path.name}: {type(exc).__name__}"}}'
        parts.append(f"// {path.name}\n{text}")
    return _clip("\n".join(parts), MAX_METRICS)


def logs_section(root: Path) -> str:
    logs = sorted(root.glob("*.log"))
    parts = []
    for path in logs[:MAX_LOGS]:
        try:
            text = path.read_text(errors="replace")
        except OSError:
            continue
        parts.append(f"==> {path.name} <==\n{_clip(text, MAX_LOG_TAIL, tail=True)}")
    if len(logs) > MAX_LOGS:
        parts.append(f"[{len(logs) - MAX_LOGS} further logs omitted]")
    return "\n".join(parts)


def changed_files_section(root: Path) -> str:
    """Files this run changed under the published folders, not every file that exists."""
    try:
        status = subprocess.run(["git", "status", "--porcelain", "--", "digests", "reports", "docs"],
                                cwd=root, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return "(git status unavailable)"
    lines = [line for line in status.splitlines() if line.strip()]
    shown = lines[:MAX_CHANGED_FILES]
    more = len(lines) - len(shown)
    return "\n".join(shown + ([f"… and {more} more"] if more > 0 else [])) or "(no changes)"


def build(root: Path, run_id: str, attempt: str) -> str:
    text = "\n".join([
        "## Paper Scout", "", summary(), "",
        "### Operational metrics", "```json", metrics_section(root, run_id, attempt), "```", "",
        "### Command output (tail of each log)", "```text", logs_section(root), "```", "",
        "### Changed generated files", "```text", changed_files_section(root), "```", "",
    ])
    return _clip(text, MAX_TOTAL)


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    text = build(root, os.environ.get("GITHUB_RUN_ID", ""), os.environ.get("GITHUB_RUN_ATTEMPT", "1"))
    target = os.environ.get("GITHUB_STEP_SUMMARY")
    if not target:
        sys.stdout.write(text)
        return 0
    with open(target, "a", encoding="utf-8") as summary:
        summary.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
