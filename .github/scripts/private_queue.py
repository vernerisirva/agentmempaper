"""Owner-only, fixed-name queue reporting. No state publication or finance asset writes."""

from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import private_finance as finance
from private_finance import state, phase, Failure, Status, require, valid_id
from paper_scout import queue_schema

TAG = "paper-scout-queue-v1"
VERIFIED = TAG + "-verified"
REPORT = re.compile(r"paper-scout-queue-v1-g([0-9]{8})\.json")
MAX_SIZE = queue_schema.MAX_SIZE
ROOT = HERE.parents[1]


def generate(path, captured, generation):
    from paper_scout.queue_aggregate import generate as project
    from paper_scout.queue_report import Checkpoint, stamp

    # Previous UTC dates have elapsed. Positive closure still requires the matched,
    # settled run, unheld daily counter and independent execution evidence.
    cutoff = stamp(captured).date()
    proof = Checkpoint(generation, captured, True, str(cutoff - timedelta(days=1)))
    return project(path, proof, ROOT / "reports" / "paper_scout")


class Channel(finance.Channel):
    """The state inventory is only a witness. Queue files live under a dedicated tag."""

    def queue_inventory(self, binding, *, bootstrap=False):
        now, _ = self.inventory()
        require(now == binding)
        try:
            release = self.get("/releases/tags/" + TAG)
        except subprocess.CalledProcessError as e:
            require(bootstrap and b"HTTP 404" in (e.stderr or b""))
            # Never create the destination repository or initialize state.
            self.cli(
                "api",
                "--method",
                "POST",
                "repos/" + self.repo + "/releases",
                "-f",
                "tag_name=" + TAG,
                "-f",
                "name=" + TAG,
                "-f",
                "make_latest=false",
            )
            release = self.get("/releases/tags/" + TAG)
        rid = valid_id(release["id"])
        require(
            release["name"] in (TAG, VERIFIED)
            and release["tag_name"] == TAG
            and rid != binding[2]
            and not release["draft"]
            and not release.get("immutable")
        )
        files = self.get(f"/releases/{rid}/assets?per_page=100")
        require(len(files) <= 3 and len(files) == len(release["assets"]))

        def index(entries):
            result = {}
            for a in entries:
                m = REPORT.fullmatch(a["name"])
                require(
                    m
                    and 0 < int(m[1]) <= binding[0]
                    and a["state"] == "uploaded"
                    and 0 < a["size"] <= MAX_SIZE
                    and re.fullmatch("sha256:[a-f0-9]{64}", a["digest"])
                )
                result[int(m[1])] = valid_id(a["id"]), a["digest"], a["size"]
            require(len({v[0] for v in result.values()}) == len(entries) == len(result))
            return result

        reports = index(files)
        require(reports == index(release["assets"]))
        return rid, reports

    def active(self):
        try:
            release = self.get("/releases/tags/" + TAG)
        except subprocess.CalledProcessError as e:
            if b"HTTP 404" in (e.stderr or b""):
                return False
            raise
        return release["tag_name"] == TAG and release["name"] == VERIFIED

    def send(self, binding, body, work, manual):
        gen = binding[0]
        with phase(Status.INVENTORY):
            rid, before = self.queue_inventory(binding, bootstrap=manual)
            require(
                (manual and not before and not self.active())
                or (not manual and before and self.active() and (len(before) < 3 or gen in before))
            )
        with phase(Status.UPLOAD):
            if gen not in before:
                path = work / f"paper-scout-queue-v1-g{gen:08d}.json"
                with path.open("xb") as f:
                    f.write(body)
                self.cli("release", "upload", TAG, str(path), "--repo", self.repo)
                path.unlink()
        with phase(Status.READBACK_VERIFICATION):
            same, after = self.queue_inventory(binding)
            require(
                rid == same
                and set(after) == set(before) | {gen}
                and all(after[k] == v for k, v in before.items())
            )
            ident, digest, size = after[gen]
            require(size == len(body) and digest == "sha256:" + sha256(body).hexdigest())
            require(
                body
                == self.cli(
                    "api",
                    f"repos/{self.repo}/releases/assets/{ident}",
                    "-H",
                    "Accept: application/octet-stream",
                )
            )
        with phase(Status.RETENTION):
            expected = after.copy()
            for old in sorted(after)[:-2]:
                require(
                    self.queue_inventory(binding) == (rid, expected)
                    and old < gen
                    and old in before
                    and expected[old] == before[old]
                    and len(expected) > 2
                )
                self.cli(
                    "api", "--method", "DELETE", f"repos/{self.repo}/releases/assets/{expected[old][0]}"
                )
                del expected[old]
            require(self.queue_inventory(binding) == (rid, expected))
            # The first verified round trip is the last operation before activation.
            # A failed readback or a dangling upload cannot enable the scheduled path.
            if manual:
                activated = json.loads(
                    self.cli(
                        "api",
                        "--method",
                        "PATCH",
                        f"repos/{self.repo}/releases/{rid}",
                        "-f",
                        "name=" + VERIFIED,
                        "-f",
                        "make_latest=false",
                    )
                )
                require(
                    activated["tag_name"] == TAG
                    and activated["id"] == rid
                    and activated["name"] == VERIFIED
                )


def publish(manual):
    with phase(Status.AUTH_CONTEXT):
        env = os.environ
        require(
            env["GITHUB_ACTIONS"] == "true"
            and env["GITHUB_REPOSITORY"] == state.PUBLIC_REPO
            and env["GITHUB_REF"] == "refs/heads/main"
            and env["GITHUB_RUN_ATTEMPT"] == "1"
            and env["GITHUB_WORKFLOW_REF"]
            == f"{state.PUBLIC_REPO}/.github/workflows/paper-scout-backfill.yml@refs/heads/main"
        )
        if manual:
            require(
                env["GITHUB_EVENT_NAME"] == "workflow_dispatch"
                and env["GITHUB_ACTOR"] == env["GITHUB_TRIGGERING_ACTOR"] == finance.OWNER
                and env["QUEUE_ONLY"] == "true"
            )
        else:
            require(env["GITHUB_EVENT_NAME"] == "schedule")
            if datetime.now(UTC).date() > date(2027, 2, 2):
                return
    os.umask(0o077)
    temp = Path(env["RUNNER_TEMP"]).resolve(strict=True)
    require(not temp.is_relative_to(Path.cwd()))
    channel = Channel()
    binding, _ = channel.inventory()
    if not manual and not channel.active():
        return
    generation = binding[0]
    with tempfile.TemporaryDirectory(dir=temp) as private:
        work = Path(private)
        with phase(Status.CHECKPOINT_RESTORE):
            root = Path.cwd()
            receipt = temp / "state-persist.json"
            marker = temp / state.GENERATION_MARKER
            if manual:
                root = work / "isolated"
                root.mkdir()
                receipt = work / "receipt.json"
                finance.restore(
                    root,
                    receipt,
                    dict(
                        PATH=env["PATH"],
                        HOME=env["HOME"],
                        RUNNER_TEMP=private,
                        TMPDIR=private,
                        PAPER_SCOUT_STATE_TOKEN=channel.token,
                        PAPER_SCOUT_STATE_REPO=channel.repo,
                    ),
                )
                marker = work / state.GENERATION_MARKER
        with phase(Status.MANIFEST_VERIFICATION):
            require(
                not marker.is_symlink()
                and not receipt.is_symlink()
                and json.loads(marker.read_bytes())["generation"] == generation
            )
            info = json.loads(receipt.read_bytes())
        path, cutoff = finance.checked_copy(root, work, info, generation, manual)
        if manual:
            shutil.rmtree(root)
        captured = info["manifest"]["created_at"]
        with phase(Status.AGGREGATE_COMPUTATION):
            with tempfile.TemporaryFile(dir=work) as out:
                code = (
                    "import json,os,runpy,sys; from pathlib import Path; "
                    "worker=runpy.run_path(sys.argv[1])['generate']; "
                    "rows=worker(Path('checkpoint.sqlite'),sys.argv[2],int(sys.argv[3])); "
                    "json.dump(rows,os.fdopen(int(sys.argv[4]),'w'),allow_nan=False)"
                )
                subprocess.run(
                    [
                        sys.executable,
                        "-IB",
                        "-c",
                        code,
                        str(Path(__file__).resolve()),
                        captured,
                        str(generation),
                        str(out.fileno()),
                    ],
                    env=finance.python_env(),
                    cwd=work,
                    pass_fds=(out.fileno(),),
                    timeout=45,
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                out.seek(0)
                data = out.read(MAX_SIZE + 1)
        with phase(Status.DATABASE_INTEGRITY):
            require(state._sha256(path) == info["manifest"]["sha256"][finance.PRIMARY])
            path.unlink()
        with phase(Status.VALIDATION):
            require(len(data) <= MAX_SIZE)
            rows = json.loads(data)
            queue_schema.validate(rows, cutoff, generation)
            require(all(r["status"] != "invalid_evidence" for r in rows) if manual else True)
            body = json.dumps(
                dict(schema=1, generation=generation, through=str(cutoff), records=rows),
                allow_nan=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode()
            require(0 < len(body) <= MAX_SIZE)
        channel.send(binding, body, work, manual)


if __name__ == "__main__":
    try:
        with phase(Status.AUTH_CONTEXT):
            require(sys.argv[1:] in (["manual"], ["persisted"]))
        with phase(Status.WORKSPACE):
            publish(sys.argv[1] == "manual")
    except Failure as failure:
        sys.exit(int(failure.status))
