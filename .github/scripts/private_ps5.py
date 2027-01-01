"""Append-only PS5 transport in the existing serialized ordinary writer. No state upload."""
from datetime import UTC, datetime, date
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import private_finance as finance
from paper_scout import ps5_capture as capture, ps5_wire as wire
from paper_scout.ps5_wire import REPORT, VAULT, SIZE, require
from paper_scout.workload import current

ROOT = HERE.parents[1]
ASSET = re.compile(r"ps5-v1-(\d{4}-\d\d-\d\d)\.json")


def encode(value, limit=SIZE):
    raw = json.dumps(value, separators=(",", ":"), sort_keys=True, allow_nan=False).encode()
    require(0 < len(raw) <= limit)
    return raw


class Channel(finance.Channel):
    def index(self, tag, binding, create=False):
        require(tag in (REPORT, VAULT))
        try:
            release = self.get("/releases/tags/" + tag)
        except subprocess.CalledProcessError as e:
            require(create and b"HTTP 404" in (e.stderr or b""))
            self.cli("api", "--method", "POST", "repos/" + self.repo + "/releases",
                     "-f", "tag_name=" + tag, "-f", "name=" + tag, "-f", "make_latest=false")
            release = self.get("/releases/tags/" + tag)
        rid = finance.valid_id(release["id"])
        require(release["tag_name"] == release["name"] == tag and rid != binding[2]
                and not release["draft"] and not release.get("immutable"))
        entries = self.get(f"/releases/{rid}/assets?per_page=100")
        require(len(entries) <= 60 and len(entries) == len(release["assets"]))

        def checked(items):
            result = {}
            for item in items:
                m = ASSET.fullmatch(item["name"])
                require(m and wire.FIRST <= date.fromisoformat(m[1]) <= wire.LAST
                        and item["state"] == "uploaded" and 0 < item["size"] <= (SIZE if tag==REPORT else wire.PRIVATE_SIZE)
                        and re.fullmatch("sha256:[a-f0-9]{64}", item["digest"]))
                result[m[1]] = (finance.valid_id(item["id"]), item["digest"][7:], item["size"])
            require(len({x[0] for x in result.values()}) == len(result) == len(items))
            return result
        data = checked(entries)
        require(data == checked(release["assets"]))
        return rid, data

    def read_report(self, item):
        ident, digest, size = item
        raw = self.cli("api", f"repos/{self.repo}/releases/assets/{ident}",
                       "-H", "Accept: application/octet-stream")
        require(len(raw) == size and sha256(raw).hexdigest() == digest)
        return raw

    def put(self, tag, binding, before, day, value, work):
        require(self.inventory()[0] == binding)
        require(self.index(tag, binding) == before and day not in before[1])
        path = work / f"ps5-v1-{day}.json"
        with path.open("xb") as file:
            file.write(value)
        self.cli("release", "upload", tag, str(path), "--repo", self.repo)
        path.unlink()
        rid, after = self.index(tag, binding)
        require(rid == before[0] and set(after) == set(before[1]) | {day}
                and all(after[d] == v for d,v in before[1].items()))
        require(self.read_report(after[day]) == value)
        return after[day][1]


def project(path, captured, generation, owner, event, start, temp):
    """Credential-free projection on a verified copy. No trusted data on stdout."""
    with tempfile.TemporaryFile(dir=path.parent) as output:
        code = ("import json,os,sys; from pathlib import Path; sys.path.insert(0,sys.argv[1]); "
                "from paper_scout.ps5_study import project; "
                "v=project(Path('checkpoint.sqlite'),Path(sys.argv[1])/'reports'/'paper_scout',"
                "*json.loads(sys.argv[2])); "
                "json.dump(v,os.fdopen(int(sys.argv[3]),'w'),allow_nan=False)")
        subprocess.run([sys.executable, "-IB", "-c", code, str(ROOT),
                        json.dumps([captured,generation,owner,event,start]), str(output.fileno())],
                       env=dict(PATH=os.environ["PATH"], RUNNER_TEMP=str(temp)),
                       pass_fds=(output.fileno(),), cwd=path.parent, timeout=15, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        output.seek(0)
        return json.loads(output.read(wire.PRIVATE_SIZE + SIZE), object_pairs_hook=wire.unique)


def publish():
    if not capture.enabled():
        return
    os.umask(0o077)
    temp = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    require(ROOT == Path.cwd() and not temp.is_relative_to(ROOT))
    receipt = temp / "state-persist.json"
    marker = temp / finance.state.GENERATION_MARKER
    require(not marker.is_symlink() and not receipt.is_symlink())
    info = json.loads(receipt.read_bytes(), object_pairs_hook=wire.unique)
    gen = info["generation"]
    require(json.loads(marker.read_bytes())["generation"] == gen)
    captured = info["manifest"]["created_at"]
    day = datetime.now(UTC).date()
    require(datetime.fromisoformat(captured).date() == day)
    src = current()
    owner = [str(day),src["run_id"],src["attempt"]]
    require(capture.location("plan").is_file())
    revision = subprocess.check_output(["git","rev-parse","HEAD"], timeout=4).decode().strip()
    require(not subprocess.check_output(["git","status","--porcelain","--",
                                         "paper_scout","experiments/queue_observer_v1",
                                         ".github","config"], timeout=5).strip())
    channel = Channel()
    binding, _ = channel.inventory()
    require(binding[0] == gen)
    with tempfile.TemporaryDirectory(dir=temp) as td:
        work = Path(td)
        path, _ = finance.checked_copy(ROOT, work, info, gen, False)
        public = channel.index(REPORT, binding, create=True)
        sealed = channel.index(VAULT, binding, create=True)
        require(public[0] != sealed[0] and set(public[1]) <= set(sealed[1]))
        rows = []
        if public[1]:
            latest = max(public[1])
            require(latest < str(day))
            rows = json.loads(channel.read_report(public[1][latest]), object_pairs_hook=wire.unique)
            wire.validate(rows)
            require([r["day"] for r in rows] == sorted(public[1])
                    and all(r["binding"] == sealed[1][r["day"]][1] for r in rows))
        start = wire.incoming(rows[-1] if rows else None, day)
        private, summary = project(path, captured, gen, owner, src["event"], start, temp)
        require(summary["start"] == start)
        if rows and day > wire.START and (day - date.fromisoformat(rows[-1]["day"])).days == 1:
            # Do not publish a successor derived from a broken reference series.
            require(rows[-1]["profile"] == summary["profile"]
                    and rows[-1]["rotation"][1] == summary["rotation"][0])
        wire.check_private(private, dict(summary,day=str(day)))
        evidence = encode(dict(version=1,day=str(day),run=owner[1],generation=gen,**private),wire.PRIVATE_SIZE)
        digest = sha256(evidence).hexdigest()
        rows.append(dict(version=1,day=str(day),run=owner[1],attempt=owner[2],event=src["event"],
                         generation=gen,source=os.environ["GITHUB_SHA"],checkout=revision,
                         captured=captured,binding=digest,**summary))
        wire.validate(rows)
        report = encode(rows)
        require(channel.put(VAULT,binding,sealed,str(day),evidence,work) == digest)
        channel.put(REPORT,binding,public,str(day),report,work)


if __name__ == "__main__":
    try:
        publish()
    except Exception:
        sys.exit(1)
