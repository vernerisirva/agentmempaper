"""Read-only development diagnostics. Never emit a repaired review or mutate a receipt."""
from copy import deepcopy
from datetime import date
import json
import re

from paper_scout import preliminary, provider_budget
from .sources import verified
from . import evidence_candidate as simple, evidence_first as first


def citation_replay(source, response, model):
    """Test exactly one formatting hypothesis, retaining the original failure.

    The provider may have copied the manuscript's visible brackets. Inspect only
    the block property, require an exact local identity and run the original parser.
    Never accept prefix removal, nearest-neighbour matching or partial repairs.
    """
    ctx = verified(source)
    raw = deepcopy(response)
    if not isinstance(raw, dict) or raw.get("model") != model or raw.get("error"):
        raise ValueError("unbound original")
    choices = raw.get("choices")
    if (not isinstance(choices, list) or len(choices) != 1 or not isinstance(choices[0], dict)
            or not isinstance(choices[0].get("message"), dict)):
        raise ValueError("malformed original")
    msg = choices[0]["message"]
    obj = first._strict(msg.get("content"), preliminary.schema())
    local = {b.evidence_id: i for i, b in enumerate(ctx.blocks, 1) if b.eligible and b.pages}
    brackets, refs, numeric, absent = 0, [], 0, 0
    for field in preliminary.FIELDS:
        item = obj[field]
        match = re.fullmatch(r"\[(E[a-f0-9]{16}-B[0-9]{4})\]", item["block"])
        if match:
            brackets += 1
            item["block"] = match[1]
        if item["block"] not in local:
            raise ValueError("no exact eligible local ID")
        ref = local[item["block"]]
        refs.append(ref)
        numbers = first.figures(item["text"])
        numeric += bool(numbers)
        absent += int(not numbers <= first.figures(ctx.blocks[ref-1].text))
    msg["content"] = json.dumps(obj)
    preliminary.parse(source, raw, expected_model=model)
    return dict(bracket_pairs=brackets, local_refs=refs, numeric_fields=numeric,
                fields_missing_numeric_tokens=absent, publishable=False)


def bound_pair(source, provider, model, day: date):
    """Two alternative one-call bounds, excluding any verification. This function cannot reserve, settle or send."""
    def liability(candidate):
        _, body, _ = candidate.request(source)
        payload = dict(body, model=model, reasoning_effort="low")
        if provider == "openai":
            payload.update(store=False, max_completion_tokens=payload.pop("max_tokens"))
        else:
            payload.update(temperature=0)
        return provider_budget.bound(provider, payload, day)[0]
    return dict(simple=liability(simple), extract=liability(first))


def agreement(pairs):
    """Unweighted Cohen's kappa for two paired readers. Undefined if marginals are constant and identical."""
    from collections import Counter
    if not pairs or any(not isinstance(p, (tuple, list)) or len(p) != 2 or any(
            not (type(x) is bool or (isinstance(x, str) and x.strip())) for x in p) for p in pairs):
        raise ValueError("paired labels required")
    n = len(pairs)
    a, b = (Counter(column) for column in zip(*pairs, strict=True))
    observed = sum(x == y for x, y in pairs)
    expected = sum(a[x]*b[x] for x in a)
    return dict(n=n, same=observed, agreement=observed/n,
                kappa=None if n*n == expected else (n*observed-expected)/(n*n-expected))
