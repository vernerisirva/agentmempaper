# Paper Scout Live Smoke Report - 2027-01-02

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 200
- **Candidates fetched:** 100
- **Unique papers:** 100
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 1
- Raw records: 0
- Converted candidates: 0
- Error: HTTP/API error: http error for https://export.arxiv.org/api/query?search_query=all%3Adeep+AND+all%3Aresearch+AND+all%3Aagent&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests

### openalex

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 100
- Sample title: GainRank: Marginal-Gain Reranking for Deep-Research Agents
- Sample source ID: W7255436591
- Sample URL: https://arxiv.org/abs/2612.49492
- Sample published date: 2026-12-30
- Abstract: yes

### semantic_scholar

- Status: Success - zero results
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 0


## Decisions

- relevant: 21
- maybe: 5
- irrelevant: 74

## Top Relevant Or Maybe Papers

- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572
- **Wpływ narzędzi typu AI Scientist na funkcje bibliotek akademickich** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.14746/b.2026.30.13
- **When Offline Evaluation Picks the Wrong In-Context Agent** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.45616
- **What Does AI Deep Research Do?** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.5281/zenodo.25525822
- **Verified, Reproduced - but What Did We Miss- How Research Atlases Could Set a New Standard for AI Scientists, AI Reviewers, and Science** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1145/3875656.3875667
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309
- **The UK Cancer Vaccine AI Scientist and Supercomputing Project: towards safer and more effective cancer treatments using sovereign AI infrastructure** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1016/s1470-2045(26)00487-0
- **OCMA: Ontology-Constrained Multi-Agent Research Workflows** (relevant, 93/100): Studies multi-step planning, multi-agent workflows, or hypothesis and experiment-design agents for research. https://doi.org/10.5281/zenodo.25506161
- **Neuro‐symbolic Ideation Engines For Alzheimer's Therapeutics: Preventing Biological Hallucinations In Autonomous Discovery** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1002/alz71971_013758
- **Measuring progress in embodied AI for autonomous scientific experimentation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.35038

## Source Failures

- arxiv (HTTP/API error) for `deep research agent`: http error for https://export.arxiv.org/api/query?search_query=all%3Adeep+AND+all%3Aresearch+AND+all%3Aagent&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests

## Deduplication Examples

- No duplicates found.
