"""An order for the scientific reviews that uses the reading score. Switched off in config/queue_policy.json.

Only the ORDER changes. Eligibility, limits, budgets, reviewers and the promotion decision do not know
about it, and a score never reaches a reviewer. The order of one run:

1. First reviews that wait only for their second reader, then fresh Tier 1 papers, by the rules used today.
   Here they come before everything else instead of sharing the turns.
2. The other turns repeat a pattern of twenty: nine for new papers with a score of ``BAR`` or more, nine for
   the best score of any age, one drawn at random and one for the longest wait. An empty lane passes its
   turn on. The random lane shows what the score misses, so its papers must never be picked by score.

Every eligible paper keeps a place. A paper without a score counts as ``NEUTRAL``, not as zero.
"""

from __future__ import annotations

from contextlib import closing
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
from random import Random
import sqlite3
import sys

from paper_scout import trial_hold

POLICY = Path(__file__).parent.parent / "config/queue_policy.json"
BAR, NEUTRAL = 80.0, 50.0
#: With fewer scored papers than this the score cannot order the queue, and today's order is used.
MIN_SCORED = 0.5
#: F new and high interest, I best interest of any age, R random, O longest wait.
PATTERN = "FIFIFIFIIFIFIFIRFIFO"
LANES = dict(F="new, high interest", I="best interest", R="random check", O="longest wait")


def enabled(day):
    """Whether the owner has switched this order on. Never before the frozen gate trial is over."""
    try:
        policy = json.loads(POLICY.read_text())["policy"]
    except (OSError, ValueError, KeyError, TypeError):
        policy = None
    if policy not in ("current", "interest"):
        print("::warning::config/queue_policy.json is not readable. The current order is used.", file=sys.stderr)
    return policy == "interest" and day > trial_hold.DAYS[1]


def totals(path):
    """The reading score of every scored paper, from stored parts. It asks no model."""
    from paper_scout import interest
    from paper_scout.interest_run import _votes
    reference = interest.load_reference()
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        votes = _votes(db)
        rows = db.execute("SELECT paper,result FROM interest_scores_v1 WHERE version=? AND step='score'",
                          (interest.VERSION,)).fetchall()
    result = {}
    for paper, raw in rows:
        item = json.loads(raw)
        ranks = {k: interest.standing(reference[k], v) for k, v in interest.scales(item).items()}
        result[paper] = interest.total(ranks, votes.get(paper, 0), item["terms_only"])
    return result


def score_of(candidate, known):
    """An arXiv paper is scored under its arXiv number, any other under its library key."""
    names = [a for a in candidate.identities if a.startswith("arxiv:")] + [candidate.canonical_id]
    return next((known[n] for n in names if n in known), None)


def arrange(first, rest, known, waited, day, start=0):
    """``first`` as it stands, then all of ``rest`` in the pattern above, starting at turn ``start``.

    ``waited`` maps a canonical id to its discovery day. The random lane depends only on the UTC day, so
    a run can be repeated and the chance of each draw is on record.
    """
    points = {c.canonical_id: score_of(c, known) for c in rest}
    if not rest or sum(v is not None for v in points.values()) < MIN_SCORED * len(rest):
        raise ValueError("too few papers have a reading score")

    def value(c):
        points_ = points[c.canonical_id]
        return NEUTRAL if points_ is None else points_

    def tie(c):
        return sha256(f"{day}|{c.canonical_id}".encode()).hexdigest()

    def new(c):
        return c.queue == "recent" and value(c) >= BAR

    draw = sorted(rest, key=lambda c: c.canonical_id)
    Random(f"explore|{day}").shuffle(draw)
    best = sorted(rest, key=lambda c: (-value(c), tie(c)))
    lanes = dict(F=iter([c for c in best if new(c)]), I=iter([c for c in best if not new(c)]), R=iter(draw),
                 O=iter(sorted(rest, key=lambda c: (waited[c.canonical_id], tie(c)))))
    result, used, chance = list(first), set(), 1 / len(rest)
    for turn in range(start, start + len(rest)):
        for lane in (PATTERN[turn % len(PATTERN)], "F", "I"):
            c = next((c for c in lanes[lane] if c.canonical_id not in used), None)
            if c is not None:
                break
        used.add(c.canonical_id)
        result.append(replace(c, lane=LANES[lane], interest=points[c.canonical_id],
                              lane_chance=chance if lane == "R" else None))
    return result
