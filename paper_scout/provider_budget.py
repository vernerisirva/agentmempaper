"""Additional UTC commitments in the existing single-writer private database.

Prices are integer nanodollars/token. No grants, discounts or cache hits assumed.
OpenRouter keeps its existing authoritative day counter and server-side caps.
"""
from contextlib import closing
from datetime import date, timedelta
from decimal import Decimal
from hashlib import sha256
import json
import math
import sqlite3

from paper_scout import daily_budget, provider_suspension
from paper_scout.operational_preflight import CostCeilingExceeded, MAX_PAPERS_PER_DAY

USD = 1_000_000_000
LIMIT = {"google": 10 * USD, "openai": 5 * USD, "openrouter": 3 * USD}
TOTAL = 18 * USD
MINI = "gpt-5.4-mini-2026-03-17"
NANO = "gpt-5.4-nano-2026-03-17"
FLASH = "gemini-3.8-flash"

#: Paid list prices in nanodollars per input and output token, each from its first UTC day.
#: Google doubles its price on 1 January 2027. That is charged a day early, because the page
#: names no timezone. Sources are in the README.
RATES = {("google", FLASH): ((date(2026, 12, 19), 750, 3750), (date(2026, 12, 31), 1500, 7500)),
         ("openai", MINI): ((date(2026, 12, 19), 750, 4500),),
         ("openai", NANO): ((date(2026, 12, 19), 200, 1250),)}
#: The day a person last compared RATES with the provider's own page. After the last trusted
#: day every request is refused. To renew, check the page, correct RATES and move VERIFIED.
VERIFIED = {"google": date(2026, 12, 26), "openai": date(2026, 12, 19)}
TRUSTED_DAYS = 90
#: OpenAI is suspended, so its first review date was not extended.
EXPIRES = {"google": VERIFIED["google"] + timedelta(days=TRUSTED_DAYS), "openai": date(2027, 1, 31)}


def allowance(provider):
    """What new requests may still commit. Zero while the owner suspends a provider."""
    return 0 if provider_suspension.suspended(provider) else LIMIT[provider]

# One closed, predeclared study after the December 19 scientific walk. Only
# the 100 exact wire payloads in the frozen set can use this allocation.
STUDY_DAY = date(2026, 12, 19)
STUDY_SET = "1800eeaec734aacf8884b7e1763306b718b4979517a32a9e7f3f3bf50ecbf875"
STUDY_DAY_LIMIT = 398


def study_limit(day, reference, payload, refs):
    wire = json.dumps(payload, sort_keys=True).encode("ascii")
    if (len(refs) != 100 or len(set(refs)) != 100 or reference not in refs
            or any(len(r) != 77 or not r.startswith("notes-study1-") or "\n" in r for r in refs)
            or reference != "notes-study1-" + sha256(wire).hexdigest()
            or sha256("\n".join(sorted(refs)).encode()).hexdigest() != STUDY_SET):
        raise CostCeilingExceeded("unrecognized_experiment")
    return STUDY_DAY_LIMIT if day == STUDY_DAY else MAX_PAPERS_PER_DAY


def prices(provider, model, day):
    """The price of one UTC day. An unknown model, an early day or an unreviewed price is refused."""
    if day <= EXPIRES.get(provider, date.min):
        for first, *rate in reversed(RATES.get((provider, model), ())):
            if day >= first:
                return tuple(rate)
    raise CostCeilingExceeded(provider + "_price_unavailable")


def bound(provider, payload, day):
    rates = prices(provider, payload.get("model"), day)
    output = payload.get("max_completion_tokens" if provider == "openai" else "max_tokens")
    common = {"model", "messages", "reasoning_effort", "response_format"}
    allowed = common | ({"max_completion_tokens", "store"} if provider == "openai" else {"temperature", "max_tokens"})
    if (type(output) is not int or not 1 <= output <= 4096 or set(payload) - allowed
            or not isinstance(payload.get("messages"), list) or len(payload["messages"]) != 2
            or any(set(m) != {"role", "content"} or not isinstance(m["content"], str)
                   for m in payload["messages"])):
        raise CostCeilingExceeded("unbounded_request")
    # Text-only. Count every escaped wire byte as a token plus framing.
    prompt = len(json.dumps(payload, ensure_ascii=True).encode("ascii")) + 4096
    return prompt * rates[0] + output * rates[1], output


def charge(provider, model, day, usage, output_limit, maximum):
    """Return a conservative debit. Missing or incoherent usage retains the bound."""
    reported = usage.get("cost_usd")
    if reported is not None:
        if type(reported) not in (int, float) or not math.isfinite(reported) or reported < 0:
            return maximum, "reserved"
        reported = math.ceil(Decimal(str(reported)) * USD)
        if reported > maximum:
            raise CostCeilingExceeded("inconsistent_token_bound")
    inputs, outputs, total = (usage.get(k) for k in ("prompt_tokens", "completion_tokens", "total_tokens"))
    if (not all(type(v) is int and v >= 0 for v in (inputs, outputs, total))
            or not inputs or total < inputs + outputs):
        return maximum, "reserved"
    # Count unexplained tokens at the higher price. On the compatibility
    # endpoint Google doesn't always report a breakdown for thinking.
    outputs = total - inputs
    reasoning = usage.get("reasoning_tokens")
    if provider == "google" and (type(reasoning) is not int or not 0 <= reasoning <= outputs):
        outputs = max(outputs, output_limit)
    p, c = prices(provider, model, day)
    debit = max(p * inputs + c * outputs, reported or 0)
    if debit > maximum:
        raise CostCeilingExceeded("inconsistent_token_bound")
    return debit, "estimated"


def _totals(db, day):
    # Unsettled asynchronous commitments have no time-based release. A
    # straddling synchronous or batch call is charged on both UTC dates.
    totals = dict(db.execute("""SELECT provider, SUM(COALESCE(debit,maximum))
        FROM operational_provider_calls WHERE ? BETWEEN day AND ended OR debit IS NULL
        GROUP BY provider""", (str(day),)))
    for (provider,) in db.execute("SELECT DISTINCT provider FROM operational_provider_calls WHERE basis='disputed'"):
        totals[provider] = LIMIT[provider]
    return totals


class ProviderLedger:
    def __init__(self, path, day, owner):
        self.path, self.day, self.owner = path, day, owner
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            attempts, _ = self._claim(db)
            db.execute("""CREATE TABLE IF NOT EXISTS operational_provider_calls(
                reference TEXT PRIMARY KEY NOT NULL, owner TEXT NOT NULL, day TEXT NOT NULL,
                provider TEXT NOT NULL, model TEXT NOT NULL, maximum INTEGER NOT NULL,
                output_limit INTEGER NOT NULL, benchmark INTEGER NOT NULL,
                ended TEXT, debit INTEGER, basis TEXT NOT NULL,
                CHECK(maximum>=0 AND (debit IS NULL OR debit BETWEEN 0 AND maximum)))""")
            db.execute("""CREATE TABLE IF NOT EXISTS operational_provider_days(
                          day TEXT PRIMARY KEY, scout_router REAL)""")
            # A pre-upgrade day with earlier scientific attempts cannot be
            # treated as unused. Refuse Google for this day unless its exact
            # prior receipts can be established during the migration.
            new = db.execute("INSERT OR IGNORE INTO operational_provider_days VALUES(?,?)",
                             (str(day), None if attempts else 0)).rowcount
            if new and attempts:
                db.execute("""INSERT INTO operational_provider_calls VALUES(
                    ?,?,?, 'google','legacy',?,0,0,?,?,'legacy_unknown')""",
                    ("legacy-" + day.isoformat(), owner, str(day), LIMIT["google"], str(day), LIMIT["google"]))

    def _claim(self, db):
        result = db.execute("""SELECT attempts,spent FROM operational_daily_budget
            WHERE day=? AND owner=? AND started=1""", (str(self.day), self.owner)).fetchone()
        if result is None:
            raise ValueError("provider charge requires an active daily reservation")
        return result

    def reserve(self, reference, provider, payload, *, benchmark=False, batch=False):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            self.reserve_in_transaction(db, reference, provider, payload, benchmark=benchmark, batch=batch)

    def reserve_in_transaction(self, db, reference, provider, payload, *, benchmark, batch, study_refs=None,
                               preliminary=False):
        """For atomic staging of all commitments and a batch identity."""
        if provider_suspension.suspended(provider):
            raise CostCeilingExceeded(provider + "_suspended")
        if not db.in_transaction:
            raise ValueError("reservation requires an active write transaction")
        maximum, output = bound(provider, payload, self.day)
        attempts, router = self._claim(db)
        if daily_budget.utc_day() != self.day:
            raise CostCeilingExceeded("daily_reservation_expired")
        used = _totals(db, self.day)
        limit = MAX_PAPERS_PER_DAY
        if study_refs is not None:
            if not benchmark or batch or (self.day == STUDY_DAY and (attempts != 57 or router < 2.54)):
                raise CostCeilingExceeded("study_requires_settled_production")
            limit = study_limit(self.day, reference, payload, study_refs)
            if self.day == STUDY_DAY:
                placeholders = ",".join("?" for _ in study_refs)
                prior, = db.execute(f"""SELECT COUNT(*) FROM operational_provider_calls
                      WHERE benchmark=1 AND (day=? OR ended=? OR debit IS NULL)
                      AND reference NOT IN ({placeholders})""",
                      (str(self.day), str(self.day), *study_refs)).fetchone()
                if prior != 241:
                    raise CostCeilingExceeded("study_day_counter_changed")
        if benchmark and attempts + daily_budget.benchmark_attempts(db, self.day) >= limit:
            raise CostCeilingExceeded("daily_paper_limit_reached")
        if preliminary:
            if (not benchmark or batch or provider != "google" or study_refs is not None
                    or not reference.startswith("discovery-notes-v1-") or not reference.endswith("-" + self.owner)):
                raise CostCeilingExceeded("invalid_preliminary_workload")
            from paper_scout.experiment_allocation import check_note
            check_note(db, self.day, attempts, used.get(provider, 0) + maximum, preliminary)
        elif benchmark and limit == MAX_PAPERS_PER_DAY:
            from paper_scout.experiment_allocation import check
            check(db, self.day, attempts, provider, used.get(provider, 0) + maximum)
        if used.get(provider, 0) + maximum > LIMIT[provider]:
            raise CostCeilingExceeded(provider + "_projection_exceeds_ceiling")
        # The remaining OpenRouter dollars are already exclusively held
        # for this walk. No direct provider can borrow any of them.
        if sum(used.values()) + maximum + max(router * USD, LIMIT["openrouter"]) > TOTAL:
            raise CostCeilingExceeded("combined_ceiling_reached")
        db.execute("""INSERT INTO operational_provider_calls VALUES(
            ?,?,?,?,?,?,?,?,NULL,NULL,?)""", (reference, self.owner, str(self.day), provider,
            payload["model"], maximum, output, int(benchmark), "pending_batch" if batch else "pending"))

    def settle(self, reference, usage, *, unsent=False, wrong_model=False):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            self._claim(db)
            row = db.execute("""SELECT provider,model,day,output_limit,maximum,basis
                FROM operational_provider_calls WHERE reference=? AND debit IS NULL
                AND (owner=? OR basis='pending_batch')""", (reference, self.owner)).fetchone()
            if row is None:
                raise ValueError("unknown or settled commitment")
            provider, model, start, output, maximum, basis = row
            if basis == "pending_batch" and (unsent or not usage):
                raise ValueError("unresolved batch")
            day = date.fromisoformat(start)
            try:
                if wrong_model:
                    raise CostCeilingExceeded("unexpected_billing_model")
                debit, label = (0, "unsent") if unsent else charge(provider, model, day, usage, output, maximum)
            except CostCeilingExceeded:
                # The original bound can no longer be trusted. Keep the
                # provider closed across runs until explicit reconciliation.
                db.execute("UPDATE operational_provider_calls SET basis='disputed' WHERE reference=?", (reference,))
                db.commit()
                raise
            if basis == "disputed":
                raise ValueError("disputed provider commitment")
            if basis == "pending_batch" and label != "estimated":
                raise ValueError("unresolved batch usage")
            db.execute("""UPDATE operational_provider_calls SET debit=?,ended=?,basis=?,
                benchmark=CASE WHEN ? THEN 0 ELSE benchmark END WHERE reference=?""",
                (debit, str(daily_budget.utc_day()), label, unsent, reference))
            return debit / USD

    def report(self, budget):
        with closing(sqlite3.connect(self.path)) as db:
            used = _totals(db, self.day)
            run = dict(db.execute("""SELECT provider,SUM(COALESCE(debit,maximum))
                FROM operational_provider_calls WHERE owner=? AND basis!='legacy_unknown'
                GROUP BY provider""", (self.owner,)))
            benchmarks = daily_budget.benchmark_attempts(db, self.day)
            scout_router, = db.execute("SELECT scout_router FROM operational_provider_days WHERE day=?",
                                       (str(self.day),)).fetchone()
            disputed = {p for (p,) in db.execute(
                "SELECT DISTINCT provider FROM operational_provider_calls WHERE basis='disputed'")}
        data = {}
        for provider in ("google", "openai", "openrouter"):
            router = provider == "openrouter"
            cost = budget.openrouter_spend_usd if router else run.get(provider, 0) / USD
            # The private enforcement counter can include unrelated shared-key
            # usage. Publish only settled Scout charges against the fixed cap.
            cumulative = (scout_router or 0) if router else used.get(provider, 0) / USD
            # A suspended provider publishes its zero allowance. Earlier
            # holds and charges still count against it.
            cap = allowance(provider) / USD
            remaining = max(0, cap - cumulative)
            data[provider] = dict(limit_usd=cap, used_usd=round(cumulative, 9),
                                  remaining_usd=round(remaining, 9), run_usd=round(cost, 9),
                                  basis="reported" if router else "conservative",
                                  complimentary_usd=None, prepaid_usd=None, additional_billed_usd=None)
            if provider_suspension.suspended(provider):
                data[provider]["suspended"] = True
            if provider in disputed:
                data[provider].update(used_usd=None, run_usd=None, remaining_usd=0, basis="disputed")
            if router and (scout_router is None or budget.stopped_reason == "unknown_model_cost"):
                data[provider].update(used_usd=None, remaining_usd=None)
        return dict(day=self.day.isoformat(), providers=data, combined_limit_usd=min(TOTAL, sum(map(allowance, LIMIT))) / USD,
                    benchmark_attempts=benchmarks)
