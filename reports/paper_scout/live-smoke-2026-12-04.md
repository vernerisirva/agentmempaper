# Paper Scout Live Smoke Report - 2026-12-04

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 1
- **Sources failed:** 2
- **Raw records:** 150
- **Candidates fetched:** 100
- **Unique papers:** 92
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
- Sample title: Agent Memory
- Sample source ID: W7238877371
- Sample URL: https://doi.org/10.1002/9781394324613.ch6
- Sample published date: 2026-11-23
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 13
- maybe: 28
- irrelevant: 51

## Top Relevant Or Maybe Papers

- **Read-After-Write Staleness and History Erasure in Asynchronous LLM Agent Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24446418
- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation** (relevant, 100/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2611.27166
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270
- **Rolling Parametric Memory Bridge: Training-Free Forward Weight Modulation for Million-Token Knowledge Scaling and Long-Horizon Agents** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731
- **MetaDecomp: Adaptive Task Decomposition via Meta-Learned Procedural Memory** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2611.33822
- **MOV-Evol: Evolving Procedural Memory for Agents Through Maturation, Orchestration, and Valuation** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.01258
- **Engram: Multi-Stage Memory for Agentic Tuning of Heterogeneous Models** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2611.28356

## Source Failures

- arxiv (HTTP/API error) for `agent memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- semantic_scholar (HTTP/API error) for `memory distillation`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- doi:10.1145/3863973: openalex:W4393942320, openalex:W4393942320
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- openalex:W7242543212: openalex:W7242543212, openalex:W7242543212
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
- doi:10.48550/arxiv.2611.27973: openalex:W7238834291, openalex:W7238834291
