# Paper Scout Live Smoke Report - 2026-12-18

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 200
- **Candidates fetched:** 49
- **Unique papers:** 47
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 49
- Sample title: daVinci-Searcher: Eliciting Deep Research Capabilities Data Efficiently
- Sample source ID: 2612.29038
- Sample URL: https://arxiv.org/abs/2612.29038v1
- Sample published date: 2026-12-17
- Abstract: yes

### openalex

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://api.openalex.org/works?search=deep+research+agent&filter=from_publication_date%3A2026-12-04&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

### semantic_scholar

- Status: Success - zero results
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 0


## Decisions

- relevant: 11
- maybe: 2
- irrelevant: 34

## Top Relevant Or Maybe Papers

- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905v4
- **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.18709v1
- **How Humans Search the Scientific Landscape: Exploration, Impact, and Lessons for Autonomous AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.17801v1
- **Emergent Effective Physics Inside Frozen Neural World Models** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.25794v1
- **Codar-Bio-Bench: Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.25928v2
- **An AI scientist for verifiable wireless communications research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.23943v1
- **AI Scientists' Last Exam: Nature as the Last Verifier Towards Closed-Loop Discovery** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09490v2
- **daVinci-Searcher: Eliciting Deep Research Capabilities Data Efficiently** (relevant, 91/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.29038v1
- **Once Generated, Many Times Served: Characterizing and Exploiting Content Recycling in Deep Research Agent Inference** (relevant, 91/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.09298v1
- **El Agente Creativo: The Many Ways an Idea Begins** (relevant, 91/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.21016v1

## Source Failures

- openalex (HTTP/API error) for `deep research agent`: http error for https://api.openalex.org/works?search=deep+research+agent&filter=from_publication_date%3A2026-12-04&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

## Deduplication Examples

- arxiv:2612.23943: arxiv:2612.23943, arxiv:2612.23943, arxiv:2612.23943
