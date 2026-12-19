"""Metadata-only reading suggestions. No influence on discovery or scientific decisions."""
from __future__ import annotations

from random import Random
import re


PRIORITIES = ["Essential reading", "High priority", "Worth exploring",
              "Background reading", "Peripheral relevance"]
_READING = [
    "Read closely. Look for an experiment to reproduce across these research directions.",
    "Read the methods and inspect the central comparison.",
    "Skim the approach for a reusable idea before deciding on a full read.",
    "Keep for context when tracing related work.",
    "Defer unless a particular application makes this useful.",
]

# Questions are prompts for the reader, independent of any findings in the paper.
_QUESTIONS = {
    "Self-evolving agents": "Do self-improvements transfer to unseen tasks at a fixed compute budget?",
    "Agentic memory": "Does memory improve on an equally long context without retrieval?",
    "Learning from experience": "Can another agent reuse the experience on a different task?",
    "Continual learning": "How much of the first task survives after learning the last one?",
    "Reinforcement learning": "Does the reward gain transfer to an independent measure of task success?",
    "Deep research agents": "Do the cited sources support each step in the synthesis?",
    "Agent evaluation": "Does changing the evaluator reverse the ranking of agents?",
    "Knowledge supersession": "After a correction, when does the agent still retrieve the obsolete fact?",
    "Long-term agent adaptation": "Does adaptation persist after a context reset or a change of environment?",
    "LLM reasoning and training": "What changes if inference compute is held fixed across models?",
    "Foundational AI advances": "Which assumptions would need to hold in a memory-augmented agent?",
    "Agentic AI": "Which part of the agent could be isolated in a controlled comparison?",
}
DIRECTIONS = list(_QUESTIONS)
_TAGS = {
    "Self-improving AI": "Self-evolving agents",
    "Deep research": "Deep research agents",
    "Foundational advances": "Foundational AI advances",
    "LLM training and reasoning": "LLM reasoning and training",
}
_PATTERNS = {
    "Self-evolving agents": r"self (?:evolv\w+|evolution|improv\w+|modifying|refinement)",
    "Agentic memory": r"agent(?:ic|s)? memory|agents? with (?:persistent )?memory|"
                      r"memory (?:for |in )?(?:llm |language )?agents?|"
                      r"(?:episodic|procedural|long term) memory|memory augmented agents?",
    "Learning from experience": r"learn(?:s|ing)? from (?:past |prior )?experiences?|"
                                r"experience (?:reuse|replay)|trajectory reuse",
    "Continual learning": r"(?:continual|lifelong) (?:pretraining|learning)|catastrophic forgetting",
    "Reinforcement learning": r"reinforcement learning|rlhf|rlvr|grpo",
    "Deep research agents": r"deep research|research agents?|ai scientists?|automated scientific discovery",
    "Agent evaluation": r"agent(?:ic|s)? (?:evaluation|benchmark|reliability)s?|"
                        r"(?:evaluating|benchmarking|evaluation of|benchmark for) (?:llm |ai |language )?agents?",
    "Knowledge supersession": r"knowledge (?:supersession|updates?|updating|revision)|"
                              r"(?:outdated|obsolete|stale|superseded) (?:knowledge|facts?|memories)",
    "Long-term agent adaptation": r"(?:long term|lifelong|continual) (?:agent )?adaptation|"
                                  r"(?:long term|lifelong) (?:llm )?agents?",
    "LLM reasoning and training": r"(?:llm|language model) (?:reasoning|training|post training)|"
                                  r"(?:training|reasoning in) (?:large language models|llms)|chain of thought",
    "Foundational AI advances": r"(?:neural|language model) scaling laws?|mechanistic interpretability|"
                                r"foundation model architectures?",
}
_MATCH = {topic: re.compile(r"\b(?:" + pattern + r")\b") for topic, pattern in _PATTERNS.items()}
_METHOD = re.compile(r"\b(?:ablations?|benchmarks?|matched baselines?|replication|failure analysis|"
                     r"controlled (?:experiment|comparison)s?|negative results?|open source|datasets?)\b")
_PROPOSAL = re.compile(r"\b(?:we (?:introduce|propose|release)|(?:new|novel) (?:method|approach|framework))\b")


def recommend(title, abstract, topics):
    """Map the feed's tags and literal text signals to qualitative reading bands."""
    headline = re.sub(r"[\W_]+", " ", (title or "")[:600].casefold())
    summary = re.sub(r"[\W_]+", " ", (abstract or "")[:3500].casefold())
    tags = {_TAGS.get(t, t) for t in topics or ()}.intersection(DIRECTIONS)
    direct = [t for t, pattern in _MATCH.items() if pattern.search(headline)]
    mentions = [t for t, pattern in _MATCH.items() if pattern.search(summary)]
    specific = [t for t in DIRECTIONS if t in tags and t != "Agentic AI"]
    matched = list(dict.fromkeys(direct + specific + mentions))
    if "Agentic AI" in tags:
        matched.append("Agentic AI")
    # A generic agent tag or a second abstract keyword alone cannot make a priority intersection.
    focused = set(direct + specific)
    text = headline + "\n" + summary
    method = _METHOD.search(text)
    proposal = _PROPOSAL.search(text)
    if direct and len(focused) >= 2 and method:
        priority = 0
    elif direct or (focused.intersection(mentions) and (method or proposal)):
        priority = 1
    elif focused or (matched and (method or proposal)):
        priority = 2
    elif matched:
        priority = 3
    else:
        priority = 4

    reasons = []
    if direct:
        reasons.append("Title match · " + direct[0])
    elif matched:
        reasons.append(("Feed topic · " if matched[0] in tags else "Abstract match · ") + matched[0])
    else:
        reasons.append("No direct match in the available metadata.")
    if len(focused) >= 2:
        reasons.append("Related direction · " + matched[1])
    if method and matched:
        reasons.append("Method or resource mentioned · " + method[0])
    if proposal and matched:
        reasons.append("Possible new contribution. Check prior work.")
    return dict(topics=matched, priority=priority, reasons=reasons,
                opportunity=(_QUESTIONS[matched[0]] if matched else
                             "Could the approach transfer to an agent or memory task?"),
                relevance=("Possible research fit · " + ", ".join(matched[:3]) if matched else
                           "Research fit remains unclear from the available metadata."),
                reading=_READING[priority])


def simulate_verification(papers, limit, *, seed):
    """Offline allocation experiment on already eligible, alias-deduplicated feed rows.

    Returns (detail, reason) pairs. The caller supplies optional Boolean nominations
    and concerns. Audit draws precede ranking within each lane, so comparisons across
    lanes must weight by eligible lane sizes. This function never dispatches work.
    """
    rows = sorted(papers, key=lambda p: p["detail"])
    if (type(limit) is not int or limit < 0 or len({p["detail"] for p in rows}) != len(rows)
            or any(p["queue"] not in {"backlog", "recent", "trending"} for p in rows)):
        raise ValueError("expected a nonnegative limit and distinct eligible papers with queue lanes")
    history = [p for p in rows if p["queue"] == "backlog"]
    recent = [p for p in rows if p["queue"] != "backlog"]
    total = min(limit, len(rows))
    historical = min(len(history), max((total + 2) // 4, total - len(recent)))
    rng = Random(seed)
    result = []
    flags = ("nominated", "contradiction", "surprising", "breakthrough")

    def rank(p):
        return next((i for i, flag in enumerate(flags) if p.get(flag) is True), len(flags))

    for lane, count in ((history, historical), (recent, total - historical)):
        if not count:
            continue
        audits = rng.sample(lane, count // 10)
        result.extend((p["detail"], "audit") for p in audits)
        sampled = {p["detail"] for p in audits}
        rest = [p for p in lane if p["detail"] not in sampled]
        if lane is history:
            oldest = min(rest, key=lambda p: p.get("seen") or "9999")
            result.append((oldest["detail"], "oldest"))
            rest.remove(oldest)
            count -= 1
        rest.sort(key=lambda p: (rank(p), p["priority"], p.get("seen") or "9999"))
        for p in rest[:count-len(audits)]:
            result.append((p["detail"], (flags + ("priority",))[rank(p)]))
    return result
