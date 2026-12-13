"""Wait for this run's Pages upload to appear before the single deployment."""
import json
import os
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def list_artifacts():
    repo, run = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_RUN_ID"]
    request = Request(
        f"https://api.github.com/repos/{repo}/actions/runs/{run}/artifacts?name=github-pages&per_page=100",
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                 "Accept": "application/vnd.github+json", "Cache-Control": "no-cache"})
    with urlopen(request, timeout=8) as response:
        return json.load(response)["artifacts"]


def wait(expected, fetch=list_artifacts, sleep=time.sleep):
    if not expected.isdecimal() or int(expected) <= 0:
        raise ValueError("Missing or invalid Pages upload ID")
    # deploy-pages lists artifacts through a different service. Two observations
    # a few seconds apart allow propagation even when REST is immediately ready.
    seen = False
    for delay in (0, 3, 5, 8, 12, 15, 15):
        if delay:
            sleep(delay)
        try:
            pages = [a for a in fetch() if a["name"] == "github-pages"]
        except HTTPError as exc:
            if exc.code not in {408, 429, 500, 502, 503, 504}:
                raise
            pages = []
        except (URLError, TimeoutError, ConnectionError):
            pages = []
        if len(pages) > 1:
            raise ValueError("Ambiguous github-pages artifacts in this run")
        if pages and pages[0]["expired"]:
            raise ValueError("Expired github-pages artifact")
        visible = bool(pages and pages[0]["id"] == int(expected) and pages[0]["size_in_bytes"] > 0)
        if visible and seen:
            print(f"Confirmed github-pages artifact {expected} in this workflow run.")
            return
        seen = visible
    raise TimeoutError(f"Pages artifact {expected} did not become available. Use deployment-only recovery.")


if __name__ == "__main__":
    try:
        wait(os.environ.get("PAGES_ARTIFACT_ID", ""))
    except (OSError, KeyError, ValueError) as error:
        print(f"::error::Pages artifact check failed: {error}", file=sys.stderr)
        sys.exit(1)
