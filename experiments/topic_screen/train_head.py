"""Train the topic heads in config/topic_head.json and report held-out performance.

usage: python experiments/topic_screen/train_head.py [--write]

Needs scikit-learn in addition to requirements.txt (training only; the screen itself
uses numpy). Features come from paper_scout.research.features with the pinned encoder,
so training and screening embed text identically. lbfgs on this data is deterministic.
"""
from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from paper_scout import research  # noqa: E402

HERE = Path(__file__).resolve().parent
C = 1.0


def load(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        return [json.loads(line) for line in stream]


def scores(y, pred):
    true, hit = y.any(1), pred.any(1)
    tp = int((true & hit).sum())
    return {"papers": len(y), "in_scope": int(true.sum()), "admitted": int(hit.sum()),
            "recall": round(tp / max(1, true.sum()), 3), "precision": round(tp / max(1, hit.sum()), 3)}


def main():
    from sklearn.linear_model import LogisticRegression
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="write config/topic_head.json")
    args = parser.parse_args()
    categories = research.settings()["topics"]
    train, heldout = load(HERE / "train.jsonl.gz"), load(HERE / "heldout.jsonl")
    encoder = research.load_encoder()
    embed = lambda rows: research.features(encoder, [(r["title"], r["abstract"]) for r in rows])
    labels = lambda rows: np.array([[c in r["categories"] for c in categories] for r in rows])
    x, y = embed(train), labels(train)
    heads = [LogisticRegression(C=C, class_weight="balanced", max_iter=3000).fit(x, y[:, k])
             for k in range(len(categories))]
    weights = np.vstack([h.coef_[0] for h in heads])
    bias = np.array([h.intercept_[0] for h in heads])

    xh, yh = embed(heldout), labels(heldout)
    p = 1 / (1 + np.exp(-(xh @ weights.T + bias)))
    screen = research.settings()["screen"]
    bar = np.array([screen["admission"][c] for c in categories])
    days = len({r["day"] for r in heldout})
    report = {"admission": scores(yh, p >= bar), "attention_floor": scores(yh, p >= screen["attention_floor"]),
              "heldout_days": days,
              "per_category": {c: {"true": int(yh[:, k].sum()), "admitted": int((p[:, k] >= bar[k]).sum()),
                                   "hits": int(((p[:, k] >= bar[k]) & yh[:, k]).sum())}
                               for k, c in enumerate(categories)}}
    print(json.dumps(report, indent=2))
    if args.write:
        head = {"encoder": {"model": research.MODEL, "revision": research.REVISION},
                "features": "title[:600] and title + '. ' + abstract[:3500], each L2-normalised, concatenated",
                "categories": categories,
                "training": {"papers": len(train), "in_scope": int(y.any(1).sum()),
                             "days": f"{min(r['day'] for r in train)}..{max(r['day'] for r in train)}",
                             "labels": "gemini-3.8-flash under config/topic_rubric.md",
                             "model": f"one-vs-rest logistic regression, C={C}, balanced class weights"},
                "heldout": report,
                "weights": [[round(float(v), 8) for v in row] for row in weights],
                "bias": [round(float(v), 8) for v in bias]}
        (ROOT / "config/topic_head.json").write_text(json.dumps(head, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
