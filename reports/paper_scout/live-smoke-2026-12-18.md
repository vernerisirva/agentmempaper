# Paper Scout Live Smoke Report - 2026-12-18

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 1
- **Sources failed:** 2
- **Raw records:** 425
- **Candidates fetched:** 413
- **Unique papers:** 390
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 6
- Raw records: 425
- Converted candidates: 413
- Sample title: DuplexKV: Understanding and Learning KV Cache Eviction in Full-Duplex Speech Models
- Sample source ID: 2612.29415
- Sample URL: https://arxiv.org/abs/2612.29415v1
- Sample published date: 2026-12-17
- Abstract: yes

### openalex

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://api.openalex.org/works?search=agent+memory&filter=from_publication_date%3A2026-12-04&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

### semantic_scholar

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 9
- maybe: 38
- irrelevant: 343

## Top Relevant Or Maybe Papers

- **Quantifying Modality Contribution in Continuous User Memory** (relevant, 100/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.29118v1
- **MemDirector: Instance-Conditioned Policy Routing for Adaptive Long-Term Memory Management** (relevant, 100/100): Focuses on persistent or long-term memory for agent behavior. https://arxiv.org/abs/2612.29028v1
- **T$^2$-Cache: Selective Procedural Memory Intervention for Search Agents** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.24730v1
- **PRISM-DS: Closing the Task-Profile-to-Skill Loop for Data-Science Agents** (relevant, 91/100): Discusses Engram-style or parametric memory mechanisms for language models. https://arxiv.org/abs/2612.27692v1
- **GCFSim: Learning Goal-Conditioned Functional Similarity for Mobile GUI Navigation** (relevant, 91/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.28910v1
- **From Relevance to Decision Value: Low-Overhead Trajectory-Grounded Memory Valuation and Selection for LLM Agents** (relevant, 91/100): Studies memory storage, retrieval, update, or consolidation for LLM agents. https://arxiv.org/abs/2612.29081v1
- **A Controlled Evaluation of Memory Architectures for Embodied Long-Horizon Planning** (relevant, 91/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.21549v1
- **Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems** (relevant, 90/100): Studies governed shared memory or persistent memory protocols for LLM agents. https://arxiv.org/abs/2612.28144v1
- **KG-Based Memory of Intervention Scenarios and Decisions for Agents Assisting Industrial Maintenance** (relevant, 90/100): Studies memory systems or memory modules for LLM agents. https://arxiv.org/abs/2612.26456v1
- **Control What Enters, Unlearn What Persists: MUTE for Memory-Augmented LLM Agents** (maybe, 54/100): Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory. https://arxiv.org/abs/2612.25873v1

## Source Failures

- openalex (HTTP/API error) for `agent memory`: http error for https://api.openalex.org/works?search=agent+memory&filter=from_publication_date%3A2026-12-04&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests
- semantic_scholar (HTTP/API error) for `agent memory`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.29415: arxiv:2612.29415, arxiv:2612.29415
- arxiv:2612.29342: arxiv:2612.29342, arxiv:2612.29342
- arxiv:2612.29160: arxiv:2612.29160, arxiv:2612.29160
- arxiv:2612.29155: arxiv:2612.29155, arxiv:2612.29155
- arxiv:2612.29118: arxiv:2612.29118, arxiv:2612.29118
- arxiv:2612.29115: arxiv:2612.29115, arxiv:2612.29115
- arxiv:2612.29081: arxiv:2612.29081, arxiv:2612.29081
- arxiv:2612.29028: arxiv:2612.29028, arxiv:2612.29028
- arxiv:2612.28911: arxiv:2612.28911, arxiv:2612.28911
- arxiv:2612.28910: arxiv:2612.28910, arxiv:2612.28910
- arxiv:2612.28879: arxiv:2612.28879, arxiv:2612.28879
- arxiv:2612.28817: arxiv:2612.28817, arxiv:2612.28817
- arxiv:2612.28679: arxiv:2612.28679, arxiv:2612.28679
- arxiv:2612.28614: arxiv:2612.28614, arxiv:2612.28614
- arxiv:2612.28569: arxiv:2612.28569, arxiv:2612.28569
- arxiv:2612.28293: arxiv:2612.28293, arxiv:2612.28293
- arxiv:2612.27692: arxiv:2612.27692, arxiv:2612.27692
- arxiv:2612.26075: arxiv:2612.26075, arxiv:2612.26075
- arxiv:2612.25816: arxiv:2612.25816, arxiv:2612.25816
- arxiv:2612.29210: arxiv:2612.29210, arxiv:2612.29210
- arxiv:2612.28888: arxiv:2612.28888, arxiv:2612.28888
- arxiv:2612.28647: arxiv:2612.28647, arxiv:2612.28647
- arxiv:2612.28354: arxiv:2612.28354, arxiv:2612.28354
