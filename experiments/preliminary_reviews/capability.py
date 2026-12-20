"""Offline matched development diagnostic. No production model or ledger changes."""
from datetime import date
from hashlib import sha256
import json
import re

from paper_scout import preliminary, provider_budget
from .sources import verified

CARBON = "gemini-4-carbon"
ASTRA = "gpt-6.3-astra"
FLASH = preliminary.PRIMARY_MODEL
MINI = provider_budget.MINI
MODELS = (FLASH, CARBON, MINI, ASTRA)


def payload(source, model):
    """Use exactly the pilot's two messages, strict schema and low reasoning."""
    if model not in MODELS:
        raise ValueError("unrecognized development model")
    ctx = verified(source)
    if ctx.canonical_id in preliminary.protected():
        raise ValueError("excluded identity")
    _, body, _ = preliminary.note_request(ctx, source["revision"])
    if model in (FLASH, CARBON):
        return dict(body, model=model)
    return dict(model=model, messages=body["messages"], response_format=body["response_format"],
                max_completion_tokens=body["max_tokens"], store=False, reasoning_effort="low")


def rates(model, day):
    """Standard short-context upper prices in nanodollars/token, no cache credits."""
    if type(day) is not date or not date(2026, 12, 20) <= day <= date(2027, 1, 31):
        raise ValueError("pricing needs review")
    if model == CARBON:
        # Cover the January 12 cache write change a day early.
        return (4000 if day < date(2027, 1, 11) else 5000), 20000
    if model == ASTRA:
        # Default 30 minute writes cost 1.25 times $8/M, inclusive.
        return 10000, 40000
    if model in (FLASH, MINI):
        return provider_budget.prices("google" if model == FLASH else "openai", model, day)
    raise ValueError("unknown price")


def scenario(source, model, day):
    """Projection only. No externally supplied API parameters, dispatch or approval."""
    body = payload(source, model)
    wire = json.dumps(body, sort_keys=True, allow_nan=False).encode("ascii")
    inputs = len(wire) + 4096
    outputs = body.get("max_tokens", body.get("max_completion_tokens"))
    if (len(wire) > preliminary.MAX_INPUT_BYTES or inputs > 200000
            or type(outputs) is not int or not 1 <= outputs <= 4096):
        raise ValueError("outside short-context comparison")
    p, c = rates(model, day)
    return dict(model=model, wire=sha256(wire).hexdigest(), upper_inputs=inputs,
                output_limit=outputs, maximum=p * inputs + c * outputs)


def signals(source):
    """Pre-inference cues only. Numeric density is a proxy, not a severity label."""
    ctx = verified(source)
    text = "\n".join(b.text for b in ctx.blocks if b.eligible)
    tables = set(re.findall(r"\btable\s+([a-z]?\.?\d+|[ivxlcdm]+)\b", text.casefold()))
    numbers = re.findall(r"(?<!\w)\d+\.\d+%?", text)
    pages = source["coverage"]["source_pages"]
    density = 1000 * len(numbers) / max(1, len(text.split()))
    return dict(pages=pages, table_refs=len(tables), decimals_per_1k=density,
                flag=sum((pages >= 20, len(tables) >= 5, density >= 20)) >= 2)


def tradeoff(flags, errors):
    """Return all four counts. Unknown or absent outcomes cannot become negatives."""
    if not flags or flags.keys() != errors.keys() or any(
            type(x) is not bool for d in (flags, errors) for x in d.values()):
        raise ValueError("paired, complete boolean observations required")
    return {key: sum(flags[k] == f and errors[k] == e for k in flags)
            for key, f, e in (("hit", True, True), ("miss", False, True),
                              ("extra", True, False), ("clear", False, False))}
