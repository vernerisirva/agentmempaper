# Paper Scout

Paper Scout follows research on agentic AI, memory, deep research, self-improving models, reinforcement learning, continual learning, LLM training and reasoning, and foundational methods. The [research feed](https://vernerisirva.github.io/agentmempaper/) combines new topical matches with papers that have passed manuscript review. Search by title, author or topic, filter by category and assessment status, or sort by publication recency, trending, relevance or scientific quality.

The research monitor reads Hugging Face Daily Papers, arXiv, OpenAlex and Semantic Scholar. A pinned CPU embedding model and per-category classifiers assign each title and abstract to the eight categories defined in [topic_rubric.md](config/topic_rubric.md). A paper enters the library when its primary contribution advances a category. Conditional memory and Engram belong to agentic memory. Multimodal systems qualify when the main contribution addresses an in-scope question. Generic perception, unrelated robotics, retrieval applications and general neural network applications are outside the monitor's scope.

The project retains its specialist digests, research cards, citations, provenance, assessment limitations, curation and archives. The [30-day evaluation](reports/paper_scout/research-monitor-evaluation.md) gives measured coverage, sampled precision, cost and known misses.

On scheduled science runs, a specialist search can find a submission before the dated arXiv listing catches up. After the `agent_memory` digest, the monitor's locally cached classifier also checks newly stored direct `arxiv:` records with complete metadata in its current categories and seven-day window. Papers already marked relevant, DOI-keyed aliases and previously stored records stay on their ordinary paths. Missing category evidence or a missing local model leaves discovery to the regular monitor.

Only confident matches enter the private `early_arxiv_screen` table. They count as individual discoveries and confer no submission-day coverage. The library and scientific walk check the stored manuscript metadata and classifier version again. Regular monitor labels take precedence. Specialist notifications, scientific admission checks and spending limits are unchanged.

## Active and historical libraries

| Track | Site output | State | Curation |
| --- | --- | --- | --- |
| `agent_memory` (default) | `docs/` | `data/paper_scout.sqlite3` | `config/curation.yaml` |
| `deep_research` | `docs/deep-research/` | `data/deep_research/paper_scout.sqlite3` | `config/curation/deep_research.yaml` |
| `engram` | `docs/engram/` | `data/engram/paper_scout.sqlite3` | `config/curation/engram.yaml` |
| `computer_vision` (archived) | `docs/computer-vision/` | `data/computer_vision/paper_scout.sqlite3` | `config/curation/computer_vision.yaml` |

Each track retains its own curation, first-seen timestamps and assessment history. The broader monitor stores eligible papers and timestamped popularity observations in the existing root database. Cross-track identity matching combines aliases for display. Archive and card URLs stay available at their historical paths.

The Engram library concerns memory integrated with language-model computation: conditional memory, learned lookup tables, hashed n-grams, memory readers and gates, frozen-memory transfer, tokenizer-independent addressing, memory grafting, capacity scaling, training, editing and efficient execution. It requires substantive title/abstract evidence and does not require the word “agent”. An Engram mention, generic parametric memory, or a related-work citation alone does not establish relevance. Adjacent neural memory layers, product-key memories, model-memory editing and test-time memory may remain review candidates. Biological engrams, unrelated software, generic RAG/chat history and generic fine-tuning/distillation are excluded. Negative results and memory-table offloading studies are eligible; relevance and methodological quality are separate.

Engram generates the same index, latest, archive, about, JSON/CSV/BibTeX exports, schema and per-paper HTML/JSON cards as the existing libraries. Its historical landing URL redirects to the unified Agentic memory filter. The sidecar schema stays `paper-scout-card-v2`; the existing `relation_to_agentic_memory` key has track-appropriate visible wording. Seed curation is explicitly based on primary abstracts, with unsupported architectural/evaluation fields unextracted. Implementation discussions are separate links on About, without automatic GitHub monitoring.

### Browsing and assessment status

The [research feed](https://vernerisirva.github.io/agentmempaper/) supports shareable category, assessment status, search and sorting selections. The eighth category, LLM training and reasoning, includes post-training, distillation, reasoning, reward modeling, inference-time scaling and model architectures. The [Trending AI & LLM view](https://vernerisirva.github.io/agentmempaper/trending.html) also admits broadly relevant AI research with observed attention. Hugging Face votes, rank and growth complement scholarly citation growth. A paper can appear as soon as discovery publishes it.

"Passed AI screen" requires a current, validated receipt in which two models of different families each passed the full manuscript without seeing the other's verdict. Queued papers pass the automatic topical, suppression and retry checks. Discovered papers are visible outside the queue. Assessment unavailable identifies technical blockers, with separate cooldown and exhausted-retry reasons. Inconclusive and scientifically insufficient describe completed scientific judgments. These automated reviews do not establish human peer review or independent replication.

### Historical Computer Vision records

The Computer Vision database, curation, exports, cards and archive remain available at their original locations. The daily and weekly schedules skip its searches and seeds. Daily assessment excludes it from nomination while consulting its receipts and suppressions to avoid repeat assessments across tracks. All four databases still participate in snapshot verification and restore.

### Engram bootstrap and historical recovery

```bash
python3 -m paper_scout ingest-seeds --track engram
python3 -m paper_scout run --track engram --no-notify
python3 -m paper_scout build-site --track engram
# Explicit one-time historical search; never run automatically each day:
python3 -m paper_scout backfill --track engram --since 2026-01-12 --no-notify
```

`config/seeds/engram.json` declares four foundational arXiv IDs, expected titles and the historical start. `ingest-seeds` reuses canonical metadata ingestion outside the recent-publication window. It validates identity and complete dates/abstract/authors, reports unresolved records, skips known records without metadata requests, and never sends or marks notifications. Initial submission, latest revision and actual entry time remain distinct. The normal daily run may notify an unnotified seed once. A new arXiv version or later bibliographic alias resolves to the existing record and notification history.

The daily and weekly workflows bootstrap missing seeds. Weekly Engram backfill uses 45 days and the existing provider planner/retry store. The explicit `--since` operation uses that same bounded planner over a longer window; it is not an exhaustive sweep, and capped windows remain reported as incomplete. Failed-query retries consume normal query slots. Search terms are relevance/discovery vocabulary, not a request-per-term list.

“New” requires a real first-seen timestamp within 24 hours of the build time. Timezone offsets are normalized and future, malformed or date-only values cannot create a New badge. Foundational publication dates remain historical. Non-arXiv source-update dates are exposed separately and are not described as paper revision dates.

### Incremental Engram budgets

| Operation | Limit |
| --- | --- |
| Logical discovery queries | 4 per provider per daily or weekly run; 12 total, including due failed-query retries |
| Pagination | 1 page per query, up to 25 records; no extra page requests or category sweep |
| HTTP retries | Up to 3 total attempts per request (2 retries), counted separately |
| Metadata enrichment | At most 4 Semantic Scholar → arXiv lookups across the entire run, each within the same retry limit |
| Missing seed ingestion | 4 primary arXiv lookups; at most 4 OpenAlex DOI fallbacks if primary requests fail; no requests for known seeds |
| Quality assessments | Up to 4 per scout run; initial seed bootstrap can add 4 deterministic assessments |
| Model calls | 0 by default for relevance and quality; no new provider or required key |
| Full-text/site enrichment | 0 for Engram by default; rendering uses saved metadata |

Steady-state Engram discovery therefore permits at most 48 HTTP attempts (36 search + 12 metadata) and bootstrap can add at most 24 attempts. Successful no-retry search usually needs 12 requests. Provider throttling is shared by hostname across clients in a process, including arXiv metadata enrichment. The workflows execute tracks sequentially in the existing shared writer-concurrency group; an extra track does not imply a separate account quota. The three active specialist runs use up to 38 logical search slots combined. The two existing live-smoke checks add 26 slots. The broader research monitor has the separate bounds below. Quality remains optionally configurable through the existing interfaces; switching to a model-backed mode requires an explicit call budget and the existing provider credentials.

Per-query raw counts, accepted candidates, page limits, truncation, attempts, retries and metadata requests are saved in `reports/paper_scout/engram/discovery-run-<run-id>.json`. These are bounded coverage diagnostics, not estimates of literature recall. Fixed regression results are labeled separately from live retrieval.

### State compatibility and validation

Durable archives contain a SHA-256 manifest and all four allowlisted SQLite files. Every member and database is checked before restoration. An archive that is complete for an earlier generation of the layout is accepted as an upgrade: the two-track archive that predates Engram, and the three-track archive that predates Computer Vision. Each installs and verifies every database it does carry, byte for byte, and initializes only the tracks added since; existing state is never reset. An archive that is missing an established track is a partial archive and still fails closed, as do corrupt and unavailable snapshots. Missing original state cannot silently become an empty library. State stays outside Git and the public Pages artifact.

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -p 'test_paper_scout_*.py'
python3 -m unittest discover -s tests -p '*.py'
for track in agent_memory deep_research engram computer_vision; do
  python3 -m paper_scout evaluate-relevance --track "$track"
  python3 -m paper_scout evaluate-discovery --track "$track"
  python3 -m paper_scout evaluate-quality --track "$track"
  python3 -m paper_scout validate-idempotency --track "$track"
  python3 -m paper_scout build-site --track "$track"
done
python3 .github/scripts/check_paper_scout_site.py
python3 .github/scripts/check_generated_file_sizes.py digests docs reports/paper_scout
git diff --check
```

`build-site --offline` is available for saved-metadata validation of any track; existing tracks retain online date enrichment by default. See the [Engram implementation validation report](reports/paper_scout/engram/implementation-validation.md) for actual retrieval, limitations and local validation results.

## Setup

Paper Scout requires Python 3.11 or newer. Install the runtime dependencies for manuscript extraction, card validation and local embeddings. Tests and the workflow validator also use the development requirements.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Commands

Run the normal daily scout:

```bash
python3 -m paper_scout run
```

Search without writing state:

```bash
python3 -m paper_scout search --days 7
```

Recover papers missed during provider outages or indexing delays without sending notifications:

```bash
python3 -m paper_scout backfill --track agent_memory --days 45 --no-notify
```

Ingest a researcher-identified paper through the normal deduplication and relevance pipeline:

```bash
python3 -m paper_scout ingest-paper --track agent_memory --arxiv-id 2607.01480
python3 -m paper_scout ingest-paper --track agent_memory --doi 10.48550/arXiv.2607.01480
```

Inspect unresolved provider queries and run fixture-based discovery regression coverage:

```bash
python3 -m paper_scout failed-queries --track agent_memory
python3 -m paper_scout evaluate-discovery --track agent_memory
```

Render a digest from stored papers:

```bash
python3 -m paper_scout digest --date 2026-06-26
```

Evaluate deterministic relevance fixtures:

```bash
python3 -m paper_scout evaluate-relevance
```

Evaluate the separate scholarly-quality rubric and reassess stored papers:

```bash
python3 -m paper_scout evaluate-quality --track agent_memory
python3 -m paper_scout evaluate-quality --track deep_research
python3 -m paper_scout reassess-quality --track agent_memory --days 30
python3 -m paper_scout reassess-quality --track agent_memory --paper-id doi:10.0000/example --force
python3 -m paper_scout reassess-quality --track agent_memory --assessment-version quality-promotion-v2 --rubric-version scholarly-rubric-v2
python3 -m paper_scout reassess-quality --track agent_memory --model your-quality-model --force
python3 -m paper_scout reassess-quality --track agent_memory --no-full-text --no-llm
python3 -m paper_scout reassess-quality --track agent_memory --report-only
```

Validate idempotent notification behavior:

```bash
python3 -m paper_scout validate-idempotency
```

Run a local live-source smoke test without notifications:

```bash
python3 -m paper_scout smoke-live --days 14 --max-results-per-source 25 --no-notify
```

Run CI-mode live-source smoke validation, writing Markdown and JSON reports:

```bash
python3 -m paper_scout smoke-live --days 14 --max-results-per-source 25 --no-notify --ci
```

Build the static reading dashboard:

```bash
python3 -m paper_scout build-site
```

Reports are written under `reports/paper_scout/`.

Paper Scout also supports separate monitoring tracks. Commands without `--track` remain backward compatible and run the `agent_memory` track. The deep research track uses its own search terms, relevance rubric, curation file, SQLite state, reports, digests, and dashboard:

```bash
python3 -m paper_scout run --track deep_research
python3 -m paper_scout build-site --track deep_research
python3 -m paper_scout evaluate-relevance --track deep_research
python3 -m paper_scout validate-idempotency --track deep_research
```

Track config lives in `config/tracks/`. The current agent-memory dashboard remains at `docs/index.html`; the deep research dashboard is generated under `docs/deep-research/index.html`.

## Live Smoke Reports

`smoke-live` is a validation command, not a notification command. It initializes the SQLite schema, fetches live payloads, classifies normalized candidates, runs the idempotency validator in a temporary directory, and writes a human-readable Markdown report.

In `--ci` mode it also writes:

```text
reports/paper_scout/live-smoke-YYYY-MM-DD.json
```

The JSON report includes `run_id`, `date`, `ci`, `sources_attempted`, `sources_succeeded`, `sources_failed`, `total_raw_records`, `total_candidates`, `unique_candidates`, relevance counts, `source_errors`, `state_initialized`, `idempotency_passed`, and per-source details.

Source outcomes are separated so real zero-result responses are not confused with failures:

- success with one sample normalized candidate when available;
- success with zero results;
- HTTP/API error;
- TLS/certificate error;
- timeout/network error;
- parsing/conversion error;
- provider error.

The command does not send email or webhook notifications and does not mark papers as notified.

## Discovery and recovery

```bash
python -m paper_scout monitor --days 7
python -m paper_scout monitor --days 30
python -m paper_scout build-feed
```

The daily monitor fetches up to 100 entries for each of the last seven UTC listing dates. A separate global trending request retrieves 100 ranked records and retains those submitted during those seven days. The weekly recovery walks 30 dated listings. Listing dates determine eligibility on Hugging Face. The manuscript's original publication date and the observation timestamp remain distinct. The official API currently returns a global list when sorting by trending, so the monitor applies the date window after retaining each returned position. [Daily Papers API](https://huggingface.co/docs/huggingface_hub/en/package_reference/hf_api#huggingface_hub.HfApi.list_daily_papers)

For each UTC submission date, the monitor pages through the union of cs.AI, cs.CL, cs.LG and cs.MA. It requests up to four pages of 250 entries per date, at least three seconds apart. Each run revisits the window to pick up delayed indexing. For each date it reports the provider total, distinct matching manuscripts retrieved, pages, truncation and errors. The local semantic classifier reuses unchanged title and abstract decisions across overlapping runs. Changes to its code or configuration invalidate cached decisions. OpenAlex and Semantic Scholar each get five targeted queries of up to 25 records. At most one additional OpenAlex query expands up to five related identifiers from highly relevant OpenAlex results. Provider failures and capped responses are reported by route. Overlapping discovery windows retry missed dates. The specialist jobs retain their existing query budgets and failed-query queues.

Each execution writes `reports/paper_scout/discovery-flow-<run>-<attempt>.json`. Its library and queue counts deduplicate manuscript identities across active tracks. New assessment-eligible papers entered the automatic queue between restoration and the end of discovery. Queue departures can include technical cooldowns. The report also records completed assessments, broad-monitor relevance counts, provider coverage and source failures. Missing stage data is marked unavailable. Discovery counts from overlapping runs measure additions to state, while the arXiv census measures original submissions by date.

Titles and abstracts are embedded with the pinned encoder and scored by one logistic classifier per category ([topic_head.json](config/topic_head.json)). A category admits a paper at 0.80 for the four agentic categories and 0.90 for the broader ones ([research.toml](config/research.toml)). A paper whose best category reaches only 0.60 is admitted when it has public attention: votes, stars, posts or citations. The classifiers were trained on 12,451 arXiv abstracts labelled under the rubric. On two complete held-out arXiv days (940 papers, 368 in scope, labelled by two model families with disagreements adjudicated), 67% of in-scope papers are admitted and 83% of admitted papers are in scope. The previous description-similarity screen admitted 15% at 71% precision. Training data, method and per-category results are in [experiments/topic_screen](experiments/topic_screen/README.md). Papers outside the categories can still appear on the trending pages through a separate comparison with broad AI descriptions. The first run downloads pinned public model weights. Set `PAPER_SCOUT_SCREEN_MODEL` to a local copy for offline screening. The monitor has no scientific credentials or assessment call path. The default feed orders relevant papers by date. A scientific pass depends on the existing manuscript evidence and adjudication gates.

The [popularity leaderboard](https://vernerisirva.github.io/agentmempaper/leaderboard.html) ranks up to 20 papers independently over 48 hours, seven days and 14 days. Each view includes research first published within 90 days. The 30- and 60-day filters also select their own top 20 from the full eligible population. The daily and weekly workflows run `python -m paper_scout collect-attention` using public HTTP reads and the pinned local relevance encoder. The collector stores observations in the existing private root database. The site reads the same scientific status as the research feed. The numerical scores, evidence windows, source coverage and discussion links are exported to `docs/data/leaderboard.json`.

The 48-hour view needs measured growth or dated discussion. The longer windows also count observed HF trending placements once per UTC date. A first star, vote or citation reading supplies a baseline. Scores use observed activity within the selected window. The saturating function is `x / (x + scale)`. Counter gains combine volume (70%) and rate per observed day (30%, minimum one day), with a freshness half-life of half the selected window. Social posts are deduplicated by native ID and each account contributes at most its strongest post per paper. Related HF signals, overlapping citation indexes and multiple repositories each yield at most one source contribution. Each source after the strongest adds an independent-source bonus in proportion to its own strength, so one new star or vote on a second platform adds almost nothing. Papers below 10 points are not ranked. A window longer than the observation history is labelled as such. Per-platform weights, unit scales and the bonus are in `config/research.toml`. The trending feed is a separate view ordered by Hugging Face upvotes, trending positions and citation growth.

HF supplies a global list and date-specific vote observations. Two public Bluesky community feeds and bounded recent and popular HN link searches can introduce papers directly. Unseen IDs are resolved via arXiv or OpenAlex and screened locally. GitHub counts require an HF paper-to-repository link and reciprocal manuscript evidence in the repository introduction. Public data are sampled, and a query cap, outage or unavailable baseline reduces coverage. X recent search requires authorized API access; every ranked paper instead has a live X search link. No paid inference or subscriptions are used for popularity collection.

The ordinary research feed retains its existing Trending sort. Popularity weights and the age half-life are configured in the same file. Each UTC day retains the latest observed upvote count, global list position and source-specific citation count. Upvotes use a logarithm, rank uses a reciprocal logarithm, and growth uses the change per day between observations in the last 30 days. Citation growth uses the largest available within-provider estimate. Observation freshness decays exponentially and older publications receive an additional age discount. Trending details show each weighted contribution. A missing signal stays unknown. Relevance and scientific-quality inputs exclude all popularity fields.

### Most cited

The [Most cited](https://vernerisirva.github.io/agentmempaper/most-cited.html) pages rank papers by OpenAlex citation counts. Citation counts measure scholarly use and are independent of the scientific assessment: they never enter the assessment, its queue order, the research feed or the popularity leaderboard. Four views are offered, each showing the top 50 with category filters and shareable `?category=…&sort=…` links:

1. **Published in the current year** (the default, `most-cited.html`). Only papers first published in that calendar year qualify. The original date is the earlier of OpenAlex's publication date and the arXiv submission month, so a 2026 conference version of a 2025 preprint counts for 2025. A paper whose citing works include earlier years than its own (more than 10 and more than 2% of its citations) is treated as an earlier manuscript and excluded from that year; the page states how many.
2. **Earlier publication years** (`most-cited-YYYY.html`, from 2017). A year Paper Scout observed is ranked from its last weekly reading inside that year and preserved on the first collection of the following year (`citation_year_rankings`), with lifetime counts shown alongside as they keep updating. Earlier years are labelled *retrospective*: they rank current lifetime counts, not counts as they stood at year end. The next year's ranking begins automatically on 1 January. Until a paper of the new year qualifies, its page links to the finished ranking.
3. **All-time classics** (`most-cited-classics.html`): papers first published before the current year, by lifetime citations.
4. **Older papers cited in the current year** (`most-cited-cited-this-year.html`): ranked by OpenAlex `counts_by_year` for the current year, which counts citing works by their publication year rather than the date a citation was indexed. Papers without yearly data are not ranked and are counted on the page.

Each paper shows its total citations, growth since the previous weekly reading (at least six days earlier; nothing is reconstructed before the first reading), citations per month since publication, citations from works published in the current year, categories, Paper Scout's assessment status and links to the manuscript and the OpenAlex record. Rankings sort by total citations, growth or citations per month.

**Collection.** The weekly backfill workflow runs `python -m paper_scout collect-citations` every Sunday. It sends citation-ranked OpenAlex list queries per category and publication year (Computer Science only) and a list of the most cited Artificial Intelligence works, so it can find papers the daily monitor missed. Every candidate passes the library's pinned topic classifier: admitted papers, attention-gated *maybe* papers (citations are public attention) and the broad-AI comparison, shown as "Broader AI & LLM research". Computer vision counts only for the four core agentic categories. Classification results are cached by classifier version. The current year's queries run weekly; earlier years and the all-time queries refresh every 28 days. Every tracked paper's count is then refreshed with batch lookups of 100 identifiers. A run stops at 250 requests or $0.05 of OpenAlex usage, whichever comes first, and the stalest deferred queries run the next week. Without an `OPENALEX_API_KEY` secret, OpenAlex shares a free budget of $0.10 a day per IP address. No language model is called.

**Versions.** Records sharing an arXiv id or DOI, or a title of at least four words and the first author's surname, are one manuscript. The most-cited version is counted; counts are never added, and OpenAlex is the only provider. Current-year papers the library lacks are added to the ordinary assessment queue (at most 60 per run) when the classifier admits them. State lives in the root database's `citation_*` tables. `docs/data/citations.json` exports every view and its coverage.

`build-feed` reads public card exports and the root database's aggregate trend scores. It combines topical labels across matching identifiers, respects suppression, and links to the existing paper detail page. The screened badge requires a current promotion receipt revalidated during the private-state build. Older public exports lack this evidence and appear pending until rebuilt. The feed keeps historical inconclusive outcomes visible. The scheduled build runs this command after the specialist builds. Scientific-quality sorting puts screened papers first and uses a published score when available. Digests and per-track exports remain at their original URLs.

## State Strategy

- Default persistent state: `data/paper_scout.sqlite3`.
- Deep research persistent state: `data/deep_research/paper_scout.sqlite3`.
- Override state with `PAPER_SCOUT_STATE_PATH`.
- Track-specific state can also be overridden with `PAPER_SCOUT_AGENT_MEMORY_STATE_PATH` or `PAPER_SCOUT_DEEP_RESEARCH_STATE_PATH`.
- `data/.gitkeep` keeps the state directory present.
- SQLite sidecar files are ignored: `*.sqlite3-journal`, `*.sqlite3-wal`, and `*.sqlite3-shm`.
- The durable snapshot lives in a dedicated private repository. The transport requires `PAPER_SCOUT_STATE_REPO` and a step-scoped `PAPER_SCOUT_STATE_TOKEN`. It verifies privacy and fails closed on corrupt, partial or inaccessible state. Only an explicit first-run initialization can create new databases when the private release does not exist.
- State writers share one queued workflow-concurrency group. Before each durable upload, the workflow verifies SQLite integrity, checkpoints WAL mode into the main database, switches it to rollback-journal mode, and removes sidecars. Do not delete the `paper-scout-runtime-state` release while scheduled workflows are active.
- Uploads use unique private staging names. A transient upload failure retries the same archive up to twice. The transport verifies the downloaded bytes and rechecks the previous generation before assigning the final immutable name. Unverified uploads are excluded from restore.
- If all writes fail after paid work, keep the pre-dispatch reservation in place and reconcile the workflow report with the private generation before retrying. A paid paper whose receipt could not be recovered is held for review across its known aliases. An aggregate outcome cannot substitute for a scientific receipt.
- Before staging generated output, both workflows reject files at or above 95 MiB with a clear diagnostic. Runtime state is explicitly excluded from `git add` and checked again after staging.
- CI live smoke uses a temporary state path so validation does not mutate the daily state file.

Local smoke-test state files that contain no useful real paper data should not be committed.

## Notification Semantics

Paper Scout enforces "not before found" through the `notifications` table:

- canonical identity prefers DOI, then arXiv ID, Semantic Scholar ID, OpenAlex ID, then normalized title + first author + year;
- only papers that are relevant or maybe relevant and not already notified are included in a new digest;
- papers are marked notified only after digest generation succeeds and enabled notifications succeed;
- when email and webhook notifications are disabled, successful digest writing is enough to mark papers notified;
- if email or webhook notification is enabled and fails, papers remain unnotified so the next run can retry;
- rerunning the same fetched data should not duplicate digest entries or notifications.

## Environment Variables

Required: none for deterministic local operation.

Optional source settings:

- `SEMANTIC_SCHOLAR_API_KEY`: raises Semantic Scholar rate limits. In GitHub Actions, add a repository secret with this exact name; the workflow passes it through to both live smoke validation and the daily run.
- `OPENALEX_MAILTO`: polite-pool contact email for OpenAlex.
- `OPENALEX_API_KEY`: optional free OpenAlex key. Weekly citation collection uses its own $1 daily allowance instead of the $0.10 shared per IP address.

Optional state/output setting:

- `PAPER_SCOUT_STATE_PATH`: override the SQLite state file.

Optional OpenAI-compatible classifier. While OpenAI is suspended, an OpenAI base URL counts as unconfigured:

- `PAPER_SCOUT_LLM_API_KEY` or `OPENAI_API_KEY`
- `PAPER_SCOUT_LLM_PROVIDER=auto`
- `PAPER_SCOUT_LLM_MODEL`
- `PAPER_SCOUT_LLM_BASE_URL`, default `https://api.openai.com/v1`
- `PAPER_SCOUT_QUALITY_LLM_MODEL`, optional model override for scholarly-quality validation; it reuses the same provider, API key, and base URL

Optional notifications:

- `PAPER_SCOUT_WEBHOOK_URL`
- `PAPER_SCOUT_SMTP_HOST`
- `PAPER_SCOUT_SMTP_PORT`
- `PAPER_SCOUT_SMTP_STARTTLS`
- `PAPER_SCOUT_SMTP_USERNAME`
- `PAPER_SCOUT_SMTP_PASSWORD`
- `PAPER_SCOUT_EMAIL_TO`
- `PAPER_SCOUT_EMAIL_FROM`

Secrets are never written to smoke reports. If Semantic Scholar returns HTTP 429, Paper Scout treats it as a source warning rather than a run failure. Configure `SEMANTIC_SCHOLAR_API_KEY` for higher rate limits; if rate limits still occur, the run continues with arXiv/OpenAlex and any other available sources.

## Digest Quality

The daily run writes an advisory report:

```text
reports/paper_scout/digest-quality-YYYY-MM-DD.md
```

It flags likely false positives when digest papers mention infrastructure-memory terms such as GPU memory, CUDA memory, memory bandwidth, memory allocation, memory-efficient attention, operating-system memory, or database memory without strong agent-memory terms such as agent memory, LLM agent, autonomous agent, deep research agent, persistent memory, episodic memory, semantic memory, Engram, or parametric memory.

This report does not fail the workflow by default. It is a triage aid for keeping the daily digest useful.

## Scholarly Quality Assessment

Paper Scout separates topical relevance, publication status, and scientific-quality screening across `agent_memory`, `deep_research`, and `engram`.

**Main-library admission:** `relevance_decision == relevant AND scholarly_quality.status == pass`, subject to explicit curation exclusion/suppression. Discovery remains broad. Pinning, a score override, a DOI, peer review, or institutional affiliation cannot bypass this rule. Ranking uses topical relevance and the existing date/New ordering; quality is a gate, not a prestige leaderboard.

The existing versioned `QualityAssessment` and SQLite assessment history are reused. Scientific status is `pass`, `uncertain`, `insufficient`, or `not_assessed`. Additive card-v2 fields retain status, concise rationale, uncertainty, gate version, assessor, timestamp, source hash, full-text scope and URL. Publication status (`peer_reviewed`, `preprint`, `repository_only`, `unknown`) has separate source evidence. Venue metadata is an inference about publication, never a quality pass; DOI registration and repository labels do not demonstrate external review.

A manuscript-based pass requires located evidence of contribution clarity, methods, validation addressing the central claims, appropriate comparisons or a justified absence, claim/evidence alignment, and limitations. Expectations depend on paper type: theory, surveys and conceptual work need suitable scientific argument or synthesis, not necessarily experiments. Public code is helpful, not mandatory. Author identity, affiliation, employer, university, country and prestige are not quality criteria. Strong independent preprints and repository manuscripts can pass; weak institutional or peer-reviewed work can fail. Screening does not prove scientific correctness.

New assessments use `quality-promotion-v2` / `dual-promotion-v4`. The primary assessor
and an independent adjudicator each read the manuscript on their own. Admission requires high
relevance, primary pass, adjudicator pass, valid canonical provenance and no suppression.
Disagreement or an unsupported overclaim leaves a review candidate; it is not a technical
failure. There is no target pass rate and no obligation to classify every paper.

The assessor returns compact contribution, method, evaluation, alignment, limitations,
rationale and evidence-ID fields. Under `dual-promotion-v4` the adjudicator is blind:
its request carries the canonical context and nothing of the primary's, so agreement
between the two is evidence rather than deference. Under `dual-promotion-v3` the
adjudicator read the primary's final assessment and vetoed 3% of primary passes (8 of
246). Eight recent arXiv papers the primary passed were each also given two planted
defects: test-set tuning with the best of 20 seeds reported, and an admitted loss to the
strongest baseline. The primary withheld every defective version, so no gate
configuration passed one; alone, the blind adjudicator passed 2 of 14 judged defective
versions and the anchored one 1 of 15. On the unmodified manuscripts the anchored
adjudicator passed all 8, and the blind one 2 of 7, with manuscript-specific blockers
such as a headline gain that is not significant after correction, or training and
evaluation on the same pool. Those papers have no ground truth, so this measures
deference, not accuracy; expect a markedly lower pass rate than v3's. Hidden reasoning
for the blind adjudicator passed 4 of 8 unmodified and 1 of 13 defective versions,
moving verdicts in both directions for about 40% more cost, so it stays off. The
scripts and raw results are in [experiments/blind_adjudication](experiments/blind_adjudication/README.md). Passes written under v3 keep their
decision and are labelled as passes of the earlier gate; the feed's screened status is
reserved for the current gate. No hidden reasoning is shared or retained.

A deterministic scan looks in the extracted text, hidden white text included, for
instructions addressed to AI reviewers: a request for a positive review, to recommend
acceptance, or not to mention weaknesses, and "ignore previous instructions" when review
vocabulary follows it. Both models read the same text, so they cannot be relied on to
resist it together. A match blocks promotion and is recorded in the receipt, which is
rescanned when the row is read. It checks known phrasings only; a reworded instruction
passes it and is left to the models. Over 103 cached manuscripts and 28 recent papers on
prompt injection and AI-assisted review, the only matches were four papers about hidden
reviewer prompts, which quote them; such papers need a manual decision. Historical claim parsers,
numeric matching, role keywords and score caps do not control this admission path.

`probe_promotion_schema.py` reports the two wire contracts offline. Use the
reserved assessment-only workflow with a small attempt limit for a live check.
The retired standalone live probe cannot charge a key outside the daily ledger.

`check_stored_assessments.py` is a read-only operator check over every stored
assessment: it loads each row, revalidates completed promotion receipts under the gate
version that produced them, and reports the version combinations held. It writes,
migrates and repairs nothing — an unreadable row is reported, never rewritten. The
databases are private and uncommitted, so it is not a CI gate and skips an absent
database. Run it after any change to assessment versioning, receipt validation or the
promotion schema.

### Evaluation independence

Both roles also answer an `evaluation_independence` dimension, independently: what signal
shaped the system under study through training, tuning, selection, filtering, repair,
reward or any other adaptation; what signal established the headline reported outcome;
whether the two are materially independent; what evaluator-independent measurement the
manuscript reports; and whether that measurement supports the headline claim. The
adjudicator reaches its own judgment and never inherits the primary's.

Where the same evaluator, or one materially dependent on it, supplies both the
optimization signal and the headline measurement, the reported gain is expressed in the
currency it was optimized for. Promotion then needs corroboration that does not depend on
that evaluator and is actually present — blinded human or expert assessment, inter-rater
agreement, evaluator calibration, a held-out or separately calibrated judge, an objective
external metric, an established external benchmark, or another genuinely independent
measurement. An unresolved answer establishes no more than silence does. The
principle is independence, not any particular evaluation technology, and the same
question applies to reward models, learned evaluators, automated graders, self-evaluation,
heuristic scores, synthetic labellers and model-generated validation criteria.

Presence of an independent measurement does not settle the question: its **direction**
does. A measurement that fails to corroborate the headline gain, or moves against it, is
a major concern rather than supporting evidence. An evaluator used only to report a final
outcome, with nothing optimized against it, is not circular by itself, and an optimization
loop whose headline outcome is established objectively is judged on that objective
outcome. Where the manuscript is silent, the claimed independence is unestablished — that
is scientific uncertainty, never evidence that no problem exists.

Deterministic code reads only the values each role declares and never its prose: no
keyword list, phrase match or lexical heuristic decides scientific validity, and the
judgments themselves belong to the two scientific roles. What the code holds each role to
is the consequence of its own declared values — material reuse where corroboration is
anything other than actually present, and independent evidence contradicting the claim
under reused or unresolved signals, are major concerns; where reuse is present or unresolved, "no concern" is available only when
independent corroboration is both present and supporting, because silence, an unresolved
answer and partial support are all unestablished rather than clear; and a major concern
cannot accompany that role's pass. Judge-based work is therefore not rejected as a class:
what is withheld is unsupported reuse, not the use of an evaluator.

The default pinned pair is `gemini-3.8-flash` as primary assessor, served by Google
through `GEMINI_API_KEY`, and `deepseek/deepseek-v4-pro-0813` as independent adjudicator,
served by OpenRouter through `OPENROUTER_API_KEY`. Each role resolves its own provider,
endpoint and credential, so the two scientific judgments never share an account. A base
URL must match its provider's exact host, which keeps one provider's credential off
another's endpoint. Set `PAPER_SCOUT_QUALITY_LLM_MODEL` and
`PAPER_SCOUT_QUALITY_ADJUDICATOR_MODEL` to configure the pair from the explicit versioned
family allowlist; same-family pairs, rolling aliases and models with no known provider
fail closed. Adding a model requires reviewing its family, provider, capabilities and
price cap. Missing either credential leaves the paper unassessed with zero calls. No
credentials are committed, serialized into receipts or published.

Both providers receive temperature 0 and a strict JSON schema. Gemini 3.8 Flash
uses `reasoning_effort=low`, its [lowest supported thinking level](https://aistudio.google.com/docs/thinking).
The Google compatibility endpoint rejected `none` in December 2026. Historical
deferred primary requests are reconstructed with their original setting solely
to verify their stored request hashes. OpenRouter reasoning stays disabled.
The assessor retains only the final answer and numeric usage, including any
reported reasoning token count. Hidden reasoning is never forwarded or stored.
DeepSeek adjudication excludes the Alibaba route after repeated paid responses
omitted required JSON fields on December 18. The exclusion applies to all
[variants of that route](https://openrouter.ai/docs/guides/routing/provider-selection)
and to the constrained price check. Recheck schema compliance on a controlled
sample before re-enabling it. OpenRouter enforces server-side price caps.
Gemini spend is bounded by its
allocation instead and its reported usage carries tokens without a per-call charge.
Such a call records `billing_cost: UNKNOWN` with an explicit allocation basis rather
than a fabricated monetary amount.

Every new receipt records which provider, model and family served each role, and the
stored pair must match the pinned mapping. Because only one provider serves each pinned
model, binding the model in a receipt also binds its provider, and an accidental
cross-provider call is rejected rather than silently accepted. Retired pairs remain
listed, so `dual-promotion-v1` receipts written by the previous
`deepseek/deepseek-v4-pro-0813` and `anthropic/claude-sonnet-4.6` pair stay readable and
auditable under their original configuration. A retired receipt cannot borrow the newer
provenance, and the newer gate cannot omit it.

The evaluation-independence dimension is versioned the same way. `dual-promotion-v3`
and `dual-promotion-v4` receipts record `independence_contract: evaluation-independence-v1`; `dual-promotion-v1`
and `dual-promotion-v2` rows predate the dimension, must not carry it, and are reread
under the schema and contract that produced them. Their stored decisions are historical
records and are never reinterpreted under the newer rubric. Because the rubric and
response schema changed, the assessment and rubric versions moved with them, so a routine
reassessment run no longer treats a historical **non-pass** row as current; a stored pass
is still excluded on its own. The reviewer-directed instruction scan belongs to
`dual-promotion-v4` alone in the same way: its receipts must carry the scan and earlier
receipts must not. The promotion rule itself — high relevance, primary pass,
adjudicator pass, valid provenance, not suppressed — is unchanged.

There are at most three calls per paper: one primary and at most two adjudications.
Only an adjudicator final-response contract violation (syntax, schema, structure, or a
misquoted manuscript identifier, which was 6 of 116 calls in the v4 probes) permits one
fresh adjudication from the original canonical context. The failed judgment
is never supplied to the retry, repaired, sliced or used to force the retry's conclusion.
An independently valid retry decides promotion normally; another invalid response fails
closed. Primary, transport, returned-model and provenance failures are not retried.
HTTP transport still allows exactly one attempt per call. Each request is
bounded to 600,000 serialized bytes and 4,096 output tokens. OpenRouter provider price
caps are enforced; unsupported schema/price parameters fail closed. The 180-second HTTP
socket timeout is not a total wall-clock deadline. Usage records retain unknown costs as
unknown. Before live work, freeze a manifest and reserve the bounded cost under an
approved batch ceiling, including any retry. The
[original cost manifest](experiments/manifests/quality-promotion-gate-2026-09-17.json)
retains its historical two-call protocol. A maximum-size adjudication reserves about
$1.02 at the broad DeepSeek price caps, using one input token per wire byte and the
capped output, so the run budget offers such a manuscript only the restricted route,
about $0.16. This is a conservative reservation, not an expected invoice. Manuscripts of
up to 450,000 eligible characters are assessed whole; at 180,000, 14 of 400
assessments failed coverage, including the flagship regression paper 2611.21885.

Both response schemas retain a maximum of 24 distinct evidence IDs. The constant was
introduced with the dual gate without a recorded numerical derivation. It is retained
as an engineering budget: six existing quality dimensions times an allowance of four
blocks (direct support, methodological detail, comparison/validation, counterevidence).
These are planning allowances, not per-dimension quotas or scientific sufficiency rules.
At 23 characters per ID, 24 IDs require about 625 compact JSON bytes; the two-role union
has at most 48 source blocks. Existing cards/sidecars store that union without per-field
references, so a larger evidence mapping/schema redesign is unnecessary. There is no
scientific, UI or database requirement for exactly 24, and no evidence-count target.
The adjudicator must select the smallest sufficient set for its decision, blockers and
major dimensions; the scientific rubric and traceability requirements are unchanged.

The same schema supplies generation and runtime validation (`maxItems: 24`,
`uniqueItems: true`, strict JSON output and required provider parameter support).
The adjudicator prompt also states the limit explicitly. Generation enforcement is
endpoint-dependent: [OpenRouter documents varying strictness](https://openrouter.ai/docs/guides/features/structured-outputs),
and [Claude's native schema subset](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)
does not enforce array constraints beyond limited `minItems`. The observed endpoint
accepted the schema but exceeded the cap. Runtime validation remains authoritative;
no schema downgrade or response-healing plugin is used.

Completed dual-gate judgments use `canonical-response-v1` receipts for both roles.
The boundary is strict JSON parsing → unchanged schema/identity validation → sorted-key,
compact JSON serialized as UTF-8 → SHA-256. JSON layout and object-key ordering are
insignificant; array order, all fields and every string character remain exact. Duplicate
keys, non-JSON constants, invalid Unicode and unsupported fields fail closed. Decision
enums remain exact (`" pass "` is invalid); scientific prose and source excerpts are never
trimmed or Unicode-normalized by the receipt layer. Canonical manuscript excerpts bypass
the legacy optional-display-text trimmer, preserving source hashes and offsets.

Private runtime receipts retain each exact final-response content string and its raw
hash separately from the canonical hash. A further checksum binds that hash to the run,
role, model, context and request hash. New receipts additionally declare
`adjudicator-contract-retry-v1`: each attempt binds its exact raw response hash, sequence,
status, schema/syntax error category, usage, role/model/context and request to the run.
Completed retry receipts revalidate the rejected response as a contract failure, require
one primary success plus a final adjudicator success, and reject a third adjudication.
All attempts and their reported/unknown costs remain private. Historical two-call
receipts retain their original validation contract. Completed non-promotions receive the same checks,
and displayed rationale/limitations must match the recorded judgments. These checks
detect inconsistent data, not malicious replacement of every audit record and checksum;
they are not provider signatures. Hidden reasoning is not retained. Raw content and
receipts are excluded from public cards. Existing historical gate formats remain
unchanged; no successful dual-gate rows predate this receipt contract.

### Scientific manuscript coverage

New production calls require a deterministic `coverage-v2` preflight. Page boundaries,
numbered hierarchy and standalone heading shape define section ranges; heading semantics
only label their roles. Unfamiliar body headings remain visible, and a References label
cannot exclude later prose: only citation prefixes with an author-style start and an
inline bibliographic locator are excluded. Wrapped citations, ambiguous continuations,
and other back matter are retained conservatively. The STAR METHODS regression uses the actual 21-page structure with synthetic
prose; no scientific decisions are embedded in fixtures.

Selection includes all detected scientific body/appendix text when it fits. Under pressure,
round-robin selection balances roles and contiguous section prefixes in source order;
`max_section_characters` bounds selection chunks, not the total inclusion of a method.
References do not consume the body budget. Internal metadata records extracted/missing,
scientific, selected and omitted pages, per-section character accounting and omission
reasons, roles, budgets, versions and the exact input hash.

Any extraction gap, missing page, absent body structure or omitted body text returns
`text_coverage_failure` with public status `not_assessed` before either scientific model
is called. Partial excerpts remain diagnostic only; there is no approved partial-coverage
scientific decision. This conservative technical rule does not infer that a paper lacks
methods, alter the rubric, or relabel historical judgments. Previously stored receipts
retain their original contract and remain readable.

### Historical compatibility and bounded reassessment

Historical assessments, calibration, Batch 2 and both recoveries retain their original
schemas and outcomes. Existing passes are not automatically removed or reassessed.
New decisions append with a run identity; saving the same run is idempotent. A single
manual JSON import cannot earn a new dual-gate pass. The old import/semantic APIs remain
available only under explicitly historical assessment versions for compatibility.

Engram remains deterministic by default. Deterministic runs cannot promote. Explicit
live reassessment requires model configuration, budget and a bounded selection:

```bash
# Read saved assessments without acquisition or calls:
python3 -m paper_scout reassess-quality --track engram --report-only
# At most two deterministic diagnostics, no paid calls:
python3 -m paper_scout reassess-quality --track agent_memory --limit 2 --no-llm
```

Neither Batch 2 nor Batch 3 is run as part of this redesign. The
[Batch-3 protocol](experiments/manifests/batch-3-promotion-protocol-2026-09-17.md)
is prepared without a roster and requires a separate frozen execution task.

Full-text acquisition reuses the bounded downloader and extraction cache: explicit PDF, arXiv, Zenodo file metadata, Semantic Scholar and OpenAlex locations. Network timeout, download size, redirect, page, character and prompt bounds remain enforced. Page continuations and architecture/protocol sections are retained. `--full-text` explicitly enables acquisition for a track such as Engram; `--force` refreshes an existing decision and PDF cache. PDFs/cache/state stay outside Git and public output.

Reports include run assessments and `library-quality-YYYY-MM-DD.json`: relevance-high counts, each scientific status, main admissions, repository-only population/evaluations and reasons for non-admission. Every newly generated research-card sidecar is schema-validated. `jsonschema` is now a runtime dependency (previously test-only).

### Zenodo example

Record [22735829](https://zenodo.org/records/22735829), *Structured Episodic Memory (SEM)* by Berat Araç, was fetched from the public API and its 13-page manuscript inspected on 2026-09-16. The API labels it a preprint, with no creator affiliation; the PDF cover says Independent Researcher. It is classified `repository_only` because no external journal/conference publication is documented. The manuscript supports a scoped scientific pass through explicit methods, numerical paired ablations and limitations; results were not independently reproduced. Small seed counts, engineered Pong tasks and absent conventional RL baselines limit generalization. Topically it is an adjacent Agentic Memory review candidate, and outside Deep Research/Engram. The curation correction is about topical fit, independent of quality and affiliation. The factual fixture retains metadata, file checksum and manuscript evidence, excluding mutable counters.

## Daily reading list

[`docs/today.html`](docs/today.html) answers one question: which papers should I read
today, and why. It is separate from the scientific review and changes nothing there.
Stage 1 of the rollout was approved on 23 December 2026. The homepage, the Radar and
the assessment queue are unchanged.

**What is scored.** Every paper submitted to the four core arXiv categories, new library
papers from the other sources, and up to 40 a day from neighbouring fields. The topic
filter does not apply. Reserved papers are recognised by identity and never sent. A
paper without an abstract waits up to 14 days, and a paper that could not be scored is
tried again for a week. If arXiv does not return a complete day or papers are still
unscored, the page says so. An abstract that addresses its reviewer is scored alone.

**How it is ordered.** One Gemini request reads 24 titles and abstracts and scores six
scales. Each score becomes a rank against a fixed set of 400 papers
([`interest_reference_v1.json`](config/interest_reference_v1.json)), so days stay
comparable. The weights are relevance 35, novelty 25, inspiration 20, credibility 15
and community 5. Agent evaluation, silent failure detection and epistemic calibration
count as very high interests. The scoring prompt still calls them high. At read time,
the adjustment maps the 65–85 relevance band to 80–100 and keeps the original scores
intact. New lists record the three topics under `raised`. Older lists keep the scores
originally shown. Reranking can also change the scores of other papers compared
alongside these three topics. The "top" share shown for topic fit compares
the moved value with reference papers that were not moved, so it is generous for these three
topics. Inspiration is the best two of transferable method, unexpected
connection and open question, whatever the topic. Votes can only help. The best 36 are
then compared side by side. The list holds five picks, five reserves and at most one
wildcard, with two papers per topic and one per story. A wildcard must name people from
another field, profession or public role who would do something differently. Many days
have few such papers, so its place can stay empty.

**Who says what.** A result is shown only in the authors' words. The writer names the
sentences of the abstract that report the main finding, and the one that limits it most.
Code copies them ([`authors.py`](paper_scout/authors.py)): whole sentences in one unbroken
piece, with the neighbour they lean on ("Under this protocol …") and the one that takes
something back ("However, …"). A limit from elsewhere in the abstract stands apart. LaTeX
becomes readable signs, groups become parentheses, and a sentence with a command that the
code does not know is never quoted. The model writes only what is marked as AI: what the paper is about, why it might matter to
the reader, an idea to try and a caution about the evidence.

**What is checked.** Generated text may not tell a result. Code rejects numbers, common
wording that reports an outcome, unfaithful quotes and meanings for an abbreviation that the
abstract does not give. A separate request then judges each statement, and whether the
quoted sentences could mislead when read alone. One repair is allowed. A statement that
fails again is left out. A sentence or quotation that a check rejected once stays rejected,
also when it returns inside another text or with less around it. If the quotation fails, the
page shows the authors' opening sentences instead. Copied sentences cannot credit a finding
to the wrong experiment, so the second paid check that looked for this is gone. These checks
reduce errors and do not exclude them.

Until 27 December 2026 the finding was a generated summary, and 13 of the 40 explanations
written that way had to be withdrawn. Lists from that time now show the sentences each summary was made from and the two
before them. Their other AI texts are older too and may restate a result, so the card says so.

**What happens to a wrong explanation.** Its wrong statements are listed by fingerprint in
[`interest_withdrawn.json`](config/interest_withdrawn.json). From then on every list, old or
new, shows the authors' own words and says why. Publication stops if such a statement would
appear again. The match is by exact wording, so list only distinctive statements. A paraphrase
of the same error is not recognised. The original output stays in the private state for audits.

**What stays separate.** Each card shows the authors' finding, the AI texts, relevance to
the reader, methodological limitations and the scientific assessment as separate fields,
and what each of the two AI readers said. The full-text review never moves a new paper in
this list, and doubts never remove one. A paper that nobody has assessed, whose review
failed for a technical reason or whose version changed is *awaiting assessment*. That is
missing evidence and is never worded like *disputed* or *did not pass*, which are findings.

On today's main cards, expand **Author quotes** to read the evidence, personal
relevance, research suggestions, reviewer comments and related papers. The current
scientific decision, limitations and manuscript links stay visible. A withdrawn
explanation gives way to the authors' opening words and a visible withdrawal notice.

**Reviewed papers.** A second section
([`interest_reviewed.py`](paper_scout/interest_reviewed.py)) names up to three papers that
two AI readers have already read in full. Only results on the public Radar are used, and
nothing is reviewed for it. A paper needs a relevance of 80 of 100. Each has its own topic.
One of the three may be disputed, if its novelty or its ideas are among the best fifth, and
it gets the last place when it fits almost as well as the next paper. A paper that a list
has shown returns only when its assessment has changed, at most one a day. The
section is a workflow step of its own after the list and its report are stored, so not even
a crash there can change, cost or hold back the list. A second run of the day keeps the
papers that the first one chose. Choosing is free. The explanations of its cards are written
and checked like all others, from what the list left of its share and for at most $0.25 a
day. While the list may need a second run, $0.50 stays free for it, and after a list that
was cut short nothing is asked. Related papers come from the local encoder. Papers listed in
[`interest_held.json`](config/interest_held.json) wait.

**What changed since the last visit.** The page carries the present assessment of every
paper on a list of the last two weeks. The reader's own browser remembers what it showed
and names the papers assessed since. Nothing is sent anywhere.

The normal daily run starts the [workflow](.github/workflows/interest-feed.yml) at its
end, whether or not it succeeded. The fallback cron is a second try. It spends only the
[interest feed share](#interest-feed-share). Scores, texts and receipts stay in private
`interest_*_v1` tables.

## Historical interest scores

On 23 December 2026 the owner conditionally approved scoring the older library as well.
[`interest_history`](paper_scout/interest_history.py) scores papers that the topic filter
called relevant or doubtful, newest month first, with the same prompt and scales as the
daily list. The archived computer vision library, reserved papers and papers without an
abstract are not sent.

**Hidden papers come last.** Keyword discovery stored about 40,000 records as irrelevant by
word patterns alone. Before each run, `python -m paper_scout.interest_history recover` shows
the topic classifier all of them that have an abstract. That is local, free and takes seconds.
It lists what the classifier admits, 7,702 papers on 26 December 2026, in the private table
`interest_recovered_v1` with the topics, the classifier's score, the old reason and the day.
As in discovery, a likely paper needs public attention to be admitted. A paper that the
library holds under another record is not listed. One that only the archived computer vision
library also holds is.

In a blind sample, 27 of 40 hidden arXiv papers fitted the topics, 16 of 25 hidden records
from other sources and 25 of 40 relevant papers of the library. Of 15 that stay rejected none
fitted fully. `progress` counts them apart, as `recovered` (arXiv) and `recovered_other`, and
every library paper is asked about before the first of them. Their library rows keep the old
decision, so they enter neither the public library nor the paid review queue. A paper hidden in
the last two days also goes to the reading list intake, like any new library paper, and can
appear on the public list. Whichever comes first scores it, and the other uses that score.

It runs [after the day's list is finished](.github/workflows/interest-history.yml) and
spends what is left of [that day's share](#interest-feed-share). Each answer is saved at once in
`interest_scores_v1`, which is also the progress: a scored paper is never sent again, and
the next run continues with the rest. One paper with several library records is sent once.
A paper that two answers left out is asked about alone, and after four it is given up
and counted. New papers keep priority: history waits while many of the day's papers are
unscored, and leaves $0.50 for a second list if arXiv's listing was incomplete.

Requests ask for Google's half-price
[Flex tier](https://ai.google.dev/gemini-api/docs/flex-inference), which may refuse when
Google is busy. The full price is held first, and only an answer that itself reports
`flex` is charged half. After one refusal the rest of the run pays the normal price.

`python -m paper_scout.interest_history progress` prints the counts. The scores stay in
the private state. They publish nothing and change no assessment, receipt, queue or list.

## Automatic paper assessment

Scheduled runs use Gemini to assess each manuscript and DeepSeek to adjudicate it
independently. No manual paper review is required. The main library still requires a
valid scientific pass, and a pass still requires **both** models to pass the manuscript.

Since 2026-12-11 the adjudication is conditional (`dual-promotion-v5`,
`conditional-adjudication-v1`). Gemini assesses every eligible manuscript in full. When
Gemini returns a valid pass, DeepSeek assesses the same manuscript blind: its request
carries the manuscript and its identifiers, never Gemini's verdict or rationale. When
Gemini returns a valid uncertain verdict, promotion is already impossible, so the paid
DeepSeek call is normally skipped and the result is recorded as a **primary-only**
assessment. A reproducible 10% sample of those uncertain verdicts is still adjudicated
as an audit: the draw is the first 32 bits of the SHA-256 of the sample version,
canonical id and manuscript hash, modulo 100, so it cannot depend on the verdict and
anyone can recompute it. Each run record
reports audit disagreements (DeepSeek passing what Gemini did not) for the run and
cumulatively, which estimates how often Gemini withholds papers DeepSeek would promote.
A manuscript that carries text addressed to AI reviewers cannot be promoted, so it
is neither adjudicated nor audited. A technical failure or a malformed Gemini
response is never treated as a judgment; it stays under the bounded retry policy.

If DeepSeek cannot run after a valid Gemini pass (the daily allowance is spent, the
provider fails, or no valid answer is available after permitted attempts), the validated primary
judgment and the manuscript context are kept as an **adjudication deferred** row. A
later run gives pending second reviews priority in the recent and trending lane. Each
resumption uses at most one DeepSeek call and reuses the stored manuscript and Gemini
judgment. A budget stop before dispatch leaves the stored row unchanged. The deferred receipt is revalidated from its raw responses and
bindings first, and the adjudicator's request is rebuilt from the stored manuscript
context and coverage only if it reproduces the primary's bound request hash, so nothing
edited in storage can reach the blind adjudicator. A row that fails these checks is
refused before any paid call and the paper returns to an ordinary fresh assessment. Only
a deferral that made no adjudication request is a budget deferral; one that followed a
paid attempt is technical and counts against the bounded retry budget. Each resumption
is a model-consuming attempt counted against that day's limits. Because the rebuilt
request must match byte for byte, a deploy that changes the assessment prompt turns
pending deferrals into fresh assessments (one free Gemini call each) rather than
resuming them under a prompt the primary never saw.
Assessments written under `dual-promotion-v4` and earlier keep their original meaning;
a v4 pass and a v5 pass meet the same standard.

The assessment status page distinguishes **Awaiting AI assessment**, **Awaiting second
AI review** (deferred), **First AI review inconclusive** (primary-only), **AI
assessment inconclusive** (both models read it), and unavailable assessments from
possible topical matches. An inconclusive scientific result, primary-only or not, is
retained, not repeatedly assessed until it passes.

### Serving-provider monitoring

The coverage page compares the latest reconciled scheduled or clock-driven science
day with measured days in the previous 14 UTC dates for the same model pair and
conditional policy. Manual dispatches, recovery, unknown workloads and experiments
are excluded from this comparison. Historical reports without individual route
judgment counters contribute only pooled decisions and available response counts.
Missing or inconsistent breakdowns stay unknown. Public metrics use a fixed list
of names. Unrecognized provider strings become “other” and missing names become
“unattributed”. A previously anonymous bucket retains its original label.

Each timed OpenRouter call counts once, including contract failures and retries.
Only the successful adjudicator of a completed pair gets a scientific judgment.
Objections divide withheld passes by completed required adjudications. Disagreements
add uncertain-primary audits to the denominator and their disagreements to the
numerator. Historical comparison uses the same server after 50 required judgments
and falls back to the full earlier mix for smaller or unidentified routes. To check for differences
in composition, the dashboard also applies earlier objection rates within each
queue and prompt length band (below or at least 32,768 tokens) to current papers.
It reports only common strata with at least five historical judgments. Topic, time,
methodological difficulty and routing selection can still confound the comparison.

Investigate a change in objection rate of at least 15 percentage points when the
two 95% Wilson intervals do not overlap. Other flags cover a 30-point call-share
shift, disappearance from a share of at least 15%, or a doubling or halving of mean
cost or latency. The respective denominators must reach 15 current and 50 previous
observations. Missing attribution and explicit no-endpoint refusals are diagnostic
flags at any count. The latter can reflect price limits. These are exploratory
warnings, without correction for repeated monitoring. A drop in traffic cannot establish
an outage or a change in model quality. Flags never alter scientific
decisions, routing, funding or retry behavior.

### Shared daily limits

All scientific workflows use the same private UTC day claim. Persist the claim
before inference. For manual work use the workflow dispatch inputs. Never start a
paid run from a stale or fresh local database. The limits are **$10 Google,
$5 OpenAI, $3 OpenRouter and $18 combined**. Independent caps are additive
and no balance moves between providers. Ordinary work shares 300 starts.

**OpenAI is suspended.** On 21 December 2026 the owner suspended all Paper Scout
use of the OpenAI API until they explicitly authorize resumption. Its effective
allowance is $0. Reports publish a $0 OpenAI limit and a $13 combined limit.
The ledger refuses every new OpenAI reservation, whatever the model or purpose.
The HTTP client, the classifier settings, the batch API and the experiment
senders refuse before any connection opens. The runner and benchmark refuse before
reading a key. The selector for the frozen corrections chooses no new request.
The batch API refuses polls too, so no batch may be outstanding.
The $5 accounting ceiling stays, so a disputed call still counts in full. An
earlier hold keeps counting. If this ledger cannot price it, as with the Astra
correction, it settles only at its maximum or as disputed; its own operator holds
the reviewed price. Nothing moves to Google or OpenRouter. Only a reviewed change to
[`provider_suspension.SUSPENDED`](paper_scout/provider_suspension.py) ends it. Each
benchmark request also consumes one slot, tracked separately from library outcomes.
Only the [pinned December 19 study](experiments/preliminary_reviews/README.md)
could reach 398 that day. Its 100 calls earned no scientific completions.

#### Interest feed share

On 23 December 2026 the owner approved a separate share for the interest feed inside
these limits. No limit rises: $10 Google, $3 OpenRouter, $0 OpenAI, $13 combined.
[`interest_budget`](paper_scout/interest_budget.py) may commit at most $2.50 of
Google's $10 per UTC day. It first leaves $4.50 for science, less what science already
used that day, and $0.50 for recovery. OpenRouter's $3 always stays with science.
[Historical scoring](#historical-interest-scores) spends from the same share and adds
nothing to it.

On 25 December 2026 the owner raised the share to $4.00 for the UTC days 26 to 30 December,
so that historical scoring can finish before Google's price doubles. From 31 December it is
$2.50 again without any further change. The limits and both reserves stay as they are, and
the day's new papers are still scored before the older library.

Each run takes one hold, recorded as spent, and saves it before the first request.
Requests move their maximum out of the hold and return what they did not use. An
interrupted run therefore costs its whole hold and leaves nothing open. If it could have
crossed midnight UTC, the hold counts on both days.
The hold does not use the scientific day claim, so neither side can block the other.
Both count against the same Google limit. The one exception is a bill that cannot be
trusted, such as an answer from another model. As for a scientific request, it closes
Google for every use until someone reconciles it. These rows carry `benchmark=2`: they
use no paper or experiment slot, and they do not count as scientific spending.
The feed runs after the day's scientific run, so science spends first. Google's
price doubles on 1 January 2027, and the ledger charges the new price from 31 December.
If science then uses $8, at most $1.50 is left for the feed,
and papers it cannot score wait for the next day.

#### Preliminary notes and rollback

The expanded December 19 experiment failed its citation and limitation checks.
Recurring publication is disabled. Neither the repository variable nor a workflow
dispatch can approve a route. A future release needs a fresh blinded evaluation,
independent review and a reviewed policy change to `recurring.APPROVED_ROUTE`.
The second switch is `PAPER_SCOUT_RECURRING=discovery-notes-v1`. Clear it to
stop new jobs and hide scheduled notes on the next full feed build. Keep all
charges and private receipts. Manual experiments stay private. The original two
published pilot records retain their existing provenance.

After qualification, only a successful first scheduled main run with positive,
same-day scientific receipts can start a follow-up. It uses the repository
writer lock. A manual publication or recovery cannot trigger inference.
The first rollout covers primary-track v1 sources with cross-track exclusions.
The ordinary scheduler prioritizes fresh core research, serves other fresh work
by deadline and rotates an oldest-first historical slot. Reading priority remains
independent of subject tier, scientific reliability and popularity.

| Allocation setting | Default | Scope |
|---|---:|---|
| `PAPER_SCOUT_SCIENCE_SLOTS` | 100 | Protected including work already done |
| `PAPER_SCOUT_SCIENCE_GOOGLE_USD` | 6 | Protected including settled science |
| `PAPER_SCOUT_RECOVERY_SLOTS` | 8 | Held back from additional work |
| `PAPER_SCOUT_RECOVERY_GOOGLE_USD` | 0.50 | Held back from additional work |
| `PAPER_SCOUT_RECURRING_LIMIT` | 8 | Daily ceiling, 0 to 24 |
| Manual pilot input `limit` | 2 | Daily ceiling, 1 to 24 |
| `PAPER_SCOUT_EXPERIMENT_SLOTS` | 64 | Residual benchmark ceiling in the experiment process |

These are protections within shared limits. Scientific work may use more.
Production and recovery floors can only increase. Ordinary benchmarks leave
an additional $1.25 in Google headroom while notes are below their allocation.
Each request reserves its full wire bound. The planner can stop well before a
slot limit. OpenAI and asynchronous batches are research options only.

Before a preliminary dispatch the persisted provider rows carry every liability.
The transient day lock closes before upload. Only the original job may consume
the local one-use claim at the next verified generation. If the runner disappears,
restore the newest verified state and inspect the job and provider records.
Leave ambiguous requests at their maximum and never reconstruct a dispatch token.
An unresolved debit prevents further preliminary work. Ordinary science can use
remaining uncommitted funds. A disputed provider stays closed until reconciled.
Only a completely settled, approved batch may enter Radar. After a publication
failure rebuild from the saved receipts without a new assessment or note request.

Direct calls reserve each escaped request byte plus 4,096 framing tokens at the
full input rate, plus the full output cap.
[Gemini 3.8 Flash](https://aistudio.google.com/docs/pricing#gemini-3.8-flash), checked
December 26, 2026, uses $0.75/$3.75 per million input/output tokens "through December 31, 2026"
and $1.50/$7.50 "starting January 1, 2027". The guard steps up on December 31 UTC, a day early
for timezone safety. The page names no end date, so this price is trusted for 90 days, through
March 26, 2027. For
[OpenAI](https://developers.openai.com/api/docs/pricing) snapshots dated March 17,
2026, GPT-5.4 mini uses $0.75/$4.50 and nano uses $0.20/$1.25, checked December 19, 2026.
OpenAI is suspended, so these still expire after January 31, 2027. Unknown or expired rates
block that model. To renew a price, compare `RATES` in
[`provider_budget`](paper_scout/provider_budget.py) with the provider's page and move
`VERIFIED` to that day. [`expiry`](paper_scout/expiry.py) warns in the daily run and on the
[coverage page](https://vernerisirva.github.io/agentmempaper/coverage.html) from 30 days
before, more strongly in the last 7. These warnings never stop a run. A separate small workflow,
`paper-scout-expiry.yml`, runs every day and fails when a price or the private state token needs
a person: on Mondays from 30 days before, and daily in the last 7. GitHub sends an email about a
failed run. Providers must honor
their published prices and output limits. External usage on unrelated clients
cannot be bounded by Paper Scout. Use dedicated project credentials.

Token counts reduce a commitment once. Google responses without a thinking
breakdown retain the entire output allowance. Unpriced responses keep the full
bound. Private pending batch commitments count against each day until resolved.
No remote batch submission or automatic promotion from an experiment is enabled.
The dashboard reports conservative commitments separately from reported costs.
Prepaid, complimentary and incremental cash costs remain unknown without billing
evidence. The existing private reservation still holds the whole allowance across
an interruption. A pre-upgrade day with unreconciled prior attempts blocks fresh
Google calls. A stored primary may still receive a second opinion.

The normal daily run starts at 06:30 Europe/Stockholm (05:30 UTC in winter, 04:30 UTC in summer) from the daily clock described under *Daily clock and normal run* below. The 03:37 UTC cron remains as a fallback; GitHub created it 4–25 hours late on every date from November to December 2026. Only one normal run per UTC day does the day's work. It shares the caps across all three active tracks and every rerun; whichever is reached first stops the run. The ceiling is a maximum, not a spending target. The limits were 50 attempts and $1.00 until 2026-12-09, 100 attempts and $1.00 until 2026-12-11, and briefly 150 attempts and $1.50. On 2026-12-10, 100 always-adjudicated attempts produced 98 completed assessments for $0.648 of OpenRouter charges, while the eligible backlog kept growing. A provider rate-limit or quota response (HTTP 429 or 402) from Gemini or OpenRouter stops the run before further requests; there is no fallback to a paid model when the Gemini allocation's quota is exhausted. Free manuscript acquisition failures consume no paper slots. The optional manual run limit can further reduce an execution. One in four paid turns is reserved for historical papers. A paper enters this group seven UTC dates after first publication or discovery, whichever comes first. The date of discovery sets its place in line. Within each discovery date the normal topic and relevance priorities apply. Newly recovered older work joins this group immediately. Deferred second opinions keep priority so that a nearly exhausted daily allowance does not repeatedly postpone them. The other three turns favor recent and trending discoveries. The operational report counts actual model-consuming attempts separately for recent, trending and historical papers. The persisted UTC attempt counter carries this rotation across reruns. Backlog turns rotate across tracks by UTC date and take the oldest first within each track. Recent papers and older discoveries with fresh trending signals compete across tracks by ten-point relevance band, then trending score, exact relevance score and rank. Each track can nominate up to 600 manuscripts for bounded retrieval. A free acquisition failure leaves its lane the next turn. If either lane empties, the other uses the remaining capacity.

Automatic assessments re-screen eligible titles and abstracts using the research monitor’s pinned topic model. Papers below its relevance threshold stay in the library and can be reconsidered. The recent and trending queue gives priority to agentic AI, agentic memory, self-improvement, reinforcement learning and LLM training and reasoning. The oldest in-scope backlog papers retain their turns. Per-track metrics report how many entries the screen deferred.

Selection v10 records an uncapped fresh Tier 1 nomination pool on both discovery snapshots. The same topical, retry, receipt and claim checks apply. The private store keeps the observation time and fingerprints of bibliographic identifiers. Public counts distinguish pool nominations from nominations for the bounded walk, completed science and visible scientific notes. Missing telemetry cannot prove ineligibility or a failed acquisition. The pool can admit a paper that was fresh at discovery even after it ages into history. Paid selection preserves the historical lane. Only strong identifiers can transfer positive urgency between eligible copies.

The scheduler keeps deferred adjudications first in the recent and trending lane. For automatic work, it applies the Research Radar subject classifier to the title, abstract summary and available topic tags. A recent Tier 1 match with a reliable original publication day in the seven UTC dates ending on discovery and a known first sighting within 48 hours can move across score bands after passing the existing topical gate. This preference uses metadata available on the candidate. A later merged Radar card can reflect additional evidence from another track. Missing publication days, older aliases, future or imprecise discovery times cannot grant the Tier 1 boost. Title evidence alone can establish the subject. A paper that met these conditions but was not assessed within 48 hours keeps sharing the core turns (up to two of every three priority turns, while ordinary papers keep at least one) as long as it remains in the recent queue. It is served after every on-time core paper, longest wait first, and its wait is measured from the earliest sighting of any alias, whichever copy a track walks. It gets no deadline-pool entry and no alias reservation. Before 2026-12-22, such a paper fell back to ordinary relevance order. Of 36 fresh Tier 1 papers first seen from 15 December until fresh-core priority was deployed on 20 December, 8 were assessed within 48 hours and 28 were still waiting on 21 December; 26 of those had been nominated only for walks that the daily OpenRouter cap stopped first.

One of every three non-deferred priority nominations favors the oldest waiting fresh Tier 1 candidate. The next also favors that group when its oldest remaining paper has waited at least 24 hours. The third favors ordinary candidates. Empty slots flow to the other group. The earlier v8 rule still promotes a fresh score of at least 90 after two ordinary peers in the same topic and score band. The plan and the final walk apply this ordering separately, including after per-track truncation. Reports record `fresh_priority`, `fresh_core` and `core_wait_seconds`. These are nomination preferences. Paid turns, the historical queue, eligibility, manual selection and the scientific gate remain separate.

In a December 19 replay at 10:30 UTC, the first 45 distinct recent and trending nominations included 17 high-scoring priority-topic papers seen within 48 hours, up from six. Older trending papers took 27 places, down from 38. Both runs used the saved pre-pilot library, the pinned classifier, the 600-candidate walk limit per track and the same alias suppression. This tests ordering. Measure completion times separately.

A manual assessment can use an abstract-reviewed shortlist, including papers the topical model missed. Set the workflow input `assessment_paper_ids` to whitespace-separated canonical IDs from the library, for example `arxiv:2611.21885`. The CLI reads the same list from `PAPER_SCOUT_ASSESSMENT_IDS`. The default `automatic` runs the topical screen. An empty or unmatched shortlist yields zero nominations. All shortlisted papers go through the ordinary suppression, retry, spending and scientific checks.

To recover one paper outside the search window, enable `import_arxiv` on a manual run and put a single unversioned ID such as `arxiv:2602.09789` in `assessment_paper_ids`. This replaces listing, attention and specialist searches for that run. It fetches the arXiv record, preserves both dates and requires the research monitor to admit the exact canonical ID. A malformed request, incomplete metadata, a different canonical key or a topical rejection stops the run before reservation. For assessment in the same run, also enable `run_assessment` and set `max_attempts` to 1. The existing scientific gate and shared daily limits apply. The discovery-only CLI equivalent is `python -m paper_scout monitor --paper-id arxiv:2602.09789`.

**The OpenRouter allowance is $3.00 per UTC day, at most $90 per 30 days.** Before the first paid request the workflow reserves the remainder in the existing private root database and uploads a verified four-database checkpoint. Subsequent runs use the greater of settled local receipts and OpenRouter's reported daily usage. Each paper and each OpenRouter dispatch, including retries, needs at least $0.05 of remaining headroom. Before sending, the runner also prices the complete escaped text payload at one prompt token per byte plus 4,096 framing tokens, and the full completion limit, using the maximum allowed route rates and zero fixed request fee. Operational DeepSeek requests prefer the lowest priced compatible route. When the broad price ceiling would exceed the available dollars, or on a contract retry, the request offers at most $0.26 per million prompt tokens and $0.80 per million output tokens. The primary runs on the Gemini allocation, so the full adjudication payload is priced at its own dispatch, after the primary has decided whether one is needed; an adjudication that does not fit is deferred with the primary judgment kept. Google input and output tokens are reported alongside conservative USD commitments.

A shared key may have no provider-enforced cap. Paid execution requires valid provider-reported daily usage and applies any smaller remaining provider allowance. The daily ledger stores both settled OpenRouter charges and model-consuming paper attempts. The pre-dispatch checkpoint records the nominated manuscripts’ identities. An interrupted or unpriced batch retains the exclusive reservation. The hold applies to the reservation day and the following UTC day. After expiry the nominees return to ordinary retry and completion checks. The feed separates held claims from cooldowns, exhausted retries and earlier scientific standards. The workflow saves receipts and settlement to private state before building or publishing the website. Both ceilings apply across scheduled and manual runs. Usage from other applications on the shared key can reduce the available daily headroom. Missing billing data or insufficient headroom skips paid work. A crash before final persistence or an unknown charge keeps the reservation through the following UTC day to cover midnight. A successful run releases unused dollars. The dispatch bound assumes the provider honors the request’s token and routing-price limits. Other clients sharing the key can have requests in flight. The production key's settings are private and require verification at run time. [OpenRouter key information](https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key) · [Provider enforcement](https://openrouter.ai/blog/insights/governing-team-ai-spend/)

The workflow checks [listed DeepSeek prices](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4-pro-0813/endpoints) once per run when a constrained offer is needed. If no listed route fits or the catalogue is unavailable, the runner skips the constrained request. It preserves any paid attempt and the primary receipt. An unaffordable contract retry leaves the walk open for other papers. If the remaining allowance already requires a constrained initial adjudication, the run stops before consuming further primary slots.

A reported OpenRouter charge, including an explicit zero, is counted even on a failed response. Under [OpenRouter's failed-attempt billing policy](https://openrouter.ai/pricing/), the runner also recognizes an explicit no-endpoints refusal for the pinned text-only request with no auxiliary services, generation or conflicting usage. A bare HTTP 404, malformed response or missing price otherwise remains unresolved. The workflow excludes raw error bodies from logs and receipts. Private receipts record the error category and status or the returned route and generation ID when available.

The run summary and discovery report distinguish completed, skipped, degraded and unrequested assessment. Unexpected skips and failures turn the workflow red after private state and the site have been saved. The adjudication mean measures priced calls on reviews completed in that run. Total OpenRouter spend also includes other calls such as a paid contract failure on a deferred paper.

### Daily clock and normal run

GitHub's `schedule` event is best effort and created this repository's runs 4–25 hours late from November to
December 2026, whatever the cron minute. `paper-scout-clock.yml` therefore starts the normal run itself:

- A clock run waits on *environment wait timers*. GitHub holds a waiting job without a runner and does not bill
  the wait. Seven environments, `paper-scout-clock-15` … `paper-scout-clock-960`, carry fixed timers of 15 × 2^k
  minutes. The plan job chooses timers that end a few minutes early; the last job sleeps the remainder and then
  dispatches `paper-scout.yml` with `trigger=clock` at 06:30 Stockholm. It then arms the next day's clock.
- The start follows arXiv. Its [API manual](https://info.arxiv.org/help/api/user-manual.html) says new papers become
  searchable once a day, at midnight. In US Eastern time, which arXiv keeps, that is normally 06:00 in Stockholm.
  The first clock run, at 05:00 on 22 December 2026, found no paper submitted the day before. A later start
  does not help when arXiv requests fail, as they did on 23 December.
- The plan refuses to run if any environment is missing or its timer differs. GitHub would otherwise create a
  missing environment without a timer and fire at once.
- Duplicate clocks for one target are harmless. The lowest run ID keeps the target, checked when the wait is
  planned and again before dispatch. Dry runs (`dry_run: true`) dispatch nothing and never count as armed.
- `paper-scout.yml` begins with a `claim` job. It restores private state read-only and reads that UTC day's
  record in `normal_daily_runs` (`paper_scout/daily_run.py`). A clock or cron trigger is skipped when the day's
  normal run already completed, or when a cron arrives before a clock still pending later that UTC day.
  Otherwise the science job claims the day immediately before planning the batch, and only if the UTC day has
  not changed since the decision; a trigger that crossed midnight skips assessment rather than spend the next
  day's allowance. Only a finished assessment stage records completion. A failed or skipped stage leaves the
  day open, so the fallback cron retries it under the unchanged budget, retry and interrupted-batch protections.
- The record never authorizes spending. Manual, recovery, deployment, backfill and experimental runs never read
  or write it, and every paid request still needs the daily reservation and the provider ledger.
- Every `paper-scout.yml` run re-arms a missing clock, so the late cron also acts as a watchdog. A failed claim
  job never blocks manual, recovery or deployment runs.

To bootstrap or repair the clock, dispatch **Paper Scout Clock**. `next` re-arms a clock named for the next
06:30 Stockholm start; an explicit time such as `2026-12-24T05:30Z` arms that start. To test without any effect,
set `dry_run`. Reports label clock dispatches *Daily clock*. A successful clock or scheduled run with a skipped
`scout` job stood down; a failed one did not run its day.

### Reading operational reports

Report the GitHub event, run ID and attempt separately from the workload and result.
Only the first attempt of a daily-clock dispatch or a `schedule` event on the daily
workflow, with its `scout` job not skipped, can demonstrate unattended operation. Verify the actual assessment step, health, private persistence
and deployment before reporting success. Look up cancelled or skipped jobs in
[scheduled history](https://github.com/vernerisirva/agentmempaper/actions/workflows/paper-scout.yml?query=event%3Aschedule).
They may leave no assessment report. A daily total can include several manual runs.

Use the reporting-only `recovery` input for a manual recovery. `assessment_only`
controls whether discovery runs. For an authorized local recovery set
`PAPER_SCOUT_WORKLOAD=recovery` and use a unique
`operational-metrics-YYYY-MM-DD-local-<identifier>-<attempt>.json` filename.
Use `PAPER_SCOUT_WORKLOAD=science` for ordinary local science. Keep experiment
reports separate. Experimental requests consume shared slots and provider
budgets, and contribute zero scientific completions. No label confers permission
to perform inference or changes accounting.

The [historical attribution index](reports/paper_scout/verified-workloads.json)
matches exact report filenames to GitHub events and attempts, the
[December 18 recovery](https://github.com/vernerisirva/agentmempaper/pull/82)
and the December 19 individual recovery. Original reports remain unchanged.
Unmatched historical cases retain unknown attribution.

## User-Friendly Daily Reading

Do not watch individual GitHub Actions run pages for daily reading. Actions are useful for debugging failed runs, but the reading surfaces are, in order:

- GitHub Pages dashboard.
- `digests/latest.md` as a stable Markdown fallback.
- `digests/YYYY-MM-DD.md` for dated Markdown archives.
- `reports/paper_scout/` for validation and digest-quality reports.
- GitHub Actions run pages only for debugging.

Live dashboard:

```text
https://vernerisirva.github.io/agentmempaper/
```

`python3 -m paper_scout build-site` generates:

```text
docs/index.html
docs/review.html
docs/latest.html
docs/archive.html
docs/about.html
docs/data/papers.json
docs/data/latest.json
docs/data/papers.csv
docs/data/papers.bib
docs/style.css
digests/latest.md
```

The local site builder provides complete `data/papers.json` arrays.
For active tracks at or above 64 MiB, the Git copy stores large assessment
`coverage` and `evidence` fields once in the public card at `detail_json`.
The index marks those rows with `scholarly_quality.detail_quality_sha256`.
When the indexed metadata reaches 80 MiB (or a full array that large has
no evidence to compact), Git stores ordered card references with a
`public_row_sha256` fingerprint. Both publishers measure the lightweight site
using the final Pages files, warn at 750 MB and stop at 1 GB. Unpaid backfill checks capacity
before saving progress. Paid assessments persist independently of publication.
Run `python -m paper_scout.export_index pages` from the repository root to
reconstruct the complete arrays locally. This verifies the card identity and
original assessment contents and needs no private state or API credentials.
Run `python -m paper_scout.export_index git` to return to the compact form.

### Published records and complete downloads

The Pages feed links to [Data](https://vernerisirva.github.io/agentmempaper/downloads.html).
Each track has its own `downloads.html`. CSV and BibTeX retain their existing paths.
Each paper HTML URL serves a static title, summary, status and source link. With JavaScript
it verifies and displays the full generated detail from the same commit on GitHub.
If that request fails, use the direct full JSON link. The Git tree keeps the original
public cards and HTML. No private database or credential is needed to read the records.

**API migration.** On Pages, `papers/<slug>.json` is a `paper-scout-card-v1` pointer.
Follow `url` to obtain the original bytes and verify `sha256`. Each track's
`data/papers.json` is a `paper-scout-archive-v1` manifest. Concatenate the decoded
arrays in `parts` order. Each part is a gzip file containing at most 32 MB of JSON.
For example, to stream the Agent Memory collection as newline-delimited records, run

```python
import gzip, hashlib, json
from urllib.request import urlopen

base = "https://vernerisirva.github.io/agentmempaper/"
# Other collections use deep-research/, engram/ and computer-vision/ under this base.
with urlopen(base + "data/papers.json", timeout=60) as response:
    manifest = json.load(response)
for part in manifest["parts"]:
    with urlopen(part["url"], timeout=120) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != part["sha256"]:
        raise ValueError("Unexpected archive digest")
    for record in json.loads(gzip.decompress(data)):
        print(json.dumps(record))
```

`python -m paper_scout.pages_site measure` estimates published bytes without changing files.
Use `python -m paper_scout.pages_site stage /path/to/empty-directory` from a clean checkout
to reproduce the deployment. Only `scout-pages` goes to Pages. The workflow verifies all
`scout-downloads` records against the pushed revision, then downloads every release file
without credentials and compares it before deploying. It does not use GitHub's anonymous
API, whose limit of 60 requests an hour probably stopped the publication of 24 December
2026. When GitHub refuses a request or does not answer a read, the step tries again up to
five times. It ends after ten minutes at the latest, and a later run repairs the site.
A deployment-only rerun can resume a matching
draft or reuse the verified public release. Conflicting assets stop publication.
Never delete a prior release to fix a failed deployment.

`python3 -m paper_scout build-site --track deep_research` generates the same static dashboard shape under:

```text
docs/deep-research/
digests/deep_research/latest.md
```

The generated dashboard includes a cumulative paper library, latest-run discoveries, compact source warnings, archive links, structured research-card pages, JSON sidecars, and light browser-side search/filter/sort controls. `docs/about.html` and `docs/deep-research/about.html` explain sources, deduplication, relevance screening, and known limitations. The data exports support quick sharing through CSV, BibTeX, and JSON.

Manual dashboard curation is optional. The agent-memory track uses `config/curation.yaml`; the deep research track uses `config/curation/deep_research.yaml`. Curation can pin papers, hide false positives from the static dashboard without deleting SQLite state, add manual research notes, override dashboard relevance scores/tags, and show review statuses such as `unread`, `skimmed`, `read`, `important`, or `thesis_candidate`.

GitHub Pages setup is intentionally simple: in repository settings, open **Pages**, then set **Build and deployment → Source** to **GitHub Actions**. This is preferred over branch-based `main` / `/docs` deployment because daily `docs/` updates are committed by GitHub Actions, and those commits may not reliably trigger a separate branch-based Pages rebuild.

Both Paper Scout workflows commit the site to `main` and verify the complete public release before uploading the lightweight Pages build. GitHub may finalize an upload before listing it. Each workflow waits up to two minutes for two consecutive sightings of the exact, nonempty `github-pages` artifact for that run, then requests one deployment.

If publication alone fails after the generated commit reaches `main`, use the daily workflow's **Deploy only** option with assessment disabled. It restores the complete public downloads from Git, validates them, and republishes without discovery, private state access or model calls.

## GitHub Actions

The workflow in `.github/workflows/paper-scout.yml` runs daily and on manual dispatch.

It first validates:

```bash
python -m paper_scout evaluate-relevance --track agent_memory
python -m paper_scout evaluate-relevance --track deep_research
python -m paper_scout evaluate-quality --track agent_memory
python -m paper_scout evaluate-quality --track deep_research
python -m paper_scout validate-idempotency --track agent_memory
python -m paper_scout validate-idempotency --track deep_research
python -m paper_scout smoke-live --track agent_memory --days 14 --max-results-per-source 25 --no-notify --ci
python -m paper_scout smoke-live --track deep_research --days 14 --max-results-per-source 25 --no-notify --ci
```

Discovery then runs the three active specialist searches and the seven-day monitor. Credential preflight gates the bounded scientific assessment. The site build publishes the unified feed and retains the historical archive. The weekly workflow performs discovery and site generation without scientific credentials.

The live smoke step uses GitHub-hosted Python TLS defaults and a temporary SQLite state path. One failed source is reported but should not fail the workflow; the workflow should fail only if the Paper Scout code crashes unexpectedly. Markdown, JSON, and command logs are uploaded as artifacts, and the live smoke summary is included in the GitHub Actions step summary.

The daily run commits generated Markdown digests, `digests/latest.md`, `docs/` dashboard files, digest-quality reports, and non-smoke validation Markdown reports when they change. It deploys the separate `scout-pages` build through Actions. It never commits SQLite state, caches, PDFs, credentials, or live-smoke JSON artifacts.

## TLS Troubleshooting

Paper Scout uses Python's default TLS verification. It does not globally disable certificate checks and does not use `verify=False`.

If local macOS/Python runs report TLS or certificate failures while GitHub-hosted CI succeeds, common fixes are:

- run the Python.org `Install Certificates.command` for that Python installation;
- upgrade or reinstall `certifi` if your local Python distribution uses it;
- check whether `SSL_CERT_FILE` or `REQUESTS_CA_BUNDLE` points to a stale certificate bundle;
- verify that a corporate proxy or VPN is not intercepting TLS without a trusted local root certificate.

`smoke-live` reports TLS/certificate failures separately from HTTP/API errors, timeouts, parser failures, and true zero-result responses.

## Tests

Run Paper Scout tests:

```bash
python3 -m unittest tests/test_paper_scout_*.py
```

Run all repository tests:

```bash
python3 -m unittest discover -s tests -p '*.py'
```

### Historical discovery and revisions

The Paper Scout Backfill workflow runs a separate unpaid recovery on Monday through Saturday. It shares the private-state writer lock with the weekly and daily runs and receives no scientific credentials. To pilot one date, dispatch the backfill workflow with `history_only=true` and `historical_days=1`. The usual Sunday recovery still scans 30 days of broad listings and 45 days of specialist searches.

Recovery starts immediately before the 30-day window and works back to January 1, 2026. A calendar in private SQLite tracks every date, in any year, as it ages out of the window. Two dates per run are the default, with a hard maximum of three. The first slot always continues the backward sweep. The second goes to a date that no daily or weekly listing verified while it was recent, or that failed before. A failed date goes first and then waits longer between tries, up to four weeks. A missed date in 2027 therefore never waits for the sweep of 2026, and never delays it by more than one slot per run. Each date starts at four pages of 250 records. Retries can grow to 16 pages. A day closes only when the reported total, raw count, unique IDs and complete metadata agree. A permanently capped or malformed date remains visible for investigation. The monitor covers the union of cs.AI, cs.CL, cs.LG and cs.MA, using the existing topical classifier.

An overlapping [arXiv API](https://info.arxiv.org/help/api/user-manual.html) lookup sorts older submissions by last update. It checks up to four pages of 250 for updates since three UTC dates ago, extending to the last complete sweep after a longer gap. Coverage can remain incomplete after outages or a busy interval. Queries are serial and spaced at least three seconds apart. A timeout, truncated response or dropped connection stops submission queries but still permits the independent revision lookup on the same throttled client. HTTP errors, Retry-After, DNS and TLS failures stop both. A revision interruption preserves complete pages and marks the sweep incomplete. A submission date requires a complete scan before ingestion.

GitHub reruns reuse the original date plan in restored state, skip finished dates and skip a successful uncapped revision sweep. A new workflow run starts a fresh plan. Coverage lists the incomplete recovery dates with attempt counts and shows repeated failures first. New relevant papers follow normal selection, suppression and budget controls. Recovery discoveries do not displace current digest items unless separately sighted by the ordinary monitor.

**Revision policy.** Keep first publication, the observed version history, immutable content hashes, receipts and spending. Match strong identifiers across all libraries before updating metadata. A title alone cannot authorize an overwrite. Record changes to normalized title or abstract as possible material revisions. A later version does not inherit the previous manuscript's verified promotion. Preserve the earlier assessment and show that the revision is unreviewed. A metadata edit, citation change or version increment alone never triggers another paid review. Reassessment of a completed manuscript requires a separate decision after verifying a changed manuscript hash and substantive changes to claims, methods, results or limitations. No automatic re-review is enabled.

### Assessment efficiency

The DeepSeek request carries the full manuscript and all evidence IDs. It sends uniform coverage records as ordered columns and rows to avoid repeating field names. Gemini requests stay byte-compatible with prior deferred receipts. The scientific instructions, response validation, blind independence, audit policy and cost ceilings apply unchanged. After the configured download size limit rejects an arXiv PDF, acquisition skips only a second spelling of the same version during that attempt. Transport failures still allow alternate URLs.

Operational reports include attempts and outcomes per queue. The budget summary lists aggregate OpenRouter response counts, failures, prompt and cache tokens, known charges and total elapsed milliseconds by provider. Timing covers dispatch through response validation, including failed calls. Divide elapsed time by calls for a mean. An unknown provider stays unattributed or grouped as other. Unknown costs still stop the run and hold the reservation.

### Discovery coverage

[Coverage](https://vernerisirva.github.io/agentmempaper/coverage.html) and its [aggregate download](https://vernerisirva.github.io/agentmempaper/data/coverage.json) use verified, distinct submission dates since January 1, 2026, grouped by year with the current year first. The latest rolling observation replaces earlier overlapping windows. A complete historical recovery supplies the cross-library new and known counts. The recovery planner skips verified rolling dates checked at least seven UTC days after submission. Future dates, unscanned dates, incomplete scans and confirmed empty days have different meanings. Revision observations never fill a submission day.

Feed totals count manuscript groups once. The historical and recent or trending split reflects full automatic eligibility at publication, including papers beyond the bounded acquisition walk. Daily rows aggregate documented attempts and completions, list daily attempt debits separately and measure queue growth from consecutive closing observations. Clearance requires 14 consecutive reconciled closed UTC dates. Each day's rate is the smaller of observed queue decline and completions minus arrivals. Report an estimate only for a positive mean above 2.16 standard errors. This is a conservative stability check on a short series, with no guarantee of future capacity.

### Private review order (disabled)

The current policy is the default in [queue_policy.json](config/queue_policy.json). Rotation requires a separate owner decision, support from the owner's blind review, closure of the frozen trial after its final UTC day, and an approved shadow review. All four settings must be true and the policy must be `rotation`. Never infer approval from a date. Set the policy back to `current` before a new claim for rollback. Reconcile any interrupted claim under the existing rules.

Only normal automatic plans can use this order. A pending second read comes first, then fresh Tier 1 by deadline. While work above the configurable threshold remains, four turns in forty take the oldest qualifying work, two draw across the remaining pool, one serves the longest wait and one looks for an unscored work. The rest favor high scores. With that queue depleted, a broader cycle covers historical research, transfer, recovery, missed deadlines and work beyond familiar topics. No score overrides an eligibility rule, appears in a scientific prompt or establishes an outcome.

Insufficient scores, an invalid switch or a missing prerequisite before planning leave the existing order in place. The private claim freezes the order, version and identity of each copy within the financial reservation. Execution rechecks the ordinary gates and can only remove invalid nominees. The cursor advances with reached nominations at clean settlement. Unresolved payments retain the existing hold. A rollback or invalid plan after claim must never cause a new selection against the outstanding claim.
