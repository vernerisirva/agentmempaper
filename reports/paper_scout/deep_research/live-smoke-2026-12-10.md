# Paper Scout Live Smoke Report - 2026-12-10

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 225
- **Candidates fetched:** 154
- **Unique papers:** 152
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 54
- Sample title: Adaptive Traffic Signal Control at the Pingit Intersection: A Comparative Study of Deep Q-Network and Deep Deterministic Policy Gradient Methods
- Sample source ID: 2612.12362
- Sample URL: https://arxiv.org/abs/2612.12362v1
- Sample published date: 2026-12-08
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
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 27
- maybe: 14
- irrelevant: 111

## Top Relevant Or Maybe Papers

- **scAI Scientist: A Verification-Gated AI Scientist for Autonomous Rare Cell State Discovery in Single-Cell Biology** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.64898/2026.12.03.770868
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392v1
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392
- **ToolUniverse: an open platform for democratizing AI scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1038/s41592-026-03412-3
- **ScientistCrew: A Multi-Agent Crew of AI Scientists That Writes, Checks, and Polishes Your Paper** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39546v2
- **ScientistCrew: A Multi-Agent Crew of AI Scientists That Writes, Checks, and Polishes Your Paper** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39546
- **Scientific Research Automation and AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1007/979-8-8688-2909-3_12
- **SciGenesis: Building Executable Scientific Worlds for Embodied Intelligence** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.36784v1
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905v2
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905

## Source Failures

- semantic_scholar (HTTP/API error) for `autonomous research agent`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.03971: arxiv:2612.03971, arxiv:2612.03971
- doi:10.48550/arxiv.2612.04936: openalex:W7242543179, openalex:W7242543179
