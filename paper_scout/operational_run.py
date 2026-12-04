"""Daily operational candidate selection and the run record it leaves behind.

Ordinary daily operation does not use the batch-manifest experiment structure: there is
no frozen roster, no pinned build time and no population digest to commit to. What it
does keep is enough provenance to reconstruct, later, why each paper was selected — the
rank it held, the policy versions in force, the retry state that made it eligible, and
what the budget allowed at the moment it was chosen.

Selection is the canonical deterministic eligibility logic, in one place:

    high relevance
    AND not suppressed
    AND no completed scientific assessment
    AND retry-eligible under the bounded operational policy
    AND within the per-track and per-run paper budget

Manuscript retrievability and the coverage gate are deliberately *not* evaluated here.
They require network acquisition, they are already enforced inside the promotion gate, and
a candidate that fails them is a technical outcome rather than a selection error.

So this module nominates rather than decides. It offers each track several candidates in
rank order, and the caller walks them until one actually reaches a model. That split
matters because the head of the ranking is dominated by records with no retrievable
manuscript: taking only the top candidate reached a model zero times in four attempts
across two production runs. The assessment bound is unchanged and is enforced during the
walk, against papers that actually contact a model.
"""
from __future__ import annotations

from contextlib import closing
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
import json
from pathlib import Path
import sqlite3

from paper_scout.batch_population import identities, paper_identities, ranked_candidates
from paper_scout.config import ScoutConfig
from paper_scout.operational_eligibility import (
    OPERATIONAL_POLICY_VERSION, RETRY_POLICY, RetryState, retry_state,
)
from paper_scout.operational_preflight import (
    BUDGET_VERSION, MAX_ACQUISITION_WALK, MAX_PAPERS_PER_RUN, MAX_PAPERS_PER_TRACK,
    PREFLIGHT_VERSION, RunBudget,
)

#: v3 records the backlog/recent selection policy and complete eligible queue counts.
OPERATIONAL_RUN_VERSION = "operational-run-v3"
SELECTION_POLICY_VERSION = "backlog-and-trending-v3"
BACKLOG_AFTER_DAYS = 7
ELIGIBLE_RELEVANCE = "relevant"


@dataclass(frozen=True)
class OperationalCandidate:
    """One selected paper and the complete reason it was selected."""

    canonical_id: str
    track: str
    rank: int
    title: str
    retry: RetryState
    queue: str = "recent"
    identities: tuple[str, ...] = ()

    def to_dict(self) -> dict:
        return {"canonical_id": self.canonical_id, "track": self.track, "rank": self.rank,
                "title": self.title, "queue": self.queue, "selection": self.retry.to_dict()}


def _stored_assessments(path: Path) -> dict[str, list[dict]]:
    """Every stored assessment payload for one track, grouped by canonical id."""
    if not Path(path).exists():
        return {}
    grouped: dict[str, list[dict]] = {}
    with closing(sqlite3.connect(path)) as db:
        db.row_factory = sqlite3.Row
        exists = db.execute("SELECT 1 FROM sqlite_master WHERE type='table'"
                            " AND name='paper_quality_assessments'").fetchone()
        if not exists:
            return {}
        for row in db.execute("SELECT canonical_id, payload_json"
                              " FROM paper_quality_assessments ORDER BY id"):
            try:
                payload = json.loads(row["payload_json"])
            except (TypeError, ValueError):
                payload = {}
            grouped.setdefault(str(row["canonical_id"]), []).append(payload)
    return grouped


def _suppressed(path: Path) -> set[str]:
    if not Path(path).exists():
        return set()
    with closing(sqlite3.connect(path)) as db:
        exists = db.execute("SELECT 1 FROM sqlite_master WHERE type='table'"
                            " AND name='quality_suppressions'").fetchone()
        if not exists:
            return set()
        return {str(row[0]) for row in
                db.execute("SELECT canonical_key FROM quality_suppressions WHERE active = 1")}


@dataclass
class TrackSelection:
    track: str
    ranked: int = 0
    high_relevance: int = 0
    suppressed: int = 0
    eligible: int = 0
    backlog_eligible: int = 0
    already_assessed: int = 0
    retry_blocked: int = 0
    candidates: list[OperationalCandidate] = field(default_factory=list)
    #: Filled in by the caller after the walk: candidates tried and rejected by
    #: acquisition or the coverage gate before any model was contacted.
    skipped_before_model: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"ranked": self.ranked, "high_relevance": self.high_relevance,
                "suppressed": self.suppressed,
                "eligible": self.eligible, "backlog_eligible": self.backlog_eligible,
                "completed_scientific_assessment": self.already_assessed,
                "retry_blocked": self.retry_blocked,
                "nominated": [c.to_dict() for c in self.candidates],
                "skipped_before_model": self.skipped_before_model}


def select_operational_candidates(configs: dict[str, ScoutConfig], build_time: str,
                                  budget: RunBudget | None = None,
                                  now: datetime | None = None,
                                  assessment_sources: dict[str, Path] | None = None,
                                  walk_limit: int = MAX_ACQUISITION_WALK
                                  ) -> tuple[list[OperationalCandidate], dict[str, TrackSelection]]:
    """Nominate, in rank order, the candidates each track may try this run.

    This stays pure and offline. It nominates up to ``walk_limit`` candidates per track
    rather than one, because whether a manuscript can actually be acquired is only
    knowable by fetching it, and the caller performs that walk. The assessment bound is
    unchanged and is enforced during the walk: at most ``max_per_track`` papers per track
    may reach a model, and a candidate rejected before any request is issued costs nothing
    and does not consume that slot.

    Stored assessments are read from *every* configured track, not only the track being
    selected for, because one manuscript can be discovered under more than one track and
    must not be assessed twice under two canonical ids.

    A track with nothing eligible nominates nothing. Its slot is never handed to another
    track, so the usual daily maximum stays below the per-run ceiling by design.
    """
    budget = budget or RunBudget()
    now = now or datetime.now(UTC)

    sources = assessment_sources or {track: Path(config.sqlite_path)
                                     for track, config in configs.items()}
    stored: dict[str, list[dict]] = {}
    for path in sources.values():
        for canonical_id, payloads in _stored_assessments(Path(path)).items():
            stored.setdefault(canonical_id, []).extend(payloads)
    # Discovery can merge an arXiv record into its DOI or OpenAlex alias. Keep the
    # original receipts intact, but match their identifiers to the current paper.
    # Stable row indexes prevent one receipt matching several aliases from counting as
    # several technical attempts.
    history: dict[str, dict[int, dict]] = {}
    row_index = 0
    for canonical_id, payloads in stored.items():
        for payload in payloads:
            for alias in identities(canonical_id):
                history.setdefault(alias, {})[row_index] = payload
            row_index += 1
    suppressed: set[str] = set()
    for path in sources.values():
        suppressed |= _suppressed(Path(path))
    suppressed_aliases = {alias for key in suppressed for alias in identities(key)}

    selected: list[OperationalCandidate] = []
    summaries: dict[str, TrackSelection] = {}
    day = date.fromisoformat(build_time[:10])
    cutoff = day - timedelta(days=BACKLOG_AFTER_DAYS)
    track_order = sorted(configs)
    if track_order:
        offset = day.toordinal() % len(track_order)
        track_order = track_order[offset:] + track_order[:offset]
    queues: dict[tuple[str, str], list[OperationalCandidate]] = {}
    limit = max(0, walk_limit) if budget.max_per_track > 0 and budget.max_per_run > 0 else 0

    def first_seen(paper) -> date:
        try:
            return date.fromisoformat((paper.first_seen_at or "")[:10])
        except ValueError:
            # Missing discovery dates must not manufacture queue age.
            return day

    for track in track_order:
        summary = TrackSelection(track)
        summaries[track] = summary
        papers, _ = ranked_candidates(configs[track], build_time)
        summary.ranked = len(papers)
        ranked = [p for p in papers if p.decision == ELIGIBLE_RELEVANCE]
        summary.high_relevance = len(ranked)
        eligible = []
        for rank, paper in enumerate(ranked, start=1):
            aliases = paper_identities(paper)
            if suppressed_aliases.intersection(aliases):
                summary.suppressed += 1
                continue
            prior = {index: payload for alias in aliases
                     for index, payload in history.get(alias, {}).items()}
            state = retry_state(paper.canonical_id, prior.values(), now=now)
            if state.completed:
                summary.already_assessed += 1
                continue
            if not state.eligible:
                summary.retry_blocked += 1
                continue
            candidate = OperationalCandidate(paper.canonical_id, track, rank, paper.title, state,
                                             identities=aliases)
            eligible.append((first_seen(paper), candidate))
        summary.eligible = len(eligible)
        backlog = sorted((item for item in eligible if item[0] <= cutoff),
                         key=lambda item: (item[0], item[1].rank, item[1].canonical_id))
        summary.backlog_eligible = len(backlog)
        # Half the acquisition attempts go to the oldest waiting papers. The walk
        # spends at most one assessment on this queue, leaving a slot for recent papers.
        backlog = backlog[:min((limit + 1) // 2, max(1, len(eligible) - 1))]
        backlog_ids = {candidate.canonical_id for _, candidate in backlog}
        queues[track, "backlog"] = [
            OperationalCandidate(c.canonical_id, c.track, c.rank, c.title, c.retry,
                                 "backlog", c.identities) for _, c in backlog]
        recent = [c for _, c in eligible if c.canonical_id not in backlog_ids]
        path = Path(configs[track].sqlite_path)
        if path.exists():
            from paper_scout.trending import trending_scores
            with closing(sqlite3.connect(path)) as db:
                trends = trending_scores(db, day)
            # Backlog retains its reserved oldest-first slot. Use fresh attention
            # to order remaining nominees only after scientific eligibility checks.
            recent.sort(key=lambda c: -trends.get(c.canonical_id, {}).get("score", 0))
        queues[track, "recent"] = recent[:limit - len(backlog)]

    # Give every track a turn before its next candidate. Backlog goes first; rotating
    # the first track by date shares a tight spend ceiling across all tracks over time.
    for queue in ("backlog", "recent"):
        for index in range(limit):
            for track in track_order:
                candidates = queues[track, queue]
                if index < len(candidates):
                    candidate = candidates[index]
                    selected.append(candidate)
                    summaries[track].candidates.append(candidate)
    return selected, summaries


@dataclass
class OperationalMetrics:
    """Everything one scheduled run should report, in one serializable record."""

    started_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    papers_discovered: int = 0
    high_relevance_candidates: int = 0
    assessment_candidates: int = 0
    papers_attempted: int = 0
    papers_walked: int = 0
    skipped_before_model: int = 0
    nominees_missing_from_store: int = 0
    nominees_not_walked: int = 0
    papers_successfully_assessed: int = 0
    promoted: int = 0
    non_promoted: int = 0
    technical_failures: int = 0
    retry_eligible_failures: int = 0
    unavailable_manuscripts: int = 0
    coverage_failures: int = 0
    #: Tracks whose walk hit an unusable scientific path -- a disabled quality mode or a
    #: credential pair the gate refused -- after the walk had already started. It counts
    #: tracks, not papers, because the condition is run-global. A run-level preflight
    #: failure leaves it at zero and reports nominees_not_walked instead: the walk never
    #: began, so nothing was refused during it.
    credential_skipped: int = 0
    gemini_calls: int = 0
    gemini_input_tokens: int = 0
    gemini_output_tokens: int = 0
    deepseek_calls: int = 0
    deepseek_input_tokens: int = 0
    deepseek_output_tokens: int = 0
    deepseek_cost_usd: float = 0.0
    unknown_cost_calls: int = 0
    unattributed_calls: int = 0
    state_restore_sha256: dict = field(default_factory=dict)
    state_persist_sha256: dict = field(default_factory=dict)
    pages_deployment: str = "not_attempted"
    preflight: dict = field(default_factory=dict)
    budget: dict = field(default_factory=dict)
    tracks: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "version": OPERATIONAL_RUN_VERSION,
            "policy_versions": {
                "operational_eligibility": OPERATIONAL_POLICY_VERSION,
                "credential_preflight": PREFLIGHT_VERSION,
                "operational_budget": BUDGET_VERSION,
                "selection": SELECTION_POLICY_VERSION,
            },
            "retry_policy": RETRY_POLICY,
            "limits": {"max_papers_per_track": MAX_PAPERS_PER_TRACK,
                       "max_papers_per_run": MAX_PAPERS_PER_RUN,
                       "max_acquisition_walk_per_track": MAX_ACQUISITION_WALK,
                       "backlog_after_days": BACKLOG_AFTER_DAYS},
            "started_at": self.started_at,
            "completed_at": datetime.now(UTC).isoformat(),
            "discovery": {"papers_discovered": self.papers_discovered,
                          "high_relevance_candidates": self.high_relevance_candidates},
            "selection": {"assessment_candidates": self.assessment_candidates,
                          "tracks": self.tracks},
            "assessment": {
                "papers_walked": self.papers_walked,
                "papers_attempted": self.papers_attempted,
                "skipped_before_model": self.skipped_before_model,
                "nominees_missing_from_store": self.nominees_missing_from_store,
                "nominees_not_walked": self.nominees_not_walked,
                "papers_successfully_assessed": self.papers_successfully_assessed,
                "promoted": self.promoted,
                "non_promoted": self.non_promoted,
                "technical_failures": self.technical_failures,
                "retry_eligible_failures": self.retry_eligible_failures,
                "unavailable_manuscripts": self.unavailable_manuscripts,
                "coverage_failures": self.coverage_failures,
                # Tracks, not papers; zero when the run-level preflight stopped the run
                # before the walk began. See OperationalMetrics.credential_skipped.
                "credential_skipped_without_row_tracks": self.credential_skipped,
            },
            "cost": {
                "gemini_calls": self.gemini_calls,
                "gemini_input_tokens": self.gemini_input_tokens,
                "gemini_output_tokens": self.gemini_output_tokens,
                "gemini_monetary_cost": "UNKNOWN / MSc allocation",
                "deepseek_calls": self.deepseek_calls,
                "deepseek_input_tokens": self.deepseek_input_tokens,
                "deepseek_output_tokens": self.deepseek_output_tokens,
                "deepseek_cost_usd": round(self.deepseek_cost_usd, 8),
                # Calls the provider did not price, and calls whose provider could not be
                # attributed. Both mean the money figure above is a lower bound.
                "unknown_cost_calls": self.unknown_cost_calls,
                "unattributed_calls": self.unattributed_calls,
            },
            "state": {"restore_sha256": self.state_restore_sha256,
                      "persist_sha256": self.state_persist_sha256},
            "pages_deployment": self.pages_deployment,
            "preflight": self.preflight,
            "budget": self.budget,
        }
