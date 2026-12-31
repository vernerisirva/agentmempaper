"""Private history counters. No storage, I/O, clock, ledger or model access."""

from collections import Counter


def _category(reason):
    if reason == "interest_share_exhausted":
        return "budget"
    if reason == "time_is_up":
        return "deadline"
    if reason == "interest_run_expired":
        return "expiry"
    if reason in ("provider_unavailable", "google_suspended", "unexpected_model", "unexpected_tier"):
        return "provider"
    if reason in ("google_disputed", "unexpected_billing_model", "google_price_unavailable",
                  "inconsistent_token_bound", "unbounded_request"):
        return "accounting"
    return "other"


CAUSES = ("budget", "deadline", "expiry", "provider", "accounting", "other")
METRICS = {"sent", "second", "eligible", "first_budget", "first_budget_busy",
           "retry_budget_busy", "retry_shared_busy", "retry_duplicate"} | {
    "retry_" + origin + "_" + reason for origin in ("direct", "shared") for reason in CAUSES
}


class Meter:
    """One per historical owner, updated under Client's existing lock after decisions."""

    def __init__(self):
        self.active = 0
        self.valid = True
        self.counts = Counter()

    def record(self, action, attempt, reason=None):
        try:
            if action == "sent":
                self.active += 1
                self.counts["sent"] += 1
                self.counts["second"] += int(attempt == 2)
            elif action == "finished":
                self.active -= 1
                self.counts["eligible"] += int(reason is True)
            elif attempt == 2:
                if action == "duplicate":
                    self.counts["retry_duplicate"] += 1
                else:
                    cause = _category(reason)
                    self.counts["retry_" + action + "_" + cause] += 1
                    if action == "shared":
                        self.counts["retry_shared_busy"] += int(self.active > 0)
                    elif cause == "budget":
                        self.counts["retry_budget_busy"] += int(self.active > 0)
            elif action == "direct" and reason == "interest_share_exhausted":
                self.counts["first_budget"] += 1
                self.counts["first_budget_busy"] += int(self.active > 0)
        except Exception:
            self.valid = False

    def private(self):
        return dict(self.counts) if self.valid and not self.active else None


def valid(c, requests):
    if (type(c) not in (dict, Counter) or not set(c) <= METRICS
            or any(type(v) is not int or not 0 <= v <= 100000 for v in c.values())):
        return False
    direct = sum(c.get("retry_direct_" + cause, 0) for cause in CAUSES)
    shared = sum(c.get("retry_shared_" + cause, 0) for cause in CAUSES)
    second = c.get("second", 0)
    eligible = c.get("eligible", 0)
    return (c.get("sent", 0) == requests and eligible <= requests - second
            and second + direct + shared + c.get("retry_duplicate", 0) == eligible
            and c.get("retry_shared_busy", 0) <= shared
            and c.get("retry_budget_busy", 0) <= c.get("retry_direct_budget", 0)
            and c.get("first_budget_busy", 0) <= c.get("first_budget", 0) <= 1)
