# Paper Scout Live Smoke Report - 2026-12-01

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 200
- **Candidates fetched:** 101
- **Unique papers:** 94
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden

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

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 1
- Sample title: ProcMEM: Learning Reusable Procedural Memory from Experience via Non-Parametric PPO for LLM Agents
- Sample source ID: 57563394951aebb6d7f5611808eac0ba14a5bb87
- Sample URL: https://www.semanticscholar.org/paper/57563394951aebb6d7f5611808eac0ba14a5bb87
- Sample published date: 2026
- Abstract: no


## Decisions

- relevant: 13
- maybe: 24
- irrelevant: 57

## Top Relevant Or Maybe Papers

- **Read-After-Write Staleness and History Erasure in Asynchronous LLM Agent Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24446418
- **Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation** (relevant, 100/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2611.27166
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **Agent Memory & State Management: A Unified Framework for Persistent Memory, Stateful Execution, and Reliable Autonomous AI Systems** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.24368985
- **Coding Agent Memory Benchmark: LongMemEval-S, LoCoMo, and 19,195-Session Day-Zero Evaluation** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://doi.org/10.5281/zenodo.24416711
- **Rolling Parametric Memory Bridge: Training-Free Forward Weight Modulation for Million-Token Knowledge Scaling and Long-Horizon Agents** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731
- **ProcMEM: Learning Reusable Procedural Memory from Experience via Non-Parametric PPO for LLM Agents** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://www.semanticscholar.org/paper/57563394951aebb6d7f5611808eac0ba14a5bb87
- **MetaDecomp: Adaptive Task Decomposition via Meta-Learned Procedural Memory** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2611.33822
- **LMMR: Learned Multigranular Memory Retrieval for Small Language Model Agents** (relevant, 91/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.22425
- **Engram: Multi-Stage Memory for Agentic Tuning of Heterogeneous Models** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2611.28356

## Source Failures

- arxiv (HTTP/API error) for `agent memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden

## Deduplication Examples

- doi:10.5281/zenodo.24368985: openalex:W7236749474, openalex:W7236749474
- doi:10.1145/3863973: openalex:W4393942320, openalex:W4393942320
- doi:10.21203/rs.3.rs-11495678/v1: openalex:W7212078144, openalex:W7212078144
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- doi:10.48550/arxiv.2611.28298: openalex:W7239400910, openalex:W7239400910
- doi:10.48550/arxiv.2611.34762: openalex:W7240040638, openalex:W7240040638
- doi:10.48550/arxiv.2611.27973: openalex:W7238834291, openalex:W7238834291
