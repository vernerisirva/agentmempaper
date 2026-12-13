"""Keep large, duplicated evidence in the individual public cards in Git.

The site builder and the Pages download both use the complete JSON array.
Only the Git copy of a large array uses references, always within its track.
"""
import argparse
import hashlib
import json
from pathlib import Path

from paper_scout.config import ACTIVE_TRACKS, TRACK_SITES


INDEX_THRESHOLD = 64 * 1024 * 1024
DETAIL_FIELDS = ("coverage", "evidence")
MARKER = "detail_quality_sha256"


def _fingerprint(quality):
    return hashlib.sha256(json.dumps(quality, sort_keys=True).encode()).hexdigest()


def _restore(row, track):
    quality = row["scholarly_quality"]
    expected = quality.pop(MARKER)
    path = (track / row["detail_json"]).resolve()
    if path.parent != track.resolve() / "papers" or path.suffix != ".json":
        raise ValueError("Invalid public paper detail path")
    card = json.loads(path.read_bytes())
    if card["canonical_id"] != row["canonical_id"] or card["detail_json"] != row["detail_json"]:
        raise ValueError("Mismatched public paper identity")
    for field in DETAIL_FIELDS:
        quality[field] = card["scholarly_quality"][field]
    if quality != card["scholarly_quality"] or _fingerprint(quality) != expected:
        raise ValueError("Public assessment differs from the original export")


def convert(path: Path, *, for_git: bool, threshold=INDEX_THRESHOLD):
    if for_git and path.stat().st_size < threshold:
        return
    rows = json.loads(path.read_bytes())
    changed = 0
    for row in rows:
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
    if changed:
        # One paper per line keeps the Git index diffable. Pages retains the
        # builder's exact serialization, including the original record order.
        if for_git:
            data = "[\n" + ",\n".join(json.dumps(r, sort_keys=True) for r in rows) + "\n]"
        else:
            data = json.dumps(rows, indent=2, sort_keys=True)
        temp = path.with_suffix(".json.tmp")
        temp.write_text(data, encoding="utf-8")
        temp.replace(path)
        print(f"{path} {'indexed' if for_git else 'restored'} {changed} public assessments")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("git", "pages"))
    args = parser.parse_args()
    for track in ACTIVE_TRACKS:
        convert(Path("docs") / TRACK_SITES[track][1] / "data/papers.json", for_git=args.mode == "git")
