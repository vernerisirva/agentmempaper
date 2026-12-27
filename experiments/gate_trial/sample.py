"""Draws the 60 development papers and freezes the exact requests. Run once, before any request.

    python -m experiments.gate_trial.sample draw STATE_ROOT PRIVATE_ROSTER EXPOSED_CSV
    python -m experiments.gate_trial.sample test STATE_ROOT PRIVATE_ROSTER T1=PAPER...

"test" writes a manifest with papers that earlier work already used, to check that both providers
accept the form. Their answers are never part of the results.

manifest.json is public and must not reveal the sample. The site publishes context identifiers next to
titles and decisions, and a plain request hash could be recomputed from a paper's text. So a case is
named by a hash of its complete private receipt, and request hashes are keyed with that receipt. The
roster with papers, strata and present decisions stays private. Stored outcomes of the 131 protected
papers are never opened, because their aliases are removed before any assessment is read.
"""
from collections import Counter
import csv
from hashlib import sha256
import hmac
import json
from pathlib import Path
import re
import sqlite3
import sys

from experiments.gate_trial import form
from paper_scout.batch_population import identities
from paper_scout.preliminary_pilot import exclusion_index
from paper_scout.promotion_protocol import GATE_VERSION, context_from_dict, reviewer_directed_text, validate_context

HERE = Path(__file__).parent
#: The runner only sends what the other files fix, and the ledger needs no freeze.
UNFROZEN = {"FROZEN.json", "trial.py"}
STATES = ("data/paper_scout.sqlite3", "data/deep_research/paper_scout.sqlite3", "data/engram/paper_scout.sqlite3",
          "data/computer_vision/paper_scout.sqlite3")
#: Since this moment DeepSeek reads the present request layout.
SINCE, UNTIL = "2026-12-16T08:30", "2026-12-27T09:00"
#: The last change to main before this file existed, so the seed was not chosen for its result.
SEED = "gate-trial-v1|597d6b0fbe8c3f5a6c6c4140933591f4c73c8bce|"
#: stratum: (papers, of them repeated). Passes are sorted into the first stratum that fits.
QUOTA = {"pass_theory": (6, 1), "pass_negative_result": (6, 1), "pass_no_statistics": (10, 2),
         "pass_few_statistics": (6, 1), "pass_with_statistics": (12, 2),
         "held_by_deepseek": (12, 2), "held_by_gemini": (8, 1)}
THEORY = re.compile(r"\b(?:theorem|lemma|proposition|corollary|proof)\b", re.I)
NEGATIVE = re.compile(
    r"\b(?:fail(?:s|ed|ure)? to (?:improve|generali[sz]e|transfer|help|outperform|beat)"
    r"|do(?:es)? not (?:improve|help|outperform|transfer|generali[sz]e|benefit|beat|reliably)"
    r"|no (?:significant|measurable|consistent|clear|reliable|evidence|benefit|improvement|gain|advantage)"
    r"|negative results?|(?:hurts?|degrades?|worsens?) (?:performance|accuracy)"
    r"|little (?:or no )?(?:benefit|gain|improvement)|not (?:sufficient|enough) to|null results?|underperforms?"
    r"|limits of|illusion|overestimat\w+|mirage)\b", re.I)
STATISTICS = re.compile(
    r"±|\\pm|\bstandard (?:deviation|error)s?\b|\bconfidence intervals?\b|\b95\s?% ?CI\b|\bbootstrap\w*\b"
    r"|\bp\s?[<=]\s?0?\.\d|\b(?:three|four|five|ten|\d+) (?:random |independent |different )?(?:seeds|runs)\b"
    r"|\bWilcoxon\b|\bt-test\b|\bMcNemar\b", re.I)


def wire(payload):
    return json.dumps(payload).encode()


def receipt(raw):
    """The public name of one stored assessment. Only its private bytes give it."""
    return sha256(b"gate-trial-receipt|" + raw.encode()).hexdigest()


def tag(raw, body):
    """The public fingerprint of one request, keyed with the paper's private receipt."""
    return hmac.new(sha256(b"gate-trial-key|" + raw.encode()).digest(), body, sha256).hexdigest()


def rank(paper, purpose="draw"):
    """The random order. It uses the private receipt, because the site's public data could rebuild any other."""
    return sha256((SEED + purpose + "|" + paper["receipt"]).encode()).hexdigest()


def assessments(root, blocked=lambda key: False):
    """(state file, row, canonical id, payload, stored text) of every completed assessment of the present gate."""
    for path in STATES:
        db = sqlite3.connect((Path(root) / path).resolve().as_uri() + "?mode=ro", uri=True)
        try:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='paper_quality_assessments'").fetchone():
                continue
            for row, key in db.execute("SELECT id,canonical_id FROM paper_quality_assessments ORDER BY id").fetchall():
                if blocked(key):
                    continue
                raw, = db.execute("SELECT payload_json FROM paper_quality_assessments WHERE id=?", (row,)).fetchone()
                payload = json.loads(raw)
                if (payload.get("quality_gate_version") == GATE_VERSION
                        and (payload.get("execution") or {}).get("outcome") == "success"):
                    yield path, row, key, payload, raw
        finally:
            db.close()


def requests(payload):
    """The four possible requests for one paper: both reviewers, first attempt and format retry."""
    context = context_from_dict(payload["execution"]["context"])
    validate_context(context)
    return {(role, attempt): form.request(role, context, payload["coverage"], retry=attempt == 2)
            for role in form.MODELS for attempt in (1, 2)}


def stratum(payload, abstract):
    execution = payload["execution"]
    if payload["quality_status"] != "pass":
        return "held_by_gemini" if execution["primary"]["decision"] != "pass" else "held_by_deepseek"
    text = execution["context"]["text"]
    count = len(STATISTICS.findall(text))
    return ("pass_theory" if len(THEORY.findall(text)) >= 40 else
            "pass_negative_result" if NEGATIVE.search(abstract) else
            "pass_no_statistics" if not count else "pass_few_statistics" if count < 3 else "pass_with_statistics")


def frame(root, exposed_csv):
    index, reserved, _ = exclusion_index(Path(root), claims=True)
    with open(exposed_csv, encoding="utf-8") as stream:
        exposed = {a for r in csv.DictReader(stream) for a in identities(r["key"])}
    exposed |= {index.get(a, a) for a in exposed}
    counts = Counter()

    def blocked(key):
        aliases = {index.get(a, a) for a in identities(key)} | set(identities(key))
        reason = "protected_suppressed_or_claimed" if aliases & reserved else "used_before" if aliases & exposed else None
        counts[reason or "readable"] += 1
        return bool(reason)

    papers = {}
    for path, row, key, payload, raw in assessments(root, blocked):
        if not SINCE <= payload["assessed_at"] < UNTIL:
            counts["outside_period"] += 1
            continue
        if reviewer_directed_text(payload["execution"]["context"]["text"]):
            counts["reviewer_directed"] += 1
            continue
        with sqlite3.connect((Path(root) / path).resolve().as_uri() + "?mode=ro", uri=True) as db:
            title, abstract = db.execute("SELECT title,abstract FROM papers WHERE canonical_key=?", (key,)).fetchone()
        group = next(iter(sorted({index.get(a, a) for a in identities(key)})))
        papers[group] = dict(state=path, row=row, paper=key, title=title, receipt=receipt(raw),   # A later assessment replaces an earlier one.
                             context_id=payload["execution"]["context"]["context_id"],
                             run_id=payload["execution"]["run_id"],
                             stratum=stratum(payload, f"{title}. {abstract or ''}"),
                             decision="pass" if payload["quality_status"] == "pass" else "hold")
    return list(papers.values()), counts


def draw(papers):
    chosen = []
    for name, (size, repeated) in QUOTA.items():
        members = sorted((p for p in papers if p["stratum"] == name), key=rank)
        if len(members) < size:
            raise ValueError("too few papers in " + name)
        for i, paper in enumerate(members[:size]):
            chosen.append(dict(paper, repeat=i < repeated, frame=len(members)))
    chosen.sort(key=lambda p: rank(p, "order"))
    return [dict(p, case=f"G{i:02d}") for i, p in enumerate(chosen, 1)]


def write(root, chosen, roster, **private):
    """The private roster and the public manifest for these papers."""
    wanted = {p["paper"]: p for p in chosen}
    for _, _, key, payload, raw in assessments(root, lambda key: key not in wanted):
        paper = wanted[key]
        if receipt(raw) == paper["receipt"]:
            paper["requests"] = {f"{role}-{attempt}": tag(raw, wire(body))
                                 for (role, attempt), body in requests(payload).items()}
    text = json.dumps(dict(version=form.VERSION, cases=chosen, **private),
                      indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    path = Path(roster)
    path.touch(mode=0o600)
    path.write_text(text, encoding="utf-8")
    public = dict(version=form.VERSION, private_roster_sha256=sha256(text.encode()).hexdigest(),
                  cases=[{k: p[k] for k in ("case", "receipt", "repeat", "requests")} for p in chosen])
    (HERE / "manifest.json").write_text(json.dumps(public, indent=1) + "\n", encoding="utf-8")


def freeze():
    """Record the hash of every file that decides what is asked, of whom, and how it is judged."""
    names = sorted(p.name for p in HERE.iterdir() if p.is_file() and p.name not in UNFROZEN)
    files = {n: sha256((HERE / n).read_bytes()).hexdigest() for n in names}
    (HERE / "FROZEN.json").write_text(json.dumps(dict(version=form.VERSION, files=files), indent=1) + "\n", encoding="utf-8")


def main(command, root, roster, *rest):
    if command == "draw":
        papers, counts = frame(root, *rest)
        chosen = draw(papers)
        write(root, chosen, roster, since=SINCE, until=UNTIL, exclusions=dict(counts),
              frame=dict(Counter(p["stratum"] for p in papers)))
        print(json.dumps(dict(frame=Counter(p["stratum"] for p in papers), exclusions=counts,
                              drawn=Counter(p["stratum"] for p in chosen))))
    elif command == "test":
        papers = dict(reversed(item.split("=", 1)) for item in rest)
        latest = {key: receipt(raw) for _, _, key, _, raw in assessments(root, lambda key: key not in papers)}
        write(root, [dict(case=case, paper=key, repeat=False, receipt=latest[key]) for key, case in papers.items()], roster)
    else:
        raise SystemExit("unknown command")
    freeze()


if __name__ == "__main__":
    main(*sys.argv[1:])
