# Paper Scout Live Smoke Report - 2026-12-17

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 550
- **Candidates fetched:** 512
- **Unique papers:** 487
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 412
- Sample title: MOSAIC: Benchmarking Late-Bound Robotic Manipulation
- Sample source ID: 2612.27226
- Sample URL: https://arxiv.org/abs/2612.27226v1
- Sample published date: 2026-12-16
- Abstract: yes

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: Hercyna: Decision-Scored Agent Memory Benchmark
- Sample source ID: W7252589057
- Sample URL: https://doi.org/10.5281/zenodo.25277199
- Sample published date: 2026-12-16
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 18
- maybe: 70
- irrelevant: 399

## Top Relevant Or Maybe Papers

- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Long- and Short-Term Memory in Large Language Models** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24971087
- **Development and Experimental Investigation of a Hybrid Memory System for a Small Language Model-Based AI Agent** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.25147256
- **BoRSI: Brain-Oriented Recursive Self-Improvement for Agents** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.24958v1
- **WorkMem: Evolving Workspace Memory for Long-Horizon Agents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.20547v1
- **Hercyna: Decision-Scored Agent Memory Benchmark** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://doi.org/10.5281/zenodo.25277199
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117
- **T$^2$-Cache: Selective Procedural Memory Intervention for Search Agents** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.24730v1
- **T$^2$-Cache: Selective Procedural Memory Intervention for Search Agents** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.24730

## Source Failures

- semantic_scholar (HTTP/API error) for `procedural memory language model`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.27226: arxiv:2612.27226, arxiv:2612.27226
- arxiv:2612.27078: arxiv:2612.27078, arxiv:2612.27078
- arxiv:2612.27067: arxiv:2612.27067, arxiv:2612.27067, arxiv:2612.27067
- arxiv:2612.26458: arxiv:2612.26458, arxiv:2612.26458
- arxiv:2612.26456: arxiv:2612.26456, arxiv:2612.26456, arxiv:2612.26456
- arxiv:2612.26419: arxiv:2612.26419, arxiv:2612.26419, arxiv:2612.26419
- arxiv:2612.26106: arxiv:2612.26106, arxiv:2612.26106
- arxiv:2612.26075: arxiv:2612.26075, arxiv:2612.26075, arxiv:2612.26075
- arxiv:2612.26037: arxiv:2612.26037, arxiv:2612.26037
- arxiv:2612.26010: arxiv:2612.26010, arxiv:2612.26010
- arxiv:2612.26865: arxiv:2612.26865, arxiv:2612.26865
- arxiv:2612.25816: arxiv:2612.25816, arxiv:2612.25816, arxiv:2612.25816
- arxiv:2612.25814: arxiv:2612.25814, arxiv:2612.25814
- arxiv:2612.26721: arxiv:2612.26721, arxiv:2612.26721
- arxiv:2612.26190: arxiv:2612.26190, arxiv:2612.26190
- doi:10.1145/3874851: openalex:W4389156957, openalex:W4389156957, openalex:W4389156957
- doi:10.48550/arxiv.2612.14388: openalex:W7250142513, openalex:W7250142513
- doi:10.48550/arxiv.2612.05129: openalex:W7242543212, openalex:W7242543212
- doi:10.1145/3872265: openalex:W4407713029, openalex:W4407713029
