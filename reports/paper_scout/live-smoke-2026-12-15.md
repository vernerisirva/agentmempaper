# Paper Scout Live Smoke Report - 2026-12-15

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 200
- **Candidates fetched:** 104
- **Unique papers:** 100
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: FlashMEM: Bridging Agent Memory and Efficient LLM Inference
- Sample source ID: W7248880146
- Sample URL: https://arxiv.org/abs/2612.11982
- Sample published date: 2026-12-07
- Abstract: yes

### semantic_scholar

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 4
- Sample title: Mixed-Initiative Hierarchical Robot Control with Procedural Memory
- Sample source ID: 9e47ceab555f4fa95d4e8a9eebc81abe3f1a0588
- Sample URL: https://www.semanticscholar.org/paper/9e47ceab555f4fa95d4e8a9eebc81abe3f1a0588
- Sample published date: 2026-12-05
- Abstract: yes


## Decisions

- relevant: 11
- maybe: 31
- irrelevant: 58

## Top Relevant Or Maybe Papers

- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **Long- and Short-Term Memory in Large Language Models** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24971087
- **Development and Experimental Investigation of a Hybrid Memory System for a Small Language Model-Based AI Agent** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.25147256
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982
- **DC-Bench: Does Agent Memory Keep What Decisions Depend On?** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.01503
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117
- **MOV-Evol: Evolving Procedural Memory for Agents Through Maturation, Orchestration, and Valuation** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.01258
- **Beyond Recall Accuracy: Evaluating Integrity and Crash Continuity in Persistent Memory for Tool-Using Language Agents** (relevant, 91/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.83249/j3ar-ej62
- **VERGE Benchmark for Shared Multi-Agent Memory Governance** (relevant, 87/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://doi.org/10.5281/zenodo.25070951

## Source Failures

- arxiv (HTTP/API error) for `agent memory`: http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

## Deduplication Examples

- doi:10.48550/arxiv.2612.14993: openalex:W7250220463, openalex:W7250220463
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.48550/arxiv.2612.14388: openalex:W7250142513, openalex:W7250142513
- doi:10.1145/3872265: openalex:W4407713029, openalex:W4407713029
