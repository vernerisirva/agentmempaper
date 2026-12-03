# Paper Scout Live Smoke Report - 2026-12-03

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 275
- **Candidates fetched:** 149
- **Unique papers:** 145
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 49
- Sample title: Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts
- Sample source ID: 2612.03504
- Sample URL: https://arxiv.org/abs/2612.03504v1
- Sample published date: 2026-12-02
- Abstract: yes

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
- Queries attempted: 4
- Raw records: 75
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 22
- maybe: 9
- irrelevant: 114

## Top Relevant Or Maybe Papers

- **DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents** (relevant, 98/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2611.34852v1
- **DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents** (relevant, 98/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://arxiv.org/abs/2611.34852
- **DRAgNEt: Deep Research Agent Network for Etymology** (relevant, 96/100): Studies source-grounded research workflows, citation verification, or evidence-backed research reports. https://doi.org/10.5281/zenodo.24540588
- **TwinLab-Bench: Evaluating AI Scientists in Agentic Twins of Real Labs** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.26248v1
- **TwinLab-Bench: Evaluating AI Scientists in Agentic Twins of Real Labs** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.26248
- **The Calibration Turn in AI-Assisted Research: A Conceptual and Methodological Framework for Evidence-Licensed Claims** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.66977/xsci.2611.005v
- **ScientistCrew: A Multi-Agent Crew of AI Scientists That Writes, Checks, and Polishes Your Paper** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39546v2
- **SciGenesis: Building Executable Scientific Worlds for Embodied Intelligence** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.36784v1
- **PaperAnchor: Trust the Writing Agent, Recompute Its Numbers** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2611.39561v2
- **From academia to industry: Does prior industry–academia collaboration contribute to AI scientists’ research performance after mobility?** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1016/j.technovation.2026.103791

## Source Failures

- semantic_scholar (HTTP/API error) for `automated literature review`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2611.39522: arxiv:2611.39522, arxiv:2611.39522
- arxiv:2611.36672: arxiv:2611.36672, arxiv:2611.36672
- arxiv:2611.26343: arxiv:2611.26343, arxiv:2611.26343
- doi:10.1111/aos.70277: openalex:W7239718191, openalex:W7239718191
