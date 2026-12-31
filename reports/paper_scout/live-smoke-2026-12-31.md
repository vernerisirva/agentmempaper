# Paper Scout Live Smoke Report - 2026-12-31

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 200
- **Candidates fetched:** 104
- **Unique papers:** 96
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: AgentForgetBench: A Benchmark for Deletion Granularity in Agent Memory
- Sample source ID: W7253997123
- Sample URL: https://arxiv.org/abs/2612.33038
- Sample published date: 2026-12-20
- Abstract: yes

### semantic_scholar

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 4
- Sample title: Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory
- Sample source ID: 3436fc293986a246bb9da7b1c8d75b049404fa9d
- Sample URL: https://www.semanticscholar.org/paper/3436fc293986a246bb9da7b1c8d75b049404fa9d
- Sample published date: 2026-12-24
- Abstract: yes


## Decisions

- relevant: 19
- maybe: 22
- irrelevant: 55

## Top Relevant Or Maybe Papers

- **Tacitor: Linear Sequence and 3D World Modeling via Real Polar-Decomposition Working Cores and Channel-Polarized Bounded Episodic Memory** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.25648105
- **RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.34253
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://www.semanticscholar.org/paper/3436fc293986a246bb9da7b1c8d75b049404fa9d
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671
- **Are We Ready For An Agent-Native Memory System? [What Matters in Agent Memory Systems? An Experimental Study]** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25313023
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380
- **Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents** (relevant, 99/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.34056
- **QMemBench: Benchmarking Query-Conditioned Agent Memory for Personalized E-Commerce** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.33267

## Source Failures

- arxiv (HTTP/API error) for `agent memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

## Deduplication Examples

- openalex:W7254993695: openalex:W7254993695, openalex:W7254993695
- doi:10.48550/arxiv.2612.33999: openalex:W7253940683, openalex:W7253940683, openalex:W7253940683
- doi:10.5281/zenodo.25430165: openalex:W7252977220, openalex:W7252977220
- doi:10.48550/arxiv.2612.39702: openalex:W7254260467, openalex:W7254260467
- openalex:W7255101718: openalex:W7255101718, openalex:W7255101718
- doi:10.48550/arxiv.2612.40786: openalex:W7254619587, openalex:W7254619587
- doi:10.5281/zenodo.25540069: openalex:W7253991948, openalex:W7253991948
