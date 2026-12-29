# Paper Scout Live Smoke Report - 2026-12-29

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 250
- **Candidates fetched:** 140
- **Unique papers:** 138
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 40
- Sample title: Training Deep Networks as Teams of Reinforcement Learning Agents
- Sample source ID: 2612.41475
- Sample URL: https://arxiv.org/abs/2612.41475v1
- Sample published date: 2026-12-24
- Abstract: yes
- Error: Timeout/network error: timeout error for https://export.arxiv.org/api/query?search_query=all%3A%22AI+scientist%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: The read operation timed out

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

- Status: Success - zero results
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 0


## Decisions

- relevant: 34
- maybe: 8
- irrelevant: 96

## Top Relevant Or Maybe Papers

- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572v1
- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572
- **What Does AI Deep Research Do?** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.5281/zenodo.25525822
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309v1
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309
- **Opportunities, Challenges, and Future Trends in AI-Driven Academic and Scientific Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25301902
- **Neuro‐symbolic Ideation Engines For Alzheimer's Therapeutics: Preventing Biological Hallucinations In Autonomous Discovery** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.1002/alz71971_013758
- **MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.17632/k8nt522mch
- **Measuring progress in embodied AI for autonomous scientific experimentation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.35038
- **Kosmos analysis reports and trajectories for the microProteomEx study (18 runs)** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://doi.org/10.5281/zenodo.25297527

## Source Failures

- arxiv (Timeout/network error) for `AI scientist`: timeout error for https://export.arxiv.org/api/query?search_query=all%3A%22AI+scientist%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: The read operation timed out

## Deduplication Examples

- arxiv:2612.41475: arxiv:2612.41475, arxiv:2612.41475
- doi:10.1093/ehjdh/ztag188.023: openalex:W7252587084, openalex:W7252587084
