# Paper Scout Live Smoke Report - 2026-12-11

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 550
- **Candidates fetched:** 510
- **Unique papers:** 481
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 410
- Sample title: Towards a Zero-Trust Communication Plane for Networked LLM Agent Systems
- Sample source ID: 2612.17184
- Sample URL: https://arxiv.org/abs/2612.17184v1
- Sample published date: 2026-12-10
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
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 14
- maybe: 68
- irrelevant: 399

## Top Relevant Or Maybe Papers

- **Rolling Parametric Memory Bridge (Model Bridge): A Unified Dual-Module Zero-Retraining Parametric Architecture for Enterprise Structured Knowledge Bases and Long-Horizon Conversational Context Streams** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731
- **OmniMemBench: Towards Scalable Evaluation of Long-Term Omni-Modal Agent Memory** (relevant, 100/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2611.41580
- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Long- and Short-Term Memory in Large Language Models** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24971087
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740v1
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270
- **MOV-Evol: Evolving Procedural Memory for Agents Through Maturation, Orchestration, and Valuation** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.01258

## Source Failures

- semantic_scholar (HTTP/API error) for `procedural memory language model`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.17172: arxiv:2612.17172, arxiv:2612.17172
- arxiv:2612.17171: arxiv:2612.17171, arxiv:2612.17171
- arxiv:2612.17124: arxiv:2612.17124, arxiv:2612.17124
- arxiv:2612.17071: arxiv:2612.17071, arxiv:2612.17071
- arxiv:2612.17067: arxiv:2612.17067, arxiv:2612.17067
- arxiv:2612.16973: arxiv:2612.16973, arxiv:2612.16973
- arxiv:2612.16954: arxiv:2612.16954, arxiv:2612.16954
- arxiv:2612.16892: arxiv:2612.16892, arxiv:2612.16892, arxiv:2612.16892
- arxiv:2612.16865: arxiv:2612.16865, arxiv:2612.16865, arxiv:2612.16865
- arxiv:2612.16603: arxiv:2612.16603, arxiv:2612.16603
- arxiv:2612.16576: arxiv:2612.16576, arxiv:2612.16576
- arxiv:2612.16433: arxiv:2612.16433, arxiv:2612.16433
- arxiv:2612.16358: arxiv:2612.16358, arxiv:2612.16358
- arxiv:2612.16239: arxiv:2612.16239, arxiv:2612.16239
- arxiv:2612.16090: arxiv:2612.16090, arxiv:2612.16090
- arxiv:2612.15943: arxiv:2612.15943, arxiv:2612.15943
- arxiv:2612.15352: arxiv:2612.15352, arxiv:2612.15352
- arxiv:2612.15347: arxiv:2612.15347, arxiv:2612.15347
- arxiv:2612.17333: arxiv:2612.17333, arxiv:2612.17333
- arxiv:2612.17271: arxiv:2612.17271, arxiv:2612.17271
- doi:10.48550/arxiv.2612.14993: openalex:W7250220463, openalex:W7250220463
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.48550/arxiv.2612.14388: openalex:W7250142513, openalex:W7250142513
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
- doi:10.1145/3872265: openalex:W4407713029, openalex:W4407713029
