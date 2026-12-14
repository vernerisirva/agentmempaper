# Paper Scout Live Smoke Report - 2026-12-14

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 225
- **Candidates fetched:** 147
- **Unique papers:** 146
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 47
- Sample title: R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution
- Sample source ID: 2612.18709
- Sample URL: https://arxiv.org/abs/2612.18709v1
- Sample published date: 2026-12-11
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

- relevant: 24
- maybe: 12
- irrelevant: 110

## Top Relevant Or Maybe Papers

- **scAI Scientist: A Verification-Gated AI Scientist for Autonomous Rare Cell State Discovery in Single-Cell Biology** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.64898/2026.12.03.770868
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392v1
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392
- **ToolUniverse: an open platform for democratizing AI scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1038/s41592-026-03412-3
- **The Development of AI Scientist Systems and the (Im)possibility of Automating Social Science Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25120122
- **Scientific Research Automation and AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1007/979-8-8688-2909-3_12
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905v3
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. http://hdl.handle.net/10754/712988
- **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.18709v1
- **How Humans Search the Scientific Landscape: Exploration, Impact, and Lessons for Autonomous AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.17801v1

## Source Failures

- semantic_scholar (HTTP/API error) for `autonomous research agent`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- doi:10.48550/arxiv.2612.04936: openalex:W7242543179, openalex:W7242543179
