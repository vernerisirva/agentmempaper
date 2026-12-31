"""Financial aggregates in the existing trusted backfill runner. Never emit private output."""
from __future__ import annotations

from contextlib import contextmanager
from enum import IntEnum
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import traceback

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import paper_scout_state as state  # noqa: E402

OWNER = state.PUBLIC_REPO.split("/")[0]
TAG = state.DEFAULT_TAG
PRIMARY = state.STATE_PATHS[0]
REPORT = re.compile(r"paper-scout-finance-v1-g([0-9]{8})\.json")
MAX_SIZE = 900_000
FIRST = date(2026, 12, 31)
DAYS = 16


class Status(IntEnum):
    AUTH_CONTEXT = 20
    AUTH_DESTINATION = 21
    AUTH_REPOSITORY = 22
    AUTH_AUDIENCE = 23
    AUTH_RELEASE = 24
    INVENTORY = 25
    CHECKPOINT_RESTORE = 26
    MANIFEST_VERIFICATION = 27
    DATABASE_INTEGRITY = 28
    AGGREGATE_COMPUTATION = 29
    VALIDATION = 30
    UPLOAD = 31
    READBACK_VERIFICATION = 32
    RETENTION = 33
    WORKSPACE = 34


class Failure(ValueError):
    def __init__(self, status):
        self.status = status
        super().__init__(status.name)


@contextmanager
def phase(status):
    """Only locally defined status codes can cross the reporting boundary."""
    try:
        yield
    except Failure:
        raise
    except Exception:
        raise Failure(status) from None


def require(test):
    if not test:
        raise ValueError("unverified financial report")


def valid_id(value):
    require(type(value) is int and value > 0)
    return value


def checked_copy(root, scratch, info, generation, manual):
    """Match the existing transport's v2 receipt and its post-install verification."""
    with phase(Status.MANIFEST_VERIFICATION):
        manifest = info["manifest"]
        proof = info["verification" if manual else "roundtrip"]
        src = manifest["source"]
        created = datetime.fromisoformat(manifest["created_at"])
        require(created.utcoffset() == timedelta() and created <= datetime.now(UTC)
                and info["restored" if manual else "persisted"] is True
                and info["generation"] == generation and not info.get("initialized")
                and manifest["version"] == proof["manifest_version"] == 2
                and manifest["schema"] == "paper-scout-state-snapshot"
                and manifest["created_at"] == proof["created_at"]
                and src == proof["source"] and src["repository"] == state.PUBLIC_REPO
                and src["ref"] == "refs/heads/main" and re.fullmatch("[a-f0-9]{40}", src["sha"])
                and src["run_id"].isdigit() and src["run_attempt"].isdigit()
                and manifest["databases"] == list(state.STATE_PATHS)
                and set(proof["databases"]) == set(state.STATE_PATHS))
        if not manual:
            require(src["run_id"] == os.environ["GITHUB_RUN_ID"] and src["sha"] == os.environ["GITHUB_SHA"]
                    and src["run_attempt"] == os.environ["GITHUB_RUN_ATTEMPT"])
        for name in state.STATE_PATHS:
            require(manifest["sha256"][name] == proof["databases"][name]["sha256"]
                    and manifest["row_counts"][name] == proof["databases"][name]["row_counts"])
    with phase(Status.DATABASE_INTEGRITY):
        source = root / PRIMARY
        path = scratch / "checkpoint.sqlite"
        require(not path.exists() and not path.is_symlink() and source.is_file() and not source.is_symlink()
                and source.resolve() == root.resolve() / PRIMARY)
        def stationary():
            for suffix in ("-wal", "-journal", "-shm"):
                side = Path(str(source) + suffix)
                require(not side.is_symlink() and not side.exists())
            stat = source.stat()
            require(stat.st_size == manifest["size_bytes"][PRIMARY])
            return (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)
        before = stationary()
        with source.open("rb") as inp, path.open("xb") as out:
            shutil.copyfileobj(inp, out, length=1024**2)
        path.chmod(0o400)
        require(before == stationary() and state._sha256(path) == manifest["sha256"][PRIMARY])
    return path, created.date()


def generate(path, cutoff):
    """Worker has no transport credentials. Keep a short rolling window, including the snapshot day."""
    from paper_scout.gemini_diagnostic import summarize
    start = max(FIRST, cutoff - timedelta(days=DAYS - 1))
    require(start <= cutoff)  # checked_copy validated the manifest clock before invoking this worker.
    result = []
    for i in range((cutoff - start).days + 1):
        day = (start + timedelta(days=i)).isoformat()
        data = summarize(path, day)
        require(data.get("day") == day)
        result.append(data)
    return result


def validate(records, cutoff):
    """Reject unexpected structure, keys or text even if a future worker returns it."""
    from paper_scout.gemini_observation import LANES
    fields = set("""calls estimated disputed pending reserved maxima_nano booked_nano bound_minus_estimate_nano
        unresolved_maximum_nano short_reservation shortfall_nano prompt completion total cached reasoning missing_prompt
        missing_completion missing_total missing_cached missing_reasoning cost_fields response_cost_nano
        missing_cost missing_usage contradictory_usage unexplained_tokens below_reported below_reported_nano
        invalid_envelope not_successful invalid_money comparable matched_debit_nano flat_usage_nano flex_estimates
        items scores_saved complete_with_missing_scores attempts_with_later_same_run_full_group recovery_unknown
        counts_toward_answer_limit elapsed_ms missing_elapsed legacy_tier_inferred tier_uncorroborated
        legacy_flex_echo retry_calls retry_rule_unknown retry_rule_permits cannot_price tier_rule_applied
        needs_reconciliation policy_match check_bill noninteger_counters""".split())
    fields.update(f"{side}_{value}" for side in ("requested", "served")
                  for value in ("standard", "default", "priority", "batch", "flex", "unknown"))

    def counts(values, allowed, model=False):
        for key, value in values.items():
            require(key in allowed or (model and re.fullmatch(
                r"(returned|version)_(gemini-3\.8-flash(-[0-9]{3})?|other|missing)", key)))
            require(type(value) is int and 0 <= value < 10**15)

    def fixed(values, keys):
        require(set(values) == set(keys.split()))
        require(all(v is None or type(v) is bool or (type(v) is int and 0 <= v < 10**15)
                    for v in values.values()))

    require(len(records) == min(DAYS, (cutoff - FIRST).days + 1) and len(records) > 0)
    for i, d in enumerate(reversed(records)):
        require(set(d) == set("schema day coverage rates_nano ledger lanes exposure history shadow".split()))
        require(d["schema"] == 1 and d["day"] == str(cutoff - timedelta(days=i))
                and d["rates_nano"] == [1500, 7500])
        fixed(d["coverage"], "calls gaps conflicts unmatched uncertain_maximum_nano matched table_present alternatives_blocked")
        fixed(d["exposure"], "google_nano conservative_nano pending frozen unresolved_nano carry_nano hold_nano "
              "disputes shared_router_nano scout_router_nano sampled_google_peak_nano")
        require(set(d["lanes"]) <= LANES)
        counts(d["ledger"], fields)
        for group in d["lanes"].values():
            counts(group, fields, True)
        c = d["coverage"]
        require(c["calls"] == d["ledger"].get("calls", 0) == c["gaps"] + c["matched"] + c["conflicts"]
                and c["matched"] == sum(s["calls"] for s in d["lanes"].values()))
        if c["gaps"] or c["conflicts"] or c["unmatched"]:
            require(c["alternatives_blocked"] is True)
        if c["calls"] == c["matched"]:
            for key in ("maxima_nano", "booked_nano", "unresolved_maximum_nano"):
                require(d["ledger"].get(key, 0) == sum(s.get(key, 0) for s in d["lanes"].values()))
        h = d["history"]
        require(set(h) in ({"summary", "matched_report", "by_status"},
                           {"summary", "matched_report", "by_status", "measurement_v1"})
                and type(h["matched_report"]) is bool)
        if "measurement_v1" in h:
            v = h["measurement_v1"]
            require(h["matched_report"] and set(v) in ({"retries"}, {"retries", "timing", "observed", "two", "four"}))
            retry = v["retries"]
            causes = ("budget", "deadline", "expiry", "provider", "accounting", "other")
            counts(retry, {"sent", "eligible", "second", "first_budget", "first_budget_busy",
                           "retry_duplicate", "retry_budget_busy", "retry_shared_busy"} |
                   {"retry_" + side + "_" + reason for side in ("direct", "shared") for reason in causes})
            skipped = sum(retry.get("retry_" + side + "_" + reason, 0)
                          for side in ("direct", "shared") for reason in causes)
            require(retry.get("second", 0) == sum(g.get("retry_calls", 0) for g in h["by_status"].values())
                    and retry.get("sent", 0) == h["summary"]["requests"]
                    and retry.get("eligible", 0) == skipped + retry.get("second", 0) + retry.get("retry_duplicate", 0)
                    and retry.get("eligible", 0) + retry.get("second", 0) <= retry.get("sent", 0)
                    and retry.get("first_budget_busy", 0) <= retry.get("first_budget", 0) <= h["summary"]["runs"]
                    and retry.get("retry_budget_busy", 0) <= retry.get("retry_direct_budget", 0)
                    and retry.get("retry_shared_busy", 0) <= sum(retry.get("retry_shared_"+x, 0) for x in causes))
            if "timing" in v:
                t = v["timing"]
                keys = set("hold_nano booked_nano unused_nano run_seconds".split())
                counts(t, keys)
                require(not c["alternatives_blocked"] and set(t) == keys
                        and t["booked_nano"] == sum(g["booked_nano"] for g in h["by_status"].values())
                        and t["hold_nano"] == t["booked_nano"] + t["unused_nano"])
                keys = set("""requests saved peak busy_peak_nano exposure_peak_nano duration_ms concurrent_starts
                    alone_fits_after_wait waves budget_barriers eligible retry_room retry_waiting_money other_overlap
                    starts_at_risk""".split())
                for label, width in (("observed", 4), ("two", 2), ("four", 4)):
                    a = v[label]
                    counts(a, keys)
                    require(set(a) == keys and 1 <= a["peak"] <= width and a["requests"] == retry["sent"]
                            and a["duration_ms"] >= v["observed"]["duration_ms"] > 0
                            and a["saved"] == h["summary"]["scored"] and a["eligible"] == retry.get("eligible", 0)
                            and a["busy_peak_nano"] <= a["exposure_peak_nano"] <= t["hold_nano"]
                            and a["retry_room"] + a["retry_waiting_money"] <= a["eligible"]
                            and a["alone_fits_after_wait"] <= a["retry_waiting_money"]
                            and a["starts_at_risk"] <= a["requests"] and a["other_overlap"] <= a["requests"])
        counts(h["summary"], set("runs requests failed scored exhausted_runs matched noncomplete saved report_mismatches".split()))
        for key, group in h["by_status"].items():
            require(re.fullmatch(r"complete|invalid_envelope|unnamed_model|truncated|transport|interrupted|"
                                 r"provider_error|other_finish|unknown|"
                                 r"(rate_limit|authorization|endpoint|timeout|server|other_http)_[1-5][0-9]{2}", key))
            counts(group, fields)
        pairs = [(10, 3), (9, 3), (8, 3), (7, 3), (7, 4), (8, 4)]
        prefix = {}
        for row, pair in zip(d["shadow"], pairs, strict=True):
            require(set(row) == {"gemini", "router", "observed_prefix", "observed_support", "incremental_router_work", "realized_savings"}
                    and (row["gemini"], row["router"]) == pair
                    and row["incremental_router_work"] is None and row["realized_savings"] is None
                    and set(row["observed_prefix"]) == set(d["lanes"]))
            evidence = (row["observed_prefix"], row["observed_support"])
            require(evidence == prefix.setdefault(pair[0], evidence))
            require(set(row["observed_support"]) == {lane for lane, values in row["observed_prefix"].items()
                                                     if values.get("admitted", 0)})
            if pair[0] < 10 and c["alternatives_blocked"]:
                require(not row["observed_support"])
            supported = 0
            for lane, group in row["observed_support"].items():
                counts(group, {"calls", "attempted_slots", "response_ok", "saved_scores",
                               "booked_nano", "unresolved_maximum_nano"})
                require(group["calls"] == row["observed_prefix"][lane]["admitted"]
                        and group["response_ok"] <= group["calls"] <= group["attempted_slots"]
                        and group.get("saved_scores", 0) <= group["attempted_slots"])
                scoring = lane in ("score", "historical", "recovered")
                require(("saved_scores" in group) == scoring
                        and group.get("saved_scores", 0) <= 24 * group["response_ok"])
                baseline = prefix[10][1][lane]
                require(all(value <= baseline.get(key, 0) for key, value in group.items()))
                amount = group.get("booked_nano", 0) + group.get("unresolved_maximum_nano", 0)
                supported += amount
                if pair[0] == 10:
                    require(group["calls"] == d["lanes"][lane]["calls"]
                            and amount == d["lanes"][lane]["booked_nano"] + d["lanes"][lane].get("shortfall_nano", 0))
            if pair[0] < 10:
                require(supported <= pair[0] * 10**9)
            for lane, group in row["observed_prefix"].items():
                counts(group, {"admitted", "deferred", "skipped", "unknown"})
                require(sum(group.values()) == d["lanes"][lane]["calls"])


def reconcile(files, embedded):
    """Both views must agree on every uploaded asset. Never touch a starter."""
    require(0 < len(files) < 30 and len({a["name"] for a in files}) == len(files)
            and len({valid_id(a["id"]) for a in files}) == len(files))
    uploaded = []
    for a in files:
        if a["state"] == "uploaded":
            uploaded.append(a)
            continue
        # The list endpoint also exposes historical, incomplete uploads.
        # A starter can have a nonzero declared size. Only tolerate existing
        # non-addressable placeholders from before reporting was introduced.
        changed = datetime.fromisoformat(a["updated_at"])
        require(a["state"] == "starter" and a["digest"] is None
                and changed.utcoffset() == timedelta() and changed.date() < FIRST
                and state._asset_generation(a["name"]) is None
                and not a["name"].lower().startswith(("paper-scout-state", "paper-scout-finance")))
    require(len(files) - len(uploaded) <= 2)

    def identity(a):
        return valid_id(a["id"]), a["name"], a["state"], a["size"], a["digest"]

    require(len(embedded) == len(uploaded)
            and {identity(a) for a in uploaded} == {identity(a) for a in embedded})
    # Count starters for headroom and bind all non-report entries across
    # inventory reads, including anything which is not a state generation.
    fixed = tuple(sorted(identity(a) for a in files if not REPORT.fullmatch(a["name"])))
    return uploaded, fixed


class Channel:
    """One existing private release. The diagnostic has no state write operation."""

    def __init__(self):
        with phase(Status.AUTH_DESTINATION):
            self.repo, self.token = state._destination()
            require(re.fullmatch(r"vernerisirva/[A-Za-z0-9][A-Za-z0-9_.-]*", self.repo)
                    and self.repo.lower() != state.PUBLIC_REPO)

    def cli(self, *args):
        env = {k: os.environ[k] for k in ("PATH", "HOME") if k in os.environ}
        env.update(GH_TOKEN=self.token, GH_HOST="github.com", GH_PROMPT_DISABLED="1")
        return subprocess.run(["gh", *args], env=env, capture_output=True, timeout=12, check=True).stdout

    def get(self, suffix=""):
        return json.loads(self.cli("api", "repos/" + self.repo + suffix))

    def inventory(self, *, uploading=False):
        with phase(Status.AUTH_REPOSITORY):
            r = self.get()
            require(r["private"] is True and r["visibility"] == "private" and r["full_name"] == self.repo
                    and r["owner"]["login"] == OWNER and r["owner"]["type"] == "User"
                    and not (r["fork"] or r["archived"] or r["disabled"]))
        with phase(Status.AUTH_AUDIENCE):
            people = self.get("/collaborators?per_page=2")
            require(len(people) == 1 and people[0]["id"] == r["owner"]["id"])
        with phase(Status.AUTH_RELEASE):
            release = self.get("/releases/tags/" + TAG)
            rid = valid_id(release["id"])
            require(release["tag_name"] == TAG and not release["draft"] and not release.get("immutable"))
        with phase(Status.INVENTORY):
            files = self.get(f"/releases/{rid}/assets?per_page=100")
            capacity = len(files)
            files, fixed = reconcile(files, release["assets"])
            latest = state.latest_snapshot(a["name"] for a in files)
            require(latest and latest[0] > 0 and latest[1] == state.generation_asset(latest[0]))
            snapshot, = [a for a in files if a["name"] == latest[1]]
            require(snapshot["state"] == "uploaded" and snapshot["size"] > 0
                    and re.fullmatch("sha256:[a-f0-9]{64}", snapshot["digest"]))
            reports = {}
            for a in files:
                match = REPORT.fullmatch(a["name"])
                if match:
                    require(a["state"] == "uploaded" and 0 < a["size"] <= MAX_SIZE
                            and re.fullmatch("sha256:[a-f0-9]{64}", a["digest"]))
                    reports[int(match[1])] = (valid_id(a["id"]), a["digest"], a["size"])
            require(not reports or max(reports) <= latest[0])
            if uploading and latest[0] not in reports:
                require(capacity < 20 and len(reports) <= 3)  # Leave room for state publication.
            return (latest[0], valid_id(r["id"]), rid, valid_id(snapshot["id"]), snapshot["digest"], fixed), reports

    def publish(self, binding, records, cutoff, scratch):
        with phase(Status.VALIDATION):
            validate(records, cutoff)
            gen = binding[0]
            body = json.dumps(dict(schema=1, generation=gen, through=str(cutoff), records=records),
                              allow_nan=False, sort_keys=True, separators=(",", ":")).encode()
            require(0 < len(body) <= MAX_SIZE)
        with phase(Status.INVENTORY):
            now, before = self.inventory(uploading=True)
            require(now == binding)
        with phase(Status.UPLOAD):
            if gen not in before:
                path = scratch / f"paper-scout-finance-v1-g{gen:08d}.json"
                with path.open("xb") as out:
                    out.write(body)
                # Unique name only. An ambiguous transport failure is never retried.
                self.cli("release", "upload", TAG, str(path), "--repo", self.repo)
                path.unlink()
        with phase(Status.READBACK_VERIFICATION):
            now, after = self.inventory()
            require(now == binding and set(after) == set(before) | {gen}
                    and all(after[k] == v for k, v in before.items()))
            key, digest, size = after[gen]
            require(size == len(body) and digest == "sha256:" + sha256(body).hexdigest())
            received = self.cli("api", f"repos/{self.repo}/releases/assets/{key}",
                                "-H", "Accept: application/octet-stream")
            require(received == body)
        with phase(Status.RETENTION):
            # Re-read identity before deletion. Never prune by a wildcard or select a snapshot.
            expected = after.copy()
            for old in sorted(after)[:-2]:
                now, current = self.inventory()
                require(now == binding and current == expected and current[old] == before[old]
                        and old < gen and len(current) > 2)
                self.cli("api", "--method", "DELETE", f"repos/{self.repo}/releases/assets/{current[old][0]}")
                del expected[old]
            now, final = self.inventory()
            require(now == binding and final == expected and len(final) <= 2)


def restore_checkpoint(receipt):
    """Child-only entry. Keep the existing transport and discard both streams."""
    try:
        return state.restore(TAG, False, receipt)
    except state.StateError as exc:
        # The transport chains restore_snapshot errors. Identify database
        # checks without matching or emitting even a fragment of error text.
        cause = exc.__cause__
        if cause is not None:
            from paper_scout import runtime_snapshot
            frames = traceback.walk_tb(cause.__traceback__)
            if isinstance(cause, sqlite3.DatabaseError) or any(
                    f.f_code is runtime_snapshot.verify_database.__code__ for f, _ in frames):
                return Status.DATABASE_INTEGRITY
            if isinstance(cause, ValueError):
                return Status.MANIFEST_VERIFICATION
        return Status.CHECKPOINT_RESTORE


def python_env():
    # setup-python on Linux may require its own libpython. Do not copy
    # ambient environment variables into the credential-free worker.
    return {"LD_LIBRARY_PATH": str(Path(sys.base_prefix) / "lib")} if sys.platform == "linux" else {}


def restore(root, receipt, env):
    code = ("import runpy,sys; from pathlib import Path; "
            "restore=runpy.run_path(sys.argv[1])['restore_checkpoint']; "
            "sys.exit(restore(Path(sys.argv[2])))")
    task = subprocess.run([sys.executable, "-IB", "-c", code, str(Path(__file__).resolve()), str(receipt)],
                          cwd=root, env={**python_env(), **env}, timeout=240,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if task.returncode in (Status.MANIFEST_VERIFICATION, Status.DATABASE_INTEGRITY):
        raise Failure(Status(task.returncode))
    require(task.returncode == 0)


def publish(manual):
    with phase(Status.AUTH_CONTEXT):
        require(os.environ["GITHUB_ACTIONS"] == "true" and os.environ["GITHUB_REPOSITORY"] == state.PUBLIC_REPO
                and os.environ["GITHUB_REF"] == "refs/heads/main" and os.environ["GITHUB_RUN_ATTEMPT"] == "1"
                and os.environ["GITHUB_WORKFLOW_REF"] ==
                f"{state.PUBLIC_REPO}/.github/workflows/paper-scout-backfill.yml@refs/heads/main")
        if manual:
            require(os.environ["GITHUB_EVENT_NAME"] == "workflow_dispatch"
                    and os.environ["GITHUB_ACTOR"] == os.environ["GITHUB_TRIGGERING_ACTOR"] == OWNER)
        else:
            require(os.environ["GITHUB_EVENT_NAME"] == "schedule")
    os.umask(0o077)
    temp = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    require(temp.is_absolute() and not temp.is_relative_to(Path.cwd()))
    channel = Channel()
    binding, _ = channel.inventory(uploading=True)
    with tempfile.TemporaryDirectory(dir=temp) as private:
        work = Path(private)
        with phase(Status.CHECKPOINT_RESTORE):
            if manual:
                # Use only the normal trusted restore. No initialization, persist or provider access.
                root = work / "isolated"
                root.mkdir()
                receipt = work / "receipt.json"
                env = dict(PATH=os.environ["PATH"], HOME=os.environ["HOME"], RUNNER_TEMP=private, TMPDIR=private,
                           PAPER_SCOUT_STATE_TOKEN=channel.token, PAPER_SCOUT_STATE_REPO=channel.repo)
                restore(root, receipt, env)
                marker = work / state.GENERATION_MARKER
            else:
                root = Path.cwd()
                receipt = temp / "state-persist.json"
                marker = temp / state.GENERATION_MARKER
        with phase(Status.MANIFEST_VERIFICATION):
            require(not marker.is_symlink() and not receipt.is_symlink()
                    and json.loads(marker.read_bytes())["generation"] == binding[0])
            info = json.loads(receipt.read_bytes())
        path, cutoff = checked_copy(root, work, info, binding[0], manual)
        if manual:
            shutil.rmtree(root)
        # Isolated worker, no credentials, no artifact or step output. Validate
        # bytes again after the worker finishes, before publication is possible.
        # Linux runner, anonymous temporary file. No diagnostic stdout or CLI.
        with phase(Status.AGGREGATE_COMPUTATION):
            with tempfile.TemporaryFile(dir=work) as out:
                code = ("import json,os,runpy,sys; from datetime import date; from pathlib import Path; "
                        "worker=runpy.run_path(sys.argv[1])['generate']; "
                        "data=worker(Path('checkpoint.sqlite'),date.fromisoformat(sys.argv[2])); "
                        "json.dump(data,os.fdopen(int(sys.argv[3]),'w'),allow_nan=False)")
                subprocess.run([sys.executable, "-IB", "-c", code, str(Path(__file__).resolve()),
                                cutoff.isoformat(), str(out.fileno())], env=python_env(), cwd=work, timeout=40,
                               pass_fds=(out.fileno(),), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                out.seek(0)
                payload = out.read(MAX_SIZE + 1)
        with phase(Status.DATABASE_INTEGRITY):
            require(state._sha256(path) == info["manifest"]["sha256"][PRIMARY])
            path.unlink()
        with phase(Status.VALIDATION):
            require(len(payload) <= MAX_SIZE)
            records = json.loads(payload)
        channel.publish(binding, records, cutoff, work)


if __name__ == "__main__":
    try:
        with phase(Status.AUTH_CONTEXT):
            require(sys.argv[1:] in (["manual"], ["persisted"]))
        with phase(Status.WORKSPACE):
            publish(sys.argv[1] == "manual")
    except Failure as failure:
        sys.exit(int(failure.status))
