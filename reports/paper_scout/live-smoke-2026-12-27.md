# Paper Scout Live Smoke Report - 2026-12-27

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 525
- **Candidates fetched:** 513
- **Unique papers:** 472
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 413
- Sample title: Memory in the Last Place: Stored Records for Coding Agents with a Bounded Net Loss
- Sample source ID: 2612.41406
- Sample URL: https://arxiv.org/abs/2612.41406v1
- Sample published date: 2026-12-24
- Abstract: yes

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

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 26
- maybe: 47
- irrelevant: 399

## Top Relevant Or Maybe Papers

- **SQCAD: Lifecycle-Aware Authorization for Scope-Qualified Persistent Memory in Long-Term Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40302v1
- **RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.34253
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931v1
- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671v1
- **Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.40671
- **Development and Experimental Investigation of a Hybrid Memory System for a Small Language Model-Based AI Agent** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.25147256
- **Are We Ready For An Agent-Native Memory System? [What Matters in Agent Memory Systems? An Experimental Study]** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://doi.org/10.5281/zenodo.25313023
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380
- **QMemBench: Benchmarking Query-Conditioned Agent Memory for Personalized E-Commerce** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.33267

## Source Failures

- semantic_scholar (HTTP/API error) for `agent memory`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.41406: arxiv:2612.41406, arxiv:2612.41406
- arxiv:2612.41397: arxiv:2612.41397, arxiv:2612.41397
- arxiv:2612.41368: arxiv:2612.41368, arxiv:2612.41368, arxiv:2612.41368
- arxiv:2612.41273: arxiv:2612.41273, arxiv:2612.41273, arxiv:2612.41273
- arxiv:2612.41207: arxiv:2612.41207, arxiv:2612.41207, arxiv:2612.41207, arxiv:2612.41207
- arxiv:2612.41075: arxiv:2612.41075, arxiv:2612.41075
- arxiv:2612.41020: arxiv:2612.41020, arxiv:2612.41020
- arxiv:2612.40964: arxiv:2612.40964, arxiv:2612.40964
- arxiv:2612.40783: arxiv:2612.40783, arxiv:2612.40783
- arxiv:2612.40671: arxiv:2612.40671, arxiv:2612.40671, arxiv:2612.40671
- arxiv:2612.40654: arxiv:2612.40654, arxiv:2612.40654
- arxiv:2612.40629: arxiv:2612.40629, arxiv:2612.40629
- arxiv:2612.40577: arxiv:2612.40577, arxiv:2612.40577
- arxiv:2612.40541: arxiv:2612.40541, arxiv:2612.40541
- arxiv:2612.40465: arxiv:2612.40465, arxiv:2612.40465
- arxiv:2612.40340: arxiv:2612.40340, arxiv:2612.40340, arxiv:2612.40340
- arxiv:2612.40302: arxiv:2612.40302, arxiv:2612.40302
- arxiv:2612.39734: arxiv:2612.39734, arxiv:2612.39734, arxiv:2612.39734
- arxiv:2612.41283: arxiv:2612.41283, arxiv:2612.41283
- arxiv:2612.40502: arxiv:2612.40502, arxiv:2612.40502
- arxiv:2612.40315: arxiv:2612.40315, arxiv:2612.40315
- arxiv:2612.41450: arxiv:2612.41450, arxiv:2612.41450
- arxiv:2612.41022: arxiv:2612.41022, arxiv:2612.41022
- arxiv:2612.40984: arxiv:2612.40984, arxiv:2612.40984
- arxiv:2612.40749: arxiv:2612.40749, arxiv:2612.40749
- arxiv:2612.40227: arxiv:2612.40227, arxiv:2612.40227
- arxiv:2612.40183: arxiv:2612.40183, arxiv:2612.40183
- doi:10.48550/arxiv.2612.33999: openalex:W7253940683, openalex:W7253940683, openalex:W7253940683
- doi:10.5281/zenodo.25430165: openalex:W7252977220, openalex:W7252977220
- doi:10.48550/arxiv.2612.39702: openalex:W7254260467, openalex:W7254260467
- doi:10.1145/3796507: openalex:W7133976416, openalex:W7133976416
- doi:10.48550/arxiv.2612.40786: openalex:W7254619587, openalex:W7254619587
- doi:10.5281/zenodo.25540069: openalex:W7253991948, openalex:W7253991948
