# Latest Paper Scout Digest

Latest daily digest: [2026-12-01](2026-12-01.md).

# Paper Scout Digest - 2026-12-01

## Run Summary

- **Run ID:** 84
- **Candidates fetched:** 81
- **New unique papers:** 72
- **Relevant:** 2
- **Maybe relevant:** 3
- **Irrelevant:** 76
- **Source summary:** openalex: 78, semantic_scholar: 3

## Source Warnings

- arxiv failed for 'Engram language model': http error for https://export.arxiv.org/api/query?search_query=all%3AEngram+AND+all%3Alanguage+AND+all%3Amodel&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'conditional memory': http error for https://export.arxiv.org/api/query?search_query=all%3A%22conditional+memory%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'n-gram memory transformer': http error for https://export.arxiv.org/api/query?search_query=all%3An+AND+all%3Agram+AND+all%3Amemory+AND+all%3Atransformer&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'memory grafting': http error for https://export.arxiv.org/api/query?search_query=all%3A%22memory+grafting%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'Engram'; single-page record limit reached.
- semantic_scholar failed for 'conditional memory language model': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'frozen memory reader adaptation'; single-page record limit reached.
- semantic_scholar failed for 'tokenizer-agnostic Engram': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Highly Relevant

### [Scaling Engram Inference with Tiered CXL Memory and Cross-Block Execution](https://arxiv.org/abs/2611.37738)

- **Authors:** Haojia Zhang, Hanzhi Xun, Yang Ou, Jiaqing Xu, Fangxu Lv, Zicong Wang, et al.
- **Date:** 2026-11-27
- **Source:** openalex
- **Relevance:** relevant (92/100)
- **Reason:** Studies model-integrated conditional memory; matched title/abstract rules: conditional-memory.
- **Tags:** engram, conditional-memory
- **Abstract summary:** Engram replaces part of knowledge retrieval in large language models with sparse lookup, reserving more Transformer blocks for compositional reasoning. However, scaling its embeddings poses two challenges: balancing memory capacity, cost, and access latency across Engram blocks, and hiding hidden-state-dependent Gat...

## Maybe Relevant

### [Scaling Laws for LLM Memory Sparsity](https://arxiv.org/abs/2611.37471)

- **Authors:** Maciej Stefaniak, Romain Lepert, Mart van Baalen, Rob Hesselink, Paul N. Whatmough, Babak Ehteshami Bejnordi
- **Date:** 2026-11-27
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Review candidate: adjacent learned-memory mechanism; direct Engram connection is unestablished. Matched: product-key-memory.
- **Tags:** product-key-memory
- **Abstract summary:** Sparse memory architectures offer a route to expanding language-model capacity while accessing only a small fraction of parameters per token. Their finer access granularity promises greater sparsity than conventional mixture-of-experts (MoE), but how memory capacity should scale with active computation and training...
