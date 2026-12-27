"""Turns the declared answers into a decision. No prose is read, and nothing here runs in production.

A gain that is smaller than the spread between seeds is not by itself a problem. What matters is
the uncertainty of the difference, which shrinks with the number of repeats. So the order is: the
paper's own interval or test of the difference, then a standard error computed from the printed
spreads and repeats, and otherwise no verdict. A printed number that cannot be read cleanly gives no
verdict either. Three outcomes are kept apart: evidence against a claim, evidence that is too weak for
it, and evidence that the paper simply does not give.
"""
import math
import re

from experiments.gate_trial.form import LIMITATIONS, SERIOUS

# Two-sided 95 percent points of Student's t by degrees of freedom.
_T = (12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228, 2.201, 2.179, 2.160, 2.145, 2.131,
      2.120, 2.110, 2.101, 2.093, 2.086, 2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042)
# Expected range of m normal values, in standard deviations.
_RANGE = {2: 1.128, 3: 1.693, 4: 2.059, 5: 2.326, 6: 2.534, 7: 2.704, 8: 2.847, 9: 2.970, 10: 3.078}
#: Below this many standard errors a computed difference looks like noise and can hold a paper. Between this
#: and the 95 percent point it is only shown, because the calculation is ours, not the paper's. If there is no
#: effect, 68 percent of results fall below it. If the effect is one that the study could find with 80 percent
#: power (2.8 standard errors), under 4 percent do.
NOISE = 1.0


def t95(df):
    return _T[max(1, int(df)) - 1] if df < 31 else 1.96 + 2.5 / df


_NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?"
_WORDS = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10)


def _plain(text):
    """ASCII signs and powers of ten. A dash before a digit is a minus only where a number starts."""
    text = str(text).strip().lower().replace("\u2212", "-").replace("+/-", "\u00b1").replace("\\pm", "\u00b1")
    text = re.sub(r"\s*(?:\u00d7|x|\*|\u00b7)\s*10\s*\^?\s*\{?\s*([-\u2013+]?)\s*(\d+)\}?",
                  lambda m: "e" + m[1].replace("\u2013", "-") + m[2], text)
    return re.sub(r"^([\s\[(]*)[\u2013\u2014](?=\.?\d)", r"\1-", text)


def _thousands(text):
    return re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", text)


def number(text):
    found = re.search(_NUM, _thousands(_plain(text)))
    return float(found[0]) if found else None


def ends(text):
    """Both ends of a printed interval or range, lower end first, or None. Words and signs around it are ignored."""
    plain = re.sub(r"\(?\d+\s*%\s*(?:ci|confidence interval)\)?|\bci\b|[\u2020\u2021*:=]", " ", _plain(text))
    for t in (plain, _thousands(plain)):
        found = re.fullmatch(rf"[\s\[(]*({_NUM})\s*[%kmb]?\s*(?:,|;|to|and|\.\.+|\u2013|\u2014|-)\s*([\u2013]?{_NUM})\s*[%kmb]?[\s\])]*", t)
        if found:
            pair = float(found[1]), float(found[2].replace("\u2013", "-"))
            return min(pair), max(pair)
    return None


def _scale(text):
    """The part of a unit that changes the size of a number: percent, thousand, million, billion."""
    found = re.search(rf"{_NUM}\s*(%|k|m|b)(?![a-z])", _thousands(_plain(text)))
    return found[1] if found else ""


def _same_scale(value, spread):
    one, two = _scale(value), _scale(spread)
    # 62.0 and a spread of 1.0% are both percentages, but 0.62 and 1.0% are not on one scale.
    return one == two or {one, two} == {"", "%"} and abs(number(value) or 0) > 1


def _count(text):
    plain = _plain(text)
    value = _WORDS.get(plain.split(" ")[0]) if plain else None
    value = value or number(plain)
    return int(value) if value is not None and value >= 1 else None


def _p_value(text):
    """True for a significant printed p value, False for one that is not, None if there is none or it is unclear."""
    plain = _plain(text)
    values = re.findall(_NUM, plain)
    if len(values) != 1 or not 0 <= float(values[0]) <= 1:
        return None
    value = float(values[0])
    if ">" in plain or "\u2265" in plain:
        return False if value >= 0.05 else None
    return value <= 0.05 if "<" in plain or "\u2264" in plain else value < 0.05


def _deviation(text, kind, repeats):
    """The standard deviation of one side over its repeats, from whatever the paper prints."""
    if not repeats or repeats < 2 or kind == "none":
        return None
    pair, plain = ends(text), _plain(text)
    if kind == "range":
        return (pair[1] - pair[0]) / _RANGE[repeats] if pair and repeats in _RANGE else None
    if pair:
        value = (pair[1] - pair[0]) / 2 if kind == "ci95" else None
    else:
        behind = plain.rpartition("\u00b1")[2]   # The part behind a plus-minus sign, if there is one.
        value = number(behind) if len(re.findall(_NUM, _thousands(behind))) == 1 else None
    if value is None or value < 0:
        return None
    return value * {"sd": 1, "unnamed": 1, "se": math.sqrt(repeats), "ci95": math.sqrt(repeats) / t95(repeats - 1)}[kind]


def _sides(e):
    """((value, repeats, deviation, repeats behind the deviation) of each side) or None if a value is unreadable."""
    based, sides = _count(e["spread_runs"]), []
    for k in "ab":
        value, runs, spread = number(e["value_" + k]), _count(e["runs_" + k]), e["spread_" + k]
        if value is None:
            return None
        behind = runs if runs and runs >= 2 else based
        deviation = _deviation(spread, e["spread_kind"], behind) if _same_scale(e["value_" + k], spread) else None
        sides.append((value, runs or based, deviation, behind))
    if _scale(e["value_a"]) != _scale(e["value_b"]):
        return None
    # A spread larger than both values is almost surely printed on another scale.
    largest = max(abs(v[0]) for v in sides)
    return [v if v[2] is None or v[2] <= largest else (*v[:2], None, v[3]) for v in sides]


def standard_error(e):
    """(difference, its standard error, degrees of freedom) from printed values, or None.

    If only one side has a printed spread, it stands for both sides, and is still only one estimate.
    """
    sides = _sides(e)
    if sides is None or None in (sides[0][1], sides[1][1]) or not (known := [v for v in sides if v[2] is not None]):
        return None
    runs = [v[1] for v in sides]
    difference = sides[0][0] - sides[1][0]
    if len(known) == 1:
        _, _, deviation, behind = known[0]
        return difference, deviation * math.sqrt(1 / runs[0] + 1 / runs[1]), behind - 1
    parts = [v[2] ** 2 / n for v, n in zip(sides, runs)]
    if not sum(parts):
        return difference, 0.0, 30
    return (difference, math.sqrt(sum(parts)),
            sum(parts) ** 2 / sum(p * p / (v[3] - 1) for p, v in zip(parts, sides)))


def _seed_spread(e):
    """The simple rule that this trial tests against: a gain below the spread between seeds is noise."""
    sides = _sides(e)
    spreads = [v[2] for v in sides or () if v[2] is not None]
    if not spreads:
        return "not_reported", "none"
    return ("unresolved" if abs(sides[0][0] - sides[1][0]) < max(spreads) else "established"), "seed_spread"


def effect_status(e, rule="main"):
    """(status, basis) of one stated result. Rules: main, strict (every gain that our calculation cannot
    separate from zero counts against the paper) and seed_spread (gain against the seed deviation).

    established   the paper's own test, or our calculation, separates the sides
    weak          our calculation gives between one standard error and the 95 percent point
    unresolved    the paper's own test does not separate them, or the difference is below one standard error
    contradicted  the reviewer says that the paper's own numbers point the other way
    not_resolvable  something is printed, but it is unclear or not what a paired comparison needs
    not_reported  no uncertainty is printed
    absence_claim the paper claims that there is no difference, which a missing test cannot refute
    """
    if e["own_numbers"] == "oppose":
        return "contradicted", "own_numbers"
    interval = ends(e["diff_low"]) or ends(e["diff_high"])   # Some answers repeat the whole interval.
    low, high = interval or (number(e["diff_low"]), number(e["diff_high"]))
    tested = _p_value(e["p_value"])
    if rule == "seed_spread":
        return ("absence_claim", "none") if e["says"] == "no_difference" else _seed_spread(e)
    basis = None
    if low is not None and high is not None and low != high:
        basis, tested = "interval", min(low, high) > 0 or max(low, high) < 0
    elif tested is not None:
        basis = "p_value"
    if e["says"] == "no_difference":
        return "absence_claim", basis or "none"
    if basis:
        return ("established" if tested else "unresolved"), basis
    wins, trials = _count(e["wins"]), _count(e["trials"])
    always = bool(wins and wins == trials)
    if always and trials >= 6:   # All six or more repeats agree: a two-sided sign test gives p < 0.05.
        return "established", "sign_test"
    computed = standard_error(e)
    if computed is None:
        printed = any(e[k].strip() for k in ("spread_a", "spread_b", "diff_low", "diff_high", "p_value"))
        return "not_resolvable" if printed else "not_reported", "none"
    difference, error, df = computed
    size = abs(difference)
    if size > t95(df) * error:
        return "established", "computed"
    # An unpaired error overstates the uncertainty of a paired comparison, so it cannot count against one.
    if e["paired"] == "yes" or always:
        return "not_resolvable", "paired"
    return ("unresolved" if rule == "strict" or size < NOISE * error else "weak"), "computed"


def findings(answer, rule="main", *, every_effect=False):
    """What one reviewer's answers say against the paper: {name: nature}.

    nature is contradiction (the paper's own evidence speaks against it, or it hides something),
    unsupported (a main claim lacks its support) or insufficient (the evidence is too weak to tell). Only the most important stated result can hold a
    paper for weak statistics. A weak secondary result is a limitation, unless every_effect is set.
    """
    found = {}
    for i, e in enumerate(answer["effects"]):
        status, _ = effect_status(e, rule)
        if status == "contradicted":
            found["effect_contradicted"] = "contradiction"
        elif status == "unresolved" and e["stated_as"] == "fact" and (every_effect or i == 0):
            found["effect_unresolved"] = "insufficient"
    support = answer["support"]["answer"]
    if support == "fails_in_part":
        found["check_failed"] = "contradiction"
    if answer["scorer"]["answer"] == "model" and support in ("other_claim", "planned_only", "none"):
        found["judge_unchecked"] = "insufficient"
    if answer["consistency"]["answer"] == "contradicted":
        found["text_contradicted"] = "contradiction"
    if answer["selection"]["answer"] == "denied_or_hidden":
        found["hidden_selection"] = "contradiction"
    reuse = answer["reuse"]
    if reuse["signal_reuse"] in ("materially_reused", "uncertain") and reuse["direction"] == "contradicts":
        found["reuse"] = "contradiction"
    elif reuse["signal_reuse"] == "materially_reused" and reuse["corroboration"] != "present":
        found["reuse"] = "insufficient"
    for r in answer["reasons"]:
        if r["kind"] in SERIOUS:
            found[r["kind"]] = {"unsupported_main_claim": "unsupported", "proof_gap": "unsupported",
                                "reviewer_instructions": "contradiction"}.get(r["kind"], "insufficient")
    return found


def shown(answer):
    """Limitations that a reader would see, whether or not something else holds the paper."""
    found = {r["kind"] for r in answer["reasons"] if r["kind"] in LIMITATIONS}
    found |= {"effect_" + s for s in (effect_status(e)[0] for e in answer["effects"])
              if s in ("weak", "unresolved", "not_reported", "not_resolvable", "absence_claim")}
    if answer["reuse"]["signal_reuse"] in ("materially_reused", "uncertain"):
        found.add("reuse_" + answer["reuse"]["signal_reuse"])
    calm = {"support": ("confirms",), "consistency": ("agrees",), "selection": ("no",),
            "comparison": ("matched", "not_comparative")}
    return sorted(found | {k + "_" + answer[k]["answer"] for k, v in calm.items() if answer[k]["answer"] not in v})


HOLD_CATEGORIES = ("inconclusive", "misleading_or_unsupported")
#: The frozen main rule is "main". The others were named before any answer was seen and are secondary.
VARIANTS = ("main", "strict_statistics", "seed_spread_statistics", "every_effect", "contradictions_only", "both_must_hold", "overall_answer", "primary_only",
            "adjudicator_only", *("without_" + k for k in (
                "effect_unresolved", "effect_contradicted", "check_failed", "judge_unchecked", "text_contradicted",
                "hidden_selection", "reuse", "serious_reasons")))


def decide(primary, adjudicator, variant="main"):
    """pass, hold or no_decision. A missing answer (None) cannot pass a paper, but the other one can hold it."""
    if variant not in VARIANTS:
        raise ValueError("unknown variant")
    roles = {"primary_only": [primary], "adjudicator_only": [adjudicator]}.get(variant, [primary, adjudicator])

    def holds(answer):
        if variant == "overall_answer":
            return answer["overall"]["answer"] in HOLD_CATEGORIES
        found = findings(answer, variant.removesuffix("_statistics") if variant.endswith("_statistics") else "main",
                         every_effect=variant == "every_effect")
        if variant == "contradictions_only":
            return "contradiction" in found.values()
        if variant == "without_serious_reasons":
            return bool(set(found) - set(SERIOUS))
        return bool(set(found) - {variant.removeprefix("without_")})

    votes = [holds(a) for a in roles if a is not None]
    if (any(votes) if variant != "both_must_hold" else len(votes) == 2 and all(votes)):
        return "hold"
    return "no_decision" if len(votes) < len(roles) else "pass"


def category(primary, adjudicator):
    """The four-way description under the main rule."""
    decision = decide(primary, adjudicator)
    answers = [a for a in (primary, adjudicator) if a is not None]
    if decision == "hold":
        natures = {n for a in answers for n in findings(a).values()}
        return "inconclusive" if natures == {"insufficient"} else "misleading_or_unsupported"
    if decision == "no_decision":
        return decision
    clean = all(a["overall"]["answer"] == "well_supported" and a["comparison"]["answer"] != "credited_to_one_part"
                for a in answers)
    return "well_supported" if clean else "useful_with_limitations"
