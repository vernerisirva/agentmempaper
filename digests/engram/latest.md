# Latest Paper Scout Digest

Latest daily digest: [2026-12-26](2026-12-26.md).

# Paper Scout Digest - 2026-12-26

## Run Summary

- **Run ID:** 126
- **Candidates fetched:** 108
- **New unique papers:** 99
- **Relevant:** 10
- **Maybe relevant:** 1
- **Irrelevant:** 97
- **Source summary:** arxiv: 3, openalex: 100, semantic_scholar: 5

## Source Warnings

- openalex: incomplete discovery window for 'deepseek engram'; single-page record limit reached.
- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar failed for 'engram': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'frozen memory reader adaptation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'tokenizer-agnostic engram'; single-page record limit reached.

## Highly Relevant

### [VERGE-Mem: Counterfactual Policy Learning for Action-Conditioned Memory Intervention](https://arxiv.org/abs/2612.27839v2)

- **Authors:** Wenzhe Huang, Jiabao Dou, Canran Xiao
- **Date:** 2026-12-17
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Long-horizon LLM agents increasingly reuse experience from prior interactions to guide later decisions. Prior work has explored conditional guidance, selective reminders, and utility-aware memory selection. However, even relevant and verified memories may not warrant intervention; applying them unnecessarily can inc...

### [Writable Engram: Zero-Forgetting O(1) Conditional Memory and Zero-Shot Multi-Hop Reasoning in Frozen Transformers](https://doi.org/10.5281/zenodo.25570354)

- **Authors:** Shamil Shamiyev
- **Date:** 2026-12-23
- **Source:** openalex
- **Relevance:** relevant (92/100)
- **Reason:** Studies model-integrated conditional memory; matched title/abstract rules: conditional-memory, hashed-ngram-memory.
- **Tags:** engram, conditional-memory, hashed-ngram-memory
- **Abstract summary:** Updating factual knowledge in pretrained Large Language Models (LLMs) without degrading existing capabilities remains a central challenge in continual learning and model editing. We present Writable Engram, a non-invasive, plug-and-play conditional memory architecture that decouples factual storage from parametric r...

### [Amputating 41 GB Hashed N-Gram Tables: Replacing 20B Per-Layer Embeddings with a Lightweight Causal Convolution via End-to-End Logit-KL Distillation](https://doi.org/10.5281/zenodo.25297079)

- **Authors:** HsuChen Lo, Chen-Yang Cheng
- **Date:** 2026-12-16
- **Source:** openalex
- **Relevance:** relevant (92/100)
- **Reason:** Studies model-integrated conditional memory; matched title/abstract rules: conditional-memory, hashed-ngram-memory.
- **Tags:** engram, conditional-memory, hashed-ngram-memory
- **Abstract summary:** Hashed n-gram conditional memory tables—exemplified by the 20.48B-parameter (40.96 GB BF16) Per-Layer Embedding (PLE) table in Qwen4-35B-A3B—offload local lexical associations to O(1) lookups during pretraining, yet impose a disproportionate memory or storage-I/O tax at deployment (2.6x larger than a quantized 15.4...

### [In-gram: In-Context N-gram Memory for Hybrid Language Models with Fewer Attention Layers](https://arxiv.org/abs/2612.39155)

- **Authors:** Keston Aquino-Michaels
- **Date:** 2026-11-11
- **Source:** openalex
- **Relevance:** relevant (92/100)
- **Reason:** Studies model-integrated conditional memory; matched title/abstract rules: hashed-ngram-memory.
- **Tags:** hashed-ngram-memory
- **Abstract summary:** Recent open hybrid language models mix linear-attention and softmax-attention layers at ratios up to 7:1, and the softmax-attention cache grows with the context. One role of softmax attention is to recall earlier text verbatim. In software-agent trajectories, copying what followed the longest earlier match predicts...

### [Memory-Centric Continual Learning for AI Agents](https://arxiv.org/abs/2610.29357v1)

- **Authors:** Dongfang Li, Zhuoen Chen, Bonian Jia, Zixuan Liu, Zhengxuan Lu, Can Deng, et al.
- **Date:** 2026-10-21
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous agents powered by foundation models can reason, plan, and use tools, but their fixed weights and context limits hinder sustained learning from experience over long-term deployment. While external memory systems attempt to bridge this gap, they mostly act as passive retrieval caches, evaluated primarily by whether they can recall stored facts or past interactions. Whether memory can drive genuine continu...

### [Remembering Through Change: Provenance-Preserving Hypergraph Memory for Multimodal Agents](https://arxiv.org/abs/2610.29995v1)

- **Authors:** Jielong Tang, Ling-An Zeng, Xujie Yuan, Xiao Dong, Zhiqian Xia, Qingfeng Li, et al.
- **Date:** 2026-10-21
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Long-term memory for multimodal agents remains challenging, as it must preserve fine-grained visual evidence while tracking entity evolution across sessions. Existing abstraction-based memories compress images into text, often discarding visually discriminative details, whereas pixel-preserving memories retain raw observations but struggle to reliably associate diverse observations with persistent entity identitie...

### [Hidden Messages Between Diffusion Language Model Agents: Causal Evidence for Latent Communication](https://arxiv.org/abs/2610.28905v2)

- **Authors:** Alan-Barsag Gazzaev, Alexey Gavrilov, Sergey Muravyov, Ilya Makarov
- **Date:** 2026-10-20
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion language models form answers through a sequence of revisable continuous states, but multi-agent systems usually discard those states and make agents communicate only after decoding text. We ask whether one independent diffusion trajectory can pass a compact hidden message into another and, crucially, whether the receiver uses what that message means. In Hidden Messages, a sender compresses its denoising...

### [SpecEvo: Speculative Evolution with Large Language Models for Cost-Efficient Scientific Discovery](https://arxiv.org/abs/2610.28706v1)

- **Authors:** Ha Minh Hieu, Tongyao Zhu, Do Xuan Long, Min-Yen Kan
- **Date:** 2026-10-20
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** LLM-driven evolutionary search is a promising paradigm for scientific discovery, but existing methods remain costly and slow, often applying expensive reasoning uniformly while underusing evidence from failed, redundant, and saturated trials. We introduce Speculative Evolution (SpecEvo), a multi-LLM framework that coordinates lightweight and frontier models through continual consolidation of search evidence. Light...
