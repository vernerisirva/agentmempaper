# Research monitor evaluation, 4 December 2026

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

## Assessment capacity and cost

The production selector found **100 eligible, zero completed and zero overdue** in the isolated root database. All were first seen during recovery. The run wrote zero scientific receipts and issued zero paid requests. Production overlap and existing suppressions could change these counts.

At two root-track assessment slots per weekday, 100 eligible papers would need at least 50 successful weekday runs if no new papers arrived. At the existing $0.05 OpenRouter reservation per paper this represents about $5 in projected adjudication cost over time. The three active tracks can together use six slots per weekday. The scheduled job retains its $0.30 known-spend ceiling and stops after unpriced requests. Actual receipts can differ from reservations. The existing ceiling is per workflow execution, so manual reruns start a fresh budget. Gemini usage is accounted for separately. These estimates exclude runner time.

The oldest eligible candidates keep a reserved opportunity. Trending orders the remaining eligible nominees. Outages, full-text acquisition, technical retry cooldowns and available scientific credentials affect realized throughput. Backlog pressure is a material limitation at this discovery rate.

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
