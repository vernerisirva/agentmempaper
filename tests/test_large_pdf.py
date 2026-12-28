"""The larger PDF limit: what it lets in, what still stops it, and who gets one new attempt."""

from dataclasses import replace
from datetime import datetime, timedelta, timezone
from io import BytesIO
import os
import socket
import threading
import time
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from paper_scout import full_text, pdf_worker
from paper_scout.config import load_config
from paper_scout.full_text import ManuscriptTooLarge, _download_pdf, _extract_pdf, fetch_and_extract_pdf
from paper_scout.operational_eligibility import LARGER_PDF_SINCE, retry_state
import test_automatic_assessment as automatic
from test_scientific_priority import paper

URL = "https://arxiv.org/pdf/2612.11111"


def pdf(*texts):
    """A small valid PDF with one line of text per page."""
    n = len(texts)
    objects = [b"<</Type/Catalog/Pages 2 0 R>>",
               b"<</Type/Pages/Count %d/Kids[%s]>>" % (n, b" ".join(b"%d 0 R" % (4 + 2 * i) for i in range(n))),
               b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>"]
    for i, text in enumerate(texts):
        stream = b"BT /F1 12 Tf 72 720 Td (%s) Tj ET" % text.encode()
        objects += [b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Resources<</Font<</F1 3 0 R>>>>/Contents %d 0 R>>" % (5 + 2 * i),
                    b"<</Length %d>>stream\n%s\nendstream" % (len(stream), stream)]
    out, places = bytearray(b"%PDF-1.4\n"), []
    for number, body in enumerate(objects, 1):
        places.append(len(out))
        out += b"%d 0 obj%s endobj\n" % (number, body)
    start = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1) + b"".join(b"%010d 00000 n \n" % p for p in places)
    return bytes(out + b"trailer<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF" % (len(objects) + 1, start))


class Download(unittest.TestCase):
    def fetch(self, body, length=None, megabytes=1, **headers):
        response = BytesIO(body)
        response.headers = {"Content-Length": length} | headers
        with patch("paper_scout.full_text.build_opener") as opener:
            opener.return_value.open.return_value = response
            return _download_pdf(URL, 10, megabytes)

    def test_every_track_and_the_default_allow_50_megabytes(self):
        for track in ("agent_memory", "deep_research", "engram", "computer_vision", None):
            config = load_config(track_id=track) if track else load_config()
            self.assertEqual(config.quality.full_text.max_pdf_megabytes, 50, track)

    def test_the_limit_itself_passes_and_one_byte_more_does_not(self):
        size = 1024 * 1024
        self.assertEqual(len(self.fetch(b"a" * size, str(size))[0]), size)
        with self.assertRaises(ManuscriptTooLarge):
            self.fetch(b"a" * (size + 1))

    def test_a_server_that_only_drips_is_left_after_the_total_time(self):
        """Over a real connection: waiting for a full block would wait for as long as the server likes."""
        def drip(server):
            connection, _ = server.accept()
            with connection:
                connection.recv(4096)
                connection.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 1000\r\n\r\n")
                try:
                    for _ in range(100):
                        connection.sendall(b"a")
                        time.sleep(.05)
                except OSError:  # The client has left.
                    pass
        with socket.create_server(("127.0.0.1", 0)) as server:
            thread = threading.Thread(target=drip, args=(server,), daemon=True)
            thread.start()
            started = time.monotonic()
            with patch.object(full_text, "DOWNLOAD_SECONDS", .2), self.assertRaisesRegex(RuntimeError, "longer than"):
                _download_pdf(f"http://127.0.0.1:{server.getsockname()[1]}/x.pdf", 10, 1)
            self.assertLess(time.monotonic() - started, 3)
            thread.join(10)

    def test_a_cut_off_file_is_a_failure_not_a_shorter_manuscript(self):
        with self.assertRaisesRegex(RuntimeError, "before the end"):
            self.fetch(b"a" * 10, "11")
        self.assertEqual(len(self.fetch(b"a" * 10, "11", **{"Transfer-Encoding": "chunked"})[0]), 10)

    def test_xml_keeps_the_old_limit(self):
        settings = SimpleNamespace(cache_dir=None, timeout_seconds=1, max_pdf_megabytes=50, max_pages=80, max_extracted_characters=9999)
        for url, megabytes in ((URL, 50), ("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1/fullTextXML", 20)):
            with (patch.object(full_text, "_cache_path"), patch.object(full_text, "_load_cached_document", return_value=None),
                  patch.object(full_text, "_download_pdf", side_effect=RuntimeError) as download, self.assertRaises(RuntimeError)):
                fetch_and_extract_pdf(url, settings)
            self.assertEqual(download.call_args.args[2], megabytes)


class Reading(unittest.TestCase):
    def test_the_child_process_reads_exactly_what_this_process_reads(self):
        payload = pdf("Introduction one", "Results two")
        here = _extract_pdf(payload, URL, 80, 600000)
        self.assertEqual([page.text.strip() for page in here.pages], ["Introduction one", "Results two"])
        self.assertEqual(pdf_worker.extract_large_pdf(payload, URL, 80, 600000), here)

    def test_only_files_above_the_old_limit_leave_this_process(self):
        payload = pdf("text")
        settings = SimpleNamespace(cache_dir=None, timeout_seconds=1, max_pdf_megabytes=50, max_pages=80, max_extracted_characters=9999)
        for limit, inside, outside in ((len(payload), 1, 0), (len(payload) - 1, 0, 1)):
            with (patch.object(full_text, "IN_PROCESS_BYTES", limit), patch.object(full_text, "_cache_path"),
                  patch.object(full_text, "_load_cached_document", return_value=None), patch.object(full_text, "_write_cached_document"),
                  patch.object(full_text, "_download_pdf", return_value=(payload, "application/pdf")),
                  patch.object(full_text, "_extract_pdf") as here, patch.object(pdf_worker, "extract_large_pdf") as child):
                fetch_and_extract_pdf(URL, settings)
                self.assertEqual((here.call_count, child.call_count), (inside, outside))
        self.assertEqual(full_text.IN_PROCESS_BYTES, 20 * 1024 * 1024)

    def test_the_child_gets_no_credentials(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": "secret", "GH_TOKEN": "secret"}), patch("subprocess.run") as run:
            run.return_value.returncode = 1
            with self.assertRaises(ManuscriptTooLarge):
                pdf_worker.extract_large_pdf(b"", URL, 1, 1)
        self.assertNotIn("secret", run.call_args.kwargs["env"].values())
        self.assertLessEqual(set(run.call_args.kwargs["env"]), set(pdf_worker.ENVIRONMENT))

    def test_a_broken_or_endless_file_is_an_ordinary_failure(self):
        # ManuscriptTooLarge also keeps the same file from being fetched again under its other address.
        with self.assertRaisesRegex(ManuscriptTooLarge, "within its limits"):
            pdf_worker.extract_large_pdf(b"%PDF-1.4 broken", URL, 80, 600000)
        with self.assertRaisesRegex(ManuscriptTooLarge, "not read within"):
            pdf_worker.extract_large_pdf(pdf("text"), URL, 80, 600000, seconds=.001)

    def test_the_child_limits_its_own_time_and_memory(self):
        try:
            import resource
        except ImportError:
            self.skipTest("no resource limits on this system")
        with patch.object(resource, "setrlimit") as limit:
            pdf_worker._limit()
        self.assertEqual({c.args[0]: c.args[1][1] for c in limit.call_args_list},
                         {resource.RLIMIT_CPU: 120, resource.RLIMIT_AS: 2 * 1024 ** 3})
        # The child sets them before it touches the file.
        with (patch.object(pdf_worker, "_limit", side_effect=KeyboardInterrupt), patch("sys.argv", ["", URL, "80", "9"]),
              patch("sys.stdin", None), self.assertRaises(KeyboardInterrupt)):
            pdf_worker.main()


class OneNewAttempt(unittest.TestCase):
    def state(self, old, new=0, outcome="manuscript_unavailable", arxiv=True, other=0):
        row = lambda when, what: {"assessor_type": "llm", "assessment_scope": "metadata", "quality_status": "uncertain",
                                  "assessed_at": when.isoformat(), "execution": {"outcome": what, "calls": []}}
        rows = ([row(LARGER_PDF_SINCE - timedelta(days=i + 1), outcome) for i in range(old)]
                + [row(LARGER_PDF_SINCE + timedelta(days=i), outcome) for i in range(new)]
                + [row(LARGER_PDF_SINCE - timedelta(days=9), "protocol_failure")] * other)
        return retry_state("arxiv:2612.11111", rows, now=LARGER_PDF_SINCE + timedelta(days=9), arxiv=arxiv)

    def test_an_exhausted_arxiv_paper_gets_exactly_one_more(self):
        first = self.state(3)
        self.assertEqual((first.eligible, first.reason, first.attempts), (True, "retry_eligible", 3))
        self.assertEqual(self.state(3, 1).reason, "retry_budget_exhausted")
        self.assertEqual(self.state(5).reason, "retry_eligible")

    def test_nobody_else_gains_or_loses_an_attempt(self):
        self.assertEqual(self.state(3, arxiv=False).reason, "retry_budget_exhausted")
        self.assertEqual(self.state(3, outcome="protocol_failure").reason, "retry_budget_exhausted")
        self.assertEqual(self.state(2, other=1).reason, "retry_budget_exhausted")
        self.assertEqual(self.state(0, 3).reason, "retry_budget_exhausted")
        self.assertTrue(self.state(2).eligible)
        self.assertFalse(self.state(2, 1).eligible)

    def test_the_daily_selection_grants_it_to_the_arxiv_paper_only(self):
        """The selection tests have their clock at 16 October 2026."""
        rows = [{"assessor_type": "llm", "assessment_scope": "metadata", "quality_status": "uncertain",
                 "assessed_at": f"2026-10-1{i}T00:00:00+00:00", "execution": {"outcome": "manuscript_unavailable", "calls": []}} for i in range(3)]
        papers = [replace(paper("ours", title="One"), arxiv_id="2610.00001"), paper("other", title="Two")]
        for since, expected in ((datetime(2026, 10, 15, tzinfo=timezone.utc), ["ours"]), (datetime(2026, 10, 1, tzinfo=timezone.utc), [])):
            with patch("paper_scout.operational_eligibility.LARGER_PDF_SINCE", since), patch("paper_scout.operational_run.SemanticScreen") as screen:
                screen.return_value.classify.return_value = SimpleNamespace(decision="relevant", score=96, tags=["Agentic AI"])
                chosen, _ = automatic.AutomaticSelection().select({"t": papers}, screen_automatic=True, stored={"ours": rows, "other": rows})
            self.assertEqual([c.canonical_id for c in chosen], expected)


if __name__ == "__main__":
    unittest.main()
