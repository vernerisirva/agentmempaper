# Research monitor evaluation, 4 December 2026

## Shared assessment capacity

The follow-up run found **170 eligible papers** in isolated state. All were newly seen and twelve were nominated for the bounded acquisition walk. A single busy track can now fill all six paid turns. When both lanes have work, turns alternate between rotating oldest-first backlog and a priority queue ranked by relevance band and then popularity. Older discoveries with fresh attention also compete in that queue. A free acquisition failure preserves the turn. Existing scientific admission, evidence, independence and adjudication criteria continue to apply.

At six paid attempts per weekday, the 170-paper cohort would take **at least 29 successful weekdays**, assuming no new arrivals, duplicates, failed assessments or competing work. The previous 100-paper cohort would take at least 17. Six papers at the historical Batch 6 mean of $0.02978 each would cost about $0.18 on OpenRouter, or about $5.06 for 170. The conservative $0.05 projection gives $0.30 for six and $8.50 for 170. Gemini usage is reported separately in tokens. A Gemini primary can consume one attempted-paper slot before an unaffordable OpenRouter adjudication is skipped. The live evaluation made zero paid calls.

## Durable UTC budget

Daily and backfill workflows share the existing main-branch writer lock across refs. After credential preflight, the daily workflow writes an exclusive UTC reservation to the private root database and uploads a verified four-database snapshot before exposing the reservation to the assessment step. Paid runs start from the greater of settled receipts and OpenRouter's read-only daily usage. Both paper admission and individual OpenRouter dispatches check remaining headroom, including the adjudicator's permitted retry. Each dispatch additionally prices a full completion and a conservative input allowance of one token per escaped request byte plus 4,096 framing tokens, at the route's maximum rates and zero fixed request charge. With $0.25 already spent, a 25,000-byte DeepSeek input with a 4,096-token completion is refused before transport. A shorter manuscript can still fit.

Paid work also requires OpenRouter to report an applicable key or budget limit of $0.30 or less. When it cannot confirm the cap, the workflow reports the reason and continues discovery and publication. A normal settlement releases unused capacity. A crash before the final persist or an unknown charge keeps the allowance reserved for the reservation day and the following UTC day. The extra day covers a call spanning midnight. Tests reproduce reruns, concurrent reservation attempts, restoring the pre-call checkpoint after a crash, unknown charges and midnight settlement. The test run did not access the production key or private release. This bound assumes the provider observes the route prices, output limit and text framing allowance. Independent clients sharing a key can have calls in flight. Long manuscripts and late retries can reduce throughput below six. A manuscript that exceeds even a fresh day’s ceiling follows the bounded technical retry policy, so it cannot monopolize the oldest-first queue. [Read-only key endpoint](https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key) · [Provider spending controls](https://openrouter.ai/blog/insights/governing-team-ai-spend/)

## Daily arXiv windows

The follow-up recovery covered **5 November through 4 December 2026** using a new isolated database, the same pinned encoder and the same categories and 80-entry per-query limit. Thirty daily windows screened **2,320 arXiv observations**, compared with 400 in the five original windows. Twenty-nine daily windows hit the cap and one returned zero. Across 70 routes, the monitor screened 1,117 Daily Papers observations, 2,320 arXiv observations and 94 OpenAlex observations. All four Semantic Scholar queries received HTTP 429. Deduplication yielded **3,372 records, 170 relevant and 11 possible**. The mandatory weights-rewriting paper remained classified under Self-improving AI. The original blinded precision audit below applies to its original five-window population.

## Held-out terminology

An independent reviewer selected six relevant papers and two adjacent controls before scoring, checked for overlap with earlier listings and fixtures, and wrote short contribution paraphrases. The encoder, topic descriptions and thresholds stayed frozen. Required topics can overlap. [Frozen examples and selection method](../../tests/fixtures/research_relevance_heldout.json)

| Input | Relevant papers surfaced | Required topic assignments recovered | Controls excluded |
| --- | ---: | ---: | ---: |
| Actual titles and independently paraphrased abstracts | 2/6 | 1/7 | 2/2 |
| Same IDs with original provider titles and abstracts | 4/6 | 3/7 | 2/2 |

SEAL recovered Self-improving AI under both inputs. Explorer-Zero surfaced only under Reinforcement learning. The original abstracts restored OPT-Zero's Self-improving AI label and SokoBench's Agentic AI label. WITNESS and the self-evolving harness missed under both inputs. The results describe these terminology challenges. An estimate of population recall would require a representative sample of relevant papers outside the retrieved set.

## Scientific status in the unified feed

The private-state exporter revalidates the full manuscript receipt under the current dual promotion and independence protocol before attesting a pass. The feed also checks scope, assessor, gate and assessment versions, successful execution, curation and suppression. A legacy pass, misleading display label, missing attestation, metadata-only result or technical failure cannot set the badge or scientific sorting score. Identifier matching uses the manuscript's own fields and structured locations. A shared title or a citation in a provider's raw record cannot transfer a verified outcome.

The checked-in exports predate the attestation. The local feed built from them contains **1,029 papers, zero marked quality-screened**. Across active track exports there are 14 legacy single-scientist passes and 135 current-gate pass rows before deduplication. The next reviewed build from private receipts can restore badges for genuine current promotions. The test suite also sends a valid mocked dual-model promotion through persistence, read-time receipt verification and public export.

## Topic labels across providers

When the same canonical paper arrives twice, SQLite unions its positive topic labels and keeps the higher research relevance score within the write transaction. The per-run audit and unified feed retain the labels from both providers. Regressions cover both arrival orders, an arXiv revision, an OpenAlex DOI alias and a later specialist classification.

## Follow-up validation

The full local suite passed **719 tests** with the pinned encoder enabled. The generated-file size and Git whitespace checks passed. Both production live-smoke commands completed using isolated state. Agent memory returned 486 unique records and deep research returned 146. arXiv and OpenAlex responded and Semantic Scholar throttled both checks. The four track evaluation, idempotency and offline-site builds passed. The generated schema, link, exposure and workflow validator reported zero errors. Browser checks exercised the checked-in feed at desktop and mobile widths, including the empty screened filter, category selection, four sorts, pagination, a paper citation and the archive.

## Original five-window evaluation

A single bounded recovery run screened public listings for 5 November through 4 December 2026, inclusive, using an empty isolated SQLite database. It returned **1,538 unique records and 100 relevant candidates**. An independent AI reviewer judged **38 of 40 sampled positives in scope**. This measures topical precision among retrieved records. Scientific assessment was disabled and the population of all relevant papers is unknown.

## Discovery

| Route | Observations screened | Coverage limit |
| --- | ---: | --- |
| Hugging Face Daily Papers | 1,116 | 30 dated listings and one capped global trending list filtered to seven days. The two routes can overlap. |
| Broad arXiv sweeps | 400 | All five time slices hit the 80-record cap. Recent submissions within each slice are overrepresented. |
| OpenAlex | 93 | All four targeted searches reached their cap. One bounded related-works query returned four records, one inside the window. |
| Semantic Scholar | 0 | Three searches failed with HTTP 429. The fourth returned no records inside the window. |

Across 45 logical routes, 1,609 observations yielded 100 relevant, six possible and 1,432 out-of-scope records after identifier deduplication. The category counts were 32 foundational advances, 30 reinforcement learning, 18 self-improving AI, 12 agentic AI, 10 agentic memory, 10 continual learning and three deep research. A paper can have several categories.

- *Language Models Can Rewrite Their Own Weights* appeared in the November 20 Daily Papers listing and a targeted OpenAlex search. Both resolved to one record. Its topical score was 90/100 under Self-improving AI and its manuscript assessment was pending. The dated listing required no topical query. The regression paper's identifier appears only in evaluation material. [arXiv](https://arxiv.org/abs/2611.21885) · [Daily Papers](https://huggingface.co/papers/2611.21885)
- *Game408* was categorized as Agentic AI for its long-horizon decision tasks, and *MemOnce* as Agentic memory. [Game408](https://arxiv.org/abs/2611.35460) · [MemOnce](https://arxiv.org/abs/2611.27973)
- *Advantage Matching* received both Reinforcement learning and Foundational advances. [arXiv](https://arxiv.org/abs/2611.38931)

## Precision and misses

The reviewer sampled without replacement from each prediction group, shuffled the combined sample and assessed the primary contribution using titles and available abstracts. Predictions, topic labels, scores and popularity were hidden. The same reviewer had labeled an earlier pilot. Twenty-six identical title/abstract pairs reused a blinded judgment and 29 received fresh judgments. Counting adjacent papers as misses gives 95.0% precision with a 95% Wilson interval of 83.5–98.6%. The two misses involved clinical governance and transit land use. [Per-record judgments, sampling seed and rubric](research-monitor-audit.json)

Three of 15 sampled nonpositives were in scope. These included long-horizon game agents, reward design for a multimodal model and embodied self-improvement. Static embeddings can miss the main contribution in long or domain-specific abstracts. The sample and route caps cannot establish population recall or precision for an individual category. The paper fixtures exercise seven positive categories, a multi-label case, adjacent research and unrelated applications with and without popularity. [Relevance fixtures](../../tests/fixtures/research_relevance.json)

## Original assessment capacity and cost

The production selector found **100 eligible, zero completed and zero overdue** in the isolated root database. All were first seen during recovery. The run wrote zero scientific receipts and issued zero paid requests. Production overlap and existing suppressions could change these counts.

At the time of this original evaluation, two root-track assessments per weekday implied at least 50 successful weekday runs. The shared-pool and daily-budget results above supersede that estimate.

## Popularity and source investigations

The run stored 1,076 daily upvote observations, 40 global rank observations and 93 OpenAlex citation observations. Recovering a past listing returns counters observed **today**. A single recovery run cannot reconstruct historical growth. The scoring implementation requires observations on separate dates before calculating citation or vote growth and includes a synthetic multi-day regression. [Scoring implementation](../../paper_scout/trending.py)

A separate check of the November 20 Daily Papers API found repository links and star counts for 32 of 50 listings. For Mind2Act the submitted link resolved to the renamed GitHub organization, its README linked back to arXiv 2611.26444, and the repository API returned 58 stars at observation time. Verified daily snapshots of the aggregate count could measure growth without collecting user identities. This version leaves stars out of the score because it has no historical verified paper–repository series. Repository moves, forks, and shared codebases complicate attribution. [Paper](https://huggingface.co/papers/2611.26444) · [Repository](https://github.com/Mind2Act-Benchmark/Mind2Act_World) · [GitHub starring documentation](https://docs.github.com/en/rest/activity/starring)

## Compatibility and operational checks

- The full suite passed all 705 tests with the pinned encoder enabled. A clean-cache download through the normal model loader passed all seven monitor tests. The generated-site schema, link, exposure and workflow validator reported zero errors. The generated-file size guard and Git whitespace checks passed.
- The isolated snapshot test round-tripped all four databases, including a historical Computer Vision record and the new popularity history. The existing legacy-upgrade and corrupt/partial snapshot tests still run. The state path allowlist, private transport, manifest and concurrency group were retained.
- The existing live-smoke commands returned 486 unique records for agent memory and 145 for deep research. Both passed idempotency checks. arXiv and OpenAlex responded on each, while Semantic Scholar throttled both. The 30-day run separately exercised the official Daily Papers API.
- Desktop and mobile Chrome rendered the feed. Interaction checks exercised search, category and status filters, four sort modes, pagination, a research card's citation and an archive link. The actual regression paper appeared as pending in the isolated preview. Quality-screened filtering excluded pending records.
- An earlier audit found duplicate arXiv DOI aliases and sparse Daily Papers metadata replacing manuscript-acquisition provenance. The final implementation merges those aliases and preserves the richer stored payload on subsequent Daily Papers sightings. Historical private production state and paid model execution were outside this isolated run.

To repeat discovery from the repository root, install the development requirements and run the following in a fresh temporary directory for state and output. Provider results and counters will change with the observation time.

```bash
evaluation_dir="$(mktemp -d)"
PAPER_SCOUT_STATE_PATH="$evaluation_dir/state.sqlite3" \
  python -m paper_scout monitor --days 30 --audit "$evaluation_dir/listings.json" \
  > "$evaluation_dir/run.json"
PAPER_SCOUT_VALIDATE_ENCODER=1 python -m unittest discover -s tests -p '*.py'
```
