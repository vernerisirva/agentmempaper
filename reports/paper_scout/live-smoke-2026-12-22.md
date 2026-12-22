# Paper Scout Live Smoke Report - 2026-12-22

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 525
- **Candidates fetched:** 514
- **Unique papers:** 488
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 414
- Sample title: From Failures to Evolution: Behavioral Rubrics for Self-Evolving Agent Harnesses
- Sample source ID: 2612.33053
- Sample URL: https://arxiv.org/abs/2612.33053v1
- Sample published date: 2026-12-20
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
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 17
- maybe: 62
- irrelevant: 409

## Top Relevant Or Maybe Papers

- **MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates** (relevant, 100/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.32931v1
- **Long- and Short-Term Memory in Large Language Models** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24971087
- **Development and Experimental Investigation of a Hybrid Memory System for a Small Language Model-Based AI Agent** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.25147256
- **AI Agent Memory: Finding Current Information and Filtering Out Invalid Records** (relevant, 100/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://doi.org/10.5281/zenodo.25459380
- **Hercyna: Decision-Scored Agent Memory Benchmark** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://doi.org/10.5281/zenodo.25277199
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117
- **T$^2$-Cache: Selective Procedural Memory Intervention for Search Agents** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.24730v1
- **T$^2$-Cache: Selective Procedural Memory Intervention for Search Agents** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.24730
- **PRISM-DS: Closing the Task-Profile-to-Skill Loop for Data-Science Agents** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.27692v1
- **A Controlled Evaluation of Memory Architectures for Embodied Long-Horizon Planning** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.21549v1

## Source Failures

- semantic_scholar (HTTP/API error) for `agent memory`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.33053: arxiv:2612.33053, arxiv:2612.33053, arxiv:2612.33053
- arxiv:2612.33038: arxiv:2612.33038, arxiv:2612.33038
- arxiv:2612.32931: arxiv:2612.32931, arxiv:2612.32931, arxiv:2612.32931
- arxiv:2612.32888: arxiv:2612.32888, arxiv:2612.32888, arxiv:2612.32888
- arxiv:2612.32722: arxiv:2612.32722, arxiv:2612.32722
- arxiv:2612.32428: arxiv:2612.32428, arxiv:2612.32428
- arxiv:2612.32345: arxiv:2612.32345, arxiv:2612.32345, arxiv:2612.32345, arxiv:2612.32345
- arxiv:2612.32088: arxiv:2612.32088, arxiv:2612.32088
- arxiv:2612.31967: arxiv:2612.31967, arxiv:2612.31967
- arxiv:2612.31743: arxiv:2612.31743, arxiv:2612.31743
- arxiv:2612.27692: arxiv:2612.27692, arxiv:2612.27692
- arxiv:2612.32448: arxiv:2612.32448, arxiv:2612.32448
- arxiv:2612.32299: arxiv:2612.32299, arxiv:2612.32299
- arxiv:2612.32340: arxiv:2612.32340, arxiv:2612.32340
- arxiv:2612.32245: arxiv:2612.32245, arxiv:2612.32245
- doi:10.48550/arxiv.2612.14993: openalex:W7250220463, openalex:W7250220463
- doi:10.5281/zenodo.25430165: openalex:W7252977220, openalex:W7252977220
- doi:10.5281/zenodo.24988711: openalex:W7248792631, openalex:W7248792631
- doi:10.1145/3796507: openalex:W7133976416, openalex:W7133976416
- doi:10.48550/arxiv.2612.14388: openalex:W7250142513, openalex:W7250142513
- doi:10.1145/3872265: openalex:W4407713029, openalex:W4407713029
