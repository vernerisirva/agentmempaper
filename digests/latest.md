# Latest Paper Scout Digest

Latest daily digest: [2026-12-23](2026-12-23.md).

# Paper Scout Digest - 2026-12-23

## Run Summary

- **Run ID:** 271
- **Candidates fetched:** 948
- **New unique papers:** 848
- **Relevant:** 72
- **Maybe relevant:** 153
- **Irrelevant:** 723
- **Source summary:** arxiv: 536, openalex: 400, semantic_scholar: 12

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
- arxiv failed for 'memory distillation': http error for https://export.arxiv.org/api/query?search_query=all%3Amemory+AND+all%3Adistillation&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- arxiv: incomplete discovery window for 'self-improving language models'; single-page record limit reached.
- arxiv: incomplete discovery window for 'cs.AI,cs.CL,cs.LG'; single-page record limit reached.
- openalex: incomplete discovery window for 'agent memory'; single-page record limit reached.
- openalex: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'memory distillation language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'parametric memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'agent memory'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'memory distillation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'parametric memory LLM'; single-page record limit reached.

## Highly Relevant

### [RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory](https://arxiv.org/abs/2612.34253v1)

- **Authors:** Seonho An, Min-Soo Kim
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (100/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** Agentic AI, Agentic memory, agent-memory, llm-agents, long-term-memory, memory-policy, memory-systems
- **Abstract summary:** Long-horizon LLM agents increasingly rely on external memory, yet scope-complete queries remain challenging because omitting evidence within a query-defined scope can change the valid answer. Existing approaches face a coverage--cost trade-off: full-scan retrieval avoids candidate omission but must repeatedly scan t...

### [SOLM: Self-Organizing Lattice Memory for LLM Agents](https://arxiv.org/abs/2612.34169v1)

- **Authors:** Asrith Dasari
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** agent-memory, llm-agents, long-term-memory, benchmark, memory-systems
- **Abstract summary:** Long-term memory for LLM agents requires imposing structure on an ever-growing history, but several recent memory architectures pay for that structure with per-message LLM calls: A-Mem generates a structured note and re-evaluates neighboring memories on every insertion, MemTree re-aggregates content across multiple...

### [T-MEM: Version-Aware Evidence Retrieval for Long-Term LLM Agent Memory](https://arxiv.org/abs/2612.34037v1)

- **Authors:** Jinying Xiao, Bin Ji, Jianling Li, Xiaopeng Li, Shasha Li, Xiaodong Liu, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** agent-memory, llm-agents, memory-systems, long-term-memory, memory-policy, benchmark
- **Abstract summary:** Long-term LLM agents must reconstruct a user's current state from interaction histories containing information that evolves over time. Although recent memory systems improve memory organization and temporal maintenance, their retrieval mechanisms often continue to prioritize semantic relevance. Consequently, retriev...

### [Adhara2: When Training Ends, Growth Begins — Guarded Continual Learning Through Live Neural Memory and Structural Expansion](https://doi.org/10.20944/preprints202612.2209.v1)

- **Authors:** Zijian Zhang, Xinyang Li, Jiatong Wu, Xiaoliang Di, Zixin Wang
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory, Continual learning
- **Tags:** Agentic memory, Continual learning
- **Abstract summary:** Deployed language models typically freeze weights after training, emulating continual memory through prompt stuffing or external retrieval, whereas naive online fine-tuning triggers localized forgetting, poisoning, and collapse. We present Adhara2 (v1.0.1), an open-source continual-learning architecture implemented in native PyTorch without pretrained LLM or external tokenizer dependencies. Adhara2 couples three m...

### [Agentic Artificial Intelligence: A Review of Large Language Model-Based Autonomous Agents, Multi-Agent Orchestration, Evaluation Benchmarks and Security Challenges](https://doi.org/10.5281/zenodo.25478099)

- **Authors:** Jainam Parikh, Yash Pithadiya
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Rapid developments in large language technologies transformed them from simple text generators to efficiently functioning parts of intelligent systems that can plan, use different tools, retain memory and perform actions. The emergence of agentic AI in which multiple systems work together to achieve complex tasks with limited human input became one of the key occurrences in machine learning. The given review synth...

### [AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles](https://arxiv.org/abs/2612.30173v1)

- **Authors:** Wei Wang, Xinchen Yu, Junchen Zhu, Chunze Lin, Qing Luan, Li Yi
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Agentic robotics pairs foundation models with structured runtime harnesses to plan, invoke skills, and recover from failures without task-specific retraining. Existing systems typically target single-episode, object-centric manipulation with fixed goals and allow execution to pause during deliberation. Robots with p...

### [Constraint-Satisfying Floor Plan Generation Based on Domain-Specific Tokens and Reinforcement Learning with Verifiable Rewards](https://doi.org/10.21203/rs.3.rs-11753783/v1)

- **Authors:** Jonghwa Shim, Eunbeen Kim, Eenjun Hwang
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Conditional floor plan generation must satisfy constraints comprising user-specified input conditions and design rules. Existing large language model (LLM)-based methods use general text tokens that encode floor plans inefficiently or apply reinforcement learning (RL) with only one or two coarse sequence-level rewards, limiting enforcement of diverse constraints on generated plans. This work proposes FloorplanLLM,...

### [Discovering temporal structure: an overview of hierarchical reinforcement learning](https://doi.org/10.1108/ftmal-11-2025-0130)

- **Authors:** Martin Klissarov, Akhil Bagaria, Ziyan Luo, George D. Konidaris, Doina Precup, Marlos C. Machado
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Developing agents capable of exploring, planning, and learning in complex environments is a grand challenge in artificial intelligence. Hierarchical reinforcement learning (HRL) offers a promising solution to this challenge by discovering and exploiting temporal structure within an environment, via constructs such as options, skills, or goal-conditioned policies. The strong appeal of the HRL framework has led to a...

### [Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots](https://arxiv.org/abs/2612.35514)

- **Authors:** Runpei Dong, Xialin He, Saurabh Gupta, C. Karen Liu
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** We study agentic humanoid robot learning through self-improving motion synthesis, leveraging coding agents' reasoning, tool use, and continual learning. Our approach rests on three insights: (1) high-DoF whole-body motion can be produced by editable code, (2) comparing kinematic references with physical execution reveals kinematic-dynamic mismatches, and (3) language-only recursive self-improvement distills verifi...

### [Embodied Studio: Benchmarking Robot-Use Agents with Agent-Driven Task Generation](https://arxiv.org/abs/2612.33569)

- **Authors:** Shuai Yang, Tianyu Wang, Jiuxiang Gu, Shaoteng Liu, Hanwen Jiang, Haodong Li, et al.
- **Date:** 2026-12-20
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Frontier multimodal large language models (MLLMs) are increasingly used as robot-use agents (RUAs), and their rapid progress quickly saturates fixed evaluation suites. Keeping evaluation ahead of these policies requires a steady supply of new tasks, but existing simulation benchmarks are confined to what their asset and component libraries support. We present Embodied Studio, an agent-driven platform that turns ta...

### [GameCrafter: An Agentic Framework for Multi-Gameplay Game World Generation](https://arxiv.org/abs/2612.31544)

- **Authors:** Zhiyang Deng, Xiyao Deng, Yeying Jin
- **Date:** 2026-11-23
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Recent advances in generative models and agentic workflows make it increasingly feasible to automate game creation. Existing systems, however, mostly produce isolated assets, scenes, or games built around a single gameplay pattern, and a scene that looks right is often not playable. We present GameCrafter, an agentic framework that turns a prompt into an editable Unreal Engine world in which exploration and boss c...

### [Ichnia: From General to Medical Deep Research](https://arxiv.org/abs/2612.34550)

- **Authors:** The Ichnia Project Team
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Deep research agents search iteratively to answer factual questions or synthesize evidence from multiple sources into reports. In medicine, these agents must assess the strength and applicability of evidence and determine when new findings warrant revising scientific understanding or clinical recommendations. We introduce Ichnia, a family of 35B-A3B agents for general (Ichnia-base) and medical (Ichnia-med) deep re...

### [InverseHarness: Internalizing Agentic Reasoning through Reinforcement Learning](https://doi.org/10.5281/zenodo.25476061)

- **Authors:** Haiteng Zhao, Yuzhe Gu, Zijian Wu, Lingkai Kong, Songyang Gao, Chengqi Lyu, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** Agentic AI, LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Reinforcement learning (RL) improves the reasoning capability of large language models (LLMs) by searching and then memorizing successful trajectories, but progress can stall when effective strategies are rarely discovered due to the difficulty of problems through native sampling. Agentic harnesses can elicit stronger reasoning through external orchestration, yet their executions are not directly usable as standal...

### [Measuring progress in embodied AI for autonomous scientific experimentation](https://arxiv.org/abs/2612.35038)

- **Authors:** Yuming Fu, Yiming Luo, Lirong Zeng, Feifei Chen, Jiahao Tang, Yixuan Ye, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research, Self-improving AI
- **Tags:** Agentic AI, Deep research, Self-improving AI
- **Abstract summary:** Artificial intelligence advances scientific discovery along two disconnected tracks: computational AI scientists reasoning over literature and code, and self-driving laboratories built on bespoke automation. Can embodied agents execute a prescribed experiment and produce the evidence needed to answer its scientific question? Here we introduce LabAtlas, a physics-grounded benchmark of 45 reproducible simulated expe...

### [MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://arxiv.org/abs/2612.35593v1)

- **Authors:** Chang Nie, Xiaoyu Liu, Yuhao Ji, Shaoqi Dong, Yuxuan Du, Chaoyou Fu
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken...

### [Organizational AGI: From Autonomous Agents to Self-Evolving Organizations](https://arxiv.org/abs/2612.31967)

- **Authors:** Cheng Yang, Youjin Wang, Kun Liu, Haiyuan Wan, Xiang Liu, Yufei Lu, et al.
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Human civilization achieves major breakthroughs in science, engineering, and global commerce not through isolated individuals, but through lasting organizations whose clear roles, shared memory, and operating rules outlive any single member. By contrast, modern AI research still concentrates capability inside standalone foundation models or wires prompted agents into temporary chat pipelines with fixed roles. Whil...

### [Planning with Value-Aware Learned Goals for Hierarchical Reinforcement Learning](https://arxiv.org/abs/2612.31641)

- **Authors:** M. Okan Araz, Haldun Balim, Na Li
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Hierarchical reinforcement learning (HRL) decomposes long-horizon decision making across temporal scales, with a high-level policy periodically specifying goals and a low-level controller realizing them through primitive actions. Departing from the conventional use of learned goal-conditioned policies for low-level control, we introduce Value-Aware Latent-Space Planning (VALP), a novel low-level policy-free framew...

### [Pore-scale agent: an agentic framework for autonomous digital-rock simulation](https://arxiv.org/abs/2612.31102)

- **Authors:** Chao Zeng, Maruti Kumar Mudunuru, Lal Mamud, Nik Qafoku, Aramy Truong, Hasitha Wijesurya
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Agents built on large language models (LLMs) can drive multi-step scientific workflows, but most let a generative model make every coordination decision. On high-performance computing (HPC) workflows this is slow, hard to audit, and puts compute spending in the hands of a model. We describe PoreScale, an agent for pore-scale analysis of X-ray micro-CT that splits coordination differently. Code works backward from...

### [ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications?](https://arxiv.org/abs/2612.33947)

- **Authors:** Deyao Hong, Yixuan Shi, Yuchun Chen, Jiayi Jiang, Chengxing Xie, Wenyi Li, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Coding agents have made substantial progress in bug fixing and feature development, yet their ability to independently build complete, real-world software remains insufficiently evaluated. Existing benchmarks either rely on predefined codebases and specifications, restrict black-box reconstruction to CLI tools, or evaluate isolated UI rendering rather than complete end-to-end workflows. To close this gap, we intro...

### [QMemBench: Benchmarking Query-Conditioned Agent Memory for Personalized E-Commerce](https://arxiv.org/abs/2612.33267v1)

- **Authors:** Jiaxuan Shen, Yupei Yang, Xuefeng Li, Huanhuan Li, Wenxia Li, Lin Yang, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, memory-systems, benchmark, evaluation, llm-agents
- **Abstract summary:** Agent memory is essential for personalized e-commerce agents to reuse user preferences and constraints across interactions. However, existing benchmarks primarily evaluate downstream responses or task outcomes, making it difficult to isolate the quality of the memory itself. We introduce QMemBench, a benchmark for d...

### [ReCo: Reactivating and Consolidating Skill Engrams for Continual Vision-Language-Action Learning](https://arxiv.org/abs/2612.30528)

- **Authors:** Xinyuan Yuan, Yangbo Feng, Wandong Zhang, Kailun Yang, Chen Zhao, Yukun Zuo
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory, Continual learning
- **Tags:** Agentic memory, Continual learning
- **Abstract summary:** A robot that learns continually should not only keep its skills but become a better learner with each one. We study this cumulative skill acquisition in continual vision-language-action (VLA) learning, with a few demonstrations per skill and no stored data. Modular learners avoid forgetting by freezing each skill in an adapter, but treat adapters as indivisible: new adapters trained from scratch ignore past knowle...

### [Self-Managing Agent Teams Achieve Collective Intelligence](https://arxiv.org/abs/2612.34628)

- **Authors:** Xinglang Zhang, Hang Li, Donglin Bai, Yiqiu Guo, Xueting Han, Jing Bai
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Teams of language model agents promise Collective Intelligence: achieving together what independent agents cannot at the same cost. For a team, intelligence lies as much in organizing the work as in doing it. Yet most multi-agent systems hand the work to the whole team but leave the organizing to a single mind: a designer who fixes roles, team size, or information flow in advance, or an orchestrator who decides fo...

### [Skill-$π$: Skill-Policy Co-Evolution for Self-Improving Multimodal Reasoning](https://arxiv.org/abs/2612.32245)

- **Authors:** Pingyi Miao, Xianlai Chen, Yunbo Wang, Yuxin Peng
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI, LLM training and reasoning
- **Tags:** Agentic AI, Agentic memory, LLM training and reasoning, Self-improving AI
- **Abstract summary:** Post-training with explicit reasoning trajectories is important for enhancing the reasoning capabilities of Multimodal Large Language Models (MLLMs). However, obtaining high-quality reasoning trajectories typically requires costly human annotation or supervision from stronger external models. To reduce this cost, self-improvement paradigms have emerged, enabling models to generate, verify, and learn from their own...

### [Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents](https://arxiv.org/abs/2612.34056v1)

- **Authors:** Jinying Xiao, Bin Ji, Xiaopeng Li, Jianling Li, Xiaodong Liu, Jun Ma, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** agent-memory, llm-agents, memory-systems, benchmark
- **Abstract summary:** Long-term LLM agents should recover and combine evidence distributed across extended interaction histories. Existing memory systems reduce storage and retrieval costs by grouping and compressing interaction histories. However, these operations can weaken cross topic associations and fail to preserve temporal or enti...

### [Weight-Space Programming Doesn't Replace Thinking, But It Can Decide When to Think: Steerable Activation Nudge Decoding](https://arxiv.org/abs/2612.35187)

- **Authors:** John T. Halloran
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Hybrid reasoning models, which may either answer directly or reason first, have become widely adopted, allowing a single model to trade inference cost for accuracy on demand. For such models, reasoning often significantly improves accuracy, yet may cost thousands of additional generated tokens per query. Recently, weight-space programming (WSP) has been shown to correct reasoning failures of hybrid models by direc...

### [Clicking the Past: When Screen History Misdirects Computer-Use Agents](https://arxiv.org/abs/2612.33907)

- **Authors:** Tianyu Ding, Jinxin Zhou, Luming Liang
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Computer-use agents (CUAs) are shifting from static screenshots to desktop video streams (e.g., OpenAI's Skydive). We uncover clicking the past: prepending screen history to the current frame pulls clicks toward where a moved target used to be. Discarding history hides targets with vanished cues, yet across 3B-397B open-weight models, clicking the past persists on settled screens and misdirects clicks in live web...

### [Concentrated Gradients Amplify Forgetting: Dominant-direction Projection for Continual Multimodal Learning](https://arxiv.org/abs/2612.32044)

- **Authors:** Chengxiang Huang, Haopeng Zhang, Yuzhe Han, Rui Dai, Kaikui Liu, Xiangxiang Chu, et al.
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Multimodal Large Language Models (MLLMs) trained on sequential tasks suffer from catastrophic forgetting. We study this problem in LoRA-based multimodal continual instruction tuning. By analyzing the diagonal Fisher information of LoRA parameters, we find that forgetting is amplified not merely by shared high-sensitivity parameters across tasks, but by the concentration of updates on those shared parameters, i.e.,...

### [Looping Can Improve LLM Self-Assessment](https://arxiv.org/abs/2612.36998v1)

- **Authors:** Shiyu Ni, Minghao Tang, Sunhao Dai, Jiafeng Guo, Keping Bi
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** Accurate self-assessment is essential for trustworthy large language models (LLMs), yet the models tend to be overconfident. While the extra computation involved in explicit reasoning can benefit self-assessment, the generated reasoning content may also interfere with it. Looped LLMs offer a way to increase reasonin...

### [OmegaLoop: Towards Scalable Deep Looping in Language Models](https://arxiv.org/abs/2612.35519)

- **Authors:** Jingbo Zhou, Huan Ma, Xinjiang Lu, Yihao Lv, Zhenghai Chen, Peixu Wang, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Looped Transformers increase the effective depth of large language models (LLMs) without adding parameters. Although prior work has shown promising results, loop depth (i.e., the number of iterations) has not yet proven to be a reliable and efficient scaling axis for LLMs. Controlled studies show that gains from additional loops diminish rapidly, whereas decoding latency grows roughly linearly with loop depth. For...

### [RealQ-Bench: Evaluating AI Agents on Core Tasks for Autonomous Quantum Laboratories](https://arxiv.org/abs/2612.34082)

- **Authors:** Xuanhe Zhou, Tianjie Hu, Xusheng Xu, Xiaoxiao Hu, Yukai Wu, Ding Wang, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** To run quantum experiments autonomously, AI agents must design circuits, adapt them to hardware constraints, and use noisy measurements to decide what to test next. Existing benchmarks rarely assess whether agents that excel at circuit design can also infer physical parameters from experimental data. We introduce RealQ-Bench, a benchmark of 20 quantum laboratory workflows spanning eight task families. The 7 simula...

### [Comparing AI Agents to Cybersecurity Professionals in Real-World Penetration Testing](https://arxiv.org/abs/2512.09882)

- **Authors:** Justin W. Lin, Eliot Krzysztof Jones, Donovan Julian Jasper, Ethan Jun-shen Ho, Anna Wu, Arnold Tianyi Yang, et al.
- **Date:** 2025-12-10
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We present the first comprehensive evaluation of AI agents against human cybersecurity professionals in a live enterprise environment. We evaluate ten cybersecurity professionals alongside six existing AI agents and ARTEMIS, our new agent scaffold, on a large university network consisting of ~8,000 hosts across 12 subnets. ARTEMIS is a multi-agent framework featuring dynamic prompt generation, arbitrary sub-agents...

### [Looking Is Not Using: Training-Free LLM Reranking via OV-Circuit Attribution](https://arxiv.org/abs/2612.34997)

- **Authors:** Yixuan Tang, Yi Yang
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Retrieved passages are relevant to a query when they provide the information needed to answer it. Existing training-free LLM rerankers estimate this relevance from query-key (QK) attention scores, assuming that passages receiving higher attention are more relevant. However, QK attention only reflects where the model looks and often favors passages that repeat query terms, whereas the information actually used to f...

### [Multi-Teacher On-Policy Distillation via Gated Meta-Learning](https://arxiv.org/abs/2612.32062)

- **Authors:** Xingyuan Hua, Sheng Yue, Ju Ren
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** Multi-teacher on-policy distillation (MOPD) consolidates multiple domain-specialized teachers into a single deployable student through dense on-policy supervision. Yet, we find that current methods easily suffer from a teacher-strengthening paradox---stronger teachers can yield a worse merged student---due to increasingly specialized reasoning patterns and the resulting loss of student-teacher overlap across domai...

### [SciDet-Bench: Benchmarking AI-Generated Text Detection in Academic Writing](https://arxiv.org/abs/2612.35160)

- **Authors:** Zhixin Cai, Zhangchi Feng, Yangyifei Luo, Yaowei Zheng, Shiqi Gao, Wenge Rong, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** In academic writing, researchers use large language models to draft new passages and revise existing prose. These diverse uses blur the boundary between human and AI writing, complicating the detection of AI-generated academic text. Despite extensive research on AI-generated text detection, existing evaluations offer limited insight into how different writing practices and subsequent revisions affect detectability...

### [Datum: A Simple yet Surprisingly Strong Baseline for Native Robot-Use Agents](https://arxiv.org/abs/2612.35146)

- **Authors:** Chubin Zhang, Zhibin Wang, He Zhu, Xingrui Yu, Yikai Zhao, Yuhan Chen, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** We study how to post-train open-weight vision-language models as native robot-use agents (RUAs) that generate text commands directly from images, robot state, and instructions. PEAR trained a 27B vision-language model using online reinforcement learning (RL) in simulation and demonstrated zero-shot transfer to real robots. However, when we applied the same approach to Qwen3.5-4B on LIBERO, the model succeeded in o...

### [Knowledge-Guided On-Policy Self Distillation for Medical MLLMs Continual Learning](https://arxiv.org/abs/2612.32340)

- **Authors:** Pingyi Miao, Xianlai Chen, Yunbo Wang, Wei Tan, Taixiang Li, Yuxin Peng
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Self-improving AI, Continual learning
- **Tags:** Continual learning, Self-improving AI
- **Abstract summary:** Medical multimodal large language models (MLLMs) need continuous adaptation to emerging clinical tasks while preserving previously acquired capabilities, yet collecting high-quality trajectories and designing explicit rewards remain difficult. On-policy self distillation (OPSD) enables continual learning by supervising the model on trajectories generated via its own evolving policy without complex reward design, b...

### [Stronger, Yet Not Better: Demystifying Self-Distillation Initialization](https://arxiv.org/abs/2612.31820)

- **Authors:** Leyao Wang, Rex Ying, Arman Cohan
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** On-policy self-distillation (OPSD) has emerged as a critical post-training paradigm for large language models (LLMs), providing token-level teacher supervision along the student's own rollouts. In this paper, we show that OPSD is highly sensitive to its initial checkpoint and the type of privilege information, which...

### [Where Thought Meets the World: Anatomy of Embodied Agent Harnesses](https://arxiv.org/abs/2612.33998v1)

- **Authors:** Runyang Xia, Ziyi Zhang, Zihan Zhang, Linan Yue, Huirui Xu, Can Xie, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (95/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** Agentic AI, agent-memory, llm-agents, memory-systems, memory-types
- **Abstract summary:** Foundation models, including language, vision-language, visuomotor, and world-action models, have substantially expanded the capabilities of robotic systems. However, translating conditional model predictions into reliable physical operation depends on the surrounding runtime system, which we refer to as the embodie...

### [Autonomous AI Agents: A Taxonomy and Definitions Perspective on Deep Artificial Intelligence](https://doi.org/10.5281/zenodo.25403684)

- **Authors:** T. Ricky Husny
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** This paper discusses autonomous artificial intelligence (AI) agents from a taxonomy and definitions perspective as a foundation of the 1,000 Scientific Dissertations on AI Program. Its central question is simple but often obscured in popular discourse: what is meant by an agent, what makes it autonomous, and how is the term *AI agent* to be distinguished from the *agentic AI* now in wide use. Resting on the classi...

### [Decision making in cancer treatment: from optimal control to reinforcement learning](https://arxiv.org/abs/2612.30557)

- **Authors:** Antonio Celani, Alberto Puliafito
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** The management of a cancer patient requires a sequence of decisions: which drugs to prescribe, at what dose, in what combination, and when to treat, withhold or monitor. These choices are made under uncertainty and unfold over timelines of months to years, with objectives that range from eradication to containment and surveillance. Such sequential decision problems under uncertainty over extended horizons, in whic...

### [Preserving Plasticity in Continual Robot Learning from Pixels with Stiefel-Constrained Optimization](https://arxiv.org/abs/2612.31800)

- **Authors:** Saket Tiwari, Yao Qin
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** A robotic agent that continually learns new tasks from pixel-based inputs must maintain the plasticity of deep neural networks that process high-dimensional observations. We show that existing methods based on regularizing neural network parameters to mitigate loss of plasticity remain insufficient in continual visual-control settings. We show that changing the optimizer from AdamW to Skewon (Solonko et al., 2026)...

### [When the Model Holds the Scalpel: Breaking and Locking LLM Alignment in Weight Space](https://arxiv.org/abs/2612.35476)

- **Authors:** Baiyang Dai, Yuanda Xu
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** Reinforcement learning can harden LLM safety against static, one-shot weight attacks, yet this barrier collapses when frontier models act as interactive Weight-Space Programmers (WSP), inspecting activations and rewriting neural weights via code without gradient descent. Inside an isolated sandbox with fixed query budgets, validation utility gates, and sealed held-out evaluation, external frontier editors dismantl...

### [Post-Adam Synaptic Metaplasticity and Zero-Raw-Data Generative Sleep for Continual Learning from MLPs to 4B Language Models](https://doi.org/10.5281/zenodo.25496389)

- **Authors:** Guilherme Amaro
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Continual learning, Foundational advances
- **Tags:** Continual learning, Foundational advances
- **Abstract summary:** Modern deep neural networks—from multilayer perceptrons and convolutional networks to overtrained multi-billion-parameter large language models (LLMs)—remain static learners: under sequential streams of novel tasks, standard optimizers such as AdamW suffer simultaneously from loss of plasticity and catastrophic forgetting. While continual-learning optimizers such as AdaUPGD show promise in narrow regimes, we prove...

### [A Recursive Self-Improving Harness for Training-Free Generalist Navigation](https://arxiv.org/abs/2612.34244v1)

- **Authors:** Zeyu Jiang, Yufei Zhang, Changqing Zhou, Changhao Chen
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** memory-types, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Generalist embodied navigation requires agents to adapt their behavior as task objectives, spatial contexts, and environmental conditions evolve. While recent agentic navigation methods leverage pretrained vision-language models (VLMs) for flexible reasoning, they remain largely task-specific and lack mechanisms for...

### [Intellect-4](https://arxiv.org/abs/2612.35428)

- **Authors:** Prime Intellect Team, Konstantin Ntounas, Mika Senghaas, Daniel Auras, Phi Nguyen, Fares Obeid, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** How well open-weight models handle long-running agentic work depends on co-designing post-training data, environments, agent harnesses, and reinforcement learning (RL) infrastructure. We present INTELLECT-4, a 284B-parameter Mixture-of-Experts model post-trained from DeepSeek-V4-Flash-Base on a single unified stack spanning data generation, supervised fine-tuning, asynchronous RL (1,130 steps, 9.5 days on 456 B200...

### [KiroLean: Lean-Checked Contracts for Context, Memory, and Tool Use in Agent Harnesses](https://arxiv.org/abs/2612.33911v1)

- **Authors:** Yaroslav Kharkov, Ferhat Erata, Behrooz Omidvar-Tehrani, Rajdeep Mukherjee
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Agentic harnesses can be modeled as interacting extended state machines that assemble context, maintain persistent memory, and coordinate tools and concurrent tasks. Coupled through events and shared state, these components determine what a model observes and which actions take effect. Checking their correctness con...

### [Knowledge-guided autonomous design and training of a unified architecture for fluorescence microscopy restoration](https://arxiv.org/abs/2612.34881v1)

- **Authors:** Xianrui Zeng, Haofan Huang, Yizheng Chen, Minghao Liu, Yirui Zang, Junrong Deng, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** memory-policy, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Learning-based restoration reveals subcellular structures obscured in fluorescence images acquired at low photon counts or limited spatial resolution. Designing and tuning networks across imaging conditions, however, requires optical expertise and extensive manual iteration. Here we present AutoFMIR, a multi-agent s...

### [Learning a Spatial Memory Codec for Video World Models](https://arxiv.org/abs/2612.36761v1)

- **Authors:** Maksym Aslianskyi, Kfir Aberman, Chaim Baskin, Or Patashnik
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Generative video world models are emerging as a foundation for interactive agents, simulators, and creative tools that synthesize visual trajectories through spatial environments. Scaling such models to long trajectories requires more than local temporal coherence: when a place is revisited, the model must recover v...

### [Long-Term Memory as a Database Workload: Foundations, Systems, and Research Frontiers](https://arxiv.org/abs/2612.36815v1)

- **Authors:** Yu Wang, Bowen Qin, Xinle Wu, Yao Lu, Jiaheng Lu
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Studies governed shared memory or persistent memory protocols for LLM agents.
- **Tags:** agent-memory, long-term-memory, memory-systems, llm-agents
- **Abstract summary:** Long-running AI agents and large language model (LLM) based systems require persistent, evolving memory that spans sessions and interactions over time. This tutorial proposes and reviews the current long-term memory systems as a workload for multiple database systems (i.e. polyglot persistence systems). In particula...

### [Pace Your Tokens: Efficient Embodied Search in Open-world Indoor Scenes](https://arxiv.org/abs/2612.35894v1)

- **Authors:** Maria Taktasheva, Lily Goli, Andrea Tagliasacchi, Niloy J. Mitra
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Embodied search in unknown environments requires agents to reason about where a target is likely to be under partial observability and limited resources. Vision-language models (VLMs) supply this reasoning zero-shot, yet each decision incurs a model call whose cost grows with the evidence the agent must retain acros...

### [Which Memories Are Worth Consolidating? Selective Memory Consolidation for Language Model Agents](https://arxiv.org/abs/2612.33999v1)

- **Authors:** Yurui Chang, Zhengyuan Shen, Han Xie, Yunyi Zhang, Soumya Sanyal, Zheng Qi, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** llm-agents, memory-policy, agent-memory, memory-systems
- **Abstract summary:** External memories enable large language model agents to reuse prior experience, improve exploration, and solve complex interactive tasks more effectively. However, relying on external memory makes agent performance dependent on retrieving appropriate memories, while noisy or conflicting guidance may lead to incorrec...

### [PostTrainBench-Pro: How Well Can AI Agents Post-Train Domain-Level Capabilities under Controlled Compute?](https://arxiv.org/abs/2612.33171)

- **Authors:** Zhengxiang Cheng, Ruixuan Jia, Yuanning Feng, Yongchao Chen
- **Date:** 2026-12-20
- **Source:** huggingface
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** AI agents are increasingly used to post-train models, yet existing benchmarks optimize one benchmark per run, measure compute in wall-clock time, and detect contamination only after training. We introduce PostTrainBench-Pro, which evaluates whether agents can improve a model's capabilities in a domain under controlled compute. PostTrainBench-Pro covers three domains, Math, Code, and Tool-use, each evaluated on a b...

### [TAGGRAPH v2: Hierarchical 5W Filtering for Auditable Agent Memory Retrieval](https://arxiv.org/abs/2612.36145v1)

- **Authors:** Yu-Shu Chen, Yu-Jung Liang, Pengtao Xie
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, llm-agents, memory-policy, benchmark, evaluation
- **Abstract summary:** LLM agents must deliver relevant evidence from growing interaction histories within limited reader contexts. Preserved interactions can still be excluded during retrieval and context selection. TagGraph preserves source interactions and indexes them with grounded hierarchical Who, What, When, Where, Why, and Extra t...

### [DNPMorph: Direct Noise-Path Optimization for Smooth and Consistent Diffusion Morphing](https://arxiv.org/abs/2612.33102v1)

- **Authors:** Harel Mendelman, Or Ronai, Ronen Talmon, Tomer Michaeli
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (86/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Text-to-image diffusion models possess vast knowledge of our visual world, however unlocking this prior for the task of image morphing remains a significant challenge. Here, we introduce DNPMorph, a diffusion-based morphing method that utilizes a pretrained diffusion model and, unlike existing methods, directly opti...

### [CoSiT: Construct, Simulate, and Transfer for Real-to-Sim-to-Real Robot Manipulation](https://arxiv.org/abs/2612.34071)

- **Authors:** Yongwei Chen, Zexin He, Zhi Hou, Xingang Pan
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Real-world trial and error is costly, limiting opportunities for robots to acquire experience. We present CoSiT, a real-to-sim-to-real framework in which an agent policy evolves through varied simulated trials and uses the resulting trial record to act on the real robot. At the core of CoSiT is a simulation system that combines physical fidelity with photorealistic rendering. A vision-language agent writes code to...

### [Local or Unbranded: Two Substitutable Signals That Defeat Refusal in Autonomous AI Coding Agents](https://doi.org/10.5281/zenodo.25493752)

- **Authors:** Jeongmin Lim
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous AI coding agents are increasingly equipped with shell and network tools that let them interact directly with live systems. To remain safe, these agents refuse to attack production targets while still assisting with authorized security testing and Capture-the-Flag (CTF) exercises. This decision is made from the agent's perceived context rather than from any ground-truth property of the target. We ask whi...

### [Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation](https://arxiv.org/abs/2612.36522v1)

- **Authors:** Linhao Zhong, Huanyi Zheng, Liyang Li, Xuehao Wang, Duochao Shi, Haokai Zhang, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** On-policy distillation (OPD) has attracted wide attention in large language model post-training, particularly in industry, where multi-teacher on-policy distillation (MOPD) consolidates domain-specialized teachers into one student. However, academic research lags behind industrial practice. Most OPD studies consider...

### [What Language Models Forget When They Train on Themselves](https://arxiv.org/abs/2612.31826)

- **Authors:** Carlo Metta
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** When language models are trained repeatedly on outputs generated by earlier models, responses with low probability can be lost through sampling. The resulting decline in diversity is one form of model collapse and can occur even when aggregate performance remains stable. We propose \emph{distillation with residual v...

### [Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation](https://arxiv.org/abs/2612.34622)

- **Authors:** HyWorld Team
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (80/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We introduce Hy-World 3, a multimodal world model that systematically advances Hy-World 2 toward high-resolution, large-scale, and editable 3D world generation. Generating such worlds requires connecting visual synthesis, faithful spatial representations, and goal-directed manipulation. Hy-World 3 brings these capabilities together through three complementary modules: generator, reconstructor, and composer. The ge...

### [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](https://arxiv.org/abs/2612.34300)

- **Authors:** Mingming Ha, Jianxi Feng, Linxun Chen, Lei Liang, Guanchen Wang, Zhaojie Liu, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (79/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Ranking models in recommender systems have long been developed along two major directions: feature interaction and sequence modeling. However, they have largely developed independently. This separation makes their joint optimization difficult. The feature interaction module cannot directly perceive the sequence modeling process. Meanwhile, the preceding sequence modeling module may not align with the subsequent fe...

### [Getting It Right, Under Constraint: Evaluating and Improving LLM Creativity](https://arxiv.org/abs/2612.35267)

- **Authors:** Zahra Dehghanighobadi, Kilian Rueß, Jarno Tuominen, Steffen Eger, Christoph Hertrich, Yuki M. Asano
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (76/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** One psychological account defines creativity as constrained problem solving, shaped by five situational factors: pressure, pleasure, opportunity, prototypes (earlier works to imitate and transform), and helpers. Current creativity benchmarks for large language models (LLMs) vary none of these factors. Their evaluation either scores correctness with the conventional route open or closes it without comparing against...

### [HistoDelta: Forecasting Serial Histology by Learning Only What Changes](https://arxiv.org/abs/2612.31846)

- **Authors:** Yu-Fan Lin, Chia-Yen Lee, Yixiang Wang, Chih-Chung Hsu, Yi-Chen Yeh, Lalit K. Mestha, et al.
- **Date:** 2026-12-19
- **Source:** huggingface
- **Relevance:** relevant (75/100)
- **Reason:** Topic classifier with public attention: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Pathologists cut serial sections for extra stains and deeper levels, yet each costly section stays unknown until it is cut and stained. A world model that forecasts, from the current section, how the next one changes could preview it before cutting. However, registered serial sections are scarce, which limits the training of such a model. Directly training an image generator on these few pairs raises two problems:...

### [LLScenes: A Dataset of High-Fidelity 3D Scenes Modeled Agentically from Real-World Scans](https://arxiv.org/abs/2612.34577)

- **Authors:** Yuheng Liu, Yuelin Xin, Baihan Yang, Chen Wang, Xin Lin, Tiexin Li, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (73/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We present LLScenes, a collection of editable 3D scenes reconstructed from images of real environments. The models reproduce the captured views and provide a starting point for physical simulation. The first release includes 1,000 outdoor scenes from DL3DV and 1,000 indoor scenes from ScanNet++. For each scene, a coding agent estimates the layout from multiple views and writes Python code to construct the geometry...

### [StrideKV: Accelerating Batched Long-Context Decoding via Periodic Reuse of Retrieved KV Cache](https://arxiv.org/abs/2612.35527)

- **Authors:** Bin Xiao, Yuanhao Guo, Li Yuan, Yonghong Tian, Weihao Yu
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (66/100)
- **Reason:** Topic classifier with public attention: Agentic memory, Foundational advances
- **Tags:** Agentic memory, Foundational advances
- **Abstract summary:** Query-aware KV cache retrieval enables long-context inference by keeping the full KV cache in CPU memory and maintaining a small GPU-resident working set per query, yet repeated selection and loading can dominate decoding time--up to 77.1% of the critical path at 60K context. We study how often retrieval is needed in synchronous batched decoding. Adaptive reuse reuses a working set and triggers a correction only w...

### [Sys0.5: Decoupling Action Generation from Physical Execution for Dexterous Manipulation](https://arxiv.org/abs/2612.19876)

- **Authors:** Junqi Yang, Dongping Chen
- **Date:** 2026-12-12
- **Source:** huggingface
- **Relevance:** relevant (65/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Remote robot APIs can bring general-purpose foundation models to robots with modest onboard compute, but their responses are long and variable, with a median response time of 845 ms in one measured configuration. This timing mismatch is especially consequential in contact-rich dexterous manipulation, where fingertip support and friction can shift within tens of milliseconds, potentially causing an object to slip b...

### [Quantifying Claim Smoothing by LLM Research Agents](https://arxiv.org/abs/2610.35793v1)

- **Authors:** Tiasa Singha Roy, Manya Wadhwa, Greg Durrett
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Deep research, or any use of large language models (LLMs) to read a large document collection and produce insights, requires synthesizing information from different sources. In this work, we find that LLMs produce long-form research reports that read as confident syntheses but which fail to accurately reflect the un...

### [RubricAtlas: Mining Type-Level Rubrics from Expert Reports to Evaluate Deep Research Agents](https://arxiv.org/abs/2610.36878v1)

- **Authors:** Delin Wang, Sinuo Wang, Rui Sun, Beidi Luan, Qiming Shi, Jing Li, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Deep research agents conduct multi-step Web searches and synthesise retrieved information into analytical reports. Evaluating these outputs requires checking which analyses they deliver, beyond the presence of relevant facts. Query-specific binary rubrics make individual requirements explicit, but task-level checkli...

### [BehaviorMem: Building and Evaluating User Memory from Real-World E-Commerce Behavior Streams](https://arxiv.org/abs/2610.34790v1)

- **Authors:** Sizhe Wang, Xinghao Fang, Rui Qiu, Zhenjia Ma, Dagui Chen, Kun Kuang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (26/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** benchmark, evaluation
- **Abstract summary:** User memory helps personalized systems build on their understanding of users over time. In e-commerce, users convey their preferences and needs through both explicit language and implicit interactions with products. We study memory built from logs of these interactions, examining how it can \emph{remember} concrete...

### [BehaviorMem: Building and Evaluating User Memory from Real-World E-Commerce Behavior Streams](https://arxiv.org/abs/2610.34790v1)

- **Authors:** Sizhe Wang, Xinghao Fang, Rui Qiu, Zhenjia Ma, Dagui Chen, Kun Kuang, et al.
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (26/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** benchmark, evaluation
- **Abstract summary:** User memory helps personalized systems build on their understanding of users over time. In e-commerce, users convey their preferences and needs through both explicit language and implicit interactions with products. We study memory built from logs of these interactions, examining how it can \emph{remember} concrete evidence and established interests, and use that evidence to \emph{infer} underlying needs and prefe...

### [A Harness Reducing over-Defensive Writing in Agents by Isolating Objections](https://arxiv.org/abs/2610.36717v1)

- **Authors:** Xiaochen Chang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** When expanding a report, writing with agents may introduce a stronger claim than the article makes and then disclaim it. This is called over-defensive writing. We assume that this is because the agent is writing for responding to an adversarial AI reviewer, instead of a human reader. The defensive context may also i...

### [A Quantitative Approach to Asch Conformity in Frontier Large Language Models](https://arxiv.org/abs/2610.36668v1)

- **Authors:** Senthil Rajasekaran, Stylianos Loukas Vasileiou
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The Asch conformity experiment has recently gained considerable attention as a way of measuring conformity in large language models (LLMs). While previous studies have focused on demonstrating conformity in LLMs, our work adds a further quantitative layer to this approach. Instead of sampling a frontier LLM on a sui...

### [A Unified Arena for LLM Agents across Diverse Eurogame](https://arxiv.org/abs/2610.35773v2)

- **Authors:** Fengrui Zhang, Xiang Li, Ruomeng Ding, Jiayi Yuan, Yuchen Huang, Zhaoyang Han, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Interactive environments offer a practical way to evaluate large language model (LLM) agents, and competitive games extend this evaluation to decisions shaped by competing goals and other agents' choices. Yet existing evaluations confined to individual games or execution frameworks leave unclear which competitive advantages persist across settings. We introduce DECE (Diverse Eurogame Competitive Environments), a u...

### [Action-Value Calibration via Continuation Sharing for Long-Horizon Agentic Reinforcement Learning](https://arxiv.org/abs/2610.37195v2)

- **Authors:** Yingjian Chen, Lang Zhou, Panbo He, Zixin Zhao, Pingfan Li, Weishi Zheng, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning for long-horizon agents relies on feedback from sequences of interactions, making credit assignment to individual actions difficult. Existing methods such as GiGPO compare actions at shared states to compute relative advantages, but estimate each action's value from a single sampled continuation. The resulting local credit remains sensitive to decisions made later in the trajectory. To addre...

### [ActiViM: From Visual Compression to Active Memory for Long-Horizon Agents](https://arxiv.org/abs/2612.18158v2)

- **Authors:** Jinyu Li, Chenhao Hu, Hao Fang, Longhui Zhang, Bin Chen, Shu-Tao Xia
- **Date:** 2026-12-11
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon agents need to retain evidence from earlier interactions for later decisions while limiting the cost of repeatedly processing their growing history. Optical memory offers a compact visual representation of this history, but existing pipelines rely on prescribed compression schedules. We introduce ActiViM, an active visual-memory framework that aligns memory use with task progress. ActiViM retains summ...

### [Agent-Reflex: Teaching Language Agents to Act Reflectively](https://arxiv.org/abs/2610.17953v2)

- **Authors:** Guanting Dong, Xinyu Yang, Jiajie Jin, Yuyang Hu, Xiaoshuai Song, Yifei Chen, et al.
- **Date:** 2026-10-13
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models have evolved from single-turn chatbots into interactive agents capable of long-horizon reasoning. In real deployments, MCP tool services can return noisy feedback and users may intervene to correct the agent, but existing methods provide limited supervision for reflection learning and failure recovery. To bridge this gap, we propose Agent-Reflex, a general training framework for incentivizing...

### [Agent-Reflex: Teaching Language Agents to Act Reflectively](https://arxiv.org/abs/2610.17953v2)

- **Authors:** Guanting Dong, Xinyu Yang, Jiajie Jin, Yuyang Hu, Xiaoshuai Song, Yifei Chen, et al.
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models have evolved from single-turn chatbots into interactive agents capable of long-horizon reasoning. In real deployments, MCP tool services can return noisy feedback and users may intervene to correct the agent, but existing methods provide limited supervision for reflection learning and failure recovery. To bridge this gap, we propose Agent-Reflex, a general training framework for incentivizing...

### [Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595v3)

- **Authors:** Per Kristian Lehre
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLMs now prove hard theorems in Lean. Can they also design algorithms and prove their correctness and efficiency? LLM-guided design of optimisation heuristics (such as AlphaEvolve) is purely empirical. Automated theorem provers with LLMs prove given statements. So far, there has been little evidence that LLMs can do both: design an algorithm and guarantee its efficiency by a mathematical proof. We present a staged...

### [AIPC: Evidence-Guided Agent Workflows for PyTorch Project Deployment](https://arxiv.org/abs/2610.34890v1)

- **Authors:** Zhanwei Wu, Jianhao Su, Brian Zhang, ShengTing Huang, Weidong Feng, Gang Liu, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Deploying and optimizing a PyTorch inference project on a dedicated accelerator, especially an on-device NPU, requires more than using a framework device API as with CUDA. The project must be converted into hardware-runtime artifacts and adapted to the target toolchain and application interface. Differences in model...

### [AnthroDial: Benchmarking LLM Anthropomorphism in Autonomous Social Interaction](https://arxiv.org/abs/2609.37853v2)

- **Authors:** Siyu Song, Xi Chen, Wentao Liu, Biao Yuan, Yu Zhang, Zhou Zhuotong, et al.
- **Date:** 2026-09-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) are increasingly deployed as social agents, yet credible human-like interaction requires more than fluent responses or persona consistency. Agents must autonomously decide whether, when, and how to communicate while adapting to evolving contexts, goals, and relationships. Existing research, however, lacks a unified approach to enabling, evaluating, and improving such capabilities in co...

### [Ask Before You Answer: A Question-Driven Evidence Reasoning Architecture (QERA) for In-Context Learning](https://arxiv.org/abs/2610.35083v2)

- **Authors:** Jinhu Qi, Minda Hu, Wentao Zhang, Zixing Song, Irwin King
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI assistants are increasingly asked to reason over a user's own web traces: group chats, community threads, activity logs and revision histories. On CL-bench Life, a benchmark of such real-life context learning, frontier LLMs solve fewer than one task in five. We find that the request is not the specification: over 80% of the benchmark's rubrics share less than 60% of their content words with the final request, a...

### [AskGLP1: A Knowledge Graph LLM Agent for Exploring GLP-1 Experience from Online Patient Narratives](https://arxiv.org/abs/2610.34987v1)

- **Authors:** Zhaoqian Xue, Anay Somani, Siddhartha Singh, Junting Mu, Zhongyin Wang, Haozheng Liu, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** GLP-1 medications are increasingly used for weight management, and many people share their experiences online. These narratives show why people take the drugs and what they experience, but they remain unstructured and disconnected from formal pharmacovigilance. We therefore present AskGLP1, a system that transforms...

### [Auto-Research Arena: Benchmarking and Advancing Auto-Research in Language Modeling](https://arxiv.org/abs/2610.35866v2)

- **Authors:** Xi Chen, Chongjian Ge, Yiran Xu, Yiqun Mei, Henrik I. Christensen, Hao Tan, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** As autonomous research systems become more capable, benchmarks must both evaluate their performance and support meaningful research progress. We introduce Auto-Research Arena, a multi-target benchmark for evaluating autonomous research systems and discovering ideas in language modeling. Arena supports diverse research objectives within a shared experimental environment by separating admissibility from improvement:...

### [AutoRef: Harness Optimization for Agentic Multi-Reference Image Generation](https://arxiv.org/abs/2609.35530v2)

- **Authors:** Yuta Oshima, Ku Onoda, Yusuke Iwasawa, Masahiro Suzuki, Yutaka Matsuo, Hiroki Furuta
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent image generation models can take multiple reference images as input and combine them into a new image. However, multi-reference image generation remains challenging: models may omit or duplicate subjects from the references, or produce images in which multiple subjects appear unnaturally copied and pasted. Recent work has proposed image generation agents that combine image generation models, reasoning model...

### [Bayes-Adaptive MDPs for Rollout Allocation to Enhance GRPO Training](https://arxiv.org/abs/2610.37429v1)

- **Authors:** Faeze Moradi Kalarde, Armin Toroghi, Nam Ho Koh, Doo Hwan Hwang, Seungjin Kim, Kee-Eung Kim, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Group Relative Policy Optimization (GRPO) has demonstrated strong performance in LLM post-training. However, it allocates a uniform rollout budget to every training question, ignoring variations in question difficulty. As a result, highly difficult questions may receive too few rollouts to generate informative posit...

### [Belief-Conditioned Multi-Agent Actor Critic for Decentralized LLM Collaboration](https://arxiv.org/abs/2610.35398v1)

- **Authors:** Tianle Chen, Shuo Liu, Christopher Amato
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent work has explored optimizing LLM collaboration through Multi-Agent Reinforcement Learning (MARL), but many approaches still rely on predefined workflows, limiting efficiency and scalability. Decentralized LLM collaboration is challenging because agents execute independently with limited communication, share a...

### [Benchmarking Coding Agents under Evolving Requirements](https://arxiv.org/abs/2610.35488v2)

- **Authors:** Jia Feng, Alyssa Wu, Cuiyun Gao, Yunlong Wang, Songyuanyi Lu, Zhichao Hu
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Software development with coding agents often begins with a rough request that users refine after trying the implementation. Final correctness alone does not capture the repeated guidance this process requires. We introduce FeatureLoop, a benchmark of 61 human-reviewed tasks from 34 repositories across five primary programming languages and seven software forms. Each task follows one development goal in a persiste...

### [Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements](https://arxiv.org/abs/2610.36584v1)

- **Authors:** Binhang Qi, Yiming Liu, Yun Lin, Yangjie Zhou, Hailong Sun, Jin Song Dong
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** As large language model agents increasingly compile natural-language requirements into repository-level code, requirement-to-test generation grows in importance to provide validation constraints (or harness) to guide code generation. Yet it remains unclear whether current agents can generate tests that validate the...

### [Benchmarking Task Takeover Across Agent Handoffs](https://arxiv.org/abs/2610.36523v1)

- **Authors:** Wenyuan Li, Guang Li, Dongyuan Li, Keisuke Maeda, Takahiro Ogawa, Miki Haseyama
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** As agents collaborate on longer tasks, responsibility may pass between models before the work is complete. The receiving model must build on prior decisions, observations, and actions while addressing the remaining requirements. Evaluating this transition requires connecting the information preserved at handoff to h...

### [Beyond Federated Learning: Decentralized Agentic Systems for Self-Evolving Clinical Intelligence](https://arxiv.org/abs/2610.35453v1)

- **Authors:** Haoyuan Li, Mathias Funk, Aaqib Saeed
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Clinical expertise is inherently distributed: it resides not in any single dataset or institution but in the accumulated reasoning experiences of thousands of clinicians navigating diverse patient populations, resource constraints, and evolving treatment protocols. Yet current approaches to scaling medical AI, from...

### [Beyond QASecClaw: Agent Scaling, Verifier Feedback, and Evidence Reliability in Software Assurance](https://arxiv.org/abs/2610.36947v1)

- **Authors:** S M Abdulla Al Mamun, Akif Islam, Mohd. Ruhul Ameen
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Can additional specialist language-model contexts improve software assurance when deterministic tool evidence is already available? We study this question through five experiments spanning authored Java warning controls, OWASP Benchmark assessment, Defects4J test generation, SV-COMP assertion verdicts, and deliberat...

### [Blindfold: Keeping the Audit Coin Secret from LLM Agents](https://arxiv.org/abs/2610.37055v1)

- **Authors:** Wei Zhu, Meiyun Zuo, Huiping Sun
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Audit-based certification bounds the violation rate of an LLM agent by auditing a random fraction $\varepsilon$ of actions and reweighting the audited labels; its validity is meant to rest only on the defender's audit coin. We show that it also rests on a confidentiality property: the coin must not interfere with th...

### [CalibForge: Adversarial Solver Calibration for Scaling Learnable Terminal Tasks](https://arxiv.org/abs/2608.06352v3)

- **Authors:** Fanzhe Meng, Guoxin Chen, Jiale Zhao, Shuang Sun, Yuzhi Lin, Wayne Xin Zhao, et al.
- **Date:** 2026-08-06
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Training terminal agents requires executable and verifiable tasks that are not merely solvable, but appropriately challenging for learning. Executable validation establishes feasibility, yet does not reveal how a task behaves relative to a given solver setting. In this paper, we present CalibForge, an autonomous terminal-task synthesis system that uses verified solver behavior to revise candidate tasks through adv...

### [Can LLM Agents Communicate Without Autoregression? Thought Blocks for Latent Multi-Agent Collaboration](https://arxiv.org/abs/2610.23056v2)

- **Authors:** Zhenhan Guan, Xiaolong Liu, Hengwei Ye, Zheng Tian
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM-based multi-agent systems typically communicate through text, incurring repeated generation and re-encoding costs. Latent communication removes explicit verbalization, but constructing a latent message may still require a sequential latent trajectory. We therefore distinguish message representation from message construction and ask: can an agent directly construct a useful continuation state without executing...

### [Can LLMs Reliably Grade Olympiad Proofs? A Study of Mathematical Verification with LLMs](https://arxiv.org/abs/2610.36767v1)

- **Authors:** Azim Ospanov, Zijin Feng, Ding Ding, Chengwu Liu, Haoli Bai, Jiacheng Sun, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) have made remarkable progress on solving competition-level mathematics, yet their ability to verify natural-language mathematical proofs remains relatively underexplored. This gap is especially pronounced for Olympiad-level proofs, which require meticulous assessment of each claim in a l...

### [Can LLMs Uncover Hidden Physical Laws through Free Exploration?](https://arxiv.org/abs/2610.37649v1)

- **Authors:** Zhen Yang, Wen Wang, Xander Xu, Ying-Cong Chen
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Scientific discovery often begins with an unexpected observation that prompts a new research question. In a world with altered physical laws, can large language models (LLMs) notice unexpected behavior, such as heavier objects falling more slowly, and discover the law through experiments without being told what to i...

### [Causal Localization of Evidence Effects in Transformers](https://arxiv.org/abs/2610.36524v1)

- **Authors:** Jipeng Li, Pramod Khargonekar, Yanning Shen
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Can controlled symbolic inputs reveal attention heads that influence a language model's decisions from natural language evidence? We introduce controlled evidence aggregation (CEA), which varies the counts and order of two symbols in otherwise fixed prompts and measures changes in a frozen Transformer's preference b...

### [Clearing the FoG: Training KG Agents to Retrieve the Evidence Behind Their Answers](https://arxiv.org/abs/2610.37405v1)

- **Authors:** Zongyuan Sun, Shuai Zhao, Yingjun Du, Ke Shu, Ziyue Zhu, Haoran Luo
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language models (LLMs) can answer many factual questions correctly, but a correct answer is not necessarily a supported one. For an LLM agent, a knowledge graph (KG) plays two roles: as a source of answers, it supplies facts that the model lacks; as a source of evidence, it supplies the supporting triples that...

### [ClinVerse: A Realistic Multi-Agent Diagnostic Environment for Training and Evaluating Medical Agents](https://arxiv.org/abs/2610.34878v1)

- **Authors:** Sirry Chen, Fangke Chen, Xuanwen Ding, Wei Chen, Zhongyu Wei
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Disease diagnosis is a key application of large language model (LLM) agents in healthcare. However, existing medical agents are primarily trained and evaluated with static question-answering data, providing limited opportunities to learn active information acquisition, examination decision-making, and dynamic clinic...

### [Co-Design Bench: Multimodal Collaborative Coding Evaluation for Agentic Models](https://arxiv.org/abs/2610.35138v2)

- **Authors:** Xilin Wei, Shengyuan Ding, Xinyu Fang, Tiancheng Gu, Yuchi Wang, Zhixun Li, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Real users ask coding agents to revise existing applications, yet seemingly correct revisions can still leave their requirements unmet. We introduce Co-Design Bench, a reference-free benchmark of 273 application-revision tasks curated from 37,463 deduplicated queries across 26,314 real user coding sessions. Task selection favors difficult, verifiable requests with historical failure signals, including user reformu...

### [Collective Dynamics of Self-Reinforcement: How Cross-Task Coupling Drives Policy Collapse in Unsupervised RLVR](https://arxiv.org/abs/2610.37553v1)

- **Authors:** Peize Ding
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Label-free reinforcement learning with verifiable rewards (RLVR) rewards a language model for agreeing with its own majority vote. It improves reasoning at first but eventually collapses: the self-assessed reward goes to one while accuracy falls, often until the model gives the same answer to every problem. The coll...

### [Collective Emergent Alignment: Measuring and Amplifying Interaction-Induced Reasoning Alignment in Multi-Agent LLMs](https://arxiv.org/abs/2610.34836v1)

- **Authors:** Boxuan Wang, Zhuoyun Li, Sarvapali D. Ramchurn, Xiaowei Huang, Yi Dong
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent large language model (LLM) systems can exhibit emergent behaviors through interaction, yet whether a similar phenomenon exists for reasoning alignment remains largely unexplored. We study whether agent interaction produces additional reference-grounded reasoning alignment beyond matched individual self-r...

### [Concordat: Typed Sessions for LLM Agents](https://arxiv.org/abs/2610.37461v2)

- **Authors:** Milad Sikaroudi
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Agents built on large language models are increasingly allowed to take consequential actions: cancelling bookings, issuing refunds, changing accounts. The rules that govern those actions, such as "obtain the customer's explicit confirmation before changing anything", are usually stated in the prompt and followed only as reliably as the model chooses to follow them. We present Concordat, a Python library that treat...

### [Constrained Decoding: Harmful or Beneficial? Revisiting Its Impact on LLM Performance](https://arxiv.org/abs/2610.35328v2)

- **Authors:** Ngoc Trinh Hung Nguyen, Alonso Silva, Armen Aghasaryan, Mehwish Alam
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Constrained decoding guarantees that Large Language Models (LLMs) produce outputs conforming to predefined formats, but is often assumed to inherently degrade reasoning. We examine this assumption through a taxonomy of three constraint types: \emph{format constraints}, which enforce output structure; \emph{validity constraints}, which mask invalid answer; and \emph{reasoning constraints}, which restrict reasoning...

### [CoSA: The Conflict of Skills Attack in Real-World LLM Agent Ecosystems](https://arxiv.org/abs/2610.35082v1)

- **Authors:** Yujia Zheng, Tianhao Li, Shangzhi Xu, Yuekai Huang, Ziyou Jiang, Zhaoyang Li, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Agent Skills allow LLM agents to combine reusable capabilities, but checking each Skill in isolation cannot rule out policy violations when they are composed. We term such failures Conflict of Skills (CoS): artifacts or assessment signals produced for one purpose may be reused downstream without preserving the restr...

### [DialogMem: Evaluating Dialogue-Grounded Embodied Memory in 3D Environments](https://arxiv.org/abs/2610.24767v2)

- **Authors:** SeongJun Jeong, Junghyun Kim, Gi-Cheon Kang, Byoung-Tak Zhang
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Embodied agents in human-centered environments require memory that integrates what they observe with what humans tell them over time. However, existing embodied memories are built primarily from visual experience, leaving open how dialogue with humans can be grounded in the objects encountered throughout that experience. We introduce DialogMem, a two-phase benchmark in which agents build memory from time-aligned s...

### [Does LLM Pre-Training Typically Occur at the Edge of Stability?](https://arxiv.org/abs/2610.36778v1)

- **Authors:** Yuhang Cai, Haodong Wen, Haofeng Huang, Deyi Liu, Yiyuan Ma, Kaifeng Lyu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Quadratic approximations provide a common lens for studying neural network optimization, but recent evidence challenges their predictive validity. In full-batch gradient descent with learning rate (LR) $η$, Cohen et al. (2021) observed the Edge of Stability (EoS), where the largest Hessian eigenvalue concentrates ne...

### [Does Your Generalist Skill Optimizer Really Incentivize Agentic Tasks? Rethinking Skill Optimization via Bipartite Attribution](https://arxiv.org/abs/2610.37201v1)

- **Authors:** Jiawei Zhou, Bo Peng, Yuxuan Huang, Ming Zhang, Youbang Sun, Xiang Wang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Skill optimizers adapt an agent to long-horizon tasks, such as repairing a terminal environment, by rewriting its skill, a natural-language procedure in its context, and keeping the edits that raise success on a small dev set. On such tasks success is noisy, so a gain on a small dev set does not show that an edit he...

### [Dream-COP: Guiding Algorithm Discovery for Combinatorial Optimization Problems in an Experience World](https://arxiv.org/abs/2610.36618v1)

- **Authors:** Kuan Xu, Jianming Wang, Ni Zhang, Yaoxin Wu, Yong Wang, Zhiguang Cao
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) enable algorithm discovery for combinatorial optimization problems (COPs) through iterative program generation and evaluation. A central challenge is how to organize search to discover better algorithms within a limited budget. Our key insight is that past search trajectories and their r...

### [DUCTILE: Agentic LLM Orchestration of Engineering Analysis in Product Development Practice](https://arxiv.org/abs/2603.10249v3)

- **Authors:** Alejandro Pradas-Gomez, Arindam Brahma, Ola Isaksson
- **Date:** 2026-07-08
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Engineering analysis automation in product development relies on rigid interfaces between tools, data formats and documented processes. When these interfaces change, as they routinely do as the product evolves in the engineering ecosystem, the automation support breaks. This paper presents a DUCTILE (Delegated, User-supervised Coordination of Tool- and document-Integrated LLM-Enabled) agentic orchestration, an app...

### [Dynamic Minimax Regret Optimization for Robust LLM Post-Training](https://arxiv.org/abs/2610.06329v2)

- **Authors:** Chengbo Zang, Haoyu Dong, Mehmet Kerem Turkcan, Gil Zussman, Zoran Kostic, Javad Ghaderi
- **Date:** 2026-10-05
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern LLM training increasingly relies on heterogeneous data sources spanning different domains, tasks, preference distributions, and difficulty levels. We study dynamic minimax regret for group-distributionally robust LLM post-training under instantaneous mini-batch-only bandit feedback. The framework views the training as a two-player sampler-optimizer process: a sampler adaptively selects among data sources us...

### [Entropy Pacing Policy Optimization for Multi-Task Agentic Reinforcement Learning](https://arxiv.org/abs/2607.07178v2)

- **Authors:** Zetian Hu, Shunyu Liu, Junjie Zhang, Yongcheng Jing, Ting-En Lin, Yongbin Li, et al.
- **Date:** 2026-07-08
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent breakthroughs of Reinforcement Learning (RL) have highlighted its potential for complex agentic Large Language Model (LLM) tasks. However, existing efforts largely focus on single-task settings, whereas real-world deployment necessitates a generalist agent capable of solving multiple tasks simultaneously. In this work, we identify a critical yet underexplored phenomenon in multi-task agentic RL: different t...

### [Evaluating and improving AI agents for sequencing protocol understanding](https://arxiv.org/abs/2610.37851v1)

- **Authors:** Chi-Lam Poon, Michael Goneos, Zezheng Song, Xi Chen
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Existing scientific-agent benchmarks rarely evaluate whether agents can reconstruct the exact molecular structures and generation workflows specified by sequencing protocols, a capability critical for analyzing customized sequencing assays. We introduce LibStructBench, a document-grounded benchmark for reconstructing sequencing-library structures and molecular workflows. Our experiments show that frontier agents o...

### [Evolve on Graph: Self-Evolving Knowledge Graph Reasoning without Question Annotations](https://arxiv.org/abs/2610.35598v1)

- **Authors:** Zongyuan Sun, Shuai Zhao, Ke Shu, Ziyue Zhu, Shangyang Wu, Yuanlin Lin, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Knowledge graphs (KGs) provide reliable external knowledge for multi-hop factual reasoning with large language models (LLMs), yet most KGs in real-world domains such as finance and industry lack question--answer (QA) annotations. Without such annotations, existing methods struggle to improve LLM graph reasoning: tra...

### [Fake News, Real Crashes: Information Injection Attacks on LLM Financial Trading Agents](https://arxiv.org/abs/2610.26438v2)

- **Authors:** Mengxiao Wang, Nitesh Saxena
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents now trade real capital using news as evidence, yet they cannot reliably tell fabricated headlines from real news. Because they read the same feeds under near-identical policies, a single fabricated post can push them into the same trade at the same moment. We present a systematic attack benchmark for information injection against LLM trading agents. Unlike prompt injection, which...

### [FeatureArc: Benchmarking Coding Agents on Evolving Features](https://arxiv.org/abs/2610.37434v1)

- **Authors:** Yunlong Wang, Alyssa Wu, Cuiyun Gao, Jia Feng, Songyuanyi Lu, Zhichao Hu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A software feature usually evolves over time: developers extend its first version as new use cases and requirements arrive, and each extension builds on code written earlier. Most feature benchmarks evaluate a single request on a fixed codebase. Feature evolution requires evaluating successive extensions on an agent...

### [FilingLoop: Evaluating and Evolving LLM Agents for Corporate Disclosure Review and Revision](https://arxiv.org/abs/2610.37905v1)

- **Authors:** Wentao Zhang, Yilei Zhao, Guangyan Gan, Shuo Sun, Lin William Cong
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Public disclosure repositories such as SEC EDGAR support informed investment through web access to corporate filings. Supporting their review with language model agents requires discovering unstated deficiencies across related documents, acquiring missing company facts, and verifying that requested revisions satisfy evidence-backed requirements. Existing financial question-answering evaluations provide limited evi...

### [FOCUS: Active Critic Learning for Long-Horizon Language Model Agents](https://arxiv.org/abs/2610.35801v3)

- **Authors:** Zhengping Jiang, William Jurayj, Liaoyaqi Wang, Chunsheng Zuo, Anqi Liu, Benjamin Van Durme
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Sparse outcome rewards make it difficult for long-horizon language-model agents to assign credit to earlier actions. Learned critics provide value estimates for intermediate states, but these estimates can be inaccurate, while estimating intermediate values with repetitive continuation samples from points within a trajectory incurs substantial costs. To mitigate these issues, we introduce FOCUS, an RL method that...

### [Free to Look, Free to Reason: Simple LLM Harnesses Outdiagnose Hand-Crafted Root Cause Analysis Agents](https://arxiv.org/abs/2610.35767v1)

- **Authors:** Tingzhu Bi, Xun Zhang, Jinglin Li, Ping Wang, Meng Ma
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Root cause analysis (RCA) of microservice failures has attracted many LLM agents whose investigation is hand-crafted, through standard operating procedures, fixed stages and role agents. Each is evaluated on its own data against few baselines, so it is unknown whether this design beats letting a capable model invest...

### [From Interaction to Capability: Task Advancement as State and Supervision for GUI Agents](https://arxiv.org/abs/2610.37482v1)

- **Authors:** Ziyang Chen, Qian Li, Chengwei Qin
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** GUI memory should preserve the results of past actions and learn reusable operations. This is difficult in long-horizon workflows, where agents must use information across applications and useful operations are interleaved with failed attempts. We introduce Task Advancement Memory (TAM), which defines task advanceme...

### [GEAR: Feature-Based Configuration and Code Generation for Agentic Systems](https://arxiv.org/abs/2610.35592v1)

- **Authors:** Brell Sanwouo, Nada Zine, Paul Temple, Clément Quinton, Romain Rouvoy
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Engineering multi-agent systems (MAS) requires choosing agents, orchestration strategies, communication mechanisms, reasoning approaches, and memory configurations. These choices depend on framework-specific capabilities and abstractions, requiring developers to learn different APIs when exploring alternative implem...

### [GEPA-Curator: Curated Learning for Self Improving Agents](https://arxiv.org/abs/2610.37651v2)

- **Authors:** Zack Yu, Nicholas Lee, Minjae Lee, Lakshya A Agrawal, Luca Manolache, Wonjun Kang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) are increasingly used in multi-turn agentic workloads that require sustained interaction with complex environments. Existing reflective prompt optimizers such as GEPA learn from failed rollouts, but agentic failures can also come from prompt weaknesses, harness limitations, stochastic execution, or noisy judges. We argue that such failures may not provide useful learning signal, and ma...

### [Grounding LLM Agents in Business Processes: Process-Aware Knowledge Graphs for Reliable Multi-Step Service Invocation](https://arxiv.org/abs/2610.37242v1)

- **Authors:** Saiful Khan, Afrah Farea
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents that call enterprise APIs must select the correct endpoints, follow process order, use valid payload keys, and choose coded values from predefined lists. However, current retrieval-augmented service discovery treats endpoints independently and therefore misses process and schema con...

### [Guided-RLVR: Guided Exploration in Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2610.37041v1)

- **Authors:** Bo Yang, Zishuai Zhang, Weihua Li, Qinnan Zhang, Sijia Wen, Hainan Zhang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) has shown strong empirical gains in improving the reasoning ability of large language models (LLMs) on tasks such as mathematics and programming. However, recent studies have shown that RLVR rollouts often collapse onto a narrow set of reasoning trajectories, lim...

### [GUIFlow: Temporal Redundancy-Aware Incremental Inference for GUI Agents](https://arxiv.org/abs/2610.34959v1)

- **Authors:** Ye Li, Haoran Ding, Huanan Liu, Yuan Meng, Yutian Shen, Yuansong Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** GUI agents built on vision-language models interact with continuously evolving interfaces, yet conventional inference repeatedly recomputes representations of largely overlapping observations and histories. This mismatch makes multi-step interaction costly, while changes in context, interface content, and action arg...

### [Gym-Anything-RT: Scaling Real-Time Environments for Vision-Language Agents](https://arxiv.org/abs/2610.37567v1)

- **Authors:** Pranjal Aggarwal, Sean Welleck
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agents have made substantial progress in domains where they have a non-trivial amount of time to deliberate between actions, such as mathematics, software engineering, and performing tasks on desktop applications. It is less clear how such models fare in settings that demand real-time interaction, such as playing...

### [Gym-Anything-RT: Scaling Real-Time Environments for Vision-Language Agents](https://arxiv.org/abs/2610.37567v1)

- **Authors:** Pranjal Aggarwal, Sean Welleck
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agents have made substantial progress in domains where they have a non-trivial amount of time to deliberate between actions, such as mathematics, software engineering, and performing tasks on desktop applications. It is less clear how such models fare in settings that demand real-time interaction, such as playing a video game or operating a physical device. In these settings, the environment state may evolve as...

### [Harness-Model Collaboration for Long-Horizon Continual Learning](https://arxiv.org/abs/2610.34724v1)

- **Authors:** Zhen Bi, Zhizhi Peng, Yan Wang, Xueshu Chen, Haofei Zhang, Yaobo Zhang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon agents continuously encounter reusable procedural knowledge, yet existing systems typically rely either on model adaptation or external memory, trading persistent learning for rapid reuse. This limitation is especially important for Web agents that repeatedly execute related multi-step workflows. We pro...

### [Harness-Model Collaboration for Long-Horizon Continual Learning](https://arxiv.org/abs/2610.34724v1)

- **Authors:** Zhen Bi, Zhizhi Peng, Yan Wang, Xueshu Chen, Haofei Zhang, Yaobo Zhang, et al.
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon agents continuously encounter reusable procedural knowledge, yet existing systems typically rely either on model adaptation or external memory, trading persistent learning for rapid reuse. This limitation is especially important for Web agents that repeatedly execute related multi-step workflows. We propose HaMo, a Harness-Model collaborative framework that combines fast non-parametric experience accu...

### [Hierarchical Skill Evolution for Coding Agent](https://arxiv.org/abs/2610.35616v1)

- **Authors:** Jun Gao, Yun Peng, Changhai Zhou, Yuhan Zhu, Xiangyu Zeng, Shiyang Zhang Yuhua Zhou, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Skills provide agents with reusable experience to guide future decisions without modifying the underlying model. However, coding trajectories are often entangled with task- and repository-specific contexts, making it challenging to distill procedural skills that generalize across diverse coding environments. To addr...

### [Hierarchical Skill Evolution for Coding Agent](https://arxiv.org/abs/2610.35616v1)

- **Authors:** Jun Gao, Yun Peng, Changhai Zhou, Yuhan Zhu, Xiangyu Zeng, Shiyang Zhang Yuhua Zhou, et al.
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Skills provide agents with reusable experience to guide future decisions without modifying the underlying model. However, coding trajectories are often entangled with task- and repository-specific contexts, making it challenging to distill procedural skills that generalize across diverse coding environments. To address this challenge, we present Hierarchical Skill Evolution (HSE), which progressively distills proc...

### [How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation](https://arxiv.org/abs/2610.34938v1)

- **Authors:** Christoph Treude, Sebastian Baltes
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Coding agents can adapt their harnesses, the software, configuration, and instructions used to run them, based on experience from earlier tasks, but whether these adaptations improve their behavior on later tasks remains unclear. We study \retro, a skill that asks an agent to review a completed session and propose h...

### [Hyperparameter and Neural Architecture Search via Evolutionary Optimization for Reinforcement Learning: HPNAS-RL](https://arxiv.org/abs/2610.36882v1)

- **Authors:** Nihal Acharya Adde, Hanno Gottschalk
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In this study, we propose a dual-branch evolutionary framework that simultaneously performs Neural Architecture Search (NAS) and Hyperparameter Optimization (HPO) for Reinforcement Learning (RL) in Autonomous Driving (AD) tasks. While NAS has shown strong potential in automating architecture design for Convolutional...

### [Impossibility of No-Regret in Multi-Agent Bidding](https://arxiv.org/abs/2610.36666v1)

- **Authors:** Zongjun Yang, Rachitesh Kumar, Christian Kroer
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We consider $T$ repeated second-price auctions across $n$ pacing bidders with i.i.d. item arrivals, and show that it is computationally impossible for all bidders to achieve no-regret simultaneously while satisfying their respective budget or return-on-investment constraints. Therefore, in the prominent internet auc...

### [Improving VLMs on Scientific Chart Analysis via Autonomous Evolution](https://arxiv.org/abs/2610.35077v1)

- **Authors:** Abhinav Sudhakar Dubey, Vidushi Goel, Kiran Rana, Shikhar Mathur, Vaggos Chatziafratis
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Understanding and operating with scientific charts is a standard approach in data analysis, and while humans are good at interpreting such charts, open vision-language models (VLMs) are known to perform poorly when it comes to question answering based on such data types. Motivated by an initial observation that many...

### [Infinity Machine: a self-improving AI agent for research](https://arxiv.org/abs/2610.35579v1)

- **Authors:** Harish Santhanalakshmi Ganesan
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We present the Infinity Machine, a self-improving AI agent that we use for research on problems whose answers aprogram or data can check. Each candidate solution is produced by a full tool-using agent that works for up to an hour in a fresh sandbox; proposers see only a public score, and a private split decides what...

### [Joint Latent Reasoning and Observation for Agentic Video Understanding](https://arxiv.org/abs/2610.35229v2)

- **Authors:** Junzhang Liu, Hao Yuan, Yiming Wu, Qi Zhang, Long Chen, Zhecan Wang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Effective video agents must learn not only how to answer, but also where to look next. Transferring this capability to smaller models is challenging because each observation serves two purposes: supporting an answer and guiding the search for further evidence. Textual descriptions may capture what is currently visible while omitting cues needed for subsequent acquisition. We introduce Latent Agentic Reasoning for...

### [KAPPA: Checking the Proofs in Statistics Papers with Lean 4 and Language Model Agents](https://arxiv.org/abs/2610.35596v1)

- **Authors:** Zihua She, Xiao Wang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Papers in statistical theory rest on long proofs that few readers check line by line. We present KAPPA (Kit of Agents for Proof-checking Papers with a proof Assistant), open-source software that organizes language model agents, run by Claude Code, to translate the proofs of a LaTeX paper into the proof assistant Lea...

### [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203v2)

- **Authors:** Qili Zhang, Qianren Mao, Hanze Cai, Kaiming Zhao, Yuening He, Xihan Lei, et al.
- **Date:** 2026-09-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) are increasingly deployed for natural-language logical reasoning, where the final answer is easy to check but the proof behind it is not. In natural-language logical reasoning, an intermediate conclusion should follow from its premises, and the resulting derivation should support the final answer. Existing methods lack machine-checkable verification of intermediate conclusions and answ...

### [Linear Probes Transfer from Base to Distilled Language Models despite Rotation](https://arxiv.org/abs/2610.35586v1)

- **Authors:** Marios Tsatsos
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Linear probes, classifiers that read a language model's internal activations, are widely used to detect harmful requests. They are cheap to train and run, and an auditor who has trained one would like to reuse it when the model is replaced by a successor rather than retrain it for every release. We test how well pro...

### [Linear Probes Transfer from Base to Distilled Language Models despite Rotation](https://arxiv.org/abs/2610.35586v1)

- **Authors:** Marios Tsatsos
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Linear probes, classifiers that read a language model's internal activations, are widely used to detect harmful requests. They are cheap to train and run, and an auditor who has trained one would like to reuse it when the model is replaced by a successor rather than retrain it for every release. We test how well probes can be reused. For four base models (Qwen2.5-Math-7B, Llama-3.1-8B, Qwen2.5-14B, Qwen2.5-32B) we...

### [LiveSearch: Questions as Executable Verifier Code for a Live Benchmark of Professional-Source Financial Search Agents](https://arxiv.org/abs/2610.37166v2)

- **Authors:** Sinuo Wang, Wentao Zhao, Jiacheng Lu, Rui Sun, Beidi Luan, Qiming Shi, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In finance, the answer that matters is usually the current one: prices, rates, and disclosures hold only as of a given day, so retrieving up-to-date facts is a core capability of a financial agent. Yet most financial benchmarks overlook timeliness. They fix each answer at annotation time, so the gold goes stale as markets move and, once leaked into training data, rewards recall rather than search and analysis. We...

### [LongSearchEval: Evaluating Long-Horizon Web Search Capabilities of Large Language Models via a Trajectory-Aware Agent Framework with Failure-Node Localization](https://arxiv.org/abs/2610.35150v1)

- **Authors:** Jialiang Liu, Shusheng Li, Wenjun Tan
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon web search requires LLM-based agents to integrate information across web pages through extended interactions under task-specific constraints. Evaluating this capability is important not only for measuring final answer quality, but also for assessing whether an agent acquires, verifies, and uses evidence...

### [M4Bench: Evaluating Procedural Specification for Clinical EHR Derivation Agents](https://arxiv.org/abs/2610.37459v1)

- **Authors:** Hannes Ill, Rafi Al Attrach, Rajna Fani, Ahram Han, Ryohei Yamamoto, Marlene Louisa Moerig, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Clinical research over electronic health records depends on derived variables whose definitions sit outside the schema, in item codes, time windows, missingness rules, and output-grain choices that change cohorts and downstream conclusions. We introduce M4Bench, 28 clinical derivation tasks across 15 task families o...

### [M4Bench: Evaluating Procedural Specification for Clinical EHR Derivation Agents](https://arxiv.org/abs/2610.37459v1)

- **Authors:** Hannes Ill, Rafi Al Attrach, Rajna Fani, Ahram Han, Ryohei Yamamoto, Marlene Louisa Moerig, et al.
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Clinical research over electronic health records depends on derived variables whose definitions sit outside the schema, in item codes, time windows, missingness rules, and output-grain choices that change cohorts and downstream conclusions. We introduce M4Bench, 28 clinical derivation tasks across 15 task families on MIMIC-IV and eICU, to test whether AI coding agents can reproduce such derivations and how clinici...

### [Metacognitive Decoding: Efficient Inference for Diffusion Language Agents](https://arxiv.org/abs/2610.37642v2)

- **Authors:** Mingyu Zhao, Shuhang Lin, Ligong Han, Xiaojing Yu, Zhenting Wang, Yifei Pang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion language models offer a promising path to efficient agents through parallel token generation. However, efficient interaction requires adapting both where computation is spent and how much text is generated. We introduce a metacognitive controller that guides diffusion generation according to the needs of the current response and the agent's interaction with the environment. It learns when to finalize tok...

### [MiRL: Error-Targeted Reinforcement Learning for Correcting Terminal Agent Misbehaviors](https://arxiv.org/abs/2610.35697v1)

- **Authors:** Runchu Tian, Zaid Khan, Zun Wang, Justin Chih-Yao Chen, Mohit Bansal
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Error-targeted learning gives a legible way to improve a model: identify specific weaknesses of the model, train the model to fix these weaknesses, and check whether the weaknesses are fixed. We study how to apply error-targeted learning to terminal agents, which solve long-horizon tasks specified in natural languag...

### [Monitor Accuracy Isn't the Answer: A Decision-Value Framework for Evaluating AI Agent Restart Monitors](https://arxiv.org/abs/2610.36544v1)

- **Authors:** Siddharth Jain, Venkat N. Vedam
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Classification accuracy and true-positive and false-positive rates alone do not determine whether restarting an AI agent improves success. Using an exact alarm-to-action identity for an independent clean restart with zero monitoring overhead, we show analytically that a monitor with fixed 90% accuracy can swing from...

### [Multiscale Policy Optimization for Long-Horizon LLM Agents](https://arxiv.org/abs/2610.35013v3)

- **Authors:** Tao Ren, Hui Yang, Jia Deng, Tingyang Chen, Qiyao Wang, Shuo Tang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Long-horizon LLM agents interact with their environments through complete assistant turns while generating each action token by token. We observe that critic values vary primarily across turns, motivating optimization anchored at turns with finer credit allocation among tokens. We propose Multiscale Policy Optimization (MPO), combining Multiscale Advantage Estimation (MAE) and turn-level importance sampling to ali...

### [MuonGS: Pretraining LLMs with Relaxed Weight-Norm Control](https://arxiv.org/abs/2610.37647v2)

- **Authors:** Athanasios Glentis, Dawei Li, Mingyi Hong
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Weight decay and explicit weight-norm constraints improve optimizer performance in language model pretraining, yet a unified understanding of why such control helps and how much is needed remains incomplete. We analyze norm control in Muon over the entire training trajectory using the accumulated effective learning rate, $C_T=\sum_{t<T}η_t/\|W_t\|_F$, where $η_t$ is the nominal learning rate and $η_t/\|W_t\|_F$ is...

### [Nothing Left Behind: Embedding Retrieval and Language Model Screening for High Recall Evidence Search](https://arxiv.org/abs/2610.36910v2)

- **Authors:** Giuliano Martinelli, Abelardo Carlos Martinez Lorenzo, Satvik Garg, Linxi Wang, Riccardo Orlando, Piriyakorn Piriyatamwong, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI systems that ground their answers from retrieved documents usually need only a few relevant passages, but applications such as systematic reviews and legal discovery need nearly all of them, because their conclusions rest on the full body of evidence. These applications have traditionally searched with curated taxonomies, which can only find what their vocabulary describes. We compare taxonomy-based retrieval w...

### [NumTrace: Auditing the Number Provenance of Financial Analyst Agents](https://arxiv.org/abs/2610.34887v1)

- **Authors:** Tianlei Zhu, Matt White, Xue Liu, Xiao-Yang Liu
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A numerical claim generated by a financial analyst agent can match a number in a company filing but refer to the wrong entity, concept, period, unit or scope. A check based on reference answers can mark such an answer as wrong but does not explain why it fails. In this paper, we present NumTrace, a new benchmark tha...

### [OmniBrain-0: A Unified Agentic Model for Embodied Intelligence](https://arxiv.org/abs/2610.36013v1)

- **Authors:** Xiaomi Embodied Intelligence Team, Yuechen Luo, Chong He, Fang Li, Shaoqing Xu, Jingkai Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** General-purpose embodied intelligence requires robots to coordinate diverse skills over long horizons, track task progress, and recover from failures. Specialist policies alone do not ensure task-level reliability, while powerful multimodal agents rely on costly reasoning and external experience that compact models...

### [One Frozen Simulator Is Not Enough: Simulator Collapse in Multi-Agent RL](https://arxiv.org/abs/2608.12253v4)

- **Authors:** Simon Yu, Nicholas Tomlin, Marwa Abdulhai, Ximing Lu, Derek Chong, Abe Hou, et al.
- **Date:** 2026-08-12
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent reinforcement learning (MARL) for human-AI interaction usually trains the agent against a single large language model (LLM) that simulates the user. We show that agents trained this way can systematically fail to generalize, and we trace the failure to simulator collapse: the simulator LLM is mode-collapsed, and a policy trained against it learns narrow strategies that exploit the simulator's mode beha...

### [OpenGray: a benchmark for evaluating the decisions of radiotherapy planning agents](https://arxiv.org/abs/2610.37081v1)

- **Authors:** Humza Nusrat, Kundan Thind
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Background and purpose: Radiotherapy planning agents based on large language models (LLMs) decide when to submit a plan or request review but are evaluated mainly by dose. This study developed OpenGray, a benchmark of planning tasks with known correct decisions. Materials and methods: OpenGray adds tasks with known...

### [Orthogonal and Parametrized Multi-Attribute Steering of LLMs](https://arxiv.org/abs/2610.37517v2)

- **Authors:** Remy Ogasawara, Cullen Anderson, Narmeen Fatimah Oozeer, Foad Namjoo, Amir Abdullah, Jens Kristian Refsgaard Schou, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Activation steering offers an effective and efficient way to modify an LLM's behavior at inference time. However, it remains unclear how to apply steering such that the signal is consistently strong and the steering strength has a universally interpretable meaning. We address this first by identifying the most steerable interval for each steering vector and rescaling the steering range accordingly. Building on thi...

### [PatentAgentBench: Benchmarking LLM Agents with Professional Patent Task Suites](https://arxiv.org/abs/2610.35031v2)

- **Authors:** Yijie Hu, Wei Li, Junjie Zhou, Zhiqi Jiang, Yi Jin, Licong Xu, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Patent practice lies at the intersection of technical, legal, and linguistic work, making it challenging yet crucial to technological innovation. Recently, rapid advances in large language models (LLMs) and agentic systems have demonstrated the potential to complete realistic business workflows and even patent works. This raises a question: can current AI systems perform patent work reliably? Existing benchmarks c...

### [PerceptRL: Making Visual Perception Rewardable in MLLMs from Answers to Interactions](https://arxiv.org/abs/2610.37471v1)

- **Authors:** Tongkun Guan, Zhibo Yang, Mingkun Yang, Haocheng Wang, Wei Shen, Xiaokang Yang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Fine-grained visual perception remains a bottleneck during post-training of multimodal large language models (MLLMs), as perceptual errors can constrain gains from reasoning-focused optimization. Although image-caption pre-training improves perception, its influence can weaken as subsequent stages change data mixtur...

### [PetriBench: Benchmarking LLM Reasoning over Dynamic State Spaces](https://arxiv.org/abs/2609.19883v2)

- **Authors:** Pyrros Koussios, Benjamin Jäger, John Hua Yao, Ajay Sridhar, Violet Xiang, Chenhao Li
- **Date:** 2026-09-17
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Characterizing LLM reasoning remains an open challenge, as many existing benchmarks isolate specific reasoning skills, rely on external knowledge, or are costly to extend. We introduce PetriBench, a compact, fully self-contained, and scalable benchmark for evaluating LLM reasoning over dynamic state spaces using Petri nets, a mature formalism for modeling real-world concurrent and distributed systems. PetriBench o...

### [Preference-Guided Cooperation in Multi-Objective Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2610.35736v1)

- **Authors:** Qiyue Xia, J. Michael Herrmann
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-objective multi-agent reinforcement learning (MOMARL) addresses agent coordination and objective trade-offs simultaneously while optimising overall system performance. Existing work tends to treat multi-agent cooperation and multi-objective optimisation as largely independent components of a learning problem,...

### [Preserve to Expand: Source-Aware Adaptation and Model Merging for Multilingual LLM-Based ASR](https://arxiv.org/abs/2610.35846v1)

- **Authors:** Yuchen Zhang, Haralambos Mouratidis, Ravi Shekhar
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Expanding multilingual ASR systems to new languages is challenging when adaptation must preserve previously supported languages without replaying source-language training data. We study this problem in connector-based Speech LLMs, where a trainable connector maps speech representations into a frozen large language m...

### [Priority-Preserving Advantage Aggregation for Multi-Reward Policy Optimization](https://arxiv.org/abs/2610.34862v1)

- **Authors:** Xiangchi Yuan, Xingjian Diao, Zheyuan Liu, Chunhui Zhang, Dachuan Shi, Kejing Xia, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM post-training often optimizes multiple objectives with unequal priorities, such as correctness and reasoning efficiency. However, the widely used additive reward aggregation in RL can violate these priorities: when primary and auxiliary advantages conflict, a sufficiently large auxiliary signal can overturn the...

### [Proactive Memory for Event-Driven LLM Agents](https://arxiv.org/abs/2610.36967v1)

- **Authors:** Jinyang Li, Zichuan Fu, Xian Wu, Wenlin Zhang, Yimin Deng, Kaifeng Guo, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Proactive LLM agents anticipate service opportunities from ongoing observations and accumulated history. Existing approaches emphasize recent context or retrieval of related memories, providing limited support for validating recurring behavioral regularities and assessing their applicability to the current event. We...

### [Proactive Memory for Event-Driven LLM Agents](https://arxiv.org/abs/2610.36967v1)

- **Authors:** Jinyang Li, Zichuan Fu, Xian Wu, Wenlin Zhang, Yimin Deng, Kaifeng Guo, et al.
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Proactive LLM agents anticipate service opportunities from ongoing observations and accumulated history. Existing approaches emphasize recent context or retrieval of related memories, providing limited support for validating recurring behavioral regularities and assessing their applicability to the current event. We propose Proactive Memory (ProactMem), which organizes history into recent events, temporal trajecto...

### [Profiling a Frontier Agent with EBench: From Direct Control to Harness with Policy](https://arxiv.org/abs/2610.35832v1)

- **Authors:** Yifei Yao, Yude Zou, Guanbo Jiao, Xing Gao, Ning Gao, Yukai Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Frontier multimodal large language models (MLLMs) can control robots without robot-specific training, but how their capabilities compare and interact with post-trained vision-language-action (VLA) and world action model (WAM) policies across manipulation demands remains to be thoroughly evaluated. In this report, we...

### [Proof-of-Agentness: Towards Verifying Agents on the Web](https://arxiv.org/abs/2610.35288v1)

- **Authors:** Zuyao Xu, Xiang Li
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** CAPTCHAs and bot detection have helped protect Web services from automated abuse for decades by distinguishing humans from bots. However, the emergence of LLM-powered agents introduces a new setting: Web services increasingly accommodate agents as legitimate users. Without a way to distinguish agents from other auto...

### [Provably Efficient Q-learning for Robust Reinforcement Learning](https://arxiv.org/abs/2610.35656v1)

- **Authors:** Yuchen Jiao, Gen Li
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Standard reinforcement learning (RL) algorithms based on Markov Decision Processes (MDPs) are vulnerable to sim-to-real gaps. To address this issue, distributionally robust RL algorithms based on robust MDPs (RMDPs) have been proposed, for ensuring that agents can perform reliably to unpredictable conditions in real...

### [Ranking Function Generation with LLMs for Termination](https://arxiv.org/abs/2610.35523v2)

- **Authors:** Rongkang Li, Jiaxin Hu, Taolue Chen, Yong Li, Fu Song, Zhilin Wu, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Ranking functions are a fundamental technique for proving loop termination, but synthesizing them remains challenging and often requires substantial expertise. Despite considerable progress in their automated synthesis, existing approaches remain limited in their effectiveness. We propose RAINFALL, a neuro-symbolic framework that tightly integrates large language models (LLMs) with symbolic verification. To our be...

### [Reasoning Patterns for Efficient AI Coding: An Empirical Study](https://arxiv.org/abs/2610.34943v1)

- **Authors:** Zhe Yin, Yuling Shi, Xiaodong Gu, Beijun Shen
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Reasoning Models (LRMs) generate long reasoning traces that expose intermediate inference behavior, offering opportunities to study and control reasoning in AI coding. However, the underlying patterns in these traces and their potential for analyzing and guiding coding models remain poorly understood, limiting...

### [ReflectRL: Learning from Golden Negative Trajectories via Reflective-to-Direct Reasoning](https://arxiv.org/abs/2608.03972v2)

- **Authors:** Jinhe Bi, Aniri, Zengjie Jin, Chennan Zhou, Shuo Lu, Wenke Huang, et al.
- **Date:** 2026-08-04
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy training has emerged as a powerful post-training paradigm for improving the reasoning capabilities of large language models, and is often enhanced by golden trajectories from stronger expert models. However, when the expert fails on harder problems, existing trajectory-guided methods lose their main source of supervision, and these failed trajectories are typically discarded as negative samples. We argue...

### [Remembering Is Not Enough: Refining Memories and Learning When to Use Them in Multi-Agent Systems](https://arxiv.org/abs/2610.36652v1)

- **Authors:** Yipeng Hao, Yuxuan Cai, Wenkai Ji, Jie Zhou, Liyang Yu, Qin Chen, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Memory helps LLM-based multi-agent systems reuse experience, but stored advice can be flawed or applied in the wrong situation. Team-level success or failure alone cannot reliably show whether a memory needs correction or should not have been used. We propose DiscernMem, a training-free framework that improves both...

### [Remembering Is Not Enough: Refining Memories and Learning When to Use Them in Multi-Agent Systems](https://arxiv.org/abs/2610.36652v1)

- **Authors:** Yipeng Hao, Yuxuan Cai, Wenkai Ji, Jie Zhou, Liyang Yu, Qin Chen, et al.
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Memory helps LLM-based multi-agent systems reuse experience, but stored advice can be flawed or applied in the wrong situation. Team-level success or failure alone cannot reliably show whether a memory needs correction or should not have been used. We propose DiscernMem, a training-free framework that improves both memory quality and memory use. To improve quality, Defect-Aware Memory Refinement (DMR) compares tea...

### [RepoTrace: Improving Requirement Tracing in Multi-Round Agent Interactions](https://arxiv.org/abs/2610.35333v1)

- **Authors:** Huanyu Liu, Yezheng Cheng, Jinliang You, Tianxiao Huang, Linyu Li, Zheng Fang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Code agents have become increasingly capable of performing software engineering tasks through interaction with software environments. However, agents tend to degrade as the number of interaction rounds increases, making it difficult to maintain existing software during iterative modification. We analyze 2,656 agent...

### [RoboAuto: Autonomous Robot Program Search through Multi-Level Physical Understanding](https://arxiv.org/abs/2610.36533v1)

- **Authors:** Buzhao Liu, Jianing Ye, Xiu Yuan, Yangtong Feng, Chengsong Huang, Tyler Dinh, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recently, LLM-based autonomous agents have shown strong capabilities in iteratively generating, evaluating, and refining executable solutions. In robotic manipulation, Code-as-Policy lets these agents search over modular and editable robot programs. However, effective program search requires physical understanding:...

### [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649v1)

- **Authors:** Lingjun Mao, Jinglin Cao, Lukun He, Wenpeng Xu, Yuchen Yan, Hengyu Jin, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent advances in vision-language-action (VLA) and world-action models (WAMs) have significantly improved robotic manipulation, yet deploying robots in the open world demands a higher level of autonomy beyond executing predefined tasks. Robot agents offer a promising paradigm for this transition, integrating task d...

### [RPSD: Retrieval-Privileged On-Policy Self-Distillation with Optimal Transport](https://arxiv.org/abs/2610.37281v2)

- **Authors:** Dongyue Li, Zebang Cheng, Zhongyi Deng, Hongboxu, Yi Bin, Fei Ma
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Sequential recommendation predicts a user's next interaction from historical behavior. Recent LLM-based methods recast this task as generative recommendation and increasingly adopt reinforcement learning such as GRPO for post-training. However, these methods suffer from two limitations: credit-blind optimization, where a sequence-level reward is shared across all generated tokens, and collaborative-blind supervisi...

### [RSIV-Harness: A Recursive Self-Improvement Harness Framework for Open-Domain Conversational Text-to-Visualization](https://arxiv.org/abs/2610.35316v1)

- **Authors:** Jiawei Lu, Chen Zhang, Jinwei Lu, Yuanwei Song, Yuanfeng Song, Raymond Chi-Wing Wong
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Users often request charts without knowing which database or table holds the relevant data. Such requests may be ambiguous, and users may ask follow-up questions to deepen their analysis or iteratively refine existing charts. A useful assistant must therefore discover relevant data sources among heterogeneous databa...

### [S3AC: Stabilized, Selective, and Scalable Actor-Critic for LLM Reasoning](https://arxiv.org/abs/2610.35518v1)

- **Authors:** Shuo Shen, Guangran Cheng, Chengqi Lyu, Xiangsen Wang, Yanan Sun, Wenwei Zhang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Critic-free methods are widely used in reinforcement learning with verifiable rewards (RLVR) for long chain-of-thought (CoT) reasoning, avoiding difficult and costly critic training. Common alternatives lack token-level credit assignment and typically rely on grouped rollouts to estimate prompt-specific baselines. A...

### [Same Verdict, Different Readers: Personalizing Fact-Checking Explanations from Relative Preferences](https://arxiv.org/abs/2610.37380v1)

- **Authors:** Haokun Wen, Xuemeng Song, Mong-Li Lee, Wynne Hsu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Fact-checking explanations help Web users understand why a claim receives its verdict, yet the same explanation may not satisfy readers with different backgrounds and preferences. We formulate Faithful Personalized Fact-Checking Explanation Rewriting, which adapts an existing explanation to individual readers while...

### [Scaling Laws for Tool-Use Agents via Controllable Environment Synthesis](https://arxiv.org/abs/2610.37648v1)

- **Authors:** Andrew Szot, Samira Abnar, Omar Attia, Abbas Kazerouni, Michael Kirchhof, Cheng-Yu Hsieh, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We explore how to build performant large language model (LLM) tool-use agents that complete complex, multi-step tasks. Specifically, we study how data composition in synthetically generated tool-use environments affects the training of such agents. To do so, we propose the SynthAPI pipeline, which explicitly control...

### [Select-TTT: Query-Conditioned Selective Fast Weight Updates for In-Place Test-Time Training](https://arxiv.org/abs/2610.36794v1)

- **Authors:** Yue Wu, Yang Zhang, Weinan Gan, Chongming Gao, Xinsen Guo, Xiaoyuan Li, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time training (TTT) enables a deployed language model to internalize incoming context on-the-fly into a small set of fast-weight parameters, rather than merely treating it as transient context for attention. In-Place TTT recently made this idea practical for large language models by repurposing the down-project...

### [Self-Keyed In-Parameter Memorization for External Memory-Free Dialogue Recall in Frozen Language Models](https://arxiv.org/abs/2610.36948v1)

- **Authors:** XinYu Piao, Myunghoon Ryu, Joongheon Kim, Jong-Kook Kim
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A large language model maintains conversational content in an external storage that is outside the model and grows as the dialogue continues. This work assumes an environment where a language model has no external memory and no prior knowledge of the future question or its answer. The motivation is to research wheth...

### [Self-Keyed In-Parameter Memorization for External Memory-Free Dialogue Recall in Frozen Language Models](https://arxiv.org/abs/2610.36948v1)

- **Authors:** XinYu Piao, Myunghoon Ryu, Joongheon Kim, Jong-Kook Kim
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A large language model maintains conversational content in an external storage that is outside the model and grows as the dialogue continues. This work assumes an environment where a language model has no external memory and no prior knowledge of the future question or its answer. The motivation is to research whether a dialogue can be stored in the model parameters and later answer a question about it. This work...

### [Semantic Atoms for Scalable Text Analysis in Data Analytics in the Era of LLM-Based Agents](https://arxiv.org/abs/2610.34860v1)

- **Authors:** Jinxiang Xie, Zihao Li, Rui Ding, Bartuer Zhou, Shi Han, Dongmei Zhang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Much of the information needed for data analysis is buried in text columns: an analyst may infer customer frustration from complaint text and use it to explain resolution time. We call workloads in which processing text columns is central to subsequent data analysis TADA (\emph{Text Analysis in Data Analytics}). In...

### [ShutdownMod: Turning Any Trajectory into a Shutdown Evaluation](https://arxiv.org/abs/2610.35486v1)

- **Authors:** Param Biyani, Sebastien Luyasu, Cedric Potvliege, Divij Chawla, Elliott Thornley, Christos Ziakas
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Theory and experiments suggest that capable AI agents may resist shutdown. Existing shutdown evaluations are informative but limited in coverage and vulnerable to evaluation awareness. We introduce ShutdownMod, a method that turns any agent trajectory into a shutdown evaluation by injecting a shutdown request into t...

### [SkillLifeBench: Benchmarking Security Across the Lifecycle of Agent Skills](https://arxiv.org/abs/2610.35215v1)

- **Authors:** Chenxu Zhang, Zhou Liu, Wu Xin, Wentao Zhang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Web agents reuse skills whose stored code, selected version, and loaded implementation can diverge across tasks and updates. SkillLifeBench links these states to task outcomes in 388 paired scenarios spanning implementation, interface, runtime, composition, and version changes. We evaluate 14 models on two paired de...

### [SkillMem: Compact External Skill Memory for Latent Multi-Agent Reasoning](https://arxiv.org/abs/2610.37935v1)

- **Authors:** Yuxuan Zhu, Mohammad Mohammadi Amiri, Pin-Yu Chen, Keerthiram Murugesan
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Latent multi-agent systems reduce inference cost by keeping intermediate reasoning and inter-agent communication in continuous representations.\ Reusable skills, however, are commonly supplied as text or stored as layer-wise Key-Value states or skill-specific model parameters, introducing repeated processing or subs...

### [SkillMem: Compact External Skill Memory for Latent Multi-Agent Reasoning](https://arxiv.org/abs/2610.37935v1)

- **Authors:** Yuxuan Zhu, Mohammad Mohammadi Amiri, Pin-Yu Chen, Keerthiram Murugesan
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Latent multi-agent systems reduce inference cost by keeping intermediate reasoning and inter-agent communication in continuous representations.\ Reusable skills, however, are commonly supplied as text or stored as layer-wise Key-Value states or skill-specific model parameters, introducing repeated processing or substantial per-skill storage.\ We introduce \textbf{SkillMem}, which represents each reusable skill as...

### [Spine: Compiling Subtask Trees into Structured Context for Long-Horizon Coding Agents](https://arxiv.org/abs/2610.37224v1)

- **Authors:** Jiahong Xiang, Kunqiu Chen, Lingming Zhang, Yuqun Zhang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon coding tasks contain nested subtasks. Typically, agents record interactions sequentially into a growing history, causing context inflation and performance degradation. Compressing or trimming the history without explicit subtask boundaries can discard information needed by unfinished subtasks. Conversel...

### [Strategyproof Deep Reinforcement Learning for Online Resource Allocation](https://arxiv.org/abs/2610.37504v1)

- **Authors:** Fariba Dehghan, Sebastian Stein, Vahid Yazdanpanah, Stephanie Gauthier
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Online resource allocation faces two coupled challenges: (1) allocating scarce resources efficiently under uncertain future demand, and (2) ensuring that agents report task valuations and requirements truthfully (strategyproofness). Reinforcement Learning (RL) adapts allocation decisions through experience but does...

### [Stratum: Repository Memory for Coding Agents Beyond the Context Window](https://arxiv.org/abs/2610.36153v1)

- **Authors:** Yuvraj Sehgal, Mahsa Panahandeh, Naser Ezzati-Jivan
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Context windows have grown a thousand-fold, yet coding agents still start every session with no memory of their past work. They re-read files, retry failed approaches, and forget root causes they established hours earlier. This is not a context-length problem but a memory-architecture problem. Our hypothesis: coding...

### [Stratum: Repository Memory for Coding Agents Beyond the Context Window](https://arxiv.org/abs/2610.36153v1)

- **Authors:** Yuvraj Sehgal, Mahsa Panahandeh, Naser Ezzati-Jivan
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Context windows have grown a thousand-fold, yet coding agents still start every session with no memory of their past work. They re-read files, retry failed approaches, and forget root causes they established hours earlier. This is not a context-length problem but a memory-architecture problem. Our hypothesis: coding agents need persistent, experience-aware repository memory, so that knowledge survives from one ses...

### [TeamGym: A Gym for Team Decision-Making by AI Agents with Distributed Information](https://arxiv.org/abs/2610.37571v2)

- **Authors:** Chanwoo Park, Jaywoong Jeong, Zachary Wojtowicz, Yubin Kim, Taekyun Lee, Kaiqing Zhang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Many real-world decisions require teams to integrate information distributed across participants. Yet AI agents are still primarily trained and benchmarked in isolation. We introduce TeamGym, an environment for evaluating and training language model-based agents on team decision-making problems constructed from real-world legal, finance, medical, and software engineering corpora. TeamGym introduces a method to ide...

### [Test-Time Communication in Trading Agent Swarms](https://arxiv.org/abs/2610.37448v1)

- **Authors:** Avid Fayaz, Harry Zhang, Håvard Alstadheim, Erik Nordlöf, Vilhelm Karlin, André Silva
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Communication between agents has mostly been studied on tasks with a shared objective and fast, clear feedback. Trading has neither: each agent manages its own account, with decisions being scored by markets late and noisily. A trading swarm is thus a population of independent decision-makers rather than a team, for...

### [The Hidden Costs of Forgetting: A Study of Trajectory Deletion in Software Engineering Agents](https://arxiv.org/abs/2610.35496v1)

- **Authors:** Fernando Vallecillos-Ruiz, Islem Bouzenia, Michael Pradel, Leon Moonen
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Software engineering agents resend their entire trajectory to an LLM at every turn, motivating online trajectory reduction. Prior work shows that randomly deleting 75% of tokens in old turns may preserve agent effectiveness, but it remains unclear why, how agents compensate for missing content, and whether it actual...

### [The Target Agent Is Its Own Best Critic but a Poor Proposer: Self-Improved Red Teaming](https://arxiv.org/abs/2610.34965v1)

- **Authors:** Mintong Kang, Stephen Rawls, Melissa Kazemi Rad, Jian Ni, Bo Li
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Automatic red teaming increasingly relies on large language models (LLMs) to iteratively diagnose failed attacks and propose improved adversarial prompts or injections. Although prior work strengthens this loop through prompt engineering and search-harness design, the mechanisms underlying its two core roles, critic...

### [The View from Nowhere: Population-Centered Agent Evolution](https://arxiv.org/abs/2610.36660v3)

- **Authors:** Shuo Yan, Ningning Hou, Haoyu He, Haochen Pei, Shang Gao
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-improving AI systems can revise the designs that govern their own behavior. Yet existing approaches center improvement on selected parent agents and their evolutionary experience, leaving the broader population largely underused. We identify a substantial gap between population coverage (i.e., the tasks solved by at least one evolved variant) and the performance of the best individual agent. This gap shows th...

### [Too Late to Warn: Evaluating Guardrails for AI Agent Safety](https://arxiv.org/abs/2611.21520v2)

- **Authors:** Charles Xiao
- **Date:** 2026-11-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Consider a guardrail that screens messages between language model agents. Its detection rate does not say whether an alert arrived before the next agent acted, which messages served as the comparison group, or how its cutoff was chosen. We show that each of these choices can change what an evaluation concludes. In a synthetic three-agent email relay, a retrieved record asks the first agent to pass on a calculation...

### [TUON: A Tensor-Aware Optimizer Utilizing Tensor-SVD and Polarization for Large Language Model Pretraining](https://arxiv.org/abs/2610.35130v1)

- **Authors:** Anda Tang, Xuanlin Yang, Junjie Wang, Zhouchen Lin
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large scale language model~(LLM) pretraining is increasingly bottlenecked by optimizer efficiency, driving optimizer design from vector-aware methods such as AdamW to matrix-aware methods. Matrix-aware optimizers such as Muon exploit matrix structure but treat layers independently, neglecting cross-layer correlation...

### [V$^3$AST-Bench: Verifiable, Valid, and Versatile Safety Evaluation for Coding Agents](https://arxiv.org/abs/2610.35188v1)

- **Authors:** Weitao Feng, Hengheng Xiong, Zihao Zeng, Jun Chen, Jiyang Guan, Xiaofeng Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models increasingly act through code, modifying repositories, executing programs, and interacting with services in agent form. Their actions introduce risks that cannot be assessed from generated responses alone. Safety evaluation must verify actual consequences, distinguish harm avoidance from task i...

### [Vision-Language Agents Can Learn in Their Own Latent Worlds](https://arxiv.org/abs/2610.36925v1)

- **Authors:** Haoxi Li, Sikai Bai, Jianfei Ma, Qinglin Hou, Xiaocheng Lu, Tao Han, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Learning from experience is essential for building the next generation of agents that continually expand their capabilities. Pretrained vision-language models (VLMs) already internalize rich world knowledge, yet this knowledge is rarely leveraged to drive policy improvement through online interaction. Realizing this...

### [What is Missing from AI Post-Training AI: An Empirical Analysis](https://arxiv.org/abs/2608.19072v3)

- **Authors:** Joy Jia Yin Lim, Xin Huang, Hao Peng, Yaxi Lu, Xin Cong, Zhong Zhang, et al.
- **Date:** 2026-08-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents can now post-train an LLM end-to-end, raising the prospect of recursive self-improvement (RSI). Yet this progress is measured by aggregate benchmark scores, which cannot tell whether an agent executes a fixed plan well or strategically revises the plan when it fails. We separate these two capabilities: execution-level capability, iterating within an established training strategy,...

### [When Fine-Grained Credit Assignment Helps and Hurts: Multimodal Agentic Reinforcement Learning through Video Editing](https://arxiv.org/abs/2610.35497v1)

- **Authors:** Lei Zhao, Zongheng Cao, Xinyu Hu
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) has shown promise for training multimodal agents to reason and use tools. However, it remains unclear when fine-grained credit assignment improves learning and when it fails to improve task performance. Video editing provides a useful testbed for this question, combining multimodal percep...

### [When Should Agents Think? Adaptive Reasoning via Cross-Turn Estimation](https://arxiv.org/abs/2610.12061v2)

- **Authors:** Yiruo Cheng, Shen Huang, Xiaoshuai Song, Jiejun Tan, Pengjun Xie, Ji-Rong Wen, et al.
- **Date:** 2026-10-08
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language model (LLM)-based agents have demonstrated strong capabilities on complex tasks. They typically perform reasoning before each action throughout an interaction trajectory. However, reasoning may not be necessary at every turn, as reasoning produced earlier can continue to support subsequent actions. A key challenge is therefore to determine when existing reasoning remains sufficient and when a new re...

### [When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement](https://arxiv.org/abs/2610.36826v1)

- **Authors:** Hao Chen, Yukun Yan, Ziyu Han, Ye He, Chuanzhe Guo, Shangzhan Li, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous agents increasingly depend on harnesses that govern interaction, memory, tools, and execution around large language models (LLMs). While recent work has begun to evolve these harnesses from execution experience, the supervision used to guide evolution often remains relatively static, making it difficult t...

### [Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?](https://arxiv.org/abs/2610.37276v1)

- **Authors:** Sichun Luo, Yi Huang, Mukai Li, Haochen Luo, Guanzhi Deng, Haibo Wang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language model (LLM)-driven agent scaffold evolution improves agent workflows through iterative candidate generation and evaluation. Evaluation both guides subsequent search and determines the final scaffold, but evaluating every candidate on the full task set incurs substantial execution costs. We investigate...

### [Words or Deeds? How LLMs Predict Users' Decisions in Human-Agent Dialogue](https://arxiv.org/abs/2610.36813v1)

- **Authors:** Baiqiao Zhang, Shuai Ma, Zhifeng Liao, Chao Zhou, Jianshu Wang, Yuhan Zhao, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Web systems increasingly predict users' decisions from what users say, yet when interests partly conflict, users may promise to cooperate to win the other side's cooperation and then not do so. Sales or service agents that rely on such promises may grant concessions to users who then do not keep their promises, at a...

### [Work Agents: Systems, Capabilities, and Optimization](https://arxiv.org/abs/2610.35845v1)

- **Authors:** Zishan Xu, Enjun Du, Mingqi Gao, Cheng Yang, Junhao Shen, Zirong Chen, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** As foundation models evolve from information generation to digital work execution, agents are increasingly capable of completing complex tasks across tools, applications, and workflows. However, existing research lacks a unified perspective on how agents reliably accomplish delegated work. To address this gap, we pr...

### [WorkFactory: Turning Professional Intents into Executable Work for Scalable Agent Training](https://arxiv.org/abs/2610.37161v3)

- **Authors:** Ziyang Zeng, Tingyang Chen, Jia Deng, Qiyao Wang, Shuo Tang, Yike Yang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Scaling supervised fine-tuning for working agents requires not only broad coverage of professional tasks, but also expert demonstrations that faithfully carry out professional workflows to completion. However, missing or inconsistent task information can disrupt expert demonstrations, weakening the resulting supervision. We introduce WorkFactory, a scalable task-construction framework that turns professional inten...

### [WorldAgent: Toward Executable and Event-Driven Interactive Worlds](https://arxiv.org/abs/2609.32692v2)

- **Authors:** Weixing Chen, Weipeng Zhang, Hongkuan Lin, Nan An, Qing Liu, Tao Pu, et al.
- **Date:** 2026-09-26
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Building interactive worlds demands more than realistic visuals or single-player scripts, yet global dynamics are rarely audited when authored by models themselves. Generative world model evaluations typically focus on local viewports without checking off-screen state, coding agent benchmarks often stop at delivery-time player loops, and hybrid pipelines seldom verify whether multi-actor rules hold beneath plausib...

### [Your Policy Is Secretly a Harness: The Decision Geometry of Agent Interfaces](https://arxiv.org/abs/2610.37255v2)

- **Authors:** Jian Mu, Ruibo Shen, Yao Shu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Language model agents are post-trained and deployed through a harness, the prompts, tools, and control logic that present a task to the model and execute its outputs. Harnesses are often revised and judged by how an already trained model performs under them, which assumes that what the model learned under one harness carries over to the next. We ask what a policy learns from its harness and what survives when the...

### [A First-Step Bias Restores Lost Diversity in Diffusion Model Distillation](https://arxiv.org/abs/2610.37110v1)

- **Authors:** Wenwu Tang, Dong Wang, Yun Cheng, Olga Saukh
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Distribution-matching distillation enables high-quality image generation in only a few denoising steps. However, distilled student models often map different initial noise samples to similar outputs under the same prompt. To locate where diversity is lost, we compare the teacher and student along the sampling trajec...

### [A First-Step Bias Restores Lost Diversity in Diffusion Model Distillation](https://arxiv.org/abs/2610.37110v1)

- **Authors:** Wenwu Tang, Dong Wang, Yun Cheng, Olga Saukh
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Distribution-matching distillation enables high-quality image generation in only a few denoising steps. However, distilled student models often map different initial noise samples to similar outputs under the same prompt. To locate where diversity is lost, we compare the teacher and student along the sampling trajectory. The largest measured reduction in the response to different initial noises occurs during the f...

### [A Mixture-Gated Theory of Anisotropic Representation Dynamics in Transformers](https://arxiv.org/abs/2610.23242v3)

- **Authors:** Nguyen Do, My T. Thai
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Small differences between internal representations can shrink or grow as they pass through a Transformer layer, affecting how information is preserved and how sensitive the model is to perturbations. Yet it remains unclear when changes in attention weights can turn a representation difference that would otherwise shrink into one that grows. We develop a Mixture-Gated Theory of Anisotropic Representation Dynamics t...

### [A theory of noisy linear recurrent neural network learning dynamics](https://arxiv.org/abs/2610.35785v1)

- **Authors:** John J. Vastola, Kanaka Rajan
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Biological neural networks are noisy: their dynamics involve difficult-to-predict fluctuations which are likely due not just to chaos, but also to a variety of low-level biophysical processes. Despite the omnipresence of intrinsic noise, its theoretical consequences are incompletely understood, especially in the con...

### [AgenticCity-Bench: Longitudinal Multimodal Observations of Urban Dynamics with Agentic Reasoning](https://arxiv.org/abs/2610.35293v1)

- **Authors:** Xiaofei Yu, Kailai Sun, Yanyu Mao, Baoshen Guo, Heye Huang, Yongcai Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** City systems are shaped by interactions among infrastructure, human activity, and environmental conditions. Existing earth observation and urban benchmarks are limited in unified modeling and in capturing their joint dynamics. We introduce AgenticCity-Bench, a longitudinal multimodal benchmark for multi-layer unifie...

### [Aligning Large Language Models for Safety in African Languages: A Case Study of Hausa](https://arxiv.org/abs/2610.37245v1)

- **Authors:** Valdini Douglace Lemofouet, Blessing Ngozi Uzor, Paula Chikaodinaka Anyanwu, Danielle Blanche Kapsa, Saminu Mohammad Aliyu, Seid Muhie Yimam, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Safety alignment research for large language models (LLMs) remains concentrated on high-resource languages, leaving open how existing alignment methods perform in low-resource, culturally distinct settings. We study this question for Hausa, a language spoken by more than 200 million people across West Africa. We int...

### [An Algebra of Transformers](https://arxiv.org/abs/2610.36795v1)

- **Authors:** Yong Wang, Zhiyan Wang, Hexiao Kang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On the theoretic analyses on transforms, they mainly focus on the computability analysis, such the Turing-completeness of unbounded precision transformers, the advantage of parallelizability of unbounded precision transformers and the limitations of bounded precision transformers. This paper give transformers an alg...

### [Audit Before You Update: Recording Artifacts and the Limits of Bounded Model Updates in MIMIC-IV ICU Prediction](https://arxiv.org/abs/2607.19020v6)

- **Authors:** Fatema Ferdous Tamanna, K. M. Merajul Arefin, Md. Abdul Masud
- **Date:** 2026-07-21
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Clinical prediction models in intensive care degrade as data shift, and regulators such as the FDA ask developers to specify bounded update protocols in advance. Evaluations of such protocols assume that apparent drift reflects clinical practice rather than changes in how the database records care. We test whether update strategies can be evaluated on unaudited ICU data, and whether a parameter-bounded update give...

### [Autonomous fixed-wing interception using reinforcement learning](https://arxiv.org/abs/2610.37470v2)

- **Authors:** Daan van Hamersveld, Ewoud Smeur, Iurii Kriachko
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Medium altitude, long endurance unmanned aerial systems such as Shahed-type strike drones are an unanswered threat in modern conflicts. Conventional air defense systems are too expensive to provide a feasible large-scale solution. Quadcopter interceptors are a cheap, battle-proven alternative, but their extremely limited flight time restricts them to low altitude targets at short range, whereas fixed-wing platform...

### [Balanced Sampling in Stochastic Multi-objective Bandits](https://arxiv.org/abs/2610.35551v1)

- **Authors:** Mengfan Xu
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** In stochastic multi-objective bandits, Pareto optimal arms may represent different trade-offs among objectives. Balanced sampling across them is important in practical settings such as online advertising. Yet, there seems to be little consensus on how to measure fairness, to our best knowledge. Achieving fairness is...

### [Beyond Parameter Protection: Fisher-Shaped EWC for Replay-Free Continual Learning](https://arxiv.org/abs/2610.37145v1)

- **Authors:** Liying Wang, Simone Magistri, Joost van de Weijer
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** In replay-free continual learning, Elastic Weight Consolidation (EWC) uses Fisher information matrix (FIM) to protect acquired knowledge by penalizing changes to historically important parameters. However, a local importance estimate at the retained solution does not in general characterize sensitivity after finite...

### [Beyond the Readout: A Latent Numerical Frame Shared Across Modality and Operation](https://arxiv.org/abs/2610.37422v1)

- **Authors:** Oriol Juan Sabater, Alex Ferrando de las Morenas, Pau Rodríguez, Xavier Suau
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** When a multimodal model computes 17+35 from text or 91-39 from a rendered image, it produces the same answer, 52. Does it use one internal concept of number for both, or separate machinery for each path? Similarity metrics such as RSA or CKA cannot settle this question. They give the same score to identical and to r...

### [CalibraRL: Confidence-Calibrated Reinforcement Learning for Mitigating Hallucinations in RAG](https://arxiv.org/abs/2610.35142v1)

- **Authors:** Qianchi Zhang, Hainan Zhang, Liang Pang, Hongwei Zheng, Zhiming Zheng
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) often produce plausible but incorrect answers, motivating reinforcement learning methods that reward correct answers, penalize incorrect answers, and allow abstention. However, fixed outcome-based rewards do not distinguish incorrect responses with different confidence levels or account...

### [CaLLM: Continual Adaptation of LLMs via Non-Parametric Adapter Routing](https://arxiv.org/abs/2610.36994v2)

- **Authors:** Bilge Celik, Anna Vettoruzzo, Joaquin Vanschoren
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Continual adaptation of large language models (LLMs) to evolving task distributions while mitigating catastrophic forgetting remains an open problem. Existing strategies often struggle to scale or lack a robust mechanism for zero-shot task-to-expert assignment. We introduce CaLLM, a framework that resolves these tensions by combining metric-based meta-learning with modular parameter isolation via lightweight adapt...

### [CaLLM: Continual Adaptation of LLMs via Non-Parametric Adapter Routing](https://arxiv.org/abs/2610.36994v2)

- **Authors:** Bilge Celik, Anna Vettoruzzo, Joaquin Vanschoren
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Continual adaptation of large language models (LLMs) to evolving task distributions while mitigating catastrophic forgetting remains an open problem. Existing strategies often struggle to scale or lack a robust mechanism for zero-shot task-to-expert assignment. We introduce CaLLM, a framework that resolves these tensions by combining metric-based meta-learning with modular parameter isolation via lightweight adapt...

### [CAMR: Compatibility-Aware Memory Replay for Continual Learning in Large Language Models](https://arxiv.org/abs/2610.36734v2)

- **Authors:** Jingpu Yang, Tianhao Li, Fengxian Ji, Yufeng Wang, Shuxin Zheng, Xiaoqing Zhang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Continual learning requires large language models to acquire new knowledge and capabilities while retaining what they have learned. Fine-tuning and replay support acquisition and retention, but deciding whether incoming examples need supervision and which historical examples to revisit remains a challenge. We propose Compatibility-Aware Memory Replay (CAMR), an adaptive framework that jointly controls current-exam...

### [CERO: Where and When to Allocate Rollouts for RL Post-Training](https://arxiv.org/abs/2610.09679v2)

- **Authors:** Yiming Zong, Yige Wang, Xing Hu, Jiashuo Jiang, Zuo-Jun Max Shen
- **Date:** 2026-10-07
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Adaptive rollout methods for group-relative reinforcement learning typically allocate a fixed per-update budget across prompts. We instead study how to coordinate a finite rollout budget over the entire training horizon. We formulate this problem using a concave surrogate utility of cumulative prompt exposure and introduce CERO, an online primal-dual scheduler for prompt admission and budget pacing. In our experim...

### [Conservative Dueling Bandits: Preference Learning under Baseline Constraints](https://arxiv.org/abs/2610.36708v1)

- **Authors:** Rohan Deb, Mohammad Ghavamzadeh, Arindam Banerjee
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Contextual dueling bandits learn from pairwise comparisons, the same feedback used to fine-tune language models from human preferences. Standard algorithms explore aggressively and can show users two poor options. We study conservative contextual dueling bandits, which require that, at every round, the cumulative sc...

### [Conversational Generalized Linear Bandits with Hybrid Feedback](https://arxiv.org/abs/2610.35262v1)

- **Authors:** Yurui Zou, Qirun Zeng, Jinhang Zuo
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Conversational bandits improve recommendations by actively querying users about key-terms to elicit their item preferences. However, existing methods typically assume homogeneous feedback for items and key-terms, using either absolute rewards or pairwise comparisons. In practice, item feedback often takes the form o...

### [Correlation-Aware Exploration for Long-Trace Reasoning](https://arxiv.org/abs/2610.34949v1)

- **Authors:** Junxing Hu, Zicheng Zhang, Zhiqian Zhang, Ai Han, Yifeng Zhang, Pengzhang Liu, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning models trained with Group Relative Policy Optimization (GRPO) now produce chains of thought thousands of tokens long, and recent studies reveal that such training is prone to policy collapse. Entropy regularization is the standard remedy, but it works by pushing probability mass away from the few tokens th...

### [CRIM: Composable and Reusable Item Memory for Efficient Personalized Retrieval](https://arxiv.org/abs/2610.35323v1)

- **Authors:** Haolin Li, Haipeng Zhang, Mang Li, Zhaohui Xia, Xun Zhu, Miao Li, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models incur substantial training and inference costs in personalized search and recommendation, as growing interaction histories lengthen request inputs and repeatedly expose the same item text to the model. We propose \textbf{C}omposable and \textbf{R}eusable \textbf{I}tem \textbf{M}emory (CRIM), a...

### [CRIM: Composable and Reusable Item Memory for Efficient Personalized Retrieval](https://arxiv.org/abs/2610.35323v1)

- **Authors:** Haolin Li, Haipeng Zhang, Mang Li, Zhaohui Xia, Xun Zhu, Miao Li, et al.
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models incur substantial training and inference costs in personalized search and recommendation, as growing interaction histories lengthen request inputs and repeatedly expose the same item text to the model. We propose \textbf{C}omposable and \textbf{R}eusable \textbf{I}tem \textbf{M}emory (CRIM), a framework that separates item-level semantic encoding from request-level history modeling. A small s...

### [DecoyCount: Evaluating Visual-Reasoning Misalignment in Counting](https://arxiv.org/abs/2610.34855v2)

- **Authors:** Qiuyi, Zhang, Zhen Xu, Jing Gu, Seojin Bang, Arnav Mohanty Das, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Visual counting benchmarks report whether vision-language models produce the correct number, but not whether errors arise from perception or reasoning. We introduce DecoyCount, a benchmark built from 1,586 real-world images with designed decoys across seven mechanisms, along with paired prompts: a neutral question, a matched alignment cue, and a novel multi-hop, multi-image question that situates the same counting...

### [Depth Improves Training-Time Scaling for Difficult Tasks in Deep Linear Networks](https://arxiv.org/abs/2610.35514v1)

- **Authors:** Taishi Watanabe, Ryo Karakida, Jun-nosuke Teramae
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Neural scaling laws describe the predictable power-law dependence of model performance on training time, dataset size, and model scale, with the exponents quantifying how performance changes with resources. Recent theory has shown how scaling exponents are shaped by the data distribution and the structure of the lea...

### [Depth through Recurrence: Towards Ultra-Efficient On-Device ASR](https://arxiv.org/abs/2610.37833v1)

- **Authors:** Chen Feng, Tianyi Xu, Ramchalam Kinattinkara Ramakrishnan, Yicheng Lin, Shaojie Zhuo, Zhaocong Yuan, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern automatic speech recognition (ASR) systems have achieved remarkable accuracy by scaling model depth and capacity, but at the cost of increased memory, energy, and computational demands. On edge devices where ASR is often most needed, such as watches and glasses, deploying such large models is infeasible due t...

### [Did the Model Use That? Counterfactual Training Boosts Self-Attribution in Language Models](https://arxiv.org/abs/2610.35295v1)

- **Authors:** Zikai Zhou, Jiacheng Sang, Yilin Xu, Yufei Jin, Monica S. Lam
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** A fundamental challenge for explainable and accountable language models is revealing how external information influences their answers. This paper examines whether models are self-attributive: that is, whether they indicate when -- and only when -- their responses to questions are influenced by information provided...

### [Did the Model Use That? Counterfactual Training Boosts Self-Attribution in Language Models](https://arxiv.org/abs/2610.35295v1)

- **Authors:** Zikai Zhou, Jiacheng Sang, Yilin Xu, Yufei Jin, Monica S. Lam
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** A fundamental challenge for explainable and accountable language models is revealing how external information influences their answers. This paper examines whether models are self-attributive: that is, whether they indicate when -- and only when -- their responses to questions are influenced by information provided alongside the question. Furthermore, we explore how self-attribution can be improved through counter...

### [Diffusion Policy with Behavioral Advantage Correction for Offline Reinforcement Learning](https://arxiv.org/abs/2608.02332v2)

- **Authors:** Botao Dong, Longyang Huang, Ning Pang, Hongtian Chen
- **Date:** 2026-08-03
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** In offline reinforcement learning (RL), the distribution shift between behavioral data and the learned policy can lead to erroneous \emph{Q}-value estimation, thereby misguiding the direction of policy optimization. To address this issue, we develop a behavioral advantage corrected policy evaluation (BAC-PE) approach, which utilizes the \emph{Q}-function of the behavior policy to correct the learned policy's \emph...

### [DocSkill: Skill-Integrated Agentic Reasoning for Multilingual Multi-Hop Document Question Answering](https://arxiv.org/abs/2610.36759v1)

- **Authors:** Jing Huang, Zhiya Tan, Changtao Miao, Shutao Gong, Yang Wang, Joey Tianyi Zhou, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multilingual multi-hop document question answering (MMHop-DocQA) requires locating and integrating evidence across complex layouts, document pages, and diverse languages. Existing approaches include single-pass processing and adaptive tool use, but learning to coordinate evidence acquisition, cross-page integration,...

### [Efficient Exact Unlearning for Federated Zeroth-Order Optimization](https://arxiv.org/abs/2610.35211v1)

- **Authors:** Weijun Yin, Yanqing Yao, Falko Dressler, Di Wang, Youming Tao
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Federated zeroth-order optimization (FedZOO) reduces the memory and communication costs of collaborative training for edge intelligence by avoiding backpropagation while communicating only random seeds and scalar coefficients. However, existing methods lack efficient mechanisms for exact unlearning to fully remove t...

### [Evaluating DeepSeek V4.1 Flash-1017 for loss of control and harmful manipulation risks](https://arxiv.org/abs/2610.35671v1)

- **Authors:** Yao Huang, Zhiyuan Zeng, Yu Wang, Zhitong Zhu, Dingcheng Duan, Hao Li, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** As frontier language models grow increasingly capable and autonomous, independent third-party evaluations are critical for characterizing their systemic safety risks. While closed-source releases are routinely accompanied by comprehensive system cards, open-weight models receive less scrutiny regarding frontier risk...

### [Feature Information Dynamics in Diffusion](https://arxiv.org/abs/2610.08626v2)

- **Authors:** Jia-Shu Pan, Tao Zhang, Yufei Huang, Yanjun Sheng, Tailin Wu
- **Date:** 2026-10-06
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion models generate data through a continuum of denoising problems, and are widely observed to reveal coarse structure before fine detail. Yet, this intuition is mostly empirical and qualitative. We introduce feature information dynamics, an information-theoretic framework for localizing when a feature is generated during diffusion. Using the I-MMSE identity, we connect the rate of feature mutual information...

### [Fewer Tokens, More Self-Teaching: On-Policy Self-Distillation for Extreme Visual Token Reduction](https://arxiv.org/abs/2609.32353v3)

- **Authors:** Junxian Li, Ruixuan Yang, Tianao Zhang, Tiange Xu, Weisheng Dong, Yulun Zhang
- **Date:** 2026-09-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Visual token reduction is an effective way to accelerate multimodal large language models (MLLMs), but performance deteriorates rapidly under extremely low token budgets. Existing work has explored both visual-token selection and training-based adaptation to reduced visual inputs. We take a step further by asking how a heavily compressed MLLM should learn from the states induced by its own generations. This settin...

### [FinRiskAtlas: A Decision-Aligned Benchmark for Financial Risk Review and Evidence Seeking](https://arxiv.org/abs/2608.25325v2)

- **Authors:** Suyang Zhong, Jingzhe Zhu, Qi Xu, Liyao Sun, Yin Wang, Qingqing Sun, et al.
- **Date:** 2026-08-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Financial risk review requires more than knowledge of financial rules: a model must produce supported outputs from available evidence and decide when to seek additional information. We introduce FinRiskAtlas, an expert-reviewed Chinese-language benchmark for evaluating these complementary capabilities. Its static component contains 9,742 instances across 42 knowledge families and eleven review operations. Each ope...

### [Frequency-Uniform Log-Regret Reinforcement Learning for Diffusions](https://arxiv.org/abs/2610.36758v1)

- **Authors:** Jose Blanchet, Lutong Hao, Renyuan Xu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** High-frequency control problems are often studied through time discretization, but refining the timestep $δ$ increases the discrete horizon $H=T/δ$ and can make standard finite-horizon regret guarantees deteriorate even when the physical horizon $T$ is fixed. We study episodic value-based reinforcement learning for...

### [From Questions to Queries to Insights: A Schema-Grounded Agentic Workflow for Natural-Language Crash Data Analysis](https://arxiv.org/abs/2610.35054v1)

- **Authors:** Jingwen Zhu, Keshu Wu, Steven T. Parker, Bin Ran, David A. Noyce
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Transportation agencies maintain extensive crash databases to identify safety priorities, evaluate countermeasures, and guide resource allocation. Making these data accessible to practitioners requires flexible ways to translate analytical questions into reliable results. Existing dashboards support predefined analy...

### [From Solver Trajectories to Teaching Trajectories: Cognition-Aligned Reasoning Distillation](https://arxiv.org/abs/2610.36445v1)

- **Authors:** Yashuo Luo, Qianren Mao, Ziqi Qin, Junnan Liu, Haitao Li, Qili Zhang, et al.
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Knowledge distillation from large reasoning models (LRMs) often uses raw teacher trajectories as supervision. However, this practice creates a mismatch between the goal of distillation and the nature of teacher trajectories. Advanced LRMs typically improve their reasoning capabilities through reward-driven post-training, such as RLHF. This training optimizes them as strong solvers, rather than as teachers that pro...

### [Game theory of academic effort and hiring in the age of AI](https://arxiv.org/abs/2610.35802v1)

- **Authors:** Saptarshi Pal, Peter S. Park
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Many academic disciplines (in particular, mathematics and the theoretical sciences) face difficult questions about how to adapt their practices to the rise of highly capable artificial intelligence (AI). Before AI, a well-written research paper with a strong theoretical result acted as a reliable signal that its aut...

### [Gaussian Process Bandits for Constraint Black Box Lever Optimization](https://arxiv.org/abs/2610.36935v1)

- **Authors:** Bram van den Akker, Hidde Fokkema, Anastasiia Kornilova
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Optimizing discrete allocation weights across competing segments of a shared budget is a fundamental challenge in resource-constrained, sequential decision-making environments. In practice, this optimization is often hindered by delayed, noisy, and aggregate feedback, alongside strict operational constraints on how...

### [Generative Replay for Equilibrium Propagation: Toward Edge-Friendly Continual Learning in Hopfield Networks](https://arxiv.org/abs/2610.37139v1)

- **Authors:** Victor Cook, Gilles Sassatelli, Thierry Gil, Mohamed Watfa, Marina Reyboz
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Equilibrium Propagation (EqProp) offers a biologically grounded and hardware-aligned alternative to backpropagation for training Hopfield Networks. However, its behavior in continual learning settings remains largely unexplored. This work confronts catastrophic forgetting in EqProp-trained Hopfield Networks from the...

### [Global $\mathcal{O}\left(k^{-2}\right)$ Convergence of Multilevel Gradient-Regularized Newton Methods](https://arxiv.org/abs/2610.35195v2)

- **Authors:** Nick Tsipinakis, Matthias Voigt
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We develop and analyze multilevel gradient-regularized Newton methods for unconstrained convex optimization with Lipschitz-continuous Hessians. By computing Newton corrections in lower-dimensional subspaces, the proposed methods aim to reduce computational costs while preserving the global $\mathcal{O}\left(k^{-2}\right)$ convergence rate in function values of the full-space method. To establish this rate for mult...

### [GPDPO: Learning from Reward Conflicts via Group Pareto-Dominance Policy Optimization](https://arxiv.org/abs/2610.35480v1)

- **Authors:** Zixuan Xu, Haoxuan Chen, Jiangxin Sun, Jian-Fang Hu
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-reward reinforcement learning offers a promising framework for aligning large language models (LLMs) with diverse objectives, but conflicting reward signals can induce ambiguous update directions and hinder stable optimization. Existing approaches address such conflicts through reward reweighting, gradient coo...

### [Hierarchical Low-Rank Reparameterization for Parameter-Efficient](https://arxiv.org/abs/2610.37068v1)

- **Authors:** Rong Huang, Yi Xiong, Yuan-Yuan Cheng, Xiao-Ming Fu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Parameter-efficient fine-tuning (PEFT) methods adapt large models by introducing a small number of trainable parameters. However, we find that these parameters still contain redundancy and can be further compressed while maintaining strong task performance. To this end, we propose a novel hierarchical low-rank repar...

### [High-resolution tactile observation makes hidden racket-control mechanisms learnable](https://arxiv.org/abs/2610.35563v1)

- **Authors:** Haoyang Tian, Zhengwei Li, Houcheng Li, Xu Yang, Peigeng Gu, Xinyue Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Experts can master fine hand-object manipulation skills, yet limited conscious perception of rapid tactile interactions hinders their ability to articulate the underlying control mechanisms. Badminton racket control requires rapid, fine hand-force coordination, providing a demanding testbed for uncovering these mech...

### [HiLo-RD: Cross-Budget Self-Distillation for Masked Diffusion Language Models](https://arxiv.org/abs/2610.36901v1)

- **Authors:** Xiang Li, Chengting Yu, Jungang Li, Yilun Zheng, Junzhuo Li, Xingyao Zhang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We propose HiLo-RD (High-to-Low Budget Representation Distillation) to improve masked diffusion language models (MDLMs) under a limited generation budget. Unlike autoregressive models, MDLMs choose both what to generate and where to commit it. This creates two coupled challenges: predicting useful content before rea...

### [How Much Does the Hint Matter? Scope Conditions for Hindsight Self-Distillation in Financial Reasoning](https://arxiv.org/abs/2610.36082v1)

- **Authors:** Johnny Yu, Cyril Gorlla
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Financial institutions operating under data-residency constraints are restricted to open-weight models small enough to locally host, which trail frontier systems on multi-step quantitative reasoning. On-policy distillation narrows such gaps by supervising a student on its own rollouts, but traditional OPD requires a strong external teacher, and on-policy self-distillation (OPSD) conditions on a full reference solu...

### [Improving Reasoning with Rollout Agreement for Group-Based Policy Optimization](https://arxiv.org/abs/2610.34951v1)

- **Authors:** Sohyun Son, Yerim Hong, Jaeyun Park, Mujeen Sung
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent methods for Reinforcement Learning with Verifiable Rewards (RLVR) use rollout diversity to improve reasoning performance or training efficiency. Despite these gains, the extent to which differences among correct-answer rollouts reflect useful alternative reasoning or unresolved errors remains poorly understoo...

### [Integrate the Reward, Don't Sample It: Window Likelihood for Interruptions and Backchannels in Full-Duplex Speech Models](https://arxiv.org/abs/2610.35581v4)

- **Authors:** Guoqiang Hu, Lichao Zhang, Yizhou Peng, Yuhao Luo, Haifeng Hu, Zhongqian Sun, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** When a user talks over a full-duplex dialogue model, it must decide whether the user is interrupting (stop) or backchannelling (carry on). Post-training can improve this discrimination or change how readily it stops. In our GRPO runs the second dominates: no configuration lowers both error rates on more than one model, and two released checkpoints discriminate no better than their bases. We trace this partly to ho...

### [Is Token Confidence Just Chain Length? A Signal-Processing Audit of Reasoning Traces](https://arxiv.org/abs/2610.36709v1)

- **Authors:** Pragna Mallappa
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning language models answer math problems by writing long chains of thought, and sampling many chains per problem and taking a majority vote raises accuracy at a large cost in generated text. A popular way to cut that cost scores each chain by the model's confidence in each token it writes, where a token is a w...

### [Latent Visual Contrastive Reasoning with Multi-Branch Exploration](https://arxiv.org/abs/2610.36809v1)

- **Authors:** Kegeng Tang, Jingbo Wang, Yangming Zhang, Huanshu Zhang, Shaogang Ren, Zihao Wang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models have made substantial progress in visual question answering, but complex visual reasoning often requires locating and comparing multiple pieces of question-relevant visual evidence. Existing methods that move intermediate reasoning into the visual latent space usually follow a single...

### [Learning Quality-Controllable Robot Policies with Iterative Hindsight Relabeling](https://arxiv.org/abs/2610.37393v2)

- **Authors:** Sinjae Kang, Dong Kyu Shin, Jaehong Kim, Kamin Lee, Hyoeun Kim, Kaixin Wang, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Robot policy evaluation often relies on a binary success signal for task completion. In real-world deployment, however, desired execution behaviors are also defined by quality attributes such as execution speed and motion smoothness, which need to be dynamically controlled according to task requirements. To address this, we introduce Quality-Controllable Policy (QCP), a robot policy that enables inference-time con...

### [Learning When to Commit: Schedule Distillation for Fast Diffusion Language Models](https://arxiv.org/abs/2610.35804v1)

- **Authors:** Aidar Myrzakhan, Zhiqiang Shen
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion large language models (dLLMs) can generate multiple tokens in parallel, but often require many decoding rounds to complete a response. Efficient generation depends not only on which tokens are easy to predict, but also on how committing to them helps predict the remaining positions. A highly predictable token may provide little useful context, while revealing a less predictable token can help several oth...

### [Learning When to Commit: Schedule Distillation for Fast Diffusion Language Models](https://arxiv.org/abs/2610.35804v1)

- **Authors:** Aidar Myrzakhan, Zhiqiang Shen
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion large language models (dLLMs) can generate multiple tokens in parallel, but often require many decoding rounds to complete a response. Efficient generation depends not only on which tokens are easy to predict, but also on how committing to them helps predict the remaining positions. A highly predictable token may provide little useful context, while revealing a less predictable token can help several oth...

### [Live-OPSD: On-Policy Self-Distillation for Proactive Streaming Large Video Models](https://arxiv.org/abs/2610.36959v1)

- **Authors:** Kaixuan Du, Xin Wan, Dai Guan, Ming Chen, Xiaoxi Jiang, Guanjun Jiang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Streaming multimodal assistants must make response decisions while events are still unfolding. They need to recognize when the available evidence warrants a response, produce an appropriate continuation, and remain silent otherwise. Supervised fine-tuning learns from recorded assistant turns, but does not directly t...

### [Live-OPSD: On-Policy Self-Distillation for Proactive Streaming Large Video Models](https://arxiv.org/abs/2610.36959v1)

- **Authors:** Kaixuan Du, Xin Wan, Dai Guan, Ming Chen, Xiaoxi Jiang, Guanjun Jiang
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Streaming multimodal assistants must make response decisions while events are still unfolding. They need to recognize when the available evidence warrants a response, produce an appropriate continuation, and remain silent otherwise. Supervised fine-tuning learns from recorded assistant turns, but does not directly train on the response prefixes produced by the evolving policy itself. We introduce Live-OPSD, an on-...

### [LoopFold: Parallelizing Recurrent Depth in Looped Transformers](https://arxiv.org/abs/2610.35556v1)

- **Authors:** Feichen Song, Boyi Zeng, Yiqin Hao, Shixiang Song, He Li, Yizhou Yang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped Transformers increase computation per token by repeatedly applying a shared backbone, offering a way to improve language modeling and downstream task performance at a fixed backbone parameter count. However, each loop depends on the preceding loop, so increasing recurrent depth also increases decoding latency...

### [Making Reasoning Visible: Configuration-Aware Diagnostic Modeling for Adaptive Scaffolding in Structured Reasoning Tasks](https://arxiv.org/abs/2610.35609v1)

- **Authors:** Trystan Geoffre, Zheng Yuan, Thierry Geoffre
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Modeling the latent, multi-step reasoning processes of learners is a core challenge for adaptive tutoring systems, which often rely on simple right/wrong answers rather than understanding how students think. Instantiated here for grammatical reasoning, this study introduces a diagnostic framework that makes students...

### [Making Reasoning Visible: Configuration-Aware Diagnostic Modeling for Adaptive Scaffolding in Structured Reasoning Tasks](https://arxiv.org/abs/2610.35609v1)

- **Authors:** Trystan Geoffre, Zheng Yuan, Thierry Geoffre
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Modeling the latent, multi-step reasoning processes of learners is a core challenge for adaptive tutoring systems, which often rely on simple right/wrong answers rather than understanding how students think. Instantiated here for grammatical reasoning, this study introduces a diagnostic framework that makes students' step-by-step problem-solving visible by analyzing their action sequences in an interactive learnin...

### [Multi-Objective Reinforcement Learning Using Routed Ensembles and Trajectory Attribution](https://arxiv.org/abs/2610.35733v1)

- **Authors:** Zhenshuo Zhang, Ruoxuan Xiong, Hongyang R. Zhang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-objective reinforcement learning is a fundamental problem for modern AI, with applications spanning post-training, reasoning models, and robotic control. A central challenge is to learn policies that balance competing objectives, such as helpfulness versus honesty in safety and alignment, or speed versus energ...

### [Muse: Representation Geometry of Muon Beyond Normalized Momentum](https://arxiv.org/abs/2607.14536v2)

- **Authors:** Da Chang, Qiankun Shi, Lvgang Zhang, Di He, Yaoshuai Ma, Ganzhao Yuan, et al.
- **Date:** 2026-07-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Muon applies a spectral transformation to matrix momentum, whereas normalized SGD with momentum (nSGDM) normalizes its vectorized form. We introduce \method{} to isolate what matrix representation contributes beyond vector normalization by varying matrix shape and entry organization while keeping parameters and momentum in their native coordinates. In 130M and 600M language-model pretraining, order-preserving resh...

### [Not One Belief: Answer Payloads, Persistence, and Dissociated Confidence Signals in Conversational Question Answering](https://arxiv.org/abs/2610.35694v1)

- **Authors:** Duc-Vinh Tran
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Conversational QA systems should fix errors when users push back and signal which answers to trust. We split each follow-up into its speech act (re-ask, agree, or challenge) and its payload (an answer string, correct or not), and measure four confidence signals on the same transcripts: verbalized confidence, length-...

### [Omni-InteractScope: Benchmarking Proactive and Agentic Interaction in Continuous Omnimodal Streams](https://arxiv.org/abs/2610.35439v1)

- **Authors:** Yinsong Yan, Ling Wang, Yuxuan Wang, Yifan Yang, Ruiyang Xu, Junming Lin, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Omnimodal large language models (Omni-LLMs) are increasingly expected to assist users while observing continuous audiovisual streams. However, existing evaluations provide limited insight into how reliably these models connect stream evidence and user needs to timely, sustained interventions. We introduce \textbf{Om...

### [On the Principles Behind Neural Network Optimizers](https://arxiv.org/abs/2608.16760v3)

- **Authors:** Yushun Zhang
- **Date:** 2026-08-17
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reliable optimization is central to neural network (NN) training, yet Adam, the default optimizer for modern LLMs, rests on a fragile foundation. This thesis develops a principled grounding for Adam and motivates new designs. First, we revisit Adam's divergence--convergence debate and show the existence of a problem-dependent phase transition: with properly chosen, batch-size-dependent hyperparameters, Adam conver...

### [On the stability of learning](https://arxiv.org/abs/2610.35856v1)

- **Authors:** John J. Vastola
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Learning algorithms are usually analyzed under the assumption that informative gradients are continuously available. But this is not always true---learning signals in biological neural networks, for example, may be sparse, local, and only intermittently available at any given synapse. In this work, we show that if g...

### [One-Shot Federated Model Editing for Device Dynamics at the Edge](https://arxiv.org/abs/2610.35212v1)

- **Authors:** Youming Tao, Weijun Yin, Huanyi Xie, Yanqing Yao, Dongxiao Yu, Xiuzhen Cheng, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Standard federated learning (FL) requires persistent device connectivity across multiple communication rounds, making it unsuitable for dynamic environments such as vehicular networks, where devices frequently join and leave. One-shot FL offers a promising alternative by completing training in a single communication...

### [PhysEvolve: Verifier-grounded Self-evolution for Physical Reasoning with Executable Worlds](https://arxiv.org/abs/2610.34921v1)

- **Authors:** Jinyuan Hu, Yilei Jiang, Chen Tang, Minghong Cai, Xinran Liu, Xiangyu Yue
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Physical reasoning underpins how embodied systems understand and act in the physical world, yet vision-language models (VLMs) remain unreliable on questions about dynamics and physical causality. Progress is critically constrained by the scarcity of grounded counterfactual training data, as observational videos capt...

### [Probing the phon* representations of the Mimi codebooks](https://arxiv.org/abs/2610.35432v1)

- **Authors:** Artem Saloev, Nicolas Ballier, Erin Pacquetet
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Neural audio codecs are increasingly used to encode speech for integration with large language models. This paper investigates the phonetic representations in the first codebook (CB0) of the Mimi codec. ABX style evaluation is poorly suited to Mimi fixed 80 ms tokenization window, which often spans multiple phonemes...

### [Proposing Better Rollouts for On-Policy Distillation](https://arxiv.org/abs/2610.36477v2)

- **Authors:** Sirui Chen, Yunzhe Qi, Haobo Xu, Jiaru Zou, Mengting Ai, Zihao Li, et al.
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) improves language-model post-training by letting the student learn from its own sampled trajectories under teacher supervision, aligning the training process with inference-time behavior. However, the rollout policy in OPD is usually treated as fixed: each round samples directly from the current student. We show that this choice can create a compounding teacher--student mismatch, becau...

### [Protoreasoning in Tiny Transformers](https://arxiv.org/abs/2608.04980v2)

- **Authors:** Eduardo Valle, Fergal Reid
- **Date:** 2026-08-05
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We show that tiny transformers can profitably employ a simple form of chain of thought, which we call protoreasoning, allowing us to study step-by-step reasoning on ~1M-parameter models and opening up opportunities for much more detailed experimentation and analysis than is feasible for larger models. Current large language models exhibit impressive step-by-step reasoning, but we have yet to understand its general...

### [PsyJev: Psychological Analysis via System-1 Judgment](https://arxiv.org/abs/2610.36689v1)

- **Authors:** Fangyuan Liu, Sirui Zhao, Xiaohao Wang, Guo Cheng, Peng Zhang, Enhong Chen
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-disclosures on the Web support diverse psychological analyses, from recognizing expressed experiences to identifying symptom-relevant information. We study a shared, question-conditioned decision interface for this heterogeneous problem in content analysis. We organize PsyJudgeBench, comprising 13 annotated dat...

### [Quantifying the failure of symmetry learning in linear diffusion models due to initialization and finite-sample effects](https://arxiv.org/abs/2610.35720v1)

- **Authors:** John J. Vastola, Kanaka Rajan
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Data distributions often possess one or more symmetries: for example, all orientations of any specific dog are included in the distribution of all possible dog pictures. Despite the omnipresence of such symmetries, modern generative modeling approaches may fail to incorporate or learn them, which can lead to lower s...

### [Recall or Relearn? A Mixture of In-Context Experts for Recurring Concept Drift](https://arxiv.org/abs/2610.36585v1)

- **Authors:** Zhangkai Wu, Xu Zhang, Zhihong Cui, Yiqi Wang, Yi Zhang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Tabular foundation models (TFMs) are being applied to Web data streams such as network intrusion detection, where they adapt by updating the labelled rows of their context without retraining. When a past concept returns after leaving the context, a TFM faces a recall-or-relearn decision between restoring stored rows...

### [Reinforcement learning for constrained stochastic linear--quadratic control in continuous time](https://arxiv.org/abs/2610.34995v1)

- **Authors:** Weiping Wu, Qitong Pan, Xun Li, Peng Wu
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study continuous-time stochastic linear--quadratic control with a scalar state and nonnegative control constraints. With quadratic running costs, randomized exploration can change the optimal mean feedback. We introduce an auxiliary problem without entropy in which the conditional policy mean is nonnegative and t...

### [Reward-Guided RRT* for Budgeted Task and Motion Planning](https://arxiv.org/abs/2610.35289v1)

- **Authors:** Vinícius Araújo de Oliveira, Gabriel Ferreira Mendes Lourenço, Paulo L. J. Drews-Jr, Armando Alves Neto, Douglas G. Macharet
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Robotic missions involving spatially distributed tasks often require jointly selecting rewarding locations and planning feasible motions under limited travel budgets. This paper proposes Reward-Guided RRT*, a new sampling-based framework that constructs a budget-feasible mission through a sequence of locally joint t...

### [Selectable Headroom: How Much Best-of-N Can Gain in World Action Models and Where to Find It](https://arxiv.org/abs/2610.37196v2)

- **Authors:** Haojia Gao, Yue Cao, Yumin Liu, Haohua Que, Mingkai Liu, Guanqiu Guo, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** World action models (WAMs) enable test-time action selection by predicting the consequences of candidate actions. But how much can selection improve a fixed policy? Standard oracle estimates execute each candidate once and select the best realized outcome, mixing candidate quality with continuation randomness. We introduce a denoised counterfactual protocol that uses reproducible branching and held-out continuatio...

### [Self-Regularized Flow Language Models](https://arxiv.org/abs/2610.37115v1)

- **Authors:** Theodoros Kouzelis, Spyros Gidaris, Nikos Komodakis
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We introduce SERF (Self-Regularized Flow Language Models), a simple self-supervised framework for improving continuous diffusion language models by exploiting the denoising trajectory itself. While continuous flow-based language models offer a promising alternative to autoregressive generation, their training object...

### [Self-Regularized Flow Language Models](https://arxiv.org/abs/2610.37115v1)

- **Authors:** Theodoros Kouzelis, Spyros Gidaris, Nikos Komodakis
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We introduce SERF (Self-Regularized Flow Language Models), a simple self-supervised framework for improving continuous diffusion language models by exploiting the denoising trajectory itself. While continuous flow-based language models offer a promising alternative to autoregressive generation, their training objectives typically rely on supervision from clean target tokens, leaving the denoising trajectory undere...

### [SEMA-Auto: Sighted and Efficient Multi-Turn Attack with Autonomy](https://arxiv.org/abs/2610.35743v2)

- **Authors:** Mingqian Feng, Xiaodong Liu, Weiwei Yang, Chenliang Xu, Jialin Song, Qiyao Ma, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Existing jailbreak attackers fall into two classes: static planners fix their single- or multi-turn adversarial plans in advance, remaining simple but losing sight of the victim's replies, wasting turns and limiting transferability; interactive generators read each victim reply to generate the next-turn attack but require in-loop evaluators for success signals or hints, incurring substantial costs and inflated per...

### [Sequential Capacity of Quantum Processes with Finite Memory](https://arxiv.org/abs/2610.02068v4)

- **Authors:** Yibin Wang
- **Date:** 2026-10-01
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** How much can adaptive experiments reveal about a quantum process whose memory is fixed but whose transitions may change with time? An experiment runs a tester in fresh runs, within which the experimenter may keep private quantum memory, and asks on which side of a threshold the acceptance probability lies. The sequential capacity is the largest number $L$ of successive such yes-or-no questions, each chosen after t...

### [SetGRPO: Calibrating Grader-Induced Policy Optimization](https://arxiv.org/abs/2610.36807v2)

- **Authors:** Jiale Huang, Zixu Li, Zhiwei Chen, Zhiheng Fu, Jinhe Bi, Yupeng Hu
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rubric-based reinforcement learning uses fine-grained grader feedback to train large language models on open-ended tasks, but grader randomness can alter GRPO updates in ways that score discrepancies alone cannot characterize. Because GRPO jointly normalizes rewards within each response group and combines the resulting training coefficients with response-level gradients, a scoring discrepancy can shift the coeffic...

### [Should Pseudo-Labels Share Mini-Batches with Labeled Examples? Semi-Supervised Continual Active Learning with Limited Training Cost](https://arxiv.org/abs/2610.35345v1)

- **Authors:** Shiqi Zhang, Tuomas Virtanen
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Active learning (AL) reduces annotation by querying informative examples. Continual active learning (CAL) also cuts the training cost, the total number of gradient steps, by training one model across AL rounds with a fixed number of mini-batch steps per round. Pseudo-labels add supervision without annotation, but th...

### [SimEvolve: Self-Evolving Simultaneous Speech Translation Capabilities from Offline Data Without Explicit Latency Optimization](https://arxiv.org/abs/2610.35042v2)

- **Authors:** Haotian Tan, Hiroki Ouchi, Sakriani Sakti
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Simultaneous speech translation aims to translate ongoing speech with low latency while preserving translation quality. Recent studies formulate large language model-based simultaneous translation as a multi-turn dialogue task, achieving strong efficiency and quality. However, existing approaches typically rely on synthesized read/write trajectories or explicit joint optimization of quality and latency. Beyond ali...

### [StateLoop: Persistent State for Looped Transformers](https://arxiv.org/abs/2610.35544v1)

- **Authors:** Feichen Song, Boyi Zeng, He Li, Shixiang Song, Yiqin Hao, Zitong Wang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped Transformers offer a parameter-efficient approach to language modeling by repeatedly applying a shared backbone. Vanilla looped Transformers use each backbone output directly as the input to the next iteration. These outputs may contain information useful several iterations later, but retaining it across the...

### [Streaming Recurrent Memory](https://arxiv.org/abs/2610.34833v1)

- **Authors:** Mohamed Elsayed, Minh Pham, A. Rupam Mahmood
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Natural intelligence learns from a continuous stream of sensorimotor experience: data can arrive at high bandwidth, and behavior adapts to feedback as soon as it arrives, even when it is delayed. In contrast, most modern deep learning systems rely on stored datasets, replay buffers, and retained contexts through whi...

### [Subspace Crystallization in Grokking: Rank Compression Tracks the Phase Transition](https://arxiv.org/abs/2610.35112v2)

- **Authors:** Shlok Mehendale, Paras Chopra
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Grokking describes understanding something deeply and intuitively. In neural networks, it is the phenomenon where a network generalizes long after memorizing its training data. This delay has been linked to a fall in the effective rank of the network's weight matrices, but whether this rank compression drives grokking or follows it is still unresolved. We study a mean-field MLP and a one-layer transformer trained...

### [SVD-Attention: Efficiently Analyzing Attention Blocks in Transformers](https://arxiv.org/abs/2610.34971v1)

- **Authors:** Debopam Sanyal, Hongjie Chen, Riya Elizabeth Kuriyan, Arth Tak, Divya Kothandaraman, Akshay Mehra, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Pretrained transformers spend a large share of their inference compute inside self-attention, yet the per-head query-key interaction is structurally low-rank by construction. We ask a diagnostic question: across layers and architectures, which heads actually use the full rank budget on real data, and which do not? W...

### [ThinkWorld: World Imagination Reinforces Chain-of-Dynamics Reasoning](https://arxiv.org/abs/2610.37666v1)

- **Authors:** Chaehyun Kim, Chi-Pin Huang, Jisoo Kim, Min-Hung Chen, Yu-Chiang Frank Wang, Seungryong Kim, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-Language-Action (VLA) models have made substantial progress in robotic manipulation, but their generalization remains constrained by the diversity and coverage of action-labeled robot demonstrations. Human videos provide much broader behavioral and environmental experience, while learning from them faces a fu...

### [TRACE: Memory-Efficient Time Series Class-Incremental Learning via Temporal-Spectral Reconstruction](https://arxiv.org/abs/2610.35727v1)

- **Authors:** Junhui Mao, Junru Zhang, Liming Ye, Cheng Peng, Haoran Shi, Xiaoli Tang, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** evaluation
- **Abstract summary:** Web-connected sensing applications continuously generate multivariate time series with evolving behavioral categories, making Time Series Class-Incremental Learning (TSCIL) essential for adapting to new classes without forgetting previously acquired knowledge. However, preserving diverse and evolving class distribut...

### [Trainable Boundary-Keeping Where No Formal Answer Exists: A Controlled Knock-In Study of Reward Training in Evidence-Sufficiency Judgment](https://arxiv.org/abs/2610.35226v1)

- **Authors:** YaJie Yin
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning-tuned and reward-trained models are often assumed to verify more reliably because they reason longer or receive correctness signals. We test this in evidence-sufficiency judgment: deciding whether available information actually supports a causal claim, a domain with no decidable correctness reward. Using a...

### [Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges](https://arxiv.org/abs/2610.35193v1)

- **Authors:** Jiayue Pu, Ang Gao, Jinyi Bai, Qipeng Wang, Tongyu Wen, Jiahao Zhao, et al.
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** AI systems built around large models increasingly use experience and feedback to make persistent changes to models, prompts, memories, tools, and workflows. Recursive self-improvement (RSI) extends this process to inductive biases and to the mechanisms that govern future updates, which can themselves be revised and...

### [Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges](https://arxiv.org/abs/2610.35193v1)

- **Authors:** Jiayue Pu, Ang Gao, Jinyi Bai, Qipeng Wang, Tongyu Wen, Jiahao Zhao, et al.
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** AI systems built around large models increasingly use experience and feedback to make persistent changes to models, prompts, memories, tools, and workflows. Recursive self-improvement (RSI) extends this process to inductive biases and to the mechanisms that govern future updates, which can themselves be revised and reused across improvement cycles. Yet self-modification alone does not guarantee trustworthy improve...

### [Uncovering Shortcut Amplification in Video RLVR through the Lens of Perceptual Uncertainty Collapse](https://arxiv.org/abs/2610.37211v1)

- **Authors:** Jiafeng Liang, Xianhao Ou, Tao Ren, Rongchuan Mu, Runxuan Liu, Dandan Tu, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) has emerged as an effective post-training paradigm for enhancing the video reasoning capability of Large Multimodal Models (LMMs). Despite its empirical effectiveness, we show that outcome-level optimization can introduce an undesirable shortcut amplification eff...

### [UTA: Universal Training Adaptive Learning Rate Decay](https://arxiv.org/abs/2610.35113v1)

- **Authors:** Anda Tang, Junjie Wang, Xuanlin Yang, Cong Fang, Zhouchen Lin
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Learning rate decay (LRD) is critical for training high-performance models, yet most designs remain empirically driven. Although the Universal Budget Aware (UBA) LRD offers a theoretical framework, its reliance on SGD dynamics limits its applicability to modern Adam-type optimizers and leaves its key `optimization d...

### [VaLoP: Value Gradient Lookahead and Pullback for Reward-Guided Diffusion](https://arxiv.org/abs/2610.35607v1)

- **Authors:** Kwanyoung Kim
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reward guidance steers a pretrained diffusion or flow model toward images or actions that a reward model prefers, at sampling time and without retraining the model for each reward. It follows the gradient of a value function, the expected reward given the noisy state. The two common estimates of this gradient, gradi...

### [Variable-Length Feedback Coding With Universal Decoding and Bandit Channel Selection](https://arxiv.org/abs/2610.36818v1)

- **Authors:** Recep Can Yavas
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study variable-length feedback (VLF) coding over $K$ additive white Gaussian noise (AWGN) channels whose noise variances are unknown to both terminals but lie in a known interval. The receiver selects one channel at each time, conveys the selection over noiseless feedback, and must learn the channel qualities whi...

### [Watermark Basins: Black-Box Detection of Distilled LLMs](https://arxiv.org/abs/2610.37266v1)

- **Authors:** Hongyan Chang, Hady Elsahar, Tom Sander, Pierre Fernandez, Saeed Mahloujifar, Sylvestre-Alvise Rebuffi, et al.
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Proprietary language models and their reasoning traces are vulnerable to API-based distillation, where an adversary trains a student model on the teacher model's outputs. To obtain evidence of distillation, model providers can watermark the teacher's outputs, aiming to leave a radioactive signal in the student's out...

### [Weakness Localization Is Not Enough: State-Aware Recursive Knowledge Improvement for Large Language Models](https://arxiv.org/abs/2610.36811v1)

- **Authors:** Runze Jiang, Yan Wang, Boran Jin, Bingyu Zhu, Longtao Huang
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Knowledge improvement in large language models is shifting from predefined knowledge incorporation pipelines toward evaluation-guided updating. Existing methods use evaluation to localize model-specific knowledge weaknesses and guide targeted post-training. However, identifying what to improve does not necessarily p...

### [Weakness Localization Is Not Enough: State-Aware Recursive Knowledge Improvement for Large Language Models](https://arxiv.org/abs/2610.36811v1)

- **Authors:** Runze Jiang, Yan Wang, Boran Jin, Bingyu Zhu, Longtao Huang
- **Date:** 2026-10-27
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Knowledge improvement in large language models is shifting from predefined knowledge incorporation pipelines toward evaluation-guided updating. Existing methods use evaluation to localize model-specific knowledge weaknesses and guide targeted post-training. However, identifying what to improve does not necessarily provide sufficient information for deciding how to improve it. The same localized weakness can be com...

### [What Outcome RL Buys: Finishing, Reliability, Rarely Reach](https://arxiv.org/abs/2610.34894v1)

- **Authors:** Shan Yang
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Outcome RL raises pass@1 but not pass@k at large k (Yue et al., 2025). But every pass@1 is scored under a token budget. Every recipe also trains under one. On physics and math problems at fixed token budgets, we compare the pass@1 of 20 released RL models (1.5B to 32B) with that of the thinking models they started f...

### [What the Primary Lund Plane Omits: A Model-Stitching Diagnosis of a Jet-Tagger Representation Gap](https://arxiv.org/abs/2610.37137v1)

- **Authors:** Saurabh Rai, Sanmay Ganguly
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Lund-plane and Particle Transformer (ParT) jet taggers can differ in performance because one representation is weaker, or because a weaker downstream computation reads an adequate one. Standalone performance cannot separate these. Model stitching can: it links the frozen early layers of one network to the frozen lat...

### [When History Helps and Hurts: Selective History Use across Multimodal Turns](https://arxiv.org/abs/2610.11948v3)

- **Authors:** Shuoyang Sun, Kerui Gu, Hao Fang, Shaoli Huang, Bin Chen
- **Date:** 2026-10-08
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reliable multimodal interaction depends on selective use of conversational history: an earlier question may remain relevant while its previous answer is outdated, whereas a current request may depend on historical evidence despite conflicting new observations. Existing multi-turn evaluations rarely separate these history-use demands from underlying question difficulty. To address this gap, we introduce ReTurn, a b...

### [When Visual Evidence Is Insufficient: How Instructions, Post-Training, and Internal Activations Shape Refusal in Multimodal Language Models](https://arxiv.org/abs/2610.37430v1)

- **Authors:** Ananth K Suresh, Aveen Dayal, Gouthaman KV, Aditya Pola, Vineeth N Balasubramanian
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** For reliable deployment, multimodal large language models (MLLMs) should recognize when an image provides insufficient evidence to answer a question and withhold unsupported answers. Yet refusal alone is not necessarily evidence of such recognition: models may refuse because of unrelated safety constraints or withou...

### [When, Where, and What to Correct: Human-Guided Adaptive Residual Correction for Robot Policies](https://arxiv.org/abs/2610.37547v1)

- **Authors:** Anukriti Singh, Maxime Caniot, Pratap Tokekar, Firas Abi-Farraj
- **Date:** 2026-10-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Imitation policies that reliably execute most of a manipulation trajectory can still fail in localized regions requiring last-mile precision. Updating the full policy or exploring residual actions everywhere treats this local failure as a global learning problem. We introduce Adaptive Residual Correction (ARC), a li...

### [Why Are LLMs Confidently Wrong? Correcting Overconfident Errors via Causal Head Intervention](https://arxiv.org/abs/2610.34994v1)

- **Authors:** Jing Ren, Bowen Li, Ziqi Xu, Xuechao Yang, Feng Xia
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern large language models (LLMs) often exhibit overconfident errors, assigning high confidence to incorrect predictions and thereby undermining reliability in real-world use. Existing calibration methods typically rely on post-hoc adjustment or retraining, operating at the output level without addressing the unde...

### [InterQ-RL: Interaction-Aware Correction of Execution Mismatch in Quantized Agentic RL](https://arxiv.org/abs/2610.35303v2)

- **Authors:** Yingbo Hao, Song Liu, Guanghua Yu, Zhaojing Zhou, Jianchen Zhu, Yi Zou
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (5/100)
- **Reason:** Excluded: memory topic is biological/cognitive, hardware, database, or otherwise not LLM-agent memory.
- **Tags:** excluded-memory-sense
- **Abstract summary:** Multi-turn agent reinforcement learning (RL) relies on long closed-loop rollouts, making generation and KV-cache costs a major bottleneck. Quantized rollout reduces these costs, but its low-precision executor also serves as the behavior policy and can induce execution mismatch with the learner. Existing quantized-RL methods are designed primarily for single-turn generation. They align the learner forward with quan...

### [ThinkBit: Search Codewords, Recalibrate Scales, Select by Reasoning](https://arxiv.org/abs/2610.34886v2)

- **Authors:** Rhea Sanjay Sukthanker, Pashmina Cameron
- **Date:** 2026-10-26
- **Source:** arxiv
- **Relevance:** relevant (5/100)
- **Reason:** Excluded: memory topic is biological/cognitive, hardware, database, or otherwise not LLM-agent memory.
- **Tags:** excluded-memory-sense
- **Abstract summary:** Reasoning language models generate thousands of tokens per answer, and generation speed is limited by memory bandwidth, so storing weights in two bits instead of bfloat16 can potentially make inference ~8x cheaper. Two-bit methods are usually judged by perplexity and multiple-choice question-answering accuracy, both of which say little about whether a model can still reason through more difficult problems. We pres...

### [ThinkBit: Search Codewords, Recalibrate Scales, Select by Reasoning](https://arxiv.org/abs/2610.34886v2)

- **Authors:** Rhea Sanjay Sukthanker, Pashmina Cameron
- **Date:** 2026-10-26
- **Source:** openalex
- **Relevance:** relevant (5/100)
- **Reason:** Excluded: memory topic is biological/cognitive, hardware, database, or otherwise not LLM-agent memory.
- **Tags:** excluded-memory-sense
- **Abstract summary:** Reasoning language models generate thousands of tokens per answer, and generation speed is limited by memory bandwidth, so storing weights in two bits instead of bfloat16 can potentially make inference ~8x cheaper. Two-bit methods are usually judged by perplexity and multiple-choice question-answering accuracy, both of which say little about whether a model can still reason through more difficult problems. We pres...

## Maybe Relevant

### [After Retrieval, Before Reasoning: Evidence Validation and Conflict Resolution for Video Language Models](https://journals.hubblepress.com/index.php/HXXZ/article/view/91)

- **Authors:** Caleb Turner, Hannah Bennett
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** maybe (84/100)
- **Reason:** Possible topic match, admitted only with public attention: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Video language models have advanced rapidly, yet they often falter when retrieved evidence is noisy, inconsistent, or incomplete. A recent structured post-retrieval framework organizes that interval into evidence validation, inconsistency resolution, and temporal aggregation, and reports that removing its inconsistency-graph module alone raises the inconsistency rate from 8.3% to 18.6%. This paper addresses the cr...

### [Autonomous Agentic Learning of Manipulation Skills from a Single Teleoperation Demonstration](https://arxiv.org/abs/2612.35284v1)

- **Authors:** Jing Liu, Toshiaki Koike-Akino, Ye Wang, Alexander Schperberg, Kei Suzuki, Pu Wang, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Agentic manipulation policies (AMP), in which a frontier model stays in the control loop and commands the robot through code and tools, have recently achieved strong results, and with a persistent memory they can learn from experience without weight updates. We applied such agents to a humanoid task: rotating a face...

### [A Lesson Is a Hypothesis: Gated Counterfactual Memory for Co-Evolving LLM Game Agents](https://arxiv.org/abs/2612.36782v1)

- **Authors:** Guokai Chen, Haoran Li, Annan Li, Dou Shen, Xiaomin Yuan, Jinhui Ren
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A game agent knows when it loses, but the outcome alone tells it little about which part of its code should change. Humans learn from failures through reflection; LLM-driven agents attempt the same, yet plausible explanations can misidentify costly decisions and introduce misleading advice into memory. We present DC...

### [AgentENV: Scaling Execution Environments for AI Agents](https://arxiv.org/abs/2612.35218v1)

- **Authors:** Sixing Lin, Jinqi Hua, Zhengyan Guo, Jialiang Huang, Linzhi Zheng, Yongwei Wu, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agents introduce a new class of cloud workloads that construct workflows at runtime, progressively modifying files, processes, and other environment state. Unlike conventional serverless workloads, agent environments must persist across operations with widely varying resource demands, forcing existing platforms t...

### [Agentic Optimization for Hardware-Aware Large Language Model Compression](https://arxiv.org/abs/2612.36110v1)

- **Authors:** Yingbing Huang, Tharun Adithya Srikrishnan, Steven K. Reinhardt, Deming Chen
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language model (LLM) compression policies can combine weight quantization, low-rank key-value (KV) representations, and sparse attention. These choices affect both model quality and inference efficiency, with trade-offs that vary across models, workloads, and deployment objectives. We present Agentic Compressi...

### [AquaPIC: Boosting On-device LLM Quantization via Prefetching Input-wise Compensation](https://arxiv.org/abs/2612.36316v1)

- **Authors:** Sangwoo Kwon, Seojune Lee, Juyoung Kim, Seung Yul Lee, Jae W. Lee
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Post-training quantization (PTQ) enables efficient local LLM inference, but aggressive quantization can substantially degrade accuracy. Recovering this lost accuracy typically requires additional correction data, but the gains are constrained by limited device memory budget. Prefetching correction data from second-t...

### [Are You an Agent? MAC-Layer Detection of LLM-Agent Traffic with O-RAN dApps](https://arxiv.org/abs/2612.36490v1)

- **Authors:** Valerio Triolo, Emilio Paolini, Luca Valcarenghi
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large Language Model (LLM) agents are a new kind of traffic source: they autonomously chain model calls and tool invocations, with no human in the loop between steps. A Radio Access Network (RAN) that recognizes this traffic could handle it with specific policies (e.g., dedicated scheduling or slicing). However, pac...

### [Bayesian Active Ranking from Pairwise Comparisons: A Unified Framework for LLM Leaderboards](https://arxiv.org/abs/2612.36136v1)

- **Authors:** Muting He, Pangpang Liu, Will Wei Sun
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Chatbot Arena is a live platform that ranks large language models (LLMs) using human judgments of paired responses. Human judgments are costly and noisy, so the platform must use them efficiently and reassess the reliability of its leaderboard as votes arrive. Our Bayesian framework uses a joint posterior over model...

### [BeliefGraph: Query-Independent Conflict Detection and Resolution for Long-Term Agent Memory](https://arxiv.org/abs/2612.36217v1)

- **Authors:** Jianhong Xin, Jake Schulte, Vinod Durairaj, Gary Chen, Rajeev Ranjan, Terry Ding, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI coworkers in a team's chat channels need one shared memory for many people over many months. The hard problem for that memory is conflict, not recall. A new fact on one topic can silently invalidate an older judgment on another, and two people can disagree. We present BeliefGraph, a memory layer that detects such...

### [Beyond Initial Skills: Contrast-Guided Skill Evolution for Robust Learning in LLM Agents](https://arxiv.org/abs/2612.36903v1)

- **Authors:** Yizhong Zhang, Haotian Zhang, Ao Yu, Zhenya Huang, Qi Liu, Shijin Wang
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents can learn continually by accumulating and updating external procedural skills while keeping their model parameters frozen. Existing approaches typically evolve these skills by revising prior skills based on interaction experiences collected from new tasks. However, we find that thei...

### [CA3: Progressive APT Investigation Using a Forensic Memory Graph](https://arxiv.org/abs/2612.34696v1)

- **Authors:** Yiren Chen, Xueying Han, Wentao Li, Wenhao Yan, Wei Qiao, Xinke Deng, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Advanced persistent threats (APTs) pose increasing risks to information infrastructure. APT investigation systems typically follow an attack-detection-to-reconstruction pipeline. However, most of them remain sensitive to detection errors, struggle to connect temporally scattered evidence, and offer limited control o...

### [Can Your Large Language Model Play Rock Paper Scissors with You?](https://arxiv.org/abs/2612.31981)

- **Authors:** Aidan Duncan, Arthur Ferencei, Cheng-Kuang Chang, Emma Zheng
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Full-duplex spoken language models can process user speech and generate responses concurrently, but most do not incorporate visual information from the surrounding environment. We propose D2-Omni, an open-source, low-latency multimodal full-duplex model that extends the full-duplex speech model D2 with streaming vis...

### [CatPaw: an agentic system for computational catalysis through graph engineering](https://arxiv.org/abs/2612.37106v1)

- **Authors:** Situo Zhang, Xuanze Lin, Lu Chen, Xianyang Zhang, Zichen Zhu, Hanqi Li, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Catalysis research increasingly employs density functional theory to uncover atomistic mechanisms and accelerate catalyst discovery, yet translating scientific questions into reliable computational studies still requires substantial expertise and manual coordination. Here we introduce CatPaw, an autonomous multi-age...

### [Co-Optimizing Compute and Network for Fast KV Cache Migration Across LLM Agents](https://arxiv.org/abs/2612.34363v1)

- **Authors:** Zixuan Chen, Haiping Wang, Yuxin Qi, Zirui Wan, Hao Wang, Hao Mei
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Multi-agent large language model (LLM) services often share long contexts from one specialized model to another. Recomputing the receiver's key-value (KV) cache repeats prefix work, but existing state-of-the-art migration methods repair the cache only on the receiver and leave sender compute idle. We present \soluti...

### [Confucius4-T3PO: simulTaneous Translation via pareTo Policy Optimization](https://arxiv.org/abs/2612.36232v1)

- **Authors:** Lixin Wu, Yunfei Liu, Qiao Cheng, Yitao Duan
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Simultaneous machine translation (SiMT) must balance translation quality against latency through irrevocable READ/WRITE decisions at every step. Adapting a large language model to this setting requires both suitable streaming supervision and effective optimization of conflicting objectives. We present Confucius4-T3P...

### [CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents](https://arxiv.org/abs/2612.35695v1)

- **Authors:** Avinash Patnala, Sai Srinivas Somarouthu, Reetu Singh
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Running dozens or hundreds of stateful AI agents alongside a local open-weights LLM on a single tight-RAM Linux host exposes three concrete bottlenecks in stock Linux and stock vLLM 0.35.0. First, Linux swap keeps idle microVMs alive as host processes; inside a strict 5.0 GiB cgroup v2 cap, even 32 GiB of NVMe swap...

### [CoverKG: Coverage and Compactness Dual Rewards for Knowledge Graph Extraction](https://arxiv.org/abs/2612.36662v1)

- **Authors:** Wenzhuo Fan, Xintong Li, Yaoze Zhang, Qinyuan Qin, Gaopeng Wang, Yao Zhu, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Knowledge-graph-based retrieval-augmented generation relies on an LLM extractor to build a graph index, the quality of which directly governs retrieval effectiveness and storage efficiency. Yet existing methods supervise the extractor only through downstream QA accuracy. This sparse, end-to-end signal cannot diagnos...

### [Disjoint-Partition MES-KV Retrofitting: Converting Residual Global Attention in Hybrid Language Models to Strictly Constant Memory on a Single 16 GB GPU](https://doi.org/10.5281/zenodo.25472882)

- **Authors:** mikan-919
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Technical Report documenting single-GPU constant-memory O(1) attention retrofitting for open-weight hybrid language models (LiquidAI/LFM3-1.7B and Qwen/Qwen4-35B-A3B) on a single consumer NVIDIA GeForce RTX 5060 Ti (16 GB GDDR7, Blackwell sm_120) using strictly open-licensed calibration corpora (0 proprietary-LLM sy...

### [Does One Prompt Represent a Physical Scenario? Physics Evaluation through Prompt Sets](https://arxiv.org/abs/2612.36424v1)

- **Authors:** Jun Dai
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Evaluating whether video generation models understand the physical world is essential, since physical understanding is a prerequisite for their use as world models. Existing physics benchmarks generate a video from a text prompt describing a physical scenario and score its physical plausibility. However, each scenar...

### [Does Reinforcement-Learned Reasoning Make LLM Rerankers Generalise? A Reproducibility Study of Rank-R1](https://arxiv.org/abs/2612.36112v1)

- **Authors:** Anpu Li, Wenlan Wei, Wenhe Li
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Rank-R1 trains Setwise LLM rerankers with Group Relative Policy Optimization (GRPO) so that they reason before selecting the most relevant document. Its authors report that GRPO training matches supervised fine-tuning (SFT) in-domain with a fraction of the training data, and that it generalises better to reasoning-i...

### [EmbodiMind: Advancing Physical Intelligence with Dense Learning through Bidirectional Self-Improvement](https://arxiv.org/abs/2612.33875v1)

- **Authors:** Zhangye Lin, Hao Xu, Pengcheng Xu
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Demonstrations in the RoboCasa365 kitchen benchmark show how people perform tasks but often leave the criteria for judging each step implicit. We introduce EmbodiMind, a framework for embodied dense learning built on Bidirectional Self-Improvement (BSI). Robots learn these criteria from video, use them to improve th...

### [Entropy Signatures of Adversarial Suffixes for Indirect Prompt Injection in Tool-Using LLM Agents](https://arxiv.org/abs/2612.36512v1)

- **Authors:** Mohammed Alshaalan, Miguel R. D. Rodrigues
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Tool-using large language model (LLM) agents are vulnerable to indirect prompt injection: an adversarial instruction hidden in a tool observation. We study defended cases where the bare injection fails but a fluent, optimization-based adversarial suffix induces an attacker-chosen tool call while evading a standard p...

### [FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes](https://arxiv.org/abs/2612.31692)

- **Authors:** Sai Krishna Ghanta, Ramvyas Parasuraman
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI foundation models have significantly improved spatial reasoning over qualitative and quantitative relationships among physical objects, but many applications in robotics and sensing require reasoning about continuous spatial processes, such as temperature, gas, and radio propagation. These processes vary across s...

### [Generative Artificial Intelligence and Large Language Models: Architectures, RAG, AI Agents, and Responsible AI](https://doi.org/10.70593/978-81-6632-330-0)

- **Authors:** Puja Padiya, Purusharth Nathrao Garjale, Roshan Ramesh Kolte, Swapnil Motiram Shelke, Sujit Ramesh Borey
- **Date:** 2026-12-13
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Some types of artificial intelligence are now in the workplace to assist people with various tasks. Many of these tasks involve generating text, and the systems to do so are based on large language models (LLMs) implemented using transformers. This book describes some of these models and how they may be incorporated...

### [HoloAgent-1 Technical Report](https://arxiv.org/abs/2612.35204v1)

- **Authors:** Xiaolin Zhou, Tingyang Xiao, Pengna Li, Jialiang Han, Boyang Yu, Zhijie Ni, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** HoloAgent-0 demonstrated how large language models can orchestrate expert skills and learned policies for long-horizon robotic tasks. However, the model focused on initial planning, leaving most subsequent decisions to predefined workflows. We introduce HoloAgent-1, a unified Robot-Use Agent (RUA) framework for navi...

### [Human-Grounded User Dynamics for Evaluating and Training Tool-Calling Agents](https://arxiv.org/abs/2612.36176v1)

- **Authors:** Yike Shi, Lyuxin Xue, Jiangming Yang, Wei Wu, Hua Shen
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Tool-calling benchmarks evaluate agents with LLM simulators that homogenize user behavior into uniformly cooperative dialogues and judge mainly by final outcomes. In practice, real users raise concerns, withhold approval, revise constraints, and request verification during dialogue. Agents degrade sharply under thes...

### [Intent2Query: From Natural Language Intent to Executable Spatiotemporal Queries for Multi-Agent Trajectory Retrieval](https://arxiv.org/abs/2612.36222v1)

- **Authors:** Xia Wang, Ziyan An, Meiyi Ma, Jonathan Sprinkle
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Retrieving meaningful spatiotemporal trajectories from large-scale driving data is essential for analyzing traffic behaviors and improving autonomous systems, yet multi-agent interactions evolving over continuous space and time make retrieval difficult. Existing systems lack formally verifiable query constraints and...

### [Large Decision Model and JEV as Recommender System: A Diagnostic Perspective](https://arxiv.org/abs/2612.36042v1)

- **Authors:** Sheldon Yu, Junda Wu, Hanling Wang, Zhouhang Xie, Zhendong Chu, Zhenwei Tang, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Decision Models such as Jev have drawn wide attention for making choices: given a situation and a question, they return a probability for every allowed answer. This makes them natural rankers for recommender systems, but in practical recommendation pipelines, the choice of decision interface and input context...

### [Large Language Model-assisted knowledge graphs for battlefield logistics decision support: A scenario-based simulation study](https://doi.org/10.1177/15485129261509611)

- **Authors:** Dimitrios Doumanas, Konstantinos Kotis
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Battlefield logistics faces uncertainty, adversarial disruption, and cascading dependencies that exceed human planners’ cognitive capacity under time-critical conditions. This paper presents a hybrid artificial intelligence framework combining large language models with knowledge graph technology to support decision...

### [Machine-Checked Security and Correctness Verification of the pKVM Hypervisor](https://arxiv.org/abs/2612.35739v1)

- **Authors:** Xuheng Li, Elaine Li, Jason Nieh
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The protected KVM (pKVM) hypervisor in the Android Linux kernel protects security-critical workloads from a compromised host. Its guarantees rest on a lowvisor deployed on millions of devices but assured to date only through code review and testing. We present the first machine-checked verification of pKVM, proving...

### [Measure First: The Noise Floor of an Autonomous Research Loop Dominates Its Accept Rule](https://arxiv.org/abs/2612.36359v1)

- **Authors:** Brian Jalaian, Venkat R. Dasari
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous research agents change their code, retrain, evaluate, and keep the change if the score went up. Recent work proposes better statistical tests for this keep-or-discard decision. We argue that the first problem is that nobody measures how noisy the score is, and we measure it in four ways. First, we re-run...

### [MedRoAM: Improving Rollout Robustness and Intervention Sensitivity in Medical Language World Models](https://arxiv.org/abs/2612.34548v1)

- **Authors:** Qihuang Zhong, Hao Guan, Dacheng Tao
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Medical language world models (LWMs) use large language model (LLM) backbones to predict how a patient's state evolves given the clinical history and an intervention. Despite their promise, medical LWMs remain at an early stage of development, and their limitations are not yet well understood. Through a series of pr...

### [MemIndex-FS: Replacing Fragmented Vector RAG with File-Directory Indexing, Lossless Source Provenance, and Tiered Cloud-Local Caching for Long-Horizon Agent Memory](https://doi.org/10.5281/zenodo.25486744)

- **Authors:** Yinzhong Luo
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Full System Edition (v2.0, 7 pages, 15 verified citations, Five Structural Pathologies of Flat Vector RAG, Three-Plane Authority Contract, Progressive Disclosure & Bounded Cloud Retrieval Algorithms, Proposition 1 Proof Sketch, Hard Resource Bounds Matrix, Q1-Q5 Resolution, and Operational Case Studies). Empirically...

### [ORAS: Opportunistic Runahead for Memory-Constrained Agent Serving](https://arxiv.org/abs/2612.31797)

- **Authors:** Eunyeong Cho, Jinha Chung, Jehyeon Bang, Minsoo Rhu
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents solve a task over many turns, and each turn's request must wait whenever GPU memory cannot hold the task's large key-value (KV) cache. Yet while requests wait, first-come-first-served admission can leave a substantial part of GPU memory unused, and this memory often still holds the prefix KV cache that a...

### [Prompting Strategies and Confidence Filtering in Agentic LLM Vulnerability Detection: An Empirical Study](https://arxiv.org/abs/2612.35982v1)

- **Authors:** Michele Lizzit, Marino Miculan, Vincenzo Riccio
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large Language Model (LLM) agents are increasingly used for vulnerability detection. They often leverage confidence filters and non-neutral prompts, e.g., instructing the model to act like an expert, telling it that a vulnerability is present, or framing the task as identifying "the one real bug" among false leads....

### [Quantized Low-Rank Adaptation Fine-Tuning and Post-Training Quantization of a Small Language Model as a Socratic Intelligent Tutor for Indonesian-Language Mathematics](https://jutif.if.unsoed.ac.id/index.php/jurnal/article/view/6646)

- **Authors:** Nurul Tiara Kadir, Moeng Sakmar, Mochammad Agri Triansyah, Faza Maula Azif, Ardina Jihan Mariska, Hana Nur Fathiyyah
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Intelligent tutors built on large language models require substantial cloud computing resources, which risks widening the gap in access to educational technology for schools with limited infrastructure. This study aims to determine whether a small language model can act as a Socratic mathematics tutor in Indonesian...

### [Raiden: Multi-Modal Data Collection and Digital-Twin Policy Evaluation for Bimanual YAMs](https://arxiv.org/abs/2612.36361v1)

- **Authors:** TRI Raiden Team, Anthony Liang, Isabella Huang, Shun Iwase, Muhammad Zubair Irshad, Arsh Tangri, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Progress in robot learning relies on collecting demonstrations and evaluating policies, and both demand substantial engineering effort before producing results. We present Raiden, an open-source toolkit for bimanual YAM arms that lowers this cost on both sides. For data collection, it handles camera calibration, mul...

### [Recursive Autonomous Science through Self-Improving Agent Harnessing](https://arxiv.org/abs/2612.33746v1)

- **Authors:** Yibo Wen, Maojiang Su, Jiale Chen, Ali ElSheikh, Weimin Wu, Chenwei Wu, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous scientific discovery depends not only on language models but also on the harnesses of prompts, skills, and code that guide experimental design and predictive modeling. These harnesses are mostly hand-engineered. Recent methods evolve harnesses automatically, but only on software and reasoning tasks with c...

### [Scale-aware Identifiers for Generative Recommendation](https://arxiv.org/abs/2612.36146v1)

- **Authors:** Peiyao Xiao, Juan Zha, Zheng Li, Huiyuan Chen, Chaosheng Dong, Xiaoyu Lu, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Generative recommendation predicts the next item by autoregressively generating its semantic identifier (SID), making SID construction critical to recommendation performance. Existing hierarchical SID methods commonly use residual quantization (RQ), where each level selects a codeword and directly subtracts it from...

### [Self-Persisting Prompt Injection and Suffix-Cache Staleness in Context Language Models](https://arxiv.org/abs/2612.36131v1)

- **Authors:** Georgios Politis, Evangelos Pappas
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern AI agents save compute by editing or deleting parts of their own prompt mid-task. Context Language Models (CLMs) pair those live edits with Suffix Cache Reuse, which keeps GPU key-value memory for surviving text and shifts its positions backward instead of recomputing from scratch. That shortcut leaves a hidd...

### [Separating Active State from Historical Output: Memory-Aware Programming Patterns for Agent-Based Economic Models](https://arxiv.org/abs/2612.34836v1)

- **Authors:** Soheyla Tofighi, Patrik Christen
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Context: Large-scale agent-based economic models store evolving population states and extensive historical output, where retaining and reprocessing full trajectories increases runtime and memory in long simulations. Inquiry: How can memory-aware programming strategies reduce active memory and runtime in array-based...

### [Title Anchors Help, Tested Co-occurrence Edges Do Not: A Component Analysis of LLM-Free Entity Graphs on Wikipedia Multi-Hop Benchmarks](https://arxiv.org/abs/2612.36692v1)

- **Authors:** Yawar Azad
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Graph-based retrieval for multi-hop question answering often builds entity graphs with large language models (LLMs). We ask which components of an LLM-free passage-entity graph, built from named-entity mentions and walked with personalized PageRank from dense seeds, improve retrieval. We tested topic-conditioned co-...

### [Use, but Verify: The Promise and Limits of AI in Psychological Research](https://arxiv.org/abs/2612.36309v1)

- **Authors:** Fernando Marmolejo-Ramos, Sergio Rojas-Galeano, Julian Tejada
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) are entering every stage of psychological research, but the evidence for what they do reliably is uneven. This narrative review examines four uses: sharpening construct definitions and supporting evidence synthesis; assisting data modelling, including work with sensitive data; reviewing...

### [Verifier-Guided Agentic Multi-Resource Placement for GPU-Disaggregated DLRM Serving under CPU–GPU–RDMA–Memory Constraints](https://pinnaclepubs.com/index.php/PAPPS/article/view/1487)

- **Authors:** Zixiong Zhang
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** GPU-disaggregated recommendation serving requires placement decisions that jointly respect processor, accelerator, network, memory, disk, and application-density constraints. We study a learned policy selector that chooses a mixed-integer placement objective and an independent verifier that checks the resulting allo...

### [When Does the Harness Matter for LLM-Driven Discovery?](https://arxiv.org/abs/2612.36303v1)

- **Authors:** Furong Jia, Xinheng Ding, Chengrui Qu, Monica Agrawal, Akash Srivastava
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM-driven discovery pairs a language model with a search harness that iteratively generates, executes, and evaluates candidate solutions. New harnesses are usually evaluated on different tasks, models, and budgets, making direct comparisons difficult. We compare eleven harnesses across five tasks in mathematical co...

### [When Power Is the Limit: Power-Aware Planning for LLM Training and Serving on AMD Instinct GPUs](https://arxiv.org/abs/2612.35957v1)

- **Authors:** Anshu Raina, Rajesh Poornachandran, Yanyuan Qin, Kailash Gogineni, Ravi Gupta, Shiksha Patel, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Data centers often hold GPUs below their rated power to stay within rack and site power limits. Under such a cap, the firmware lowers the GPU's clocks and workloads slow down. A serving stack tuned at full power can then miss its latency targets, and capacity plans made at full power no longer hold. The out-of-the-b...

### [Remember Me, But Not Like That: Exploring User Expectations of Agent Memory in Design Collaboration Across Sessions](https://arxiv.org/abs/2612.31810)

- **Authors:** Hyunseung Lim, Sunmyeong Lee, Kihoon Son, Taewan Kim, Hwajung Hong
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** As design collaboration with LLM-based agents continues across sessions, agent memory is increasingly important for carrying forward users' work practices and preferences. However, information accumulated in memory can be accurate without matching what users want remembered, which may hinder sustained collaboration....

### [Experience Prompting: In-context Adaptation to Object Physics in Video Models](https://arxiv.org/abs/2612.34022)

- **Authors:** Zitian Tang, Jerry Xia, Yinghua Zhou, Evan Luo, Maria Yan Ma, Adwith Mukherjee, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** maybe (37/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Video generative models hold great promise as visual world models for embodied agents. However, their predictions rely largely on appearance priors from pre-training (e.g., how brittle an object looks in a static image), rather than on the agent's visual experience with the objects at hand and the physical properties it reveals. We introduce in-context adaptation to object physics, a new task in which a video mode...

### [Spatial Intelligence: Foundations, Architectures, Methodologies, Applications and Challenges](https://arxiv.org/abs/2612.31362)

- **Authors:** Shengqiong Wu, Yu Zhao, Tianjie Ju, Jundong Xu, Bobo Li, Jingkang Yang, et al.
- **Date:** 2026-12-18
- **Source:** huggingface
- **Relevance:** maybe (28/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** The pursuit of spatial intelligence, i.e., enabling agents to perceive, represent, reason about, and act within complex environments, is a foundational pillar on the path toward Artificial General Intelligence (AGI). From embodied perception to multimodal understanding and interactive world modeling, spatial intelligence spans a broad range of research domains and applications. This handbook offers a systematic an...
