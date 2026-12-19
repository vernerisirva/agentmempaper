# Paper Scout Live Smoke Report - 2026-12-19

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 225
- **Candidates fetched:** 149
- **Unique papers:** 146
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

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis
- Sample source ID: W7252876933
- Sample URL: https://doi.org/10.17632/k8nt522mch
- Sample published date: 2026-12-18
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 28
- maybe: 10
- irrelevant: 108

## Top Relevant Or Maybe Papers

- **scAI Scientist: A Verification-Gated AI Scientist for Autonomous Rare Cell State Discovery in Single-Cell Biology** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.64898/2026.12.03.770868
- **ToolUniverse: an open platform for democratizing AI scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1038/s41592-026-03412-3
- **The Development of AI Scientist Systems and the (Im)possibility of Automating Social Science Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25120122
- **Statistical Guarantees for AI Scientists: Error Control for Hierarchical Claims Judged by Language Models** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25178122
- **Scientific Research Automation and AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1007/979-8-8688-2909-3_12
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.09905v4
- **ResearchWorld: Evaluating and Improving AI Research Agents** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. http://hdl.handle.net/10754/712988
- **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.18709v1
- **Opportunities, Challenges, and Future Trends in AI-Driven Academic and Scientific Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25301902
- **MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.17632/k8nt522mch

## Source Failures

- semantic_scholar (HTTP/API error) for `autonomous research agent`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.23943: arxiv:2612.23943, arxiv:2612.23943, arxiv:2612.23943
- doi:10.48550/arxiv.2612.09905: openalex:W7248864468, openalex:W7248864468
