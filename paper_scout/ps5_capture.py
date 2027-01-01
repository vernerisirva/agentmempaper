"""Private runner-local taps. No transport, enrollment, dispatch or database writes."""
from datetime import UTC, datetime
from paper_scout.ps5_wire import FIRST, LAST
import json
import os
from pathlib import Path
import sys

PUBLIC = "vernerisirva/agentmempaper"
FLOW = PUBLIC + "/.github/workflows/paper-scout.yml@refs/heads/main"


class CapturePool(list):
    ps5_ranked = None


def enabled(day=None):
    from paper_scout.workload import current
    env = os.environ
    source = current()
    today = datetime.now(UTC).date()
    return (FIRST <= today <= LAST and day in (None, today)
            and env.get("PAPER_SCOUT_PS5_TAP") == "v1"
            and env.get("GITHUB_REPOSITORY") == PUBLIC
            and env.get("GITHUB_WORKFLOW_REF") == FLOW
            and env.get("GITHUB_REF") == "refs/heads/main"
            and env.get("NORMAL_DAILY") == "true"
            and source["event"] in ("clock", "schedule")
            and source["purpose"] == "science" and source["attempt"] == "1"
            and bool(env.get("RUNNER_TEMP")))


def location(kind):
    root = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    if root.is_relative_to(Path.cwd()) or kind not in ("plan", "claim", "walk"):
        raise ValueError()
    return root / ("ps5-v1-" + kind + ".json")


def save(kind, data):
    raw = json.dumps(data, allow_nan=False, separators=(",", ":")).encode()
    if len(raw) > 14_000_000:
        raise ValueError()
    path = location(kind)
    with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as file:
        file.write(raw)


def capture(at, pool, selected, known, ids, prior, maximum, original, source):
    """No wait or return channel. Only the copy-on-write child evaluates new orders."""
    if (sys.platform != "linux" or not enabled(at.date())
            or os.getenv("PAPER_SCOUT_ASSESSMENT_IDS") != "automatic"
            or any(os.getenv(k) for k in ("PAPER_SCOUT_STATE_TOKEN", "GEMINI_API_KEY",
                                          "OPENROUTER_API_KEY", "PAPER_SCOUT_DAILY_RESERVATION"))):
        return
    if os.fork():
        return
    try:
        # Never retain Actions pipes, standard output or command files in the child.
        os.closerange(0, 1048576)
        for _ in range(3):
            os.open(os.devnull, os.O_RDWR)
        import resource
        import signal
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        temp = os.environ["RUNNER_TEMP"]
        os.environ.clear()
        os.environ["RUNNER_TEMP"] = temp
        signal.alarm(90)
        os.nice(15)
        resource.setrlimit(resource.RLIMIT_CPU, (45, 50))
        resource.setrlimit(resource.RLIMIT_FSIZE, (14_000_000, 14_000_000))
        sys.dont_write_bytecode = True
        from paper_scout.ps5_study import snapshot
        save("plan", snapshot(at, pool, selected, known, ids, prior, maximum, original, source))
    finally:
        os._exit(0)


def claim(path, day, owner):
    """The existing trace supplies the first month. Never extend its storage window."""
    from paper_scout import queue_trace as trace
    if day <= trace.LAST or not owner or not enabled(day):
        return
    from contextlib import closing
    import sqlite3
    from paper_scout.queue_comparison import token
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True, timeout=0)) as db:
        prior, aliases = db.execute(
            "SELECT attempts,candidates FROM operational_daily_budget WHERE day=? AND owner=? AND started=0",
            (str(day), owner)).fetchone()
        previous = db.execute("SELECT scout_router FROM operational_provider_days WHERE day=?",
                              (str(day),)).fetchone()
    save("claim", dict(at=datetime.now(UTC).isoformat(), prior=prior, binding=token(owner),
                       plan=token(json.loads(aliases)), router=previous[0] if previous else 0))


def walk(day, owner, metrics, budget):
    from paper_scout import queue_trace as trace
    if day <= trace.LAST or not enabled(day):
        return
    from paper_scout.queue_comparison import token
    save("walk", dict(at=datetime.now(UTC).isoformat(), binding=token(owner),
                      events=metrics._queue_events, google=[token(v) for v in metrics._queue_google],
                      router=metrics._queue_router, total=budget.total_assessed,
                      calls=budget.openrouter_calls, spend=budget.openrouter_spend_usd))
