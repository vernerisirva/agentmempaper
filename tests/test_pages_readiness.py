import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock
from urllib.error import HTTPError

import yaml


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("pages", ROOT / ".github/scripts/wait_for_pages_artifact.py")
pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pages)
UPLOAD = dict(name="github-pages", id=16695985744, size_in_bytes=76105123, expired=False)
EXPECTED = str(UPLOAD["id"])



def _main_job(workflow):
    """The job that restores, assesses and persists: paper-scout.yml's first job is the
    daily-run claim, which only reads state."""
    jobs = workflow["jobs"]
    return jobs["scout"] if "scout" in jobs else next(iter(jobs.values()))

class PagesReadiness(unittest.TestCase):
    def test_only_the_reports_artifact_visible_immediately_after_upload(self):
        reports = {"name": "paper-scout-backfill-reports"}
        fetch = Mock(side_effect=[[reports], [reports, UPLOAD], [reports, UPLOAD]])
        sleeps = []
        pages.wait(EXPECTED, fetch, sleeps.append)
        self.assertEqual(sleeps, [3, 5])

    def test_transient_error_resets_confirmations(self):
        fetch = Mock(side_effect=[[UPLOAD], HTTPError("", 503, "", {}, None), [UPLOAD], [UPLOAD]])
        pages.wait(EXPECTED, fetch, Mock())
        self.assertEqual(fetch.call_count, 4)

    def test_missing_empty_or_wrong_upload_times_out(self):
        for result in ([], [dict(UPLOAD, id=1)], [dict(UPLOAD, size_in_bytes=0)]):
            fetch = Mock(return_value=result)
            sleeps = []
            with self.assertRaises(TimeoutError):
                pages.wait(EXPECTED, fetch, sleeps.append)
            self.assertEqual(fetch.call_count, 7)
            self.assertLessEqual(sum(sleeps), 60)

    def test_ambiguous_expired_or_unauthorized_fails_immediately(self):
        for result in ([UPLOAD, UPLOAD], [dict(UPLOAD, expired=True)], HTTPError("", 403, "", {}, None)):
            fetch = Mock(side_effect=[result])
            with self.assertRaises((ValueError, HTTPError)):
                pages.wait(EXPECTED, fetch, Mock())
            self.assertEqual(fetch.call_count, 1)
        with self.assertRaises(ValueError):
            pages.wait("", Mock(), Mock())

    def test_only_visibility_checks_are_retried_in_both_workflows(self):
        for filename in ("paper-scout.yml", "paper-scout-backfill.yml"):
            workflow = yaml.safe_load((ROOT / ".github/workflows" / filename).read_text())
            self.assertEqual(workflow["permissions"]["actions"], "read")
            steps = _main_job(workflow)["steps"]
            [upload] = [i for i, s in enumerate(steps) if "actions/upload-pages-artifact@" in s.get("uses", "")]
            [deploy] = [i for i, s in enumerate(steps) if "actions/deploy-pages@" in s.get("uses", "")]
            self.assertEqual(deploy, upload + 2)
            check = steps[upload + 1]
            self.assertIn("wait_for_pages_artifact.py", check["run"])
            self.assertEqual(check["timeout-minutes"], 2)
            self.assertIn("steps." + steps[upload]["id"] + ".outputs.artifact_id",
                          check["env"]["PAGES_ARTIFACT_ID"])
            self.assertNotIn("continue-on-error", check)
