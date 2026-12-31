"""Read one large PDF in a separate process with hard limits.

A PDF is untrusted input, and a large one can hold far more than it shows. Files above
``full_text.IN_PROCESS_BYTES`` are therefore read here: the child gets no credentials, a
fixed amount of memory and a fixed time, and is killed when it exceeds them. The reading
itself is the same function that smaller files use.

A failure is a ``ManuscriptTooLarge``, so the same file is not fetched again under its other
address.
"""

from __future__ import annotations

from dataclasses import asdict
import json
import os
from pathlib import Path
import subprocess
import sys

SECONDS = 120
MEMORY_BYTES = 2 * 1024 ** 3
#: Everything the child may know about its surroundings. Provider keys are not among it.
ENVIRONMENT = ("PATH", "LANG", "LC_ALL", "SYSTEMROOT", "VIRTUAL_ENV")


def extract_large_pdf(payload: bytes, url: str, max_pages: int, max_characters: int, normalize_crlf: bool = False, *, seconds: float = SECONDS):
    from paper_scout.full_text import ExtractedPage, FullTextDocument, ManuscriptTooLarge

    command = [sys.executable, "-m", "paper_scout.pdf_worker", url, str(max_pages), str(max_characters)]
    if normalize_crlf:
        command.append("--normalize-crlf")
    try:
        result = subprocess.run(command, input=payload, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                timeout=seconds, cwd=Path(__file__).resolve().parent.parent,
                                env={k: os.environ[k] for k in ENVIRONMENT if k in os.environ})
    except subprocess.TimeoutExpired as exc:
        raise ManuscriptTooLarge(f"large PDF was not read within {seconds} seconds") from exc
    if result.returncode:
        raise ManuscriptTooLarge("large PDF could not be read within its limits")
    data = json.loads(result.stdout)
    return FullTextDocument(**{**data, "pages": [ExtractedPage(**page) for page in data["pages"]]})


def _limit() -> None:
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_CPU, (SECONDS, SECONDS))
        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))
    except (ImportError, ValueError, OSError):  # Windows, and macOS for memory. Production runs on Linux.
        pass


def main() -> int:
    url, max_pages, max_characters = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    _limit()
    from paper_scout.full_text import _extract_pdf
    document = _extract_pdf(sys.stdin.buffer.read(), url, max_pages, max_characters,
                            normalize_crlf=sys.argv[4:] == ["--normalize-crlf"])
    sys.stdout.write(json.dumps(asdict(document)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
