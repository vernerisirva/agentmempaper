"""Bounded public manuscript recovery for the ordinary scientific walk only.

No credentials, provider requests or authorization decisions. A recovered document
must still pass the ordinary identity, evidence, budget and verification gates.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import build_opener, Request

from paper_scout.full_text import (ManuscriptTooLarge, USER_AGENT, _plausible_pdf,
                                   arxiv_pdf_key, canonical_manuscript_text)
from paper_scout.http import _NoRedirect
from paper_scout.pdf_worker import extract_large_pdf
from paper_scout.promotion_protocol import identity_from_document

METADATA_BYTES = 1024 * 1024
MAX_SOURCES = 3
ARXIV = re.compile(r"https?://arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?(?:\.pdf)?")
# Metadata only. The direct fetch below always reconstructs the canonical HTTPS URL.
ARXIV_ALTERNATE = re.compile(
    r"https://(?:(?:export\.)?arxiv\.org/(?:abs|pdf|html)/|doi\.org/10\.48550/arXiv\.)"
    r"([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?(?:\.pdf)?", re.ASCII | re.I)
ZENODO = re.compile(r"10\.5281/zenodo\.([1-9][0-9]{0,12})", re.I)


class Refusal(ValueError):
    """Only fixed reason codes may leave acquisition."""


def classify(exc):
    if isinstance(exc, Refusal):
        return exc.args[0]
    if isinstance(exc, ManuscriptTooLarge):
        return "extraction_limit" if "read" in str(exc) else "pdf_size"
    cause = exc.__cause__ or exc
    if isinstance(cause, HTTPError):
        if cause.code in (401, 403, 451):
            return "access_restricted"
        if cause.code == 429:
            return "rate_limited"
        if cause.code in (404, 410):
            return "obsolete_link"
        if 300 <= cause.code < 400:
            return "unverified_redirect"
        if 500 <= cause.code < 600 or cause.code == 408:
            return "transient_network"
        return "other_http"
    if isinstance(cause, (URLError, TimeoutError, ConnectionError)):
        return "transient_network"
    if isinstance(exc, ValueError):
        return "not_pdf" if "plausible PDF" in str(exc) else "extraction_failure"
    return "other"


def _read(url, maximum, seconds, *, metadata=False):
    # Callers construct fixed HTTPS endpoints. Never follow a record redirect to
    # a concept's newest version, a file attachment host or a login endpoint.
    deadline = time.monotonic() + seconds
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with build_opener(_NoRedirect).open(req, timeout=min(20, seconds)) as response:
        if response.status != 200 or response.geturl() != url:
            raise Refusal("unverified_redirect")
        length = response.headers.get("Content-Length")
        if length and int(length) > maximum:
            raise Refusal("metadata_limit" if metadata else "pdf_size")
        data = bytearray()
        while chunk := response.read1(min(256 * 1024, maximum + 1 - len(data))):
            data.extend(chunk)
            if len(data) > maximum:
                raise Refusal("metadata_limit" if metadata else "pdf_size")
            if time.monotonic() >= deadline:
                raise TimeoutError
        if length and not response.headers.get("Transfer-Encoding") and len(data) != int(length):
            raise TimeoutError
        return bytes(data), response.headers.get("Content-Type", "")


def _title(s):
    return "".join(c for c in canonical_manuscript_text(s).casefold() if c.isalnum())


def zenodo_source(candidate, record, maximum):
    """Bind a version DOI, exact title, one open publication PDF and advertised bytes."""
    match = ZENODO.fullmatch(candidate.doi or "")
    if not match:
        raise Refusal("missing_url")
    key = match[1]
    meta = record.get("metadata") or {}
    if (str(record.get("id")) != key or record.get("doi", "").lower() != candidate.doi.lower()
            or str(record.get("conceptrecid")) == key or record.get("conceptdoi", "").lower() == candidate.doi.lower()
            or record.get("status") != "published" or record.get("submitted") is not True):
        raise Refusal("version_mismatch")
    if meta.get("access_right") != "open" or (meta.get("license") or {}).get("id") not in {"cc-by-4.0", "cc-zero"}:
        raise Refusal("open_access_unconfirmed")
    kind = meta.get("resource_type") or {}
    if kind.get("type") != "publication" or kind.get("subtype") not in {"preprint", "workingpaper", "article", "conferencepaper"}:
        raise Refusal("non_manuscript")
    if not _title(candidate.title) or _title(meta.get("title", "")) != _title(candidate.title):
        raise Refusal("identity_mismatch")
    pdfs = [f for f in record.get("files", []) if f.get("key", "").lower().endswith(".pdf")]
    if len(pdfs) != 1:
        raise Refusal("ambiguous_files" if pdfs else "missing_url")
    f = pdfs[0]
    name = f["key"]
    if (not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9 ._()-]{0,196}\.pdf", name, re.I | re.ASCII)
            or re.search(r"supplement|appendix|slides|poster|erratum", name, re.I)):
        raise Refusal("ambiguous_files")
    link = f"https://zenodo.org/api/records/{key}/files/{quote(name, safe='')}/content"
    if (f.get("links") or {}).get("self") != link or not re.fullmatch("md5:[a-f0-9]{32}", f.get("checksum", "")):
        raise Refusal("unverified_file")
    if type(f.get("size")) is not int or not 0 < f["size"] <= maximum:
        raise Refusal("pdf_size")
    return link, f


def _check_raw_pins(candidate, raw, ids, revisions):
    """Unnormalized vendor identifiers can veto a fetch but never authorize one."""
    pins = []
    dois = [raw.get("doi")]
    for field in ("externalIds", "ids"):
        values = raw.get(field)
        if isinstance(values, dict):
            pins.extend(v for k,v in values.items() if k.lower() == "arxiv")
            dois.extend(v for k,v in values.items() if k.lower() == "doi")
    for value in dois:
        if value:
            doi = re.sub(r"^(?:(?:https?://)?(?:dx\.)?doi\.org/|doi:\s*)", "", value.strip(), flags=re.I)
            if doi.lower().startswith("10.48550/arxiv."):
                pins.append(doi.split(".",2)[-1])
    pins.extend(raw.get(key) for key in ("arxiv_id", "arxivId"))
    for value in pins:
        if not value:
            continue
        key = re.sub(r"^(?:arxiv:\s*|https?://(?:export\.)?arxiv\.org/(?:abs|pdf|html)/)", "",
                     value.strip(), flags=re.I)
        found = re.fullmatch(r"([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?(?:\.pdf)?", key, re.I)
        if not found or (ids and found[1] not in ids) or (
                found[2] and found[1]+found[2].lower() not in revisions):
            raise Refusal("version_mismatch")


def _revision(candidate, urls=()):
    """Return a single pinned identity and whether it depends on an added source."""
    raw = candidate.raw if isinstance(candidate.raw, dict) else {}
    ids, revisions, alternate = set(), set(), set()
    locations = [raw.get("primary_location"), raw.get("best_oa_location"), *(raw.get("locations") or [])]
    landing = [item.get("landing_page_url") for item in locations if isinstance(item, dict)]
    links = [item.get("pdf_url") for item in locations if isinstance(item, dict)]
    primary = (candidate.url, raw.get("entry_id"), raw.get("direct_pdf_url"), *urls, *landing)
    for value in (*primary, *links):
        if not isinstance(value, str):
            continue
        original_path = re.split(r"[?#]", value, maxsplit=1)[0]
        path = original_path.strip().rstrip("/")
        m = ARXIV.fullmatch(original_path)
        if m and value in primary:
            ids.add(m[1])
            if m[2]:
                revisions.add(m[1] + m[2])
            continue
        other = ARXIV_ALTERNATE.fullmatch(path) or ARXIV.fullmatch(path)
        if other:
            alternate.add((other[1], (other[2] or "").lower()))
        elif re.match(r"https?://(?:(?:www\.|export\.)?arxiv\.org(?::\d+)?/(?:abs|pdf|html)/"
                      r"|(?:dx\.)?doi\.org/10\.48550/arxiv\.)\d{4}\.", path, re.I):
            # A malformed or unsupported pin must not be discarded in favour of another URL.
            raise Refusal("version_mismatch")
    if candidate.arxiv_id:
        key, _, version = candidate.arxiv_id.partition("v")
        ids.add(key)
        if version:
            revisions.add(candidate.arxiv_id)
    if getattr(candidate, "source", None) == "arxiv":
        source = re.fullmatch(r"([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?", candidate.source_id or "")
        if not source and re.match(r"[0-9]{4}\.", candidate.source_id or ""):
            raise Refusal("version_mismatch")
        if source:
            ids.add(source[1])
            if source[2]:
                alternate.add((source[1], source[2]))
    doi = re.fullmatch(r"10\.48550/arxiv\.([0-9]{4}\.[0-9]{4,5})(v[1-9][0-9]*)?", candidate.doi or "", re.I)
    if doi:
        ids.add(doi[1])
        if doi[2]:
            alternate.add((doi[1], doi[2].lower()))
    elif (candidate.doi or "").lower().startswith("10.48550/arxiv.") and (ids or alternate):
        raise Refusal("version_mismatch")
    already_pinned = bool(revisions)
    if alternate:
        if not ids or any(key not in ids for key, _ in alternate):
            raise Refusal("version_mismatch")
        revisions.update(key + version for key, version in alternate if version)
    if len(ids) > 1 or len(revisions) > 1 or (ids and ZENODO.fullmatch(candidate.doi or "")):
        raise Refusal("version_mismatch")
    _check_raw_pins(candidate, raw, ids, revisions)
    return next(iter(revisions), None), bool(revisions) and not already_pinned


def arxiv_revision(candidate, urls=()):
    return _revision(candidate, urls)[0]


def bound_document(candidate, settings, revision, urls=()):
    maximum = min(50, settings.max_pdf_megabytes) * 1024 ** 2
    if revision:
        pinned, newly_bound = _revision(candidate, urls)
        if not re.fullmatch(r"[0-9]{4}\.[0-9]{4,5}v[1-9][0-9]*", revision) or revision != pinned:
            raise Refusal("version_mismatch")
        link = "https://arxiv.org/pdf/" + revision
        file = None
    else:
        match = ZENODO.fullmatch(candidate.doi or "")
        if not match:
            raise Refusal("missing_url")
        raw, _ = _read("https://zenodo.org/api/records/" + match[1], METADATA_BYTES, 15, metadata=True)
        link, file = zenodo_source(candidate, json.loads(raw), maximum)
    payload, mime = _read(link, maximum, 90)
    if not _plausible_pdf(payload, mime):
        raise Refusal("not_pdf")
    # Compare Zenodo's transport checksum in memory. The existing scientific
    # provenance continues to use the independent content digest of the bytes.
    if file and (len(payload) != file["size"] or
                 "md5:" + hashlib.md5(payload, usedforsecurity=False).hexdigest() != file["checksum"]):
        raise Refusal("unverified_file")
    doc = extract_large_pdf(payload, link, settings.max_pages, settings.max_extracted_characters, True)
    if doc.source_url != link or doc.content_hash != hashlib.sha256(payload).hexdigest():
        raise Refusal("unverified_file")
    if not identity_from_document(candidate, doc)["verified"]:
        raise Refusal("identity_mismatch")
    if revision and newly_bound and not doc.pages:
        raise Refusal("version_mismatch")
    if revision and doc.pages:
        labels = re.findall(r"arXiv:\s*([0-9]{4}\.[0-9]{4,5})(?:\s*v\s*([0-9]+))?\b",
                            doc.pages[0].text, re.I)
        if newly_bound and not any(v and key + "v" + v == revision for key, v in labels):
            raise Refusal("version_mismatch")
        if any(key != revision.split("v")[0] or (v and key + "v" + v != revision) for key, v in labels):
            raise Refusal("version_mismatch")
    return doc


def acquire(candidate, settings, urls, fetch, refresh, *, observations=None):
    """Return one document or a coarse access diagnosis. Never retry a rejected revision."""
    try:
        urls = tuple(urls()) if urls else ()
        version, newly_bound = _revision(candidate, urls)
        if observations is not None:
            observations["added_pin"] = newly_bound
        if ZENODO.fullmatch(candidate.doi or ""):
            return bound_document(candidate, settings, None), None
        if version:
            return bound_document(candidate, settings, version, urls), None
    except Exception as exc:
        return None, classify(exc)
    reason = "missing_url"
    tried = set()
    for url in urls:
        key = arxiv_pdf_key(url) or url
        if key in tried:
            continue
        if len(tried) >= MAX_SOURCES:
            break
        tried.add(key)
        try:
            return fetch(url, settings, refresh=refresh), None
        except Exception as exc:
            reason = classify(exc)
            if reason in {"access_restricted", "rate_limited"}:
                break
    return None, reason


def annotate(assessment, reason):
    """Record only technical pre-inference failures. Never edit a scientific receipt."""
    from dataclasses import replace
    run = assessment.execution
    if run.get("calls") or run.get("budget_stop"):
        return assessment
    outcome = run.get("outcome")
    if outcome == "text_coverage_failure":
        reason = "insufficient_coverage"
    elif outcome == "integrity_failure":
        reason = "identity_or_provenance"
    elif outcome != "manuscript_unavailable":
        return assessment
    return replace(assessment, execution={**run, "access_failure": reason or "other"})


def measure_access(counts, observation, prior, outcome, calls):
    """Fixed aggregate counters only. A successful turn is not proof of causal benefit."""
    if not observation:
        return
    flags = {"observed": True, "conflict": observation.get("conflict", False)}
    for group, active in (
        ("added_pin", observation.get("added_pin")),
        ("normalized", observation.get("normalized")),
        ("prior_access", prior == "manuscript_unavailable"),
        ("prior_coverage", prior == "text_coverage_failure"),
    ):
        if active:
            flags[group] = True
            flags[group + "_retrieved"] = observation["retrieved"]
            flags[group + "_dispatched"] = bool(calls)
            flags[group + "_completed"] = outcome == "success"
    for key, value in flags.items():
        counts[key] = counts.get(key, 0) + int(bool(value))
