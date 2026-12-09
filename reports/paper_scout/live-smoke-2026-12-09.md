# Paper Scout Live Smoke Report - 2026-12-09

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 575
- **Candidates fetched:** 512
- **Unique papers:** 486
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 411
- Sample title: Blaze: Portable ML Compilation From Plain Loops for Humans and Agents
- Sample source ID: 2612.13627
- Sample URL: https://arxiv.org/abs/2612.13627v1
- Sample published date: 2026-12-08
- Abstract: yes

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: agent-memory-integration: public reference implementation (v0.1.0)
- Sample source ID: W7241604827
- Sample URL: https://doi.org/10.5281/zenodo.24679569
- Sample published date: 2026-11-30
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 1
- Sample title: Mixed-Initiative Hierarchical Robot Control with Procedural Memory
- Sample source ID: 9e47ceab555f4fa95d4e8a9eebc81abe3f1a0588
- Sample URL: https://www.semanticscholar.org/paper/9e47ceab555f4fa95d4e8a9eebc81abe3f1a0588
- Sample published date: 2026-12-05
- Abstract: yes
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 19
- maybe: 58
- irrelevant: 409

## Top Relevant Or Maybe Papers

- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **GuardMem: A Risk-Aware Gated Long-Term Memory System for IoT Edge Agents** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.12439v1
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740v1
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **GraphGit: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.13192v1
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982v1
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270

## Source Failures

- semantic_scholar (HTTP/API error) for `memory distillation`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.13627: arxiv:2612.13627, arxiv:2612.13627
- arxiv:2612.13513: arxiv:2612.13513, arxiv:2612.13513
- arxiv:2612.13350: arxiv:2612.13350, arxiv:2612.13350
- arxiv:2612.13219: arxiv:2612.13219, arxiv:2612.13219
- arxiv:2612.13192: arxiv:2612.13192, arxiv:2612.13192
- arxiv:2612.12957: arxiv:2612.12957, arxiv:2612.12957
- arxiv:2612.12902: arxiv:2612.12902, arxiv:2612.12902, arxiv:2612.12902
- arxiv:2612.12633: arxiv:2612.12633, arxiv:2612.12633
- arxiv:2612.12621: arxiv:2612.12621, arxiv:2612.12621
- arxiv:2612.12580: arxiv:2612.12580, arxiv:2612.12580
- arxiv:2612.12493: arxiv:2612.12493, arxiv:2612.12493
- arxiv:2612.12668: arxiv:2612.12668, arxiv:2612.12668
- arxiv:2612.08595: arxiv:2612.08595, arxiv:2612.08595, semantic_scholar:9e47ceab555f4fa95d4e8a9eebc81abe3f1a0588
- arxiv:2612.07455: arxiv:2612.07455, arxiv:2612.07455
- arxiv:2612.07398: arxiv:2612.07398, arxiv:2612.07398
- arxiv:2612.11333: arxiv:2612.11333, arxiv:2612.11333
- arxiv:2612.13392: arxiv:2612.13392, arxiv:2612.13392
- arxiv:2612.12838: arxiv:2612.12838, arxiv:2612.12838
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- doi:10.48550/arxiv.2612.05129: openalex:W7242543212, openalex:W7242543212
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
