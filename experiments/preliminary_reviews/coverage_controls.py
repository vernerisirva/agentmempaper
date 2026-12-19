"""Descriptive offline coverage controls. No scientific verdict or dispatch."""
from collections import Counter
import math


def interval(successes, assigned):
    """Two-sided 95% Wilson score interval for independent paper counts."""
    if type(successes) is not int or type(assigned) is not int or not 0 <= successes <= assigned:
        raise ValueError("invalid study counts")
    if assigned == 0:
        return None
    z = 1.959963984540054
    p = successes / assigned
    scale = 1 + z*z/assigned
    center = (p + z*z/(2*assigned))/scale
    radius = z*math.sqrt((p*(1-p)+z*z/(4*assigned))/assigned)/scale
    return (0.0 if successes == 0 else center-radius,
            1.0 if successes == assigned else center+radius)


def quantitative(assigned, records):
    """One designated recoverable result per paper. Keep every failure in scope."""
    expected = tuple(assigned)
    if len(set(expected)) != len(expected) or any(type(k) is not str or not k.strip() for k in expected):
        raise ValueError("invalid assignments")
    seen = set()
    outcomes = Counter()
    for key, outcome in records:
        if (key in seen or key not in expected
                or outcome not in ("correct", "incorrect", "abstained", "invalid")):
            raise ValueError("unexpected evidence outcome")
        seen.add(key)
        outcomes[outcome] += 1
    n = len(expected)
    correct = outcomes["correct"]
    attempted = correct + outcomes["incorrect"]
    return dict(assigned=n, missing=n-len(seen), correct=correct, incorrect=outcomes["incorrect"],
                invalid=outcomes["invalid"], abstained=outcomes["abstained"],
                coverage=correct/n if n else None, accuracy=correct/attempted if attempted else None,
                interval=interval(correct, n),
                meets_numeric_rule=n > 0 and n == len(seen) and 10*correct >= 9*n and not outcomes["incorrect"])
