# Paper Scout Live Smoke Report - 2027-01-02

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 225
- **Candidates fetched:** 130
- **Unique papers:** 119
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 25
- Sample title: Cross-solver multibody modelling and verification with language-model agents
- Sample source ID: 2612.51172
- Sample URL: https://arxiv.org/abs/2612.51172v1
- Sample published date: 2026-12-31
- Abstract: yes
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aprocedural+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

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
- Converted candidates: 5
- Sample title: Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory
- Sample source ID: 3436fc293986a246bb9da7b1c8d75b049404fa9d
- Sample URL: https://www.semanticscholar.org/paper/3436fc293986a246bb9da7b1c8d75b049404fa9d
- Sample published date: 2026-12-24
- Abstract: yes


## Decisions

- relevant: 24
- maybe: 29
- irrelevant: 66

## Top Relevant Or Maybe Papers

- **Tacitor: Linear Sequence and 3D World Modeling via Real Polar-Decomposition Working Cores and Channel-Polarized Bounded Episodic Memory** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.25648105
- **RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.34253
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://www.semanticscholar.org/paper/ce891e3cb2443e27bfb0340005a7aa1800918347
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931
- **Long-Term Memory for AI Agents: A Systematic Survey of Episodic, Semantic, and Procedural Memory, Retrieval, and Forgetting** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25776130
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://www.semanticscholar.org/paper/3436fc293986a246bb9da7b1c8d75b049404fa9d
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671
- **CineLong: Consistent Long-Horizon Multi-Shot Audio-Visual Generation** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.48799v1
- **Are We Ready For An Agent-Native Memory System? [What Matters in Agent Memory Systems? An Experimental Study]** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25313023
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380

## Source Failures

- arxiv (HTTP/API error) for `procedural memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aprocedural+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

## Deduplication Examples

- openalex:W7254993695: openalex:W7254993695, openalex:W7254993695
- doi:10.48550/arxiv.2612.33999: openalex:W7253940683, openalex:W7253940683, openalex:W7253940683
- doi:10.5281/zenodo.25430165: openalex:W7252977220, openalex:W7252977220
- doi:10.48550/arxiv.2612.39702: openalex:W7254260467, openalex:W7254260467
- doi:10.5281/zenodo.25787701: openalex:W7255233966, openalex:W7255233966
- doi:10.83249/75wg-2r64: openalex:W7255221510, openalex:W7255221510
- doi:10.5281/zenodo.25747383: openalex:W7255097533, openalex:W7255097533
- doi:10.48550/arxiv.2612.45943: openalex:W7255101718, openalex:W7255101718
- doi:10.48550/arxiv.2612.40786: openalex:W7254619587, openalex:W7254619587
- doi:10.5281/zenodo.25769941: openalex:W7255071180, openalex:W7255071180
