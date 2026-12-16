# Paper Scout Live Smoke Report - 2026-12-16

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 275
- **Candidates fetched:** 126
- **Unique papers:** 124
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 50
- Sample title: Connecting the Dots: Turning Video Collections into Illustrated Learning Reports
- Sample source ID: 2612.21700
- Sample URL: https://arxiv.org/abs/2612.21700v1
- Sample published date: 2026-12-14
- Abstract: yes

### openalex

- Status: Failed
- Queries attempted: 4
- Raw records: 75
- Converted candidates: 75
- Sample title: Once Generated, Many Times Served: Characterizing and Exploiting Content Recycling in Deep Research Agent Inference
- Sample source ID: W7248791526
- Sample URL: https://arxiv.org/abs/2612.09298
- Sample published date: 2026-12-06
- Abstract: yes
- Error: HTTP/API error: http error for https://api.openalex.org/works?search=automated+literature+review&filter=from_publication_date%3A2026-12-02&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

### semantic_scholar

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 1
- Sample title: Copanion: Towards a Trustworthy Autonomous Research Agent
- Sample source ID: f6465b0de60722b5c1d6abfc78916e5aba86ccd3
- Sample URL: https://www.semanticscholar.org/paper/f6465b0de60722b5c1d6abfc78916e5aba86ccd3
- Sample published date: 2026-12-03
- Abstract: yes


## Decisions

- relevant: 22
- maybe: 11
- irrelevant: 91

## Top Relevant Or Maybe Papers

- **scAI Scientist: A Verification-Gated AI Scientist for Autonomous Rare Cell State Discovery in Single-Cell Biology** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.64898/2026.12.03.770868
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392v1
- **VideoPkg: Bringing Code-as-Action to Small Video Agents** (relevant, 93/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2612.06392
- **ToolUniverse: an open platform for democratizing AI scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1038/s41592-026-03412-3
- **The Development of AI Scientist Systems and the (Im)possibility of Automating Social Science Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25120122
- **Statistical Guarantees for AI Scientists: Error Control for Hierarchical Claims Judged by Language Models** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25178122
- **Scientific Research Automation and AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1007/979-8-8688-2909-3_12
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905v3
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. http://hdl.handle.net/10754/712988
- **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.18709v1

## Source Failures

- openalex (HTTP/API error) for `automated literature review`: http error for https://api.openalex.org/works?search=automated+literature+review&filter=from_publication_date%3A2026-12-02&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

## Deduplication Examples

- doi:10.48550/arxiv.2612.04936: openalex:W7242543179, openalex:W7242543179
- doi:10.48550/arxiv.2612.09905: openalex:W7248864468, openalex:W7248864468
