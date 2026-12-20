# Latest Paper Scout Digest

Latest daily digest: [2026-12-20](2026-12-20.md).

# Paper Scout Digest - 2026-12-20

## Run Summary

- **Run ID:** 119
- **Candidates fetched:** 90
- **New unique papers:** 85
- **Relevant:** 0
- **Maybe relevant:** 0
- **Irrelevant:** 90
- **Source summary:** arxiv: 2, openalex: 87, semantic_scholar: 1

## Source Warnings

- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'Engram'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'frozen memory reader adaptation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'tokenizer-agnostic Engram'; single-page record limit reached.

## Highly Relevant

### [Learning What to Ask and What to Believe: Distilling a Variational Bayesian Agent into Language Models](https://arxiv.org/abs/2611.01245v1)

- **Authors:** Baichuan Li, Yanling Chang, Alfredo Garcia
- **Date:** 2026-10-31
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Interactive tasks such as eliciting a user's preferences or diagnosing a hidden mechanism require an agent to track its uncertainty over a latent state, ask informative questions and act on the answers. Language models have no explicit mechanism for this, whereas Bayesian information seeking provides one through posterior inference and expected information gain (EIG), and we ask whether it can be distilled into an...

### [ACCT: Asymmetric Cross-LLM Context Transfer](https://arxiv.org/abs/2610.42116v1)

- **Authors:** Yuzhe Liu, Haolin Tian, Tonghan Wang
- **Date:** 2026-10-30
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** In real-world deployments, large language model (LLM) systems are increasingly evolving from single-model invocation toward heterogeneous deployments in which different models are dynamically invoked for inference. When the same context is reused across models, however, each newly selected target model typically has to process it again, repeatedly incurring substantial computational costs. Therefore, we propose AC...

### [Dynamical Memory Transformer: Selective Recurrent Memories with Constant Cost Attention](https://arxiv.org/abs/2610.41850v1)

- **Authors:** Yannis Bendi-Ouis, Xavier Hinaut
- **Date:** 2026-10-30
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Transformers retain an explicit history of the sequence, allowing attention to directly retrieve past representations. However, the size of the KV-Cache and the cost of a new token increase with the context length. State Space Models compress the past into a fixed-size recurrent state, at the cost of reduced addressability. We present the Dynamical Memory Transformer (DMT), a hybrid architecture that separates seq...

### [Structure-Aware Skill Retrieval and Arbitration for Optimization Modeling](https://arxiv.org/abs/2610.41909v1)

- **Authors:** Anran Liu, Benzhao Hou, Zongsheng Cao, Daichao Wang, Lang Chen, Shitong Chen
- **Date:** 2026-10-30
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) can turn natural-language optimization tasks into solver-checked answers, but current agents remain brittle under narrative rewrites and often store reusable experience at the instance level. We introduce \textsc{ArchOR}, an archetype-centric skill agent that builds on \textsc{OptSkills} by adding two retrieval-focused modules. \emph{Centroid-Aware Representation Learning} (CARL) refin...

### [From Lookups to Lessons: Turning Retrieved Knowledge into Parametric Memory](https://arxiv.org/abs/2611.00450v1)

- **Authors:** Changjiang Han, Bowei He, Ye Yuan, Weixu Zhang, Haolun Wu, Xue Liu, et al.
- **Date:** 2026-10-30
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Retrieval-augmented generation (RAG) helps large language models (LLMs) answer factual questions beyond their training data, but it adds storage and inference costs. Distilling previously retrieved information into parametric memories enables reuse without online retrieval. However, training the memory to mimic a retriever rewards accurate independent predictions, which do not necessarily improve the final output...

### [Neurons Are All You Need](https://arxiv.org/abs/2611.00186v1)

- **Authors:** Joseph B. Alzagatiti, Alain C. Glanzman, Perry A. Demsko, Pablo I. Salanova, David L. Glanzman
- **Date:** 2026-10-30
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: biological engram without a model-integrated mechanism.
- **Tags:** untagged
- **Abstract summary:** For decades, artificial neural networks have operated under the assumption that durable, learned capability resides exclusively in adaptive synaptic parameters, primarily due to the established neurobiology of synaptic connectivity. This design forces models to remain stateless during deployment, incurring well-known limitations such as catastrophic forgetting and expensive retraining. However, recent neurobiologi...
