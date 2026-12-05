# Latest Paper Scout Digest

Latest daily digest: [2026-12-05](2026-12-05.md).

# Paper Scout Digest - 2026-12-05

## Run Summary

- **Run ID:** 214
- **Candidates fetched:** 978
- **New unique papers:** 869
- **Relevant:** 84
- **Maybe relevant:** 165
- **Irrelevant:** 729
- **Source summary:** arxiv: 569, openalex: 400, semantic_scholar: 9

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
- arxiv: incomplete discovery window for 'cs.AI,cs.CL,cs.LG'; single-page record limit reached.
- openalex: incomplete discovery window for 'agent memory'; single-page record limit reached.
- openalex: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'memory distillation language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'parametric memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'agent memory'; single-page record limit reached.
- semantic_scholar failed for 'procedural memory language model': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'memory distillation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'parametric memory LLM'; single-page record limit reached.

## Highly Relevant

### [MeMo: Memory as a Model](https://arxiv.org/abs/2605.15156v2)

- **Authors:** Ryan Wei Heng Quek, Sanghyuk Lee, Alfred Wei Lun Leong, Arun Verma, Alok Prakash, Nancy F. Chen, et al.
- **Date:** 2026-05-14
- **Source:** arxiv
- **Relevance:** relevant (60/100)
- **Reason:** Semantic topic match: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Large language models (LLMs) achieve strong performance across a wide range of tasks, but remain frozen after pretraining until subsequent updates. Many real-world applications require timely, domain-specific information, motivating the need for efficient mechanisms to incorporate new knowledge. In this paper, we introduce MeMo (Memory as a Model), a modular framework that encodes new knowledge into a dedicated me...

### [OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents](https://arxiv.org/abs/2407.16741)

- **Authors:** Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, et al.
- **Date:** 2024-07-23
- **Source:** huggingface
- **Relevance:** relevant (60/100)
- **Reason:** Semantic topic match: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Software is one of the most powerful tools that we humans have at our disposal; it allows a skilled programmer to interact with the world in complex and profound ways. At the same time, thanks to improvements in large language models (LLMs), there has also been a rapid development in AI agents that interact with and affect change in their surrounding environments. In this paper, we introduce OpenDevin, a platform...

### [Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://arxiv.org/abs/2309.06180)

- **Authors:** Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, et al.
- **Date:** 2023-09-12
- **Source:** huggingface
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** High throughput serving of large language models (LLMs) requires batching sufficiently many requests at a time. However, existing systems struggle because the key-value cache (KV cache) memory for each request is huge and grows and shrinks dynamically. When managed inefficiently, this memory can be significantly wasted by fragmentation and redundant duplication, limiting the batch size. To address this problem, we...

### [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413)

- **Authors:** Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, Deshraj Yadav
- **Date:** 2025-04-28
- **Source:** huggingface
- **Relevance:** relevant (56/100)
- **Reason:** Semantic topic match: Agentic memory, Foundational advances
- **Tags:** Agentic memory, Foundational advances
- **Abstract summary:** Large Language Models (LLMs) have demonstrated remarkable prowess in generating contextually coherent responses, yet their fixed context windows pose fundamental challenges for maintaining consistency over prolonged multi-session dialogues. We introduce Mem0, a scalable memory-centric architecture that addresses this issue by dynamically extracting, consolidating, and retrieving salient information from ongoing co...

### [Multi-module GRPO: Composing Policy Gradients and Prompt Optimization
  for Language Model Programs](https://arxiv.org/abs/2508.04660)

- **Authors:** Noah Ziems, Dilara Soylu, Lakshya A Agrawal, Isaac Miller, Liheng Lai, Chen Qian, et al.
- **Date:** 2025-08-06
- **Source:** huggingface
- **Relevance:** relevant (55/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Group Relative Policy Optimization (GRPO) has proven to be an effective tool for post-training language models (LMs). However, AI systems are increasingly expressed as modular programs that mix together multiple LM calls with distinct prompt templates and other tools, and it is not clear how best to leverage GRPO to improve these systems. We begin to address this challenge by defining mmGRPO, a simple multi-module...

### [OmniEdu: Open Foundation Models for Learning and Teaching](https://arxiv.org/abs/2609.23088)

- **Authors:** Hao Liang, Qihan Lin, Meiyi Qiang, Linzhuang Sun, Hengyi Feng, Mingrui Chen, et al.
- **Date:** 2026-09-19
- **Source:** huggingface
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Educational foundation models must solve problems, understand curriculum structure, diagnose learner difficulties, and provide appropriate instructional support. Existing educational language models often focus on either problem solving or tutoring, with training mixtures organized by source or task rather than capability. We present OmniEdu, an open family of foundation models for K-12 learning and teaching. Its...

### [Securing the AI Agent: A Unified Framework for Multi-Layer Agent Red Teaming](https://arxiv.org/abs/2606.31227)

- **Authors:** Yong Yang, Xing Zheng, Huiyu Wu, Huangsheng Cheng, Xiaorong Shi, Jing Guo, et al.
- **Date:** 2026-06-30
- **Source:** huggingface
- **Relevance:** relevant (54/100)
- **Reason:** Semantic topic match: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** The fast growth of open-source AI infrastructure, from model serving engines and agent platforms to the Model Context Protocol (MCP) ecosystem and the language models themselves, has outpaced the security tooling available to defend it. We present AI-Infra-Guard, an open-source framework that organizes AI red teaming around a single observation: the attack surface of an AI agent is stratified across layers (infras...

### [Instruction-Following Evaluation for Large Language Models](https://arxiv.org/abs/2311.07911)

- **Authors:** Jeffrey Zhou, Tianjian Lu, Swaroop Mishra, Siddhartha Brahma, Sujoy Basu, Yi Luan, et al.
- **Date:** 2023-11-14
- **Source:** huggingface
- **Relevance:** relevant (53/100)
- **Reason:** Semantic topic match: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** One core capability of Large Language Models (LLMs) is to follow natural language instructions. However, the evaluation of such abilities is not standardized: Human evaluations are expensive, slow, and not objectively reproducible, while LLM-based auto-evaluation is potentially biased or limited by the ability of the evaluator LLM. To overcome these issues, we introduce Instruction-Following Eval (IFEval) for larg...

## Maybe Relevant

### [AgentScope 1.0: A Developer-Centric Framework for Building Agentic
  Applications](https://arxiv.org/abs/2508.16279)

- **Authors:** Dawei Gao, Zitao Li, Yuexiang Xie, Weirui Kuang, Liuyi Yao, Bingchen Qian, et al.
- **Date:** 2025-08-22
- **Source:** huggingface
- **Relevance:** maybe (52/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Driven by rapid advancements of Large Language Models (LLMs), agents are empowered to combine intrinsic knowledge with dynamic tool use, greatly enhancing their capacity to address real-world tasks. In line with such an evolution, AgentScope introduces major improvements in a new version (1.0), towards comprehensively supporting flexible and efficient tool-based agent-environment interactions for building agentic...

### [COLLEAGUE.SKILL: Automated AI Skill Generation via Expert Knowledge Distillation](https://arxiv.org/abs/2605.31264)

- **Authors:** Tianyi Zhou, Dongrui Liu, Leitao Yuan, Jing Shao, Xia Hu
- **Date:** 2026-05-29
- **Source:** huggingface
- **Relevance:** maybe (52/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** LLM agents are increasingly expected not only to complete isolated tasks, but also to carry bounded representations of human expertise, judgment, and interaction style. Building such person-grounded agents remains difficult because actionable knowledge associated with a person or role is usually embedded in heterogeneous traces rather than written as clean instructions. Existing memory and persona systems capture...

### [Computer Science Achievement and Writing Skills Predict Vibe Coding Proficiency](https://arxiv.org/abs/2603.14133v1)

- **Authors:** Sverrir Thorgeirsson, Theo B. Weidmann, Zhendong Su
- **Date:** 2026-03-14
- **Source:** arxiv
- **Relevance:** maybe (52/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Many software development platforms now support LLM-driven programming, or "vibe coding", a technique that allows one to specify programs in natural language and iterate from observed behavior, all without directly editing source code. While its adoption is accelerating, little is known about which skills best predict success in this workflow. We report a preregistered cross-sectional study with tertiary-level stu...

### [Memanto: Typed Semantic Memory with Information-Theoretic Retrieval for Long-Horizon Agents](https://arxiv.org/abs/2604.22085)

- **Authors:** Seyed Moein Abtahi, Rasa Rahnema, Hetkumar Patel, Neel Patel, Majid Fekri, Tara Khani
- **Date:** 2026-04-23
- **Source:** huggingface
- **Relevance:** maybe (51/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** The transition from stateless language model inference to persistent, multi session autonomous agents has revealed memory to be a primary architectural bottleneck in the deployment of production grade agentic systems. Existing methodologies largely depend on hybrid semantic graph architectures, which impose substantial computational overhead during both ingestion and retrieval. These systems typically require larg...

### [The wall confronting large language models](https://arxiv.org/abs/2507.19703v2)

- **Authors:** Peter V. Coveney, Sauro Succi
- **Date:** 2025-07-25
- **Source:** arxiv
- **Relevance:** maybe (51/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** We show that the scaling laws which determine the performance of large language models (LLMs) severely limit their ability to improve the uncertainty of their predictions. As a result, raising their reliability to meet the standards of scientific inquiry is intractable by any reasonable measure. We argue that the very mechanism which fuels much of the learning power of LLMs, namely the ability to generate non-Gaus...

### [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956)

- **Authors:** Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, Daniel Chalef
- **Date:** 2025-01-20
- **Source:** huggingface
- **Relevance:** maybe (50/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** We introduce Zep, a novel memory layer service for AI agents that outperforms the current state-of-the-art system, MemGPT, in the Deep Memory Retrieval (DMR) benchmark. Additionally, Zep excels in more comprehensive and challenging evaluations than DMR that better reflect real-world enterprise use cases. While existing retrieval-augmented generation (RAG) frameworks for large language model (LLM)-based agents are...

### [SmolVLA: A Vision-Language-Action Model for Affordable and Efficient
  Robotics](https://arxiv.org/abs/2506.01844)

- **Authors:** Mustafa Shukor, Dana Aubakirova, Francesco Capuano, Pepijn Kooijmans, Steven Palma, Adil Zouitine, et al.
- **Date:** 2025-06-02
- **Source:** huggingface
- **Relevance:** maybe (49/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Vision-language models (VLMs) pretrained on large-scale multimodal datasets encode rich visual and linguistic knowledge, making them a strong foundation for robotics. Rather than training robotic policies from scratch, recent approaches adapt VLMs into vision-language-action (VLA) models that enable natural language-driven perception and control. However, existing VLAs are typically massive--often with billions of...

### [Cognitive Debt in the GenAI Era - Listening to Practitioners' Voices on the Loss of Understanding](https://arxiv.org/abs/2610.37888v1)

- **Authors:** Theocharis Tavantzis, Bianca Trinkenreich, Michaela Greiler, Júlia Condé Araújo, Marina Condé Araújo, Italo Santos, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** maybe (47/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Fast-paced AI-assisted software development risks reducing developers' understanding of the systems they build. This growing gap between what the system does and what developers understand about it, described as ``cognitive debt'', is not new, but AI has exacerbated it. This has led to a recent surge in blog posts and online discussions, in which practitioners recognize and write about cognitive debt, and share th...

### [Has GPT-6-Astra Achieved Embodied Intelligence?](https://arxiv.org/abs/2610.22471)

- **Authors:** SenseNova, Joint Research Team, Zhongang Cai, Ziang Cao, Tailai Chen, Han Chong Chua, et al.
- **Date:** 2026-10-15
- **Source:** huggingface
- **Relevance:** maybe (46/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** GPT-6-Astra demonstrates a level of competence in robotic manipulation and navigation that challenges the conventional paradigm of building specialized models for individual tasks and embodiments. In this report, we ask not only how capable GPT-6-Astra is, but what its capabilities imply for the field. First, we probe the limits of standalone GPT-6-Astra. We conduct a large-scale evaluation across 12 representativ...

### [The Agent Use of Agent Beings: Agent Cybernetics Is the Missing Science of Foundation Agents](https://arxiv.org/abs/2605.10754v1)

- **Authors:** Xinrun Wang, Chang Yang, He Zhao, Zhuoyi Lin, Shuyue Hu
- **Date:** 2026-05-11
- **Source:** arxiv
- **Relevance:** maybe (46/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** LLM-based foundation agents that perceive, reason, and act across thousands of reasoning steps are rapidly becoming the dominant paradigm for deploying artificial intelligence in open-ended, long-horizon complex tasks. Despite this significance, the field remains overwhelmingly engineering-driven. Engineering practice has converged on useful primitives (tool loops, memory banks, harnesses, reflection steps), yet t...

### [Very Large-Scale Multi-Agent Simulation in AgentScope](https://arxiv.org/abs/2407.17789)

- **Authors:** Xuchen Pan, Dawei Gao, Yuexiang Xie, Zhewei Wei, Yaliang Li, Bolin Ding, et al.
- **Date:** 2024-07-25
- **Source:** huggingface
- **Relevance:** maybe (46/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Recent advances in large language models (LLMs) have opened new avenues for applying multi-agent systems in very large-scale simulations. However, there remain several challenges when conducting multi-agent simulations with existing platforms, such as limited scalability and low efficiency, unsatisfied agent diversity, and effort-intensive management processes. To address these challenges, we develop several new f...

### [Harsher on Male? Evaluating LLMs on Gender-Asymmetric Moral Framing Across Diverse Conflict Scenarios](https://arxiv.org/abs/2606.14068v1)

- **Authors:** Guangzong Si, Dong Wang, Zhenhao Li, Yifan Yu, Panwang Pan, Wentao Zhu
- **Date:** 2026-06-12
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Existing studies on gender bias in LLMs have largely focused on stereotypes, occupational associations, or explicit harmful outputs. In this work, we ask whether LLMs apply consistent response standards to the same negative behavior under matched male-actor and female-actor conditions. We introduce GAMA-Bench, a gender-mirrored benchmark of 1,298 scenarios covering intimate relationship and public social conflicts...

### [SenseNova-U1: Unifying Multimodal Understanding and Generation with NEO-unify Architecture](https://arxiv.org/abs/2605.12500)

- **Authors:** Haiwen Diao, Penghao Wu, Hanming Deng, Jiahao Wang, Shihao Bai, Silei Wu, et al.
- **Date:** 2026-05-12
- **Source:** huggingface
- **Relevance:** maybe (45/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Recent large vision-language models (VLMs) remain fundamentally constrained by a persistent dichotomy: understanding and generation are treated as distinct problems, leading to fragmented architectures, cascaded pipelines, and misaligned representation spaces. We argue that this divide is not merely an engineering artifact, but a structural limitation that hinders the emergence of native multimodal intelligence. H...

### [Agent^2 RL-Bench: Can LLM Agents Engineer Agentic RL Post-Training?](https://arxiv.org/abs/2604.10547)

- **Authors:** Wanyi Chen, Xiao Yang, Xu Yang, Tianming Sha, Qizheng Li, Zhuo Wang, et al.
- **Date:** 2026-05-13
- **Source:** huggingface
- **Relevance:** maybe (44/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** We introduce Agent2 RL-Bench, a compact diagnostic benchmark for evaluating agentic RL post-training, which tests whether LLM agents can autonomously design, implement, debug, and execute post-training pipelines that improve foundation models. RL post-training increasingly drives model alignment and specialization, yet existing benchmarks are largely static, rewarding supervised fine-tuning or script generation wi...

### [OmniFlatten: An End-to-end GPT Model for Seamless Voice Conversation](https://arxiv.org/abs/2410.17799)

- **Authors:** Qinglin Zhang, Luyao Cheng, Chong Deng, Qian Chen, Wen Wang, Siqi Zheng, et al.
- **Date:** 2024-10-23
- **Source:** huggingface
- **Relevance:** maybe (40/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Full-duplex spoken dialogue systems significantly advance over traditional turn-based dialogue systems, as they allow simultaneous bidirectional communication, closely mirroring human-human interactions. However, achieving low latency and natural interactions in full-duplex dialogue systems remains a significant challenge, especially considering human conversation dynamics such as interruptions, backchannels, and...

### [AgentDoG: A Diagnostic Guardrail Framework for AI Agent Safety and Security](https://arxiv.org/abs/2601.18491)

- **Authors:** Dongrui Liu, Qihan Ren, Chen Qian, Shuai Shao, Yuejin Xie, Yu Li, et al.
- **Date:** 2026-01-26
- **Source:** huggingface
- **Relevance:** maybe (37/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** The rise of AI agents introduces complex safety and security challenges arising from autonomous tool use and environmental interactions. Current guardrail models lack agentic risk awareness and transparency in risk diagnosis. To introduce an agentic guardrail that covers complex and numerous risky behaviors, we first propose a unified three-dimensional taxonomy that orthogonally categorizes agentic risks by their...

### [RAG-Anything: All-in-One RAG Framework](https://arxiv.org/abs/2510.12323)

- **Authors:** Zirui Guo, Xubin Ren, Lingrui Xu, Jiahao Zhang, Chao Huang
- **Date:** 2025-10-14
- **Source:** huggingface
- **Relevance:** maybe (37/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Retrieval-Augmented Generation (RAG) has emerged as a fundamental paradigm for expanding Large Language Models beyond their static training limitations. However, a critical misalignment exists between current RAG capabilities and real-world information environments. Modern knowledge repositories are inherently multimodal, containing rich combinations of textual content, visual elements, structured tables, and math...
