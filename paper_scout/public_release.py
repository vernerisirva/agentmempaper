"""Publish verified, commit-scoped Paper Scout archives from the production workflows."""
import argparse
import gzip
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import time
from urllib.parse import urlsplit
import zlib

from paper_scout.config import TRACK_SITES
from paper_scout.export_index import MARKER, ROW_MARKER, _exact_float, _fingerprint, _unique_object


REPOSITORY = "vernerisirva/agentmempaper"
FORMAT = "paper-scout-archive-v1"
PUBLIC_URL = f"https://github.com/{REPOSITORY}/releases/download"
PART_LIMIT = 32_000_000
# Seconds to wait before trying again when GitHub refuses or does not answer. All requests
# of one publication share these waits. The workflow step's own limit bounds the rest.
WAITS = (5, 15, 40, 60, 120)
READ_TIMEOUT, WRITE_TIMEOUT = 20, 120
_waits = []


class _Unavailable(RuntimeError):
    """GitHub certainly did nothing: it refused the request, or a read went unanswered."""


def _patiently(send):
    while True:
        try:
            return send()
        except _Unavailable as error:
            if not _waits:
                raise
            delay = _waits.pop(0)
            print(f"{error}. Trying again in {delay} seconds.", flush=True)
            time.sleep(delay)


def _refusal(response, what):
    limits = [f"{name}: {value}" for name in ("X-RateLimit-Remaining", "Retry-After")
              if (value := response.getheader(name))]
    return f"GitHub {what} failed with status {response.status}" + (f" ({', '.join(limits)})" if limits else "")


def _read(directory_fd, name, limit):
    """Open relative to the pinned staging directory. Never follow links or read devices."""
    fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=directory_fd)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > limit:
            raise ValueError("Invalid archive file")
        data = stream.read(info.st_size + 1)
        if len(data) != info.st_size:
            raise ValueError("Archive changed during validation")
        return data


def _public_index(revision, track):
    path = Path("docs") / TRACK_SITES[track][1] / "data/papers.json"
    data = subprocess.check_output(["git", "show", f"{revision}:{path}"])
    return json.loads(data, object_pairs_hook=_unique_object, parse_float=_exact_float)


def _verify_row(row, index):
    # Large Git exports already contain the checksum of the original record
    # or its assessment. Neither format requires reading private state.
    if not isinstance(row, dict) or ROW_MARKER in row or MARKER in (row.get("scholarly_quality") or {}):
        raise ValueError("Unexpanded Git reference in archive")
    if ROW_MARKER in index:
        expected = index[ROW_MARKER]
    else:
        if MARKER in (index.get("scholarly_quality") or {}):
            if _fingerprint(row["scholarly_quality"]) != index["scholarly_quality"][MARKER]:
                raise ValueError("Archive assessment differs from committed public data")
            index = dict(index, scholarly_quality=row["scholarly_quality"])
        expected = _fingerprint(index)
    if _fingerprint(row) != expected:
        raise ValueError("Archive record differs from committed public data")


def _staged_files(directory_fd, revision):
    raw = _read(directory_fd, "manifest.json", 1024 * 1024)
    manifest = json.loads(raw, object_pairs_hook=_unique_object)
    if (set(manifest) != {"format", "revision", "parts"} or manifest["format"] != FORMAT
            or manifest["revision"] != revision or not isinstance(manifest["parts"], list)
            or not 1 <= len(manifest["parts"]) < 1000):
        raise ValueError("Invalid public archive manifest")
    tracks = {}
    for part in manifest["parts"]:
        if (set(part) != {"name", "rows", "bytes", "sha256"}
                or type(part["rows"]) is not int or part["rows"] < 0
                or type(part["bytes"]) is not int or part["bytes"] <= 0):
            raise ValueError("Invalid archive part")
        track = part["name"].split("-")[0]
        parts = tracks.setdefault(track, [])
        if track not in TRACK_SITES or part["name"] != f"{track}-{len(parts) + 1:04d}.json.gz":
            raise ValueError("Invalid archive part name or sequence")
        parts.append(part)
    if tracks.keys() != TRACK_SITES.keys():
        raise ValueError("Missing public archive track")
    files = {}
    for track, parts in tracks.items():
        index = _public_index(revision, track)
        if (not isinstance(index, list) or len(index) != sum(p["rows"] for p in parts)
                or (len(parts) > 1 and any(p["rows"] == 0 for p in parts))):
            raise ValueError("Archive does not cover the committed public index")
        committed = iter(index)
        for part in parts:
            name = part["name"]
            data = _read(directory_fd, name, PART_LIMIT + 1_000_000)
            if len(data) != part["bytes"] or hashlib.sha256(data).hexdigest() != part["sha256"]:
                raise ValueError("Archive size or digest mismatch")
            # One bounded gzip member, no optional filenames, comments or trailing data.
            decoder = zlib.decompressobj(wbits=16 + zlib.MAX_WBITS)
            decoded = decoder.decompress(data, PART_LIMIT + 1)
            if not decoder.eof or decoder.unused_data or data[3] or len(decoded) > PART_LIMIT:
                raise ValueError("Invalid or oversized archive part")
            rows = json.loads(decoded, object_pairs_hook=_unique_object, parse_float=_exact_float)
            if not isinstance(rows, list) or len(rows) != part["rows"]:
                raise ValueError("Invalid archive rows")
            for row in rows:
                _verify_row(row, next(committed))
            files[name] = data
    files["manifest.json"] = raw
    if set(os.listdir(directory_fd)) != set(files):
        raise ValueError("Unexpected files in archive directory")
    return files


def _request(token, path, **options):
    return _patiently(lambda: _send(token, path, **options))


def _send(token, path, *, method="GET", body=None, optional=False):
    # Never use a URL supplied by a response or forward credentials over a redirect.
    upload = isinstance(body, bytes)
    host = "uploads.github.com" if upload else "api.github.com"
    headers = {"User-Agent": "paper-scout", "Accept": "application/vnd.github+json", "Accept-Encoding": "gzip",
               "X-GitHub-Api-Version": "2026-03-10", "Authorization": f"Bearer {token}"}
    if body is not None:
        headers["Content-Type"] = "application/gzip" if path.endswith(".gz") else "application/json"
        if not upload:
            body = json.dumps(body).encode()
        # Space writes and never retry an ambiguous mutation, only a refused one. A rerun
        # verifies the release and resumes only where uploaded bytes match exactly.
        time.sleep(1)
    connection = http.client.HTTPSConnection(host, timeout=READ_TIMEOUT if method == "GET" else WRITE_TIMEOUT)
    try:
        connection.request(method, f"/repos/{REPOSITORY}/{path}", body, headers)
        response = connection.getresponse()
        if optional and response.status == 404:
            return None
        if response.status != (201 if method == "POST" else 200):
            safe = response.status in (403, 429) or (method == "GET" and response.status >= 500)
            raise (_Unavailable if safe else RuntimeError)(_refusal(response, f"{method} {path}"))
        if response.getheader("Content-Encoding") == "gzip":
            response = gzip.GzipFile(fileobj=response)
        result = json.load(response, object_pairs_hook=_unique_object)
        if not isinstance(result, (dict, list)):
            raise ValueError("Invalid GitHub response")
        return result
    except (OSError, EOFError, http.client.HTTPException) as error:
        if method != "GET":
            raise
        raise _Unavailable(f"GitHub {method} {path} went unanswered ({type(error).__name__})") from error
    finally:
        connection.close()


def _download(tag, name, size):
    """Read a release file as any visitor does, or None while GitHub does not show it yet."""
    url = f"{PUBLIC_URL}/{tag}/{name}"
    for _ in range(2):  # GitHub redirects once to its file storage. No credentials are sent.
        address = urlsplit(url)
        host = address.hostname or ""
        if address.scheme != "https" or not (host == "github.com" or host.endswith(".githubusercontent.com")):
            raise ValueError(f"Unexpected download address on {host or 'no host'}")
        connection = http.client.HTTPSConnection(host, timeout=READ_TIMEOUT)
        try:
            connection.request("GET", address.path + (f"?{address.query}" if address.query else ""),
                               headers={"User-Agent": "paper-scout"})
            response = connection.getresponse()
            if response.status == 200:
                data = response.read(size + 1)
                if len(data) < size:  # http.client does not report a transfer that broke off.
                    raise _Unavailable(f"GitHub download of {name} broke off")
                return data
            if response.status == 404:
                return None
            if response.status in (403, 429) or response.status >= 500:
                raise _Unavailable(_refusal(response, f"download of {name}"))
            if response.status != 302:
                raise RuntimeError(_refusal(response, f"download of {name}"))
            url = response.getheader("Location") or ""
        except (OSError, http.client.HTTPException) as error:
            # The storage address is signed, and an error can quote it. The log is public.
            raise _Unavailable(f"GitHub download of {name} went unanswered ({type(error).__name__})") from None
        finally:
            connection.close()
    raise ValueError("Unexpected second redirect of a download")


def _pages(token, path, *, optional=False):
    page = 1
    seen = set()
    while True:
        entries = _request(token, f"{path}?per_page=100&page={page}", optional=optional and page == 1)
        if entries is None:  # Public asset listing still propagating.
            return
        if not isinstance(entries, list) or len(entries) > 100:
            raise ValueError("Invalid GitHub listing")
        for item in entries:
            if item["id"] in seen:
                raise ValueError("Ambiguous GitHub listing")
            seen.add(item["id"])
            yield item
        if len(entries) < 100:
            return
        page += 1


def _check_ref(token, ref, revision, *, optional=False):
    result = _request(token, f"git/ref/{ref}", optional=optional)
    if optional and result is None:
        return False
    if (result["ref"] != "refs/" + ref or result["object"]["type"] != "commit"
            or result["object"]["sha"] != revision):
        raise ValueError(f"GitHub {ref} does not match local HEAD")
    return True


def _check_release(release, metadata, *, draft, expected_id=None):
    release_id = release["id"]
    if (type(release_id) is not int or release_id <= 0
            or (expected_id is not None and release_id != expected_id)
            or release["draft"] is not draft or release["prerelease"] is not True
            or any(release[key] != value for key, value in metadata.items())):
        raise ValueError("Release identity or state mismatch")
    return release_id


def _check_asset(asset, name, data):
    if (asset["name"] != name or asset["state"] != "uploaded" or asset["size"] != len(data)
            or asset.get("digest") != "sha256:" + hashlib.sha256(data).hexdigest()):
        raise ValueError("Incomplete or mismatched release asset")


def _assets(token, path, files, *, public=False):
    present = set()
    for asset in _pages(token, path, optional=public):
        name = asset["name"]
        if name in present or name not in files:
            raise ValueError("Unexpected release asset")
        _check_asset(asset, name, files[name])
        present.add(name)
    return present


def _publish(token, revision, files):
    _waits[:] = WAITS
    tag = "scout-data-" + revision
    metadata = dict(tag_name=tag, target_commitish=revision,
                    name=f"Paper Scout public data ({revision[:12]})",
                    body="Complete public research data. See manifest.json for file names and SHA-256 digests.")
    _check_ref(token, "heads/main", revision)
    _check_ref(token, "tags/" + tag, revision, optional=True)
    # The release-by-tag endpoint omits drafts. An authenticated listing
    # includes pending releases, including any conflicting drafts.
    matches = [r for r in _pages(token, "releases") if r["tag_name"] == tag]
    if len(matches) > 1:
        raise ValueError("Ambiguous releases for this commit")
    release = matches[0] if matches else _request(
        token, "releases", method="POST", body=dict(metadata, draft=True, prerelease=True, make_latest="false"))
    draft = not matches or release["draft"] is True
    release_id = _check_release(release, metadata, draft=draft)
    path = f"releases/{release_id}"
    if draft:
        present = _assets(token, path + "/assets", files)
        for name, data in files.items():
            if name not in present:
                uploaded = _request(token, f"{path}/assets?name={name}", method="POST", body=data)
                _check_asset(uploaded, name, data)
        _check_release(_request(token, path), metadata, draft=True, expected_id=release_id)
        if _assets(token, path + "/assets", files) != files.keys():
            raise ValueError("Incomplete draft release")
        _check_ref(token, "heads/main", revision)
        _check_ref(token, "tags/" + tag, revision, optional=True)
        result = _request(token, path, method="PATCH",
                          body=dict(draft=False, prerelease=True, make_latest="false"))
        _check_release(result, metadata, draft=False, expected_id=release_id)

    # Gate Pages on what a visitor gets: every file, downloaded without credentials from the
    # address the site links to. GitHub's anonymous API would do less and answers only 60
    # requests an hour per address, which earlier steps and a shared runner can use up.
    waiting = dict(files)
    for delay in (0, 2, 4, 8, 16):
        time.sleep(delay)
        public = _request(token, f"releases/tags/{tag}", optional=True)
        if public is None or not _check_ref(token, "tags/" + tag, revision, optional=True):
            continue
        _check_release(public, metadata, draft=False, expected_id=release_id)
        if _assets(token, path + "/assets", files, public=True) != files.keys():
            continue
        for name, data in list(waiting.items()):
            found = _patiently(lambda: _download(tag, name, len(data)))
            if found is None:
                break
            if found != data:
                raise ValueError("Public download differs from the verified archive")
            del waiting[name]
        if not waiting:
            print(f"Verified {len(files)} public downloads for {tag}, {sum(map(len, files.values())):,} bytes")
            return
    raise RuntimeError("Public release not yet visible or incomplete")


def publish(directory):
    if (os.getenv("GITHUB_ACTIONS") != "true" or os.getenv("GITHUB_REPOSITORY") != REPOSITORY
            or os.getenv("GITHUB_REF") != "refs/heads/main" or not os.getenv("GH_TOKEN")
            or directory != Path(os.environ["RUNNER_TEMP"]) / "scout-downloads"
            or not directory.is_absolute()):
        raise ValueError("This publisher requires the production workflow on main")
    token = os.environ.pop("GH_TOKEN")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("Unexpected Git revision")
    directory_fd = os.open(directory, os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY)
    try:
        files = _staged_files(directory_fd, revision)
    finally:
        os.close(directory_fd)
    _publish(token, revision, files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    publish(parser.parse_args().directory)
