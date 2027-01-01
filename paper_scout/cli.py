from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
from collections.abc import Iterable
from dataclasses import replace
from datetime import UTC, date, datetime
from pathlib import Path

from paper_scout.batch_population import (
    TRACKS, build_population, population_manifest, repository_code_sha, track_configs,
    verify_manifest, write_manifest,
)
from paper_scout.config import ACTIVE_TRACKS, TRACK_CONFIG_PATHS, load_config
from paper_scout.discovery_evaluation import evaluate_discovery, write_discovery_report
from paper_scout.digest import write_digest
from paper_scout.evaluation import evaluate_relevance_examples, relevance_fixture_examples, write_relevance_report
from paper_scout.export_index import expand_reference
from paper_scout.fetchers import ArxivFetcher, OpenAlexFetcher, SemanticScholarFetcher
from paper_scout.models import ClassificationResult, PaperCandidate
from paper_scout.relevance import classify_with_rules, explain_rule_matches
from paper_scout.quality_evaluation import evaluate_quality_fixtures, write_quality_evaluation_report
from paper_scout.quality_report import write_paper_quality_report
from paper_scout.promotion_protocol import DUAL_PROMOTION_GATE_VERSIONS
from paper_scout.quality_models import QUALITY_GATE_VERSION
from paper_scout.quality_service import QualityRunStats, assess_and_store_candidate
from paper_scout.scout import ingest_candidate, run_backfill, run_scout, search_sources
from paper_scout.site import build_site
from paper_scout.state import PaperStore
from paper_scout.validation import run_live_smoke, validate_idempotency


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="paper_scout")
    parser.add_argument("--config", default="config/paper_scout.yaml")
    parser.add_argument("--verbose", action="store_true")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("collect-attention", help="Collect bounded public leaderboard observations")
    subparsers.add_parser("collect-citations", help="Collect weekly OpenAlex citation snapshots (no model inference)")
    monitor = subparsers.add_parser("monitor", help="Screen broad scholarly and Daily Papers listings locally")
    listings = monitor.add_mutually_exclusive_group()
    listings.add_argument("--days", type=int, help="Listing window, from 1 through 30 days (default 7)")
    listings.add_argument("--paper-id", help="Screen one exact arxiv:YYMM.NNNNN record outside the listing window")
    monitor.add_argument("--audit", type=Path, help="Write an isolated bibliographic evaluation sample")
    feed = subparsers.add_parser("build-feed", help="Build unified index from the active public libraries")
    feed.add_argument("--docs-dir", type=Path, default=Path("docs"))

    run_parser = subparsers.add_parser("run", help="Fetch, classify, persist, and write today's digest")
    run_parser.add_argument("--no-notify", action="store_true")
    run_parser.add_argument("--no-llm", action="store_true",
                            help="Discovery only; do not run the scientific assessment queue")
    run_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(run_parser)

    search_parser = subparsers.add_parser("search", help="Fetch candidates without writing state")
    search_parser.add_argument("--days", type=int, default=None)
    _add_track_argument(search_parser)

    digest_parser = subparsers.add_parser("digest", help="Render a digest from stored notifications")
    digest_parser.add_argument("--date", required=True)
    _add_track_argument(digest_parser)

    mark_parser = subparsers.add_parser("mark-notified", help="Mark all current relevant/maybe papers as notified")
    mark_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(mark_parser)

    eval_parser = subparsers.add_parser("evaluate-relevance", help="Evaluate deterministic relevance rules on fixture papers")
    eval_parser.add_argument("--date", default=date.today().isoformat())
    eval_parser.add_argument("--with-llm", action="store_true", help="Also use the optional LLM classifier when configured")
    _add_track_argument(eval_parser)

    smoke_parser = subparsers.add_parser("smoke-live", help="Run live source checks without notification side effects")
    smoke_parser.add_argument("--days", type=int, default=14)
    smoke_parser.add_argument("--max-results-per-source", type=int, default=25)
    smoke_parser.add_argument("--no-notify", action="store_true")
    smoke_parser.add_argument("--strict", action="store_true")
    smoke_parser.add_argument("--ci", action="store_true", help="Write CI-friendly JSON output alongside Markdown")
    smoke_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(smoke_parser)

    idem_parser = subparsers.add_parser("validate-idempotency", help="Validate duplicate notification protection")
    idem_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(idem_parser)

    build_site_parser = subparsers.add_parser("build-site", help="Build the static Paper Scout dashboard under docs/")
    build_site_parser.add_argument("--offline", action="store_true", help="Build from saved metadata without network date enrichment")
    build_site_parser.add_argument("--docs-dir", default=None)
    _add_track_argument(build_site_parser)

    explain_parser = subparsers.add_parser("explain-paper", help="Explain deterministic relevance rules for a generated paper")
    explain_parser.add_argument("--arxiv-id")
    explain_parser.add_argument("--doi")
    explain_parser.add_argument("--title")
    explain_parser.add_argument("--data-path", default=None)
    _add_track_argument(explain_parser)

    discovery_parser = subparsers.add_parser("evaluate-discovery", help="Evaluate fixture-based discovery regression coverage")
    discovery_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(discovery_parser)

    backfill_parser = subparsers.add_parser("backfill", help="Recover papers missed during the normal daily lookback")
    backfill_parser.add_argument("--since", help="One-time historical start date; never scheduled implicitly")
    backfill_parser.add_argument("--days", type=int, default=45)
    backfill_parser.add_argument("--sources", default="arxiv,openalex,semantic_scholar")
    backfill_parser.add_argument("--no-notify", action="store_true")
    backfill_parser.add_argument("--no-llm", action="store_true",
                                 help="Recovery only; do not run the scientific assessment queue")
    backfill_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(backfill_parser)

    failed_parser = subparsers.add_parser("failed-queries", help="List unresolved source queries awaiting retry")
    failed_parser.add_argument("--include-resolved", action="store_true")
    _add_track_argument(failed_parser)

    ingest_parser = subparsers.add_parser("ingest-paper", help="Fetch and ingest one paper without notifications")
    ingest_parser.add_argument("--arxiv-id")
    ingest_parser.add_argument("--doi")
    ingest_parser.add_argument("--url")
    ingest_parser.add_argument("--pdf-url", help="Optional direct open-access PDF URL used only for quality assessment")
    _add_track_argument(ingest_parser)

    seed_parser = subparsers.add_parser("ingest-seeds", help="Ingest missing declarative seed IDs outside the daily window; no notifications")
    seed_parser.add_argument("--allow-unresolved", action="store_true",
                             help="Report unresolved seed IDs loudly but exit 0; for scheduled "
                                  "runs, where a provider outage must not cost the day's work")
    _add_track_argument(seed_parser)

    quality_eval_parser = subparsers.add_parser("evaluate-quality", help="Evaluate deterministic scholarly-quality rules on fixture papers")
    quality_eval_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(quality_eval_parser)

    population_parser = subparsers.add_parser(
        "batch-population",
        help="Build or verify the deterministic eligible-population manifest for an unseen batch")
    population_parser.add_argument("--manifest", type=Path, required=True,
                                   help="Manifest path to write, or to verify with --verify")
    population_parser.add_argument("--verify", action="store_true",
                                   help="Rebuild from the manifest's own inputs and compare instead of writing")
    population_parser.add_argument("--build-time", default=None,
                                   help="Pinned build time for the ranking's newness key; required to build")
    population_parser.add_argument("--roster", type=Path, action="append", default=[],
                                   help="Frozen roster manifest whose canonical ids are excluded; repeatable")
    # Not --track: the shared track argument selects one config for the whole process,
    # while a population spans every track so one manuscript cannot slip through twice.
    population_parser.add_argument("--population-track", action="append", choices=list(TRACKS),
                                   default=[], dest="population_tracks",
                                   help="Restrict to these tracks (default: all); repeatable")

    operational_parser = subparsers.add_parser(
        "operational-assess",
        help="One bounded daily scientific-assessment run across all tracks")
    operational_parser.add_argument("--build-time", default=None,
                                    help="Pinned build time for the ranking's newness key")
    operational_parser.add_argument("--metrics", type=Path,
                                    help="Write the operational metrics record here as JSON")
    operational_parser.add_argument("--max-per-track", type=int, default=None,
                                    help="Override the per-track paper limit; never above the policy default")
    operational_parser.add_argument("--max-per-run", type=int, default=None,
                                    help="Override the per-run paper limit; never above the policy default")
    operational_parser.add_argument("--dry-run", action="store_true",
                                    help="Select and report candidates without any model call")
    operational_parser.add_argument("--date", default=date.today().isoformat())

    reassess_parser = subparsers.add_parser("reassess-quality", help="Assess or reassess stored relevant papers")
    reassess_parser.add_argument("--limit", type=int, default=None, help="Maximum papers (default: track run limit; hard ceiling: the daily attempt limit)")
    reassess_parser.add_argument("--assessment-json", type=Path, help="Import one manuscript review; requires --paper-id, validates excerpt anchors")
    reassess_parser.add_argument("--pdf-url", help="Open PDF for a single-paper assessment")
    reassess_parser.add_argument("--full-text", action="store_true", help="Explicitly enable bounded full-text acquisition")
    reassess_parser.add_argument("--days", type=int, default=None)
    reassess_parser.add_argument("--paper-id")
    reassess_parser.add_argument("--mode", choices=["off", "deterministic", "llm", "hybrid", "auto"], default=None)
    reassess_parser.add_argument("--assessment-version")
    reassess_parser.add_argument("--rubric-version")
    reassess_parser.add_argument("--model", help="Optional quality LLM model override for this process")
    reassess_parser.add_argument("--force", action="store_true")
    reassess_parser.add_argument("--no-full-text", action="store_true")
    reassess_parser.add_argument("--no-llm", action="store_true")
    reassess_parser.add_argument("--report-only", action="store_true")
    reassess_parser.add_argument("--date", default=date.today().isoformat())
    _add_track_argument(reassess_parser)

    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(levelname)s %(message)s")
    track_id = getattr(args, "track", None)
    config = load_config(args.config, track_id=track_id)

    if args.command == "collect-attention":
        from paper_scout.attention_sources import collect_attention
        print(json.dumps(collect_attention(config.sqlite_path), indent=2))
        return 0
    if args.command == "collect-citations":
        from paper_scout.citations import collect_citations
        report = collect_citations(config.sqlite_path)
        print(json.dumps(report, indent=2))
        return 0 if report["status"] != "failed" else 1
    if args.command == "monitor":
        from paper_scout.monitor import run_monitor
        report = run_monitor(config.sqlite_path, args.days, audit_path=args.audit, paper_id=args.paper_id)
        print(json.dumps(report, indent=2))
        return 0 if report["ok"] else 1
    if args.command == "build-feed":
        from paper_scout.feed import build_feed
        build_feed(args.docs_dir, config.sqlite_path)
        return 0

    if args.command == "run":
        from paper_scout.workload import current
        origin = current()
        result = run_scout(config, digest_date=args.date, notifications_enabled=not args.no_notify,
                           no_llm=args.no_llm,
                           early_listing=origin["event"] in ("schedule", "clock") and origin["purpose"] == "science")
        print(f"run_id={result.run_id} fetched={result.fetched_count} unique={result.unique_count} digest_items={result.new_digest_count} digest={result.digest_path}")
        return 0

    if args.command == "search":
        candidates = search_sources(config, days=args.days)
        for candidate in candidates:
            classification = classify_with_rules(candidate, profile=config.relevance_profile)
            print(f"[{classification.decision} {classification.score:03d}] {candidate.title} ({candidate.source}) {candidate.url or ''}")
        return 0

    if args.command == "digest":
        store = PaperStore(config.sqlite_path)
        papers = store.get_notified_for_date(args.date)
        if not papers:
            papers = store.get_unnotified_digest_papers()
        output_path = config.digest_dir / f"{args.date}.md"
        write_digest(output_path, args.date, papers)
        print(output_path)
        return 0

    if args.command == "mark-notified":
        store = PaperStore(config.sqlite_path)
        papers = store.get_unnotified_digest_papers()
        store.mark_notified([paper.canonical_key for paper in papers], args.date)
        print(f"marked={len(papers)}")
        return 0

    if args.command == "evaluate-relevance":
        report = evaluate_relevance_examples(
            relevance_fixture_examples(config.relevance_profile),
            use_llm=args.with_llm,
            profile=config.relevance_profile,
        )
        path = write_relevance_report(report, config.report_dir, args.date)
        print(f"precision={report['precision']:.3f} recall={report['recall']:.3f} false_positives={len(report['false_positives'])} false_negatives={len(report['false_negatives'])} report={path}")
        return 0 if not report["false_positives"] and not report["false_negatives"] and not report.get("decision_mismatches") else 1

    if args.command == "smoke-live":
        report = run_live_smoke(
            config,
            fetchers=[ArxivFetcher(), SemanticScholarFetcher(max_metadata_requests=config.max_metadata_requests), OpenAlexFetcher()],
            report_date=args.date,
            days=args.days,
            max_results_per_source=args.max_results_per_source,
            strict=args.strict,
            ci=args.ci,
        )
        print(f"candidates={report['candidate_count']} unique={report['unique_count']} failures={len(report['source_failures'])} report={report['report_path']}")
        return 0

    if args.command == "validate-idempotency":
        report = validate_idempotency(
            report_date=args.date,
            report_dir=config.report_dir,
            track_id=config.track_id,
            relevance_profile=config.relevance_profile,
        )
        print(f"passed={report['passed']} first={report['first_digest_count']} second={report['second_digest_count']} report={report['report_path']}")
        return 0 if report["passed"] else 1

    if args.command == "build-site":
        result = build_site(
            digest_dir=config.digest_dir,
            report_dir=config.report_dir,
            docs_dir=Path(args.docs_dir) if args.docs_dir else config.docs_dir,
            state_path=config.sqlite_path,
            curation_path=config.curation_path,
            site_title=config.title,
            site_subtitle=config.subtitle,
            cross_track_label=config.cross_track_label,
            cross_track_href=config.cross_track_href,
            relevance_profile=config.relevance_profile,
            quality_config=config.quality,
            enrich_dates=config.site_enrichment_enabled and not args.offline,
        )
        if result.built and config.track_id == "agent_memory":
            from paper_scout.feed import build_feed
            root = Path(args.docs_dir) if args.docs_dir else config.docs_dir
            if (root / "data/papers.json").is_file():
                build_feed(root, config.sqlite_path, allow_partial=True)
        print(result.message)
        return 0

    if args.command == "batch-population":
        return _batch_population(args)

    if args.command == "explain-paper":
        return _explain_paper(args, config)

    if args.command == "evaluate-discovery":
        report = evaluate_discovery(config)
        path = write_discovery_report(report, config.report_dir, args.date)
        print(f"recall={report['recall']:.3f} discovered={report['discovered_count']}/{report['fixture_count']} missed={len(report['missed'])} report={path}")
        return 0 if not report["missed"] else 1

    if args.command == "backfill":
        sources = {value.strip() for value in args.sources.split(",") if value.strip()}
        unknown = sources - {"arxiv", "openalex", "semantic_scholar"}
        if unknown:
            print(f"unknown sources: {','.join(sorted(unknown))}")
            return 2
        backfill_days = args.days
        if args.since:
            backfill_days = (date.today() - date.fromisoformat(args.since)).days + 1
            if backfill_days < 1:
                parser.error("--since must not be in the future")
        result = run_backfill(config, days=backfill_days, sources=sources, report_date=args.date,
                              no_llm=args.no_llm)
        print(f"run_id={result.run_id} fetched={result.fetched_count} unique={result.unique_count} report={result.digest_path}")
        return 0

    if args.command == "failed-queries":
        store = PaperStore(config.sqlite_path)
        rows = store.failed_queries(config.track_id, include_resolved=args.include_resolved)
        for row in rows:
            print(f"{row['source']} attempts={row['attempt_count']} days={row['requested_days']} next={row['next_retry_at']} resolved={row['resolved_at'] or '-'} query={row['normalized_query']}")
        print(f"count={len(rows)}")
        return 0

    if args.command == "ingest-seeds":
        from paper_scout.seeds import ingest_seeds
        report = ingest_seeds(config)
        print(json.dumps(report, indent=2))
        if not report["unresolved"]:
            return 0
        # A seed can be unresolvable for reasons entirely outside this repository: a
        # provider outage, or third-party metadata that resolves the right identifier to
        # the wrong paper. The identity check then refuses it, correctly. In a scheduled
        # run that must not cost the day's discovery, assessment, site build and state
        # persist for every track, so the caller can ask for a loud report instead of a
        # failing exit. Nothing is written either way, and the next run retries.
        # A workflow annotation is line-oriented, and normalize_arxiv_id does not constrain
        # an identifier's shape -- it strips prefixes and version suffixes but passes
        # anything else through, newlines included. The manifest is repo-controlled, so this
        # is not an external input, but a malformed id would otherwise emit arbitrary
        # workflow commands. Collapsed and bounded, the same way the credential preflight
        # step already treats its reason string.
        # The manifest caps a track at 20 seeds, so the joined identifiers cannot currently
        # reach this bound -- 20 arXiv ids is about 240 characters. The bound and its marker
        # exist so that a raised cap degrades visibly instead of dropping ids in silence.
        collapsed = " ".join(", ".join(str(i) for i in report["unresolved"]).split())
        identifiers = (collapsed if len(collapsed) <= 400
                       else collapsed[:400] + " ... (truncated; the JSON report above is complete)")
        message = f"{config.track_id} seed bootstrap left unresolved IDs: {identifiers}"
        if args.allow_unresolved:
            print(f"::error::{message}. Discovery continues; the next run retries them.")
            return 0
        print(f"::error::{message}", file=sys.stderr)
        return 1

    if args.command == "ingest-paper":
        try:
            candidate = _fetch_direct_paper(args)
        except Exception as exc:  # noqa: BLE001 - direct recovery should fail cleanly on provider/network errors.
            logging.getLogger(__name__).error("Direct paper fetch failed: %s", exc)
            print(f"paper could not be fetched: {exc}")
            return 1
        if candidate is None:
            print("paper could not be fetched")
            return 1
        if args.pdf_url:
            candidate = PaperCandidate(**{**candidate.__dict__, "raw": {**candidate.raw, "direct_pdf_url": args.pdf_url}})
        status, key, classification = ingest_candidate(config, candidate)
        print(f"status={status} canonical_key={key} decision={classification.decision} score={classification.score} title={candidate.title}")
        print(f"tags={','.join(classification.tags)}")
        print(f"reason={classification.reason}")
        return 0

    if args.command == "evaluate-quality":
        report = evaluate_quality_fixtures()
        path = write_quality_evaluation_report(report, config.report_dir, args.date)
        print(f"passed={report['passed']} fixtures={len(report['fixtures'])} failures={len(report['failures'])} report={path}")
        return 0 if report["passed"] else 1

    if args.command == "operational-assess":
        return _operational_assess(args, parser)

    if args.command == "reassess-quality":
        if not config.quality.enabled:
            print("quality assessment is disabled for this track")
            return 0
        from paper_scout.operational_preflight import MAX_PAPERS_PER_DAY
        if args.limit is not None and not 1 <= args.limit <= MAX_PAPERS_PER_DAY:
            parser.error(f"--limit must be between 1 and {MAX_PAPERS_PER_DAY}")
        if (args.assessment_json or args.pdf_url) and not args.paper_id:
            parser.error("--assessment-json and --pdf-url require --paper-id")
        if args.full_text and args.no_full_text:
            parser.error("--full-text conflicts with --no-full-text")
        manual_assessment = None
        if args.assessment_json:
            from paper_scout.quality_llm import validate_manual_quality_review
            try:
                manual_assessment = validate_manual_quality_review(json.loads(args.assessment_json.read_text()))
            except (OSError, ValueError) as exc:
                parser.error(str(exc))
        assessment_config = replace(
            config.quality.assessment,
            version=args.assessment_version or config.quality.assessment.version,
            rubric_version=args.rubric_version or config.quality.assessment.rubric_version,
        )
        quality_config = replace(config.quality, mode=args.mode or config.quality.mode, assessment=assessment_config)
        if args.full_text:
            quality_config = replace(quality_config, full_text=replace(quality_config.full_text, enabled=True))
        if args.model:
            os.environ["PAPER_SCOUT_QUALITY_LLM_MODEL"] = args.model
        stats = QualityRunStats()
        store = PaperStore(config.sqlite_path)
        if args.report_only:
            for assessment in store.list_current_quality_assessments():
                stats.record(assessment, cache_hit=True)
        else:
            candidates = store.quality_candidates(days=args.days, paper_id=args.paper_id)
            limit = args.limit if args.limit is not None else quality_config.assessment.max_assessments_per_run
            if not args.force and not args.paper_id:
                candidates = [row for row in candidates if not (
                    (existing := store.get_current_quality_assessment(row[0]))
                    and (existing.quality_status == "pass" or (
                        existing.quality_gate_version in {QUALITY_GATE_VERSION, *DUAL_PROMOTION_GATE_VERSIONS}
                        and existing.assessment_version == quality_config.assessment.version
                        and existing.rubric_version == quality_config.assessment.rubric_version
                    ))
                )]
            candidates = candidates[:limit]
            for canonical_id, candidate, decision in candidates:
                classification = ClassificationResult(0, decision, "Stored relevance classification.")
                try:
                    assess_and_store_candidate(
                        quality_config,
                        store,
                        candidate,
                        canonical_id,
                        classification,
                        stats=stats,
                        force=args.force,
                        no_full_text=args.no_full_text,
                        no_llm=args.no_llm,
                        direct_pdf_url=args.pdf_url,
                        manual_assessment=manual_assessment,
                        curation_path=config.curation_path,
                    )
                except Exception as exc:  # noqa: BLE001 - one assessment must not stop a batch.
                    logging.getLogger(__name__).warning("Quality reassessment failed for %s: %s", candidate.title, exc)
                    stats.failures.append(f"{candidate.title}: {exc}")
        path = write_paper_quality_report(
            config.report_dir,
            args.date,
            stats,
            quality_config.assessment.version,
            quality_config.assessment.rubric_version,
        )
        print(f"assessed={len(stats.assessed)} failures={len(stats.failures)} extraction_failures={len(stats.extraction_failures)} report={path}")
        return 0

    parser.error(f"unknown command {args.command}")
    return 2


def _operational_assess(args: argparse.Namespace, parser: argparse.ArgumentParser) -> int:
    """One bounded daily run: preflight, select, assess, report.

    Fails loudly and assesses nothing when the scientific credentials are absent, rather
    than entering the gate and letting it record a technical row against every candidate.
    Discovery and site building are separate steps in the workflow and are unaffected.
    """
    from paper_scout.config import load_config
    from paper_scout.operational_eligibility import TECHNICAL_OUTCOMES
    from paper_scout.operational_preflight import (
        MAX_PAPERS_PER_RUN, MAX_PAPERS_PER_TRACK, CostCeilingExceeded, RunBudget,
        active_run_budget, credential_preflight)
    from paper_scout.operational_run import OperationalMetrics, ResearchScreenUnavailable, select_operational_candidates
    from paper_scout.batch_population import TRACKS

    metrics = OperationalMetrics()
    configs = {track: load_config(track_id=track) for track in TRACKS}

    preflight = credential_preflight()
    metrics.preflight = preflight.to_dict()
    budget = RunBudget.from_env()
    if args.max_per_track is not None:
        budget.max_per_track = min(args.max_per_track, MAX_PAPERS_PER_TRACK)
    if args.max_per_run is not None:
        budget.max_per_run = min(args.max_per_run, MAX_PAPERS_PER_RUN)

    build_time = args.build_time or f"{args.date}T00:00:00"
    scope = os.environ.get("PAPER_SCOUT_ASSESSMENT_IDS", "automatic")
    comparison = None
    try:
        from paper_scout import queue_trace
        if scope == "automatic" and queue_trace.enabled() and os.getenv("PAPER_SCOUT_DAILY_RESERVATION"):
            comparison = []
    except Exception:
        pass
    if comparison is None and scope == "automatic" and os.getenv("PAPER_SCOUT_DAILY_RESERVATION"):
        try:
            from paper_scout import ps5_capture
            if datetime.now(UTC).date() > queue_trace.LAST and ps5_capture.enabled():
                comparison = []  # Reuse only the in-memory event counters after trace expiry.
        except Exception:
            pass
    try:
        selected, summaries = select_operational_candidates(
            {track: configs[track] for track in ACTIVE_TRACKS}, build_time, budget,
            now=datetime.fromisoformat(metrics.started_at),
            assessment_sources={track: cfg.sqlite_path for track, cfg in configs.items()},
            reviewed_ids=None if scope == "automatic" else frozenset(scope.split()), screen_automatic=True,
            **({"comparison_pool":comparison} if comparison is not None else {}))
    except ResearchScreenUnavailable:
        # A workflow reservation may already exist. Settle it below with zero calls.
        selected, summaries = [], {}
        budget._stop("research_screen_unavailable")
        print("::warning::Paid assessment skipped because the topical screen did not complete.")
    metrics.tracks = {track: summary.to_dict() for track, summary in summaries.items()}
    metrics.high_relevance_candidates = sum(s.high_relevance for s in summaries.values())
    metrics.papers_discovered = sum(s.ranked for s in summaries.values())
    metrics.assessment_candidates = len(selected)

    def finish(code: int) -> int:
        # Re-serialize after the walk: the summaries gain skipped_before_model during it.
        metrics.tracks = {track: summary.to_dict() for track, summary in summaries.items()}
        metrics.budget = budget.to_dict()
        record = metrics.to_dict()
        from paper_scout.workload import current
        record["origin"] = current()
        if budget.ledger is not None:
            record["provider_ledger"] = budget.ledger.report(budget)
        from paper_scout.operational_run import audit_history
        try:
            record["adjudication"]["cumulative_audit"] = audit_history(
                [cfg.sqlite_path for cfg in configs.values()])
        except Exception as exc:  # noqa: BLE001 - a monitoring summary never fails the run record.
            record["adjudication"]["cumulative_audit"] = {"error": type(exc).__name__}
        if args.metrics:
            args.metrics.parent.mkdir(parents=True, exist_ok=True)
            args.metrics.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(record, indent=2, sort_keys=True))
        return code

    for candidate in selected:
        print(f"nominee {candidate.track} rank={candidate.rank} {candidate.canonical_id}"
              f" ({candidate.retry.reason})")
    if args.dry_run:
        return finish(1 if budget.stopped_reason else 0)
    if not preflight.ok:
        # Loud, and nothing is written. Every selected paper stays exactly as eligible as
        # it was, because no assessment row is created for a credential problem.
        # Not credential_skipped: that counts papers the walk reached and had to skip,
        # and the walk never ran. Since selection now nominates up to MAX_ACQUISITION_WALK
        # per track, setting it here would also inflate a per-paper counter to the
        # nomination count. Every nomination is simply unreached.
        metrics.nominees_not_walked = len(selected)
        for candidate in selected:
            summary = summaries.get(candidate.track)
            if summary is not None:
                summary.skipped_before_model.append(
                    {"canonical_id": candidate.canonical_id, "rank": candidate.rank,
                     "outcome": "scientific_path_unavailable"})
        print(f"::error::Scientific assessment stage cannot run: {preflight.reason}."
              f" No assessment was attempted and no candidate eligibility was consumed.")
        return finish(1)

    from paper_scout import daily_budget
    path = configs["agent_memory"].sqlite_path
    day = daily_budget.utc_day()
    owner = os.environ.get("PAPER_SCOUT_DAILY_RESERVATION")
    if not selected and not owner:
        return finish(0)
    if not owner and not os.getenv("GITHUB_ACTIONS"):
        print("::warning::Live manual assessment requires a persisted reservation. Use workflow_dispatch.")
    if not owner:
        budget._stop("daily_reservation_unavailable")
        metrics.nominees_not_walked = len(selected)
        return finish(0)
    try:
        day = daily_budget.reservation_day(path, owner)
        prior = daily_budget.start_day(path, day, owner)
        if comparison is not None:
            try:
                queue_trace.begin(metrics, comparison)
            except Exception:
                pass
        budget.prior_daily_attempts = daily_budget.attempts_used(path, day)
        budget.prior_daily_spend_usd = prior
        budget.reservation_day = day
        from paper_scout.provider_budget import ProviderLedger
        budget.ledger = ProviderLedger(path, day, owner)
        if selected:
            # This read-only provider counter also covers the first deployment
            # day, before any spend was recorded in the local ledger.
            try:
                observed, available = daily_budget.provider_daily_budget()
            except (OSError, KeyError, ValueError, TypeError):
                reason = "provider_daily_usage_unavailable"
                budget._stop(reason)
                metrics.nominees_not_walked = len(selected)
                daily_budget.settle_day(path, day, owner, prior, 0, daily_budget.utc_day())
                print(f"::warning::Paid assessment skipped: {reason}.")
                return finish(0)
            budget.prior_daily_spend_usd = max(prior, observed)
            if available is not None:
                budget.openrouter_ceiling_usd = min(budget.openrouter_ceiling_usd, observed + available)
            budget.usage_probe = daily_budget.provider_daily_budget
            budget.tight_route_probe = daily_budget.tight_route_available
            if (os.getenv("PAPER_SCOUT_WORKLOAD") == "science"
                    and os.getenv("PAPER_SCOUT_ASSESSMENT_IDS") == "automatic"):
                from paper_scout import promotion_gate, wafer_route
                if promotion_gate.PREFER_WAFER:
                    budget.preferred_route_probe = wafer_route.catalogue
        token = active_run_budget.set(budget)
        try:
            from paper_scout import trial_hold
            _assess_with_hold(selected, configs, budget, metrics, summaries, trial_hold.usd(path, day))
            if budget.primary_block and not budget.stopped_reason:
                budget._stop(budget.primary_block)
        finally:
            active_run_budget.reset(token)
        daily_budget.settle_day(path, day, owner, budget.prior_daily_spend_usd,
                                budget.openrouter_spend_usd, daily_budget.utc_day(), budget.total_assessed,
                                hold=bool(metrics.unknown_cost_calls or metrics.unattributed_calls
                                          or budget.stopped_reason == "unknown_model_cost"))
        if comparison is not None:
            try:
                queue_trace.finish(path, day, owner, metrics, budget)
            except Exception:
                pass
            try:
                from paper_scout.ps5_capture import walk as ps5_walk
                ps5_walk(day, owner, metrics, budget)
            except Exception:
                pass
    except Exception as exc:  # noqa: BLE001 - the metrics record must survive any failure.
        logging.getLogger(__name__).warning("Operational assessment run aborted: %s", type(exc).__name__)
        metrics.technical_failures += 1
        return finish(1)
    return finish(0)


def _assess_with_hold(selected, configs, budget, metrics, summaries, hold) -> None:
    """The daily walk, leaving ``hold`` dollars of OpenRouter's limit to an approved experiment.

    Only ordinary reviews leave it. Fresh Tier 1 papers may use the whole limit, also those that are
    still waiting when the ordinary reviews have used the rest. With no hold this is the ordinary walk.
    """
    if not hold:
        return _assess_selected(selected, configs, budget, metrics, summaries)
    print(f"::notice::Ordinary reviews leave ${hold:.2f} of the OpenRouter limit to the approved gate trial.")
    fresh: list = []
    try:
        _assess_selected(selected, configs, budget, metrics, summaries, hold=hold, fresh=fresh)
    finally:
        budget.held_usd = 0.0
    if fresh:
        reason = budget.stopped_reason
        if reason in {"openrouter_ceiling_reached", "openrouter_projection_exceeds_ceiling"}:
            budget.stopped_reason = budget.tight_route_status = None
        _assess_selected(fresh, configs, budget, metrics, summaries)
        budget.stopped_reason = budget.stopped_reason or reason   # The ordinary reviews did stop for this.
    return None


def _assess_selected(selected, configs, budget, metrics, summaries=None, *, hold=0.0, fresh=None) -> None:
    """Walk the backlog and recent queues within paper and spending limits.

    Ordinary reviews leave ``hold`` dollars unused. When the run stops, fresh Tier 1 papers that were
    not reached are put into ``fresh``, if it is given, instead of being recorded as not walked.

    Selection cannot tell whether a manuscript is retrievable without fetching it, so a
    track nominates several candidates and this walk tries them in order. A candidate
    rejected by acquisition or the coverage gate issues no request, costs nothing, and
    does not consume a slot. One in four paid turns goes to the oldest backlog; the remaining turns favor current discoveries until the shared pool fills or both acquisition queues are empty.

    Rejections are still persisted, exactly as before. That is deliberate: it is what
    parks a permanently unavailable manuscript at the retry budget instead of re-probing
    it every day, and it is why the walk does not grow without limit over time.
    """
    from paper_scout.operational_eligibility import TECHNICAL_OUTCOMES
    from paper_scout.operational_preflight import (
        RUN_LEVEL_STOP_REASONS, CostCeilingExceeded)

    summaries = summaries or {}
    # Why each finished track finished. The label matters: a track that spent its slot on
    # a real assessment and one stopped by a run-global condition are different events,
    # and skipped_before_model is grouped across runs.
    consumed: dict[str, str] = {}
    from collections import deque
    backlog = deque(c for c in selected if c.queue == "backlog")
    recent = deque(c for c in selected if c.queue != "backlog")
    attempted_identities: set[str] = set()

    def consume_slot(candidate) -> None:
        metrics.queue_attempts[candidate.queue] += 1
        if budget.assessed_per_track.get(candidate.track, 0) >= budget.max_per_track:
            consumed[candidate.track] = "track_slot_consumed"

    def record_skip(candidate, outcome: str) -> None:
        """Note in the track summary why a nomination produced no assessment."""
        summary = summaries.get(candidate.track)
        if summary is not None:
            summary.skipped_before_model.append(
                {"canonical_id": candidate.canonical_id, "rank": candidate.rank,
                 "outcome": outcome})

    def note_not_walked(candidate, outcome: str) -> None:
        """Account for a nomination that was never tried, so the record reconciles.

        papers_walked + nominees_not_walked must equal the nominated list, or the per-run
        record silently loses candidates and cannot be audited afterwards. Only use this
        for a candidate the walk never reached; one that was tried is already counted in
        papers_walked and needs record_skip alone.
        """
        metrics.nominees_not_walked += 1
        record_skip(candidate, outcome)

    def first_priority(candidate) -> bool:
        return candidate.fresh_core or candidate.core_debt

    def leave_rest(candidate, outcome: str) -> None:
        for remaining in (candidate, *backlog, *recent):
            if (fresh is not None and first_priority(remaining)
                    and attempted_identities.isdisjoint(remaining.identities or (remaining.canonical_id,))):
                fresh.append(remaining)
            else:
                note_not_walked(remaining, outcome)

    while backlog or recent:
        # Only paid attempts advance the alternating turn. A free acquisition
        # failure leaves that lane its turn, and either lane can fill idle slots.
        prefer_backlog = (budget.prior_daily_attempts + budget.total_assessed) % 4 == 0
        lane = (backlog or recent) if prefer_backlog else (recent or backlog)
        candidate = lane.popleft()
        if budget.primary_block and candidate.retry.reason != "adjudication_deferred":
            # A stored Gemini pass can still receive a blind DeepSeek review.
            note_not_walked(candidate, budget.primary_block)
            continue
        if candidate.track in consumed:
            # Finished, for the reason recorded when it finished.
            note_not_walked(candidate, consumed[candidate.track])
            continue
        budget.held_usd = 0.0 if first_priority(candidate) else hold
        allowed, reason = budget.may_assess(candidate.track)
        if not allowed:
            if reason in RUN_LEVEL_STOP_REASONS:
                print(f"::warning::Stopping the walk: {reason}")
                if hold and reason == "openrouter_ceiling_reached":
                    budget.stopped_reason = budget.stopped_reason or reason   # Reached early, so it must be on record.
                leave_rest(candidate, reason)
                return
            consumed[candidate.track] = reason
            note_not_walked(candidate, reason)
            continue
        config = configs[candidate.track]
        identities = set(candidate.identities or (candidate.canonical_id,))
        if identities & attempted_identities:
            note_not_walked(candidate, "already_attempted_this_run")
            continue
        store = PaperStore(config.sqlite_path)
        rows = store.quality_candidates(days=None, paper_id=candidate.canonical_id,
                                        early_listing=candidate.track == "agent_memory" and bool(candidate.topics))
        if not rows:
            # Nominated from the ranking but absent from the store. Count it, or the walk
            # audit silently loses a nomination: not walked, not skipped, not failed.
            metrics.papers_walked += 1
            metrics.queue_results[candidate.queue]["walked"] += 1
            metrics.nominees_missing_from_store += 1
            record_skip(candidate, "absent_from_store")
            continue
        canonical_id, paper, decision = rows[0]
        try:
            # Reserve the measured per-paper estimate before any call is issued.
            budget.reserve(candidate.track)
        except CostCeilingExceeded as exc:
            print(f"::warning::Stopping before {candidate.canonical_id}: {exc}")
            # A fixed literal, not the exception text: skipped_before_model is grouped
            # and compared across runs, so its vocabulary has to be stable. The
            # specific reason is in the warning above and in budget.stopped_reason.
            leave_rest(candidate, "cost_ceiling_exceeded")
            return
        metrics.papers_walked += 1
        lane_results = metrics.queue_results[candidate.queue]
        lane_results["walked"] += 1
        attempted_identities.update(identities)
        stats = QualityRunStats()
        try:
            assessment = assess_and_store_candidate(
                config.quality, store, paper, canonical_id,
                ClassificationResult(0, decision, "Stored relevance classification."),
                curation_path=config.curation_path, stats=stats, operational_access=True)
        except Exception as exc:  # noqa: BLE001 - retain metrics and fail closed on unknown spend.
            logging.getLogger(__name__).warning("Operational assessment failed for %s: %s",
                                                canonical_id, type(exc).__name__)
            metrics.papers_attempted += 1
            metrics.technical_failures += 1
            metrics.retry_eligible_failures += 1
            # A raise can happen after requests were issued, so this is treated as a
            # model-consuming attempt. Retain the entire reservation until reconciled.
            budget.record(candidate.track)
            metrics.unknown_cost_calls += 1
            budget.stop_for_unknown_cost()
            consume_slot(candidate)
            continue
        if assessment is None:
            # Returned only before any model call: the quality path was disabled for this
            # paper, or the credential preflight refused it. Nothing was billed, and
            # reserve() is a pure pre-check that holds no state, so there is no
            # reservation to release and nothing to charge.
            #
            # The track ends anyway, which looks inconsistent with the walk's rule that a
            # free rejection does not consume a slot. It is deliberate: both causes of a
            # None are run-global rather than paper-specific. A disabled quality mode and
            # an unusable credential pair apply identically to every remaining nominee, so
            # walking on would re-fetch five more manuscripts only to refuse them all. The
            # slot is not really spent here — no model ran and the papers stay eligible —
            # the run simply stops asking a question whose answer cannot change.
            metrics.credential_skipped += 1
            consumed[candidate.track] = "scientific_path_unavailable"
            record_skip(candidate, "scientific_path_unavailable")
            continue
        if stats.reused_receipt:
            if hasattr(metrics, "_queue_events"):
                try:
                    from paper_scout.queue_trace import event
                    event(metrics, candidate, None, 0, reused=True)
                except Exception:
                    pass
            metrics.skipped_before_model += 1
            record_skip(candidate, "existing_receipt")
            continue
        outcome = (assessment.execution or {}).get("outcome")
        usage = _role_usage(assessment)
        model_calls = usage["gemini_calls"] + usage["openrouter_calls"]
        try:
            from paper_scout.manuscript_access import measure_access
            measure_access(metrics.access_recovery, stats.access_observation,
                           candidate.retry.last_outcome, outcome, model_calls)
        except Exception:
            pass  # Passive counts cannot interrupt accounting or settlement.
        if hasattr(metrics, "_queue_events"):
            try:
                from paper_scout.queue_trace import event
                event(metrics, candidate, assessment, model_calls)
            except Exception:
                pass
        if model_calls == 0:
            # Rejected by acquisition or the coverage gate before any request. It cost
            # nothing, so it does not consume the track's assessment slot; record why and
            # walk on to the next nominee.
            metrics.skipped_before_model += 1
            # Gate both counters on the same condition. Incrementing technical_failures
            # unconditionally would count an unrecognised outcome as a failure and
            # double-report it alongside the specific counters below.
            if outcome == "adjudication_deferred":
                metrics.adjudications_deferred += 1
            if outcome in TECHNICAL_OUTCOMES or (outcome == "adjudication_deferred"
                    and assessment.execution["adjudication"]["deferred_kind"] == "technical"):
                metrics.technical_failures += 1
                _tally_retry(candidate, metrics)
            if outcome == "manuscript_unavailable":
                metrics.unavailable_manuscripts += 1
            if outcome == "text_coverage_failure":
                metrics.coverage_failures += 1
            record_skip(candidate, outcome)
            print(f"  walked past {candidate.track} rank={candidate.rank} "
                  f"{candidate.canonical_id}: {outcome} (no model call)")
            continue
        metrics.papers_attempted += 1
        budget.record(candidate.track, openrouter_usd=usage["openrouter_usd"],
                      openrouter_calls=usage["openrouter_calls"],
                      gemini_calls=usage["gemini_calls"],
                      gemini_input_tokens=usage["gemini_input"],
                      gemini_output_tokens=usage["gemini_output"])
        consume_slot(candidate)
        metrics.deepseek_calls += usage["openrouter_calls"]
        metrics.deepseek_input_tokens += usage["openrouter_input"]
        metrics.deepseek_output_tokens += usage["openrouter_output"]
        metrics.deepseek_cost_usd += usage["openrouter_usd"]
        lane_results["known_openrouter_usd"] += usage["openrouter_usd"]
        metrics.gemini_calls += usage["gemini_calls"]
        metrics.gemini_input_tokens += usage["gemini_input"]
        metrics.gemini_output_tokens += usage["gemini_output"]
        metrics.unknown_cost_calls += usage["unknown_cost_calls"]
        metrics.unattributed_calls += usage["unattributed_calls"]
        metrics.route_rejections += usage["route_rejections"]
        if usage["unknown_cost_calls"] or usage["unattributed_calls"]:
            budget.stop_for_unknown_cost()
        _tally_adjudication(assessment, metrics, candidate.queue)
        try:
            from paper_scout.response_observation import count_responses
            count_responses(metrics.response_recovery, assessment.execution, candidate.retry.last_outcome)
        except Exception:
            pass  # Observation must never affect accounting or technical retry state.
        if outcome == "success":
            lane_results["completed"] += 1
            metrics.papers_successfully_assessed += 1
            if assessment.quality_status == "pass":
                lane_results["promoted"] += 1
                metrics.promoted += 1
            else:
                metrics.non_promoted += 1
        elif outcome == "adjudication_deferred":
            metrics.adjudications_deferred += 1
            if ((assessment.execution or {}).get("adjudication") or {}).get("deferred_kind") != "budget":
                metrics.technical_failures += 1
                _tally_retry(candidate, metrics)
        else:
            metrics.technical_failures += 1
            if outcome in TECHNICAL_OUTCOMES:
                _tally_retry(candidate, metrics)
            if outcome == "manuscript_unavailable":
                metrics.unavailable_manuscripts += 1
            if outcome == "text_coverage_failure":
                metrics.coverage_failures += 1


def _tally_retry(candidate, metrics):
    from paper_scout.operational_eligibility import MAX_OPERATIONAL_ATTEMPTS
    if candidate.retry.attempts + 1 >= MAX_OPERATIONAL_ATTEMPTS:
        metrics.retries_exhausted += 1
    else:
        metrics.retry_eligible_failures += 1


def _tally_adjudication(assessment, metrics, lane=None) -> None:
    """Count what the conditional protocol did with one model-consuming attempt."""
    execution = assessment.execution or {}
    plan = execution.get("adjudication")
    resumed = "resumption" in execution
    primary = execution.get("primary")
    if isinstance(primary, dict) and not resumed:
        metrics.primary_assessments += 1
        if primary.get("decision") == "pass":
            metrics.primary_passes += 1
        else:
            metrics.primary_uncertain += 1
    if resumed and _role_usage(assessment)["openrouter_calls"]:
        metrics.adjudication_resumption_attempts += 1
    if resumed and execution.get("outcome") == "success":
        metrics.adjudications_resumed += 1
    if not isinstance(plan, dict):
        return
    mode, completed = plan.get("mode"), isinstance(execution.get("adjudicator"), dict)
    if execution.get("outcome") == "success" and mode == "not_required":
        metrics.primary_only_assessments += 1
    if completed and execution.get("outcome") == "success":
        from paper_scout.route_monitor import record_judgment
        record_judgment(metrics.route_judgments, execution, lane)
        metrics.dual_model_assessments += 1
        usage = _role_usage(assessment)
        if not usage["unknown_cost_calls"] and not usage["unattributed_calls"]:
            metrics.priced_adjudications += 1
            metrics.completed_adjudication_cost_usd += usage["openrouter_usd"]
        if mode == "audit":
            metrics.audit_adjudications += 1
            metrics.audit_disagreements += bool(plan.get("disagreement"))
        else:
            metrics.required_adjudications += 1
            metrics.adjudicator_vetoes += bool(plan.get("disagreement"))


def _role_usage(assessment) -> dict:
    """Per-provider calls, tokens and known money from one assessment receipt.

    Provider attribution comes from the pinned model-to-provider map, not from a substring
    of the model name: stored receipts often carry no provider field, and guessing from
    the name would file an unrecognised model under OpenRouter with no cost.

    A call whose provider reported no price is counted in unknown_cost_calls rather than
    as $0. Treating an unpriced call as free is what would let the per-run ceiling pass
    while real money was being spent, so the run has to be able to see it.
    """
    import math
    from paper_scout.promotion_protocol import MODEL_PROVIDERS

    usage = {"openrouter_usd": 0.0, "openrouter_calls": 0, "openrouter_input": 0,
             "openrouter_output": 0, "gemini_calls": 0, "gemini_input": 0,
             "gemini_output": 0, "unknown_cost_calls": 0, "unattributed_calls": 0, "route_rejections": 0}
    execution = assessment.execution or {}
    calls = execution.get("calls", []) or []
    # A resumed adjudication carries the primary call of the run that made it. That run
    # already counted and billed it, so only this execution's calls are counted here.
    # Never let a stored count hide a paid call. Only the original primary is carried.
    prior = bool(execution.get("resumption") and calls and calls[0].get("kind") == "primary")
    for call in calls[int(prior):]:
        counts = call.get("usage") or {}
        prompt = int(counts.get("prompt_tokens") or 0)
        completion = int(counts.get("completion_tokens") or 0)
        provider = call.get("provider") or MODEL_PROVIDERS.get(call.get("model") or "")
        if provider == "google":
            usage["gemini_calls"] += 1
            usage["gemini_input"] += prompt
            usage["gemini_output"] += completion
            continue
        if provider != "openrouter":
            # An unrecognised provider is recorded as such rather than silently filed
            # under a priced one.
            usage["unattributed_calls"] += 1
        usage["openrouter_calls"] += 1
        usage["route_rejections"] += call.get("error_kind") == "no_endpoints"
        usage["openrouter_input"] += prompt
        usage["openrouter_output"] += completion
        price = counts.get("cost", counts.get("cost_usd"))
        if type(price) not in (int, float) or not math.isfinite(price) or price < 0:
            usage["unknown_cost_calls"] += 1
        else:
            usage["openrouter_usd"] += price
    return usage


def _add_track_argument(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--track", choices=list(TRACK_CONFIG_PATHS), default=None)


def _explain_paper(args: argparse.Namespace, config) -> int:
    data_path = Path(args.data_path) if args.data_path else config.docs_dir / "data" / "papers.json"
    if not data_path.exists():
        print(f"papers data not found: {data_path}")
        return 1
    papers = (expand_reference(row, data_path.parent.parent)
              for row in json.loads(data_path.read_text(encoding="utf-8")))
    paper = _find_generated_paper(papers, arxiv_id=args.arxiv_id, doi=args.doi, title=args.title)
    if paper is None:
        print("paper not found")
        return 1
    candidate = _candidate_from_generated_paper(paper)
    result = classify_with_rules(candidate, profile=config.relevance_profile)
    evidence = explain_rule_matches(candidate, profile=config.relevance_profile)
    source_ids = paper.get("source_ids") if isinstance(paper.get("source_ids"), dict) else {}
    print(f"title={candidate.title}")
    print(f"url={candidate.url or ''}")
    print(f"source={candidate.source} source_id={candidate.source_id}")
    print(f"arxiv_id={candidate.arxiv_id or paper.get('arxiv_id') or ''}")
    print(f"source_ids={json.dumps(source_ids, sort_keys=True)}")
    print(f"decision={result.decision}")
    print(f"score={result.score}")
    print(f"tags={', '.join(result.tags)}")
    print(f"reason={result.reason}")
    print(f"include_tags={', '.join(evidence['include_tags'])}")
    print(f"high_confidence_rules={', '.join(evidence['high_confidence_hits']) or 'none'}")
    print(f"agent_context_rules={len(evidence['agent_context_hits'])}")
    print(f"exclude_rules={len(evidence['exclude_hits'])}")
    return 0


def _find_generated_paper(papers: Iterable[dict[str, object]], arxiv_id: str | None, doi: str | None, title: str | None) -> dict[str, object] | None:
    title_query = title.lower() if title else None
    doi_query = doi.lower() if doi else None
    for paper in papers:
        arxiv_values = [str(paper.get("arxiv_id") or "")]
        doi_values = [str(paper.get("doi") or "")]
        source_ids = paper.get("source_ids")
        if isinstance(source_ids, dict):
            arxiv_values.extend(str(value) for value in source_ids.get("arxiv", []) if value)
        alternate_urls = paper.get("alternate_urls")
        if isinstance(alternate_urls, list):
            arxiv_values.extend(str(value) for value in alternate_urls)
            doi_values.extend(str(value) for value in alternate_urls)
        if arxiv_id and any(arxiv_id in value for value in arxiv_values):
            return paper
        if doi_query and any(doi_query in value.lower() for value in doi_values):
            return paper
        if title_query and str(paper.get("title", "")).lower() == title_query:
            return paper
    return None


def _candidate_from_generated_paper(paper: dict[str, object]) -> PaperCandidate:
    authors = paper.get("authors")
    return PaperCandidate(
        title=str(paper.get("title", "")),
        authors=[str(author) for author in authors] if isinstance(authors, list) else [],
        abstract=str(paper.get("abstract") or paper.get("abstract_summary") or ""),
        source=str(paper.get("source") or "generated"),
        source_id=str(paper.get("source_id") or paper.get("canonical_id") or ""),
        doi=str(paper.get("doi") or "") or None,
        arxiv_id=str(paper.get("arxiv_id") or "") or None,
        semantic_scholar_id=str(paper.get("semantic_scholar_id") or "") or None,
        openalex_id=str(paper.get("openalex_id") or "") or None,
        url=str(paper.get("url") or "") or None,
        published_date=str(paper.get("publication_date") or "") or None,
        raw=paper,
    )


def _fetch_direct_paper(args: argparse.Namespace) -> PaperCandidate | None:
    from paper_scout.ingestion import fetch_direct_paper
    return fetch_direct_paper(arxiv_id=args.arxiv_id, doi=args.doi, url=args.url)


def _batch_population(args) -> int:
    """Build or verify the deterministic eligible-population manifest.

    Building persists the ordered identities themselves next to their digest, before any
    scientific model call, so a later run can rebuild the population and compare it item
    by item.

    Verification always covers exactly what the manifest committed to. The tracks, the
    exclusion scope, the pinned build time and the frozen rosters all come from the
    manifest, so none of them can be narrowed from the command line, and the configured
    state, curation and digest locations are compared against the recorded ones.

    Exclusions are always read from every track, whatever is being built: one manuscript
    can be discovered by more than one track, and restricting a build must narrow what
    the manifest contains rather than what it excludes.
    """
    rosters = tuple(Path(path) for path in args.roster)
    if args.verify:
        for name, value in (("--roster", rosters), ("--population-track", args.population_tracks)):
            if value:
                raise SystemExit(f"{name} is not used with --verify; verification covers "
                                 "exactly the tracks, rosters and build time the manifest records")
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        scanned = tuple(manifest["sources"]["exclusion_tracks"])
        built = tuple(manifest["sources"]["tracks"])
        # A manifest naming an unknown track, or a built track outside its own exclusion
        # scope, cannot be verified. Say so rather than failing on a lookup deeper in.
        unverifiable = sorted({*scanned, *built} - set(TRACKS) | (set(built) - set(scanned)))
        if unverifiable:
            raise SystemExit("this manifest cannot be verified: it names "
                             + ", ".join(unverifiable)
                             + " outside the tracks its own exclusion scope covers")
        recorded = track_configs(Path(args.config), scanned)
        result = verify_manifest(manifest, {track: recorded[track] for track in built}, recorded)
        for track, detail in sorted(result.tracks.items()):
            print(f"{track} ordered_ids_match={detail['ordered_ids_match']} "
                  f"population_sha256_match={detail['population_sha256_match']} "
                  f"stored={detail['stored_count']} rebuilt={detail['rebuilt_count']}")
        print(f"self_consistent={result.self_consistent} sources_match={result.sources_match} "
              f"reproduced={result.reproduced} "
              f"stored={result.stored_digest} rebuilt={result.rebuilt_digest}")
        return 0 if result.reproduced and result.self_consistent else 1
    # The ranking's newness key reads the build time, so an unpinned build bakes in
    # wall-clock time and two builds of identical state can order differently. A
    # manifest is a commitment, so the time is pinned explicitly rather than defaulted.
    if not args.build_time:
        raise SystemExit("--build-time is required to build a manifest, so the population "
                         "is pinned to a stated time rather than to the clock")
    tracks = tuple(args.population_tracks) or TRACKS
    exclusion_configs = track_configs(Path(args.config), TRACKS)
    configs = {track: exclusion_configs[track] for track in tracks}
    population = build_population(configs, args.build_time, rosters, exclusion_configs)
    manifest = population_manifest(population, repository_code_sha())
    path = write_manifest(Path(args.manifest), manifest)
    for track in population.tracks:
        print(f"{track.track} ranked={track.ranked_count} eligible={len(track.eligible)} "
              f"excluded={len(track.excluded)} population_sha256={track.population_sha256}")
    print(f"manifest={path} manifest_sha256={manifest['manifest_sha256']} "
          f"code_sha={manifest['code_sha']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
