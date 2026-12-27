"""The frozen analysis. Written before any sample paper was sent to a model.

    python -m experiments.gate_trial.analysis STATE_ROOT PRIVATE_ROSTER READERS THIRD OUTPUT

READERS holds both blind readers' judgments, THIRD the third reader's for the cases they disagree on. Both
are hashed into the output, and the private roster must match the hash in manifest.json. The output is private.
"""
from collections import Counter, defaultdict
from contextlib import closing
from hashlib import sha256
import json
import math
from pathlib import Path
import random
import sqlite3
import sys

from experiments.gate_trial import form, rules, trial
from paper_scout.provider_budget import USD

GOOD = ("well_supported", "useful_with_limitations")
DRAWS, SEED = 10_000, 20261227
#: Prior weight of each of the four cells of a group (should pass or not, passes or not): one paper in all.
PRIOR = 0.25
#: The smallest gain in J that would be worth a change of the production gate.
MEANINGFUL = 0.10
#: Below this many papers with every answer, or below this share of any group, the trial cannot decide anything.
ENOUGH, ENOUGH_OF_A_GROUP = 48, 0.5
QUESTIONS = (*form.ANSWERS, "reuse", "main_effect", "serious", "overall")
#: The approved go criteria (first three) and the ones that the protocol adds.
CRITERIA = {
    "holds_at_least_half_of_the_passes_both_readers_reject": 0.5,
    "holds_at_most_a_tenth_of_the_passes_both_readers_accept": 0.1,
    "frees_no_more_rightly_than_wrongly_held_papers": None,
    "meaningful_gain_in_weighted_discrimination": MEANINGFUL,
    "same_decision_in_at_least_eight_of_ten_repeats": 0.8,
    "at_most_one_in_twenty_answers_missing": 0.05,
}


def share(part, whole):
    return part / whole if whole else None


def wilson(part, whole, z=1.96):
    if not whole:
        return None
    p, d = part / whole, 1 + z * z / whole
    mid, half = p + z * z / (2 * whole), z * math.sqrt(p * (1 - p) / whole + z * z / (4 * whole * whole))
    return [max(0.0, (mid - half) / d), min(1.0, (mid + half) / d)]


def kappa(pairs):
    """Cohen's kappa. None when chance agreement is complete."""
    n = len(pairs)
    if not n:
        return None
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum(left[k] * right[k] for k in left) / (n * n)
    return None if expected == 1 else (sum(a == b for a, b in pairs) / n - expected) / (1 - expected)


def agreement(pairs):
    same = sum(a == b for a, b in pairs)
    return dict(n=len(pairs), same=same, share=share(same, len(pairs)), interval=wilson(same, len(pairs)),
                kappa=kappa(pairs))


def exact_mcnemar(b, c):
    """Two-sided exact p value for b against c discordant pairs."""
    n = b + c
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n) if n else None


def rates(cases, gate, weights):
    """False acceptances among papers that should be held, false rejections among those that should pass."""
    total = defaultdict(float)
    for c in cases:
        total[c["worthy"], c[gate]] += weights[c["stratum"]]
    accepted, held = total[False, "pass"], total[False, "hold"]
    refused, passed = total[True, "hold"], total[True, "pass"]
    fa, fr = share(accepted, accepted + held), share(refused, refused + passed)
    return dict(false_acceptance=fa, false_rejection=fr, j=None if None in (fa, fr) else 1 - fa - fr)


def uncertainty(strata, frame, draws):
    """Plausible changes of both rates and of J in the frame, given the papers of each group.

    Every group gets a Dirichlet posterior over its four cells. Unlike resampling, this does not take a cell
    that is empty in six papers for impossible.
    """
    rng, result = random.Random(SEED), dict(false_acceptance=[], false_rejection=[], j=[])
    cells = [(w, d) for w in (True, False) for d in ("pass", "hold")]
    groups = [(frame[s], v[0]["existing"], [sum((c["worthy"], c["proposed"]) == cell for c in v) + PRIOR for cell in cells])
              for s, v in strata.items()]
    for _ in range(draws):
        old, new = defaultdict(float), defaultdict(float)
        for size, existing, weights in groups:
            shares = [rng.gammavariate(w, 1) for w in weights]
            for (worthy, decision), x in zip(cells, shares):
                x *= size / sum(shares)
                old[worthy, existing] += x
                new[worthy, decision] += x
        good, bad = (sum(new[w, d] for d in ("pass", "hold")) for w in (True, False))
        fa = (new[False, "pass"] - old[False, "pass"]) / bad
        fr = (new[True, "hold"] - old[True, "hold"]) / good
        for k, v in zip(result, (fa, fr, -fa - fr)):
            result[k].append(v)
    return result


def comparison(cases, frame, draws=DRAWS):
    """Both gates on the same papers. Weights undo the deliberate oversampling of some strata."""
    drawn = Counter(c["stratum"] for c in cases)
    cases = [c for c in cases if c["complete"]]
    left = Counter(c["stratum"] for c in cases)
    enough = len(cases) >= ENOUGH and all(left[s] >= ENOUGH_OF_A_GROUP * n for s, n in drawn.items()) and set(drawn) == set(frame)
    strata = defaultdict(list)
    for c in cases:
        strata[c["stratum"]].append(c)
    weights = {s: frame[s] / len(v) for s, v in strata.items()}
    plain = {s: 1.0 for s in strata}
    result = {}
    for gate in ("existing", "proposed"):
        table = Counter((c["worthy"], c[gate]) for c in cases)
        bad, good = (sum(table[w, d] for d in ("pass", "hold")) for w in (False, True))
        result[gate] = dict(
            table={f"{'should_pass' if w else 'should_hold'}/{d}": table[w, d] for w in (True, False) for d in ("pass", "hold")},
            unweighted=rates(cases, gate, plain), weighted=rates(cases, gate, weights),
            false_acceptance_interval=wilson(table[False, "pass"], bad),
            false_rejection_interval=wilson(table[True, "hold"], good))
    changes = uncertainty(strata, frame, draws if strata else 0)
    for k in ("false_acceptance", "false_rejection", "j"):
        old, new = (result[g]["weighted"][k] for g in ("existing", "proposed"))
        values = sorted(changes[k])
        result["change_in_" + k] = dict(
            value=None if None in (old, new) else new - old,
            interval=[values[int(len(values) * q)] for q in (0.025, 0.975)] if values else None)
    right = lambda c, gate: (c[gate] == "pass") == c["worthy"]
    better = sum(right(c, "proposed") and not right(c, "existing") for c in cases)
    worse = sum(right(c, "existing") and not right(c, "proposed") for c in cases)
    return result | dict(papers=len(cases), enough=enough, papers_by_group={s: [left[s], n] for s, n in drawn.items()}, only_proposed_right=better, only_existing_right=worse,
                         mcnemar_p=exact_mcnemar(better, worse))


def view(answer):
    """One reviewer's answers as single values, for agreement."""
    effects = answer["effects"]
    return {**{k: answer[k]["answer"] for k in form.ANSWERS}, "reuse": answer["reuse"]["signal_reuse"],
            "main_effect": rules.effect_status(effects[0])[0] if effects else "none",
            "serious": any(r["kind"] in form.SERIOUS for r in answer["reasons"]),
            "overall": answer["overall"]["answer"]}


def settle(readers, third):
    """The reference category of every case, from the two readers and, only where they disagree, the third."""
    result, disputed = {}, set()
    for case, opinions in readers.items():
        categories = [o["category"] for o in opinions]
        if len(categories) != 2 or set(categories) - set(form.OVERALL):
            raise ValueError("not two known categories for " + case)
        if len({c in GOOD for c in categories}) == 1:
            result[case] = max(categories, key=form.OVERALL.index)   # form.OVERALL runs from good to bad.
        else:
            disputed.add(case)
            result[case] = third[case]["category"]
            if result[case] not in form.OVERALL:
                raise ValueError("unknown category for " + case)
    if set(third) != disputed:
        raise ValueError("the third reader judges exactly the disputed cases")
    return result


def criteria(cases, both, whole, repeats, missing):
    """Each go criterion with its figure and whether it is met. None means that the sample cannot say."""
    held = lambda group: share(sum(c["proposed"] == "hold" for c in group), len(group))
    passes = [c for c in both if c["existing"] == "pass" and c["complete"]]
    freed = [c for c in cases if c["existing"] == "hold" and c["proposed"] == "pass" and c["complete"]]
    wrongly, rightly = sum(c["worthy"] for c in freed), sum(not c["worthy"] for c in freed)
    same = sum(a == b for a, b in repeats)
    values = [held([c for c in passes if not c["worthy"]]), held([c for c in passes if c["worthy"]]),
              [rightly, wrongly], whole["change_in_j"]["value"], [same, len(repeats)], missing]
    tests = [lambda v: v >= 0.5, lambda v: v <= 0.1, lambda v: v[0] <= v[1], lambda v: v >= MEANINGFUL,
             # Eight must agree. Too few decisions to tell is not a pass.
             lambda v: True if v[0] >= 8 else False if v[1] - v[0] >= 3 else None, lambda v: v <= 0.05]
    return {name: dict(value=v, met=None if v is None else t(v)) for name, v, t in zip(CRITERIA, values, tests)}


def conclusion(met, whole):
    """What the trial shows, fixed in advance. The owner decides about activation, whatever this says.

    evidence comes from the interval of the change in J alone, screen from the criteria alone. A gate that misses
    a criterion is not thereby worse, and an interval that includes zero is not evidence against it.
    """
    interval = whole["change_in_j"]["interval"]
    evidence = ("inconclusive" if not whole["enough"] or not interval else
                "better" if interval[0] > 0 else "worse" if interval[1] < 0 else
                "no_meaningful_gain" if interval[1] < MEANINGFUL else "inconclusive")
    values = [c["met"] for c in met.values()]
    screen = "not_met" if False in values else "cannot_be_judged" if None in values else "met"
    recommendation = {"worse": "do_not_activate_it_is_worse", "no_meaningful_gain": "do_not_activate_no_meaningful_gain",
                      "better": {"met": "supports_activation", "not_met": "better_overall_but_a_criterion_is_not_met",
                                 "cannot_be_judged": "better_overall_but_a_criterion_is_open"}[screen]}.get(evidence, "inconclusive_no_change_on_this_evidence")
    return dict(evidence=evidence, screen=screen, recommendation=recommendation)


def analyse(roster, answers, readers, third, draws=DRAWS, hosts=None):
    """answers: {(case, repeat, role): answer or None}. readers: {case: [reader, reader]}. third: {case: reader}."""
    frame, cases, reference, hosts = roster["frame"], [], settle(readers, third), hosts or {}
    if set(readers) != {c["case"] for c in roster["cases"]}:
        raise ValueError("every case needs both readers")
    for paper in roster["cases"]:
        name = paper["case"]
        pair = [answers.get((name, 0, role)) for role in form.MODELS]
        opinions = readers[name]
        worthy = [o["category"] in GOOD for o in opinions]
        cases.append(dict(
            case=name, stratum=paper["stratum"], complete=None not in pair, existing=paper["decision"], proposed=rules.decide(*pair),
            category=rules.category(*pair), reference=reference[name],
            worthy=reference[name] in GOOD, deepseek_hosts=[hosts.get((name, i)) for i in (0, 1)], readers_agree=worthy[0] == worthy[1],
            readers=[o["category"] for o in opinions],
            variants={v: rules.decide(*pair, v) for v in rules.VARIANTS},
            findings={role: rules.findings(a) if a else None for role, a in zip(form.MODELS, pair)},
            shown={role: rules.shown(a) if a else None for role, a in zip(form.MODELS, pair)},
            effects=[dict(role=role, claim=e["claim"], numbers={k: e[k] for k in (*form.NUMBERS, "spread_kind", "paired", "stated_as", "says")},
                          evidence_ids=e["evidence_ids"],
                          **{rule: rules.effect_status(e, rule)[0] for rule in ("main", "strict", "seed_spread")},
                          basis=rules.effect_status(e)[1])
                     for role, a in zip(form.MODELS, pair) if a for e in a["effects"]]))
    both = [c for c in cases if c["readers_agree"]]
    whole = comparison(cases, frame, draws)
    repeated = [p["case"] for p in roster["cases"] if p["repeat"]]
    outcomes, single, roles = [], defaultdict(list), defaultdict(list)
    for name in repeated:
        runs = [[answers.get((name, i, role)) for role in form.MODELS] for i in (0, 1)]
        if None not in runs[0] + runs[1]:   # A hold with a missing answer is not a repeated decision.
            outcomes.append(tuple(rules.decide(*r) for r in runs))
        for j, role in enumerate(form.MODELS):
            if runs[0][j] and runs[1][j]:
                one, two = view(runs[0][j]), view(runs[1][j])
                roles[role].append((bool(rules.findings(runs[0][j])), bool(rules.findings(runs[1][j]))))
                for q in QUESTIONS:
                    single[q].append((one[q], two[q]))
    wanted = [(c["case"], i, role) for c in roster["cases"] for i in range(2 if c["repeat"] else 1) for role in form.MODELS]
    missing = share(sum(answers.get(k) is None for k in wanted), len(wanted))
    pairs = [(view(a), view(b)) for a, b in ((answers.get((c["case"], 0, "primary")), answers.get((c["case"], 0, "adjudicator")))
                                             for c in cases) if a and b]
    met = criteria(cases, both, whole, outcomes, missing)
    by_question = {}
    for name in ("effect_unresolved", "effect_contradicted", "check_failed", "judge_unchecked", "text_contradicted",
                 "hidden_selection", "reuse", "serious"):
        marked = lambda found: bool(set(found or ()) & (set(form.SERIOUS) if name == "serious" else {name}))
        rows = [(any(marked(f) for f in c["findings"].values()), [marked(o["findings"]) for o in readers[c["case"]]]) for c in cases]
        by_question[name] = dict(
            gate_yes=sum(g for g, _ in rows), any_reader_agrees=sum(g and any(r) for g, r in rows),
            both_readers_yes=sum(all(r) for _, r in rows), gate_finds_them=sum(g and all(r) for g, r in rows))
    return dict(
        cases=cases, main=whole, criteria=met, conclusion=conclusion(met, whole),
        sensitivity={
            "only_papers_both_readers_agree_on": comparison(both, frame, draws),
            "only_misleading_papers_should_be_held": comparison(
                [dict(c, worthy=c["reference"] != "misleading_or_unsupported") for c in cases], frame, draws),
            **{"papers_with_a_missing_answer_" + how: comparison([dict(c, complete=True, proposed=c["proposed"] if c["complete"] else {
                "count_as_held": "hold", "count_as_passed": "pass", "count_for_the_new_gate": "pass" if c["worthy"] else "hold",
                "count_against_the_new_gate": "hold" if c["worthy"] else "pass"}[how]) for c in cases], frame, draws)
               for how in ("count_as_held", "count_as_passed", "count_for_the_new_gate", "count_against_the_new_gate")}},
        variants={v: comparison([dict(c, proposed=c["variants"][v], complete=(
            c["variants"][v] != "no_decision" if v in ("primary_only", "adjudicator_only") else c["complete"])) for c in cases], frame, 2000) for v in rules.VARIANTS},
        categories=[[c["reference"], c["category"]] for c in cases],
        repeats=dict(decision=agreement(outcomes), one_reviewer={k: agreement(v) for k, v in roles.items()},
                     questions={q: agreement(single[q]) for q in QUESTIONS}),
        reviewers={q: agreement([(a[q], b[q]) for a, b in pairs]) for q in QUESTIONS},
        readers=dict(category=agreement([tuple(c["readers"]) for c in cases]),
                     pass_or_hold=agreement([tuple(r in GOOD for r in c["readers"]) for c in cases])),
        questions=by_question, missing=missing)


def load(root, roster_path):
    """The private roster, every parsed answer, DeepSeek's hosts and what each reviewer cost."""
    raw, plan = Path(roster_path).read_bytes(), trial.manifest()
    if sha256(raw).hexdigest() != plan["private_roster_sha256"]:
        raise ValueError("not the frozen roster")
    contexts, answers, hosts, money = trial.load(root, plan), {}, {}, []
    with closing(sqlite3.connect((Path(root) / trial.STATE).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        for case, repeat, role, response in db.execute(
                "SELECT case_id,repeat,role,response FROM gate_trial_calls_v1 WHERE status='answered'"):
            if case in contexts:
                answers[case, repeat, role] = form.parse(response, contexts[case][0])
        for case, repeat, host in db.execute("""SELECT case_id,repeat,host FROM gate_trial_calls_v1
                                                WHERE status='answered' AND provider='openrouter'"""):
            hosts[case, repeat] = host
        for row in db.execute("""SELECT day,provider,host,status,COUNT(*),SUM(debit),SUM(seconds) FROM gate_trial_calls_v1
                                 GROUP BY 1,2,3,4"""):
            money.append(dict(zip(("day", "provider", "host", "status", "requests", "usd", "seconds"),
                                  (*row[:5], (row[5] or 0) / USD, row[6]))))
    return json.loads(raw), answers, hosts, money


def main(root, roster_path, readers_path, third_path, output):
    roster, answers, hosts, money = load(root, roster_path)
    texts = [Path(p).read_bytes() for p in (readers_path, third_path)]
    result = analyse(roster, answers, *map(json.loads, texts), hosts=hosts)
    result["cost"] = money
    result["inputs"] = dict(zip(("readers", "third"), (sha256(t).hexdigest() for t in texts)))
    path = Path(output)
    path.touch(mode=0o600)
    path.write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
