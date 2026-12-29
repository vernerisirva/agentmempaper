# Paper Scout Live Smoke Report - 2026-12-29

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 250
- **Candidates fetched:** 155
- **Unique papers:** 145
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 50
- Sample title: Coalitional strategic abilities and coordination in concurrent multi-player games
- Sample source ID: 2612.43472
- Sample URL: https://arxiv.org/abs/2612.43472v1
- Sample published date: 2026-12-27
- Abstract: yes
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aparametric+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: Hercyna: Decision-Scored Agent Memory Benchmark
- Sample source ID: W7252589057
- Sample URL: https://doi.org/10.5281/zenodo.25277199
- Sample published date: 2026-12-16
- Abstract: yes

### semantic_scholar

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 5
- Sample title: Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory
- Sample source ID: 3436fc293986a246bb9da7b1c8d75b049404fa9d
- Sample URL: https://www.semanticscholar.org/paper/3436fc293986a246bb9da7b1c8d75b049404fa9d
- Sample published date: 2026-12-24
- Abstract: yes


## Decisions

- relevant: 26
- maybe: 27
- irrelevant: 92

## Top Relevant Or Maybe Papers

- **Tacitor: Linear Sequence and 3D World Modeling via Real Polar-Decomposition Working Cores and Channel-Polarized Bounded Episodic Memory** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.25648105
- **RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.34253
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671v1
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671
- **Engram: Verified Shared Memory and Cost-Accounted Reuse for AI Agents** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.41935v1
- **Are We Ready For An Agent-Native Memory System? [What Matters in Agent Memory Systems? An Experimental Study]** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25313023
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380
- **Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents** (relevant, 99/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.34056

## Source Failures

- arxiv (HTTP/API error) for `parametric memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aparametric+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

## Deduplication Examples

- arxiv:2612.41662: arxiv:2612.41662, arxiv:2612.41662
- arxiv:2612.41207: arxiv:2612.41207, arxiv:2612.41207
- arxiv:2612.40671: arxiv:2612.40671, arxiv:2612.40671, semantic_scholar:3436fc293986a246bb9da7b1c8d75b049404fa9d
- doi:10.48550/arxiv.2612.33999: openalex:W7253940683, openalex:W7253940683, openalex:W7253940683
- doi:10.5281/zenodo.25430165: openalex:W7252977220, openalex:W7252977220
- doi:10.48550/arxiv.2612.39702: openalex:W7254260467, openalex:W7254260467
- doi:10.1145/3796507: openalex:W7133976416, openalex:W7133976416
- doi:10.48550/arxiv.2612.40786: openalex:W7254619587, openalex:W7254619587
