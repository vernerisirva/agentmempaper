from __future__ import annotations

from http.client import IncompleteRead
from contextvars import ContextVar
from email.utils import parsedate_to_datetime
from datetime import UTC, datetime
import json
import logging
import socket
import ssl
import time
from dataclasses import dataclass, field
from typing import ClassVar
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen

from paper_scout import provider_suspension

LOGGER = logging.getLogger(__name__)


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        # A redirect could forward credentials or turn a failed follow-up GET
        # into what looks like a pre-dispatch failure of the original POST.
        return None


_send = build_opener(_NoRedirect).open
paid_endpoint = ContextVar("paid_endpoint", default=None)


class UnreservedInference(RuntimeError):
    """Local refusal before opening a provider connection."""


def _post(request, timeout):
    # Legacy classification, reassessment and archived tools must never
    # reach a live chat endpoint outside the protected operational path.
    if paid_endpoint.get() != request.full_url:
        raise UnreservedInference("live inference requires a reserved provider request")
    return _send(request, timeout=timeout)


class HttpRequestError(RuntimeError):
    def __init__(self, kind: str, url: str, message: str, *, status_code: int | None = None, retry_after_seconds: float | None = None) -> None:
        super().__init__(f"{kind} error for {url}: {message}")
        self.kind = kind
        self.url = url
        self.message = message
        self.status_code = status_code
        self.retry_after_seconds = retry_after_seconds


@dataclass
class HttpClient:
    timeout_seconds: int = 30
    retries: int = 3
    pause_seconds: float = 1.0
    min_interval_seconds: float = 0.0
    _last_request_at: float = field(default=0.0, init=False, repr=False)
    request_count: int = field(default=0, init=False)
    retry_count: int = field(default=0, init=False)
    _retry_until: ClassVar[dict[str, float]] = {}
    _provider_last: ClassVar[dict[str, float]] = {}

    def get_text(self, url: str, params: dict[str, str | int] | None = None, headers: dict[str, str] | None = None) -> str:
        full_url = _with_params(url, params)
        return self._request("GET", full_url, None, headers)

    def post_json(self, url: str, payload: dict[str, object], headers: dict[str, str] | None = None) -> str:
        body = json.dumps(payload).encode("utf-8")
        request_headers = {"Content-Type": "application/json", **(headers or {})}
        return self._request("POST", url, body, request_headers)

    def _request(self, method: str, url: str, body: bytes | None, headers: dict[str, str] | None) -> str:
        provider = provider_suspension.provider_of(url)
        if provider_suspension.suspended(provider):
            raise UnreservedInference(provider + "_suspended")
        last_error: Exception | None = None
        for attempt in range(1, self.retries + 1):
            try:
                self._throttle(url)
                self.request_count += 1
                self.retry_count += int(attempt > 1)
                self._last_request_at = time.monotonic()
                self._provider_last[urlsplit(url).netloc] = self._last_request_at
                request = Request(
                    url,
                    data=body,
                    headers={"User-Agent": "paper-scout/0.1", **(headers or {})},
                    method=method,
                )
                send = _post if method == 'POST' and request.has_header('Authorization') else urlopen
                with send(request, timeout=self.timeout_seconds) as response:
                    self._last_request_at = time.monotonic()
                    return response.read().decode("utf-8")
            except (HTTPError, URLError, TimeoutError, IncompleteRead, ConnectionError) as exc:
                last_error = exc
                LOGGER.warning("HTTP %s failed on attempt %s/%s for %s (%s, status %s)",
                               method, attempt, self.retries, urlsplit(url).hostname,
                               _classify_request_error(exc), getattr(exc, 'code', None))
                if isinstance(exc, HTTPError) and urlsplit(url).netloc == "export.arxiv.org":
                    if exc.code in (429, 503):
                        delay = retry_after_seconds(exc.headers.get("Retry-After"))
                        if delay is not None:
                            self._retry_until[urlsplit(url).netloc] = time.monotonic() + delay
                            break
                if attempt < self.retries:
                    pause = self.pause_seconds * attempt
                    if (isinstance(exc, HTTPError) and exc.code == 429
                            and urlsplit(url).netloc == "api.semanticscholar.org"):
                        # Its gateway throttles per key at about one request a second and
                        # rejected every retry made one or two seconds later.
                        pause = max(pause, 5.0 * attempt)
                    time.sleep(pause)
        kind = _classify_request_error(last_error)
        message = kind if method == 'POST' else str(last_error)
        raise HttpRequestError(kind, url, f"request failed after {self.retries} attempts: {message}",
                               status_code=last_error.code if isinstance(last_error, HTTPError) else None,
                               retry_after_seconds=retry_after_seconds(last_error.headers.get("Retry-After"))
                               if isinstance(last_error, HTTPError) and last_error.headers else None) from last_error

    def _throttle(self, url: str) -> None:
        host = urlsplit(url).netloc
        if self._retry_until.get(host, 0) > time.monotonic():
            raise HttpRequestError("retry_after", url, "provider requested a later retry")
        provider_interval = {"export.arxiv.org": 3.0, "api.semanticscholar.org": 1.0}.get(host, 0.0)
        interval = max(self.min_interval_seconds, provider_interval)
        last = max(self._last_request_at, self._provider_last.get(host, 0.0))
        if interval > 0 and last:
            remaining = interval - (time.monotonic() - last)
            if remaining > 0:
                time.sleep(remaining)


def _with_params(url: str, params: dict[str, str | int] | None) -> str:
    if not params:
        return url
    separator = "&" if "?" in url else "?"
    return f"{url}{separator}{urlencode(params)}"


def _classify_request_error(error: Exception | None) -> str:
    if isinstance(error, IncompleteRead):
        return "incomplete_response"
    if isinstance(error, ConnectionError):
        return "connection_error"
    if isinstance(error, HTTPError):
        return "http"
    if isinstance(error, URLError):
        reason = error.reason
        if isinstance(reason, socket.gaierror):
            return "dns"
        if isinstance(reason, (ssl.SSLError, ssl.CertificateError)):
            return "tls"
        if isinstance(reason, (TimeoutError, socket.timeout)):
            return "timeout"
        text = str(reason).lower()
        if "certificate verify failed" in text or "ssl" in text or "tls" in text:
            return "tls"
        if "timed out" in text or "timeout" in text:
            return "timeout"
        return "network"
    if isinstance(error, (TimeoutError, socket.timeout)):
        return "timeout"
    return "network"


def retry_after_seconds(value: str | None) -> float | None:
    """Parse seconds or an HTTP date without shortening a server-requested delay."""
    if not value:
        return None
    try:
        return max(0.0, float(int(value)))
    except (ValueError, OverflowError):
        try:
            date = parsedate_to_datetime(value)
            if date.tzinfo is None:
                date = date.replace(tzinfo=UTC)
            return max(0.0, (date - datetime.now(UTC)).total_seconds())
        except (TypeError, ValueError, OverflowError):
            return None
