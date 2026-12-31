# Latest Paper Scout Digest

Latest daily digest: [2026-12-31](2026-12-31.md).

# Paper Scout Digest - 2026-12-31

## Run Summary

- **Run ID:** 132
- **Candidates fetched:** 101
- **New unique papers:** 87
- **Relevant:** 10
- **Maybe relevant:** 0
- **Irrelevant:** 91
- **Source summary:** arxiv: 4, openalex: 95, semantic_scholar: 2

## Source Warnings

- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'Engram'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'frozen memory reader adaptation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'tokenizer-agnostic Engram'; single-page record limit reached.

## Highly Relevant

### [One View Does Not Fit All: Adaptive Memory Transformation Routing for LLM Agents](https://arxiv.org/abs/2612.10320v2)

- **Authors:** Zhenyu Lei, Jundong Li
- **Date:** 2026-12-07
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Long-term memory enables language agents to retain information beyond a bounded context window. Existing systems typically transform interaction histories through consolidation, augmentation, or relational structuring, applying a fixed transformation across queries. We show that these transformations offer complementary benefits: each improves some queries while degrading others, and no single transformation consi...

### [The COUNT: Counting N-grams Unlocks Scaling on Host Memory and Training-Free Adaptation](https://arxiv.org/abs/2610.20456v1)

- **Authors:** Ian Magnusson, Noah A. Smith, Pang Wei Koh
- **Date:** 2026-10-14
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** The scaling relationship of compute and performance for language models (LMs) has been extensively studied; more recently, models are being designed to scale memory use, as well. In particular, adding embeddings for n-grams scales memory separately from compute use, because each pass only processes individual embedd...

### [XferAgent: Cross-Agent Experience Transfer for Self-Improving LLM Agents](https://arxiv.org/abs/2610.19581v1)

- **Authors:** Weihao Li, Jun Bai, Shijie Chen, Qincheng Lu, Xinyu Wang, Ziyang Song
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Large language model (LLM) agents can reuse experience from prior task executions to improve performance on subsequent tasks. Although existing methods enable cross-agent experience sharing, differences in agents' execution histories and task requirements make shared experiences difficult to reuse effectively. We propose XferAgent, a framework for cross-agent experience transfer that organizes reusable experience...

### [Cortex: Consolidating Context into Parametric Memory](https://arxiv.org/abs/2610.20399v1)

- **Authors:** Jintian Zhang, Feng He, Xinnian Liang, Ziwen Xu, Haoming Xu, Haojing Huang, et al.
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Context can improve large language model performance, but these gains may be lost after context removal. Inspired by biological systems consolidation, we formulate Memory Consolidation (MC) as internalizing these gains while preserving non-target capabilities, connecting context-specified editing, skill learning, and behavioral steering under a common objective. We introduce a five-task-family testbed measuring co...

### [The COUNT: Counting N-grams Unlocks Scaling on Host Memory and Training-Free Adaptation](https://arxiv.org/abs/2610.20456v1)

- **Authors:** Ian Magnusson, Noah A. Smith, Pang Wei Koh
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** The scaling relationship of compute and performance for language models (LMs) has been extensively studied; more recently, models are being designed to scale memory use, as well. In particular, adding embeddings for n-grams scales memory separately from compute use, because each pass only processes individual embedding rows, which are much smaller than the storage used for the whole embedding table. However, exist...

### [MemCode: Discrete Semantic Representations for Long-Term Agent Memory](https://arxiv.org/abs/2610.19472v1)

- **Authors:** Xin Li, Liang Hu, Duoqian Miao, Ming Peng, Qi Zhang
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Long-term memory remains a fundamental bottleneck for large language model (LLM) agents across sessions. Existing systems typically adopt a write-then-retrieve paradigm, storing context-dependent dialogue fragments and retrieving them via nearest-neighbor search in a continuous embedding space. This design yields unstable access units and systematically misses logically related but lexically distant evidence. We p...

### [Selective Reasoning for Typed Decision Models: When to Start, Read, and Stop](https://arxiv.org/abs/2610.19644v1)

- **Authors:** Bin Zheng, Zheng Chen
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Typed decision models need an interface that can use additional reasoning while retaining candidate outputs. We train a shared candidate-answer reader on a frozen Qwen3.5-4B backbone to unify direct decisions with on-demand, interruptible reasoning. The reader returns distributions from empty and partial reasoning prefixes. A benefit gate starts reasoning, a natural-state trigger requests explicit reads, and an en...

### [Learning to Read Out: Unembedding Dynamics in Language Model Pretraining](https://arxiv.org/abs/2610.21025v2)

- **Authors:** Matteo He, William F. Shen, Alex Iacob, Andrej Jovanovic, Xinchi Qiu, Nicholas D. Lane
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** When does a language model acquire a capability? Developmental studies usually answer this by tracking when models start producing the correct token. But that prediction passes through the unembedding matrix, or readout, which is itself still being learned during pretraining. We show that a model's hidden states can encode task information before its own readout expresses it, so timelines read from outputs conflat...

### [Interpreting Language Model Parameters](https://arxiv.org/abs/2610.20748v1)

- **Authors:** Lucius Bushnaq, Dan Braun, Oliver Clive-Griffin, Bart Bussmann, Nathan Hu, Michael Ivanitskiy, et al.
- **Date:** 2026-10-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Mechanistic interpretability aims to uncover how neural networks use their parameters to implement their impressive neural algorithms. Although previous work has uncovered substantial structure in the intermediate representations that networks use, little progress has been made to understand how the parameters and nonlinearities of networks perform computations on those representations. In this work, we present a...

### [AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement](https://arxiv.org/abs/2610.18083v1)

- **Authors:** Wenhao Zhou, Jiajun Song, Haitao Wang, Zipeng Qiu, Yingqi Peng, Ruida Xu, et al.
- **Date:** 2026-10-13
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Scaling recursive self-improvement requires additional computation to produce useful research progress in reaching persistent objectives. Intuitively, more researcher agents can explore more hypotheses, but early evaluation scores might misrepresent their promise, shared findings could lose their applicability condi...

### [Memory Echo in Single-Agent Long-Term Memory: Lifecycle Evaluation and Provenance-Guided Mitigation](https://arxiv.org/abs/2610.17763v1)

- **Authors:** Yufeng Li, Sheng Yao, Peng Zeng, Dezhang Kong, Shi Lin, Changting Lin, et al.
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Long-term memory supports agents across sessions. Repeated retrieval and write-back can let one historical claim occupy multiple retrieval positions and influence current answers without independent evidence. Existing work examines retrieval, updating, and question answering, leaving same-source record accumulation and post-correction persistence underexplored. Motivated by research in social cognition and memory...

### [Backpropagating Verifier Rewards Through Continuous Flow Language Models](https://arxiv.org/abs/2610.19080v3)

- **Authors:** Xu Han, Jiajing Hu, Li-Ping Liu
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) has substantially improved the reasoning of autoregressive and discrete-diffusion language models. Language models that generate continuous token embeddings are emerging as a strong alternative, but RL post-training for them remains understudied. We propose CFRL, a post-training framework for continuous flow language models. Such a model denoises token embeddings over multiple steps and...

### [Plant Memory: Technical Language Processing and a Verified Maintenance Ontology for Agent-Accessible Failure Knowledge from SAP PM Work Orders](https://arxiv.org/abs/2610.19131v1)

- **Authors:** Akash Raj
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Maintenance work orders are the largest written record of how industrial equipment fails, yet in most plants they are close to unusable for analysis. Short texts are abbreviated and misspelt, asset identity is buried in free text, work-type labels contradict the work described, and the fields that matter most for reliability (symptom, root cause, action taken) are usually empty. As a result, diagnostic knowledge s...

### [Beyond Belief Nesting: Rethinking Higher-Order Theory of Mind in Large Language Models](https://arxiv.org/abs/2610.17777v1)

- **Authors:** Shanshan You, Zhengqi Wang, Hao Liu, Yuqin Liu, Ya He, Xin Hao, et al.
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Theory of mind (ToM), the ability to reason about others' mental states, underlies effective communication and coordination. Its higher-order form enables reasoning over nested perspectives in strategic interactions. However, existing evaluations often equate belief-nesting depth with reasoning order, allowing nominally higher-order questions to admit lower-order shortcuts. We formalize effective order through the...

### [Coupled Harness--Model Evolution for Scientific Equation Discovery](https://arxiv.org/abs/2610.17740v1)

- **Authors:** Pengze Li, Jiaquan Zhang, Encheng Su, Yunbo Long, Zihang Zeng, Xinping Liu, et al.
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) are increasingly used to discover scientific equations from experimental data. Such a discovery system has two parts that must work together: a library of executable computational tools and the model's tool-use policy. The tools supply the solving capability, from diagnosing structure in the data to fitting candidate equations; the policy plans and orchestrates their use. Yet existing...

### [Program Learning with Verifiable Rewards: Distilling Expert Traces into Programs](https://arxiv.org/abs/2610.19148v3)

- **Authors:** Vishvesh Bhat, Muhammad Ahmed Mohsin, Asad Aali
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Small language models struggle with tool-use tasks that require following multi-step procedures. Whether these failures reflect limited capability or missing procedural knowledge remains unclear. We introduce Program Learning with Verifiable Rewards (PLVR), which distils expert traces into reusable programs without updating model weights. Frontier models turn recurring operations in the traces into typed primitive...

### [MERIT: Multimodal Evidence Reasoning over Image Tables](https://arxiv.org/abs/2610.17937v1)

- **Authors:** Haoyang Jiang, Zhuotong Fan, Mingyang Yi, Ju Fan, Lanqing Hu, Xiao Zan
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Table reasoning with language models typically assumes access to clean textual tables. In practice, tables are often serialized into text, which can corrupt cell contents, distort structural relationships, and discard visual cues, leaving the model to reason over incomplete evidence. In contrast, table images retain this information, but using it requires both accurate perception and reasoning grounded in the rele...
