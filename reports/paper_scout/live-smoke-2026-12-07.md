# Paper Scout Live Smoke Report - 2026-12-07

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 550
- **Candidates fetched:** 512
- **Unique papers:** 474
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 412
- Sample title: PIVOT: A Unified Agentic Framework for Streaming Long-Video Understanding
- Sample source ID: 2612.07981
- Sample URL: https://arxiv.org/abs/2612.07981v1
- Sample published date: 2026-12-04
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

- relevant: 17
- maybe: 61
- irrelevant: 396

## Top Relevant Or Maybe Papers

- **Rolling Parametric Memory Bridge (Model Bridge, Version 2.0): Non-Commutative Conformal Theory, Dual-Tier Lossless Synergy, and Community Benchmark Evaluation on Frozen Backbones** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://doi.org/10.5281/zenodo.24688731
- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740v1
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **WMem: Learning to Remember by Modeling Memory Dynamics with World Models** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2611.41270
- **Tracking-by-text: Supplementing Appearance-based Object Trackers with Textual Memory** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.07918v1
- **MetaDecomp: Adaptive Task Decomposition via Meta-Learned Procedural Memory** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2611.33822
- **MOV-Evol: Evolving Procedural Memory for Agents Through Maturation, Orchestration, and Valuation** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.01258v1

## Source Failures

- semantic_scholar (HTTP/API error) for `procedural memory language model`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.07885: arxiv:2612.07885, arxiv:2612.07885, arxiv:2612.07885
- arxiv:2612.07857: arxiv:2612.07857, arxiv:2612.07857, arxiv:2612.07857
- arxiv:2612.07782: arxiv:2612.07782, arxiv:2612.07782
- arxiv:2612.07503: arxiv:2612.07503, arxiv:2612.07503, arxiv:2612.07503
- arxiv:2612.07455: arxiv:2612.07455, arxiv:2612.07455, arxiv:2612.07455, arxiv:2612.07455
- arxiv:2612.07398: arxiv:2612.07398, arxiv:2612.07398, arxiv:2612.07398, arxiv:2612.07398, arxiv:2612.07398
- arxiv:2612.07005: arxiv:2612.07005, arxiv:2612.07005
- arxiv:2612.06943: arxiv:2612.06943, arxiv:2612.06943
- arxiv:2612.06851: arxiv:2612.06851, arxiv:2612.06851
- arxiv:2612.06827: arxiv:2612.06827, arxiv:2612.06827
- arxiv:2612.06798: arxiv:2612.06798, arxiv:2612.06798
- arxiv:2612.06745: arxiv:2612.06745, arxiv:2612.06745
- arxiv:2612.06712: arxiv:2612.06712, arxiv:2612.06712
- arxiv:2612.07682: arxiv:2612.07682, arxiv:2612.07682
- arxiv:2612.07980: arxiv:2612.07980, arxiv:2612.07980
- arxiv:2612.07818: arxiv:2612.07818, arxiv:2612.07818
- arxiv:2612.07676: arxiv:2612.07676, arxiv:2612.07676
- arxiv:2612.07587: arxiv:2612.07587, arxiv:2612.07587
- arxiv:2612.07060: arxiv:2612.07060, arxiv:2612.07060
- arxiv:2612.06859: arxiv:2612.06859, arxiv:2612.06859
- arxiv:2612.06841: arxiv:2612.06841, arxiv:2612.06841
- doi:10.1145/3863973: openalex:W4393942320, openalex:W4393942320
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.48550/arxiv.2612.05129: openalex:W7242543212, openalex:W7242543212
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- doi:10.48550/arxiv.2611.34762: openalex:W7240040638, openalex:W7240040638
- doi:10.48550/arxiv.2612.05616: openalex:W7242596760, openalex:W7242596760
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
