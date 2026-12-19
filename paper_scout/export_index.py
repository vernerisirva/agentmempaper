"""Keep large, duplicated evidence in the individual public cards in Git.

The site builder and the Pages download both use the complete JSON array.
Only the Git copy of a large array uses references, always within its track.
"""
import argparse
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re

from paper_scout.config import ACTIVE_TRACKS, TRACK_SITES


INDEX_THRESHOLD = 64 * 1024 * 1024
ROW_THRESHOLD = 80 * 1024 * 1024
DETAIL_FIELDS = ("coverage", "evidence")
MARKER = "detail_quality_sha256"
ROW_MARKER = "public_row_sha256"


def _fingerprint(quality):
    return hashlib.sha256(json.dumps(quality, sort_keys=True).encode()).hexdigest()


def _card(row, track):
    path = (track / row["detail_json"]).resolve()
    if path.parent != track.resolve() / "papers" or path.suffix != ".json":
        raise ValueError("Invalid public paper detail path")
    card = json.loads(path.read_bytes())
    if card["canonical_id"] != row["canonical_id"] or card["detail_json"] != row["detail_json"]:
        raise ValueError("Mismatched public paper identity")
    return card


def _restore(row, track):
    quality = row["scholarly_quality"]
    expected = quality.pop(MARKER)
    card = _card(row, track)
    for field in DETAIL_FIELDS:
        quality[field] = card["scholarly_quality"][field]
    if quality != card["scholarly_quality"] or _fingerprint(quality) != expected:
        raise ValueError("Public assessment differs from the original export")


def expand_reference(row, track):
    if ROW_MARKER not in row:
        return row
    card = _card(row, track)
    restored = {k: v for k, v in card.items() if k not in row["omit"]}
    if _fingerprint(restored) != row[ROW_MARKER]:
        raise ValueError("Public card differs from the original export")
    return restored


def _reference(row, track):
    if MARKER in row["scholarly_quality"]:
        _restore(row, track)
    card = _card(row, track)
    fingerprint = _fingerprint(row)
    if _fingerprint({k: card[k] for k in row if k in card}) != fingerprint:
        raise ValueError("Public card differs from the original export")
    return {"canonical_id": row["canonical_id"], "detail_json": row["detail_json"],
            "omit": sorted(card.keys() - row.keys()), ROW_MARKER: fingerprint}


def convert(path: Path, *, for_git: bool, threshold=INDEX_THRESHOLD, row_threshold=ROW_THRESHOLD):
    if for_git and path.stat().st_size < threshold:
        return
    rows = json.loads(path.read_bytes())
    changed = 0
    for i, row in enumerate(rows):
        if ROW_MARKER in row:
            restored = expand_reference(row, path.parent.parent)
            if not for_git:
                rows[i] = restored
                changed += 1
            continue
        quality = row["scholarly_quality"]
        if for_git:
            if MARKER in quality or not any(quality.get(k) for k in DETAIL_FIELDS):
                continue
            summary = {k: v for k, v in quality.items() if k not in DETAIL_FIELDS}
            summary[MARKER] = _fingerprint(quality)
            # Prove the compact record can be restored before staging any change.
            _restore(dict(row, scholarly_quality=summary.copy()), path.parent.parent)
            row["scholarly_quality"] = summary
        elif MARKER in quality:
            _restore(row, path.parent.parent)
        else:
            continue
        changed += 1
    if changed or (for_git and path.stat().st_size >= row_threshold):
        # One paper per line keeps the Git index diffable. Pages retains the
        # builder's exact serialization, including the original record order.
        if for_git:
            data = "[\n" + ",\n".join(json.dumps(r, sort_keys=True) for r in rows) + "\n]"
            if len(data) >= row_threshold or not changed:
                # Even the metadata-only array eventually outgrows Git. The detail
                # cards are public supersets of the rows, in the same track.
                refs = [r if ROW_MARKER in r else _reference(r, path.parent.parent) for r in rows]
                data = "[\n" + ",\n".join(json.dumps(r, sort_keys=True) for r in refs) + "\n]"
                changed = len(refs)
        else:
            data = json.dumps(rows, indent=2, sort_keys=True)
        temp = path.with_suffix(".json.tmp")
        temp.write_text(data, encoding="utf-8")
        temp.replace(path)
        print(f"{path} {'indexed' if for_git else 'restored'} {changed} public assessments")


def _unique_object(pairs):
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("Duplicate key in public JSON")
    return value


def _exact_float(token):
    value = float(token)
    if not Decimal(token).is_finite() or Decimal(str(value)) != Decimal(token):
        raise ValueError("Public JSON number would lose precision")
    return value


def _compact_download(path):
    """Preserve complete ordered records, including non-ASCII text and typed JSON."""
    obj = json.loads(path.read_bytes(), object_pairs_hook=_unique_object, parse_float=_exact_float)
    rows = obj if path.parent.name == "data" else [obj]
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError("Unexpected public JSON shape")
    for row in rows:
        if ROW_MARKER in row or MARKER in (row.get("scholarly_quality") or {}):
            raise ValueError("Git references must be expanded before publishing")
    try:
        return json.dumps(obj, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    except UnicodeEncodeError:
        # Legacy strings can contain unpaired UTF-16 code units.
        return json.dumps(obj, ensure_ascii=True, allow_nan=False, separators=(",", ":")).encode()


def _compact_card_html(data):
    """Keep the newline separating adjacent tags. Never normalize prose."""
    if not data.startswith(b"<!doctype html>") or re.search(
            rb"<(?:pre|textarea|svg|style|script|code|template|math|xmp|listing|plaintext)\b"
            rb"|\sstyle\s*=|<!--|<[^<>]*\n[^<>]*>", data, re.I):
        return data
    return re.sub(rb"(?<=>)\n +(?=<)", b"\n", data)


def check_pages_size(root, *, pack=False):
    """Measure the same complete files before persistence and in the final Pages workspace."""
    original = saved = files = 0
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Unexpected symbolic link in the public site")
        if not path.is_file():
            continue
        size = path.stat().st_size
        original += size
        if size >= 1_000_000_000:
            raise ValueError("Individual file exceeds GitHub Pages capacity")
        if path.parent.name == "papers" and path.suffix == ".html":
            compact = _compact_card_html(path.read_bytes())
        elif ((path.name == "papers.json" and path.parent.name == "data")
              or (path.parent.name == "papers" and path.suffix == ".json")):
            compact = _compact_download(path)
        else:
            continue
        if len(compact) >= size:
            continue
        saved += size - len(compact)
        files += 1
        if pack:
            path.write_bytes(compact)
    used = original - saved
    print(f"Expanded public site: {original:,} bytes")
    print(f"Pages payload: {used:,} bytes after saving {saved:,} bytes across {files:,} JSON and HTML files")
    if used >= 1_000_000_000:
        raise ValueError("The published site exceeds GitHub Pages capacity")
    if used >= 750_000_000:
        print("::warning::Published site is above 75% of Pages capacity. Plan additional hosting capacity.")
    return used


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("git", "pages", "measure", "pack"))
    args = parser.parse_args()
    if args.mode in {"measure", "pack"}:
        check_pages_size(Path("docs"), pack=args.mode == "pack")
        raise SystemExit(0)
    for track in ACTIVE_TRACKS:
        convert(Path("docs") / TRACK_SITES[track][1] / "data/papers.json", for_git=args.mode == "git")
