# Paper Scout Live Smoke Report - 2026-12-24

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 250
- **Candidates fetched:** 154
- **Unique papers:** 149
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 50
- Sample title: Code2Object : Benchmarking and Harnessing Agentic 3D Code Generation
- Sample source ID: 2612.39734
- Sample URL: https://arxiv.org/abs/2612.39734v1
- Sample published date: 2026-12-23
- Abstract: yes
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aparametric+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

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
- Sample title: MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates
- Sample source ID: ce891e3cb2443e27bfb0340005a7aa1800918347
- Sample URL: https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- Sample published date: 2026-12-20
- Abstract: yes


## Decisions

- relevant: 21
- maybe: 29
- irrelevant: 99

## Top Relevant Or Maybe Papers

- **RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.34253
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931
- **Development and Experimental Investigation of a Hybrid Memory System for a Small Language Model-Based AI Agent** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.25147256
- **Are We Ready For An Agent-Native Memory System? [What Matters in Agent Memory Systems? An Experimental Study]** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25313023
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380
- **Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents** (relevant, 99/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.34056
- **QMemBench: Benchmarking Query-Conditioned Agent Memory for Personalized E-Commerce** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.33267
- **Hercyna: Decision-Scored Agent Memory Benchmark** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://doi.org/10.5281/zenodo.25277199
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117

## Source Failures

- arxiv (HTTP/API error) for `parametric memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aparametric+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

## Deduplication Examples

- arxiv:2612.39734: arxiv:2612.39734, arxiv:2612.39734
- doi:10.48550/arxiv.2612.33999: openalex:W7253940683, openalex:W7253940683, openalex:W7253940683
- doi:10.5281/zenodo.25430165: openalex:W7252977220, openalex:W7252977220
- doi:10.1145/3796507: openalex:W7133976416, openalex:W7133976416
