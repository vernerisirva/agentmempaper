# Latest Paper Scout Digest

Latest daily digest: [2026-12-22](2026-12-22.md).

# Paper Scout Digest - 2026-12-22

## Run Summary

- **Run ID:** 122
- **Candidates fetched:** 89
- **New unique papers:** 83
- **Relevant:** 0
- **Maybe relevant:** 0
- **Irrelevant:** 89
- **Source summary:** arxiv: 4, openalex: 85, semantic_scholar: 0

## Source Warnings

- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'Engram'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar failed for 'frozen memory reader adaptation': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'tokenizer-agnostic Engram'; single-page record limit reached.

## Highly Relevant

### [ShallowDefend: Harnessing Shallow Safety Alignment for Multi-Turn Defender](https://arxiv.org/abs/2610.40627v1)

- **Authors:** Qiyao Ma, Xiaodong Liu, Weiwei Yang, Mingqian Feng, Chengquan Guo, Jialin Song, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Safety alignment has enabled large language models to reliably refuse harmful requests directly, yet the same request distributed across a multi-turn conversation still succeeds far too often. This brittleness has a mechanistic root: Alignment is shallow, with safety behavior concentrated in a model's first few outp...

### [Attention, Dynamic Wave and Hybrid Sequence Mixers in Language Models](https://arxiv.org/abs/2610.39854v1)

- **Authors:** Dmytro Babarytskyi, Oleksandr Babarytskyi
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) rely on Multi-Head Attention (MHA) for sequence modeling, but scaling to long contexts is constrained by the quadratic cost of attention, motivating sub-quadratic recurrent alternatives. This paper formalizes a Dynamic Wave recurrent layer, based on input-dependent exponential damping and cosine phase modulation, and evaluates three 10.94M-parameter configurations (Pure Transformer, Pu...

### [MemSteer: Turning User Histories into Supervision for Agent Memory Optimization](https://arxiv.org/abs/2610.39276v1)

- **Authors:** Jie Huang, Cuiling Lan, Qize Yu, Xiulian Peng, Yan Lu
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** An effective agent memory system should adapt to a user's history and task requirements. Human-annotated supervision can guide this adaptation by providing feedback for evaluating and improving memory designs. Yet suitable labels are rarely available for new user histories, and manually constructing QA pairs and supporting evidence is costly. We introduce MemSteer, which turns unlabeled user histories into questio...

### [FIRME: Registry-Anchored Memory Graphs for Evolving, Heterogeneous Investor Knowledge](https://arxiv.org/abs/2610.40482v1)

- **Authors:** Yunbai Zhang, Yunyi Gao, Han-Tai Shiao
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Financial AI workflows that reuse investor knowledge need persistent memory that integrates observations across sources and periods without losing identity or provenance. In a knowledge graph, recurring observations may use different surface forms, fragmenting relationship histories and preventing evidence from accumulating. We introduce Fusion and Identity Registry for Memory Evolution (FIRME), a registry-anchore...

### [Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets](https://arxiv.org/abs/2610.38422v1)

- **Authors:** Jiarun Shen, Xiao Li
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Repeating transformer layers can improve language model performance without adding parameters. However, the added computational depth increases both forward and backward computation costs during training. Training such models requires choosing a backward window that controls how many final layer repetitions retain gradients during backpropagation. Longer windows improve per-token learning efficiency but increase p...

### [Coding Agent Memory Post-training: Unlocking the Memory Potential of Pre-trained File Operations for Long-Horizon Tasks via Reinforcement Learning](https://arxiv.org/abs/2609.34422v3)

- **Authors:** Lirui Luo, Kelong Mao, Heming Xia, Rongqing Li, Xinwei Yang, Luyu Chen, et al.
- **Date:** 2026-09-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Language-model agents increasingly tackle long-horizon tasks whose interaction histories exceed the model's active context. Recent work has begun to use reinforcement learning to make memory control part of the policy, often relying on predefined memory tools within domain-specific training environments of relatively short horizons. This setup ties learned memory behavior to environment-specific interfaces that li...
