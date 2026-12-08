# Paper Scout Live Smoke Report - 2026-12-08

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 550
- **Candidates fetched:** 511
- **Unique papers:** 479
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 411
- Sample title: WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling
- Sample source ID: 2612.11702
- Sample URL: https://arxiv.org/abs/2612.11702v1
- Sample published date: 2026-12-07
- Abstract: yes

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: Leto: Utility-Centric Agent Memory
- Sample source ID: W7239887866
- Sample URL: https://arxiv.org/abs/2611.33005
- Sample published date: 2026-11-24
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 21
- maybe: 64
- irrelevant: 394

## Top Relevant Or Maybe Papers

- **Setting, Topic, Target, and Goal: Modeling Contextual Applicability for Preference Memory Retrieval in LLM Agents** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.10557v1
- **Reflective Dual-level Memory-augmented Agent for Long Video Comprehension** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.10379v1
- **Patch, Don't Retrain: Can LLM Agents Program the Weights of a Complex Robot Policy?** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.10458v1
- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2611.33612
- **Different Strokes for Different Folks: Memory Transformation Routing for LLM Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.10320v1
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740v1
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **What Matters Right Now? Unpacking Attention Misalignment in Multi-Turn Human-AI Interaction** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.11568v1

## Source Failures

- semantic_scholar (HTTP/API error) for `procedural memory language model`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.11675: arxiv:2612.11675, arxiv:2612.11675
- arxiv:2612.11614: arxiv:2612.11614, arxiv:2612.11614
- arxiv:2612.11568: arxiv:2612.11568, arxiv:2612.11568
- arxiv:2612.11463: arxiv:2612.11463, arxiv:2612.11463
- arxiv:2612.11333: arxiv:2612.11333, arxiv:2612.11333, arxiv:2612.11333
- arxiv:2612.11196: arxiv:2612.11196, arxiv:2612.11196
- arxiv:2612.11103: arxiv:2612.11103, arxiv:2612.11103
- arxiv:2612.10884: arxiv:2612.10884, arxiv:2612.10884
- arxiv:2612.11042: arxiv:2612.11042, arxiv:2612.11042
- arxiv:2612.08595: arxiv:2612.08595, arxiv:2612.08595
- arxiv:2612.07455: arxiv:2612.07455, arxiv:2612.07455
- arxiv:2612.07398: arxiv:2612.07398, arxiv:2612.07398
- arxiv:2612.11281: arxiv:2612.11281, arxiv:2612.11281
- arxiv:2612.10663: arxiv:2612.10663, arxiv:2612.10663
- arxiv:2612.11592: arxiv:2612.11592, arxiv:2612.11592
- arxiv:2612.11567: arxiv:2612.11567, arxiv:2612.11567
- arxiv:2612.11426: arxiv:2612.11426, arxiv:2612.11426
- arxiv:2612.11425: arxiv:2612.11425, arxiv:2612.11425
- arxiv:2612.11416: arxiv:2612.11416, arxiv:2612.11416
- arxiv:2612.11378: arxiv:2612.11378, arxiv:2612.11378
- arxiv:2612.11037: arxiv:2612.11037, arxiv:2612.11037
- arxiv:2612.10980: arxiv:2612.10980, arxiv:2612.10980
- doi:10.1145/3863973: openalex:W4393942320, openalex:W4393942320
- doi:10.48550/arxiv.2611.41270: openalex:W7241988695, openalex:W7241988695
- doi:10.48550/arxiv.2611.39306: openalex:W7242020146, openalex:W7242020146
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.1111/lang.70071: openalex:W7167249713, openalex:W7167249713
- doi:10.48550/arxiv.2612.05129: openalex:W7242543212, openalex:W7242543212
- doi:10.83249/j3ar-ej62: openalex:W7243985950, openalex:W7243985950
- doi:10.48550/arxiv.2611.34762: openalex:W7240040638, openalex:W7240040638
- doi:10.48550/arxiv.2611.37263: openalex:W7241653507, openalex:W7241653507
