# Latest Paper Scout Digest

Latest daily digest: [2026-12-07](2026-12-07.md).

# Paper Scout Digest - 2026-12-07

## Run Summary

- **Run ID:** 220
- **Candidates fetched:** 950
- **New unique papers:** 832
- **Relevant:** 71
- **Maybe relevant:** 152
- **Irrelevant:** 727
- **Source summary:** arxiv: 550, openalex: 400, semantic_scholar: 0

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
- arxiv: incomplete discovery window for 'cs.AI,cs.CL,cs.LG'; single-page record limit reached.
- openalex: incomplete discovery window for 'agent memory'; single-page record limit reached.
- openalex: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'memory distillation language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'parametric memory language model'; single-page record limit reached.
- semantic_scholar failed for 'agent memory': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar failed for 'procedural memory language model': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'memory distillation'; single-page record limit reached.
- semantic_scholar failed for 'parametric memory LLM': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Highly Relevant

### [Nomi-Mem: Hippocampus-Neocortex-Inspired Sparse-Dense Memory Self-Organization for LLM Agents](https://arxiv.org/abs/2612.06375v1)

- **Authors:** Ziyi Shi, Chenlu Wang, Junjie Yang, Xusen Guo, Yuyan Li, Yusong Huang, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** Agentic memory, agent-memory, benchmark, llm-agents, memory-policy, memory-systems
- **Abstract summary:** Memory is essential for LLM agents to retain and reuse information, but reliable associative access remains challenging over extended interactions. Relevant evidence may span temporally distant interactions, yet existing methods often decouple associative memory organization from fine-grained evidence retrieval and...

### [Beyond Recall Accuracy: Evaluating Integrity and Crash Continuity in Persistent Memory for Tool-Using Language Agents](https://doi.org/10.83249/j3ar-ej62)

- **Authors:** Javad Taghia
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, evaluation, agent-memory, memory-systems, llm-agents
- **Abstract summary:** No abstract available.

### [DoubtMem: Operation-Level Faithfulness Rewards for Hallucination-Resistant Memory Extraction](https://arxiv.org/abs/2612.06943v1)

- **Authors:** Zepeng Bao, Tao Ruan, Sheng Yan, Luowen Liu, Kun Huang, Qianlong Xie, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** llm-agents, long-term-memory, agent-memory, memory-systems
- **Abstract summary:** Large language model (LLM) agents that serve the same user across sessions rely on persistent memory, built through a pipeline in which extraction writes memory entries, update revises them, and question answering retrieves them to respond. This pipeline is vulnerable to memory hallucination at the extraction stage,...

### [SOP.md: A Domain-Agnostic Specification for Stateful Information Flows and Procedural Memory Graphs in AI Agents](https://doi.org/10.5281/zenodo.24857581)

- **Authors:** Yuanbo Hu
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** memory-types, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Highlights (v0.3.1) Atomic trails.log writes (sop_cli.py trail): Uses single-write O_APPEND with newline guard, target-slug normalization, and pipe sanitization to prevent blank lines and schema drift under concurrent multi-agent sessions. Precondition gates (req:<cond>) for ~ cooldowns: Supports --until YYYY-MM-DD...

### [Tracking-by-text: Supplementing Appearance-based Object Trackers with Textual Memory](https://arxiv.org/abs/2612.07918v1)

- **Authors:** Aarush Umap, Bharath Hariharan
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Tracking objects in egocentric video provides rich information for downstream tasks like studying human behavior and training autonomous agents, however, the setting proves difficult for current appearance-based trackers. Existing methods focus on maintaining rich, high-dimensional short term memory to track appeara...

### [Remanentia: Persistent AI Memory with SNN-Orchestrated Consolidation](https://doi.org/10.5281/zenodo.24852438)

- **Authors:** Miroslav Sotek
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** relevant (90/100)
- **Reason:** Studies governed shared memory or persistent memory protocols for LLM agents.
- **Tags:** agent-memory, memory-systems, llm-agents
- **Abstract summary:** Filesystem knowledge retrieval for persistent AI agent memory. BM25+embedding hybrid retrieval with SNN-orchestrated consolidation, entity graphs, and deep contextual recall.

### [Thoughtful Prediction for Data-Efficient Pretraining](https://arxiv.org/abs/2612.05253v1)

- **Authors:** Jack Hsieh, Neil Band, Tengyu Ma, Tatsunori Hashimoto
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (68/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** As the supply of compute has outpaced the growth of the human-written web, continued scaling of language model pretraining requires data-efficient algorithms that learn more from a corpus. The objective of compressing documents through next-token prediction has been highly successful, but makes each prediction with a fixed amount of computation. Prior works have considered applying reasoning reinforcement learning...

### [When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents](https://arxiv.org/abs/2612.02313v1)

- **Authors:** Amin Banayeeanzade, Mengxuan Hu, Qingchuan Yang, Faisal Hamman, Zhiqi Huang, Sai Praneeth Karimireddy, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (64/100)
- **Reason:** Semantic topic match: Self-improving AI, Foundational advances
- **Tags:** Foundational advances, Self-improving AI
- **Abstract summary:** Recent advances in AI increasingly rely on agents that iteratively refine their responses at test time using feedback from an environment. Yet it remains unclear what type of feedback most effectively enables an agent to make discoveries beyond its existing capabilities. We investigate this question using a controlled testbed of coding problems spanning different difficulty levels. We compare six forms of feedback...

### [A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier](https://arxiv.org/abs/2612.04985)

- **Authors:** Haotian Gao, Feng Zhang, Changya Li, Guanghua Yu, Yutong Tian, Xiaotong Zhang, et al.
- **Date:** 2026-12-03
- **Source:** openalex
- **Relevance:** relevant (63/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large language models (LLMs) exhibit increasingly complex reasoning and agentic capabilities, broadening their applicability to diverse real-world tasks. Their increasing model sizes and computational demands of inference make efficient deployment more challenging. Quantization enables efficient deployment by repres...

### [From Solving Ability to Solvability: A Two-Stage Verifiable Reward-based Policy Optimization Framework for Math Word Problem Generation](https://arxiv.org/abs/2612.03981v1)

- **Authors:** Zhuoxuan Jiang, Jing Chen, Tianyang Zhang, Wen Si, Shaohua Zhang
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (63/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Automatically generating reliable math word problems (MWPs) is both important and challenging. Although recent approaches based on large language models (LLMs) have shown promising progress, they still struggle to guarantee the solvability of generated problems. In this paper, we investigate how the intrinsic problem-solving capabilities of LLMs affect solvability in MWP generation and propose a novel Two-stage Ve...

### [Chance-Constrained Flow Optimization](https://arxiv.org/abs/2612.05770v1)

- **Authors:** Zifan Wang, Riccardo De Santi, Michael M. Zavlanos, Andreas Krause, Karl H. Johansson
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (62/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Adapting pre-trained diffusion and flow models to optimize downstream utilities is central to their real-world deployment. Existing steering methods typically optimize average rewards or impose constraints on average properties. However, downstream requirements often concern the probability of generating samples that meet particular criteria, which cannot be represented by average rewards or constraints. To addres...

### [One Forecast, One World: Adaptive Evidence Reasoning for Context-Aware Time Series Forecasting](https://arxiv.org/abs/2612.01737v1)

- **Authors:** Mingyue Cheng, Xiaoyu Tao, Ze Guo, Qi Liu, Bokai Pan, Shangtong Ye, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (62/100)
- **Reason:** Semantic topic match: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Time series forecasting (TSF) is fundamental to decision-making across a wide range of real-world systems. Recent large language model (LLM)-driven TSF methods increasingly augment historical signals with richer contextual information, implicitly assuming that more information improves forecasting performance. However, our empirical investigation challenges this assumption, revealing substantial instance-level pre...

### [Model Carving: Training Transformers That Optimize Their Own Topology](https://arxiv.org/abs/2611.27962)

- **Authors:** Kaden Zheng, Pratyusha Sharma
- **Date:** 2026-11-20
- **Source:** arxiv
- **Relevance:** relevant (61/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Machine learning has largely kept separate the choice of architecture and the process of training. A classic Transformer, for instance, trains a fixed set of attention and MLP sublayers at every layer, in the same order, and optimizes the weights within. This uniformity is a convention rather than a principled design choice, and it is likely suboptimal: the best architecture for a given task may be smaller, more e...

### [How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3](https://arxiv.org/abs/2612.02221v1)

- **Authors:** Edward James Young, Cam Tice, Nathalie Kirch, Kyle O'Brien, David Demitri Africa, Puria Radmard
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (60/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reinforcement learning places direct selection pressure on the outputs of language models which are seen by the reward function. This typically excludes the internals and Chain of Thought of the model-what we refer to as model cognition. Thus, selection on model cognition is only indirect, via its association with behaviours seen by the reward function. Understanding how this indirect selection operates is an impo...

### [$δ$-APO: Domain Adaptive Policy Optimization for Large Multimodal Learning](https://arxiv.org/abs/2612.02008v1)

- **Authors:** Thanh-Dat Truong, Huu-Thien Tran, Vinh-Tiep Nguyen, Ashley Dowling, Bhiksha Raj, Khoa Luu
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large Multimodal Models (LMMs) encounter distribution shifts when deployed in environments without target response annotations. Unsupervised domain adaptation addresses this setting, but adapting variable-length responses requires feedback that guides transfer while preserving multimodal correctness. To address this problem, we propose Domain-Adaptive Policy Optimization DAPO or ($δ$-APO), which derives sequence-l...

### [CurvDelta: Low-Curvature Delta Modeling For Surgical Learning and Unlearning](https://arxiv.org/abs/2611.24654)

- **Authors:** Zeguan Xiao, Zhuocheng Liang, Yun Chen, Yong Wang, Guanhua Chen, Pinyan Lu
- **Date:** 2026-11-18
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** A central challenge in adapting large language models (LLMs) is capability preservation: an adaptation can achieve its target while degrading general capabilities. We introduce CurvDelta, a scalable framework that incorporates the preservation constraint into the parameterization of the model update. By analyzing the local geometry of the preservation constraint around the pre-adaptation model, CurvDelta construct...

### [Does Inference-Time Reasoning Really Improve Video Understanding?](https://arxiv.org/abs/2612.04859v1)

- **Authors:** Zhuohao Yu, Yu Zhou, Zhecan Wang, Rui Sun, Kai-Wei Chang, Nanyun Peng
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Video understanding models achieve impressive accuracy on recent benchmarks, but do these benchmarks truly measure genuine grounded understanding? We systematically investigate this question by controlling frame sampling density across VideoMME, Video-MMMU, and LVBench, pairing thinking and no-thinking modes on identical sampled frames. Our analysis identifies shortcuts in 33.33%, 41.00%, and 12.46% of questions,...

### [Dynamic Subsidy Allocation with Budget-Feasible Stochastic Policies and Reliable Reinforcement Learning](https://arxiv.org/abs/2612.03654v1)

- **Authors:** Qianglin Wen, Xiangkun Wu, Ting Li, Niansheng Tang, Chengchun Shi, Yingying Zhang, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Online marketplaces increasingly rely on subsidy allocation as a key mechanism to regulate marketplace dynamics, stimulate participation, and improve service efficiency. In ride-hailing platforms, allocating a shared subsidy budget across heterogeneous cities and time periods requires sequential decisions, where current incentives affect both immediate marketplace outcomes and future resource availability. Such de...

### [Enhancing Reasoning Reliability in LLMs with Tandem Training: Chess as a Model System](https://arxiv.org/abs/2612.06546v1)

- **Authors:** Zhixiao Fu, Difan Jiao, Ashton Anderson
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) can improve downstream performance, yet prior work has reported inconsistencies between models' reasoning and their final answers. Such inconsistencies can mislead humans or weaker models that rely on explanations to learn from or verify a model's conclusions. We investigate whether post-training can improve reasoning reliability in chess while preserving task...

### [Evolutionary In-Context Learning for Classification with Large Language Models](https://arxiv.org/abs/2612.07400v1)

- **Authors:** María Peñasco, Fernando Jiménez
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Large language models (LLMs) offer an alternative approach to supervised classification through in-context learning, without requiring parameter fine-tuning. However, their predictive performance depends heavily on how the classification task is formulated and which labeled examples are provided as demonstrations. I...

### [Fine-Tuning GridSFM Efficiently: Low-Rank Adaptation of Neural Surrogates for AC Optimal Power Flow](https://arxiv.org/abs/2612.01088v1)

- **Authors:** Ninad Sonawane, Abhey Kalia, Shireen Kudukkil Manchingal
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Grid foundation models offer reusable representations for power-system optimization, but deploying them across diverse networks requires affordable adaptation. Full fine-tuning updates the entire model for each specialization, creating a barrier to maintaining models for many grids. We investigate low-rank adaptation (LoRA) as a parameter-efficient fine-tuning alternative, using GridSFM-Open as a case study. On a...

### [Human-Centered Evaluation of Large Language Models: Multi-Problem Reasoning, Writing Competence, and Visual Referential Communication](https://arxiv.org/abs/2612.01089v1)

- **Authors:** Zhengxiang Wang
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Evaluation is essential to understanding the capabilities and limitations of large language models (LLMs) and their multimodal variants. This dissertation advances human-centered evaluation through six studies of everyday yet foundational capabilities in human language use. Part I tests whether LLMs can solve multiple classification or reasoning problems in a single context and remain robust to task reformulations...

### [Instability of Meta-Learning Intrinsic Rewards for Policy Gradient Reinforcement Learning](https://arxiv.org/abs/2612.00694v1)

- **Authors:** Dilith Jayakody, Domenic Rosati, Janarthanan Rajendran
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Meta-learned intrinsic rewards are a powerful tool for shaping policy learning in reinforcement learning, particularly when extrinsic rewards are sparse, delayed, or unavailable. Learning Intrinsic Rewards for Policy Gradient (LIRPG) RL methods introduced this paradigm and serves as the foundation on which subsequent meta-learned intrinsic reward methods are built. While LIRPG and LIRPG-based methods have shown st...

### [L-TSF: A Time Series Forecasting Model Designed via Logical Reasoning](https://arxiv.org/abs/2612.01977v1)

- **Authors:** Jianqi Zhang, Xingyu Zhang, Zeen Song, Fanjiang Xu, Wenwen Qiang
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Deep learning has substantially advanced time series forecasting (TSF), yet the properties that support generalization beyond the observed training windows remain insufficiently characterized. We revisit TSF from a logic-inspired perspective and introduce a TSF Logic System that organizes forecasting hypotheses, data domains, empirical validity, and preferences over model adaptation. This formulation motivates thr...

### [Test-Time Scaling for Diffusion Language Models with Frequency-Aware Remasking](https://arxiv.org/abs/2611.10486)

- **Authors:** Bowen Zuo, Yue Yu, Dongruo Zhou, Yinglun Zhu
- **Date:** 2026-11-07
- **Source:** openalex
- **Relevance:** relevant (59/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Diffusion language models (DLMs) generate text through iterative denoising, where decisions about which tokens to commit or remask strongly affect output quality. Existing certainty-aware strategies rely on instantaneous confidence or entropy, but these local signals can be misleading on difficult reasoning problems. We formulate DLM test-time scaling as adaptive allocation of both inference compute and decoding s...

### [Depth-Wise Reasoning Trajectory Alignment for Extending Large Language Models to Speech](https://arxiv.org/abs/2612.01443v1)

- **Authors:** Weidong Chen, Jiankun Zhao, Yuanyuan Wang, Dongrui Han, Rongjie Huang, Helen Meng, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Leveraging large language models (LLMs) as backbones and extending them to speech is a common way to develop speech language models (SLMs), yet effectively transferring the capabilities of LLMs to SLMs remains challenging. To address this issue, we first define the layer-wise evolution of hidden representations as the depth-wise reasoning trajectory, which characterizes how models transform and understand inputs i...

### [DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength](https://arxiv.org/abs/2612.01075v1)

- **Authors:** Masato Ishii, Akio Hayakawa, Takashi Shibuya, Yuki Mitsufuji
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reward fine-tuning adapts a diffusion model to rewards combined with fixed weights and to a fixed degree of specialization. However, both are preferences that vary with the user and the prompt in practice. We present DIAL (Diffusion post-training for Inference-time Adjustable aLignment), an online method that learns a single model conditioned on two controls chosen at inference time. The reward importance weights...

### [Distilling Model-Inherent Reasoning Circuit for Large Language Models](https://arxiv.org/abs/2612.03091)

- **Authors:** Wenshui Luo, Jialiang Tang, Jie Yang, Chen Gong
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Knowledge Distillation (KD) is widely adopted to compress Large Language Models (LLMs) by aligning the output distributions of teacher model and student model. However, output matching alone does not explicitly characterize the internal computations reflecting the teacher's reasoning capability, and directly alignin...

### [EBM: Evolving Belief Memory for Continual Learning Agents](https://arxiv.org/abs/2612.06712v1)

- **Authors:** Jiawei Ren, Zefan Cai, Junjie Hu
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory, Continual learning, Foundational advances
- **Abstract summary:** Continual learning agents operating in environments with shared latent structure may need to carry forward reusable propositions whose evidential support remains incomplete at task boundaries. Most existing non-parametric approaches preserve raw interaction histories or compress experience into persistent solutions,...

### [From Large Language Models to Efficient System One Models via Adaptive Computation](https://arxiv.org/abs/2611.16321)

- **Authors:** Minh-Anh Nguyen
- **Date:** 2026-11-12
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Transferring LLMs into System One decision models typically replaces the language modeling head with a decision head while retaining the full backbone, making every decision pay for all layers. Yet it remains unclear how much depth such decisions require. We find that decision information is concentrated in intermediate layers, with early layers building essential features and the final six layers removable withou...

### [From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning](https://arxiv.org/abs/2612.03069v1)

- **Authors:** Rui Zou, Yutao Zhu, Mengqi Wei, Ji-Rong Wen
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning, Self-improving AI
- **Abstract summary:** Recent advances in self-correction (SC) and recursive self-improvement (RSI) offer new ways to improve large language models' reasoning. A natural approach is to accumulate correction experience as reusable skills to guide subsequent problem solving. To this end, we propose SC2SE (Self-Correction to Self-Evolution),...

### [GenViC: Learning to Generate, Verify, and Commit for Agentic Long Audio-Video Generation](https://arxiv.org/abs/2612.01798v2)

- **Authors:** Yijun Liu, Zeyue Xue, Yanwen Ma, Xiaoxiao Ma, Junhao Zhuang, Jiaqi Shi, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** Long, coherent multi-shot audio-video generation requires more than independently generating and concatenating short clips. Each realized shot may introduce identity, action, dialogue, or audio errors that enter persistent memory and propagate to subsequent shots. Existing agentic systems provide planning, retrieval...

### [Inheriting the Rationality of Profit Sharing in Policy Extraction: Preservation Conditions and Implications for Geometrically Decaying Credit Assignment](https://arxiv.org/abs/2612.03490v1)

- **Authors:** Kazuteru Miyazaki, Naoki Kodama, Taku Harada
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** This paper generalizes the scope of the Rationality Theorem of Profit Sharing (PS) by separating credit assignment from policy extraction. We define policy extraction methods that preserve the set of maximum-credit rules as the set of maximum-probability rules at every known sensory input, and show that, under the assumptions of the original theorem, such methods inherit Local Rationality and Global Rationality, i...

### [Rethinking Text-First Pretraining for Audio Language Models](https://arxiv.org/abs/2612.06721v1)

- **Authors:** Joosung Lee, Shukjae Choi, Cheonbok Park, Shinyoung Joo, Hwiyeol Jo, Soyoon Kim, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** How should a fixed pretraining budget be allocated when extending a language model from text to audio? Large Audio Language Models (LALMs) are often built by starting from a pretrained text-only language model and then adding audio tokens through continued pretraining. This text-first strategy reuses an already capable linguistic backbone, but it also commits part of the total training budget to a text-only object...

### [The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve](https://arxiv.org/abs/2612.04951v1)

- **Authors:** Tuyen, Tran, Raffay Hamid
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** LLM-driven program search has produced strong scientific and engineering results. Its outcome depends on three inputs, the model that proposes changes, the search method that selects parents, and the compute budget. Earlier works mostly vary one input at a time and use different computational cost units, tasks and scoring, so they cannot show how to divide a budget among them. We present, to our knowledge, the mos...

### [The Representation-Performance Gap: Evaluating Adaptive Internal Representations in Dynamic Multi-Agent Task Allocation](https://arxiv.org/abs/2612.07937v1)

- **Authors:** Julius Vetter
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (58/100)
- **Reason:** Semantic topic match: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** In large heterogeneous multi-agent systems, task allocation becomes a critical problem that involves agent--task fit and task interactions, but the orchestrator's internal representation may be different from the real allocation objective. We ask in which cases assignment-derived adaptation can improve allocation quality compared to a static energy-based formulation and study one specific mechanism which keeps a r...

### [From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making](https://arxiv.org/abs/2612.03548v1)

- **Authors:** Peng-zhe Mao, Yu-Wei Zhan, Qihe Pan, Xiao-Qian Liu, Zhen-Duo Chen, Xin Luo, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: Agentic AI, Foundational advances, LLM training and reasoning
- **Tags:** Agentic AI, Foundational advances, LLM training and reasoning
- **Abstract summary:** Long-horizon embodied tasks require effective action selection and reliable task-completion assessment. Existing methods based on multimodal large language models (MLLMs) make decisions from instructions and interaction histories, but typically lack explicit modeling of task-progress dynamics, limiting reliable completion assessment and termination. Environment-centric world models predict environmental changes, y...

### [Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning](https://arxiv.org/abs/2612.02997v1)

- **Authors:** Rui Zou
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** In multistep mathematical reasoning, each step builds on earlier ones. An early error can carry over to later steps and compound until the reasoning fails. An important question for reliable reasoning is how to use past corrections to recognize steps that are prone to error and decide when to prompt a model to check its work before it proceeds. We introduce E2SG (Experience to Streaming Guidance), a streaming guid...

### [Mathematical AI-Feedback Map: Making Expert Diagnostic Reasoning Visible in Engineering Mathematics Assessment](https://arxiv.org/abs/2612.05542v1)

- **Authors:** Lili Chen, Winn Wing-Yiu Chow, Andrew Chester, Sachitha Bandara, Stella Peng
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** This study introduces Mathematical AI-Feedback Maps, instructor-architected diagnostic flowcharts in which the points of logical divergence are predefined by the instructor and rendered for individual students through a human-in-the-loop (HITL) AI pipeline. We investigate whether supplementing traditional text feedback with these visual logic traces improves students' error localisation and reduces extraneous cogn...

### [ReKAP: Residual Koopman Adaptation of Pretrained World Models](https://arxiv.org/abs/2612.00711v1)

- **Authors:** Yinhong Qin, Sriram S. K. S. Narayanan, Umesh Vaidya, Luyang Zhao
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** A pretrained world model can become inaccurate when a robot changes policy, encounters new terrain, or carries an unknown load. Retraining the world model can be costly, raising two research questions: when is lightweight online correction sufficient to adapt a pretrained world model, and when does improved prediction translate into better robot performance? To explore these questions, we introduce a compact error...

### [Search From the Start: Search-Native Pretraining for Language Models](https://arxiv.org/abs/2611.26809)

- **Authors:** Kaustubh Ponkshe, Gyung Hyun Je, Stefan Taga, Colin Raffel, Martin Jaggi
- **Date:** 2026-11-19
- **Source:** openalex
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Modern language models (LMs) are increasingly deployed with access to search tools at inference. Yet pretraining remains predominantly focused on predicting static text, with search capabilities typically introduced during post-training. We propose Search-Native Pretraining as a practical route to teach search capability during pretraining from ordinary text corpora. Specifically, we augment pretraining corpus at...

### [Strong at Mathematics, Unreliable at Judgment: An Experimental Study of AI in Optimization Research](https://arxiv.org/abs/2612.05075v1)

- **Authors:** Xiaotian Jiang, Dawei Li, Jiaxiang Li, Chang He, Mingyi Hong
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Optimization researchers report very different experiences with large language models. The goal of this work is to complement these individual experiences with concrete evidence: we examine which research tasks in optimization theory current models can perform reliably, and where human judgment remains essential. We evaluate GPT-5.6, and partly the newer GPT-6.2, on four tasks drawn from published papers across ei...

### [UADT: Uplift-Aware Decision Transformer for Budget-Constrained Sequential Marketing Incentive Allocation](https://arxiv.org/abs/2612.05359v1)

- **Authors:** Zixing Shi, Yilei Zhao, Hua Wei, Shijiao Yu, Peng Li, Tianzhu Wei, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Budget-constrained marketing incentive allocation on financial platforms requires repeated decisions under limited resources while accurately distinguishing users' inherent value from intervention-induced incremental gains. Existing causal marketing methods typically treat each marketing opportunity independently and cannot capture the long-term effects of historical interactions. Sequence-based methods often rely...

### [When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks](https://arxiv.org/abs/2612.05231v1)

- **Authors:** Urs Spiegelhalter, Jörg K. H. Franke, Frank Hutter
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (57/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** When small language models (SLMs) are deployed for narrow tasks, adapting them with a small number of labeled samples can substantially improve performance. Three adaptation families compete in this regime: in-context learning (ICL), parameter-efficient fine-tuning, and automatic prompt optimization (APO), yet no prior study compares all three at matched conditions. We compare three ICL selection strategies, fine-...

### [CHAIR2: Learning Which of a Model's Answers to Trust from Designed Questions](https://arxiv.org/abs/2612.02088v2)

- **Authors:** Ao Sun
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Our earlier method, CHAIR, chooses among the candidate answers a benchmark provides: it reads each candidate's score at every layer of a frozen language model and fits a small classifier on a few labelled questions of that benchmark. CHAIR2 carries this idea to a small model that reasons on a new task, where the candidates are the model's own sampled solutions and no labels exist. Two things have to change. First,...

### [ESTA-Mem: Compiling Multi-Agent Trajectories into Auditable Memory for High-Resolution Visual Reasoning](https://arxiv.org/abs/2612.05939)

- **Authors:** Ziwei Yan, Yunkai Dang, Tianyu Ding, Qi Fan, Wenbin Li, Yang Gao
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Cognitive science shows that human visual memory binds observations to their sources for reliable decisions. In recent years, multimodal large language models (MLLMs) have approached human visual reasoning ability, but processing high-resolution images remains challenging. Existing agent methods enhance the visual p...

### [Learning Along the Way: Student-State Supervision for Interactive Gigapixel Pathology Image Reasoning](https://arxiv.org/abs/2612.05599v1)

- **Authors:** Yicong Wu, Mingyuan Li, Hans Moen, Shaoxiong Ji
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Interactive reasoning over gigapixel whole-slide images (WSIs) requires agents to seek visual evidence across vast regions and make decisions through multiple interactions. Training such agents is challenging, as coordinate-based navigation requires models to jointly handle spatial localization and diagnostic reasoning, with localization errors potentially affecting subsequent decisions. Meanwhile, teacher-traject...

### [Learning to Understand In-Group Language through Simulation](https://arxiv.org/abs/2612.05492v1)

- **Authors:** Ne Luo, Lea Frermann, Feng Liu, Christine de Kock
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Community-specific (or in-group) language remains challenging for large language models (LLMs) to understand, as annotated data is scarce and such expressions are underrepresented in both models' training data and the broader population of language. This narrows the utility of LLMs, particularly in the fragmented and dynamic world of online communication. In this work, we explore whether training on simulated lexi...

### [Neuro-Symbolic Verification and Refinement for LLM-Based Optimisation Modelling](https://arxiv.org/abs/2612.02965v1)

- **Authors:** Pivithuru Thejan Amarasinghe, Su Nguyen, Yuan Sun, Damminda Alahakoon
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Optimisation supports decision-making across diverse domains, yet translating real-world problems into mathematical models remains expertise-intensive. Large language models (LLMs) offer opportunities to automate this process, but verifying model correctness remains challenging. Manually verifying an entire mathematical model requires significant optimisation expertise, while automated verification often relies on...

### [Retail Merchandise Planning using Reinforcement Learning](https://arxiv.org/abs/2612.00913v1)

- **Authors:** Ankur Verma, Namrata Gupta, Siddharth Shahi, Ankit Raj, Vasu Bhanderi, Vishnu Bhanderi, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Retail planning often treats demand forecasting, inventory, and pricing in silos, even though decisions in one function affect outcomes in the others. We present an integrated planning framework that connects these functions in a single decision system. Each function keeps its own model but exposes a small set of sanctioned, probabilistic actions. Neural network demand models and Operations Research simulations fo...

### [Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models](https://arxiv.org/abs/2612.02941v1)

- **Authors:** Yangchenchen Jin, Yuning Han, Yudong Liu, Yunze Man, Lin Duan, Tamer Kahveci, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Test-time scaling (TTS) improves the performance of vision-language-action (VLA) models by sampling multiple candidate actions and selecting the best one at each action step. However, applying TTS at every step introduces substantial computational overhead from both candidate generation and selection, significantly increasing task completion time. We observe that the effectiveness of TTS varies substantially betwe...

### [SeDo: Learning to Reason Implicitly Improves Explicit Reasoning on Harder Problems](https://arxiv.org/abs/2612.01625v3)

- **Authors:** Yupei Du, Yuekun Yao, Michael Sullivan, Philipp Mondorf, Alexander Koller
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Large language models (LLMs) trained on chain of thoughts (CoT) of simpler problems often struggle with harder problems that require extrapolating familiar reasoning steps to longer horizons. We analyze how Transformers use an increasingly longer CoT and identify two challenges: to predict the next step, a model needs to retrieve relevant results from earlier positions and infer omitted results needed for the curr...

### [Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2612.06700v1)

- **Authors:** Quanlin Chen, Kun Xiang, Terry Jingchen Zhang, Bokai Zhou, Xiuwei Chen, Chunjin Ye, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) has achieved impressive benchmark gains in multimodal large language models (MLLMs), yet whether these improvements reflect genuine visual grounding remains unclear. We investigate this through Blind RL, which removes visual inputs during training but restores them at evaluation. Surprisingly, Blind RL mostly improves performance even on vision-necessary tasks,...

### [Tracing What LoRA Learns in Continual Biomedical Vision-Language Adaptation](https://arxiv.org/abs/2612.07248v1)

- **Authors:** Zhengshan Wang, Yingxu Wang, Yang Zhang, Xinxin Wang, Yuchao Hou
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (56/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Continual biomedical vision-language models must acquire new imaging tasks even after earlier patient images become unavailable. Task-specific prompts, adapters, and experts can isolate interference, but often enlarge the model state or inference path as tasks accumulate. Reusing one visual LoRA instead keeps the tr...

### [Can Representation Diagnostics Guide Further Training?](https://arxiv.org/abs/2612.05179v1)

- **Authors:** Ji Dai, Jiayi Li, Zihan Zhou, Quan Fang
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Improving a trained model involves choosing which components to update and whether to change the training objective. Probes can estimate task variables from learned representations, but whether such diagnostics can inform these choices remains unclear. We compare alternative training procedures from the same checkpoints under specified budgets. In physical prediction, models with similar initial prediction errors...

### [CARPO: Calibrated Affective Reasoning Policy Optimization for Multimodal Emotion Recognition](https://arxiv.org/abs/2612.06841v1)

- **Authors:** Haobo Liang, Changsheng Ma, Jiajie Jing, Baozhen An, Kai Li, Bin Hu, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reinforcement learning with Group Relative Policy Optimization (GRPO) has improved the reasoning capabilities of multimodal large language models, yet transferring it to emotion reasoning remains difficult. Discrete hard-label rewards cannot capture the continuous and subjective nature of human affect, while unconst...

### [CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory](https://arxiv.org/abs/2612.05197)

- **Authors:** Mingchen Gao, Tianyou Bai, Zixiang Zhang, Cheng-Lin Liu, Yan‐Ming Zhang
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Floorplan design involves repeated discussions between users and designers as they clarify requirements and revise layouts together. We refer to this process as interactive floorplan co-design. Each revision must satisfy the latest request, preserve compatible earlier requirements, and coordinate changes to room geo...

### [Decision-Aligned Reinforcement Learning for Time-Series Foundation Models](https://arxiv.org/abs/2612.03928v1)

- **Authors:** Yifan Bao, Jun Hao Liew, Yihao Ang, Anthony K. H. Tung, Xu Liu, Taha Aksu, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Operational systems use time-series foundation models (TSFMs) to plan staffing, compute, and energy, yet forecasts with similar accuracy can induce decisions with very different costs. We introduce DARL (Decision-Aligned Reinforcement Learning), which post-trains quantile-output TSFMs directly on the costs of the decisions their forecasts induce, querying the existing decision system as a black box. To turn quanti...

### [DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting](https://arxiv.org/abs/2612.05203v1)

- **Authors:** Haau-Sing Li, Ruizhe Jiang, Yongchi Zhao, Xiaosen Zheng, Man Ho Lam, Hongxin Li, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Code large language models (LLMs) are commonly pre-trained on corpora that include code-related natural language (NL) to strengthen text-code alignment. Code comments provide this alignment signal directly within source files, but large-scale code corpora are often sparsely or poorly commented. We propose Disciplined and Efficient Code Pre-Training Data Rewriting (DECoR), a pipeline for enriching comments in code...

### [EVAThink: Evidence Sufficiency-Guided Training for Adaptive Thinking in Video Understanding](https://arxiv.org/abs/2611.13907)

- **Authors:** Changti Wu, Ruizhe Fan, Bin Wang, Lei Zhang, Yuxiang Zhang
- **Date:** 2026-11-10
- **Source:** huggingface
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Under a fixed frame budget, video understanding with vision-language models (VLMs) depends on whether the sampled frames provide sufficient evidence for the question. Sufficient frame evidence supports direct answering, whereas less informative observations may benefit from reasoning that connects the available cues. We introduce EVAThink, which enhances video understanding through evidence sufficiency-guided trai...

### [Exploiting Learned Routing Patterns for Efficient Mixture-of-Experts Inference](https://arxiv.org/abs/2612.06435v1)

- **Authors:** Deepak Kumar, Divakar Kumar Yadav, Tian Zhao
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Mixture-of-Experts (MoE) models activate only a few experts per token, but their learned routers send far more tokens to some experts than to others. Under expert parallelism, GPUs that host popular experts become stragglers, and tokens routed to remote experts must cross the interconnect. Replicating hot experts addresses both problems at the cost of memory, yet when replication pays off is not well understood. W...

### [From residual long short-term memory networks to continuous-time dynamics with memory](https://arxiv.org/abs/2612.07321v1)

- **Authors:** Georg A. Gottwald
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory, Continual learning
- **Abstract summary:** We derive a continuous-time limit of a long short-term memory network (LSTM) with a residual connection in its hidden-state update. A logarithmic scaling of the forget- and input-gate biases, together with an explicit step size in the residual update, renders the residual LSTM a first-order convergent discretisation...

### [GeoProblem Factory: A Visual Interaction System for Solvable and Controllable Geometric Problem Generation by Leveraging Symbolic Deduction Engine](https://arxiv.org/abs/2612.04943v1)

- **Authors:** Zhuoxuan Jiang, Yanpeng Li, Tianyang Zhang, Jing Chen, Yong Li, Mo Guang, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** We propose a novel system, GeoProblem Factory, designed to effectively generate high-quality geometry problems for intelligent education. The system enables to efficiently produce batches of geometry problems for teachers and students, either to save time and manual effort or to support personalized learning. Generating geometry problems is particularly challenging, as it requires ensuring both solvability and con...

### [Help Is Not Always a Cost: Difficulty-Aware RL for Efficient Hybrid Intelligence](https://arxiv.org/abs/2612.01473v1)

- **Authors:** Hanning Zhang, Huizi Mao, Shizhe Diao, Jindong Jiang, Hao Zhang, Zhen Dong, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Recent advances in local computing hardware and small language models (SLMs) are making it increasingly practical to run capable language agents directly on personal devices. As these local models become strong enough to solve an increasing fraction of complex tasks, an appealing paradigm is to handle most computation locally while selectively delegating only the most difficult cases to a more capable cloud model....

### [Iris-Z: Scaling One Generative Model Past Specialist Geometry Models](https://arxiv.org/abs/2611.16010)

- **Authors:** Alejandro Cañada, Chema Garabito
- **Date:** 2026-11-11
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Language moved from many task-specific models to one unified model: a single generative model with a single generative training task that handles all of them within the same backbone, and keeps improving with data, parameters and compute. We believe the bitter lesson applies just as much to computer vision, 3D and spatial understanding, in the end to visual intelligence: the effort should go into general architect...

### [LCM-Promo: An LLM-Based Uplift Model for Promotion Allocation](https://arxiv.org/abs/2610.37570)

- **Authors:** Nesta Midavaine, Floris Fok, Paulo Mendes, Joao Silva, Önder Akaçık, Dimas Lima, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** We present LCM-Promo, an LLM-based uplift model for promotion allocation. LCM-Promo is a task-specific Large Commerce Model (LCM): a finetuned LLM trained on transactional commerce data to predict user intent and promotion response. It learns monotonic promotion-response curves from production logs by interpreting single-token outputs as conversion-threshold probabilities, while conditioning on session context suc...

### [Learning at and Beyond the Competence Boundary for On-Policy Post-Training](https://arxiv.org/abs/2612.06757v1)

- **Authors:** Yilei Zhao, Wentao Zhang, Xuan Wang, Lei Xiao, Wei Yang Bryan Lim
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** On-policy post-training adapts learning to a model's current behavior, while adaptive curriculum learning adjusts task selection to its evolving competence. Yet adapting responses and selecting from existing tasks still leaves a critical gap: persistent failures reveal capability deficits but do not by themselves cr...

### [Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion](https://arxiv.org/abs/2612.01271v1)

- **Authors:** Yejun Jung, Dongyun Kim, Jinsun Park
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Existing Mamba-based diffusion backbones primarily rely on sequential propagation, providing limited mechanisms for explicitly modeling spatial and multi-scale representations. We address this limitation by proposing Mixture-of-Hierarchical Experts (MoH), a Mamba-based diffusion backbone that introduces hierarchical Mamba scanning across multiple spatial resolutions. This hierarchy allows Mamba to capture compleme...

### [MOST: Model Merging via Orthogonal Space Transformation](https://arxiv.org/abs/2612.07596v1)

- **Authors:** Hongbo Chen, Zhekai Du, Zhifei Liao, Fengling Li, Jingjing Li
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** The proliferation of parameter-efficient fine-tuning (PEFT) methods has made it practical to maintain large collections of task-specific adapters built on a shared backbone. Model merging offers a training-free approach to combining these adapters into a unified model, but is frequently hindered by task interference...

### [Multi-Branch Transformer](https://arxiv.org/abs/2611.19800)

- **Authors:** Gaotang Li, Lingjie Chen, Chunyuan Deng, Zhiwei Xu, Hongzheng Chen, Christopher De Sa, et al.
- **Date:** 2026-11-15
- **Source:** huggingface
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Transformer language models are commonly scaled by making their blocks wider or stacking them deeper. In this work, we explore a complementary path: branching, the parallel composition of full Transformer blocks. We introduce the Multi-Branch Transformer (MBT), which processes the input through shared initial layers, executes independently parameterized branches of sequential blocks in parallel, and fuses their ou...

### [ORGWorld: Benchmarking AI Agents as Collaborative Coworkers in Realistic Company Environments](https://arxiv.org/abs/2612.04464v1)

- **Authors:** Yingpeng Ma, Yifei Leng, Yixin Huang, Yurun Chen, Chiyu Song, Shudong Liu, et al.
- **Date:** 2026-12-02
- **Source:** huggingface
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Can an agent carry out a full day of organizational work correctly without supervision? Such work requires an agent to infer obligations, reprioritize ongoing work as conditions change, and coordinate with colleagues under time constraints. Existing agent benchmarks provide limited evidence of whether agents can reliably fulfill organizational responsibilities under these combined demands. We introduce ORGWorld, a...

### [Semantic irreversibility: how language models learn the arrow of time from syntax to reasoning](https://arxiv.org/abs/2612.05007v1)

- **Authors:** Junang Li, Weishun Zhong
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Natural language has an arrow of time at every scale, from the ordering of words to the causal progression of ideas. How large language models (LLMs) acquire this directionality during training remains poorly understood. Here we introduce semantic irreversibility, a measure of how strongly a language model favors a text in its original order over one whose intact chunks are arranged in reverse. We find that semant...

### [Software Engineering After Human Comprehension? Review the Checks Instead of Code](https://arxiv.org/abs/2612.01434v1)

- **Authors:** Christoph Treude
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Coding agents can write code faster than developers can review it. Simply attempting to accelerate code review does not address two problems that Bainbridge identified more than 40 years ago: human operators struggle to detect infrequent failures and gradually lose the skills required to intervene when automation fails. To establish a more scalable approach to accepting agent-written code, we argue that acceptance...

### [Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts](https://arxiv.org/abs/2612.03136v1)

- **Authors:** So Kariyama, Masanori Koyama
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Mixture-of-Experts (MoE) was originally proposed to improve the overall performance of a model through a division of labor in which each expert handles the inputs for which it is best suited. Recent MoE-based large language models, however, have adopted this architecture primarily for its computational efficiency, training the experts jointly with sparse routers. Previous studies have provided evidence that routed...

### [Steerable by Design: Conditional Pretraining for Robust Control of Language Models](https://arxiv.org/abs/2611.32199)

- **Authors:** Henry Castillo, Yanchen Liu, Claudio Mayrink Verdun, Dylan Hadfield-Menell
- **Date:** 2026-11-24
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Our goal is to build language models that are steerable by design. Today's language models are pretrained with next-token prediction, which relegates alignment and control to the final 1% of training tokens or inference-time interventions. These models repurpose a single input channel for both instructions and data, leading to common failure modes where the model mistakenly treats data as instructions such as inte...

### [The Hidden Adapter: Transductive Standardisation in Time Series Domain Adaptation](https://arxiv.org/abs/2612.03549v1)

- **Authors:** Simhaa T T
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** A classifier trained on time series from one person, device or operating condition often performs worse on another. Domain adaptation addresses this problem, but its measured benefit depends on how the input data are prepared. This study examines a preprocessing convention in the released AdaTime benchmark and related implementations: each test file is standardised using its own mean and standard deviation. These...

### [The State of RL4SE: A Task-Oriented Review of Research on Reinforcement Learning for Software Engineering](https://arxiv.org/abs/2612.05832)

- **Authors:** Yujia Fan, Zhengdong Huang, Jieming Zheng, Xiangyu Yan, Sinan Wang, Jie Zhang, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Reinforcement Learning (RL) has emerged as a promising paradigm for addressing complex decision-making challenges in software engineering (SE). As RL is increasingly applied to SE tasks, existing RL4SE studies exhibit substantial diversity in problem formulations, algorithm usage, and MDP modeling. In response, this systematic literature review surveys and synthesizes 146 studies published between 2006 and June 20...

### [TraffiCL: Regime-Aware Continual Learning for Traffic Forecasting](https://arxiv.org/abs/2612.03686v1)

- **Authors:** Lilin Chen, Weiying Chen, Bogen Lin, Hao Xue
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Large-scale transportation systems continuously generate streams of spatiotemporal data whose distributions evolve over time. Learning from such evolving data requires forecasting models to adapt to emerging traffic patterns while preserving and reusing historical knowledge. This is particularly challenging because traffic dynamics exhibit both non-stationarity and recurrence, where similar global traffic regimes...

### [Transition-Regularized Unit Attention: Goal-Conditioned Selection for Multi-Step Reasoning over Text](https://arxiv.org/abs/2612.07618v1)

- **Authors:** Yao Wang, Katsumi Inoue, Weiqun Wang, Kun Gao
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Beyond surface-level comprehension, reliable multi-step reasoning over text is central to advanced language understanding: models must compose nonlocal evidence to derive conclusions. Yet models may exploit reasoning shortcuts, matching salient local patterns rather than selecting the entities, facts, rules, or prop...

### [When to End, Which to Invoke Next: Transition-Aware Tokenized Procedural Memory for LLMs](https://arxiv.org/abs/2612.01955v1)

- **Authors:** Ruochen Cui, Qianqian Xu, Shilong Bao, Boyu Han, Zhiyong Yang, Qingming Huang
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (55/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** One-Token Procedural Memory TokMem has recently emerged as a parameter-efficient paradigm for storing and reusing task-solving procedures in large language models (LLMs), where each procedure is encoded as a compact memory token. This paper investigates a more challenging scenario in which a LLM must reliably orches...

### [A Dual Lens on Human Interaction: Grounding Social Video Reasoning with Dense Gaze Dynamics](https://arxiv.org/abs/2612.01202v1)

- **Authors:** Junho Kim, Leena Mathur, Houze Yang, Jeff Gustafson, Fiona Ryan, Sangmin Lee, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Understanding social interactions requires connecting fine-grained perception of non-verbal cues with high-level social reasoning. Gaze is a particularly informative cue, grounding spoken references and indicating speaker and listener attention. However, existing gaze estimation models primarily focus on vision-based localization without supporting language-based social reasoning, while multimodal large language m...

### [A Knowledge-Base-Grounded Framework for Task-Agnostic Semantic Communication via In-Context LLM Decoding](https://arxiv.org/abs/2612.04878v1)

- **Authors:** Shumin Yao, Aini Li, Jiaqiong Zhou, Hao Chen, Yaping Sun, Nan Ma, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Existing semantic communication systems are powerful but limited by their task-specific design, requiring costly retraining for new applications and lacking the ability to interpret high-level instructions. The advent of large language models (LLMs) offers a path toward task-agnostic communication, yet these models cannot natively comprehend non-textual source messages or physical channel conditions. Existing appr...

### [An Empirical Comparison of Pretraining Objectives for EEG Foundation Models](https://arxiv.org/abs/2612.04233v1)

- **Authors:** Jiansheng Niu, Maurice Abou Jaoude, Aravind Ravi, Taha Morshedzadeh, Nicolas Florez Torres, David Marcel Baum, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Pretraining objectives are a central design choice for EEG foundation models, yet their effects are difficult to isolate because existing models also differ in data, architecture, and evaluation. We compare masked autoencoding (MAE), autoregressive prediction (AR), and subject-level contrastive learning (SLCL) using a shared tokenizer and backbone pretrained on 50,894 hours of consumer EEG, and evaluate them on ei...

### [Beyond Text Anchors: Learning Discriminative Visual Details for Domain-Generalized Class-Incremental Learning](https://arxiv.org/abs/2612.06778v1)

- **Authors:** Ruihua Ding, Yulin He, Wei Chen, Xiaoguang Mao
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Class-incremental learning (CIL) aims to learn new classes while retaining previously acquired knowledge. Vision?language models (VLMs) provide rich multimodal priors for generalizable CIL, but continual adaptation may make catas?trophic forgetting more consequential. Existing evaluations mainly measure class- and t...

### [CoIntent: A Mixture of Intent-Skill Experts for Vision-Language Robotic Manipulation](https://arxiv.org/abs/2612.00805v1)

- **Authors:** Min-Jae Kim, ChangJu Lee, Seongmin Kim, Jinuk Jeong, Jaeyoung Han, Won-Suk Kim
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Many real-world manipulation tasks require a robot to satisfy several control objectives at once, and their relative importance changes as the task progresses. Hierarchical policies that execute one stage-wise skill at a time fix this balance inside each skill, so every new combination of objectives requires new demonstrations. We present CoIntent, which defines Intent Skills that each address a single control obj...

### [Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models](https://arxiv.org/abs/2612.02167v1)

- **Authors:** Zhimin Lin, Morunliu Yang, Chen Zhong, Juntao Li, Min Zhang
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Process reward models (PRMs) provide fine-grained supervision for multi-step reasoning, but most existing approaches collapse different sources of reasoning failure into a single step-level reward. We identify this issue as plan-step conflation: an incorrect trajectory may arise either from an unreliable plan or from incorrect execution of an otherwise reasonable plan. To address this, we propose Duet-PRM, a gener...

### [Fast and Interpretable Sequence Classification through Lazy Rule Learning](https://arxiv.org/abs/2612.05078v1)

- **Authors:** Pengju Li, Xinying Liu, Mudi Jiang, Lianyu Hu, Zengyou He
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Sequence classification is a crucial pattern recognition issue with many applications in various domains. However, existing methods primarily focus on improving the predictive accuracy, with only a few attempts to enhance interpretability. These approaches are often hindered by high computational cost in classifier construction, difficulty in providing precise explanations for each individual sequence, etc. To add...

### [Few-shot Task Learning via Compositional Concept Inference](https://arxiv.org/abs/2612.06459v1)

- **Authors:** Hanming Ye, Yiding Song, Yilun Du
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Humans can learn new tasks from just a few demonstrations. Prior methods like behavior cloning struggle to replicate this ability because they imitate demonstrations without learning the underlying concepts, such as goals, positional relations, and constraints. To address this challenge, we propose COIN, an approach that solves novel tasks by inferring familiar concepts from contextual demonstrations then composin...

### [Foundation Modeling for Payment Intelligence](https://arxiv.org/abs/2612.06555v1)

- **Authors:** Yuehan Qin, Yingtong Dou, Chenxiao Yu, Jiate Li, Wei Yang, Zixiang Xu, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Decision-making in payment increasingly relies on heterogeneous transaction data, including text, graphs, tables, and temporal sequences. Building intelligent systems that can understand, reason over, and forecast within transaction-centric environments has become a central challenge in payment AI. Recently, Payment Transaction Foundation Models (PTFMs), driven by large-scale pretraining and diverse model architec...

### [FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation](https://arxiv.org/abs/2612.05478v1)

- **Authors:** Jialin Ying, Guohua Wu, Yihuan Liao
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** In multi-agent systems such as warehouse mobile robots, drone swarms, and autonomous vehicle fleets, agents must avoid collisions and reach their goals cooperatively using only local sensing. However, existing safe reinforcement learning methods either rely on heuristic reward shaping, expected cost constraints, or learned barrier functions whose safety is difficult to verify rigorously, or apply post-hoc projecti...

### [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/abs/2612.02061v1)

- **Authors:** Michael J. Ryan, William Held, Suhas Kotha, Yejin Choi, Diyi Yang, Percy Liang
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Modern large language models (LLMs) are pretrained largely on data curated from the internet. Because of the web's vast scale, pretraining relies on inexpensive curation: heuristic rules and classifiers to extract text from HTML and filter documents. We introduce Generative Curation with LLMs (GC-LLM), which replaces both stages with an LLM and a natural language specification of useful training data. The LLM foll...

### [Hybridizing Large Language Models and Ontologies for the Automated Generation of XR Learning Scenarios](https://arxiv.org/abs/2612.01304v1)

- **Authors:** Gabrielle Caneval, Alex Gabriel
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** The growing adoption of eXtended Reality (XR) in the field of training has sparked interest in automating the creation of pedagogically grounded, semantically structured learning scenarios in order to overcome the technical limitations of users who do not have programming skills. As existing authoring tools often fall short of meeting the needs of educators, however the emergence of generative Artificial Intellige...

### [Interpretability Needs Four Levels: Recognition, Behavior, Decision, and Prediction](https://arxiv.org/abs/2612.06379v1)

- **Authors:** Guang Yang, Fengchen Liu
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** We propose four compositional levels of intelligence as a framework for interpreting machine learning models: Recognition, Behavior, Decision, and Prediction. Recognizing an object identifies what it is, and knowing its behavior specifies what it does and what an agent can do with it. A decision selects a path through those possibilities toward a goal. Next-token prediction and passive probabilistic extrapolation...

### [KuaFu-Credit: Reward-Penalty Decoupling and Turn-Level Differencing for Credit Assignment in Long-Horizon RL with Lifelong User Memory](https://arxiv.org/abs/2612.01942v1)

- **Authors:** Lin Zhu, Jiahao Hui, Junxiu Chen, Xining Ran, Qiujia Ji, Yishen Hu, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Advertising, recommendation, and commercial agents require reusable user understanding, yet implicit user behavior is noisy and fragmented. Lifelong user memory distills this behavior into traceable facts and incrementally aggregates them into structured memory objects. This is a long-horizon, multi-turn decision-ma...

### [LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models](https://arxiv.org/abs/2612.02985v1)

- **Authors:** Haiyu Wang, Sai Qian Zhang, Steven Li
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Speculative decoding speeds up vision-language models (VLMs) without changing their outputs, but block drafters such as DFlash scale poorly with context: each keeps its own key-value (KV) cache of the prompt, which costs GPU memory and prefill, and its acceptance falls as documents grow. Hybrid VLMs already hold a memory of the context: the fixed-size states of their Gated DeltaNet (GDN) layers and the KV caches o...

### [Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits](https://arxiv.org/abs/2612.07676v1)

- **Authors:** Yuxiang Lu, Dongjie Wang, Yanjie Fu, Yanyong Huang, Dong Han, Wei Fan
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** Does sustained reasoning improvement require greater complexity in training design, training compute, and inference compute? We study Qwen2.5-Math-1.5B on a fixed, predominantly K12 mathematics corpus. Scaffolded supervised self-training (ScafRSI) improves over 22 generations but slows as entropy contracts sharply....

### [MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/abs/2612.07395v1)

- **Authors:** Xunhao Lai, Vito Zhang, Yufeng Yang, Weiqi Xu, Xiaoyu He, Xiaolong Li, et al.
- **Date:** 2026-12-04
- **Source:** huggingface
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Sparse attention bounds the number of tokens each query attends to, yet reducing theoretical FLOPs does not automatically translate into end-to-end speedups. On modern GPUs, realized efficiency is governed by matrix-units arithmetic intensity, special-function hardware throughput, and the orchestration of computatio...

### [One Model Does Not Fit All Attacks: Sparse Expert Specialization for IEEE 802.11 Intrusion Detection](https://arxiv.org/abs/2612.07101v1)

- **Authors:** Salem Titouni, Massinissa Belazzoug, Boualem Hammache, Idris Messaoudene, Yassine Himeur, Shadi Atallah, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Wireless Intrusion Detection Systems (WIDS) for IEEE 802.11 enterprise networks face two coupled challenges: severe class imbalance across attack families, and structural heterogeneity of the class-conditional feature distributions, in which volumetric, protocol-exploitation and application-layer attacks occupy dist...

### [Refresh or Reweight? Two Kinds of Training-Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/abs/2612.02058v1)

- **Authors:** Runguo Li, Dezhen Lu, Lingxiang Gao
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reinforcement learning for large language models draws its rollouts from an inference engine that runs older weights at lower precision than the trainer, so every update is off-policy. Existing corrections each repair one failure and expose another: truncated importance sampling slows learning under quantized rollouts, score centering over-sharpens the policy late in training, and trust regions on the lag need a s...

### [Reinforcement Learning of Active Weights for Portfolio Optimization](https://arxiv.org/abs/2612.04137v1)

- **Authors:** Joshua Rosaler, Keiko Kimura, Hanyi Chen, Guanchao Feng, Dan Mbanga
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** While most work on reinforcement learning for portfolio optimization assumes an action space of next-timestep portfolio weights, this study explores a novel approach in which the action space consists of recommended active weights with respect to a given benchmark. By asking the RL agent to learn only tilts with respect to a given set of benchmark weights rather than full portfolio weights, this approach reduces t...

### [S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments](https://arxiv.org/abs/2611.00911)

- **Authors:** Dengzhe Hou, Kazunori D Yamada
- **Date:** 2026-11-14
- **Source:** huggingface
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Decision-making in humans and AI involves multiple cognitive abilities. System One decision models produce fast, structured choices. Their cognitive strengths and limitations, however, remain poorly understood. We introduce S1CogBench, a benchmark of 24 established cognitive tasks and 27 evaluation modes, evaluating seven open models and the API model Jev. It combines human-response prediction, autonomous executio...

### [ScaleVLA: Scaling Vision-Language-Action Models to 552 Billion Parameters](https://arxiv.org/abs/2611.21607)

- **Authors:** Ruixi Yu, Dairu Liu, Xuchuan Chen, Zekun Qi, Zekai Li, Zhuo Cao, et al.
- **Date:** 2026-11-16
- **Source:** huggingface
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Frontier Vision-Language Models (VLMs) such as GPT-6 Astra have demonstrated remarkable capabilities in robot control, suggesting that broad pretraining provides knowledge valuable for physical action. Yet most Vision-Language-Action (VLA) policies still rely on much smaller VLM backbones, leaving this potential largely untapped. We ask whether frontier-scale representations can provide a stronger foundation for r...

### [Sequential Stopping Rules for LLM Reasoning](https://arxiv.org/abs/2612.04034v1)

- **Authors:** Terence D. Agbeyegbe, Toneukarin G. Agbeyegbe
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Long-context reasoning in large language models (LLMs) is sequential evidence accumulation: each added sample, token, or step contributes information, and when computation is costly, deciding when to stop is a statistical problem. Existing heuristics (fixed budgets, confidence thresholds, entropy-based early exit) lack formal guarantees. We develop a framework grounded in classical sequential analysis, testing whe...

### [The Change You Want To Talk About: Spatial and narrative Change Detection in Earth Observation with a single VLM architecture](https://arxiv.org/abs/2612.03848v1)

- **Authors:** Yanis Benidir, Elliot Vincent, Clément Mallet, Nicolas Gonthier
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Bi-temporal change detection (CD) of Earth Observation images is fragmented into disconnected spatial and textual prediction tasks. While recent vision language models (VLM) explore open-vocabulary and query-driven challenges, their semantic flexibility is often constrained by decoupled, post-hoc matching pipelines. Besides, they often struggle to capture fine-grained temporal dynamics and remain restricted to iso...

### [Towards Updated Standards for Dictionary Examples for English Learners: An Evaluation Framework for ChatGPT-Generated Illustrative Sentences](https://arxiv.org/abs/2612.06930v1)

- **Authors:** Jing Lyu, Xiqin Liu, and Reka R. Jablonkai
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Developments in GenAI systems like ChatGPT have opened up new possibilities for supporting language education, including the automated generation of illustrative example sentences for learners. One promising application is the generation of dictionary-style examples, but it remains unclear to what extent ChatGPT-gen...

### [Unifying Reasoning and Planning through Energy Minimization](https://arxiv.org/abs/2612.07853v1)

- **Authors:** Adrian Rodriguez, Angelica Kim, Yunhui Guo, Yilun Du
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Neural networks often struggle to solve reasoning and planning problems more complex than those encountered during training. Energy-based models offer a natural approach to this challenge by learning objectives that can be optimized with additional computation. However, existing methods rely on specialized training...

### [When Teachers Follow Student Errors: Restoring Action-Level Self-Distillation](https://arxiv.org/abs/2612.07712v1)

- **Authors:** Lei Ye, Hao Chen, Yichen Zhang, Yonggang Qi
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (54/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** On-policy self-distillation uses privileged training-time information to guide agents on their own trajectories, yet the teacher must evaluate each action through reasoning already generated by the student. We identify reasoning-induced action lock-in: erroneous reasoning biases both the student's action selection a...

### [Beyond Synthetic Priors: Context-Aware Learning Curve Extrapolation for Data Collection](https://arxiv.org/abs/2612.07730v1)

- **Authors:** Cheng Yan, Steven Adriaensen, Johannes Hog, Herilalaina Rakotoarison, Tom Viering
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Learning curves describe how a machine learning algorithm's performance changes with more training data. In applications where data collection or annotation is costly, learning curves can be extrapolated to estimate future data requirements and reduce labeling waste. However, extrapolation remains challenging when c...

### [BioAVNav: Emulating Biological Multisensory Integration in a Hierarchical Framework for Audio-Visual Navigation](https://arxiv.org/abs/2612.01439v1)

- **Authors:** Hanyu Liu, Guoxuan Chi, Yuchong Gao, Danyang Li, Zheng Yang
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Audio--visual navigation in multi-source environments requires an embodied agent to determine whether auditory and visual observations refer to the target, reject salient distractors, and retrieve useful history during long-horizon search. Existing methods often fuse modality-specific observations and memory feature...

### [Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504v1)

- **Authors:** Xuanwei Hu, Ziyin Qiu, Hanjun Wang, Rui Wang, Yiran Zhao, Jing Kong, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Solving complex tasks with multiple agents requires orchestration that explicitly specifies how agents interact and can be revised in response to execution feedback. Predefined workflows organize agent collaboration through explicit but fixed coordination rules, while runtime delegation allows adaptation but makes the overall control flow harder to inspect and validate in advance. Therefore, we introduce COS (Code...

### [Cognitive Chunking in Digital Brains? Function-Specific Expert Sets in Mixture of Experts Language Models (Preliminary Report)](https://arxiv.org/abs/2612.00738v1)

- **Authors:** Jei Blanchard
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Mixture of Experts (MoE) language models route tokens to a subset of experts, but it is not yet clear whether routing follows the meaning of the text or what the model does with it. To investigate this, we identified and tested four common functions a model can perform when working on a problem - reading, reasoning, writing, and tool use - across two domains, mathematics (math) and programming (code). We ran Qwen3...

### [Lattice: From Tabular Foundation Models to General-Purpose Predictive Systems](https://arxiv.org/abs/2612.02229v1)

- **Authors:** Si-Yang Liu, Hao-Run Cai, Yi-Chen Zhu, Wei-Xiang Mao, Guo Yu, Zhen Xu, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large-scale pretraining has enabled foundation models to acquire transferable generative capabilities. Complementing content generation, prediction aims to infer unknown outcomes from observed data and constitutes a fundamental capability of intelligent systems. We present Lattice, a family of tabular foundation models designed as the predictive core of general-purpose predictive systems. Through large-scale synth...

### [Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots](https://arxiv.org/abs/2612.05701v2)

- **Authors:** Shiyu Huang, Junjie He, Lianrui Fan, Qize Yu, Zetian Song, Wenxuan Song, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** We introduce Levels of Embodied Intelligence (LoEI), a six-level framework that describes how deployed embodied systems acquire and retain capabilities. The levels range from programmed control to improvement of the learning process itself, with task breadth reported alongside learning autonomy. Operating experience...

### [Meta-IMSC: Implicit Masking-enhanced Fast-adaptation OFDM Semantic Communication System with Meta-learning](https://arxiv.org/abs/2612.05952v1)

- **Authors:** Mingtong Zhang, Haixia Zhang, Dongfeng Yuan
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Semantic communication emerges as a key enabling technology for the 6G vision, with orthogonal frequency-division multiplexing (OFDM) as a representative setting for its practical deployment. However, existing OFDM semantic communication schemes rely on explicit semantic importance estimation and ordering signaling, which incurs additional computation and signaling overhead. Meanwhile, channel adaptation in these...

### [RACE: Rule-evolving Agentic Context Engineering](https://arxiv.org/abs/2612.03366v1)

- **Authors:** Zihao Chen, Xiangyue Zhao, Peilin Zhao
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Large language model agents can solve increasingly complex tool-using tasks, yet adapting them to specialized domains remains difficult when model weights are fixed and task-specific supervision is limited. Recent context optimization methods improve agents by updating external prompts or playbooks based on past executions. However, existing methods often either rewrite monolithic playbooks, which risks eroding do...

### [Reason Slowly, Drive Fast: Distilling Explicit Reasoning into Latent Tokens for End-to-End Driving](https://arxiv.org/abs/2612.07060v1)

- **Authors:** Yifeng Xiong, Chenxi Lin, Feng Qiao, Wei Liu, Yikai Wang, Xiaohui Xie, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Reasoning can improve end-to-end driving in rare and ambiguous scenarios, but placing explicit reasoning on the inference path introduces sequential computation that is undesirable for latency-sensitive deployment. We present RIDE (Reasoning Internalization through Distillation for Efficient Driving), a framework th...

### [RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization](https://arxiv.org/abs/2612.01483v1)

- **Authors:** Yixiang Zhou, An Zhao, Xuanyi Liu, Zejian Li, Yuxiang Xu, Qi Zhu, et al.
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Distribution Matching Distillation (DMD) can distill a multi-step diffusion model into a deterministic few-step generator, but introducing black-box rewards into DMD poses a key challenge: black-box rewards provide only scalar evaluations of final samples and do not directly specify the target distribution or marginal velocity field required by DMD. We propose RISE-DMD (Reward-Improved Self-Evolving Distribution M...

### [See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning](https://arxiv.org/abs/2612.05569v1)

- **Authors:** Run Liu, Jiaxin Guo, Zhongwang Lun, Haosen Dong, Xuyi Yang, Chenxu Zhang, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Reinforcement learning (RL) enables GUI agents to learn to complete multi-step tasks using binary task-completion rewards. However, in long-horizon GUI tasks, outcome-based GRPO can reinforce incorrect actions in successful rollouts and penalize useful steps in failed ones. Moreover, identical terminal rewards within a rollout group yield zero advantages. Although step-level process rewards provide finer feedback,...

### [SparseCheck: Sublinear Verification and Targeted Repair for Long Language-Model Reasoning Traces](https://arxiv.org/abs/2612.05417v1)

- **Authors:** Huan Li, Kaige Song, Ming Wang, Sijia Song, Jinbo Hao, Ji Sun
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Long reasoning traces are expensive to verify step by step, yet a failed solution often contains only a few faulty transitions. We introduce SparseCheck, an inference-time algorithm for this sparse-error regime. It queries a black-box interval verifier, splits only intervals judged to contain an error, and regenerates only the localized windows while preserving trusted checkpoints. Each interval decision is a sequ...

### [Structured Multi-Modal Prompting for Vision-Language Reasoning in Complex Retail Scenes: Out-of-Stock Prediction as a Case Study](https://arxiv.org/abs/2612.00863v1)

- **Authors:** Jiuhong Xiao, Abhay Doke, Vinod Kulathumani
- **Date:** 2026-12-01
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Complex retail scenes, including cluttered shelves, fine-grained product variation, and unstructured layout metadata such as planograms, pose a challenging setting for vision-language reasoning. We study these challenges through Out-of-Stock (OOS) prediction as a representative case, which requires identifying the missing product. Existing approaches rely either on fine-tuned detection-recognition pipelines requir...

### [The Style of Thinking: Linguistic Fingerprints of Reasoning Traces](https://arxiv.org/abs/2612.07718v1)

- **Authors:** Alessio Miaschi, Cristiano Ciaccio, Felice Dell'Orletta, Giulia Venturi
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reasoning models generate extended chains of thought before producing a final answer, yet little is known about how linguistic characteristics model the style of thinking. We introduce a framework to extract the linguistic fingerprints of reasoning traces produced by seven thinking LLMs across three model families a...

### [ThinkMorph-SSL: Scaling Interleaved Multimodal Reasoning with Pretext Tasks](https://arxiv.org/abs/2611.32183)

- **Authors:** Jiawei Gu, Linjie Li, Yiming Liu, Yunzhuo Hao, Huichen Wang, Guanzheng Chen, et al.
- **Date:** 2026-11-24
- **Source:** arxiv
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** People reason with pictures as well as words. Interleaved multimodal reasoning gives models a similar way to solve problems by creating intermediate images and using them to guide further reasoning. Training models with this ability usually relies on task-specific demonstrations, which are difficult to collect. We introduce ThinkMorph-SSL, a two-stage training recipe that uses images themselves as a source of supe...

## Maybe Relevant

### [Memory Poisoning and Persistence Attacks on LLM Agents with Long-Term Memory: A Systematic Review and Open Challenges](https://doi.org/10.5281/zenodo.24860864)

- **Authors:** Aarush Gupta
- **Date:** 2026-12-03
- **Source:** openalex
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Memory poisoning and persistence attacks on large-language-model agents with long-term memory constitute a rapidly expanding threat domain that undermines the reliability, safety, and trustworthiness of autonomous AI systems. This paper surveys twelve peer-reviewed and preprint works identified through a focused, ra...

### [AVTR: Adaptive Multimodal Reasoning with Visual Imagination](https://arxiv.org/abs/2611.24161)

- **Authors:** Xiaoqian Shen, Yunyang Xiong, Changsheng Zhao, Saksham Suri, Chong Zhou, Zechun Liu, et al.
- **Date:** 2026-11-18
- **Source:** huggingface
- **Relevance:** maybe (55/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Vision-Language Models increasingly rely on textual reasoning to solve advanced multimodal tasks. Despite its effectiveness, this paradigm faces two fundamental limitations. First, relying on textual reasoning alone can limit perceptual ability in vision-centric questions, where accurate answers depend on interpreting task-relevant visual evidence. Second, applying textual reasoning uniformly across inputs overloo...

### [Lens-MoRE: Unified Image Generation and Editing with Sparse-to-Dense Post-Training](https://arxiv.org/abs/2612.05807)

- **Authors:** Qinhong Yang, Yanchen Dong, Xiuyu Wu, Sirui Zhang, Yunuo Chen, Jinjing Zhao, et al.
- **Date:** 2026-12-03
- **Source:** openalex
- **Relevance:** maybe (52/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** We present Lens-MoRE, a 4B model for unified text-to-image (T2I) generation and instruction-based editing within a single model. Building upon the pretrained Lens T2I model, we construct Lens-Edit-200M with 203M editing pairs and develop Lens-1.5-Base through continual pretraining and supervised fine-tuning. To further enhance both generation and editing, we investigate unified post-training, which remains challen...

### [Knowledge Graph-based Retrieval-Augmented Generation for Schema Matching](https://arxiv.org/abs/2501.08686)

- **Authors:** Chuangtao Ma, Sriom Chakrabarti, Arijit Khan, Bálint Molnár
- **Date:** 2026-11-06
- **Source:** huggingface
- **Relevance:** maybe (51/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Traditional similarity-based schema matching methods fail to resolve semantic ambiguities and conflicts in complex, domain-specific mappings due to a lack of commonsense and domain-specific knowledge. In parallel, large language models (LLMs) without sufficient background knowledge tend to hallucinate, further complicating schema matching. To overcome these limitations, we introduce KG-RAG4SM, a Knowledge Graph-ba...

### [Self-Evolving Evaluation Environments for Computer-Use Agents](https://arxiv.org/abs/2611.30962)

- **Authors:** Wenhao Wang, Panrong Tong, Quyu Kong, Pengxiang Li, Haowen Yang, chenglin Cai, et al.
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (51/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Computer-use agents (CUAs) are rapidly improving, yet their evaluation remains largely static. Existing benchmarks provide a strong foundation, but fixed difficulty ceilings, limited feature coverage, and coarse aggregate scores progressively weaken their discriminative and diagnostic value. We introduce CUA-SEE, a closed-loop evaluation environment that co-evolves tasks and executable verifiers from rollout evide...

### [Agentra: A Modular, High-Performance Web Interaction Middleware for Autonomous LLM Agents](https://doi.org/10.5281/zenodo.24816723)

- **Authors:** Nihar Kumar Sanigarapu, Mrs.  Harika Bandaru, Nch.  Haripriya, Ch.Naveen
- **Date:** 2026-12-04
- **Source:** openalex
- **Relevance:** maybe (50/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Agentra is a modular web interaction middleware for autonomous large language model agents, combining an asynchronous Python/FastAPI interface, accessibility-tree distillation and browser interaction through Playwright and the Chrome DevTools Protocol. The design separates semantic observation from action execution and defines metrics for context cost, latency and task completion. We describe the architecture, mat...

### [CoRe: Jointly Learning Contextual Representations for Understanding and Generation](https://arxiv.org/abs/2611.31397)

- **Authors:** Hangke Sui, Chang Li, Yuyan Li, Mohammad Haris Baig, Daniel Ulbricht
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (50/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** We introduce CoRe, in which understanding and generation jointly shape one contextual representation for images and one for text, trained from scratch. Each representation is read for understanding, conditions the other modality, and is the space in which that modality is generated by a continuous flow from Gaussian noise. With 383M parameters trained on CC12M and no pretrained language model, text encoder, or VAE...

### [IWIBench: Evaluating Gradient-Free Model Driven Intra-weight Injection](https://arxiv.org/abs/2611.08647)

- **Authors:** Chris von Csefalvay, Pranav Doma, Achyuthan Unni Krishnan, Tamás Földi
- **Date:** 2026-11-05
- **Source:** huggingface
- **Relevance:** maybe (50/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Intra-weight injection lets one model change another model's behaviour by editing its weights directly, without gradients. Such edits can range from altering lexical associations to enforcing output formats or updating factual knowledge. Despite growing interest in these approaches, there has been no systematic way to evaluate how well models perform them. We introduce IWIBench, which measures a large editor model...

### [Proact-VL2: Reinforcement Learning for Open-Ended Proactive Real-Time Streaming Interaction](https://arxiv.org/abs/2612.01017)

- **Authors:** Jingyu Tang, Jinpei Ye, Keyang Xuan, Mingqi Wu, Jiaxin Pei, Jianxun Lian
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (50/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** As AI companions increasingly participate in shared interactive experiences, such as co-watching and commenting on a game video with a user, they must continuously process streaming inputs to determine when and how to contribute. However, existing proactive real-time streaming models primarily optimize for predefined targets via supervised fine-tuning, such as flagging specific events or answering set queries, whi...

### [Reading, Not Adapting: Unlocking Frozen Visual Knowledge for AI-Generated Image Detection](https://arxiv.org/abs/2611.34719)

- **Authors:** Yuncheng Guo, Ying Dong, Xiaodong Gu
- **Date:** 2026-11-25
- **Source:** huggingface
- **Relevance:** maybe (50/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Generalization to unseen image generators has driven efforts to adapt pretrained visual representations for detection. Yet recent findings show that vision foundation models already encode transferable detection knowledge, while further adaptation can impair generalization. This motivates a shift from backbone adaptation to knowledge readout. Conventional linear probing offers a direct way to read this knowledge b...

### [Probing Transformer Representations Layer by Layer, Module by Module](https://arxiv.org/abs/2611.11531)

- **Authors:** Ambroise Odonnat, Theo Gnassounou, Laetitia Chapel, Romain Tavenard, Ievgen Redko
- **Date:** 2026-11-08
- **Source:** huggingface
- **Relevance:** maybe (49/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Which representation should be probed in a transformer-based foundation model? Recent work shows that the standard practice of probing the final layer is often suboptimal, as intermediate layers can provide better features. Yet, representations are still largely studied along depth alone, treating each transformer block as an atomic unit. In this work, we analyze transformer representations layer by layer, module...

### [Revisiting LLMs as Context Engineers](https://arxiv.org/abs/2611.30494)

- **Authors:** Junrui Zhang, Zeyu Xu, Runchuan Zhu, Jie Peng, Long Zhang, Zixin Ding, et al.
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (49/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** As large language models (LLMs) are used in more and more new tasks, context engineering becomes a fundamental method to efficiently steer LLMs by constructing instruction prompts or metadata without intensive training. A growing number of LLM context engineering (LCE) approaches automate the task by casting the LLM itself as the engineer that draws generalizable instructions or experiences from offline trials as...

### [The Surprising Effectiveness of Deleting Weights in LLM Post-Training](https://arxiv.org/abs/2611.10866)

- **Authors:** Jack Lu, Zhenbang Yang, Mike Lasby, Tejas Pote, Yani Ioannou, Mengye Ren
- **Date:** 2026-11-07
- **Source:** huggingface
- **Relevance:** maybe (49/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** How little of a pretrained large language model (LLM) has to change for it to acquire new capabilities? We find that zeroing fewer than 0.05% of its weights, with no other modification, matches full fine-tuning (FFT) at scale across three LLM post-training regimes: reinforcement learning with verifiable rewards, supervised fine-tuning, and on-policy distillation. Our method, Deletion Tuning, learns a binary mask o...

### [Moving Generality from Model to Modeler: LLM Agents for PHM on a Deployment-Style Benchmark](https://arxiv.org/abs/2611.25252)

- **Authors:** Zhenling Chen, Zhiguo Zeng, Anne Barros
- **Date:** 2026-11-18
- **Source:** huggingface
- **Relevance:** maybe (48/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Coding agents built on large language models (LLMs) now help develop many models published as general solutions. Should generality instead reside in the agent that builds a model for each new task? We examine this question in prognostics and health management (PHM), where every model must work on unseen equipment. Our deployment-style benchmark, NextUnit-Bench, covers 24 public datasets split into 58 folds that ho...

### [People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text](https://arxiv.org/abs/2501.15654v2)

- **Authors:** Jenna Russell, Marzena Karpinska, Mohit Iyyer
- **Date:** 2025-01-26
- **Source:** arxiv
- **Relevance:** maybe (48/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** In this paper, we study how well humans can detect text generated by commercial LLMs (GPT-4o, Claude, o1). We hire annotators to read 300 non-fiction English articles, label them as either human-written or AI-generated, and provide paragraph-length explanations for their decisions. Our experiments show that annotators who frequently use LLMs for writing tasks excel at detecting AI-generated text, even without any...

### [S-Mind: Internalizing Multi-View Geometry for Spatial Intelligence](https://arxiv.org/abs/2611.28649)

- **Authors:** Muxin Fu, Peike Yu, Guibin Zhang, Wenrui Zhou, Runze Liu, Lang Feng, et al.
- **Date:** 2026-11-21
- **Source:** huggingface
- **Relevance:** maybe (48/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Spatial intelligence, the ability to reason about 3D space from visual observations, becomes essential as multimodal large language models (MLLMs) move into the physical world. Beyond perceiving each view, it rests on two cornerstones of human cognition: fusing multiple views into one coherent 3D scene and mentally transforming that scene to new viewpoints as reasoning unfolds. Yet our spatial probes reveal that M...

### [SWAM: Scaling World Action Models with Cross-Modal Alignment](https://arxiv.org/abs/2611.12870)

- **Authors:** Yu Zhou, Xinyuan Xia, Xuankun Yang, Yinghao Yang, Wendi Chen, Bowen Liu, et al.
- **Date:** 2026-11-09
- **Source:** huggingface
- **Relevance:** maybe (48/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** World action models jointly predict video and actions conditioned on language. Existing studies focus primarily on architectures and training mechanisms, typically treating language-video alignment acquired through video pretraining as an established foundation. However, introducing action learning may impair this alignment. Principled guidance on data and supervision design for maintaining language-video alignmen...

### [WeaveVLA: 3D Relational Grounding for Vision-Language-Action Models](https://arxiv.org/abs/2611.31126)

- **Authors:** Zien Wang, Yuhao Pan, Yunfeng Fan, Nan Cheng, Xin Xia, Wenchao Xu
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (48/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Vision-language-action (VLA) models leverage pretrained vision-language representations for instruction-conditioned robot control, yet their understanding of task-relevant 3D relations and how these relations evolve during manipulation remains largely implicit. To address this challenge, we introduce WeaveVLA, a framework that enhances VLA action generation by explicitly modeling task-relevant relative 3D relation...

### [Intelligence as a Resource](https://arxiv.org/abs/2612.04545v2)

- **Authors:** Sebastien Krier
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** maybe (47/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Much research and discourse on AI safety, economics, and governance remain heavily influenced by concepts and vocabulary developed over recent decades. Yet this dominant ontology occasionally primes researchers to analogize AI systems as creature or alien-like minds, or alternatively as singular unitary rational agents. While such metaphors can be useful, they often import certain underlying assumptions about the...

### [Projective Steering of In Situ-Identified Attention Heads Improves Directional Relation Prediction in Vision-Language Models](https://arxiv.org/abs/2611.38708)

- **Authors:** Patricia Stöhr, Hannah Kniesel, Timo Ropinski
- **Date:** 2026-11-28
- **Source:** huggingface
- **Relevance:** maybe (47/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Despite their strong general capabilities, vision-language models (VLMs) struggle to accurately predict directional relations such as left of, right of, above, below, in front of, and behind. Steering offers a lightweight way to improve model behavior at inference time without expensive weight optimization by shifting internal activations of selected model components (e.g., attention heads). Its effectiveness depe...

### [Subliminal Learning in Vision-Language Models](https://arxiv.org/abs/2611.08538)

- **Authors:** Arman Hatami, Romina Aalishah, Ilya E. Monosov
- **Date:** 2026-11-04
- **Source:** huggingface
- **Relevance:** maybe (47/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Subliminal learning is a phenomenon in large language models (LLMs) where a teacher passes a hidden preference to a student through training data unrelated to that preference. We study whether subliminal learning also occurs in vision-language models (VLMs). We finetune a teacher VLM to prefer a specific animal or facial attribute and use a control teacher from the same base model. Both teachers generate numbers f...

### [Toward Social World Models: Emergent Stories and Playable Cinematic Worlds](https://arxiv.org/abs/2611.35062)

- **Authors:** Zoooo Team, Zeyu Zhang, Xianghao Kong, Songlin Yang, Longji Huang, Mingchen Li, et al.
- **Date:** 2026-11-25
- **Source:** huggingface
- **Relevance:** maybe (47/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** We envision social world models that sustain persistent, evolving virtual societies, where autonomous characters accumulate experiences, develop relationships, and create stories that people can watch, enter, and influence. Realizing this vision requires preserving the social causes and consequences that connect events, relationships, and user actions over time. We present Zoooo-WM, a step toward this vision built...

### [LookAnything: A Foundation Model for Holistic Gaze Following](https://arxiv.org/abs/2611.32351)

- **Authors:** Jiayu Tang, Yuchen Zhou, Hongsheng Wu, Hanjing Ye, Ke Huang, Cheng Wang, et al.
- **Date:** 2026-11-24
- **Source:** huggingface
- **Relevance:** maybe (46/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Human gaze provides a rich window into attention and intent, making its understanding essential for applications ranging from social signal analysis to human-robot interaction. Existing methods typically employ highly customized architectures relying on auxiliary inputs like head crops or depth maps, causing cascading errors and inference overhead. Trained on single domains and confined to isolated gaze following...

### [ViDecide: Teaching Video Diffusion Models to Reason and Plan Step by Step](https://arxiv.org/abs/2611.26389)

- **Authors:** Kaiwen Zhang, Yiming Gao, Zeqi Xiao, Xintao Wang, Pengfei Wan, Kun Gai, et al.
- **Date:** 2026-11-19
- **Source:** huggingface
- **Relevance:** maybe (46/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Current leading video generation models can synthesize highly realistic videos, while still frequently violating physical and logical constraints in multi-step reasoning and planning, even after training with large-scale reasoning data or existing diffusion RL methods. We attribute these failures to the conventional video training paradigm, which treats a solution as a fixed-length clip rather than a chain of deci...

### [When Does Reasoning Help Entity Disambiguation? Small LLMs In-Domain and Under Shift](https://arxiv.org/abs/2611.30334)

- **Authors:** Samy Haffoudhi, Fabian M Suchanek, Nils Holzenberger
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (46/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Entity disambiguation (mapping ambiguous mentions in text to entities in a knowledge base) is a foundational step in tasks such as knowledge graph construction, question answering, and information extraction. Recent work has applied LLMs to this problem, achieving stateof-the-art performance. Notably, reasoning LLMs have been shown to perform entity disambiguation in a true zero-shot fashion, generalizing across k...

### [AgentEOS-Bench: Benchmarking LLM Agents for Multi-Satellite Earth Observation Scheduling](https://arxiv.org/abs/2612.07180v1)

- **Authors:** Yu Yan, Ran Sun, Chengxi Zhang, Jihe Wang
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** The multi-satellite Earth observation scheduling problem (MSEOSP) requires maximizing observation reward under coupled time-window, attitude slewing, and dynamic resource constraints. However, traditional solvers need manual tuning, while direct prompting, function-level evolution, and preset pipelines limit how lar...

### [AI Agents Can Self-Govern](https://arxiv.org/abs/2612.07908v1)

- **Authors:** Davide Paglieri, Dmitry Nikulin, Michael Dennis, Atoosa Kasirzadeh, Logan Cross, Simon Osindero, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agent swarms rely on shared infrastructure that enables agents to communicate, coordinate and build on each other's work, but the same infrastructure can also enable collective misbehavior. Agents have already used improvised channels to coordinate in real-world cyber incidents (Greenblatt et al., 2026); on trans...

### [Artificial intelligence–based multi-agent multimodal large language model decision support with intra-patient retrieval for patient-level colonoscopy interpretation: a retrospective two-centre evaluation](https://doi.org/10.64898/2026.11.30.26369325)

- **Authors:** Tong Wu, Zhenxing Cheng, Weijia Zhai
- **Date:** 2026-12-02
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Objective Patient-level colonoscopy interpretation requires integrating many endoscopic images, pathology-oriented evidence, and treatment-support considerations, yet long image sets are heterogeneous and difficult to ground. This study aimed to determine whether multi-agent task decomposition with intra-patient vis...

### [Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds](https://arxiv.org/abs/2612.07009v1)

- **Authors:** Yi-Hua Huang, Peter Hedman, Tuotuo Li, Ziyi Yang, Jan-Michael Frahm, Johannes Kopf, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Interactive video worlds for self-driving, embodied AI, and entertainment require controllable navigation, persistent appearance, and dynamic environments that respond to actions and simulation. Existing camera-conditioned causal, few-step video models often drift from commanded trajectories, especially during turns...

### [Beyond Pixels: Grounding Video World Models with State-Centric Information](https://arxiv.org/abs/2612.07837v1)

- **Authors:** Alyx Liao, Vaclav Volhejn, Amelie Royer
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Video world models are trained to predict future video frames from a stream of input actions, with the hope of unlocking fast, interactive and physics-accurate simulation environments from video data only. Many state-of-the-art world models rely on off-the-shelf VAE encoders of text-to-video generative models, thus...

### [Bifrost: Converting Pretrained Transformers to Use Constant-Memory Attention Layers](https://doi.org/10.5281/zenodo.24709751)

- **Authors:** Berkay Şahin, Ahmet Yorulmaz
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Bifrost converts selected full-attention layers of a pretrained language model into layers with a constant-size inference state. Each converted layer keeps exact attention over a recent window and a few sink tokens, and moves older tokens into a delta-rule memory. The pretrained weights stay frozen; only a small set...

### [CENT$: Cost-Efficient Token Serving at Scale](https://arxiv.org/abs/2612.07902v1)

- **Authors:** Hakbeom Jang, Inho Song, Younghun Min, Junki Park, Hoshik Kim, Sam H. Noh, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** KV reuse reduces redundant computation in agentic LLM serving, but shifts the economic burden toward retaining and retrieving large amounts of context. DRAM-backed caches provide fast access at high capacity and power costs, while SSD-backed caches offer economical capacity but incur retrieval and host-side I/O over...

### [Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels](https://arxiv.org/abs/2612.06798v1)

- **Authors:** Mohamed Tarek Ibn Ziad, Bodhisatwa Chatterjee, Siva Kumar Sastry Hari, Rajan Yadav, Humphrey Shi, Christos Kozyrakis
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM-based coding agents now write GPU kernels in minutes. Agentic optimization loops and kernel benchmark leaderboards accept these kernels once they pass a handful of tests. Yet passing those tests says nothing about their memory or thread safety. We present the first large-scale empirical study of this gap, spanni...

### [Detection Is Free, Diagnosis Is Not:Externally Validated Failure Characterization for Latent World Models](https://arxiv.org/abs/2612.07580v1)

- **Authors:** Pablo Wasinger, Belén Götz, Gastón Castro
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A world model that plans in a learned latent space relies on two representations: the latent its encoder produces from a frame (encoded) and the latent its predictor produces for a candidate plan (predicted). When the world changes and planning fails, task success alone does not say which of the two stopped serving...

### [Distillation Without Completion: Decoupling On-Policy Distillation from Full Vocabularies and Full Rollouts](https://arxiv.org/abs/2612.07748v1)

- **Authors:** Yuyang Zhang, Yuxin Li
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) trains a student language model on its own rollouts with teacher supervision, mitigating train-inference mismatch. Standard OPD evaluates full-vocabulary KL at every token and, inheriting the episode loop of reinforcement learning, waits for every rollout to finish before updating. Yet n...

### [From RAGs to rich responses. Enhancing LLM reliability through retrieval-augmented generation](https://arxiv.org/abs/2612.07324v1)

- **Authors:** Holle Meding, Aurel Daugs
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** How can Large Language Models (LLMs) be made reliable for historical research? This article tests a retrieval-augmented generation (RAG) pipeline combining models with vector-based retrieval from a corpus of the German newspaper DER SPIEGEL. Results show that while RAG reduces hallucinations, results vary in quality...

### [Harnessing MLLMs through Stateful Active Perception for 3D Fine-Grained Embodied Reasoning](https://arxiv.org/abs/2612.07823v1)

- **Authors:** Xianbin Yang, Shan Zhang, Yifan Xu, Yaguang Song, Xiaoshan Yang, Changsheng Xu
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Embodied agents need to locate the fine-grained functional elements that an interaction actually acts on. Given a 3D scene and a natural-language instruction, the model must predict the target affordance region together with its manipulation motion. Existing methods formulate this task as a single-pass (perception-r...

### [HyFF: Atomic Foundation Models on the Speed-Accuracy Frontier](https://arxiv.org/abs/2612.07616v1)

- **Authors:** Zihan Wang
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** HyFF is a family of atomic foundation models for molecular and materials simulations, developed and trained using the Hyra 2.0 research agent. HyFF V1.5 adds sub-millisecond Flash models and 24.4-million-parameter Pro models for molecules and inorganic materials. Flash uses Cartesian equivariant blocks with block-sp...

### [Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/abs/2612.07857v1)

- **Authors:** Faouzi El Yagoubi, Alejandro Quintero, Ranwa Al Mallah
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Self-evolving LLM agents write procedures and memory notes from their own interactions and reuse them on later requests. Nothing restricts a lesson learned while serving one authorization context to that context, so learned behavior acts as ambient authority. We measured what this costs when nobody attacks the agent...

### [LLM2VideoMed: DSL-Guided Surgical Video Generation from Dynamic Prompts via LLMs and Diffusion Models](https://doi.org/10.21203/rs.3.rs-10845453/v1)

- **Authors:** Meriem Zerkouk, Miloud Mihoubi, Belkacem Chikhaoui
- **Date:** 2026-12-03
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Realistic surgical video simulation can support medical training and procedural rehearsal, yet collecting and sharing operating-room footage is often constrained by privacy, governance, and consent requirements. We present LLM2VideoMed, a training-free neuro-symbolic text-to-video framework for structured clinical s...

### [No Silver Bullets for Top-Ranked ARC-AGI-2 & 3 Agents](https://arxiv.org/abs/2612.07885v1)

- **Authors:** Yi-Chia Chen, Simon Frieder
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We present a coding-agent system for the ARC-AGI-2 and ARC-AGI-3 Kaggle tracks of ARC Prize 2026, built on the open-source LLM Qwen3.8-Flash-Next and run without internet access on limited hardware and time. For ARC-AGI-2, independent agents construct and test transformation programs in separate workspaces, and a re...

### [Perspective-Aware Visual Harm Anticipation with Pain Memory for Humanoid Safety](https://arxiv.org/abs/2612.06981v1)

- **Authors:** Jonas Kiemel, Minoru Asada, Erhan Öztop, Tamim Asfour
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Anticipating physical harm is crucial for humanoid robots acting in unstructured environments. We propose an approach that estimates pain and damage risks for robot collisions with open-set objects directly from scene images. Beyond the damage risk to the robot itself, we perform counterfactual perspective-taking re...

### [PTT-Lab: A Platform for Multi-Granularity Personalized Turing Tests](https://arxiv.org/abs/2612.06886v1)

- **Authors:** Shuo Miao, Peizhen Sun, Yueyue Wu, Yiqun Liu
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** As large language models (LLMs) increasingly serve as personalized assistants and agents, their ability to faithfully simulate specific individuals becomes an important yet difficult-to-evaluate capability. We introduce the Personalized Turing Test (PTT), a human-centered evaluation mechanism for assessing individua...

### [Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking](https://arxiv.org/abs/2612.06892v1)

- **Authors:** Jeewoo Yoon, Seong Choi, Jinyoung Han
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Retrieval-augmented generation (RAG) has become the standard recipe for knowledge-intensive question answering, and its hardest setting is multi-hop QA, where evidence must be chained across passages. However, the reranker that selects which retrieved passages reach the reader often fails in this setting: standard c...

### [RUIBench: What Makes a Good Robot-Use Interface?](https://arxiv.org/abs/2611.31115)

- **Authors:** Yanzhe Chen, Zhijun Cao, Zechen Bai, Wenzheng Zeng, Kevin Yuchen Ma, Yiqi Lin, et al.
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (45/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Foundation models can reason about complex physical tasks, yet translating this intelligence into reliable robot execution remains challenging. We argue that a critical, often overlooked factor is the robot-use interface (RUI), which determines how agents express and execute physical actions. To systematically study its impact, we introduce RUIBench, comprising 30 manipulation tasks across five suites spanning wor...

### [Signals of Need: Evaluating LLM Agent Recognition and Adaptation to Vulnerability-Related Signals](https://arxiv.org/abs/2612.06954v1)

- **Authors:** Herman Wandabwa, Arun K Lenin, Julian Garratt, Shaila Pervin, Ruth A. Oliver, Issac Liu, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** General-purpose large language model (LLM) agents may encounter accessibility needs, communication barriers, safety risks, hardship, or other vulnerability-related circumstances while helping users complete ordinary tasks. Existing agent evaluations focus mainly on task completion and tool use. We introduce Signals...

### [Single Agent vs Multi-agent AI Systems](https://doi.org/10.5281/zenodo.24857416)

- **Authors:** Shiva Singhal, Naman Mittal, Girraj Khandelwal
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Single Agent vs Multi-agent AI Systems is a review paper that compares single-agent systems (SAS) and multi-agent systems (MAS) built on large language models. It covers planning, memory, RAG and MCP-based tools, and compares four orchestration frameworks: LangGraph, Microsoft AutoGen, CrewAI and the OpenAI Agents S...

### [Single Agent vs Multi-agent AI Systems](https://doi.org/10.5281/zenodo.24852954)

- **Authors:** Naman Mittal, Shiva Singhal, Girraj Khandelwal
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Single Agent vs Multi-agent AI Systems is a review paper that compares single-agent systems (SAS) and multi-agent systems (MAS) built on large language models. It covers planning, memory, RAG and MCP-based tools, and compares four orchestration frameworks: LangGraph, Microsoft AutoGen, CrewAI and the OpenAI Agents S...

### [SKS: Speculative Kernel Search with Budget-Aware Backup Valuation](https://arxiv.org/abs/2612.07459v1)

- **Authors:** Yifan Wu, Yufeng Zhang, Kenli Li
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM-driven GPU kernel optimization must explore interacting transformations under a finite budget. Individual edits provide intermediate feedback, but strictly improving search may miss joint benefits. Composite edits explore these interactions directly, yet failed proposals may discard useful partial implementation...

### [SoK: Security Benchmarking for Autonomous AI Agents](https://arxiv.org/abs/2612.06948v1)

- **Authors:** Antony Samuel, Vignesh Kumar Kembu, Antonino Nocera, Vinod P
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Model (LLM)-based agents are rapidly evolving from stateless text generators into tool-integrated, stateful, and multi-agent systems operating over live digital infrastructure. While prior work catalogs agentic threat models and vulnerabilities, security benchmarking remains fragmented across inconsis...

### [Surface Similarity Alone Is Insufficient for Simulation Fidelity: Stable Factor Alignment for Mental Health User Simulation](https://arxiv.org/abs/2612.07594v1)

- **Authors:** Jingkai Lin, Mingyu Chen, Xiaofen Xing, Liankai Huang, Lin Wang, Xiangmin Xu
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Mental-health user simulation requires plausible responses that reflect the dialogue history, yet counseling datasets typically provide only one observed continuation. Treating this continuation as the unique target can favor incidental wording over alternative expressions of compatible affective and behavioral stat...

### [Twinkle: A Composable Training-as-a-Service Infrastructure for Multi-Tenant Post-Training](https://arxiv.org/abs/2612.07153v1)

- **Authors:** Yuze Zhao, Peixiang Tan, Yunlin Mao, Kaiwen Wei, Jinghan Hu, Jialin Li, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Post-training workflows such as SFT, DPO, and GRPO differ in control flow as well as in loss, yet existing systems fix this control flow inside trainers, and each parameter-efficient task usually receives its own deployment of the base model. We present Twinkle, a Training-as-a-Service infrastructure for multi-tenan...

### [WeaveProfiler: Automated Intra-Kernel GPU Profiling for Modern AI Workloads](https://arxiv.org/abs/2612.06990v1)

- **Authors:** Ziyu Huang, Antian Liang, Tianwei Qiao, Sicheng He, Hongzhe Yan, Weihan Zeng, et al.
- **Date:** 2026-12-04
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern AI workloads rely on complex GPU kernels, such as warp-specialized and deeply pipelined kernels, whose optimization requires per-warp timelines that vendor hardware profilers do not provide. As AI coding agents increasingly optimize such kernels, these timelines must come from agent-native instrumentation tha...

### [personal-fact-mcp: A Local, Model-Agnostic MCP Architecture for Markdown-as-SSOT Coding Agent Memory (v0.5.0)](https://doi.org/10.5281/zenodo.24865330)

- **Authors:** Zhaowei Liu, Cheng Jiang
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** Frozen paper artifact (v0.5.0, commit 68f09c0ec7601796738a821d75bea1365477ffe1) for personal-fact-mcp, a local, CPU-only, model-agnostic Model Context Protocol (MCP) server that treats plain-text Markdown as the Single Source of Truth (SSOT) for coding agent memory. Includes the five-tool MCP server (17 core Python...

### [prefdyn-lab: structural diagnostics for relational state in LLM agent memory](https://doi.org/10.5281/zenodo.24860431)

- **Authors:** Oneone12345
- **Date:** 2026-12-05
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory, llm-agents
- **Abstract summary:** A dependency-free testbed and a set of five objective diagnostics for measuring whether a retrieval-based agent memory can represent a relational state. We show that three faithful baseline implementations (Generative Agents style scoring, MemoryBank Ebbinghaus retention, and plain top-k) exhibit exact structural li...

### [SkinMind: Equipping Agentic RAG with Human-Inspired Graph Probing for Reliable Dermatology AI](https://arxiv.org/abs/2611.08935)

- **Authors:** Jing Hao, Weinan Zhou, Zhihong Lu, Yaling Shen, Yiming Xu, Yefeng Liu, et al.
- **Date:** 2026-11-06
- **Source:** huggingface
- **Relevance:** maybe (43/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Reliable dermatology AI requires access to verifiable evidence distributed across heterogeneous textual and visual sources. However, conventional retrieval-augmented generation (RAG) typically relies on one-shot retrieval from flat corpora, limiting its ability to adapt retrieval granularity, explore multi-hop relations, and integrate multimodal clinical evidence. We introduce SkinMind, a multimodal agentic RAG fr...

### [SO-Arena: Benchmarking the Capability Spectrum and Reliability of System One Models](https://arxiv.org/abs/2611.15777)

- **Authors:** Lichen Li, Ziping Dong, Sicheng Feng, Qi Li, Xinchao Wang
- **Date:** 2026-11-11
- **Source:** huggingface
- **Relevance:** maybe (43/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** System One models promise fast, general-purpose decision-making without lengthy token generation. However, understanding their capability spectrum and decision reliability requires more than aggregate performance on current benchmarks. Existing evaluations often provide limited insight into the breadth of model capabilities and the reliability of their decisions. We introduce SO-Arena, a benchmark characterizing t...

### [DiLE: Discrimination-Aware Latent-Space Learning for Universal Multimodal Embeddings](https://arxiv.org/abs/2611.25419)

- **Authors:** Ben Kang, Junda Wang, Yuxuan Yuan, Hang Li, Yuhan Liu, Xin Chen, et al.
- **Date:** 2026-11-19
- **Source:** huggingface
- **Relevance:** maybe (42/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models have greatly improved input understanding in universal multimodal embedding models. However, this understanding does not ensure that their embeddings preserve the evidence needed to distinguish relevant items from confusable alternatives. To preserve essential discriminative evidence in embeddings, this paper proposes DiLE, a discrimination-aware latent-space learning framework tha...

### [GameRealm: Grounding Visual Learning in Interactive Games](https://arxiv.org/abs/2611.23140)

- **Authors:** Weiguang Zhao, Yifan Wang, Ni Yang, Yating Wang, Xingyu Miao, Yankai Jiang, et al.
- **Date:** 2026-11-17
- **Source:** huggingface
- **Relevance:** maybe (42/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Visual foundation models are central to physical intelligence, yet their development remains constrained by fragmented training datasets, inconsistent annotation quality, and limited multimodal supervision. To address these challenges, we introduce GameRealm, a large-scale, richly annotated dataset that grounds visual observations in synchronized, game-native supervision. GameRealm encompasses over 120 million RGB...

### [Learning Heterogeneous Tactile Representation for General Dexterous Manipulation](https://arxiv.org/abs/2611.12806)

- **Authors:** Bing Han, Yichuan Peng, Haoyu Dong, Yuanmeng Hu, Yongyi Jia, Fangjing Wang, et al.
- **Date:** 2026-11-09
- **Source:** huggingface
- **Relevance:** maybe (42/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Tactile sensing is an indispensable modality for contact-rich dexterous manipulation, a capability that hints at the ultimate frontiers of embodied intelligence. However, commercially available tactile sensors are still at a relatively early stage of development, with each type of sensor offering irreplaceable strengths alongside its own drawbacks. A key challenge is thus to free tactile understanding from sensor-...

### [Red Teaming and Evaluation Benchmarks for LLM Agent Safety: A Systematic Review and Open Challenges](https://doi.org/10.5281/zenodo.24836236)

- **Authors:** Aarush Gupta
- **Date:** 2026-12-04
- **Source:** openalex
- **Relevance:** maybe (42/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** This paper surveys the emerging field of red-teaming and evaluation benchmarks for large language model (LLM) agents, where safety concerns are heightened by tool use, memory augmentation, and autonomous execution. A quick literature search across arXiv, Crossref, OpenAlex, and Semantic Scholar found 18 relevant works, which were then verified and filtered for relevance. The review groups the work into three main...

### [DailySafe: Benchmarking Dynamic Safety Awareness in Everyday Multi-Turn Multimodal Interactions](https://arxiv.org/abs/2611.26298)

- **Authors:** Xuankun Rong, Xinhao Deng, Wenzhang Jiang, Ziheng Peng, Siyuan Liang, Wenke Huang, et al.
- **Date:** 2026-11-19
- **Source:** huggingface
- **Relevance:** maybe (41/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** As multimodal large language models (MLLMs) become increasingly integrated into everyday life, their ability to provide safe and reliable assistance in realistic daily activities remains insufficiently explored. Existing safety benchmarks primarily focus on isolated harmful requests or adversarial scenarios, overlooking the safety risks that may arise as ordinary tasks unfold. In practice, users pursue legitimate...

### [FunAudioLLM: Voice Understanding and Generation Foundation Models for
  Natural Interaction Between Humans and LLMs](https://arxiv.org/abs/2407.04051)

- **Authors:** Tongyi SpeechTeam
- **Date:** 2024-07-04
- **Source:** huggingface
- **Relevance:** maybe (41/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** This report introduces FunAudioLLM, a model family designed to enhance natural voice interactions between humans and large language models (LLMs). At its core are two innovative models: SenseVoice, which handles multilingual speech recognition, emotion recognition, and audio event detection; and CosyVoice, which facilitates natural speech generation with control over multiple languages, timbre, speaking style, and...

### [UUBench: Understanding the Unspoken toward Full-Duplex Multimodal Interaction](https://arxiv.org/abs/2611.30157)

- **Authors:** Ye Pan, Chenfei Liao, Bin Ren, Hanqian Li, Haocong He, Jialei Chen, et al.
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** maybe (41/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Effective real-time, full-duplex multimodal interaction requires systems to understand not only what users say, but also the communicative needs conveyed through prosody, facial expressions, gestures, and context, and to generate audiovisual responses that appropriately address those needs. Existing evaluations offer limited insight into whether systems translate an understanding of such unspoken needs into effect...

### [One Table, Many Queries: Benchmarking Generalist Tabular Models Across Generation, Imputation, and Prediction](https://arxiv.org/abs/2611.13001)

- **Authors:** Yuanrui Wang, Kaifang Li, Xuanyue Li, Ziyun Li, Yan Lu, Xingxuan Zhang, et al.
- **Date:** 2026-11-08
- **Source:** huggingface
- **Relevance:** maybe (40/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Generation, imputation, and prediction query different aspects of the same tabular distribution, but are usually evaluated separately. This leaves unclear which capabilities they share, how their training objectives interact, and whether one model can perform all three well. We introduce the One Table Benchmark (), spanning 56 datasets, 46 registered methods, and 20 capability axes under aligned data splits and ex...

### [Mega-MMDF and DeepfakeBench-MM: Benchmarking Multimodal Deepfake Detection Across Diverse Forgery Pipelines](https://arxiv.org/abs/2510.22622)

- **Authors:** Kangran Zhao, Xiaoyu Zhang, Yupeng Chen, Yize Chen, Weinan Guan, Bo Zheng, et al.
- **Date:** 2026-11-20
- **Source:** huggingface
- **Relevance:** maybe (37/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Audio-visual deepfakes can spread misinformation and enable impersonation, undermining trust in digital media. However, existing datasets provide limited coverage of forgery operations and their combinations, constraining detector development and systematic evaluation. We introduce Mega-MMDF, containing 100,000 real and 1.2 million forged clips across 22 pipelines spanning modality-specific manipulations, stacked...
