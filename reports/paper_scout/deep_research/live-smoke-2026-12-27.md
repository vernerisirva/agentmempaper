# Paper Scout Live Smoke Report - 2026-12-27

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 200
- **Candidates fetched:** 156
- **Unique papers:** 151
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 56
- Sample title: EvolvingResearch Benchmark: How Well Do Deep Research Agents Adapt to Evolving User Requirements?
- Sample source ID: 2612.41016
- Sample URL: https://arxiv.org/abs/2612.41016v1
- Sample published date: 2026-12-24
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
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.


## Decisions

- relevant: 43
- maybe: 10
- irrelevant: 98

## Top Relevant Or Maybe Papers

- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572v1
- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572
- **What Does AI Deep Research Do?** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.5281/zenodo.25525822
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309v1
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309
- **Statistical Guarantees for AI Scientists: Error Control for Hierarchical Claims Judged by Language Models** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25178122
- **Opportunities, Challenges, and Future Trends in AI-Driven Academic and Scientific Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25301902
- **MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.17632/k8nt522mch
- **Measuring progress in embodied AI for autonomous scientific experimentation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.35038v1
- **Measuring progress in embodied AI for autonomous scientific experimentation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.35038

## Source Failures

- semantic_scholar (HTTP/API error) for `deep research agent`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- arxiv:2612.39806: arxiv:2612.39806, arxiv:2612.39806
- arxiv:2612.38572: arxiv:2612.38572, arxiv:2612.38572
- arxiv:2612.36309: arxiv:2612.36309, arxiv:2612.36309
- arxiv:2612.23943: arxiv:2612.23943, arxiv:2612.23943
- doi:10.1093/ehjdh/ztag188.023: openalex:W7252587084, openalex:W7252587084
