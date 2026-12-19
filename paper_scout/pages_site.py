"""Build the Pages view and the complete public download from one validated export."""
import argparse
import gzip
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, urlsplit

from paper_scout.config import TRACK_SITES
from paper_scout.export_index import MARKER, _exact_float, _restore, _unique_object, expand_reference
from paper_scout.promotion_protocol import INJECTION_SCAN_VERSION
from paper_scout.public_release import FORMAT, PART_LIMIT, PUBLIC_URL, REPOSITORY


def _json(obj):
    try:
        return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    except UnicodeEncodeError:  # Older cards can contain isolated UTF-16 code units.
        return json.dumps(obj, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def _load(path):
    return json.loads(path.read_bytes(), object_pairs_hook=_unique_object, parse_float=_exact_float)


def _records(track):
    rows = _load(track / "data/papers.json")
    if not isinstance(rows, list):
        raise ValueError("Expected public paper array")
    for row in rows:
        row = expand_reference(row, track)
        if MARKER in (row.get("scholarly_quality") or {}):
            _restore(row, track)
        yield row


def _chunks(rows, limit=PART_LIMIT):
    size, chunk = 2, []
    for row in rows:
        encoded = _json(row)
        if len(encoded) + 2 > limit:
            raise ValueError("Single record exceeds archive part limit")
        if size + len(encoded) + bool(chunk) > limit:
            yield len(chunk), b"[" + b",".join(chunk) + b"]"
            size, chunk = 2, []
        size += len(encoded) + bool(chunk)
        chunk.append(encoded)
    yield len(chunk), b"[" + b",".join(chunk) + b"]"


def _reading_notes(card, caption):
    """Only show the selected version's existing observations under its actual status."""
    if caption not in {"Paper Scout assessment · Passed AI screen",
                       "Paper Scout assessment · Assessment inconclusive",
                       "Paper Scout assessment · Scientifically insufficient"}:
        return ""
    quality = card.get("scholarly_quality") or {}
    review = quality.get("promotion") or {}
    primary = review.get("primary") or {}
    coverage = quality.get("coverage") or {}
    context = primary.get("context_id")
    ids = primary.get("evidence_ids")
    if (card.get("assessment_earlier_revision") or review.get("provenance_status") != "pass"
            or review.get("injection_scan") != {"version": INJECTION_SCAN_VERSION, "matches": []}
            or review.get("outcome") != "success" or not primary.get("source_content_hash")
            or primary["source_content_hash"] != quality.get("source_content_hash")
            or primary["source_content_hash"] != coverage.get("source_content_hash")
            or primary.get("canonical_id") != card["canonical_id"]
            or not context or context != coverage.get("evidence_context_id")
            or not isinstance(ids, list) or not ids or not all(isinstance(i, str) and i for i in ids)):
        return ""
    bound = {block["evidence_id"] for item in quality.get("evidence") or []
             if isinstance(item, dict) and item.get("context_id") == context
             for block in item.get("source_blocks") or []
             if isinstance(block, dict) and isinstance(block.get("evidence_id"), str)
             and isinstance(item.get("evidence_ids"), list) and block["evidence_id"] in item["evidence_ids"]
             and isinstance(block.get("text"), str) and block["text"].strip()
             and sha256(block["text"].encode()).hexdigest() == block.get("content_hash")}
    if not set(ids) <= bound:
        return ""
    fields = (("Contribution", "scoped_contribution"), ("Evidence and claims", "claim_evidence_alignment"),
              ("Limits", "limitations"))
    if not all(isinstance(primary.get(k), str) and primary[k].strip() for _, k in fields):
        return ""
    notes = "".join(f"<p><strong>{heading}</strong> {escape(primary[key])}</p>" for heading, key in fields)
    return ('<details id="reading-notes" class="detail-panel wide" style="overflow-wrap:anywhere">'
            '<summary>Reading notes · Primary AI reviewer</summary>'
            '<p>One reviewer’s interpretation. Check the outcome in the page heading and the '
            'manuscript passages in the full record.</p>' + notes + '</details>')


def _card(path, directory, revision):
    card = _load(path)
    detail = Path("papers") / path.name
    if (card["detail_json"] != str(detail) or card["detail_page"] != str(detail.with_suffix(".html"))
            or not card["canonical_id"] or not card["title"]):
        raise ValueError("Inconsistent public card identity")
    source = path.with_suffix(".html").read_bytes()
    if b'<main ' not in source or b'</main>' not in source or path.name.encode() not in source:
        raise ValueError("Missing complete detail page or download link")
    base = f"https://raw.githubusercontent.com/{REPOSITORY}/{revision}/docs/"
    url = base + quote(str(Path(directory) / detail))
    pointer = _json(dict(format="paper-scout-card-v1", canonical_id=card["canonical_id"],
                         url=url, sha256=sha256(path.read_bytes()).hexdigest()))
    title = escape(card["title"])
    text = escape((card.get("abstract_summary") or "")[:260])
    # Feed consolidation reconciles aliases, revisions and missing receipts in
    # the generated HTML. The underlying card can carry an older decision.
    caption = re.search(
        r'<p class="eyebrow">(Paper Scout assessment · [^<]*(?:<a href="[a-zA-Z0-9._/-]+\.html">'
        r'Current research card and receipt</a>)?)</p>', source.decode("utf-8"))
    label = caption[1] if caption else "Paper Scout archive"
    published = escape(str(card.get("publication_date") or ""))
    link = card.get("url") or ""
    paper = ""
    if urlsplit(link).scheme in {"http", "https"}:
        paper = f'<a href="{escape(link)}">Open paper</a> · '
    # The complete, already-rendered main element stays pinned to this exact public
    # revision. A readable page and direct data link survive JS or CDN failure.
    page = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="../style.css">
<script defer src="../paper.js"></script>
<main class="page" id="main-content" data-sha="{sha256(source).hexdigest()}">
<header class="archive-hero paper-detail-hero"><a class="brand" href="../index.html">Paper Scout</a>
<p class="eyebrow">{label} · {published}</p><h1>{title}</h1>
<p class="hero-copy">{text}</p>{paper}<a id="record" href="{url}">Full record and assessment (JSON)</a>
<p id="status" role="status">Full details require JavaScript. The complete record is linked above.</p>
</header>{_reading_notes(card, label)}</main></html>"""
    return pointer, page.encode("utf-8", errors="replace")


def _downloads(track, revision, parts):
    base = f"{PUBLIC_URL}/scout-data-{revision}/"
    prefix = "" if track == "agent_memory" else "../"
    names = {t: ("Agent Memory" if t == "agent_memory" else label)
             for t, (label, _) in TRACK_SITES.items()}
    tracks = " · ".join(f'<a href="{prefix}{Path(path) / "downloads.html"}">{names[t]}</a>'
                        for t, (_, path) in TRACK_SITES.items() if t != track)
    data = dict(format=FORMAT, revision=revision, track=track,
                parts=[dict(p, url=base + p["name"]) for p in parts])
    links = "".join(f'<li><a href="{p["url"]}">{p["name"]}</a> · {p["rows"]:,} papers · '
                    f'{p["bytes"] / 1e6:.2f} MB</li>' for p in data["parts"])
    html = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Research data · Paper Scout</title><link rel="stylesheet" href="style.css">
<main class="page"><header class="archive-hero">
<a class="brand" href="{prefix}index.html">Paper Scout</a><h1>{names[track]} data</h1>
<p class="hero-copy">{sum(p['rows'] for p in parts):,} records · {revision[:12]}</p>
<p>Other collections · {tracks}</p>
<p>The feed combines records across collections. A paper can appear in more than one collection.</p>
<p>Download every part in order. Each gzip file contains a JSON array with complete public
records, including available scientific assessments. Combine the arrays in sequence.</p>
<ol>{links}</ol>
<p><a href="data/papers.json">JSON download manifest</a> · <a href="data/papers.csv">CSV</a> ·
<a href="data/papers.bib">BibTeX</a></p>
<p>Each individual paper JSON address now returns a pointer. Follow its url field to read the complete record.</p>
</header></main></html>"""
    return _json(data), html.encode()


def build(root, revision, pages=None, downloads=None):
    if not re.fullmatch("[0-9a-f]{40}", revision) or (pages is None) != (downloads is None):
        raise ValueError("Expected committed public revision and paired destinations")
    if pages is not None:
        for directory in pages, downloads:
            if directory.resolve().is_relative_to(root.resolve()):
                raise ValueError("Staging must be outside source")
            directory.mkdir()
    files = set()
    for path in root.rglob("*"):
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError("Non-regular public path")
        if path.is_file():
            files.add(path.relative_to(root))
    count = size = cards = packed = 0

    def emit(rel, payload):
        nonlocal count, size
        size += len(payload)
        count += 1
        if size >= 1_000_000_000:
            raise ValueError("Published site exceeds GitHub Pages capacity")
        if pages is not None:
            dest = pages / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as stream:
                stream.write(payload)

    manifest = dict(format=FORMAT, revision=revision, parts=[])
    for track, (_, directory) in TRACK_SITES.items():
        folder = Path(directory)
        parts = []
        for number, (rows, raw) in enumerate(_chunks(_records(root / folder)), 1):
            data = gzip.compress(raw, compresslevel=5, mtime=0)
            name = f"{track}-{number:04d}.json.gz"
            if downloads is not None:
                (downloads / name).write_bytes(data)
            parts.append(dict(name=name, rows=rows, bytes=len(data), sha256=sha256(data).hexdigest()))
            packed += len(data)
        manifest["parts"].extend(parts)
        index, listing = _downloads(track, revision, parts)
        files.remove(folder / "data/papers.json")
        emit(folder / "data/papers.json", index)
        emit(folder / "downloads.html", listing)
        emit(folder / "paper.js", Path(__file__).with_name("paper.js").read_bytes())
        for path in sorted((root / folder / "papers").glob("*.json")):
            rel = path.relative_to(root)
            files.remove(rel)
            files.remove(rel.with_suffix(".html"))
            pointer, page = _card(path, directory, revision)
            emit(rel, pointer)
            emit(rel.with_suffix(".html"), page)
            cards += 1
    for rel in sorted(files):
        if ("papers" in rel.parts or rel.suffix not in {".html", ".css", ".md", ".json", ".csv", ".bib"}
                or rel.name in {"downloads.html", "papers.json"}):
            raise ValueError(f"Unexpected public file {rel}")
        content = (root / rel).read_bytes()
        if rel == Path("data/radar.json"):
            emit(Path("data/radar.json.gz"), gzip.compress(content, compresslevel=6, mtime=0))
            continue
        if rel == Path("radar.html"):
            raw = f"https://raw.githubusercontent.com/{REPOSITORY}/{revision}/docs/data/radar.json"
            content = content.replace(b'data-index="data/radar.json"',
                                      f'data-index="data/radar.json.gz" data-fallback="{raw}"'.encode())
        if rel.suffix == ".html":
            content = content.replace(b'href="data/papers.json"', b'href="downloads.html"')
            if rel == Path("index.html"):
                if b"</nav>" not in content:
                    raise ValueError("Missing feed navigation")
                content = content.replace(b"</nav>", b' <a href="downloads.html">Data</a></nav>', 1)
        emit(rel, content)
    if downloads is not None:
        (downloads / "manifest.json").write_bytes(_json(manifest))
    print(f"Pages payload: {size:,} bytes in {count:,} files, {cards:,} detail pages")
    print(f"Complete public archives: {packed:,} bytes in {len(manifest['parts'])} parts")
    if size >= 750_000_000:
        print("::warning::Published site exceeds 75% of Pages capacity")
    return size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("measure", "stage"))
    parser.add_argument("workspace", type=Path, nargs="?")
    args = parser.parse_args()
    root = Path("docs")
    if args.mode == "measure":
        build(root, "0" * 40)
        return
    if not args.workspace:
        parser.error("stage requires a fresh workspace")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    # deploy_only expands Git indexes for schema checks. Their values are
    # independently checked against HEAD by public_release before upload.
    excludes = [f":(exclude){root / directory / 'data/papers.json'}" for _, directory in TRACK_SITES.values()]
    subprocess.run(["git", "diff", "--quiet", revision, "--", "docs", *excludes], check=True)
    tracked = {Path(p) for p in subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "-z", revision, "docs"], text=True).split("\0") if p}
    if tracked != {p for p in root.rglob("*") if p.is_file()}:
        raise ValueError("Public tree differs from committed file list")
    build(root, revision, args.workspace / "scout-pages", args.workspace / "scout-downloads")


if __name__ == "__main__":
    main()
