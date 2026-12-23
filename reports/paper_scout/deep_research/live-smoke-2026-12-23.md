# Paper Scout Live Smoke Report - 2026-12-23

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 1
- **Sources failed:** 2
- **Raw records:** 225
- **Candidates fetched:** 138
- **Unique papers:** 136
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 38
- Sample title: FLEX: Online Polygon Exploration on Grids via Flow Matching
- Sample source ID: 2612.36295
- Sample URL: https://arxiv.org/abs/2612.36295v1
- Sample published date: 2026-12-22
- Abstract: yes
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3A%22AI+scientist%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error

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
- Queries attempted: 4
- Raw records: 75
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 21
- maybe: 10
- irrelevant: 105

## Top Relevant Or Maybe Papers

- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309v1
- **The Development of AI Scientist Systems and the (Im)possibility of Automating Social Science Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25120122
- **Statistical Guarantees for AI Scientists: Error Control for Hierarchical Claims Judged by Language Models** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25178122
- **Scientific Research Automation and AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1007/979-8-8688-2909-3_12
- **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.18709v1
- **Opportunities, Challenges, and Future Trends in AI-Driven Academic and Scientific Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25301902
- **MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.17632/k8nt522mch
- **Kosmos analysis reports and trajectories for the microProteomEx study (18 runs)** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25297527
- **Ichnia: From General to Medical Deep Research** (relevant, 93/100): Studies research-agent memory or iterative research state. https://arxiv.org/abs/2612.34550v1
- **How Humans Search the Scientific Landscape: Exploration, Impact, and Lessons for Autonomous AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.17801

## Source Failures

- arxiv (HTTP/API error) for `AI scientist`: http error for https://export.arxiv.org/api/query?search_query=all%3A%22AI+scientist%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- semantic_scholar (HTTP/API error) for `automated literature review`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- doi:10.1145/3862868.3871636: arxiv:2612.32030, openalex:W7253861838
- doi:10.48550/arxiv.2612.30312: openalex:W7253787391, openalex:W7253787391
