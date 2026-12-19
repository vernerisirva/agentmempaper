"""Frozen offline audit of public data. Never calls a scientific provider."""
from __future__ import annotations

from collections import Counter, defaultdict
import csv
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
from math import sqrt
import json
from pathlib import Path
import re
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SNAPSHOT = "46c4bf1df92339bf8a41cad9cfb0479c8434e450"
TOPIC = "experiments/topic_screen/heldout.jsonl"
CITATIONS = "docs/data/citations.json"
COLUMNS = ("canonical_id", "split", "stratum", "source", "detail_json")
QUOTAS = dict(promoted=80, conflict=80, primary_uncertain=10, insufficient=1,
              recent=50, historical=50, trending=50, technical=20,
              high_citation=15, topic_miss=30, topic_negative=30)


def priority(purpose, key):
    return sha256(f"capacity-2026-v1|{purpose}|{key}".encode()).digest()


def sample(frame, quotas=QUOTAS):
    """Stable per-group sample with independent split and shuffle keys."""
    groups = defaultdict(list)
    for row in frame:
        groups[row["stratum"]].append(row)
    result = []
    for group, n in quotas.items():
        pool = groups[group]
        if len(pool) < n:
            raise ValueError(f"{group} has only {len(pool)} members")
        pool.sort(key=lambda r: priority("select", r["canonical_id"]))
        chosen = sorted(pool[:n], key=lambda r: priority("split", r["canonical_id"]))
        for i, row in enumerate(chosen):
            reserved = row["source"] == TOPIC or i < n // 5
            result.append(dict(row, split="holdout" if reserved else "audit"))
    if len({r["canonical_id"] for r in result}) != len(result):
        raise ValueError("Duplicate manuscript across strata")
    return sorted(result, key=lambda r: priority("order", r["canonical_id"]))


def classify_topic(screen, source):
    predicted = screen.classify(SimpleNamespace(title=source["title"], abstract=source["abstract"]))
    return dict(canonical_id="arxiv:" + source["id"], source=TOPIC, detail_json="",
                score=predicted.score, prediction=predicted.decision, tags=predicted.tags,
                truth=source["categories"], day=source["day"], gemini=bool(source["gemini"]),
                deepseek=bool(source["deepseek"]))


def decisions(quality):
    promo = quality.get("promotion") or {}
    return ((promo.get("primary") or {}).get("decision"),
            (promo.get("adjudicator") or {}).get("promotion_decision"))


def stratum(row):
    a, b = decisions(row["quality"])
    if row["status"] == "screened" and (a, b) == ("pass", "pass"):
        return "promoted"
    if row["status"] == "insufficient":
        return "insufficient"
    if row["status"] == "inconclusive":
        if (a, b) == ("pass", "uncertain"):
            return "conflict"
        if a == "uncertain":
            return "primary_uncertain"
    if row["status"] == "unavailable":
        return "technical"
    if row["status"] == "queued" and not row["quality"].get("assessed_at"):
        if row["trend"] > 0:
            return "trending"
        if row["date"]:
            return "recent" if row["date"] >= "2026-12-13" else "historical"
    return None


def feed_rows(root):
    # Frozen public HTML gives one representative of each production alias group.
    cards = {}
    for directory in ("", "deep-research/", "engram/", "computer-vision/"):
        source = f"docs/{directory}data/papers.json"
        for card in json.loads((root / source).read_bytes()):
            cards[directory + card["detail_page"]] = (source, card)
    markup = (root / "docs/index.html").read_text()
    pattern = (r'<article data-authors="[^"]*" data-topics="([^"]*)" data-date="([^"]*)"\s+'
               r'data-relevance="(\d+)"[^>]*data-trending="([^"]+)" data-status="([^"]+)">'
               r'.*?<h2><a href="([^"]+)"')
    parsed = re.findall(pattern, markup, re.S)
    if len(parsed) != 7983 or len({r[-1] for r in parsed}) != len(parsed):
        raise ValueError(f"Expected the public export at {SNAPSHOT}")
    for topics, date, score, trend, status, detail in parsed:
        source, card = cards[detail]
        row = dict(canonical_id=card["canonical_id"], score=int(score), date=date, trend=float(trend),
                   topics=topics.split("|") if topics else [], status=status, quality=card["scholarly_quality"],
                   source=source, detail_json="docs/" + detail.removesuffix(".html") + ".json")
        yield dict(row, stratum=stratum(row))


def build_frame(feed, topics, classics):
    seen = {r["canonical_id"] for r in topics}
    for row in feed:
        if row["canonical_id"] not in seen and row["stratum"]:
            yield row
    feed_ids = {r["canonical_id"] for r in feed}
    seen.update(feed_ids)
    for paper in classics[:50]:
        match = re.fullmatch(r"https://arxiv.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?", paper["manuscript"] or "")
        if match:
            key = "arxiv:" + match[1]
            if key not in seen:
                yield dict(canonical_id=key, source=CITATIONS, detail_json="", stratum="high_citation")
                seen.add(key)
    for row in topics:
        if row["prediction"] != "relevant" and row["canonical_id"] not in feed_ids:
            yield dict(row, stratum="topic_miss" if row["truth"] else "topic_negative")


def data(root):
    import os
    os.environ["HF_HUB_OFFLINE"] = "1"
    from paper_scout.research import SemanticScreen
    screen = SemanticScreen()
    topics = [classify_topic(screen, json.loads(line)) for line in (root / TOPIC).read_text().splitlines()]
    feed = list(feed_rows(root))
    classics = json.loads((root / CITATIONS).read_bytes())["views"]["classics"]["papers"]
    return feed, topics, list(build_frame(feed, topics, classics))


def write_manifest(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def blind_rows(rows, task):
    task = {"scope": "topic", "evidence": "evidence"}[task]
    groups = (("promoted", "conflict") if task == "evidence" else
              ("promoted", "conflict", "historical", "recent", "trending"))
    n = 8 if task == "evidence" else 6
    selected = []
    for group in groups:
        pool = [r for r in rows if r["stratum"] == group and r["split"] == "audit"]
        selected.extend(sorted(pool, key=lambda r: priority(task, r["canonical_id"]))[:n])
    return sorted(selected, key=lambda r: priority(task + "-order", r["canonical_id"]))


def blocks(quality):
    from paper_scout.evidence_context import SourceSpan, _span_text, digest

    text = {}
    for item in quality["evidence"]:
        for block in item["source_blocks"]:
            value = _span_text(tuple(SourceSpan(**s) for s in block["source_spans"]))
            if digest(value) != block["content_hash"]:
                raise ValueError("Block text mismatch")
            key = block["evidence_id"]
            if text.setdefault(key, value) != value:
                raise ValueError("Evidence ID is not unique")
    return text


def excerpt_windows(assessment, texts):
    """Match excerpts lexically. Avoid using verdicts to choose corroboration."""
    evaluation = assessment["evaluation_assessment"]

    def terms(value):
        return set(re.findall(r"[a-z]{4,}|\d+(?:\.\d+)?", value.lower()))

    def similarity(key):
        overlap = terms(evaluation) & terms(texts[key])
        return sum(3 if word[0].isdigit() else 1 for word in overlap)

    ranked = sorted(assessment["evidence_ids"], key=similarity, reverse=True)
    return [evaluation, assessment["limitations"], *[" ".join(texts[k].split()) for k in ranked[:2]]]


def case_input(root, row, task, number):
    """Bind the rendered prompt and available follow-up evidence to the manuscript."""
    card = json.loads((root / row["detail_json"]).read_bytes())
    if card["canonical_id"] != row["canonical_id"]:
        raise ValueError("Unexpected paper ID")
    texts = {}
    if task == "evidence":
        quality = card["scholarly_quality"]
        texts = blocks(quality)
        fields = excerpt_windows(quality["promotion"]["primary"], texts)
    else:
        fields = [card["title"], card["abstract_summary"] or ""]
    prompt = "\n".join([str(number), *fields]) + "\n\n"
    payload = json.dumps([task, card["canonical_id"], prompt, texts], sort_keys=True,
                         ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return prompt, sha256(payload).hexdigest()


def checked_cases(root, rows, task):
    selected = blind_rows(rows, task)
    with (HERE / f"{task}.csv").open(encoding="utf-8") as source:
        judgments = list(csv.DictReader(source))
    cases = []
    for i, (row, label) in enumerate(zip(selected, judgments, strict=True), start=1):
        prompt, digest = case_input(root, row, task, i)
        if (label["case"] != str(i) or label["canonical_id"] != row["canonical_id"]
                or label["input_sha256"] != digest):
            raise ValueError(f"{task} annotation input mismatch at case {i}")
        cases.append((row, label, prompt))
    return cases


def blind(root, rows, task):
    for _, _, prompt in checked_cases(root, rows, task):
        print(prompt, end="")


def estimate(k, n):
    """Descriptive Wilson interval. No independent sampling claim across dates."""
    if not n:
        return None
    z = 1.96
    p = k / n
    center = (p + z * z / (2 * n)) / (1 + z * z / n)
    margin = z * sqrt((p * (1 - p) + z * z / (4 * n)) / n) / (1 + z * z / n)
    return [k, n, round(p, 4), round(center - margin, 4), round(center + margin, 4)]


def confusion(rows, positive):
    counts = Counter((positive(r), bool(r["truth"])) for r in rows)
    tp, fp, tn, fn = (counts[k] for k in ((True, True), (True, False), (False, False), (False, True)))
    return dict(tp=tp, fp=fp, tn=tn, fn=fn, precision=estimate(tp, tp + fp), recall=estimate(tp, tp + fn))


def topical(rows):
    def admitted(r):
        return r["prediction"] == "relevant"

    def floor(r):
        return r["prediction"] != "irrelevant"

    labels = sorted({t for r in rows for t in r["truth"]})
    per_topic = {}
    for category in labels:
        members = [r for r in rows if category in r["truth"]]
        per_topic[category] = dict(
            surfaced=estimate(sum(admitted(r) for r in members), len(members)),
            correct_label=estimate(sum(admitted(r) and category in r["tags"] for r in members), len(members)))
    return dict(admission=confusion(rows, admitted), attention_floor_if_all=confusion(rows, floor),
                per_day={day: confusion([r for r in rows if r["day"] == day], admitted)
                         for day in sorted({r["day"] for r in rows})},
                family_agreement=estimate(sum(r["gemini"] == r["deepseek"] for r in rows), len(rows)),
                per_topic=per_topic)


def paired(feed):
    # The sampled strata deliberately overrepresent conflict. Use the complete
    # deduplicated, public, contemporaneously judged population for agreement.
    pairs, gaps = Counter(), Counter()
    for row in feed:
        q = row["quality"]
        if (row["status"] in {"screened", "inconclusive"}
                and q["gate_version"] in {"dual-promotion-v4", "dual-promotion-v5"}
                and q["promotion"]["outcome"] == "success"):
            a, b = decisions(q)
            if a and b:
                pairs[a, b] += 1
                if (a, b) == ("pass", "uncertain"):
                    primary = q["promotion"]["primary"]["evaluation_independence"]
                    adjudicator = q["promotion"]["adjudicator"]["evaluation_independence"]
                    for field in ("concern", "signal_reuse", "independent_corroboration"):
                        gaps[f"{field} {primary[field]}/{adjudicator[field]}"] += 1
    return dict(disagreement_dimensions=gaps, counts={f"{a}/{b}": n for (a, b), n in pairs.items()},
                agreement=estimate(sum(n for (a, b), n in pairs.items() if a == b), pairs.total()),
                veto_given_pass=estimate(pairs["pass", "uncertain"],
                                         pairs["pass", "pass"] + pairs["pass", "uncertain"]))


def bulk(root, feed):
    path = root / "reports/paper_scout/operational-metrics-2026-12-18-local-20261218-bulk-1.json"
    run = json.loads(path.read_bytes())
    # No new discovery or tuning. Cross-check public assessment timestamps against the run.
    selected = [r for r in feed if run["started_at"] <= (r["quality"].get("assessed_at") or "")
                <= run["completed_at"] and decisions(r["quality"])[0]]
    decisions_count = len(selected)
    if decisions_count != run["adjudication"]["primary_assessments"]:
        raise ValueError("Public timestamps disagree with the run's count of valid primaries")
    return dict(primary=estimate(run["adjudication"]["primary_passes"], decisions_count),
                score90=sum(r["score"] >= 90 for r in selected),
                score95=sum(r["score"] >= 95 for r in selected),
                independence=Counter(r["quality"]["promotion"]["primary"]
                                     ["evaluation_independence"]["concern"] for r in selected))


def daily(root):
    results = {}
    for day in ["2026-12-16", "2026-12-17", "2026-12-18"]:
        counts = Counter()
        for path in sorted((root / "reports/paper_scout").glob(f"operational-metrics-{day}-*.json")):
            r = json.loads(path.read_bytes())
            a, j = r["assessment"], r["adjudication"]
            counts.update({k: a[k] for k in ("papers_attempted", "papers_successfully_assessed",
                                            "promoted", "skipped_before_model")})
            counts.update({k: j[k] for k in ("primary_assessments", "primary_passes",
                                            "required_adjudications", "adjudicator_vetoes",
                                            "adjudications_deferred")})
            counts["openrouter"] += r["budget"]["openrouter_spend_usd"]
            counts["seconds"] += (datetime.fromisoformat(r["completed_at"]) -
                                  datetime.fromisoformat(r["started_at"])).total_seconds()
        completed = counts["papers_successfully_assessed"]
        results[day] = dict(counts, primary=estimate(counts["primary_passes"], counts["primary_assessments"]),
                            veto=estimate(counts["adjudicator_vetoes"], counts["required_adjudications"]),
                            incomplete=estimate(counts["papers_attempted"] - completed, counts["papers_attempted"]),
                            per_completion=round(counts["openrouter"] / completed, 5),
                            per_promotion=round(counts["openrouter"] / counts["promoted"], 5),
                            seconds_per_completion=round(counts["seconds"] / completed, 1))
    return results


def percent_screen(assessment, text):
    """Literal search for triage only. A matching number does not establish support."""
    prose = " ".join(str(assessment.get(k) or "") for k in (
        "evaluation_assessment", "claim_evidence_alignment", "limitations",
        "quality_rationale", "blocking_reasons", "evaluation_independence"))
    claims = {Decimal(n) for n in re.findall(r"(?<![.0-9])([0-9]+(?:\.[0-9]+)?)\s*%", prose)}
    cited = " ".join(text[k] for k in assessment["evidence_ids"])
    numbers = {Decimal(n) for n in re.findall(r"\d+(?:\.\d+)?", cited)}
    return len(claims), len(claims - numbers)


def recorded(root, rows):
    refs, cited, seen = 0, 0, set()
    percentages = Counter()
    bands, topics, blocks_per_role = Counter(), Counter(), Counter()
    for row in rows:
        if not row["detail_json"]:
            aliases = {row["canonical_id"]}
        else:
            card = json.loads((root / row["detail_json"]).read_bytes())
            if row["canonical_id"] != card["canonical_id"]:
                raise ValueError("Unexpected paper ID")
            aliases = set(card["feed_identities"]) | {row["canonical_id"]}
            if card["arxiv_id"]:
                aliases.add("arxiv:" + card["arxiv_id"])
            if row["split"] == "audit":
                bands["under90" if row["score"] < 90 else "90-94" if row["score"] < 95 else "95+"] += 1
                topics.update(row["topics"])
                if row["stratum"] in {"promoted", "conflict"}:
                    quality = card["scholarly_quality"]
                    text = blocks(quality)
                    refs += 1
                    for role in ("primary", "adjudicator"):
                        keys = quality["promotion"][role]["evidence_ids"]
                        count, absent = percent_screen(quality["promotion"][role], text)
                        percentages[role + "_values"] += count
                        percentages[role + "_unmatched"] += absent
                        cited += len(keys)
                        blocks_per_role[role] += sum(key in text for key in keys)
        if aliases & seen:
            raise ValueError("Duplicate feed identity")
        seen.update(aliases)
    return dict(bands=bands, topics=topics, paired=refs, citations=cited, verified=blocks_per_role,
                percentages=percentages)


def annotations(root, rows):
    result = {}
    for task, column in (("scope", "tier"), ("evidence", "design")):
        cases = checked_cases(root, rows, task)
        result[task] = Counter(j[column] for _, j, _ in cases)
        result[task + "_by_group"] = Counter(f'{row["stratum"]}/{j[column]}'
                                            for row, j, _ in cases)
        if task == "evidence":
            result["threat"] = Counter(j["threat"] for _, j, _ in cases)
    return result


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Public source snapshot directory")
    parser.add_argument("--blind", choices=("scope", "evidence"), help="Print cases with paper IDs and decisions hidden")
    parser.add_argument("--manifest", type=Path, help="Optional path for regenerated sample")
    args = parser.parse_args()
    feed, topics, frame = data(args.root)
    rows = sample(frame)
    with (HERE / "sample.csv").open() as source:
        if list(csv.DictReader(source)) != [{k: row[k] for k in COLUMNS} for row in rows]:
            raise ValueError("Sample differs from frozen manifest")
    if args.manifest:
        write_manifest(args.manifest, rows)
    if args.blind:
        blind(args.root, rows, args.blind)
        return
    results = dict(frame=Counter(r["stratum"] for r in frame), split=Counter(r["split"] for r in rows),
                   scope=topical(topics), paired=paired(feed), operations=daily(args.root), bulk=bulk(args.root, feed),
                   sample=recorded(args.root, rows), labels=annotations(args.root, rows))
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
