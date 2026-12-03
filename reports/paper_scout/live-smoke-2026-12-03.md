# Paper Scout Live Smoke Report - 2026-12-03

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 550
- **Candidates fetched:** 512
- **Unique papers:** 480
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 412
- Sample title: AutoCache: Agentic Search for LLM Prefix Cache Compression
- Sample source ID: 2612.03651
- Sample URL: https://arxiv.org/abs/2612.03651v1
- Sample published date: 2026-12-02
- Abstract: yes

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
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 19
- maybe: 64
- irrelevant: 397

## Top Relevant Or Maybe Papers

- **Schema-Mem: Structured and Evolving Memory for Long-term Conversational Knowledge** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03541v1
- **Read-After-Write Staleness and History Erasure in Asynchronous LLM Agent Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24446418
- **OmniMemBench: Towards Scalable Evaluation of Long-Term Omni-Modal Agent Memory** (relevant, 100/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2611.41580
- **Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation** (relevant, 100/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2611.27166
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612v1
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **Agent Memory & State Management: A Unified Framework for Persistent Memory, Stateful Execution, and Reliable Autonomous AI Systems** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.24368985
- **Adaptive Mutual–Human Shared Memory: A Universal Framework for Multi-Model Memory Sharing, Human-Assisted Memory Management, and Adaptive Mechanism Switching** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.24362547
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270
- **Rolling Parametric Memory Bridge: Training-Free Forward Weight Modulation for Million-Token Knowledge Scaling and Long-Horizon Agents** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731

## Source Failures

- semantic_scholar (HTTP/API error) for `procedural memory language model`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.03651: arxiv:2612.03651, arxiv:2612.03651
- arxiv:2612.03557: arxiv:2612.03557, arxiv:2612.03557
- arxiv:2612.03541: arxiv:2612.03541, arxiv:2612.03541
- arxiv:2612.03321: arxiv:2612.03321, arxiv:2612.03321
- arxiv:2612.03187: arxiv:2612.03187, arxiv:2612.03187, arxiv:2612.03187
- arxiv:2612.02942: arxiv:2612.02942, arxiv:2612.02942
- arxiv:2612.02762: arxiv:2612.02762, arxiv:2612.02762
- arxiv:2612.02758: arxiv:2612.02758, arxiv:2612.02758
- arxiv:2612.02741: arxiv:2612.02741, arxiv:2612.02741, arxiv:2612.02741
- arxiv:2612.02442: arxiv:2612.02442, arxiv:2612.02442
- arxiv:2612.02376: arxiv:2612.02376, arxiv:2612.02376
- arxiv:2612.02290: arxiv:2612.02290, arxiv:2612.02290
- arxiv:2612.01942: arxiv:2612.01942, arxiv:2612.01942
- arxiv:2611.37263: arxiv:2611.37263, arxiv:2611.37263
- arxiv:2612.03522: arxiv:2612.03522, arxiv:2612.03522
- arxiv:2612.03069: arxiv:2612.03069, arxiv:2612.03069
- arxiv:2612.02720: arxiv:2612.02720, arxiv:2612.02720
- arxiv:2612.02631: arxiv:2612.02631, arxiv:2612.02631
- arxiv:2612.02370: arxiv:2612.02370, arxiv:2612.02370
- doi:10.5281/zenodo.24368985: openalex:W7236749474, openalex:W7236749474
- doi:10.1145/3863973: openalex:W4393942320, openalex:W4393942320
- doi:10.21203/rs.3.rs-11495678/v1: openalex:W7212078144, openalex:W7212078144
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.5281/zenodo.24362547: openalex:W7236804866, openalex:W7236804866
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- doi:10.48550/arxiv.2611.28298: openalex:W7239400910, openalex:W7239400910
- doi:10.48550/arxiv.2611.34762: openalex:W7240040638, openalex:W7240040638
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
- doi:10.48550/arxiv.2611.27973: openalex:W7238834291, openalex:W7238834291
