# Paper Scout Live Smoke Report - 2026-12-14

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 575
- **Candidates fetched:** 511
- **Unique papers:** 479
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 410
- Sample title: Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation
- Sample source ID: 2612.19032
- Sample URL: https://arxiv.org/abs/2612.19032v1
- Sample published date: 2026-12-11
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

- relevant: 16
- maybe: 70
- irrelevant: 393

## Top Relevant Or Maybe Papers

- **Rolling Parametric Memory Bridge (Model Bridge): A Unified Dual-Module Zero-Retraining Parametric Architecture for Enterprise Structured Knowledge Bases and Long-Horizon Conversational Context Streams** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731
- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Long- and Short-Term Memory in Large Language Models** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24971087
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117v1
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270
- **StrataMem: Heterogeneous Memory Abstractions for Efficient Streaming Video Reasoning** (relevant, 91/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.18304v1

## Source Failures

- semantic_scholar (HTTP/API error) for `memory distillation`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.18795: arxiv:2612.18795, arxiv:2612.18795
- arxiv:2612.18534: arxiv:2612.18534, arxiv:2612.18534
- arxiv:2612.18323: arxiv:2612.18323, arxiv:2612.18323, arxiv:2612.18323
- arxiv:2612.18291: arxiv:2612.18291, arxiv:2612.18291
- arxiv:2612.18217: arxiv:2612.18217, arxiv:2612.18217
- arxiv:2612.18215: arxiv:2612.18215, arxiv:2612.18215
- arxiv:2612.18211: arxiv:2612.18211, arxiv:2612.18211
- arxiv:2612.18163: arxiv:2612.18163, arxiv:2612.18163, arxiv:2612.18163
- arxiv:2612.18158: arxiv:2612.18158, arxiv:2612.18158
- arxiv:2612.18142: arxiv:2612.18142, arxiv:2612.18142
- arxiv:2612.18117: arxiv:2612.18117, arxiv:2612.18117
- arxiv:2612.18060: arxiv:2612.18060, arxiv:2612.18060
- arxiv:2612.17570: arxiv:2612.17570, arxiv:2612.17570
- arxiv:2612.17172: arxiv:2612.17172, arxiv:2612.17172
- arxiv:2612.18693: arxiv:2612.18693, arxiv:2612.18693
- arxiv:2612.08595: arxiv:2612.08595, semantic_scholar:9e47ceab555f4fa95d4e8a9eebc81abe3f1a0588
- arxiv:2612.17997: arxiv:2612.17997, arxiv:2612.17997
- arxiv:2612.18111: arxiv:2612.18111, arxiv:2612.18111
- arxiv:2612.15352: arxiv:2612.15352, arxiv:2612.15352
- arxiv:2612.15347: arxiv:2612.15347, arxiv:2612.15347
- arxiv:2612.19017: arxiv:2612.19017, arxiv:2612.19017
- arxiv:2612.18769: arxiv:2612.18769, arxiv:2612.18769
- arxiv:2612.18668: arxiv:2612.18668, arxiv:2612.18668
- arxiv:2612.18432: arxiv:2612.18432, arxiv:2612.18432
- arxiv:2612.18128: arxiv:2612.18128, arxiv:2612.18128
- doi:10.5281/zenodo.24988711: openalex:W7248792631, openalex:W7248792631
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.48550/arxiv.2612.14388: openalex:W7250142513, openalex:W7250142513
- doi:10.1145/3872265: openalex:W4407713029, openalex:W4407713029
