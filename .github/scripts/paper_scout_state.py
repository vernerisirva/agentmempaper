#!/usr/bin/env python3
"""Restore and persist Paper Scout runtime state from a PRIVATE remote destination.

The runtime state is the assessment databases. It is private data and must never reach a
public GitHub release, GitHub Pages or a tracked file in the public repository. This
script is the only supported transport, and it refuses to run against the public
repository at all, so a missing configuration cannot silently fall back to the old
public-release behaviour.

Destination
    A dedicated private GitHub repository, named by PAPER_SCOUT_STATE_REPO, holding a
    short history of immutable, generation-numbered release assets under one tag. Privacy comes from the repository's own
    access control: an unauthenticated request for a private repository's release asset
    is rejected by GitHub, so the archive is not readable without the token. The token is
    a fine-grained PAT scoped to that one repository with Contents: read and write, and
    nothing else, supplied as PAPER_SCOUT_STATE_TOKEN.

Fail-closed
    Every failure mode here stops the run rather than continuing on state it cannot
    account for. A restore that cannot reach the destination, finds a corrupt or partial
    archive, or fails verification is an error. Empty state is created only when the
    caller explicitly asks for it with --allow-initialize, which the scheduled workflow
    never passes, because initializing empty databases over a real history is the one
    mistake that silently destroys the scientific record.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from paper_scout.runtime_snapshot import (  # noqa: E402
    STATE_PATHS, pack_snapshot, restore_snapshot, snapshot_manifest,
)

#: Each state path's track name. Derived names are not used: the agent_memory database
#: lives at data/paper_scout.sqlite3, whose parent directory is "data", so a path-derived
#: label would publish restore_sha256_data and no consumer keyed on the track would match.
TRACK_FOR_STATE_PATH = {
    "data/paper_scout.sqlite3": "agent_memory",
    "data/deep_research/paper_scout.sqlite3": "deep_research",
    "data/engram/paper_scout.sqlite3": "engram",
    "data/computer_vision/paper_scout.sqlite3": "computer_vision",
}

#: The single mutable asset used before snapshots were numbered. It is read as generation 0
#: and is never written again.
LEGACY_ASSET = "paper-scout-state.tar.gz"
ASSET_NAME = LEGACY_ASSET
#: Each persist uploads a new asset rather than replacing the current one, because
#: `gh release upload --clobber` deletes the existing asset before uploading: a failed
#: upload would then leave no snapshot at all. A unique name also makes a concurrent
#: writer's upload fail instead of silently replacing another run's receipts.
GENERATION_ASSET = re.compile(r"^paper-scout-state-g(\d{8})\.tar\.gz$")
KEEP_GENERATIONS = 5
#: Which generation this job restored or last persisted. Restore and persist run in the
#: same job, so the runner's temporary directory carries it between the two steps.
GENERATION_MARKER = "paper-scout-state-generation.json"
DEFAULT_TAG = "paper-scout-runtime-state"
STATE_REPO_ENV = "PAPER_SCOUT_STATE_REPO"
STATE_TOKEN_ENV = "PAPER_SCOUT_STATE_TOKEN"
#: The public repository. Naming it here lets the script refuse it explicitly rather than
#: relying on whoever edits the workflow to remember why the destination has to differ.
#: Compared case-insensitively, because GitHub repository names are.
PUBLIC_REPO = "vernerisirva/agentmempaper"


class StateError(RuntimeError):
    """A state transport failure. Always fatal; never recovered by initializing state."""


def _is_missing_release(stderr: str) -> bool:
    """Whether gh reported an absent release rather than a failure to ask.

    The distinction matters in both directions: reading an access failure as "no snapshot
    yet" is how a healthy history gets replaced by empty databases, and reading it as
    "release missing" on persist hides the real transport error behind a create attempt.
    """
    lowered = (stderr or "").lower()
    if "403" in lowered or "forbidden" in lowered or "unauthor" in lowered:
        return False
    return "not found" in lowered or "404" in lowered


def _run(args: list[str], token: str, check: bool = True) -> subprocess.CompletedProcess:
    """Invoke gh with the state token only, never the workflow's own GITHUB_TOKEN.

    GH_TOKEN is replaced rather than augmented so a inherited workflow token cannot be
    used against the private destination, and the value is never echoed.
    """
    env = {**os.environ, "GH_TOKEN": token, "GITHUB_TOKEN": token}
    return subprocess.run(args, env=env, check=check, capture_output=True, text=True)


def _destination() -> tuple[str, str]:
    repo = (os.environ.get(STATE_REPO_ENV, "") or "").strip()
    token = (os.environ.get(STATE_TOKEN_ENV, "") or "").strip()
    if not repo:
        raise StateError(
            f"{STATE_REPO_ENV} is not set. Private durable state has no destination, and "
            "the public release is not an acceptable fallback for assessment databases.")
    if repo.lower() == PUBLIC_REPO.lower():
        raise StateError(
            f"{STATE_REPO_ENV} points at the public repository {PUBLIC_REPO}. Runtime "
            "state must go to a private destination.")
    if not token:
        raise StateError(
            f"{STATE_TOKEN_ENV} is not set. The private state repository cannot be "
            "reached, and no unauthenticated fallback exists.")
    return repo, token


def assert_private(repo: str, token: str) -> None:
    """Confirm the destination really is private before anything is written to it.

    Checked on every persist rather than once at setup: a repository that is flipped to
    public later would otherwise start publishing the databases silently.
    """
    probe = _run(["gh", "repo", "view", repo, "--json", "isPrivate,visibility"], token, check=False)
    if probe.returncode != 0:
        raise StateError(f"cannot read {repo}; check {STATE_TOKEN_ENV} scope: {probe.stderr.strip()[:400]}")
    try:
        detail = json.loads(probe.stdout)
    except ValueError as exc:
        raise StateError(f"unreadable repository metadata for {repo}") from exc
    if not detail.get("isPrivate", False):
        raise StateError(f"refusing to write runtime state: {repo} is {detail.get('visibility')}, not private")


def generation_asset(generation: int) -> str:
    return f"paper-scout-state-g{generation:08d}.tar.gz"


def _asset_generation(name: str) -> int | None:
    if name == LEGACY_ASSET:
        return 0
    match = GENERATION_ASSET.match(name)
    return int(match.group(1)) if match else None


def latest_snapshot(names) -> tuple[int, str] | None:
    """The newest snapshot among a release's asset names, or None when there is none."""
    found = [(_asset_generation(name), name) for name in names]
    found = [item for item in found if item[0] is not None]
    return max(found) if found else None


def _release_assets(repo: str, tag: str, token: str) -> list[str] | None:
    """Asset names on the snapshot release, or None when the release does not exist."""
    view = _run(["gh", "release", "view", tag, "--repo", repo, "--json", "assets"], token, check=False)
    if view.returncode != 0:
        if not _is_missing_release(view.stderr):
            raise StateError(f"cannot determine whether private state exists: {view.stderr.strip()[:400]}")
        return None
    try:
        return [asset["name"] for asset in json.loads(view.stdout).get("assets", [])]
    except (ValueError, KeyError, TypeError) as exc:
        raise StateError("unreadable private state release metadata") from exc


def _marker_path() -> Path:
    return Path(os.environ.get("RUNNER_TEMP", "/tmp")) / GENERATION_MARKER


def _write_marker(generation: int | None) -> None:
    _marker_path().write_text(json.dumps({"generation": generation}) + "\n")


def _read_marker() -> int | None:
    try:
        value = json.loads(_marker_path().read_text())
    except (OSError, ValueError) as exc:
        raise StateError("no restored state generation is recorded in this job; persist "
                         "only after a restore, so a stale copy cannot replace newer state") from exc
    generation = value.get("generation") if isinstance(value, dict) else None
    if generation is not None and (not isinstance(generation, int) or generation < 0):
        raise StateError("the recorded state generation is invalid")
    return generation


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def restore(tag: str, allow_initialize: bool, report_path: Path | None) -> int:
    repo, token = _destination()
    assert_private(repo, token)
    temp = Path(os.environ.get("RUNNER_TEMP", "/tmp"))

    assets = _release_assets(repo, tag, token)
    latest = latest_snapshot(assets or [])
    if assets is not None and latest is None:
        # The release exists but holds no snapshot: state was lost, not never created.
        raise StateError(f"private state release '{tag}' in {repo} holds no snapshot asset")
    if assets is None:
        # No snapshot exists. This is only legitimate on a deliberate first
        # initialization; on any later run it means the state was lost.
        if not allow_initialize:
            raise StateError(
                f"no private state snapshot '{tag}' exists in {repo}. Refusing to continue "
                "with empty state. Pass --allow-initialize only for a deliberate first run.")
        print(f"::warning::No private state snapshot in {repo}; initializing empty state by request.")
        from paper_scout.state import PaperStore
        for name in STATE_PATHS:
            path = Path(name)
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                PaperStore(path)
        _write_marker(None)
        if report_path:
            report_path.write_text(json.dumps({"restored": False, "initialized": list(STATE_PATHS)},
                                              indent=2) + "\n")
        return 0

    generation, name = latest
    archive = temp / name
    archive.unlink(missing_ok=True)
    download = _run(["gh", "release", "download", tag, "--repo", repo,
                     "--pattern", name, "--dir", str(temp)], token, check=False)
    if download.returncode != 0:
        raise StateError(f"private state download failed: {download.stderr.strip()[:400]}")
    if not archive.exists():
        raise StateError("private state asset is missing from the snapshot release")

    report: dict = {}
    try:
        restore_snapshot(archive, report=report)
    except Exception as exc:
        # Corrupt, partial, or manifest-mismatched state. restore_snapshot validates the
        # staged copy before replacing anything, so the databases on disk are untouched.
        raise StateError(f"private state failed verification and was not installed: {exc}") from exc
    finally:
        # The downloaded archive is a plaintext copy of the databases.
        archive.unlink(missing_ok=True)

    _write_marker(generation)
    report["generation"] = generation
    verification = report.get("verification", {})
    print(f"Restored private state generation {generation} from {repo}:{tag} "
          f"(manifest v{verification.get('manifest_version')}, "
          f"created {verification.get('created_at')})")
    for name, detail in sorted(verification.get("databases", {}).items()):
        print(f"  {name} sha256={detail['sha256']} rows={detail['row_counts']}")
    if report_path:
        report_path.write_text(json.dumps({"restored": True, **report}, indent=2, sort_keys=True) + "\n")
    _emit_output("state_restore_generation", str(generation))
    _emit_output("state_restore_manifest_version", str(verification.get("manifest_version", "")))
    _emit_output("state_restore_created_at", str(verification.get("created_at", "")))
    for name, detail in sorted(verification.get("databases", {}).items()):
        _emit_output(f"restore_sha256_{_track_label(name)}", detail["sha256"])
    return 0


def _track_label(state_path: str) -> str:
    """The track a state path belongs to, or a safe slug for an unknown path."""
    return TRACK_FOR_STATE_PATH.get(state_path) or state_path.replace("/", "_").replace(".", "_")


def persist(tag: str, report_path: Path | None) -> int:
    repo, token = _destination()
    assert_private(repo, token)
    temp = Path(os.environ.get("RUNNER_TEMP", "/tmp"))
    restored = _read_marker()
    archive = temp / "paper-scout-state-outgoing.tar.gz"
    archive.unlink(missing_ok=True)

    # Build and verify the snapshot before it leaves the runner. pack_snapshot refuses a
    # database that fails an integrity check or still has an unflushed WAL.
    manifest = pack_snapshot(archive)
    verify: dict = {}
    # Round-trip the archive into a throwaway root. Publishing a snapshot that cannot be
    # restored is the failure this catches, and it is cheap compared with losing state.
    # The scratch copy holds the assessment databases in the clear, so it is removed on
    # every path out of here, including a failed verification.
    scratch = temp / "paper-scout-state-verify"
    shutil.rmtree(scratch, ignore_errors=True)
    scratch.mkdir(parents=True)
    try:
        restore_snapshot(archive, root=scratch, report=verify)
    except Exception as exc:
        # Same fail-closed shape as every other path here: a clean ::error:: and exit 1,
        # not a traceback. Nothing has been uploaded at this point.
        raise StateError("snapshot failed its round-trip verification and was not "
                         f"published: {exc}") from exc
    finally:
        shutil.rmtree(scratch, ignore_errors=True)

    # Only an absent release justifies creating one. An auth, network or rate-limit
    # failure surfaces from _release_assets as itself rather than as a create error.
    assets = _release_assets(repo, tag, token)
    current = latest_snapshot(assets or [])
    if (current[0] if current else None) != restored:
        archive.unlink(missing_ok=True)
        raise StateError(
            f"private state advanced since this job restored it (restored generation "
            f"{restored}, remote generation {current[0] if current else None}); refusing to "
            "replace another run's receipts. Rerun the workflow to start from the newer state.")
    if assets is None:
        create = _run(["gh", "release", "create", tag, "--repo", repo, "--prerelease",
                       "--title", "Paper Scout runtime state",
                       "--notes", "Private mutable runtime state. Never publish. "
                                  "Do not delete while scheduled workflows are active."],
                      token, check=False)
        if create.returncode != 0:
            raise StateError(f"cannot create the private state release: {create.stderr.strip()[:400]}")
    generation = (restored or 0) + 1
    name = generation_asset(generation)
    check = temp / "paper-scout-state-check"
    # gh names a release asset after the uploaded file's basename; "file#text" only sets
    # the display label. The file itself must carry the generation name, or the asset is
    # stored under the outgoing name, the read-back below finds nothing, and every later
    # upload collides with the stranded asset.
    outgoing = temp / "paper-scout-state-outgoing"
    shutil.rmtree(outgoing, ignore_errors=True)
    outgoing.mkdir(parents=True)
    staged = outgoing / name
    archive.replace(staged)
    archive = staged
    try:
        expected = _sha256(archive)
        # No --clobber: the previous generation stays intact if this upload fails, and an
        # upload racing another writer for the same generation fails rather than replacing it.
        upload = _run(["gh", "release", "upload", tag, str(archive), "--repo", repo],
                      token, check=False)
        if upload.returncode != 0:
            # A concurrent run may have uploaded this generation first; then its
            # snapshot, not this job's restored one, is current. Either way nothing
            # of this job's was published, and the run must be retried from a restore.
            raise StateError(f"private state upload of {name} failed; nothing was replaced "
                             f"(an existing asset means a concurrent run advanced the state): "
                             f"{upload.stderr.strip()[:400]}")
        shutil.rmtree(check, ignore_errors=True)
        check.mkdir(parents=True)
        download = _run(["gh", "release", "download", tag, "--repo", repo, "--pattern", name,
                         "--dir", str(check)], token, check=False)
        if download.returncode != 0 or not (check / name).exists() or _sha256(check / name) != expected:
            if download.returncode != 0:
                reason = f"download failed: {download.stderr.strip()[:400]}"
            elif not (check / name).exists():
                reason = f"no asset named {name} was served"
            else:
                reason = "checksum mismatch"
            # Withdraw the unverifiable upload so the previous generation stays current.
            _run(["gh", "release", "delete-asset", tag, name, "--repo", repo, "--yes"], token, check=False)
            raise StateError(f"uploaded state generation {generation} did not read back intact "
                             f"({reason}); generation {restored} remains current")
    finally:
        # Local archives are plaintext copies of the databases; do not leave them behind.
        archive.unlink(missing_ok=True)
        shutil.rmtree(outgoing, ignore_errors=True)
        shutil.rmtree(check, ignore_errors=True)
    _write_marker(generation)
    for old in sorted(assets or []):
        old_generation = _asset_generation(old)
        if old_generation is not None and old_generation <= generation - KEEP_GENERATIONS:
            pruned = _run(["gh", "release", "delete-asset", tag, old, "--repo", repo, "--yes"],
                          token, check=False)
            if pruned.returncode != 0:
                print(f"::warning::Could not prune old state snapshot {old}; it is harmless.")

    print(f"Persisted private state generation {generation} to {repo}:{tag} "
          f"(manifest v{manifest['version']})")
    for name in manifest["databases"]:
        print(f"  {name} sha256={manifest['sha256'][name]} rows={manifest['row_counts'][name]}")
    if report_path:
        report_path.write_text(json.dumps({"persisted": True, "generation": generation,
                                           "manifest": manifest,
                                           "roundtrip": verify.get("verification", {})},
                                          indent=2, sort_keys=True) + "\n")
    _emit_output("state_persist_generation", str(generation))
    _emit_output("state_persist_manifest_version", str(manifest["version"]))
    for name in manifest["databases"]:
        _emit_output(f"persist_sha256_{_track_label(name)}", manifest["sha256"][name])
    return 0


def inspect(report_path: Path | None) -> int:
    """Report what a snapshot of the current working state would contain."""
    manifest = snapshot_manifest()
    print(json.dumps(manifest, indent=2, sort_keys=True))
    if report_path:
        report_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return 0


def _emit_output(name: str, value: str) -> None:
    path = os.environ.get("GITHUB_OUTPUT")
    if path and "\n" not in value:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(f"{name}={value}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("operation", choices=("restore", "persist", "inspect"))
    parser.add_argument("--tag", default=DEFAULT_TAG)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--allow-initialize", action="store_true",
                        help="create empty databases when no snapshot exists; first run only")
    args = parser.parse_args(argv)
    try:
        if args.operation == "restore":
            return restore(args.tag, args.allow_initialize, args.report)
        if args.operation == "persist":
            return persist(args.tag, args.report)
        return inspect(args.report)
    except StateError as exc:
        print(f"::error::{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
