"""One-sided exact paper-level uncertainty bounds for the frozen reference study."""
from math import comb, fsum


# Each statistic counts errors. A case with several errors of the same kind
# contributes once. The README fixes who belongs in each denominator.
LIMITS = {
    "false_support": .05, "false_limited": .05, "useful_missed": .15,
    "misgrounded": .05, "unsupported_criticism": .10,
    "overstatement": .05, "missed_limitation": .10,
    "invalid_primary": .05, "invalid_mini": .05, "invalid_third": .05,
    "technical_failure": .05, "disagreement": .30,
}


def upper(errors, papers):
    """95% Clopper-Pearson upper bound by inversion of the binomial CDF."""
    if type(errors) is not int or type(papers) is not int or not 0 <= errors <= papers <= 1000:
        raise ValueError("invalid study counts")
    if papers == 0:
        return None
    if errors == papers:
        return 1.0
    lo, hi = 0., 1.
    coefficients = [comb(papers, i) for i in range(errors + 1)]
    for _ in range(60):
        p = (lo + hi) / 2
        cdf = fsum(c * p**i * (1 - p)**(papers-i) for i, c in enumerate(coefficients))
        if cdf > .05:
            lo = p
        else:
            hi = p
    return hi


def evaluate(counts):
    """A missing denominator or an imprecise result cannot meet a criterion."""
    if set(counts) - LIMITS.keys():
        raise ValueError("unknown criterion")
    results = {}
    for key, threshold in LIMITS.items():
        errors, n = counts.get(key, (0, 0))
        bound = upper(errors, n)
        status = ("unmeasured" if not n else "failed" if errors / n > threshold else
                  "inconclusive" if bound > threshold else "met")
        results[key] = dict(errors=errors, papers=n, upper=bound, limit=threshold, status=status)
    return results
