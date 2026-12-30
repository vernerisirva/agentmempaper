# Paper Scout Live Smoke Report - 2026-12-30

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 1
- **Sources failed:** 2
- **Raw records:** 150
- **Candidates fetched:** 115
- **Unique papers:** 114
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 2
- Raw records: 25
- Converted candidates: 15
- Sample title: REDKNOT-MLA: Cross-Prefix Deep-State Reuse for Multi-Agent Systems on DeepSeek-V4.1-Flash
- Sample source ID: 2612.46785
- Sample URL: https://arxiv.org/abs/2612.46785v1
- Sample published date: 2026-12-29
- Abstract: yes
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Aautonomous+AND+all%3Aresearch+AND+all%3Aagent&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests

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

- relevant: 27
- maybe: 4
- irrelevant: 83

## Top Relevant Or Maybe Papers

- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572
- **What Does AI Deep Research Do?** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.5281/zenodo.25525822
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309
- **Opportunities, Challenges, and Future Trends in AI-Driven Academic and Scientific Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25301902
- **Neuro‐symbolic Ideation Engines For Alzheimer's Therapeutics: Preventing Biological Hallucinations In Autonomous Discovery** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1002/alz71971_013758
- **MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.17632/k8nt522mch
- **Measuring progress in embodied AI for autonomous scientific experimentation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.35038
- **Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design in ICLR Submissions** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.37726
- **Ichnia: From General to Medical Deep Research** (relevant, 93/100): Studies research-agent memory or iterative research state. https://arxiv.org/abs/2612.34550v1
- **Ichnia: From General to Medical Deep Research** (relevant, 93/100): Studies research-agent memory or iterative research state. https://arxiv.org/abs/2612.34550

## Source Failures

- arxiv (HTTP/API error) for `autonomous research agent`: http error for https://export.arxiv.org/api/query?search_query=all%3Aautonomous+AND+all%3Aresearch+AND+all%3Aagent&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests
- semantic_scholar (HTTP/API error) for `autonomous research agent`: Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Deduplication Examples

- doi:10.1093/ehjdh/ztag188.023: openalex:W7252587084, openalex:W7252587084
