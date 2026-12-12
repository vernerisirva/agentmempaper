# Paper Scout Live Smoke Report - 2026-12-12

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 275
- **Candidates fetched:** 152
- **Unique papers:** 150
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 51
- Sample title: MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search
- Sample source ID: 2612.17347
- Sample URL: https://arxiv.org/abs/2612.17347v1
- Sample published date: 2026-12-10
- Abstract: yes

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: DR Tulu 2: Scaling Simulated Environments for Deep Research Agents
- Sample source ID: W7242345920
- Sample URL: https://arxiv.org/abs/2612.02821
- Sample published date: 2026-12-01
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 4
- Raw records: 75
- Converted candidates: 1
- Sample title: Copanion: Towards a Trustworthy Autonomous Research Agent
- Sample source ID: f6465b0de60722b5c1d6abfc78916e5aba86ccd3
- Sample URL: https://www.semanticscholar.org/paper/f6465b0de60722b5c1d6abfc78916e5aba86ccd3
- Sample published date: 2026-12-03
- Abstract: yes
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 23
- maybe: 14
- irrelevant: 113

## Top Relevant Or Maybe Papers

- **scAI Scientist: A Verification-Gated AI Scientist for Autonomous Rare Cell State Discovery in Single-Cell Biology** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.64898/2026.12.03.770868
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392v1
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392
- **ToolUniverse: an open platform for democratizing AI scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1038/s41592-026-03412-3
- **ScientistCrew: A Multi-Agent Crew of AI Scientists That Writes, Checks, and Polishes Your Paper** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39546v2
- **ScientistCrew: A Multi-Agent Crew of AI Scientists That Writes, Checks, and Polishes Your Paper** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39546
- **Scientific Research Automation and AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1007/979-8-8688-2909-3_12
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905v2
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. http://hdl.handle.net/10754/712988
- **PaperAnchor: Trust the Writing Agent, Recompute Its Numbers** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39561v2

## Source Failures

- semantic_scholar (HTTP/API error) for `automated literature review`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.04936: arxiv:2612.04936, semantic_scholar:f6465b0de60722b5c1d6abfc78916e5aba86ccd3
- doi:10.48550/arxiv.2612.04936: openalex:W7242543179, openalex:W7242543179
