# Paper Scout Live Smoke Report - 2026-12-25

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 1
- **Sources failed:** 2
- **Raw records:** 150
- **Candidates fetched:** 54
- **Unique papers:** 54
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 25
- Sample title: Memory in the Last Place: Stored Records for Coding Agents with a Bounded Net Loss
- Sample source ID: 2612.41406
- Sample URL: https://arxiv.org/abs/2612.41406v1
- Sample published date: 2026-12-24
- Abstract: yes
- Error: Timeout/network error: timeout error for https://export.arxiv.org/api/query?search_query=all%3Aprocedural+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: The read operation timed out

### openalex

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 25
- Sample title: AgentForgetBench: A Benchmark for Deletion Granularity in Agent Memory
- Sample source ID: W7253997123
- Sample URL: https://arxiv.org/abs/2612.33038
- Sample published date: 2026-12-20
- Abstract: yes
- Error: HTTP/API error: http error for https://api.openalex.org/works?search=procedural+memory+language+model&filter=from_publication_date%3A2026-12-11&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

### semantic_scholar

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 4
- Sample title: MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates
- Sample source ID: ce891e3cb2443e27bfb0340005a7aa1800918347
- Sample URL: https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- Sample published date: 2026-12-20
- Abstract: yes


## Decisions

- relevant: 18
- maybe: 21
- irrelevant: 15

## Top Relevant Or Maybe Papers

- **SQCAD: Lifecycle-Aware Authorization for Scope-Qualified Persistent Memory in Long-Term Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40302v1
- **RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.34253
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671v1
- **Are We Ready For An Agent-Native Memory System? [What Matters in Agent Memory Systems? An Experimental Study]** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25313023
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380
- **Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents** (relevant, 99/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.34056
- **QMemBench: Benchmarking Query-Conditioned Agent Memory for Personalized E-Commerce** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.33267
- **Hercyna: Decision-Scored Agent Memory Benchmark** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://doi.org/10.5281/zenodo.25277199
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117

## Source Failures

- arxiv (Timeout/network error) for `procedural memory`: timeout error for https://export.arxiv.org/api/query?search_query=all%3Aprocedural+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: The read operation timed out
- openalex (HTTP/API error) for `procedural memory language model`: http error for https://api.openalex.org/works?search=procedural+memory+language+model&filter=from_publication_date%3A2026-12-11&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

## Deduplication Examples

- No duplicates found.
