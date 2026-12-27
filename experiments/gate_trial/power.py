"""What 60 papers can show: simulated trials with known error rates, judged by the frozen rules.

    python -m experiments.gate_trial.power [TRIALS]

The rates are assumptions, not findings. They were written down before any sample paper was sent.
"""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import json
import random
import sys

from experiments.gate_trial import analysis
from experiments.gate_trial.sample import QUOTA

FRAME = dict(pass_theory=35, pass_negative_result=25, pass_no_statistics=114, pass_few_statistics=71,
             pass_with_statistics=330, held_by_deepseek=36, held_by_gemini=34)
#: Share of papers that should be held among the present passes and the present holds.
ASSUMED = {"few weak passes": (0.15, 0.6), "some weak passes": (0.30, 0.65), "many weak passes": (0.45, 0.75)}
#: Share of the good papers that the new gate holds, how often both readers agree, how often a second
#: reading gives the same decision, and how often an answer is missing.
FALSE_HOLDS, READERS_AGREE, SAME_AGAIN, MISSING = 0.06, 0.8, 0.9, 0.02


def present_j(weak_passes, weak_holds):
    held = sum(n for s, n in FRAME.items() if s.startswith("held"))
    passed = sum(FRAME.values()) - held
    bad, good = passed * weak_passes + held * weak_holds, passed * (1 - weak_passes) + held * (1 - weak_holds)
    return 1 - passed * weak_passes / bad - held * (1 - weak_holds) / good


def trial(rng, rates, catches, false_holds, draws):
    cases, repeats = [], []
    for stratum, (size, repeated) in QUOTA.items():
        passed = stratum.startswith("pass")
        for i in range(size):
            worthy = rng.random() >= rates[0 if passed else 1]
            decision = "hold" if rng.random() < (false_holds if worthy else catches) else "pass"
            cases.append(dict(stratum=stratum, worthy=worthy, existing="pass" if passed else "hold", proposed=decision,
                              complete=rng.random() > 2 * MISSING, readers_agree=rng.random() < READERS_AGREE))
            if i < repeated:
                repeats.append((decision, decision if rng.random() < SAME_AGAIN else "other"))
    whole = analysis.comparison(cases, FRAME, draws)
    met = analysis.criteria(cases, [c for c in cases if c["readers_agree"]], whole, repeats, MISSING)
    return whole["change_in_j"], analysis.conclusion(met, whole)


def scenario(name, gain, trials, draws=400):
    """Outcomes of many trials of a gate whose true gain in J is known. gain None means holds at random."""
    rates, rng = ASSUMED[name], random.Random(f"{name}|{gain}")
    present = present_j(*rates)
    catches, false_holds = (0.3, 0.3) if gain is None else (present + gain + FALSE_HOLDS, FALSE_HOLDS)
    if not 0 <= catches <= 1:
        return None
    true, outcomes, screens, errors, high, low = catches - false_holds - present, Counter(), Counter(), [], 0, 0
    for _ in range(trials):
        change, said = trial(rng, rates, catches, false_holds, draws)
        outcomes[said["evidence"]] += 1
        screens[said["recommendation"] == "supports_activation"] += 1
        errors.append(change["value"] - true)
        high += true > change["interval"][1]
        low += true < change["interval"][0]
    mean = sum(errors) / trials
    return dict(assumption=name, gate="holds at random" if gain is None else f"J {gain:+.1f}", true_change=round(true, 3),
                bias=round(mean, 3), standard_error=round((sum((e - mean) ** 2 for e in errors) / trials) ** 0.5, 3),
                truth_above_interval=high / trials, truth_below_interval=low / trials,
                supports=screens[True] / trials, **{k: outcomes[k] / trials for k in ("better", "inconclusive", "no_meaningful_gain", "worse")})


def main(trials=600):
    jobs = [(name, gain, int(trials)) for name in ASSUMED for gain in (None, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5)]
    with ProcessPoolExecutor(6) as pool:
        for row in filter(None, pool.map(scenario, *zip(*jobs))):
            print(json.dumps(row))


if __name__ == "__main__":
    main(*sys.argv[1:])
