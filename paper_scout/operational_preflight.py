"""Credential preflight and the per-run assessment budget.

Two guards that have to run *before* the scientific path touches a paper.

The first is credentials. The promotion gate resolves each scientific role's credential
from the environment, and when either is absent it returns a ``not_assessed`` result
that the storage layer then persists like any other. Under the historical exclusion
policy that row retired the paper permanently, so a forgotten Actions secret could have
silently consumed a day's candidates without a single model call. Selection is now
filtered on completed assessments rather than on any row, which removes the permanent
damage; this module removes the row as well, by refusing to enter the scientific path at
all when the pair is not fully configured. A run-level reason is recorded instead.

The second is the budget: how many papers one scheduled run may assess, and how much
OpenRouter money it may spend doing it. Both fail closed — an unknown price or an
unparseable ceiling stops the run rather than proceeding on an assumption.

No credential value is read, printed, hashed, logged or returned. Only presence is
reported, and only by environment-variable name.
"""
from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
import json
import math
import os
from typing import Any

from paper_scout.promotion_protocol import MODEL_PROVIDERS, PROVIDERS
from paper_scout.provider_errors import ProviderHealth

PREFLIGHT_VERSION = "credential-preflight-v1"
BUDGET_VERSION = "operational-budget-v4"

#: One shared pool. The optional CLI track limit can only tighten this bound. Raised from 50
#: to 100 on 2026-12-09, to 150 on 2026-12-11, and to 300 later on 2026-12-11 together
#: with the OpenRouter ceiling below and conditional adjudication (dual-promotion-v5),
#: which adjudicates only primary passes and an audit sample. Each change was the owner's
#: decision; neither limit may be raised without it. Every model-consuming attempt counts,
#: including a resumed adjudication.
MAX_PAPERS_PER_DAY = 300
MAX_PAPERS_PER_RUN = MAX_PAPERS_PER_DAY
MAX_PAPERS_PER_TRACK = MAX_PAPERS_PER_RUN

#: Acquisition attempts are bounded per track. Both queues can borrow idle capacity. Technical failures retain the
#: existing cooldown and retry limit, so an unavailable paper cannot block the queue.
MAX_ACQUISITION_WALK = 2 * MAX_PAPERS_PER_DAY

#: Per-UTC-day ceiling on *known* OpenRouter spend, in USD, shared by every rerun. A maximum,
#: not a target. $1.00 until 2026-12-11, $1.50 with the 150-attempt limit, then $3.00 with
#: the 300-attempt limit.
DEFAULT_OPENROUTER_RUN_CEILING_USD = 3.00
OPENROUTER_CEILING_ENV = "PAPER_SCOUT_OPENROUTER_RUN_CEILING_USD"

#: Expected OpenRouter cost of one paper's adjudication, reserved *before* the calls are
#: made. Batch 6 measured $0.29777891 across ten papers, or $0.0297779 each; this is
#: rounded up and allows for the bounded adjudicator retry.
#:
#: Operational runs recheck this headroom before each OpenRouter dispatch,
#: including retries, against the submitted provider price limits.
#: OpenRouter may finish an in-flight request whose actual price exceeds the
#: projection. The private daily reservation prevents reruns from resetting it.
#:
#: The paper limit is a maximum, not promised throughput: the spending ceiling can
#: stop the run sooner. Actual priced receipts determine the next reservation.
ESTIMATED_OPENROUTER_USD_PER_PAPER = 0.05


@dataclass(frozen=True)
class RolePreflight:
    role: str
    provider: str
    model: str
    credential_env: tuple[str, ...]
    present: bool

    def to_dict(self) -> dict:
        return {"role": self.role, "provider": self.provider, "model": self.model,
                "credential_env": list(self.credential_env), "credential_present": self.present}


@dataclass(frozen=True)
class PreflightResult:
    """Whether the scientific path may run, and why not when it may not."""

    ok: bool
    reason: str
    roles: tuple[RolePreflight, ...]

    @property
    def missing_roles(self) -> tuple[str, ...]:
        return tuple(role.role for role in self.roles if not role.present)

    def to_dict(self) -> dict:
        return {"version": PREFLIGHT_VERSION, "scientific_assessment_permitted": self.ok,
                "reason": self.reason, "missing_roles": list(self.missing_roles),
                "roles": [role.to_dict() for role in self.roles]}


def credential_preflight(primary_model: str | None = None,
                         adjudicator_model: str | None = None,
                         environ: dict | None = None) -> PreflightResult:
    """Report whether both scientific roles have a usable credential.

    Presence only. The value is never read into the result, and an absent credential is
    reported by the environment-variable names that would have supplied it.
    """
    from paper_scout.promotion_gate import ADJUDICATOR_MODEL, PRIMARY_MODEL

    env = os.environ if environ is None else environ
    primary = primary_model or env.get("PAPER_SCOUT_QUALITY_LLM_MODEL") or PRIMARY_MODEL
    adjudicator = adjudicator_model or env.get("PAPER_SCOUT_QUALITY_ADJUDICATOR_MODEL") or ADJUDICATOR_MODEL

    roles: list[RolePreflight] = []
    for role, model in (("primary", primary), ("adjudicator", adjudicator)):
        provider = MODEL_PROVIDERS.get(model)
        if provider is None:
            roles.append(RolePreflight(role, "unknown", model, (), False))
            continue
        names = tuple(PROVIDERS[provider]["credential_env"])
        present = any((env.get(name, "") or "").strip() for name in names)
        roles.append(RolePreflight(role, provider, model, names, present))

    mode = (env.get("PAPER_SCOUT_LLM_PROVIDER", "auto") or "auto").lower()
    if mode in {"", "none", "off", "rules"}:
        return PreflightResult(False, "scientific_provider_disabled", tuple(roles))
    unknown = [role.role for role in roles if role.provider == "unknown"]
    if unknown:
        return PreflightResult(False, f"unknown_scientific_model_provider:{','.join(unknown)}", tuple(roles))
    missing = [role.role for role in roles if not role.present]
    if missing:
        # Both roles are required. One credential is not a usable independence gate, and
        # entering the path on a half-configured pair is what wrote the empty rows.
        return PreflightResult(False, f"missing_credential:{','.join(missing)}", tuple(roles))
    return PreflightResult(True, "credentials_present", tuple(roles))


#: Reasons from RunBudget.may_assess that end the whole run rather than one track.
#: Defined beside may_assess so a caller classifying a refusal cannot drift from the
#: strings it actually returns; the walk imports this rather than repeating the literals.
RUN_LEVEL_STOP_REASONS = frozenset({"provider_circuit_open", "provider_configuration_error", "provider_route_unavailable",
                                    "daily_paper_limit_reached", "provider_rate_limited", "scientific_provider_unavailable", "run_paper_limit_reached", "daily_reservation_expired", "openrouter_ceiling_reached",
                                    "openrouter_projection_exceeds_ceiling", "unknown_model_cost",
                                    "provider_daily_usage_unavailable"})
#: Reasons that end only the track they were raised for.
TRACK_LEVEL_STOP_REASONS = frozenset({"track_paper_limit_reached"})


# Only operational-assess installs a budget; archived batch replay retains its contract.
active_run_budget = ContextVar("active_run_budget", default=None)


class CostCeilingExceeded(RuntimeError):
    """Raised when the next paper would carry known spend past the per-run ceiling."""


@dataclass
class RunBudget:
    """Bounded per-run assessment and spend budget.

    Direct API charges use the persistent provider ledger. Reported OpenRouter
    charges and its server-side price caps remain independently enforced.
    """

    max_per_track: int = MAX_PAPERS_PER_TRACK
    max_per_run: int = MAX_PAPERS_PER_RUN
    openrouter_ceiling_usd: float = DEFAULT_OPENROUTER_RUN_CEILING_USD
    assessed_per_track: dict[str, int] = field(default_factory=dict)
    openrouter_spend_usd: float = 0.0
    #: Kept from the current paper for an approved experiment. Fresh Tier 1 papers see zero.
    held_usd: float = 0.0
    prior_daily_spend_usd: float = 0.0
    prior_daily_attempts: int = 0
    reservation_day: date | None = None
    gemini_input_tokens: int = 0
    gemini_output_tokens: int = 0
    gemini_calls: int = 0
    openrouter_calls: int = 0
    stopped_reason: str | None = None
    #: Re-reads the shared key's provider-reported UTC usage before each paper, so spend
    #: by other clients during a long walk still counts against the daily ceiling.
    usage_probe: Any = field(default=None, repr=False, compare=False)
    tight_route_probe: Any = field(default=None, repr=False, compare=False)
    tight_route_status: str | None = None
    tight_route_key: tuple | None = field(default=None, repr=False, compare=False)
    provider_health: ProviderHealth = field(default_factory=ProviderHealth, repr=False, compare=False)
    router_responses: dict = field(default_factory=dict, repr=False, compare=False)
    ledger: Any = field(default=None, repr=False, compare=False)
    primary_block: str | None = None
    primary_refusals: int = 0

    def record_router_response(self, call, seconds):
        """Public aggregates only. Do not retain request identifiers or response bodies."""
        name = call.get("openrouter_provider")
        # Never copy arbitrary provider response strings into public metrics.
        if name not in ("Baidu", "Wafer", "DigitalOcean", "DeepInfra", "DeepSeek", "Inworld",
                        "Alibaba", "CoreWeave", "Nebius", "Parasail", "Pearl Research"):
            name = "other" if name else "unattributed"
        row = self.router_responses.setdefault(name, dict(
            calls=0, success=0, contract_failures=0, other_failures=0,
            elapsed_ms=0, prompt_tokens=0, cached_prompt_tokens=0, completion_tokens=0,
            known_cost_usd=0.0, unpriced=0))
        row["calls"] += 1
        outcome = {"success": "success", "contract_failure": "contract_failures"}
        row[outcome.get(call.get("status"), "other_failures")] += 1
        row["elapsed_ms"] += round(seconds * 1000)
        usage = call.get("usage") or {}
        for key in ("prompt_tokens", "cached_prompt_tokens", "completion_tokens"):
            if type(usage.get(key)) is int and usage[key] >= 0:
                row[key] += usage[key]
        cost = usage.get("cost_usd")
        if type(cost) in (float, int) and math.isfinite(cost) and cost >= 0:
            row["known_cost_usd"] += cost
        else:
            row["unpriced"] += 1

    @classmethod
    def from_env(cls, environ: dict | None = None) -> "RunBudget":
        env = os.environ if environ is None else environ
        raw = (env.get(OPENROUTER_CEILING_ENV, "") or "").strip()
        if not raw:
            ceiling = DEFAULT_OPENROUTER_RUN_CEILING_USD
        else:
            try:
                ceiling = float(raw)
            except ValueError as exc:
                raise ValueError(f"{OPENROUTER_CEILING_ENV} is not a number") from exc
            if not math.isfinite(ceiling) or ceiling <= 0:
                raise ValueError(f"{OPENROUTER_CEILING_ENV} must be positive")
        return cls(openrouter_ceiling_usd=min(ceiling, DEFAULT_OPENROUTER_RUN_CEILING_USD))

    def _stop(self, reason: str) -> None:
        """Record a run-level stop, enforcing that it really is run-level.

        may_assess returns stopped_reason verbatim and the walk classifies it to decide
        whether to end the run or one track. That only holds if nothing can park a
        track-level reason here, so the invariant is checked rather than documented.
        """
        if reason in TRACK_LEVEL_STOP_REASONS:
            raise ValueError(f"track-level reason cannot stop the run: {reason}")
        self.stopped_reason = reason

    def stop_for_unknown_cost(self) -> None:
        """Do not use apparently remaining budget after an unpriced model request."""
        self._stop("unknown_model_cost")

    @property
    def total_assessed(self) -> int:
        return sum(self.assessed_per_track.values())

    @property
    def remaining_usd(self) -> float:
        return self.openrouter_ceiling_usd - self.held_usd - (self.prior_daily_spend_usd + self.openrouter_spend_usd)

    def may_assess(self, track: str) -> tuple[bool, str]:
        """Whether one more paper may be assessed on this track.

        Every refusal reason returned here appears in RUN_LEVEL_STOP_REASONS or
        TRACK_LEVEL_STOP_REASONS, which is what lets a caller tell "stop the run" from
        "this track is finished" without matching strings of its own. A stopped_reason
        recorded earlier is run-level, because it means the ceiling was already hit.
        """
        if self.stopped_reason:
            return False, self.stopped_reason
        if self.prior_daily_attempts + self.total_assessed >= MAX_PAPERS_PER_DAY:
            return False, "daily_paper_limit_reached"
        if self.total_assessed >= self.max_per_run:
            return False, "run_paper_limit_reached"
        if self.assessed_per_track.get(track, 0) >= self.max_per_track:
            return False, "track_paper_limit_reached"
        if self.remaining_usd <= 0:
            return False, "openrouter_ceiling_reached"
        return True, "within_budget"

    @staticmethod
    def openrouter_request_bound(payload):
        # Count each escaped wire byte as a token, allow for provider framing,
        # and charge the full completion limit at the submitted route prices.
        prices = payload["provider"]["max_price"]
        prompt_bound = len(json.dumps(payload, ensure_ascii=True).encode("ascii")) + 4096
        return (prompt_bound * prices["prompt"] + payload["max_tokens"] * prices["completion"]) / 1_000_000

    def check_dispatch_day(self):
        if self.reservation_day is not None and datetime.now(UTC).date() != self.reservation_day:
            self._stop("daily_reservation_expired")
            raise CostCeilingExceeded(self.stopped_reason)

    def check_openrouter_request(self, calls, payload):
        """Recheck the remaining allowance before dispatch, including a retry."""
        within_paper = 0.0
        for call in calls:
            if call["provider"] == "openrouter":
                cost = call["usage"].get("cost_usd")
                if type(cost) not in (int, float) or not math.isfinite(cost) or cost < 0:
                    self.stop_for_unknown_cost()
                    raise CostCeilingExceeded(self.stopped_reason)
                within_paper += cost
        self.check_dispatch_day()
        if round(self.remaining_usd - within_paper - ESTIMATED_OPENROUTER_USD_PER_PAPER, 12) < 0:
            self._stop("openrouter_projection_exceeds_ceiling")
        if self.stopped_reason:
            raise CostCeilingExceeded(self.stopped_reason)

        # These pinned text-only requests have two messages, a JSON schema,
        # no tools and no hidden reasoning. Count every escaped wire byte as
        # a prompt token and allow 4,096 more for provider chat framing.
        # Charge the full completion limit at the maximum permitted route rates.
        prices = payload["provider"]["max_price"]
        upper_usd = self.openrouter_request_bound(payload)
        if prices.get("request") != 0 or upper_usd > DEFAULT_OPENROUTER_RUN_CEILING_USD:
            raise CostCeilingExceeded("request_price_exceeds_daily_ceiling")
        if upper_usd > round(self.remaining_usd - within_paper, 12):
            # A shorter paper may still fit. Keep the shared walk open.
            raise CostCeilingExceeded("request_price_exceeds_remaining_budget")

    def check_tight_route(self, model, prices, *, retry, excluded=()):
        # One catalogue read per walk for the pinned DeepSeek offer. An unavailable
        # contract retry is paper-local. At the end of the allowance, avoid starting
        # a long series of new primaries whose adjudications cannot be dispatched.
        if self.tight_route_probe is None:
            return
        key = (model, tuple(sorted(prices.items())), tuple(excluded))
        if self.tight_route_status is None or self.tight_route_key != key:
            result = self.tight_route_probe(model, prices, tuple(excluded))
            self.tight_route_key = key
            self.tight_route_status = {True: "listed", False: "no_affordable_route", None: "catalogue_unavailable"}[result]
        if self.tight_route_status != "listed":
            if not retry:
                self._stop("openrouter_projection_exceeds_ceiling")
            raise CostCeilingExceeded(self.tight_route_status)
        self.check_dispatch_day()

    def refresh_provider_usage(self) -> None:
        """Count other clients' spend on a shared key that appeared since the run began.

        The provider's daily usage includes this run's own settled calls, so only the
        excess over them is attributed to earlier or concurrent use. A usage read that
        fails stops paid work rather than continuing on a stale figure.
        """
        if self.usage_probe is None:
            return
        try:
            observed, available = self.usage_probe()
            observed = float(observed)
            available = None if available is None else float(available)
            if not math.isfinite(observed) or (available is not None and not math.isfinite(available)):
                raise ValueError("non-finite provider usage")
        except (OSError, KeyError, ValueError, TypeError):
            self._stop("provider_daily_usage_unavailable")
            raise CostCeilingExceeded(self.stopped_reason)
        self.prior_daily_spend_usd = max(self.prior_daily_spend_usd, observed - self.openrouter_spend_usd)
        if available is not None:
            self.openrouter_ceiling_usd = min(self.openrouter_ceiling_usd, observed + available)

    def reserve(self, track: str, projected_usd: float | None = None) -> None:
        """Check the projected cost of the next paper before it is assessed.

        Fails closed: a projection that would carry the run past the ceiling stops the
        run rather than being attempted and reconciled afterwards. The default projection
        is the measured per-paper estimate, so a caller that does not supply one still
        gets a real pre-spend check rather than a no-op.
        """
        if projected_usd is None:
            projected_usd = ESTIMATED_OPENROUTER_USD_PER_PAPER
        if self.reservation_day is not None and datetime.now(UTC).date() != self.reservation_day:
            self._stop("daily_reservation_expired")
            raise CostCeilingExceeded(self.stopped_reason)
        allowed, reason = self.may_assess(track)
        if not allowed:
            raise CostCeilingExceeded(reason)
        self.refresh_provider_usage()
        if not math.isfinite(projected_usd) or projected_usd < 0:
            raise ValueError("projected cost cannot be negative")
        if round(self.remaining_usd - projected_usd, 12) < 0:
            self._stop("openrouter_projection_exceeds_ceiling")
            raise CostCeilingExceeded(self.stopped_reason)

    def record(self, track: str, *, openrouter_usd: float = 0.0, openrouter_calls: int = 0,
               gemini_calls: int = 0, gemini_input_tokens: int = 0,
               gemini_output_tokens: int = 0) -> None:
        """Record one completed attempt's actual usage against the budget."""
        self.assessed_per_track[track] = self.assessed_per_track.get(track, 0) + 1
        self.openrouter_spend_usd += max(0.0, float(openrouter_usd))
        self.openrouter_calls += openrouter_calls
        self.gemini_calls += gemini_calls
        self.gemini_input_tokens += gemini_input_tokens
        self.gemini_output_tokens += gemini_output_tokens
        if self.remaining_usd <= 0:
            self._stop("openrouter_ceiling_reached")

    def to_dict(self) -> dict[str, Any]:
        return {
            "version": BUDGET_VERSION,
            "max_papers_per_track": self.max_per_track,
            "max_papers_per_run": self.max_per_run,
            "papers_assessed_per_track": dict(sorted(self.assessed_per_track.items())),
            "papers_assessed_total": self.total_assessed,
            "prior_daily_attempts": self.prior_daily_attempts,
            "daily_attempt_limit": MAX_PAPERS_PER_DAY,
            "openrouter_ceiling_usd": DEFAULT_OPENROUTER_RUN_CEILING_USD,
            "openrouter_spend_usd": round(self.openrouter_spend_usd, 8),
            "reservation_day_utc": self.reservation_day.isoformat() if self.reservation_day else None,
            "openrouter_calls": self.openrouter_calls,
            "tight_route_status": self.tight_route_status,
            "primary_block": self.primary_block,
            "primary_refusals": self.primary_refusals,
            "router_responses": self.router_responses,
            "provider_health": self.provider_health.summary(),
            "gemini_calls": self.gemini_calls,
            "gemini_input_tokens": self.gemini_input_tokens,
            "gemini_output_tokens": self.gemini_output_tokens,
            "gemini_monetary_cost": "UNKNOWN",
            "stopped_reason": self.stopped_reason,
        }
