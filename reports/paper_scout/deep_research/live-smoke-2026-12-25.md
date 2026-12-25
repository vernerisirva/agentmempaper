# Paper Scout Live Smoke Report - 2026-12-25

- **CI mode:** True
- **Sources attempted:** 3
- **Sources succeeded:** 2
- **Sources failed:** 1
- **Raw records:** 250
- **Candidates fetched:** 108
- **Unique papers:** 104
- **State initialized:** True
- **Idempotency passed:** True

## Sources

### arxiv

- Status: Success
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 58
- Sample title: EvolvingResearch Benchmark: How Well Do Deep Research Agents Adapt to Evolving User Requirements?
- Sample source ID: 2612.41016
- Sample URL: https://arxiv.org/abs/2612.41016v1
- Sample published date: 2026-12-24
- Abstract: yes

### openalex

- Status: Failed
- Queries attempted: 3
- Raw records: 50
- Converted candidates: 50
- Sample title: MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis
- Sample source ID: W7252876933
- Sample URL: https://doi.org/10.17632/k8nt522mch
- Sample published date: 2026-12-18
- Abstract: yes
- Error: HTTP/API error: http error for https://api.openalex.org/works?search=AI+scientist&filter=from_publication_date%3A2026-12-11&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

### semantic_scholar

- Status: Success - zero results
- Queries attempted: 4
- Raw records: 100
- Converted candidates: 0


## Decisions

- relevant: 30
- maybe: 8
- irrelevant: 66

## Top Relevant Or Maybe Papers

- **QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science** (relevant, 96/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.38572v1
- **Use, but Verify: The Promise and Limits of AI in Psychological Research** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.36309v1
- **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.18709v1
- **MingTang-Researcher: A Deep Research Agent for Acupuncture Evidence Synthesis** (relevant, 93/100): Studies autonomous or deep research agents. https://doi.org/10.17632/k8nt522mch
- **Measuring progress in embodied AI for autonomous scientific experimentation** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.35038v1
- **Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design in ICLR Submissions** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.37726v1
- **Ichnia: From General to Medical Deep Research** (relevant, 93/100): Studies research-agent memory or iterative research state. https://arxiv.org/abs/2612.34550v1
- **Ichnia: From General to Medical Deep Research** (relevant, 93/100): Studies research-agent memory or iterative research state. https://arxiv.org/abs/2612.34550
- **How Humans Search the Scientific Landscape: Exploration, Impact, and Lessons for Autonomous AI Scientists** (relevant, 93/100): Studies AI-scientist or scientific-discovery agents. https://arxiv.org/abs/2612.17801v1
- **Guiding ML Research Agents through Effect Prediction and Observation** (relevant, 93/100): Studies autonomous or deep research agents. https://arxiv.org/abs/2612.30312

## Source Failures

- openalex (HTTP/API error) for `AI scientist`: http error for https://api.openalex.org/works?search=AI+scientist&filter=from_publication_date%3A2026-12-11&per-page=25: request failed after 3 attempts: HTTP Error 429: Too Many Requests

## Deduplication Examples

- arxiv:2612.39806: arxiv:2612.39806, arxiv:2612.39806
- arxiv:2612.38572: arxiv:2612.38572, arxiv:2612.38572
- arxiv:2612.36309: arxiv:2612.36309, arxiv:2612.36309
- arxiv:2612.23943: arxiv:2612.23943, arxiv:2612.23943
