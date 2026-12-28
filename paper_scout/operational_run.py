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

from collections import Counter, defaultdict, deque
from contextlib import closing
from dataclasses import dataclass, field, replace
from calendar import monthrange
from datetime import UTC, date, datetime, timedelta
import json
import os
from itertools import groupby, islice
from pathlib import Path
import sqlite3

from paper_scout import interest_queue
from paper_scout.batch_population import identities, paper_identities, ranked_candidates, _row_identities
from paper_scout.config import ScoutConfig
from paper_scout.coverage_operations import first_discovery
from paper_scout.research import SemanticScreen
from paper_scout.trending import attended_keys, attention_gated
from paper_scout.dates import leaderboard_publication
from paper_scout.subject_tiers import classify as classify_subject, is_fresh
from paper_scout.site import _paper_to_candidate
from paper_scout.operational_eligibility import (
    OPERATIONAL_POLICY_VERSION, RETRY_POLICY, RetryState, retry_state,
)
from paper_scout.operational_preflight import (
    BUDGET_VERSION, MAX_ACQUISITION_WALK, MAX_PAPERS_PER_RUN, MAX_PAPERS_PER_TRACK,
    PREFLIGHT_VERSION, RunBudget,
)

#: v3 records the backlog/recent selection policy and complete eligible queue counts.
#: v4 adds the conditional-adjudication counts and the estimated adjudication saving.
#: v5 separates spend on completed reviews and distinguishes exhausted retries.
OPERATIONAL_RUN_VERSION = "operational-run-v5"
SELECTION_POLICY_VERSION = "research-scope-backlog-and-trending-v10"
BACKLOG_AFTER_DAYS = 7
ELIGIBLE_RELEVANCE = "relevant"
PRIORITY_TOPICS = {"Agentic AI", "Agentic memory", "Self-improving AI", "Reinforcement learning", "LLM training and reasoning"}


class ResearchScreenUnavailable(RuntimeError):
    """Unattended nominations require a completed topical screen."""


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
    relevance: int = 0
    trend: float = 0
    topics: tuple[str, ...] = ()
    fresh_priority: bool = False
    fresh_core: bool = False
    core_wait_seconds: float = 0
    #: A fresh Tier 1 paper that is still in the recent queue but missed its 48-hour
    #: slot. It keeps a core turn after every on-time core paper, oldest first.
    core_debt: bool = False
    #: Set only by the order in ``interest_queue``, which is switched off.
    lane: str = ""
    lane_chance: float | None = None
    interest: float | None = None

    def to_dict(self) -> dict:
        extra = {"lane": self.lane, "lane_chance": self.lane_chance, "interest": self.interest} if self.lane else {}
        return extra | {"canonical_id": self.canonical_id, "track": self.track, "rank": self.rank,
                "title": self.title, "queue": self.queue, "relevance": self.relevance, "trend": self.trend,
                "screen_topics": list(self.topics), "fresh_priority": self.fresh_priority,
                "fresh_core": self.fresh_core, "core_wait_seconds": self.core_wait_seconds,
                "core_debt": self.core_debt,
                "selection": self.retry.to_dict()}


def _priority(candidate):
    return (candidate.retry.reason != "adjudication_deferred",
            not PRIORITY_TOPICS.intersection(candidate.topics), -int(candidate.relevance // 10),
            -candidate.trend, -candidate.relevance, candidate.rank)


def _priority_order(candidates):
    """Serve deferred reviews, then interleave earliest Tier 1 deadlines and ordinary peers.

    One in three non-deferred nominations prefers fresh core work. A second
    prefers it after a day's wait. Vacancies flow both ways. Recompute from
    the same discovery clock at each selection pass, even after truncation.
    Overdue fresh core work (``core_debt``) follows every on-time core paper in
    the same core turns, longest wait first, until it is assessed or leaves the
    recent queue. Before this, a Tier 1 paper missing its 48 hours fell back to
    ordinary relevance order, which a budget-limited walk rarely reached.
    """
    ranked = sorted(candidates, key=_priority)
    pending = []
    ordinary = []
    core = []
    debt = []
    for c in ranked:
        if c.retry.reason == "adjudication_deferred":
            pending.append(c)
        elif c.fresh_core:
            core.append(c)
        elif c.core_debt:
            debt.append(c)
        else:
            ordinary.append(c)
    if not core and not debt:
        return pending + _ordinary_order(ordinary)
    urgent = deque(sorted(core, key=lambda c: -c.core_wait_seconds)
                   + sorted(debt, key=lambda c: -c.core_wait_seconds))
    peers = deque(_ordinary_order(ordinary))
    result = []
    while urgent and peers:
        slot = len(result) % 3
        prefer = slot == 0 or (slot == 1 and urgent[0].core_wait_seconds >= 86400)
        result.append((urgent if prefer else peers).popleft())
    return pending + result + list(urgent) + list(peers)


def _ordinary_order(ranked):
    """Retain the v8 fresh preference within each ordinary relevance band."""
    ordered = []
    for _, peers in groupby(ranked, key=lambda c: _priority(c)[:3]):
        fresh, other = deque(), deque()
        for index, candidate in enumerate(peers):
            (fresh if candidate.fresh_priority else other).append((index, candidate))
        older = 0
        while fresh or other:
            if fresh and (not other or older >= 2 or fresh[0][0] < other[0][0]):
                ordered.append(fresh.popleft()[1])
                older = 0
            else:
                ordered.append(other.popleft()[1])
                older += 1
    return ordered


def _within_48_hours(first_seen, now):
    stamp = first_discovery([first_seen])
    if not stamp or now.tzinfo is None:
        return False
    return timedelta(0) <= now - datetime.fromisoformat(stamp) <= timedelta(hours=48)


def _precise_past(first_seen, now):
    stamp = first_discovery([first_seen])
    return bool(stamp) and now.tzinfo is not None and datetime.fromisoformat(stamp) <= now


def _without_fresh_priority(observations, now, first_by_alias=None, components=None, window=None):
    """Propagate the earliest UTC sighting and any uncertainty across active aliases.

    ``window`` decides which sightings keep an alias group eligible; by default a
    precise sighting within the last 48 hours.
    """
    window = window or _within_48_hours
    neighbors = defaultdict(set)
    blocked = set()
    observed = {}
    for aliases, first_seen in observations:
        if not aliases:
            continue
        if not window(first_seen, now):
            blocked.update(aliases)
        else:
            stamp = datetime.fromisoformat(first_discovery([first_seen]))
            observed[aliases[0]] = min(stamp, observed.get(aliases[0], stamp))
        neighbors[aliases[0]].update(aliases[1:])
        for alias in aliases[1:]:
            neighbors[alias].add(aliases[0])
    for seed in tuple(neighbors):
        if seed not in neighbors:
            continue
        remaining = [seed]
        group = set()
        while remaining:
            key = remaining.pop()
            if key not in group:
                group.add(key)
                remaining.extend(neighbors.pop(key))
        if components is not None:
            components.update(dict.fromkeys(group, tuple(sorted(group))))
        if not blocked.isdisjoint(group):
            blocked.update(group)
        elif first_by_alias is not None:
            earliest = min(observed[k] for k in group if k in observed)
            first_by_alias.update(dict.fromkeys(group, earliest))
    return blocked


def _attended(path) -> set[str]:
    if not Path(path).exists():
        return set()
    with closing(sqlite3.connect(path)) as db:
        return attended_keys(db)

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
            from paper_scout.promotion_protocol import DUAL_PROMOTION_GATE_VERSIONS
            from paper_scout.quality_models import QualityAssessment
            if (payload.get("quality_gate_version") in DUAL_PROMOTION_GATE_VERSIONS
                    and (payload.get("execution") or {}).get("outcome") == "success"):
                try:
                    valid = QualityAssessment.from_dict(payload)
                    if valid.canonical_id != row["canonical_id"]:
                        raise ValueError("receipt owner differs")
                except (ValueError, KeyError, TypeError):
                    payload = {"assessed_at": payload.get("assessed_at"), "execution": {"outcome": "integrity_failure"}}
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
    outside_reviewed_ids: int = 0
    scope_deferred: int = 0
    candidates: list[OperationalCandidate] = field(default_factory=list)
    #: Filled in by the caller after the walk: candidates tried and rejected by
    #: acquisition or the coverage gate before any model was contacted.
    skipped_before_model: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"ranked": self.ranked, "high_relevance": self.high_relevance,
                "suppressed": self.suppressed,
                "eligible": self.eligible, "backlog_eligible": self.backlog_eligible,
                "outside_reviewed_ids": self.outside_reviewed_ids,
                "scope_deferred": self.scope_deferred,
                "completed_scientific_assessment": self.already_assessed,
                "retry_blocked": self.retry_blocked,
                "nominated": [c.to_dict() for c in self.candidates],
                "skipped_before_model": self.skipped_before_model}


def select_operational_candidates(configs: dict[str, ScoutConfig], build_time: str,
                                  budget: RunBudget | None = None,
                                  now: datetime | None = None,
                                  assessment_sources: dict[str, Path] | None = None,
                                  walk_limit: int = MAX_ACQUISITION_WALK,
                                  reviewed_ids: frozenset[str] | None = None,
                                  publication: dict | None = None,
                                  screen_automatic: bool = False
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

    Idle tracks leave the entire shared assessment pool available to other tracks.
    """
    budget = budget or RunBudget()
    now = now or datetime.now(UTC)

    sources = assessment_sources or {track: Path(config.sqlite_path)
                                     for track, config in configs.items()}
    from paper_scout.daily_budget import assessment_claims, missing_receipt_aliases
    gaps = missing_receipt_aliases(sources["agent_memory"]) if "agent_memory" in sources else set()
    blocked, claimed = assessment_claims(sources["agent_memory"], os.getenv("PAPER_SCOUT_DAILY_RESERVATION"),
                                         now.date()) if "agent_memory" in sources else (set(), None)
    stored: dict[str, list[dict]] = {}
    pending = set()
    for source, path in sources.items():
        for canonical_id, payloads in _stored_assessments(Path(path)).items():
            stored.setdefault(canonical_id, []).extend(payloads)
            latest = max(enumerate(payloads), key=lambda item: (item[1].get("assessed_at") or "", item[0]))[1]
            if (latest.get("execution") or {}).get("outcome") == "adjudication_deferred":
                pending.add((source, canonical_id))
    # Discovery can merge an arXiv record into its DOI or OpenAlex alias. Keep the
    # original receipts intact, but match their identifiers to the current paper.
    # Stable row indexes prevent one receipt matching several aliases from counting as
    # several technical attempts.
    suppressed = set().union(*(_suppressed(Path(path)) for path in sources.values()))
    aliases_by_key = {key: set(identities(key)) for key in stored.keys() | suppressed}
    # Resolve historical keys against the identifiers in their own bibliographic rows.
    automatic = screen_automatic and reviewed_ids is None
    observations = []
    for source, path in sources.items():
        if not Path(path).exists() or not (aliases_by_key or automatic):
            continue
        with closing(sqlite3.connect(path)) as db:
            db.row_factory = sqlite3.Row
            if db.execute("SELECT 1 FROM sqlite_master WHERE name='papers'").fetchone():
                measure = automatic and source in configs
                fields = "canonical_key,title,doi,arxiv_id,openalex_id,semantic_scholar_id,url"
                if measure:
                    has_date = any(col[1] == "first_seen_at" for col in db.execute("PRAGMA table_info(papers)"))
                    fields += ",first_seen_at" if has_date else ",NULL AS first_seen_at"
                for row in db.execute(f"SELECT {fields} FROM papers"):
                    known = row["canonical_key"] in aliases_by_key
                    if not known and not measure:
                        continue
                    identifiers = _row_identities(row)
                    if known:
                        aliases_by_key[row["canonical_key"]].update(identifiers)
                    if measure:
                        observations.append((identifiers, row["first_seen_at"]))
    # Include bridges even when the middle record cannot enter a walk.
    ranked_by_track = {t: list(ranked_candidates(config, build_time)[0]) for t, config in configs.items()}
    def own_identities(paper):
        direct = paper_identities(paper)
        original = getattr(paper, "feed_identities", ())
        if automatic and original:
            # Dashboard title merges may donate bibliographic fields.
            return tuple(sorted(set(original).union(k for k in direct if k.startswith("title:"))))
        return direct

    if automatic:
        observations.extend((own_identities(p), p.first_seen_at)
                            for papers in ranked_by_track.values() for p in papers)
    first_by_alias, components, earliest_by_alias = {}, {}, {}
    no_boost = _without_fresh_priority(observations, now)
    # Overdue core priority tolerates age but not an imprecise or future sighting on any alias.
    uncertain = _without_fresh_priority(observations, now, window=_precise_past)
    # A title can conservatively withhold a boost, never grant one. Keep
    # positive transfers and walk deduplication on bibliographic keys.
    strong = [(tuple(k for k in keys if not k.startswith("title:")), stamp)
              for keys, stamp in observations]
    _without_fresh_priority(strong, now, first_by_alias, components)
    # Whether a paper is overdue, and how long it has waited, belongs to its whole alias
    # group, never to whichever copy a track happens to walk first.
    _without_fresh_priority(strong, now, earliest_by_alias, window=_precise_past)
    history: dict[str, dict[int, dict]] = {}
    row_index = 0
    for canonical_id, payloads in stored.items():
        for payload in payloads:
            for alias in aliases_by_key[canonical_id]:
                history.setdefault(alias, {})[row_index] = payload
            row_index += 1
    suppressed_aliases = {alias for key in suppressed for alias in aliases_by_key[key]}

    selected: list[OperationalCandidate] = []
    summaries: dict[str, TrackSelection] = {}
    day = date.fromisoformat(build_time[:10])
    cutoff = day - timedelta(days=BACKLOG_AFTER_DAYS)
    track_order = sorted(configs)
    if track_order:
        offset = day.toordinal() % len(track_order)
        track_order = track_order[offset:] + track_order[:offset]
    queues: dict[tuple[str, str], list[OperationalCandidate]] = {}
    admitted = set()
    eligible_by_track = {}
    urgent = {}
    limit = max(0, walk_limit) if budget.max_per_track > 0 and budget.max_per_run > 0 else 0
    screen = None

    def calendar_day(value):
        # A partial date proves age only once its latest possible day is old.
        try:
            if value and len(value) == 4:
                return date(int(value), 12, 31)
            if value and len(value) == 7:
                first = date.fromisoformat(value + "-01")
                return first.replace(day=monthrange(first.year, first.month)[1])
            return date.fromisoformat((value or "")[:10])
        except ValueError:
            return None

    for track in track_order:
        summary = TrackSelection(track)
        summaries[track] = summary
        papers = ranked_by_track[track]
        summary.ranked = len(papers)
        ranked = [p for p in papers if p.decision == ELIGIBLE_RELEVANCE]
        summary.high_relevance = len(ranked)
        attended = None
        eligible = []
        for rank, paper in enumerate(ranked, start=1):
            direct = own_identities(paper)
            group = components.get(direct[0], direct) if direct else direct
            aliases = tuple(sorted(set(direct).union(group)))
            key = (track, paper.canonical_id)
            if suppressed_aliases.intersection(aliases):
                if publication is not None:
                    publication[key] = {"suppressed": True}
                summary.suppressed += 1
                continue
            prior = {index: payload for alias in aliases
                     for index, payload in history.get(alias, {}).items()}
            state = retry_state(paper.canonical_id, prior.values(), now=now)
            if publication is not None:
                publication[key] = {"retry": state.reason, "outcome": state.last_outcome}
            if state.completed:
                summary.already_assessed += 1
                continue
            if state.reason == "adjudication_deferred" and key not in pending:
                # The receipt is bound to the owning track and canonical key.
                # An alias in a second store would start a fresh Gemini request.
                continue
            if not state.eligible:
                summary.retry_blocked += 1
                continue
            if gaps.intersection(aliases):
                if publication is not None:
                    publication[key]["retry"] = "missing_paid_receipt"
                summary.retry_blocked += 1
                continue
            if blocked.intersection(aliases):
                if publication is not None:
                    publication[key]["retry"] = "interrupted_batch"
                summary.retry_blocked += 1
                continue
            if claimed is not None and not claimed.intersection(direct):
                continue
            published = min(calendar_day(getattr(paper, "original_publication", None)) or day,
                            calendar_day(getattr(paper, "published_date", None)) or day)
            seen = calendar_day(paper.first_seen_at) or day
            # A February manuscript first retrieved in December belongs to history.
            # Its seniority starts at discovery so new imports cannot jump the line.
            historical = min(seen, published) <= cutoff and state.reason != "adjudication_deferred"
            summary.eligible += 1
            summary.backlog_eligible += historical
            if reviewed_ids is not None and paper.canonical_id not in reviewed_ids:
                summary.outside_reviewed_ids += 1
                continue
            relevance, topics = paper.score, ()
            if automatic:
                try:
                    if screen is None:
                        screen = SemanticScreen()
                    match = screen.classify(_paper_to_candidate(paper))
                    if match.decision == "maybe":
                        # The same attention gate that admitted the paper keeps it eligible.
                        if attended is None:
                            attended = _attended(configs[track].sqlite_path)
                        if attended.intersection(direct) or paper.canonical_id in attended:
                            match = attention_gated(match)
                except Exception as exc:
                    raise ResearchScreenUnavailable("Could not complete the topical screen") from exc
                if match.decision != ELIGIBLE_RELEVANCE:
                    summary.scope_deferred += 1
                    continue
                relevance, topics = match.score, tuple(match.tags)
            if publication is not None:
                publication[key].update(queued=True, topics=topics)
            boostable = automatic and state.reason != "adjudication_deferred"
            timely = boostable and not no_boost.intersection(aliases) and _within_48_hours(paper.first_seen_at, now)
            wait = 0
            core = False
            debt = False

            def earliest(first_seen):
                local = datetime.fromisoformat(first_discovery([paper.first_seen_at]))
                return min([local, *(first_seen[k] for k in aliases if k in first_seen)])

            def fresh_tier1(discovery):
                # Use Radar's original publication day, not the revision or import date.
                original = leaderboard_publication(
                    [getattr(paper, "original_publication", None)],
                    [key.removeprefix("canonical:") for key in aliases])
                if is_fresh({"published": original}, discovery.date()):
                    tags = set(topics).union(getattr(paper, "research_topics", ()) or ())
                    if classify_subject(paper.title, getattr(paper, "abstract_summary", ""), tags)["tier"] == 1:
                        return discovery
                return None

            if timely:
                discovery = fresh_tier1(earliest(first_by_alias))
                core = discovery is not None
                if core:
                    wait = (now - discovery).total_seconds()
            elif (boostable and not historical and not uncertain.intersection(aliases)
                  and _precise_past(paper.first_seen_at, now)
                  and now - earliest(earliest_by_alias) > timedelta(hours=48)):
                # Missed its 48 hours: no deadline-pool entry and no alias reservation,
                # only an ordering preference among the papers already eligible here.
                discovery = fresh_tier1(earliest(earliest_by_alias))
                debt = discovery is not None
                if debt:
                    wait = (now - discovery).total_seconds()
            # Register the complete deadline pool BEFORE applying any track or
            # acquisition limit. Discovery runs this same eligibility pass even
            # when no paid walk will follow. The pool cannot grant eligibility.
            if core and publication is not None:
                publication[key]["deadline_nomination"] = True
            core = core and not historical
            fresh = timely and not historical and relevance >= 90
            candidate = OperationalCandidate(paper.canonical_id, track, rank, paper.title, state,
                                             identities=aliases, relevance=relevance, topics=topics,
                                             fresh_priority=fresh,
                                             fresh_core=core, core_wait_seconds=wait, core_debt=debt,
                                             queue="backlog" if historical else "recent")
            eligible.append((seen, candidate))
            if candidate.fresh_core:
                urgent[group] = wait
        eligible_by_track[track] = eligible

    if automatic and interest_queue.enabled(now.date()):
        try:
            selected = _interest_order(eligible_by_track, track_order, components, urgent, sources["agent_memory"],
                                       now.date(), limit, budget.prior_daily_attempts)
        except Exception as exc:  # An order must never cost the day its reviews.
            print(f"::warning::The order by reading score failed ({type(exc).__name__}: {exc}). The current order is used.")
        else:
            for candidate in selected:
                summaries[candidate.track].candidates.append(candidate)
            if publication is not None:
                for track, eligible in eligible_by_track.items():
                    for _, c in eligible:
                        publication[track, c.canonical_id]["queue"] = c.queue
            return selected, summaries

    for track in track_order:
        # A core match on another eligible copy carries across aliases. An
        # overflowing track must not take away the other copy's paid turn.
        def component(c):
            return components.get(c.identities[0], c.identities) if c.identities else ()

        eligible = [(seen, replace(c, fresh_core=True, core_wait_seconds=urgent[component(c)])
                     if c.queue == "recent" and component(c) in urgent else c)
                    for seen, c in eligible_by_track[track]]
        # Give pending second reviews a turn in the priority lane. A long deferred
        # manuscript at the tail could otherwise always encounter a depleted budget.
        backlog = sorted((item for item in eligible if item[1].queue == "backlog"),
                         key=lambda item: (item[0], _priority(item[1]), item[1].canonical_id))
        recent = [c for _, c in eligible if c.queue == "recent"]
        path = Path(configs[track].sqlite_path)
        trends = {}
        if path.exists() and eligible:
            from paper_scout.trending import trending_scores
            with closing(sqlite3.connect(path)) as db:
                trends = trending_scores(db, day)
        # Keep the oldest paper in the fairness lane. Fresh attention can also
        # bring an older discovery into contention for the other paid turns.
        priority_pool = recent + [replace(c, queue="trending") for _, c in backlog[1:]
                                  if trends.get(c.canonical_id, {}).get("score", 0) > 0]
        priority_pool = [replace(c, trend=trends.get(c.canonical_id, {}).get("score", 0)) for c in priority_pool]
        complete_pool = priority_pool
        priority_pool = _priority_order(priority_pool)
        if publication is not None:
            # Publish the entire eligible population, including those outside the walk.
            for _, c in backlog:
                publication[track, c.canonical_id]["queue"] = "backlog"
            for c in complete_pool:
                publication[track, c.canonical_id]["queue"] = c.queue
        if automatic:
            # When conflicting publication dates put a second copy in
            # history, reserve the turn for its timely recent owner.
            priority_pool = [c for c in priority_pool if c.fresh_core or component(c) not in urgent]
            backlog = [(seen,c) for seen,c in backlog if component(c) not in urgent]
            # Resolve alias chains before the cap. Only an actual nomination
            # consumes the component, so overflow can use a later track.
            def unique(items):
                taken = admitted.copy()
                for item in items:
                    c = item[1] if isinstance(item, tuple) else item
                    if taken.isdisjoint(component(c)):
                        taken.update(component(c))
                        yield item

            priority_pool = list(unique(priority_pool))
            backlog = list(unique(backlog))
        take_priority = max(3 * limit // 4, limit - len(backlog))
        nominees = priority_pool[:take_priority]
        nominated = {c.canonical_id for c in nominees}
        active = set().union(*(component(c) for c in nominees)) if automatic else set()
        oldest = [c for _, c in backlog if c.canonical_id not in nominated and active.isdisjoint(component(c))]
        oldest = oldest[:limit - len(nominees)]
        if publication is not None:
            for c in oldest:
                publication[track, c.canonical_id]["queue"] = "backlog"
        # Old trending nominees overlap the backlog. Use any spare acquisition
        # capacity for further recent discoveries, without duplicating a paper.
        nominated.update(c.canonical_id for c in oldest)
        if automatic:
            for c in oldest:
                active.update(component(c))
        extra = (c for c in priority_pool[take_priority:]
                 if c.canonical_id not in nominated and active.isdisjoint(component(c)))
        queues[track, "recent"] = nominees + list(islice(extra, limit - len(oldest) - len(nominees)))
        if automatic:
            for c in queues[track, "recent"] + oldest:
                admitted.update(component(c))
        queues[track, "backlog"] = oldest

    # Backlog rotates across tracks by day. Within each track it stays oldest first.
    for index in range(limit):
        for track in track_order:
            backlog = queues[track, "backlog"]
            if index < len(backlog):
                selected.append(backlog[index])
    recent = [c for track in track_order for c in queues[track, "recent"]]
    selected.extend(_priority_order(recent))
    for candidate in selected:
        summaries[candidate.track].candidates.append(candidate)
    return selected, summaries


def _interest_order(eligible_by_track, track_order, components, urgent, scores_path, day, limit, start):
    """The same eligible papers in the order of ``interest_queue``, each manuscript once, ``limit`` per track."""
    def component(c):
        return components.get(c.identities[0], c.identities) if c.identities else (c.canonical_id,)

    pool, waited = [], {}
    for track in track_order:
        for seen, c in eligible_by_track[track]:
            if c.queue == "recent" and component(c) in urgent:
                c = replace(c, fresh_core=True, core_wait_seconds=urgent[component(c)])
            pool.append(c)
            waited[c.canonical_id] = min(seen, waited.get(c.canonical_id, seen))
    # Of several copies the one with a paid first review or a deadline keeps the turn.
    pool.sort(key=lambda c: (c.retry.reason != "adjudication_deferred", not c.fresh_core, not c.core_debt))
    taken, once = set(), []
    for c in pool:
        if taken.isdisjoint(component(c)):
            taken.update(component(c))
            once.append(c)

    def early(c):
        return c.retry.reason == "adjudication_deferred" or c.fresh_core or c.core_debt

    first = [replace(c, lane="second review" if c.retry.reason == "adjudication_deferred" else "fresh Tier 1")
             for c in _priority_order([c for c in once if early(c)])]
    result, count = [], Counter()
    for c in interest_queue.arrange(first, [c for c in once if not early(c)], interest_queue.totals(scores_path),
                                    waited, day, start):
        if count[c.track] < limit:
            count[c.track] += 1
            result.append(c)
    return result


def audit_history(paths) -> dict:
    """Every stored audit of a primary uncertain judgment, across runs and tracks.

    An audit disagreement is the adjudicator passing a manuscript the primary did not.
    Its rate over the reproducible sample estimates how often the primary withholds
    papers the adjudicator would promote, which no single run is large enough to show.
    Rows are counted from their stored plans; the receipts themselves are checked by
    the stored-assessment check, not here.
    """
    from paper_scout.promotion_protocol import CONDITIONAL_GATE_VERSIONS
    totals = {"primary_uncertain_completed": 0, "audit_selected": 0, "audits_completed": 0,
              "audit_disagreements": 0, "required_adjudications": 0, "adjudicator_vetoes": 0}
    seen: set[tuple[str, str]] = set()
    for path in paths:
        if not Path(path).exists():
            continue
        with closing(sqlite3.connect(path)) as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table'"
                              " AND name='paper_quality_assessments'").fetchone():
                continue
            for canonical_id, raw in db.execute("SELECT canonical_id, payload_json FROM paper_quality_assessments"):
                try:
                    payload = json.loads(raw)
                except (TypeError, ValueError):
                    continue
                execution = payload.get("execution") or {}
                plan = execution.get("adjudication")
                if (payload.get("quality_gate_version") not in CONDITIONAL_GATE_VERSIONS
                        or execution.get("outcome") != "success" or not isinstance(plan, dict)):
                    continue
                key = (str(canonical_id), str(execution.get("run_id")))
                if key in seen:
                    continue
                seen.add(key)
                if plan.get("mode") == "required":
                    totals["required_adjudications"] += 1
                    totals["adjudicator_vetoes"] += bool(plan.get("disagreement"))
                    continue
                if (execution.get("primary") or {}).get("decision") != "uncertain":
                    continue
                totals["primary_uncertain_completed"] += 1
                totals["audit_selected"] += bool((plan.get("audit_sample") or {}).get("audited"))
                if plan.get("mode") == "audit":
                    totals["audits_completed"] += 1
                    totals["audit_disagreements"] += bool(plan.get("disagreement"))
    totals["audit_disagreement_rate"] = _rate(totals["audit_disagreements"], totals["audits_completed"])
    return totals


def _rate(part: int, whole: int) -> float | None:
    return round(part / whole, 4) if whole else None


@dataclass
class OperationalMetrics:
    """Everything one scheduled run should report, in one serializable record."""

    started_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    papers_discovered: int = 0
    high_relevance_candidates: int = 0
    assessment_candidates: int = 0
    papers_attempted: int = 0
    queue_attempts: dict[str, int] = field(default_factory=lambda: {"recent": 0, "trending": 0, "backlog": 0})
    #: Empty unless the order by reading score is on.
    lane_attempts: Counter = field(default_factory=Counter)
    queue_results: dict = field(default_factory=lambda: {
        lane: dict(walked=0, completed=0, promoted=0, known_openrouter_usd=0.0)
        for lane in ("recent", "trending", "backlog")})
    papers_walked: int = 0
    skipped_before_model: int = 0
    nominees_missing_from_store: int = 0
    nominees_not_walked: int = 0
    papers_successfully_assessed: int = 0
    promoted: int = 0
    non_promoted: int = 0
    technical_failures: int = 0
    retry_eligible_failures: int = 0
    retries_exhausted: int = 0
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
    route_rejections: int = 0
    priced_adjudications: int = 0
    completed_adjudication_cost_usd: float = 0.0
    unattributed_calls: int = 0
    #: Conditional adjudication (dual-promotion-v5). A primary assessment is a valid
    #: Gemini judgment made in this run; a resumed adjudication reuses an earlier one.
    primary_assessments: int = 0
    primary_passes: int = 0
    primary_uncertain: int = 0
    primary_only_assessments: int = 0
    dual_model_assessments: int = 0
    required_adjudications: int = 0
    audit_adjudications: int = 0
    audit_disagreements: int = 0
    adjudicator_vetoes: int = 0
    adjudications_deferred: int = 0
    adjudication_resumption_attempts: int = 0
    adjudications_resumed: int = 0
    preflight: dict = field(default_factory=dict)
    budget: dict = field(default_factory=dict)
    tracks: dict = field(default_factory=dict)

    def adjudication_summary(self) -> dict:
        """What conditional adjudication did, and what it saved against always adjudicating.

        The saving is an estimate: every primary-only assessment would have needed one
        adjudication, priced at this run's mean cost per completed adjudication. It is
        None when this run completed no priced adjudication to take a mean from.
        """
        mean = (self.completed_adjudication_cost_usd / self.priced_adjudications
                if self.priced_adjudications else None)
        return {
            "policy": "conditional-adjudication-v1",
            "primary_assessments": self.primary_assessments,
            "primary_passes": self.primary_passes,
            "primary_uncertain": self.primary_uncertain,
            "primary_pass_rate": _rate(self.primary_passes, self.primary_assessments),
            "primary_only_assessments": self.primary_only_assessments,
            "dual_model_assessments": self.dual_model_assessments,
            "required_adjudications": self.required_adjudications,
            "audit_adjudications": self.audit_adjudications,
            "audit_disagreements": self.audit_disagreements,
            "audit_disagreement_rate": _rate(self.audit_disagreements, self.audit_adjudications),
            "adjudicator_vetoes": self.adjudicator_vetoes,
            "adjudications_deferred": self.adjudications_deferred,
            "adjudication_resumption_attempts": self.adjudication_resumption_attempts,
            "adjudications_resumed": self.adjudications_resumed,
            "priced_adjudications": self.priced_adjudications,
            "completed_adjudication_spend_usd": round(self.completed_adjudication_cost_usd, 8),
            "mean_adjudication_cost_usd": round(mean, 8) if mean is not None else None,
            "estimated_unconditional_extra_usd": (round(mean * self.primary_only_assessments, 8)
                                                  if mean is not None else None),
        }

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
                "attempts_by_queue": dict(self.queue_attempts),
                **({"attempts_by_lane": dict(self.lane_attempts)} if self.lane_attempts else {}),
                "results_by_queue": self.queue_results,
                "skipped_before_model": self.skipped_before_model,
                "nominees_missing_from_store": self.nominees_missing_from_store,
                "nominees_not_walked": self.nominees_not_walked,
                "papers_successfully_assessed": self.papers_successfully_assessed,
                "promoted": self.promoted,
                "non_promoted": self.non_promoted,
                "technical_failures": self.technical_failures,
                "retry_eligible_failures": self.retry_eligible_failures,
                "retries_exhausted": self.retries_exhausted,
                "unavailable_manuscripts": self.unavailable_manuscripts,
                "coverage_failures": self.coverage_failures,
                # Tracks, not papers; zero when the run-level preflight stopped the run
                # before the walk began. See OperationalMetrics.credential_skipped.
                "credential_skipped_without_row_tracks": self.credential_skipped,
            },
            "adjudication": self.adjudication_summary(),
            "cost": {
                "gemini_calls": self.gemini_calls,
                "gemini_input_tokens": self.gemini_input_tokens,
                "gemini_output_tokens": self.gemini_output_tokens,
                "gemini_monetary_cost": "UNKNOWN",
                "deepseek_calls": self.deepseek_calls,
                "deepseek_input_tokens": self.deepseek_input_tokens,
                "deepseek_output_tokens": self.deepseek_output_tokens,
                "deepseek_cost_usd": round(self.deepseek_cost_usd, 8),
                # Calls the provider did not price, and calls whose provider could not be
                # attributed. Both mean the money figure above is a lower bound.
                "unknown_cost_calls": self.unknown_cost_calls,
                "route_rejections_before_inference": self.route_rejections,
                "unattributed_calls": self.unattributed_calls,
            },
            "preflight": self.preflight,
            "budget": self.budget,
        }
