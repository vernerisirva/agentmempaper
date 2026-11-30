# Latest Paper Scout Digest

Latest daily digest: [2026-11-30](2026-11-30.md).

# Paper Scout Digest - 2026-11-30

## Run Summary

- **Run ID:** 83
- **Candidates fetched:** 83
- **New unique papers:** 76
- **Relevant:** 2
- **Maybe relevant:** 1
- **Irrelevant:** 80
- **Source summary:** arxiv: 7, openalex: 76, semantic_scholar: 0

## Source Warnings

- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar failed for 'Engram': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar failed for 'frozen memory reader adaptation': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar failed for 'tokenizer-agnostic Engram': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Highly Relevant

### [Scaling Engram Inference with Tiered CXL Memory and Cross-Block Execution](https://arxiv.org/abs/2611.37738v1)

- **Authors:** Haojia Zhang, Hanzhi Xun, Yang Ou, Jiaqing Xu, Fangxu Lv, Zicong Wang, et al.
- **Date:** 2026-11-27
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Studies model-integrated conditional memory; matched title/abstract rules: conditional-memory.
- **Tags:** engram, conditional-memory
- **Abstract summary:** Engram replaces part of knowledge retrieval in large language models with sparse lookup, reserving more Transformer blocks for compositional reasoning. However, scaling its embeddings poses two challenges: balancing memory capacity, cost, and access latency across Engram blocks, and hiding hidden-state-dependent Gat...

## Maybe Relevant

### [Post-Hoc Sparse Memory Retrofitting and Layered Behavioral Adaptation on a 750B-Class Quantized MoE LLM](https://doi.org/10.5281/zenodo.24640129)

- **Authors:** Jacob Kim
- **Date:** 2026-11-29
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Review candidate: adjacent learned-memory mechanism; direct Engram connection is unestablished. Matched: product-key-memory.
- **Tags:** product-key-memory
- **Abstract summary:** Updating a deployed frontier Mixture-of-Experts (MoE) LLM after pretraining requires modifying both declarative knowledge and behavioral policies without retraining frozen quantized weights. We present Modular Post-Hoc Continual Learning (MPCL), a single-GPU quantized training engine and three-arm architecture opera...
