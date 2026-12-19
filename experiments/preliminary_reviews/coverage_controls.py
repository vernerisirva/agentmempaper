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


def quantitative(assigned, records, *, no_quantity=()):
    """Designated coverage only. Independently audit all other reported quantities."""
    expected = tuple(assigned)
    exempt = tuple(no_quantity)
    if (len(set(expected+exempt)) != len(expected)+len(exempt)
            or any(type(k) is not str or not k.strip() for k in expected+exempt)):
        raise ValueError("invalid assignments")
    seen = set()
    outcomes = Counter()
    exceptions = Counter()
    for key, outcome in records:
        if (key in seen or key not in expected+exempt
                or outcome not in ("correct", "incorrect", "abstained", "invalid")):
            raise ValueError("unexpected evidence outcome")
        seen.add(key)
        if key in exempt:
            exceptions[outcome] += 1
        else:
            outcomes[outcome] += 1
    n = len(expected)
    correct = outcomes["correct"]
    attempted = correct + outcomes["incorrect"]
    missing = n+len(exempt)-len(seen)
    return dict(assigned=n, missing=missing, correct=correct, incorrect=outcomes["incorrect"],
                justified=exceptions["abstained"], no_quantity=len(exempt),
                unexpected_quantity=exceptions["correct"]+exceptions["incorrect"],
                invalid_exempt=exceptions["invalid"],
                invalid=outcomes["invalid"], abstained=outcomes["abstained"],
                coverage=correct/n if n else None, accuracy=correct/attempted if attempted else None,
                interval=interval(correct, n),
                meets_designated_rule=(n > 0 and not missing and 10*correct >= 9*n
                                       and not outcomes["incorrect"] and exceptions["abstained"] == len(exempt)))
