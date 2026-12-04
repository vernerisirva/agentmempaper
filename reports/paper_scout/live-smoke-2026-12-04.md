# Paper Scout Live Smoke Report - 2026-12-04

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 550
- **Candidates fetched:** 514
- **Unique papers:** 486
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 414
- Sample title: FireAnt: Efficient on-device agentic phone control
- Sample source ID: 2612.06285
- Sample URL: https://arxiv.org/abs/2612.06285v1
- Sample published date: 2026-12-03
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

- relevant: 21
- maybe: 67
- irrelevant: 398

## Top Relevant Or Maybe Papers

- **Read-After-Write Staleness and History Erasure in Asynchronous LLM Agent Memory** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24446418
- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation** (relevant, 100/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2611.27166
- **LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.04831v1
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740v1
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **Who Stole My Gravity? Probing Frontier Models Beyond Conventional Play** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.05882v1
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270
- **Rolling Parametric Memory Bridge: Training-Free Forward Weight Modulation for Million-Token Knowledge Scaling and Long-Horizon Agents** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731

## Source Failures

- semantic_scholar (HTTP/API error) for `procedural memory language model`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.06285: arxiv:2612.06285, arxiv:2612.06285
- arxiv:2612.06137: arxiv:2612.06137, arxiv:2612.06137
- arxiv:2612.05986: arxiv:2612.05986, arxiv:2612.05986, arxiv:2612.05986
- arxiv:2612.05939: arxiv:2612.05939, arxiv:2612.05939
- arxiv:2612.05882: arxiv:2612.05882, arxiv:2612.05882
- arxiv:2612.05815: arxiv:2612.05815, arxiv:2612.05815
- arxiv:2612.05687: arxiv:2612.05687, arxiv:2612.05687
- arxiv:2612.05645: arxiv:2612.05645, arxiv:2612.05645
- arxiv:2612.05422: arxiv:2612.05422, arxiv:2612.05422
- arxiv:2612.05225: arxiv:2612.05225, arxiv:2612.05225
- arxiv:2612.06319: arxiv:2612.06319, arxiv:2612.06319
- arxiv:2612.05701: arxiv:2612.05701, arxiv:2612.05701
- arxiv:2612.05317: arxiv:2612.05317, arxiv:2612.05317
- arxiv:2612.05204: arxiv:2612.05204, arxiv:2612.05204
- arxiv:2612.06134: arxiv:2612.06134, arxiv:2612.06134
- arxiv:2612.05733: arxiv:2612.05733, arxiv:2612.05733
- arxiv:2612.05672: arxiv:2612.05672, arxiv:2612.05672
- arxiv:2612.05516: arxiv:2612.05516, arxiv:2612.05516
- arxiv:2612.05195: arxiv:2612.05195, arxiv:2612.05195
- doi:10.1145/3863973: openalex:W4393942320, openalex:W4393942320
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- openalex:W7242543212: openalex:W7242543212, openalex:W7242543212
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
- doi:10.48550/arxiv.2611.27973: openalex:W7238834291, openalex:W7238834291
