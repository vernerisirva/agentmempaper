"""Metadata-only subject tiers and ordering for preliminary research reviews."""

from collections import deque
from datetime import date
import re


_AGENT = r"(?:agents?|llms?|(?:large )?language models?|ai systems?)"
_SELF = r"self (?:evolv\w+|evolution|improv\w+|modif\w+|refinement)"
_CORE = {
    "Self-evolving agents": rf"{_SELF} (?:ai |llm |autonomous )?{_AGENT}|"
                            rf"{_AGENT} (?:that |with |for )?{_SELF}|"
                            rf"{_SELF} (?:of|in|for) {_AGENT}|recursive self improvement",
    "Agentic memory": rf"(?:agents?|agent s|agentic|llm|language model) memor(?:y|ies)|"
                      rf"memor(?:y|ies) (?:for|in|of) (?:llm |language |ai )?{_AGENT}|"
                      rf"{_AGENT} with (?:persistent |long term |episodic )?memory|"
                      rf"memory augmented {_AGENT}",
    "Learning from experience": r"learn(?:s|ing)? from (?:its |their |own |past |prior )*experiences?|"
                                r"(?:experience|trajectory) (?:reuse|distillation)|"
                                r"reus(?:e|ing) (?:past |prior )?(?:experiences?|trajectories)",
    "Knowledge supersession": r"knowledge supersession|(?:stale|superseded|outdated|obsolete) "
                              r"(?:knowledge|facts?|memories|beliefs?)|"
                              r"(?:superseding|retracting|replacing) (?:facts?|memories|knowledge)",
    "Long-term agent adaptation": rf"(?:long term|lifelong|continual) (?:agent|llm) adaptation|"
                                  rf"(?:long term|lifelong|continual) adaptation (?:of|in|for) {_AGENT}|"
                                  rf"(?:adaptive|adapting) {_AGENT} (?:over time|across tasks)",
}
_RELATED = {
    "Reinforcement learning": r"reinforcement learning|rlhf|rlvr|grpo",
    "Continual learning": r"(?:continual|lifelong) (?:learning|pretraining)|catastrophic forgetting",
    "Deep research agents": r"deep research|research agents?|ai scientists?|automated scientific discovery",
    "Agent evaluation": r"(?:agent|agentic) (?:evaluation|benchmark|reliability)s?|"
                        r"(?:evaluating|benchmarking|evaluation of|benchmark for) (?:llm |ai |language )?agents?",
}
_PATTERNS = {name: re.compile(r"\b(?:" + pattern + r")\b") for name, pattern in (_CORE | _RELATED).items()}
_ACTOR = re.compile(rf"\b{_AGENT}\b")
_MEMORY = re.compile(r"\b(?:(?:long term|episodic|procedural|retrieval augmented|persistent) memory|"
                     r"memory (?:consolidation|revision|intervention))\b")
_HARDWARE = re.compile(r"\b(?:gpu memory|memory (?:footprint|bandwidth|usage|consumption|allocation|"
                       r"overhead|efficiency|requirements)|kv cache)\b")
_CONTRIBUTION = re.compile(r"\b(?:we|this (?:paper|work|study)) (?:present|introduce|study|investigate|"
                           r"propose|develop|evaluate|analyze|analyse|explore|examine|benchmark|design)s?\b")
_INCIDENTAL = re.compile(r"\b(?:prior work|related work|previous work|baseline|unlike|such as|"
                         r"including|for example|inspired by|future work|instead of|rather than)\b")
_EXAMPLE = re.compile(r"\bas (?:an? )?(?:example|baseline|use case|point of comparison)\b")


def _normalize(text):
    return re.sub(r"[\W_]+", " ", text.casefold()).strip()


def classify(title, abstract, topics):
    """Keep reading recommendations intact. Require direct evidence for the core.

    Feed tags can be defaults. A core topic must occur in the title or near a
    stated contribution in the abstract. General memory terms also need an AI
    actor. Report all supported directions at the highest qualifying level.
    """
    headline = _normalize((title or "")[:600])
    summary = (abstract or "")[:3500]
    tags = set(topics or ())
    if "Deep research" in tags:
        tags.add("Deep research agents")
    # A title can name a memory mechanism and leave its intended user to
    # the abstract. Require both the feed topic and an explicit actor here.
    memory_context = "Agentic memory" in tags and _ACTOR.search(_normalize(summary))
    evidence = {}
    texts = [("Title", headline)]
    for sentence in re.split(r"[.!?;\n]", summary):
        body = _normalize(sentence)
        claim = _CONTRIBUTION.search(body)
        if claim and not _EXAMPLE.search(body) and not _INCIDENTAL.search(body[:claim.start()]):
            texts.append(("Abstract contribution", body[claim.end():claim.end()+180]))
    for source, text in texts:
        text = _INCIDENTAL.split(text, maxsplit=1)[0]
        for name, pattern in _PATTERNS.items():
            if name in evidence:
                continue
            match = pattern.search(text)
            if name == "Agentic memory":
                if _HARDWARE.search(text):
                    continue
                if not match and _MEMORY.search(text):
                    match = _ACTOR.search(text) or _ACTOR.search(headline) or (source == "Title" and memory_context)
            if match:
                evidence[name] = source

    for tier, names in ((1, _CORE), (2, _RELATED)):
        reasons = []
        for name in names:
            if name in evidence:
                reasons.append(f"{evidence[name]} · {name}")
            elif tier == 2 and name in tags:
                reasons.append(f"Feed topic · {name}")
        if reasons:
            return dict(tier=tier, tier_reasons=reasons)
    return dict(tier=3, tier_reasons=["Broader research or insufficient evidence for a narrower subject."])


def _day(text):
    if isinstance(text, str) and len(text) == 10:
        try:
            return date.fromisoformat(text)
        except ValueError:
            pass
    return None


def is_fresh(paper, today):
    """Only original publications from the last seven UTC dates are fresh."""
    published = _day(paper.get("published"))
    return published is not None and 0 <= (today - published).days < 7


def ordered(papers, today, limit):
    """Order eligible, alias-deduplicated papers without changing any input.

    In ten slots, six prefer fresh Tier 1, three follow the earliest discovery
    deadline among fresh papers, and one serves the historical queue by age.
    Rotate the starting slot by UTC day so even a one-slot daily run eventually
    serves old discoveries. Unused capacity flows to fresh work first.

    Tier 1 and 2 have two- and three-day targets. A seven-day ordering horizon
    ages Tier 3 into contention. Emerging or essential work moves one day
    earlier in deadline order. Missing discovery dates receive no age credit.
    """
    rows = list(papers)
    if (type(limit) is not int or limit < 0
            or any(not isinstance(p.get("detail"), str) or not p["detail"]
                   or type(p.get("tier")) is not int or p["tier"] not in (1, 2, 3)
                   or type(p.get("priority")) is not int or not 0 <= p["priority"] < 5
                   for p in rows)
            or len({p["detail"] for p in rows}) != len(rows)):
        raise ValueError("expected distinct papers, valid tiers, reading priorities and a nonnegative limit")

    def seen(p):
        return min(_day(p.get("seen")) or today, today).toordinal()

    def deadline(p):
        early = p.get("emerging") is True or p["priority"] == 0
        due = seen(p) + {1: 2, 2: 3, 3: 7}[p["tier"]] - early
        return due, not early, p["tier"], p["priority"], p["detail"]

    fresh, history = [], []
    for paper in rows:
        (fresh if is_fresh(paper, today) else history).append(paper)
    fresh.sort(key=deadline)
    core = deque(p for p in fresh if p["tier"] == 1)
    shared = deque(fresh)
    oldest = deque(sorted(history, key=lambda p: (seen(p), deadline(p))))
    cycle = (core, shared, core, core, shared, core, core, oldest, shared, core)
    selected, result = set(), []
    for slot in range(min(limit, len(rows))):
        preferred = cycle[(today.toordinal() + slot) % len(cycle)]
        for lane in (preferred, shared, oldest):
            while lane and lane[0]["detail"] in selected:
                lane.popleft()
            if lane:
                row = lane.popleft()
                selected.add(row["detail"])
                result.append(row)
                break
    return result
