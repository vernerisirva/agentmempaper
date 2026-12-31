"""Disabled offline comparison of two encodings for regular card checks.

No caller in the published path, transport, scoring, repair or approval.
A complete offline decode still needs every ordinary factual safeguard.
"""
import json
import unicodedata

from paper_scout import authors, interest

ENABLED = False
KEYS = dict(n="n", r="risk", e="evidence", v="verdict", p="problem")


def candidate(paper, card, *, span=None, enabled=ENABLED):
    """Build an isolated proposal retaining all questions, including QUOTED."""
    if enabled is not True:
        return None
    if (type(span) is not tuple or len(span) != 3 or any(type(n) is not int for n in span)
            or authors.quote(authors.sentences(paper["abstract"]), *span) != interest.passage(card)
            or interest.withdrawal(card)):
        raise ValueError("unverified or withdrawn card")
    original, parts = interest.check_request(paper, card)
    if not parts or parts[-1] != "quoted":
        raise ValueError("missing context check")
    body = json.loads(json.dumps(original))
    fmt = body["response_format"]["json_schema"]
    items = fmt["schema"]["properties"]["papers"]
    props = items["items"]["properties"]
    if set(props) != set(KEYS.values()):
        raise ValueError("checker changed")
    items["items"] = interest._object({k: props[name] for k, name in KEYS.items()})
    items["minItems"] = items["maxItems"] = len(parts)
    body["messages"][0]["content"] += (
        "\nUse the same fields under these short keys. Return exactly one entry per statement "
        "in order. n stays n, r means risk, e means evidence, v means verdict and p means problem.")
    return body, parts


def _unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def decode(answer, question, paper, card, *, span=None, finish, enabled=ENABLED):
    """Return original-format verdicts only. Invalid output cannot supply approvals."""
    if enabled is not True:
        return None
    expected = candidate(paper, card, span=span, enabled=True)
    if (question != expected or json.dumps(question, sort_keys=True, allow_nan=False)
            != json.dumps(expected, sort_keys=True, allow_nan=False)):
        raise ValueError("changed question")
    _, parts = expected
    abstract = interest.one_line(paper["abstract"])[:interest.ABSTRACT]
    if (finish != "stop" or not parts or parts[-1] != "quoted" or parts.count("quoted") != 1
            or type(answer) is not str or len(answer) > 65536):
        raise ValueError("incomplete")
    data = json.loads(answer, object_pairs_hook=_unique)
    if (type(data) is not dict or set(data) != {"papers"} or type(data["papers"]) is not list
            or len(data["papers"]) != len(parts)):
        raise ValueError("incomplete")
    full = []
    for i, row in enumerate(data["papers"], 1):
        if (type(row) is not dict or set(row) != set(KEYS) or type(row["n"]) is not int or row["n"] != i
                or any(type(row[k]) is not str for k in ("r", "e", "v", "p"))
                or any(unicodedata.category(c).startswith("C") for k in ("r", "e", "v", "p") for c in row[k])
                or not any(c.isalnum() for c in row["r"])
                or (row["e"] != "nothing" and (row["e"] not in abstract or not interest.quoted(row["e"], abstract)))
                or any(len(row[k].split()) > n for k, n in (("r", 20), ("e", 40), ("p", 25)))
                or (row["p"] != "" if row["v"] == "supported" else not any(c.isalnum() for c in row["p"]))):
            raise ValueError("invalid verdict")
        full.append({name: row[k] for k, name in KEYS.items()})
    raw = json.dumps(dict(papers=full))
    if len(interest.parse_list("check", raw, len(parts))) != len(parts):
        raise ValueError("invalid check")
    return raw
