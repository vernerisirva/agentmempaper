# Paper Scout Live Smoke Report - 2026-12-01

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 1
- **Sources failed:** 2
- **Raw records:** 150
- **Candidates fetched:** 100
- **Unique papers:** 99
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Adeep+AND+all%3Aresearch+AND+all%3Aagent&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents
- Sample source ID: W7240104886
- Sample URL: https://arxiv.org/abs/2611.34852
- Sample published date: 2026-11-25
- Abstract: yes

### semantic_scholar

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 11
- maybe: 5
- irrelevant: 83

## Top Relevant Or Maybe Papers

- **DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents** (relevant, 98/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2611.34852
- **DRAgNEt: Deep Research Agent Network for Etymology** (relevant, 96/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://doi.org/10.5281/zenodo.24540588
- **TwinLab-Bench: Evaluating AI Scientists in Agentic Twins of Real Labs** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.26248
- **The Calibration Turn in AI-Assisted Research: A Conceptual and Methodological Framework for Evidence-Licensed Claims** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.66977/xsci.2611.005v
- **Ground, Iterate, Trace: Decomposing AI Research Ideation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.24887
- **From academia to industry: Does prior industry–academia collaboration contribute to AI scientists’ research performance after mobility?** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1016/j.technovation.2026.103791
- **DeepQuest: From Knowledge Gaps to Scientific Discovery in Alzheimer's Disease** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.26343
- **An AI scientist for autonomous quantum microscopy of magnetic minerals** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.36672
- **A Record for Agent Societies: Knowledge Time and the Society of AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.24409656
- **REE: A Scientific Research Entrance Exam for AI Agents** (relevant, 91/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2611.34646

## Source Failures

- arxiv (HTTP/API error) for `deep research agent`: http error for https://export.arxiv.org/api/query?search_query=all%3Adeep+AND+all%3Aresearch+AND+all%3Aagent&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- semantic_scholar (HTTP/API error) for `AI scientist`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- doi:10.1111/aos.70277: openalex:W7239718191, openalex:W7239718191
