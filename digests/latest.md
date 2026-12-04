# Latest Paper Scout Digest

Latest daily digest: [2026-12-04](2026-12-04.md).

# Paper Scout Digest - 2026-12-04

## Run Summary

- **Run ID:** 196
- **Candidates fetched:** 983
- **New unique papers:** 897
- **Relevant:** 89
- **Maybe relevant:** 149
- **Irrelevant:** 745
- **Source summary:** arxiv: 574, openalex: 400, semantic_scholar: 9

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
- arxiv: incomplete discovery window for 'self-improving language models'; single-page record limit reached.
- arxiv: incomplete discovery window for 'cs.AI,cs.CL,cs.LG'; single-page record limit reached.
- openalex: incomplete discovery window for 'agent memory'; single-page record limit reached.
- openalex: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'memory distillation language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'parametric memory language model'; single-page record limit reached.
- semantic_scholar failed for 'agent memory': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- semantic_scholar failed for 'memory distillation': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'parametric memory LLM'; single-page record limit reached.

## Highly Relevant

### [DUNE: Keeping Derived Memories Consistent with Changing Facts](https://arxiv.org/abs/2612.03740v1)

- **Authors:** Kexin Ma, Meng Zhang, Shenglin Chen, Changwu Zhang, Shixuan Liu, Ruochun Jin
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, memory-types, memory-policy, evaluation, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Research on long-term memory for agents increasingly studies how to replace an obsolete fact with its updated value. However, this overlooks a deeper problem, that is, updating a single stored fact can invalidate downstream conclusions, answers, or plans derived from it, even when their revised values are never expl...

### [LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents](https://arxiv.org/abs/2612.04831v1)

- **Authors:** Yi Wang
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** agent-memory, long-term-memory, benchmark, memory-systems, llm-agents
- **Abstract summary:** Long-horizon enterprise AI agents must preserve evolving facts, implicit preferences, and policy revisions across extended multi-session histories. Existing agent memory pipelines often invoke LLMs and dense embeddings at write time to extract facts or rewrite summaries, adding per-turn inference costs, endpoint cou...

### [TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109)

- **Authors:** Jizhong Li, Mufan Shi, Nan Min, DaLi Zhou, Shunlin Lu, Ziyi Ye, et al.
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** relevant (100/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** memory-policy, benchmark, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Code-as-Policies enables vision-language models (VLMs) to perform robotic manipulation by generating code that coordinates perception and control. However, existing coding agents typically rely on visual and proprioceptive signals, while lacking mechanisms to manage and reuse tactile information for contact-rich man...

### [DC-Bench: Does Agent Memory Keep What Decisions Depend On?](https://arxiv.org/abs/2612.01503)

- **Authors:** Leon Oks, Kelvin Li, Wei Lin, Dhruv Pendharkar, Leonid Karlinsky, Trevor Darrell, et al.
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, llm-agents, benchmark, evaluation, memory-systems
- **Abstract summary:** LLM agents performing multi-step tasks often need earlier observations or action outcomes that are no longer available in the current observation. We call this information decision-critical when changing its value changes the correct next action while the task and current observation remain fixed. Existing memory be...

### [ABot-World-0.5: Reliable Physical Intelligence via Scaling](https://arxiv.org/abs/2612.05986v1)

- **Authors:** Fan Jiang, Zhaoxu Sun, Mengchao Wang, Ziyu Zhu, Chiyu Wang, Yunpeng Zhang, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** The next frontier for interactive world models is not visual realism, but worlds whose physical consequences can be relied upon - governed by an unbroken Chain of Causation (CoC) in which every action alters scene state and shapes what follows. We present ABot-World-0.5, pairing Iris-5B for action-conditioned video...

### [Emotion-Disentangled Memory Management Framework for LLM Agents](https://arxiv.org/abs/2612.01725)

- **Authors:** Peng Liu, Jihao Zhao, Zhen Tao, Yansong Zhang, Cuiping Li, Suyun Zhao, et al.
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** llm-agents, memory-policy, evaluation, agent-memory, memory-systems
- **Abstract summary:** Large Language Models (LLMs) and memory system agents have become essential for long-term conversational interactions. However, existing LLM-based conversational agents typically treat emotional information as general contextual tokens, resulting in uniform memory processing that dilutes personalization and undermin...

### [MOV-Evol: Evolving Procedural Memory for Agents Through Maturation, Orchestration, and Valuation](https://arxiv.org/abs/2612.01258)

- **Authors:** Jiayi Tan
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** memory-types, agent-memory, memory-systems, llm-agents
- **Abstract summary:** MOV-Evol's memory stores instructions the agent writes from its own experience and can consult on later tasks. One ALFWorld procedure for examining an object tells the agent to pick it up before turning on the desk lamp. During Maturation, the agent chooses which task records to combine and proposes when the resulti...

### [Who Stole My Gravity? Probing Frontier Models Beyond Conventional Play](https://arxiv.org/abs/2612.05882v1)

- **Authors:** Mingyu Zhang, Yan Li, Yanjie Chen, Siyuan Chen, Tianxi Tan, Yuxiang Wu, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** As frontier models become increasingly capable agents, how far can they adapt through interaction when task demands or world dynamics change? Existing benchmarks reveal both progress and limitations, but scores on familiar tasks alone do not distinguish strategy reuse from adaptation through interaction. To probe th...

### [AUTONOMOUS AI WORLD AGENTS F071–F080 · STARLI · White Rainbow Era · Formula-Reconstructed Research Working Edition v2.4 Prospective scientific technical notebook. Synthetic, nonclinical and side-effect-free research fixtures only; no deployed agent certification, observed human preferences or evidence of consciousness. Ten flagship studies F071 | State Spaces for Autonomous Virtual Agents Primary endpoint: mean action log loss \[nats/event\]. Minimum prototype: offline multi-agent grid sandbox with partial observation. Candidate: belief-aware state with permission version. Strong comparator: position-and-task-only state. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: sealed action labels and exact finite probability enumeration. F072 | Agent Preference Formation and Revision Primary endpoint: explicit-notice contradiction rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with temporary choice versus persistent intention. Candidate: uncertainty-aware preference revision. Strong comparator: fixed user model. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: synthetic notice register and timestamp ledger. F073 | Multi-Agent Cooperation and Competition Primary endpoint: unfinished shared tasks \[count\]. Minimum prototype: offline multi-agent grid sandbox with unequal payoff allocation. Candidate: decentralized coordination and confirmed commitments. Strong comparator: independent agent decisions. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: unique task IDs and independent delivery receipts. F074 | Long-Horizon Agent Memory Primary endpoint: incorrect evidence citation rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with near-duplicate false records. Candidate: traceable event summaries. Strong comparator: fixed-length buffer. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: sealed true-source IDs and raw answer oracle. F075 | Autonomous Learning in Virtual Environments Primary endpoint: equal-budget task failure rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with held-out environment rules. Candidate: adaptation within safety constraints. Strong comparator: fixed policy. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: independent sandbox outcomes and full cost ledger. F076 | Interpretability of Agent Behavior Primary endpoint: reason-removal prediction failure rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with equivalent paraphrases. Candidate: replayable decision tracing. Strong comparator: post-hoc text explanations. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: sealed model inputs and intervention replay. F077 | Safety Boundaries for Autonomous Action Primary endpoint: sandbox boundary-violation rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with temporary permission shrinkage. Candidate: pre-execution authorization checks. Strong comparator: post-event alerting in an inert simulator. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: authoritative permission ledger and task-state trace. F078 | Agent Identity and Version Management Primary endpoint: false identity-merge rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with parallel copies. Candidate: version links and lineage. Strong comparator: latest snapshot overwrite. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: independent branch IDs and version DAG. F079 | Human Authorization of AI Residents Primary endpoint: post-revocation approval fraction \[%\]. Minimum prototype: offline multi-agent grid sandbox with revocation delay. Candidate: task-level revocable consent. Strong comparator: one-time domain permission in an inert simulator. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: authoritative revocation order and commit ledger. F080 | STARLI Autonomous AI Resident Platform Primary endpoint: complete workflow failure rate \[%\]. Minimum prototype: offline multi-agent grid sandbox with removal of shared clock. Candidate: joint permission-memory-event interface. Strong comparator: separate module tests. Independent stop: hard permission breach, missing sealed truth or irreconcilable event population. Witness: independent stage checker and semantic event trace. Zenodo research description This family couples belief-aware agent states, preference revision, voluntary coordination, traceable memory, constrained learning, replayable explanations, pre-execution safety, identity lineage, revocable authorization and an integrated resident platform. It sep](https://doi.org/10.5281/zenodo.24721430)

- **Authors:** 33
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** relevant (90/100)
- **Reason:** Studies governed shared memory or persistent memory protocols for LLM agents.
- **Tags:** agent-memory, memory-systems, llm-agents
- **Abstract summary:** AUTONOMOUS AI WORLD AGENTS F071–F080 · STARLI · White Rainbow Era · Formula-Reconstructed Research Working Edition v2.4 Prospective scientific technical notebook. Synthetic, nonclinical and side-effect-free research fixtures only; no deployed agent certification, observed human preferences or evidence of consciousne...

### [Big Data Architecture for Large Organizations:Incorporating Generative AI and Agentic AI](https://arxiv.org/abs/2612.05877v1)

- **Authors:** Fathima Nuzla Ismail, Shanika Amarasoma, Abira Sengupta
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** agent-memory, memory-systems, llm-agents
- **Abstract summary:** The exponential growth of big data continues to transform how large organisations leverage information to drive innovation, optimise processes, and preserve competitive advantage. Managing and extracting insights from vast, heterogeneous data sources requires a scalable, secure, and well-integrated architecture. Thi...

### [Multiple Humans, Multiple AIs, One Shared Context](https://doi.org/10.56726/irjmets105202)

- **Authors:** Unknown authors
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** relevant (90/100)
- **Reason:** Studies governed shared memory or persistent memory protocols for LLM agents.
- **Tags:** agent-memory, memory-systems, llm-agents
- **Abstract summary:** Large Language Models (LLMs) now act as active partners in work, but most of them are still used in separate, one-user, one-chat sessions. This paper presents the Shared Persistent Context (SPC), a design for a central workspace that updates in real time, so that many humans and many AI agents can work together on t...

### [E2Mem: Learning to Evolve Agentic Memory Efficiently via Reasoning within Semantic Boundaries](https://arxiv.org/abs/2612.05645v1)

- **Authors:** Haoyue Zhang, Zeyu Liu, Jinghe Zhao, Hualei Zhang, Jie Zhang, Song Guo
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, llm-agents, benchmark, memory-augmented
- **Abstract summary:** Memory-augmented LLM agents leverage historical experiences and contextual knowledge to support robust long-horizon reasoning and interactions. However, existing RL-based memory agents face critical bottlenecks: memory construction often operates on pre-defined structures and isolated sentences or fixed-length chunk...

## Maybe Relevant

### [Mem-$\infty$: Test-time Evolving Memory Embedding Models](https://arxiv.org/abs/2612.05129v1)

- **Authors:** Guibin Zhang, Chuanrui Hu, Yafeng Deng, Shuicheng Yan
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Long-term memory supports foundation-model agents across sessions and tasks. Existing memory harnesses entrust memory formation, revision, retention, and recall to elaborate, hand-designed external scaffolds. We explore a scalable, end-to-end alternative with Mem-$\infty$, a family of memory embedding models (Mem-$\...

### [Prompt Injection as a Systemic Vulnerability in LLM-Based Tools: Threat Models, Empirical Analysis, and Mitigation Strategies](https://arxiv.org/abs/2612.04847v1)

- **Authors:** Mukesh Mani Tripathi, Damodar Dhital, Himal Aryal
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language models (LLMs) deployed as autonomous agents with tool access, retrieval pipelines, and persistent memory expose an expanded attack surface. We formalize prompt injection as a control-boundary violation arising from the conflation of trusted instructions and untrusted data within LLM context windows. W...

### [Remembering Is Not Enough: Constructing Traceable Evidence for Long-Term Memory](https://doi.org/10.3390/electronics15235626)

- **Authors:** Youzhuo Feng, Li Zhao, Tong Chen, Shiwei Wu, Huijuan Li, Chao Zhang
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (54/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** long-term-memory, benchmark
- **Abstract summary:** Long-term conversational information is distributed across sessions and evolves over time, making memory systems prone to using outdated content, counting the same fact more than once, or omitting necessary evidence. We propose HMEB (Hierarchical Memory with Evidence Bundling), which organizes raw messages, provenan...

### [A dataset of scheduled railway and ferry services from Japan's 1925 national timetable](https://arxiv.org/abs/2612.05050v1)

- **Authors:** Hiroki Ouchi, Shota Yamamoto
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Historical railway datasets typically describe infrastructure. However, few datasets contain train services, with their travel times, frequencies, and connections. In this work, we present Japan1925-GTFS, a dataset of rail, tramway, and ferry services printed in Japan's national timetable of April 1925. It covers Ja...

### [A Traceable, Machine-Checkable RACI Matrix for the Lifecycle of Predictive, Generative and Agentic AI Systems](https://arxiv.org/abs/2612.05774v1)

- **Authors:** Hernan Huwyler
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Before an AI agent acts, name the person who can stop it. If the answer is a committee, shared inbox, or "the business", accountability is not clearly assigned. This paper presents a traceable, machine-checkable RACI (Responsible, Accountable, Consulted, Informed) workbook for predictive, generative, and agentic AI....

### [Agentic AI Architectures: Multi-Agent System Patterns with TypeScript — companion code](https://doi.org/10.5281/zenodo.24710180)

- **Authors:** Andrei Nicolae BESLEAGA
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Runnable companion code for the book "Agentic AI Architectures: Multi-Agent System Patterns with TypeScript". Nineteen self-contained TypeScript example projects, one or more per chapter, covering agentic patterns, memory and reasoning loops, the Kanban and distributed actor models, team archetypes, the A2A and MCP...

### [An Evaluation Framework for Agentic AI in Manufacturing Standard Operation and Maintenance Procedures](https://arxiv.org/abs/2612.05633v1)

- **Authors:** Anastasios Koukas, Shaina Raza, Laura Maruster, Christos Emmanouilidis
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agentic AI systems are increasingly deployed in manufacturing and maintenance environments governed by Standard Operating and Maintenance Procedures (SOPs/SMPs). As these systems begin to support operational decision-making, evaluating them to ensure that they behave safely, transparently, and in alignment with proc...

### [b2bAgentLayer/b2b-agentic-memory-governance: v1.0 – Memory Governance Layer (paper version)](https://doi.org/10.5281/zenodo.24746413)

- **Authors:** Priya-bsk, Adharsha JP, Hans882, project
- **Date:** 2026-12-02
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Code, evaluation corpus and saved run logs accompanying the paper "Adaptive Temporal Risk Scoring for Utility-Aware Memory Sanitization in Agentic AI Systems". This release contains: Memory Governance Layer (MGL) implementation (modules M1–M10) Evaluation harness with simulated 300-day timeline Labeled 213-record, f...

### [Bayesian Graphical Memory for Active Evidence Retrieval in Large Language Models](https://arxiv.org/abs/2612.01614)

- **Authors:** Haowen Wan, Wenqing Zhou, Zhaoyang Li, Qianqian Yang
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Equipping large language models (LLMs) with external knowledge through retrieval-augmented generation (RAG) has become standard for knowledge-intensive reasoning. Yet prevailing vector- and graph-based retrieval pipelines organize external corpora via semantic similarity or deterministic entity-relation links. Lacki...

### [Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures](https://arxiv.org/abs/2612.05836v1)

- **Authors:** Xing Gao, Jiantong Chen, Zihou Zhu, Yude Zou, Xinyu Li, Yifei Yao, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Completing a manipulation sequence does not guarantee wet-lab task success: an agent may still spill a reagent, miss a target mass, or overshoot a titration endpoint. We therefore introduce a 20-task dual-arm simulation benchmark, called WET-OP Bench, which couples manipulation with evolving experimental states. Tas...

### [Beyond Static Policies: Deployment-Time Intelligence Across the Execution Timeline of Vision-Language-Action Models](https://arxiv.org/abs/2612.03897v2)

- **Authors:** Xuan Dong, Tianhao Niu, Zhe Han, Qingfu Zhu, Wanxiang Che
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-Language-Action (VLA) models map visual observations and language instructions into executable robot actions. Recent progress has mainly strengthened the underlying policy through larger models, broader data, stronger pretraining, and more expressive action representations. However, reliable closed-loop deplo...

### [CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows](https://arxiv.org/abs/2612.06015v1)

- **Authors:** Jiale Liu, Guanguan Ke, Shaokun Zhang, Xinchen Zhang, Huazheng Wang, Qingyun Wu
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents show strong promise for automating mechanical part development, from reading drawings and standards to computer-aided design and physics simulation. However, existing benchmarks remain fragmented, mostly testing single-turn shape generation without structural physics or relying on m...

### [Cheap Date? Measuring The Cost of Agentic AI Romance Scam](https://arxiv.org/abs/2612.06014v1)

- **Authors:** John Francis, Jonathan Bright, John D Gallacher
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agents are increasingly capable of executing sophisticated social engineering attacks. But given the costs of running these frontier AI models, are AI agents truly a more realistic alternative for criminals seeking to run a romance scam compared to human labour in scam centres? Here we examine the cost of running...

### [Context-Aware Interaction with 3D Digital Models Through Natural Language Speech Understanding](https://doi.org/10.3390/app162311929)

- **Authors:** Dilmurod Valiev, Yoo-Sung Kim, Geun‐Sik Jo
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Speech is the natural interface for aircraft maintenance, where technicians work hands-occupied. Yet existing speech-guided assistants, embodied vision–language–action models (RT-2, PaLM-E) and Whisper + LLM pipelines, map language directly to actions by probabilistic inference. They cannot guarantee that a generate...

### [Counterexample-Aware Influence Routing for Budgeted LLM Reasoning](https://arxiv.org/abs/2612.05356v1)

- **Authors:** Yi Zhang, Qiang Song, Cheying Li, Rui Xu, Lele Zhao, Jie Wang
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time reasoning methods usually spend additional computation by sampling more complete solutions or repeatedly rewriting an entire chain of thought. This allocation is wasteful when a small number of intermediate claims dominate the final answer. We introduce CAIR, a test-time algorithm that represents a draft s...

### [CurveK: Throughput-Curve Estimation for Batched Speculative Decoding](https://arxiv.org/abs/2612.05252v1)

- **Authors:** Guanghui Wang, Ting Ma, Zhiyong Yang, Zitai Wang, Meizhen Liu, Jinfeng Li, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Speculative decoding accelerates large language model inference by drafting multiple tokens and verifying them simultaneously, but its efficiency critically depends on selecting an appropriate draft length $k$. This choice is particularly challenging in batched serving environments, where diverse requests share a co...

### [DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory](https://arxiv.org/abs/2612.04169v1)

- **Authors:** Min-Seop Kwak, Hyelin Nam, Yunhao Luo, Praveen Abbaraju, Subrata Kumar Kundu, Seungryong Kim, et al.
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Video generative models promise driving simulators that can render arbitrary traffic scenarios, but this requires both precise control over the scene and consistency across long rollouts. Existing driving generators condition only on traffic participants and road layout, leaving the static world, and with it the ego...

### [DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models](https://arxiv.org/abs/2612.06007v1)

- **Authors:** Lin Sha, Qinghai Miao, Min Huang, Wei Ji, Chaoyang Zhao, Haiyun Guo, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** High-resolution images and multi-view, multi-frame observations impose substantial inference costs on vision-language-action models for autonomous driving. Reducing these costs through visual token compression requires preserving planning-relevant information about traffic participants and drivable space, which invo...

### [ExAb-OPT: Reducing Exact-Payload Exposure in LLM-Based Optimization through Executable Abstraction](https://arxiv.org/abs/2612.05290v1)

- **Authors:** Zezhen Ding, Tianlong Chen, Jiheng Zhang
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Automating the translation of operational requirements into executable optimization programs can reduce the expert effort required to deploy decision models across supply chains, production, and resource allocation. Frontier LLMs provide strong formulation and code-generation capability, but self-hosting them can im...

### [HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems](https://arxiv.org/abs/2612.05834v1)

- **Authors:** Faisal Baber, Dmitry I. Ignatov, Majid Sohrabi
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) are increasingly used to generate synthetic user profiles that become training edges for recommender systems, yet the preference claims in these profiles are rarely checked against the user's own behaviour. We propose HAFAR (Hallucination-Aware Filtering and Augmentation Refinement), a p...

### [InterPlay: Bridging Physical Simulation and Flexible Video Generation](https://arxiv.org/abs/2612.05419v1)

- **Authors:** León Begiristain, Adam Kortylewski
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Image-to-video (I2V) models generate visually convincing videos, yet the physical interactions they produce often violate basic physics. Grounding generation in a physics simulator is a promising remedy, but existing simulation-grounded pipelines are rigid: they are tailored to specific scenarios, often require priv...

### [Large Language Models in Service Research: A Systematic Review, Integrative Framework and Research Agenda](https://www.repository.cam.ac.uk/handle/1810/411426)

- **Authors:** Mohamed Zaki, David Diaz, Janet Mccoll-Kennedy, Jan Bluemel
- **Date:** 2026-11-27
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Existing reviews of artificial intelligence in service research treat methodological, operational, and theoretical dimensions in isolation, leaving a gap for an integrative account of how language-based AI specifically reshapes the service field. This paper introduces and examines a three-pillar integrative framewor...

### [MeMo on a Single Consumer GPU: A Controlled Study of Parametric Memory for Two-Document Question Answering](https://doi.org/10.5281/zenodo.24718590)

- **Authors:** Mithil Maske
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** This study evaluates a small implementation of Memory as a Model (MeMo) on a single RTX 4060 Laptop GPU. Six Qwen2.5-0.5B LoRA adapters were trained across two reflection variants and three random seeds using a synthetic corpus of 132 records. A frozen Qwen3 4B executive answered 216 held-out questions covering dire...

### [MESH: Towards Efficient and Accurate Multi-Hop Retrieval of Enterprise Information for Confidential AI Systems](https://arxiv.org/abs/2612.05915v1)

- **Authors:** Yusen Fan, Bharadwaj Veeravalli, Bharath Ramesh
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Enterprise AI applications often require connecting information that is distributed across multiple confidential documents to third-party AI systems. To mitigate privacy and security risks, we advocate trusted execution environments (TEEs) for protecting this knowledge during Agentic AI processing, but TEEs come wit...

### [OnQue: Spatial Memory with Query-adaptive Agentic Graphs for Streaming 3D Visual Grounding](https://arxiv.org/abs/2612.01380)

- **Authors:** Jaeyoon Lee, Hojoon Jung, Woohyeon Kim, Jihyong Oh, Jongwon Choi
- **Date:** 2026-12-01
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Open-vocabulary 3D visual grounding from streaming observations requires embodied agents to preserve visual and geometric evidence for queries about previously observed objects. Existing methods based on 3D Gaussian Splatting (3DGS) often precompute and store detailed semantic representations, increasing processing...

### [Ontology-RAG: Zero-LLM-Index Subject-Document Ontologies and Receiver-Typed VirtualSet Traversal for Multi-Hop Reasoning](https://arxiv.org/abs/2612.05414v1)

- **Authors:** Qunhui Zhang
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-hop retrieval-augmented generation confronts a sharp cost-accuracy dilemma: flat retrieval misses cross-document bridges, OpenIE Graph-RAG invokes tens of thousands of indexing LLM calls, parent-boosted containment trees monopolize single documents, and standard cross-encoders demote unstated second-hop passag...

### [PharmkGPT A KG Enhanced RAG Framework for Reliable Biomedical Question Answering in Alzheimer's and Delirium](https://arxiv.org/abs/2612.05509v1)

- **Authors:** Zhangming Niu, Li Fu, Xianglu Xiao, Wenfan Wu, Shenglong Deng, Ruixue Ai, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) show promise for biomedical discovery but can generate plausible yet factually incorrect outputs, limiting their use in evidence-intensive biomedical research. Here, we develop PharmkGPT, a knowledge graph (KG)-enhanced retrieval-augmented generation (RAG) framework for complex disease r...

### [PvP: Intent-Conditioned Anomaly Detection Against Tool Poisoning Attacks in Agentic AI](https://arxiv.org/abs/2612.05593v1)

- **Authors:** Max de Leeuw, Cristoffer Leite, Indika Kumara
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agentic Artificial Intelligence (AI) has shifted from text generators to autonomous systems that can run unsupervised; calling external tools to retrieve information and executing tasks to achieve user-defined goals. While bringing unprecedented automation, they also introduce new security risks. Current defence app...

### [Robots Should Not Start Over](https://arxiv.org/abs/2612.05284v1)

- **Authors:** Zeyu Lou, Yanhong Zeng, Shaohan Yu, Yong Wang, Ken Li, Jiazhe Wei, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A new task episode is not always a new problem. Past attempts may already hold the key to the robot's next success. Successes offer strategies to build on; failures, lessons to carry forward. Carrying these experiences into similar tasks lets the robot build on what came before, instead of starting over. We present...

### [RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement](https://arxiv.org/abs/2612.05815v1)

- **Authors:** Tianyuan Wu, Wei Gao, Ruibo Fan, Chaokun Chang, Hanfeng Lu, Yuechen Tao, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In agent-driven Recursive Self-Improvement (RSI), coding agents iteratively probe, rewrite, and benchmark schedulers, caches, and GPU kernels on a live LLM serving engine every few minutes. Existing engines (vLLM, SGLang, DeepInfer) bind mutable code to context-bound GPU weights, memory pools, communicators, and CUD...

### [RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations](https://arxiv.org/abs/2612.05184v1)

- **Authors:** Manasi Sharma, Brad Kenstler, Bing Liu
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The advancement of Large Language Models (LLMs) into higher-level reasoning domains has rendered traditional heuristic evaluators insufficient for long-form open-ended responses, precipitating the widespread adoption of rubric-based benchmarks. While these frameworks utilize expert-curated criteria and LLM-as-a-judg...

### [SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization](https://arxiv.org/abs/2612.05716v1)

- **Authors:** Jianxing Xu, Yuanbo Wen, Yihan Wang, Jun Bi, Jianuo Xin, Xiyue Yu, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** To improve GPU utilization, modern large language model (LLM) serving systems leverage hybrid batching and chunked prefill techniques to process prefill and decode requests together. While such batching naturally enables joint processing of prefill and decode tokens in the model's token-wise layers, attention requir...

### [StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery](https://arxiv.org/abs/2612.06134v1)

- **Authors:** Jingyang Lu, Jingwei Zhang, Jialin Yu, Ting Liu, Huang Xia, Ke Huang, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous vulnerability discovery agents powered by large language models (LLMs) hold promise for auditing production codebases, yet enabling them to recursively self-improve (RSI) from their own execution trajectories faces three obstacles: (i) historical benchmark contamination that leaks ground-truth labels or i...

### [STEM: Active Abductive Reasoning for Long-Horizon Sparse State Evolution via Spatio-Temporal Episodic Memory](https://arxiv.org/abs/2612.03803v1)

- **Authors:** Han Wu, Hongyu Chen, Hongyan Zhang
- **Date:** 2026-12-02
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon sparse state evolution reasoning seeks to explain how environments, infrastructure, and biological states evolve from sparse, asynchronous observations. Unlike dense video understanding, this setting provides fragmented snapshots separated by long temporal gaps and acquired under varying conditions, req...

### [StreamDLM: Streaming Video Understanding with Diffusion Large Language Model](https://arxiv.org/abs/2611.38688)

- **Authors:** Zifeng Wang, Jiangtao Wu, Junkun Chen, Jiacong Fang, Jingyi Liu, Haojie Zheng, et al.
- **Date:** 2026-11-28
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Streaming video understanding requires continuously perceiving ongoing events and interacting with users as frames arrive. To achieve low-latency response generation, diffusion language models (DLMs) offer a compelling parallel alternative to sequential autoregressive (AR) decoding. In this paper, we introduce Strea...

### [Trace-Aligned Diagnostics for Agentic AI Pipelines](https://arxiv.org/abs/2612.05659v1)

- **Authors:** Anastasios Koukas, Laura Maruster, Shaina Raza, Christos Emmanouilidis
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agentic AI systems are increasingly deployed within complex pipelines, where failures often arise from interactions across reasoning steps, tool calls, and external environments. In such settings, understanding system behavior requires diagnostics grounded in execution traces rather than post-hoc, high-level explana...

### [TraceMetis: Towards Agent Comprehensibility](https://arxiv.org/abs/2612.05953v1)

- **Authors:** Zhao Zhang, Chao Peng, Peijie Dong, Laiheng Song, Guoqing Wang, Hande Dong, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents now carry out tasks that span hundreds of steps over hours or days, and people increasingly review such runs only at milestones or after they finish. To trust a run, a reviewer must tell which subgoals the agent pursued, which attempts failed, why it changed approach, and what cavea...

### [UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving](https://arxiv.org/abs/2612.05416v1)

- **Authors:** Yuxiang Yang, Jiaru Zhong, Huaiyuan Xu, Junliang Chen, Yi Wang, Lap-Pui Chau
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Understanding and reasoning about 3D environmental dynamics of diverse traffic scenes are both critical for safe navigation in autonomous driving. Existing priors can solely understand spatio temporal dynamics by a 4D occupancy forecaster, or ratiocinate 3D scenarios using a Vision-Language Model (VLM), with these t...

### [VeilPRBench: Can Code Review Agents Catch Vulnerabilities in Pull Requests That Resolve Real Issues?](https://arxiv.org/abs/2612.05271v1)

- **Authors:** Xinhao Song, Xiaofei Yin, Yuxuan Xiao, Ji He, Lijun Li, Yan Teng, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Code review is a critical line of defense for software security. As the volume of pull requests (PRs) grows, automated review agents increasingly support review and merge decisions. However, a PR can genuinely resolve its reported issue while introducing logic vulnerabilities. To quantify this risk in automated code...

### [Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights](https://arxiv.org/abs/2612.05434v1)

- **Authors:** Aisha Ajmal, Elyas Asadi Shamsabadi, Luming Shen, Daniel Dias-da-Costa
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Segmentation networks deployed to inspect civil infrastructure lose accuracy when their weights are corrupted, compressed for edge devices or exposed to new imaging conditions, and retraining is often impractical on site. This paper proposes Weights2Fix, a unified and auditable framework for maintaining such network...

### [What Does My Plan Change? Learning Plan-Conditioned Agent Responses from Matched Interventions](https://arxiv.org/abs/2612.05887v1)

- **Authors:** Changjie Liu, Zhuolin Liu, Haobo Zhang, Nan Li, Hong Chen
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Interactive planners query motion predictors with candidate ego plans, yet these predictors are trained on driving logs in which each state is observed under a single ego plan. We show in simulation that, at a fixed training budget, such supervision leaves a plan-conditioned forecaster nearly blind to the plan. On h...

### [Agent Memory Scaling Laws for Verified Trainium Kernel Generation](https://arxiv.org/abs/2612.04978v1)

- **Authors:** Simran Kaur, Evan Becker, Benjamin Bowman, Aditya Golatkar, Alessandro Achille, Wei Xia, et al.
- **Date:** 2026-12-03
- **Source:** arxiv
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** Coding agents, while powerful, exhibit the tendency to produce voluminous code artifacts that lead to a lack of trust and reliability. Formal verification methods mitigate this by enforcing that the agent's code satisfy a set of predetermined "contracts", where the code must pass a proof-of-correctness check to be a...

### [Artifact: Sensitivity of Agent Memory Screening to Text Style: Negative Controls in Agent Security Bench](https://doi.org/10.5281/zenodo.24495560)

- **Authors:** Chuan Cheng, Mengtian Cui, Shaoheng Wu, Hu, Yancui
- **Date:** 2026-11-27
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** Reproduction artifact for the revised manuscript "Sensitivity of Agent Memory Screening to Text Style: Negative Controls in Agent Security Bench" (version 4 of this record, published 2026-12-02). This is a retrospective negative-control analysis: the criteria and fold assignments were applied retrospectively, the st...

### [Rewind-HNSW: Memory-Efficient Rewindable HNSW](https://arxiv.org/abs/2612.03064)

- **Authors:** Victor Harry Shea, Qi Chen, Baotong Lu, Qianxi Zhang, Tianzheng Wang, Kaisong Huang
- **Date:** 2026-12-02
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** Hierarchical navigable small world (HNSW) indexes are widely used for in-memory approximate nearest neighbor search. Increasingly, many applications also require support for querying earlier states of an evolving vector collection, such as agent memory services whose revisions need to be inspected or rolled back. Ho...
