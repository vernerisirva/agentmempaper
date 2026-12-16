# Paper Scout Live Smoke Report - 2026-12-16

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 525
- **Candidates fetched:** 512
- **Unique papers:** 479
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 412
- Sample title: ReSight: Agentic Tracking for Referring Video Object Segmentation
- Sample source ID: 2612.25148
- Sample URL: https://arxiv.org/abs/2612.25148v1
- Sample published date: 2026-12-15
- Abstract: yes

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

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 19
- maybe: 68
- irrelevant: 392

## Top Relevant Or Maybe Papers

- **Mnemosyne: An Evidence-Driven Long-Term Cognitive Memory Architecture for Large Language Model Agents** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24768202
- **MemForage: Learning to Forage in Structured Memory via Reinforcement Learning** (relevant, 100/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.23512v1
- **Long- and Short-Term Memory in Large Language Models** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.24971087
- **Development and Experimental Investigation of a Hybrid Memory System for a Small Language Model-Based AI Agent** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://doi.org/10.5281/zenodo.25147256
- **DUNE: Keeping Derived Memories Consistent with Changing Facts** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.03740
- **BoRSI: Brain-Oriented Recursive Self-Improvement for Agents** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.24958v1
- **WorkMem: Evolving Workspace Memory for Long-Horizon Agents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.20547v1
- **VeriMA: Memory-Enhanced LLM Agents for Verilog Code Generation** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.23601v1
- **FlashMEM: Bridging Agent Memory and Efficient LLM Inference** (relevant, 99/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.11982
- **Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents** (relevant, 99/100): Evaluates memory mechanisms or benchmarks for LLM agents. https://arxiv.org/abs/2612.18117

## Source Failures

- semantic_scholar (HTTP/API error) for `agent memory`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.25148: arxiv:2612.25148, arxiv:2612.25148
- arxiv:2612.25122: arxiv:2612.25122, arxiv:2612.25122
- arxiv:2612.25069: arxiv:2612.25069, arxiv:2612.25069
- arxiv:2612.25039: arxiv:2612.25039, arxiv:2612.25039
- arxiv:2612.24958: arxiv:2612.24958, arxiv:2612.24958
- arxiv:2612.24873: arxiv:2612.24873, arxiv:2612.24873, arxiv:2612.24873, arxiv:2612.24873
- arxiv:2612.24831: arxiv:2612.24831, arxiv:2612.24831
- arxiv:2612.24730: arxiv:2612.24730, arxiv:2612.24730, arxiv:2612.24730
- arxiv:2612.24625: arxiv:2612.24625, arxiv:2612.24625
- arxiv:2612.23990: arxiv:2612.23990, arxiv:2612.23990
- arxiv:2612.23986: arxiv:2612.23986, arxiv:2612.23986, arxiv:2612.23986
- arxiv:2612.23244: arxiv:2612.23244, arxiv:2612.23244
- arxiv:2612.23219: arxiv:2612.23219, arxiv:2612.23219
- arxiv:2612.24800: arxiv:2612.24800, arxiv:2612.24800
- arxiv:2612.23861: arxiv:2612.23861, arxiv:2612.23861
- arxiv:2612.24820: arxiv:2612.24820, arxiv:2612.24820
- arxiv:2612.24235: arxiv:2612.24235, arxiv:2612.24235
- arxiv:2612.24105: arxiv:2612.24105, arxiv:2612.24105
- arxiv:2612.24061: arxiv:2612.24061, arxiv:2612.24061
- arxiv:2612.23954: arxiv:2612.23954, arxiv:2612.23954
- arxiv:2612.23921: arxiv:2612.23921, arxiv:2612.23921
- arxiv:2612.23799: arxiv:2612.23799, arxiv:2612.23799
- arxiv:2612.23791: arxiv:2612.23791, arxiv:2612.23791
- doi:10.48550/arxiv.2612.14993: openalex:W7250220463, openalex:W7250220463
- doi:10.5281/zenodo.24988711: openalex:W7248792631, openalex:W7248792631
- doi:10.1016/j.jbi.2026.105132: openalex:W7242343692, openalex:W7242343692
- doi:10.48550/arxiv.2612.14388: openalex:W7250142513, openalex:W7250142513
- doi:10.48550/arxiv.2612.05129: openalex:W7242543212, openalex:W7242543212
- doi:10.1145/3872265: openalex:W4407713029, openalex:W4407713029
