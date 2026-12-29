# Latest Paper Scout Digest

Latest daily digest: [2026-12-29](2026-12-29.md).

# Paper Scout Digest - 2026-12-29

## Run Summary

- **Run ID:** 130
- **Candidates fetched:** 100
- **New unique papers:** 92
- **Relevant:** 5
- **Maybe relevant:** 0
- **Irrelevant:** 95
- **Source summary:** arxiv: 1, openalex: 96, semantic_scholar: 3

## Source Warnings

- arxiv failed for 'Engram language model': http error for https://export.arxiv.org/api/query?search_query=all%3AEngram+AND+all%3Alanguage+AND+all%3Amodel&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests
- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'Engram'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'frozen memory reader adaptation'; single-page record limit reached.
- semantic_scholar failed for 'tokenizer-agnostic Engram': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Highly Relevant

### [Are Engrams in Large Language Models the Same?](https://arxiv.org/abs/2612.42002v1)

- **Authors:** Xiaoce Wang, Weihan Meng, Junxiao Yang, Han Zhong, Minlie Huang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Studies model-integrated conditional memory; matched title/abstract rules: conditional-memory.
- **Tags:** engram, conditional-memory
- **Abstract summary:** Many recent large language models have adopted conditional memory modules similar to DeepSeek's Engram. But do they play the same role across models? Their effects on reasoning differ sharply. Surprisingly, shuffling Engram entries leaves reasoning accuracy nearly unchanged on average, with moderate drops in both Qw...

### [Bellman Language Models: Solving the Recurring Decisions of LLM Agents](https://arxiv.org/abs/2610.24871v1)

- **Authors:** Adarsh Vatsa, William Eiers
- **Date:** 2026-10-17
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** A general observation in agentic workflows, especially bounded ones, is that the decision space of the LLM, when we separate a decision from generation, starts approaching saturation: the agent meets the same states again and again, and after enough conversations it stops meeting new ones. LLMs generally don't treat these decisions as an optimization problem and instead re-derive them from their context/prompt on...
