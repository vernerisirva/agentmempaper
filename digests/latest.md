# Latest Paper Scout Digest

Latest daily digest: [2026-12-27](2026-12-27.md).

# Paper Scout Digest - 2026-12-27

## Run Summary

- **Run ID:** 279
- **Candidates fetched:** 943
- **New unique papers:** 795
- **Relevant:** 81
- **Maybe relevant:** 117
- **Irrelevant:** 745
- **Source summary:** arxiv: 537, openalex: 400, semantic_scholar: 6

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
- arxiv: incomplete discovery window for 'cs.AI,cs.CL,cs.LG'; single-page record limit reached.
- openalex: incomplete discovery window for 'agent memory'; single-page record limit reached.
- openalex: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'memory distillation language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'parametric memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'agent memory'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- semantic_scholar failed for 'memory distillation': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar failed for 'parametric memory LLM': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Highly Relevant

### [A Baseline Win Is Not a Verdict on Structure: What the Naive-RAG Result Establishes About Agentic Memory, Why Its Headline Tie Is Two Opposite Leads by Question Type, and the Demand Profile Under Which Structure Would Have to Pay](https://doi.org/10.5281/zenodo.25584173)

- **Authors:** Pranay M. Mahendrakar
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (100/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, memory-policy, benchmark, memory-systems, llm-agents
- **Abstract summary:** (c) 2026 Pranay Mahendrakar. Licensed under CC BY 4.0. Life of Research Memory systems for language-model agents have grown elaborate: they extract facts, rewrite and delete records, build graphs and hierarchies, and learn retrieval policies. A 2026 study asks whether any of this is needed for long-term conversation...

### [Breaking the Memory Wall in Interactive AI Agent Memory: Sub-Millisecond Single-Core CPU Retrieval vs. NVIDIA Blackwell](https://doi.org/10.5281/zenodo.25604257)

- **Authors:** Heinrich Neb
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, benchmark, memory-systems, llm-agents
- **Abstract summary:** Interactive AI agent memory is often treated as a GPU compute problem, yet at Batch-1 interactive latency it is dominated by memory bandwidth. We present an empirical hardware-ladder benchmark comparing an NVIDIA RTX PRO 4000 Blackwell GPU (24 GB) against a single x86 CPU core, an EUR 80 Raspberry Pi 5 (ARM64), and...

### [Dual-Process Memory: Null-Space Consolidation of Low-Rank Adapters for Continual Learning](https://doi.org/10.5281/zenodo.25600867)

- **Authors:** Muhammad Irfan, Muhammad Javaid Iqbal
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Neural networks trained on a sequence of tasks overwrite what they learned before. We study Dual-Process Memory (DPM), a replay-free continual-learning method that combines three known ingredients: a low-rank adapter whose input-side factor is confined to the null space of earlier tasks' activations (as in GPM and InfLoRA), projection of the full Adam step rather than only the gradient (as in Adam-NSCL), and a mer...

### [Hybrid Reasoning Agents](https://arxiv.org/abs/2610.18861)

- **Authors:** Jiaru Zou, Yunzhe Qi, Sirui Chen, Federico Bianchi, Shang Zhu, Pan Lu, et al.
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** How can we build an agent that thinks beyond human language, yet still acts through it in the external environment? Modern LLM agents still reason and interact through text, while latent reasoning offers an efficient internal medium but lacks native tool access and reasoning transparency. We bridge these two directions with Hybrid Reasoning Agents (HybridAgents), which dynamically navigate between latent reasoning...

### [Security of Autonomous and Collaborative LLM Agents: A Survey of Threats and Defenses](https://doi.org/10.1109/tmlcn.2026.3765897)

- **Authors:** Yinggang Sun, Haining Yu, Wei Jiang, Xiangzhan Yu, Dongyang Zhan, Lixu Wang, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large Language Models (LLMs) are increasingly deployed as autonomous agents that plan, retain memory, invoke tools through protocols such as the Model Context Protocol (MCP), and communicate with other agents. This transition shifts the security problem from model-level robustness to system-level engineering: the conflation of instructions and data, persistent cognitive state, and untrusted inter-agent communicati...

### [Self‐improving Discovery Agents In Ai‐driven Neurodegenerative Disease Research](https://doi.org/10.1002/alz71971_013774)

- **Authors:** David Scott Lewis, Enrique Zueco, Haley Yi
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research, Self-improving AI
- **Tags:** Agentic AI, Deep research, Self-improving AI
- **Abstract summary:** Background The sheer volume of multi‐omic data, clinical trial readouts, and published literature in Alzheimer's disease (AD) research strains human capacity for systematic integration. Current large language model (LLM)‐based systems often hallucinate citations, propose experimentally infeasible designs, or generate hypotheses misaligned with established biological constraints. We introduce an autonomous Discover...

### [Let Agents Fix It: Autonomous Safety Repair for Fine-Tuned LLMs](https://arxiv.org/abs/2612.40244)

- **Authors:** Xiangtao Meng, Kangzheng Lou, Yujie Zhang, Wenyu Chen, Wang Li, Zheng Li, et al.
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Fine-tuning large language models (LLMs) on entirely benign data can inadvertently compromise their safety alignment. Existing post-hoc repair methods typically rely on human-designed diagnostic and weight-editing strategies. We investigate whether an LLM agent can autonomously repair safety regressions while preserving the task gains from the same fine-tuning run. To this end, we propose Hypothesis-Guided Autonom...

### [STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model](https://arxiv.org/abs/2612.40330v1)

- **Authors:** Chang Liu, Sibo Tian, Jiuzhou Lei, Xiao Liang, Minghui Zheng
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Robotic manipulation in industrial practice, such as disassembly of end-of-life (EoL) products, must handle product variation and perform precise, contact-rich operations. Vision-language-action (VLA) policies perform well in familiar scenes, but they generalize poorly to unseen products and configurations. While fr...

### [Position, Not Presence: Language-Order Primacy Bias in Multilingual Language Models](https://doi.org/10.21203/rs.3.rs-11640760/v1)

- **Authors:** Sebastián Salazar-Colores, Enrique Castro-Camus
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large language models are becoming tools for learning, research, and professional work across languages. Their usefulness depends on reliable answers. When a question accompanies its English translation, both versions are available, but does their order change the model’s ability to answer? We examine this question by exchanging complete translated question-and-option blocks while keeping their content fixed. Repe...

### [A Word Count Is Not a Provenance: What the Finding That Reinforcement Learning Rarely Coins 'Wait' Establishes, Why the Marker, the Revision and the Alarm Have Separate Histories, and the Lineage Contrasts That Would Assign a Reflective Behaviour to Its Training Stage](https://doi.org/10.5281/zenodo.25616723)

- **Authors:** Pranay M. Mahendrakar
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** (c) 2026 Pranay Mahendrakar. Licensed under CC BY 4.0. Life of Research Reasoning models write "wait" before they reconsider a step, and the rise of that word during reinforcement learning has been read as the moment a model learns to reflect. An October 2026 study traces the word through open training histories and reaches the opposite reading: in 17 of 18 zero-RL runs from bases that do not write it, the word st...

### [Beyond the Write Path: Lifecycle, Association, and Self-Verification in a Production Personal Memory Domain](https://doi.org/10.5281/zenodo.25634665)

- **Authors:** John Maguire
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Discusses Engram-style or parametric memory mechanisms for language models.
- **Tags:** evaluation, parametric-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Agent-memory research has converged on the write path: trained memory writers now beat prompted extractors and elaborate memory operating systems. This technical report argues that write quality, while necessary, is the shallowest axis of a long-lived memory: the hard problems of a cortex running for months are life...

### [MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs](https://arxiv.org/abs/2612.41128v1)

- **Authors:** Yifan Chang, Jiangnan Shao, Xiaofeng Wang, Guosheng Zhao, Xinyu Zhou, Hengtao Li, et al.
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Vision-language-action (VLA) models have recently achieved remarkable progress through large-scale pretraining followed by supervised fine-tuning and reinforcement learning, particularly with the emergence of flow-based policies. However, existing post-training methods primarily optimize individual manipulation task...

### [Persistent memory and prompt-injection spread in multi-agent LLM systems: raw experiment logs](https://doi.org/10.5281/zenodo.25574730)

- **Authors:** Nazifa Jahan Neloy, Sadia Islam Nova, Kahakashan Ashraf, Mahfuzulhoq Chowdhury
- **Date:** 2026-12-23
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** llm-agents, long-term-memory, agent-memory, memory-systems
- **Abstract summary:** Raw per-call logs of a controlled study of prompt injection in a team of four LLM agents with persistent memory. One document read in session 1 carries a harmless injected instruction (a code word, or a request to answer B on multiple-choice questions from MMLU and ARC-Challenge). The attacker then stops, and later...

### [Sleeping on It: Does Offline Memory Consolidation Manufacture DRM-Style False Memories in LLM Agents?](https://doi.org/10.17605/osf.io/w6hts)

- **Authors:** Rohit Sharma
- **Date:** 2026-12-23
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** llm-agents, memory-systems, memory-policy, agent-memory
- **Abstract summary:** Memory systems for LLM agents increasingly rewrite past interactions into compact, abstracted memories. Inspired by sleep-based memory consolidation and the Deese-Roediger-McDermott (DRM) false-memory paradigm, this preregistered study tests whether an offline gist-abstracting rewrite manufactures false memories tha...

### [The Unified Agent Hypothesis: Toward Synergistic Memory, Communication, and Coordination](https://doi.org/10.5281/zenodo.25596971)

- **Authors:** Anthony Quattrone, Hisham Khoury, Elham Naghizade
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Autonomous agent advances via large language models have enabled increasingly complex tasks to be completed. However, memory, communication, and coordination are often developed as separate components. We introduce the Unified Agent Hypothesis, which proposes that integrating these components can improve collective...

### [Inductive Biases in Natural Systems](https://arxiv.org/abs/2612.36167v1)

- **Authors:** Michael J. Tarr
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Contemporary AI has achieved remarkable progress through scale and empirical trial and error, yet this paradigm leaves models to learn computational solutions from scratch for problems that evolution has already solved. Natural intelligence takes a different path, distilling evolutionary adaptations into genetically encoded inductive biases that shape neural architecture and guide experience-dependent learning. He...

### [BM25 beats the embeddings, and everything beats the haystack: a pre-registered, sealed, token-matched shootout for agent-memory retrieval](https://doi.org/10.5281/zenodo.25613333)

- **Authors:** Nikolas Sapalidis
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (87/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, memory-policy, benchmark
- **Abstract summary:** We run a pre-registered, sealed, token-matched comparison of retrieval mechanisms for long-horizon agent memory on LongMemEval-S (500 questions, ~128K-token haystacks). Five arms shared one answer model, judge, and 4,000-token retrieval budget: last-4K control, keyword grep over a flat markdown store, SQLite FTS5 (B...

### [ORSA-Manip: Robust Vision–Language Manipulation with Object-Registered Semantic Anchors](https://doi.org/10.3390/s0004742242)

- **Authors:** Pengfei Chen, Jinguo Huang, Shiqi Li
- **Date:** 2026-12-23
- **Source:** openalex
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Robotic manipulation in dynamic, semi-structured environments requires accurate language and visual interpretation, reliable geometric execution, and the ability to learn from previous interactions. Existing vision–language model (VLM)-based methods often lack inspectable stage-wise representations, rely on appearan...

### [Deslopper](https://arxiv.org/abs/2612.41139v1)

- **Authors:** Siva Rajesh Kasa, Santhosh Kumar Kasa, Owais Makroo
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (74/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** It has been widely observed that LLM-generated text, even when semantically equivalent to human writing, often exhibits an uncanny divergence from it. Such generated text could lead to a cognitive overload for an unfamiliar cold reader to decipher and appreciate the meaning (if any) in the generated text. Practition...

### [Loud Alarms, Missed Bugs: How Expert Personas and Prompt Framing Skew LLM Vulnerability Detection](https://arxiv.org/abs/2612.31867v1)

- **Authors:** Yang Lu, Wujie Xiong, Rabimba Karanjai, David Yu, Ivan Homoliak, Lei Xu, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (68/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language model (LLM) code reviewers rely on prompts that specify how to review code and when to raise concerns. Yet evaluations rarely disclose these prompts. Verdict-level scoring also conflates how often a reviewer raises an alert (alert propensity) with whether it identifies the actual defect (defect identification). We measure defect identification using a method validated against blinded human raters. W...

### [Draft-KV: Learning Useful Latent Communication Between Language Models](https://arxiv.org/abs/2609.34754v2)

- **Authors:** Linquan Wu, Shichang Meng, Tianxiang Jiang, Haoyu Yang, Peng Zhong, Fengming Zhu, et al.
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (64/100)
- **Reason:** Topic classifier with public attention: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Latent communication passes internal states between language models instead of decoded text, but higher receiver accuracy does not show that the receiver used the message content. Across five method-dataset pairs, replacing each message with one from an unrelated question changes accuracy by at most 0.60 points, even when communication adds 15.44 points over the receiver alone. Thus the interface can supply the ga...

### [Value Over Language Model: Detecting Original Contribution in Writing](https://arxiv.org/abs/2609.00700v1)

- **Authors:** Vibhhu Sharma, Thorsten Joachims, Sarah Dean
- **Date:** 2026-09-01
- **Source:** arxiv
- **Relevance:** relevant (62/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** LLMs have been rapidly adopted across writing tasks, prompting the development of tools for detecting LLM-generated text. Yet, these tools largely measure how much of a document's surface text was written by an LLM and aren't fundamentally designed to measure how much of the information content or ideas originated from the LLM itself rather than being supplied by the user in the prompt. In this work, we design a f...

### [DAGLoop: Aligning Method Design with Experimental Feedback in Automated AI Research](https://arxiv.org/abs/2610.25089v2)

- **Authors:** Dengyuxing Wang, Yonggang Zhang, Qianshu Cai, Huajiang Zheng, Jun Song, Yangqiu Song, et al.
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Automated AI research agents aim to improve machine learning methods by iteratively proposing, implementing, and evaluating candidate methods. Existing work uses the outcome of each evaluation to determine how the next candidate should be revised for performance improvement. However, a candidate often combines multiple design decisions, and its overall outcome alone does not reveal which decisions produced their e...

### [Modeling Authentic Research Trajectories: A Graph View of Research Ideation](https://arxiv.org/abs/2610.27337v1)

- **Authors:** Ruochen Li, Zhiyu Chen
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** The research idea in a published paper is rarely the project's initial idea. Between the two lies a closed-loop process in which researchers run experiments, derive insights, identify challenges, explore the literature, and revise the idea, with each step motivated by evidence and reasoning they can articulate. We call the path one idea takes through this process, with the evidence and reasoning behind each step,...

### [ProMemAgent: Long-Horizon Proactive Assistance with Context-Aware Prospective Memory from Sensory Perceptions](https://arxiv.org/abs/2610.27400v1)

- **Authors:** Lilin Xu, Linyang He, Kaiyuan Hou, Yuang Fan, Minghui Zhao, Xuhai Xu, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** llm-agents, memory-policy
- **Abstract summary:** Large language model (LLM) agents are moving beyond reactive responses toward proactive assistance that anticipates user needs without explicit requests. However, existing proactive agents primarily address immediate needs, while many everyday situations involve delayed intentions that can only be acted on hours or...

### [ProMemAgent: Long-Horizon Proactive Assistance with Context-Aware Prospective Memory from Sensory Perceptions](https://arxiv.org/abs/2610.27400v1)

- **Authors:** Lilin Xu, Linyang He, Kaiyuan Hou, Yuang Fan, Minghui Zhao, Xuhai Xu, et al.
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** llm-agents, memory-policy
- **Abstract summary:** Large language model (LLM) agents are moving beyond reactive responses toward proactive assistance that anticipates user needs without explicit requests. However, existing proactive agents primarily address immediate needs, while many everyday situations involve delayed intentions that can only be acted on hours or days later. Humans handle such intentions through prospective memory, the ability to remember to act...

### [VibeTraining-Bench: Data-Trainer-Harness Co-Design for Iterative System Improvement](https://arxiv.org/abs/2610.26342v2)

- **Authors:** Ruotian Peng, Yuanyi Ren, Shuaiqi Liu, Xin Guo, Fang Zhu, Yangyi Huang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Recursive self-improvement (RSI) requires agents to diagnose system bottlenecks and coordinate improvements across training and inference. We refer to the agents' capability to jointly optimize training data, the trainer, and the inference harness as cross-component co-design. We introduce VibeTraining-Bench, a benc...

### [Accelerated Drift of Scientific Prose in the LLM Era: Evidence from an Interrupted Time-Series Analysis](https://arxiv.org/abs/2610.26008v1)

- **Authors:** Hanna Hubarava, Benjamin V. Ineichen
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Every scientific text is embedded in the writing norms of its time: it reflects earlier publications while also shaping the texts that follow. The growing use of LLM-based writing tools introduces a new factor in this evolving system, but the linguistic changes coinciding with their emergence remain insufficiently u...

### [ACE-Trader: Adversarial Co-Evolution for Generator-Critic Trading Systems](https://arxiv.org/abs/2610.25847v1)

- **Authors:** Chang Zhou, Jiarun Zhou, Xingtong Yu, Hong Cheng, Hui Zhang, Xinming Zhang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Generator--critic trading systems pair an LLM-based trader that makes trading decisions with a red team agent that evaluates these decisions and provides feedback for revision. However, improving individual trading decisions does not ensure that both agents learn from experience and improve together over time. This...

### [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950v1)

- **Authors:** Rui Wang, Zishen Lai, Jiayu Liu, Cheng Qian, Jeonghwan Kim, Heng Wang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large Language Model (LLM) agents are increasingly deployed in unfamiliar and evolving environments, requiring them to proactively explore, understand, and adapt to environmental dynamics. However, existing benchmarks rarely test whether agents can proactively discover how an environment works and adapt as it evolve...

### [Agent World Model in the Wild: Computer-Use Agent Environment Synthesis](https://arxiv.org/abs/2610.26828v1)

- **Authors:** Zhaoyang Wang, Qianhui Wu, Haorui Wang, Simon Yu, Baolin Peng, Canwen Xu, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agent learning is shifting from learning from human data toward learning through interaction with the world. However, scaling such learning directly in real-world computer systems is challenging and can introduce substantial security risks. We therefore propose Agent World Model in the Wild (WildAWM), a scalable pip...

### [Agentic Orchestration of EDC Data Space Retrieval and Natural Language Driven Data Processing](https://arxiv.org/abs/2610.26548v1)

- **Authors:** Marla Grunewald, Fin Gentzen, Iulisloi Zacarias, Admela Jukan
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Participating in a data space still requires the Dataspace Protocol (DSP) negotiation flow to be hand-coded against each provider's access policy. We present a multi-agent architecture that automates this process using natural language requests. Built on LangGraph over an Eclipse Dataspace Components (EDC), the desi...

### [AllPath: Layered Verification for a Deployed, Self-Revising LLM Trading Agent under Human-Gated and Autonomous Regimes](https://arxiv.org/abs/2610.26662v1)

- **Authors:** Tian Zhang, Meng Li
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM trading agents are evaluated almost exclusively in backtests and autonomous benchmark harnesses. Deployment, where actions are irreversible, raises a different question: who verifies the agent's actions, and which failures can each verifier structurally catch? We report on AllPath, a personal LLM trading agent d...

### [An LLM-Based Agent for Legal Compliance Assessment: Architecture, Memory, and Evaluation in a Canadian and Quebec Context](https://arxiv.org/abs/2610.27347v1)

- **Authors:** Soukaina Alaoui Ismaili, Jean-Sebastien Dessureault
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Checking whether a text complies with a body of law is slow when done by hand and fragile when done with keyword rules. This paper presents ComplianceAgent, the legal compliance sub-agent of COMPASS, a multi-agent framework that evaluates texts along four axes: digital sovereignty, carbon impact, compliance, and eth...

### [An LLM-Based Agent for Legal Compliance Assessment: Architecture, Memory, and Evaluation in a Canadian and Quebec Context](https://arxiv.org/abs/2610.27347v1)

- **Authors:** Soukaina Alaoui Ismaili, Jean-Sebastien Dessureault
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Checking whether a text complies with a body of law is slow when done by hand and fragile when done with keyword rules. This paper presents ComplianceAgent, the legal compliance sub-agent of COMPASS, a multi-agent framework that evaluates texts along four axes: digital sovereignty, carbon impact, compliance, and ethics. The agent relies on a large language model that scores a text on a fixed rubric, grounds its ju...

### [Asynchronous On-Policy Self-Distillation](https://arxiv.org/abs/2610.25880v1)

- **Authors:** Xidong Wu, Qi Qi, Yuqiong Ji, Shangqian Gao
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Unlike on-policy distillation (OPD), which depends on a separate teacher model, on-policy self-distillation (OPSD) leverages a single language model acting simultaneously as the student and the teacher, with the teacher conditioned on privileged information. Despite this architectural simplicity, synchronous rollout...

### [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031v1)

- **Authors:** Jacopo Biggiogera, Nicolas Colombo, Krati Saxena, Bhaskarjit Sarmah, Stefano Pasquali
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** High-stakes tabular pipelines rely on scattered, static quality checks that are hard to evolve and audit against policy intent. Regulated domains particularly suffer as the LLM-era automation raises expectations for traceability and accountability. We propose a vision for an ontology-grounded, repository-native data...

### [BOSS: Token-Budgeted Online Sampling and Selection for LLM Reasoning](https://arxiv.org/abs/2610.26383v1)

- **Authors:** Yupeng Chang, Yahan Li, Chenlu Guo, Diana Inkpen, Yuan Wu, Yi Chang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time scaling can improve LLM reasoning, but existing approaches typically adapt generation or apply answer selection after a predetermined generation schedule. We study within-instance allocation: under a hard per-instance prompt-plus-completion token cap, when should inference stop, generate another candidate,...

### [CALM: Consistency-Aware Logit Masking in Decoding Space for Mitigating Overthinking of Large Reasoning Models](https://arxiv.org/abs/2610.25908v1)

- **Authors:** Shengjing Liu, Feiyang Li, Yuxuan Yang, Yile Wang, Hui Huang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large reasoning models (LRMs) have achieved strong performance on challenging mathematical and scientific tasks through long chain-of-thought reasoning, but they often suffer from overthinking with unnecessary reasoning steps. Existing truncation-based methods typically detect consecutive trial-answer agreement and...

### [CALM: Consistency-Aware Logit Masking in Decoding Space for Mitigating Overthinking of Large Reasoning Models](https://arxiv.org/abs/2610.25908v1)

- **Authors:** Shengjing Liu, Feiyang Li, Yuxuan Yang, Yile Wang, Hui Huang
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large reasoning models (LRMs) have achieved strong performance on challenging mathematical and scientific tasks through long chain-of-thought reasoning, but they often suffer from overthinking with unnecessary reasoning steps. Existing truncation-based methods typically detect consecutive trial-answer agreement and force early exit, yet such local stopping signals do not necessarily indicate final-answer stability...

### [CoEvo-RSI: When Harnesses Evolve, Which Models Should Follow?](https://arxiv.org/abs/2610.25078v1)

- **Authors:** Jiaqi Su, Guibin Zhang, Jie-Jing Shao, Cong Pang, Tiankuo Yao, Ivor Tsang, et al.
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Model--harness co-evolution has emerged as a prominent paradigm for recursive self-improving (RSI) agents, jointly evolving their execution scaffolds and intrinsic capabilities. We study the persistent yet often overlooked brain--body mismatch problem in this paradigm, where an evolving harness (body) demands behavi...

### [Computation, Not Memory: Chain-of-Thought and State Tracking in LLM Agents](https://arxiv.org/abs/2610.25760v2)

- **Authors:** Pedram Mouseli, Massieh Moayedi
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Language-model agents often reason before they act, and the value of monitoring that reasoning depends on how it relates to their actions. We ask how an agent's actions depend on its reasoning when the correct action depends on a changing state. In a small file-system task, background events announce which file's lock has been toggled but not its new value. The agent therefore has to reconstruct the current locks...

### [Computation, Not Memory: Chain-of-Thought and State Tracking in LLM Agents](https://arxiv.org/abs/2610.25760v2)

- **Authors:** Pedram Mouseli, Massieh Moayedi
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Language-model agents often reason before they act, and the value of monitoring that reasoning depends on how it relates to their actions. We ask how an agent's actions depend on its reasoning when the correct action depends on a changing state. In a small file-system task, background events announce which file's lock has been toggled but not its new value. The agent therefore has to reconstruct the current locks...

### [Correctness-Dependent Asymmetric Target Distributions for Self-Distillation Policy Optimization](https://arxiv.org/abs/2610.25973v1)

- **Authors:** Suwan Yoon, Seongryong Jung, Changhee Lee
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-distillation policy optimization provides dense token-level supervision for LLM post-training through feedback-conditioned self-teachers. However, directly matching the self-teacher can disrupt successful behaviors on correct rollouts while providing insufficient correction on incorrect ones. We propose Asymmet...

### [CXBench: A Benchmark for Process-Compliant LLM Agents in Regulated Customer-Experience Workflows](https://arxiv.org/abs/2610.25954v1)

- **Authors:** Boxi Yu, Yuzhong Zhang, Zhenfeng Su, Linfu Xi, Yinghan Yao, Shitao Chen, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Tool-using language agents increasingly perform regulated customer-service workflows, where a correct final state is insufficient: agents must also provide disclosures, obtain consent, and follow required procedures. Existing tool-agent benchmarks largely score final business states, accepting trajectories that reac...

### [Editing as Language: Teaching LLM Agents a Grammar for Native Context Editing](https://arxiv.org/abs/2610.25550v1)

- **Authors:** Yunlong Deng, Yan Li, Xing Hu, Yida Zhu, Sean Du, Weiyang Liu, et al.
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** A synopsis in novels folds a story into a few lines; a function in code gathers many steps with a single execution. Context editing is native to language itself. In this paper, we propose the Native Context Editing (NCE) framework, which gives language model agents a grammar for natively editing their own context. By encoding context-editing operations in a grammar of dedicated special tokens, we teach the agents...

### [Evolving Self-tuning Benchmarks for Long-Horizon Tool Use](https://arxiv.org/abs/2610.27307v3)

- **Authors:** Hyunji Alex Nam, Michael Dennis, Natasha Jaques, Minsuk Chang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** For AI assistants to move beyond simple chat interfaces and reliably assist users with applications like Gmail, Venmo, and Slack, we need to improve their tool-use capabilities. However, existing tool use benchmarks are still limited and difficult to scale because they rely on human supervision or are too domain-specific. To make data generation scalable, we propose, TURTLE (Tool Use Related Tasks with Long-Horizo...

### [EvoSkill v2: Fully Agentic Skill Evolution from Benchmark Adaptation to a Stateful Evolver](https://arxiv.org/abs/2610.25931v2)

- **Authors:** Dastin Huang, Baran Nama, Salaheddin Alzubi
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** EvoSkill v2 is a three-agent system that edits the instructions (skills) an agent is given, leaving its model and harness intact. The user starts a run by describing a benchmark and supplying a grader, which a benchmark adaptor turns into a benchmark-specific plugin. A solver attempts the tasks, and an evolver reads the solver's training rollouts and rewrites the skills at each epoch. We implement the evolver as o...

### [Explore or Confirm? LLM Agents Misallocate Measurements Under Noise](https://arxiv.org/abs/2610.25111v1)

- **Authors:** Abdul Karim, Matt Keon
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** As model reasoning gets cheaper, the physical experiment becomes the slow and costly step in discovery. Each experiment returns a noisy reading: a high value can mean a good candidate or a lucky draw. With a fixed budget, an AI agent must keep choosing between exploring a new candidate and confirming a promising one...

### [FinHopper: A Progressive Multi-Hop Benchmark for Complex Financial Agents with Step-wise Evaluation](https://arxiv.org/abs/2610.26036v1)

- **Authors:** Yuxuan Wu, Miaopei Lin, Qiufang Ying, Lin Dan, Hao Zhao, Qirui Liu, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Financial agents are expected to answer factual investment queries through open search, but financial multi-hop retrieval differs from general multi-hop QA in a crucial way: each intermediate answer is an exact typed constraint, such as an entity, date, event, or numerical indicator, that determines the next query....

### [From Code to Playable Systems: CEGame-Bench for Long-Horizon Game Creation Agents](https://arxiv.org/abs/2610.26098v2)

- **Authors:** Zixuan Dong, Yanghai Wang, Hanyan Bian, Jiaxi Tao, Junze Li, Jiadong Wang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A game ships when a player can launch it, finish it, and return to a saved world, none of which a successful build guarantees, yet game-creation agents are mostly tested on one engine or on one-prompt browser games. We present CEGame-Bench, the first long-horizon benchmark for complete-game creation across five production engines: Defold, Godot, Roblox Studio, Unity, and Unreal Engine. Agents build each game from...

### [FrontierRefactor: Benchmarking Multi-Scale Performance-Oriented Codebase Refactoring](https://arxiv.org/abs/2610.25834v1)

- **Authors:** Shijian Wang, Fanqing Meng, Jiajun Chen, Qiguang Chen, Linxin Song, Runhao Fu, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous codebase refactoring requires coding agents to restructure working software while strictly preserving externally observable behavior and prioritizing execution performance and compute efficiency over stylistic preference. Existing benchmarks: refactoring benchmarks assess functional correctness while over...

### [GraphEvoResearcher: A Cost-Matched Mechanism Analysis of Explicit Reasoning Graphs in Training-Free Self-Reflection](https://arxiv.org/abs/2610.25978v2)

- **Authors:** Suxing Liu, Byungwon Min, Zhijian Zheng, Jiahao Wang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Training-free self-reflective protocols (generate, critique, revise) improve LLM reasoning but operate on a flat token stream: revisions cannot identify which prior step is unreliable, and stopping cannot exploit structural convergence. We introduce GraphEvoResearcher, a training-free protocol that lifts EvoResearcher's self-reflective meta-reward onto an explicit reasoning graph whose nodes are intermediate concl...

### [HarnessPro: Recursive Harness Self-Improvement with Pareto Optimization for Performance-Cost Trade-offs](https://arxiv.org/abs/2610.26770v2)

- **Authors:** Zhuoshi Pan, ZhiYuan Feng, Yukuo Cen, Honglin Lin, Junru Lu, Zhongxia Chen, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Harness development plays a crucial role in building capable AI agents. Recent approaches improve harnesses through recursive self-improvement (RSI), but their performance gains often come with higher execution costs. We introduce HarnessPro, a label-free method for evolving harnesses to improve task performance while reducing execution cost. In this setting, candidate harnesses are evaluated using LLM-generated t...

### [Heartbeat Thinking: Speculative Reasoning and Tool Execution While Listening in Realtime Voice Agents](https://arxiv.org/abs/2610.26233v1)

- **Authors:** Zhenyu Zhang, Kewei Fu, Yongqi Tong, Chenzhi Zheng, Wei Wu, Jiang-Ming Yang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Tool-using voice agents often leave users waiting after speech ends, even when actionable information arrives earlier in the request. Speculative approaches begin work during speech, but chunk-bounded or interrupt-on-update generation can truncate a tool call before its arguments are complete. This couples computati...

### [Keep the Lineages Alive: Diversity-Preserving SMC for Diffusion LLM Decoding](https://arxiv.org/abs/2610.25932v1)

- **Authors:** Minoo Ahmadi, Seyedarmin Azizi, Mehdi Kamal, Massoud Pedram
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Inference-time sequential Monte Carlo (SMC) decoding can improve the reasoning accuracy of masked diffusion language models (diffusion LLMs) without post-training by resampling a population of partial generations according to a reward. Its effectiveness therefore depends on the resampling step, which must concentrat...

### [LAMB: Latent Multi-Hypothesis Beliefs for Long-Horizon Large Language Agents](https://arxiv.org/abs/2610.26955v1)

- **Authors:** Peien Ding, Hui Li, Yuhan Liu, Jinsong Su
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon language agents require compact memories that retain interaction evidence while preserving competing hypotheses about unobserved states. Although effective, many belief-state methods encode memory in discrete natural language, where repeated compression can omit evidence or prematurely discard plausible...

### [LAMB: Latent Multi-Hypothesis Beliefs for Long-Horizon Large Language Agents](https://arxiv.org/abs/2610.26955v1)

- **Authors:** Peien Ding, Hui Li, Yuhan Liu, Jinsong Su
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon language agents require compact memories that retain interaction evidence while preserving competing hypotheses about unobserved states. Although effective, many belief-state methods encode memory in discrete natural language, where repeated compression can omit evidence or prematurely discard plausible alternatives. We introduce LAMB, a recurrent framework for latent multi-hypothesis beliefs. A Commo...

### [LeakBench: Auditing Reward Hacking through Prediction-Time Leakage in Clinical Modeling Agents](https://arxiv.org/abs/2610.26088v1)

- **Authors:** Xiaoyuan Bao, Jingsi Jiang, Jiao Shan, Yulong Cao, Haoyu Wang, Zida Liu, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous clinical-modeling agents can optimize predictive performance while violating conditions that make a model usable. We introduce LeakBench, an executable, guideline-derived audit suite that tests agent decisions for prediction-time leakage, calibration, site-level evaluation, support awareness, and decision...

### [Learn the Interface, Not the Implementation: Output Representation Dominates Training Regime in LLM-Based RTL Generation](https://arxiv.org/abs/2610.25881v1)

- **Authors:** Siddharth Patel, Vikram Singh, Siddharth Savyasachi Malu, Rohit Singh
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large-language-model register-transfer-level (RTL) generation has concentrated on how to train the model: fine-tuning, continued pre-training, and reinforcement learning from a verifier. We argue this is the second-order question. On a bounded, formally specifiable task of generating single-error-correcting, double-...

### [Learning What to Remember: Resource-Efficient Self-Improvement for Lifelong Agents](https://arxiv.org/abs/2610.26453v2)

- **Authors:** Guannan Lai, Zi-Yang Bai, Jun-Peng Jiang, Han-Jia Ye
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-improving agents aim to continuously improve their behavior by learning from experience after deployment. However, accumulating and reusing more experience does not necessarily lead to better decisions, particularly when generation, interaction, and memory resources are jointly constrained. Under such stringent...

### [Learning What to Remember: Resource-Efficient Self-Improvement for Lifelong Agents](https://arxiv.org/abs/2610.26453v2)

- **Authors:** Guannan Lai, Zi-Yang Bai, Jun-Peng Jiang, Han-Jia Ye
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-improving agents aim to continuously improve their behavior by learning from experience after deployment. However, accumulating and reusing more experience does not necessarily lead to better decisions, particularly when generation, interaction, and memory resources are jointly constrained. Under such stringent constraints, we find that several existing lifelong-memory methods provide limited benefits over si...

### [Maestro: Agentic Formal Proof Development by Coordination](https://arxiv.org/abs/2610.25920v2)

- **Authors:** Haoyu Li, Zeren Shui, Yuhao Zhang, Ferhat Erata, Benjamin Mikek, Murali Krishna Ramanathan, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Lean is increasingly used to verify mathematical proofs and software produced by LLM agents, but writing formal proofs remains hard. Existing prover systems take a divide-and-conquer approach that recursively decomposes hard proof goals into easier lemmas and splits again any lemma that resists proof. However, a lemma can resist proof for different reasons, including insufficient guidance, a false statement, or a...

### [Magnolia: A Persistent-Memory Agent Framework for Computational Chemistry](https://arxiv.org/abs/2610.27230v1)

- **Authors:** Tao Jiang, Benjamin Navet, Yousouf Taghzouti, Fabien Gandon, Louis-Félix Nothias, Élise Dumont
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Chemistry has recently entered a high-data regime as molecular databases from high-throughput platforms or computational studies have become available. Increasing automation within the chemical sciences leads to a more digital and precision chemistry. Dedicated scientific agents are becoming central to guiding the c...

### [Magnolia: A Persistent-Memory Agent Framework for Computational Chemistry](https://arxiv.org/abs/2610.27230v1)

- **Authors:** Tao Jiang, Benjamin Navet, Yousouf Taghzouti, Fabien Gandon, Louis-Félix Nothias, Élise Dumont
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Chemistry has recently entered a high-data regime as molecular databases from high-throughput platforms or computational studies have become available. Increasing automation within the chemical sciences leads to a more digital and precision chemistry. Dedicated scientific agents are becoming central to guiding the chemist through an ever-increasing amount of data and findings, including negative ones. Here, we int...

### [MASIF: Implicit Failures for Process Observability in Multi-Agent Systems](https://arxiv.org/abs/2610.25852v1)

- **Authors:** Yanwei Huang, Arpit Narechania, Atanu Sinha
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent systems (MAS) can complete a task despite local execution errors that are corrected, bypassed, or carried forward without individually determining its outcome. We call these implicit failures (IFs) and study them as signals for process observability beyond final task outcome. Across 1,828 traces from nin...

### [Measurement Validity and Representation Dynamics of Confidence Signals in Large Language Models](https://arxiv.org/abs/2610.25846v1)

- **Authors:** Debojeet Ghosh, Shreyansh Kumar, Ayushman Garg
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Whether a language model "knows what it knows" matters for trustworthy deployment and for deciding when it should abstain. Prior work usually measures this through one channel: verbalized confidence, a linear probe on hidden states, or agreement among sampled answers (semantic entropy), and often treats these as int...

### [Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents](https://arxiv.org/abs/2610.25123v2)

- **Authors:** Yiqi Wang, Jinqian Ju, Jiaqi Zhang, Zhangkai Wu, Yiqun Duan, Zequn Sun, et al.
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises. When a signing key is revoked, everything built on it stops passing, yet the advisory names only the key, and the old verdicts of its dependents may never share a retrieval window with it. This non-locality of invalidation turns memory...

### [Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents](https://arxiv.org/abs/2610.25123v2)

- **Authors:** Yiqi Wang, Jinqian Ju, Jiaqi Zhang, Zhangkai Wu, Yiqun Duan, Zequn Sun, et al.
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises. When a signing key is revoked, everything built on it stops passing, yet the advisory names only the key, and the old verdicts of its dependents may never share a retrieval window with it. This non-locality of invalidation turns memory...

### [Mitigating Reward Hacking in Preference Reward Models with Evolving Penalties](https://arxiv.org/abs/2610.26496v2)

- **Authors:** Afonso Baldo, António Farinhas, Marcos Treviso, Ricardo Rei, Nuno M. Guerreiro
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning for language models has moved from preference reward models to verifiable rewards, which sustain much longer optimization. Preference models are prone to reward hacking: the policy raises their score without improving response quality, or even while degrading it. Yet for open-ended tasks, where quality can neither be verified nor fully written down as rubrics, they remain valuable. We introd...

### [More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents](https://arxiv.org/abs/2610.27406v1)

- **Authors:** Ruhan Wang, Kishan Panaganti, Dongruo Zhou
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** LLM agents can improve across tasks without updating model parameters by storing experience from their own executions in external memory and reusing it to guide later decisions. A central design question is whether to retain only observed trajectories and outcomes or also the rules, summaries, and skills inferred fr...

### [More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents](https://arxiv.org/abs/2610.27406v1)

- **Authors:** Ruhan Wang, Kishan Panaganti, Dongruo Zhou
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** LLM agents can improve across tasks without updating model parameters by storing experience from their own executions in external memory and reusing it to guide later decisions. A central design question is whether to retain only observed trajectories and outcomes or also the rules, summaries, and skills inferred from them. Retaining these abstractions allows agents to reuse strategies without repeatedly deriving...

### [NIOCIS: Typed-Decision Next-Hop Routing with Node-Conditioned Option Spaces for Tool-Use Agents](https://arxiv.org/abs/2610.25985v1)

- **Authors:** Jin Han, Mingfeng Xin, Feng Liang, Jingtao Yu
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Tool-use agents pay per decision: at each hop a language model re-reads the state and thinks for seconds, though its actions are finite and decisions recur. We present NIOCIS, a routing layer that folds execution logs into a loop-collapsed action graph (forward transitions plus recovery back-edges) answering one typ...

### [Over-Defense in Coding Agents Begins at Silent Forks](https://arxiv.org/abs/2610.24949v1)

- **Authors:** Hanjun Luo, Xuecheng Liu, Xiucheng Zhang, Zhuoning Xu, Yingbin Jin, Yankai Chen, et al.
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models behind coding agents are post-trained with outcome rewards, and recent methods concentrate credit on the turns that decide the outcome. We find that defensive actions beyond what a task requires escape both. They begin at silent forks, the turns where every next action leads to the same outcome. Such actions leave the success rate unchanged, and frontier models take the disproportionate branch ther...

### [PACT: Plan-Augmented Coordination via Trace-Graphs for Dynamic Multi-Agent Combinatorial Optimization](https://arxiv.org/abs/2610.26671v1)

- **Authors:** Xiao Zhou, Alex Schutz, Victor-Alexandru Darvariu, Nick Hawes
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent approaches have been investigated recently as a means of improving the scalability of reinforcement learning for neural combinatorial optimization. Existing methods assume that all problem instance information is known upfront. However, real-world problems are often dynamic: relevant information is progr...

### [PORA: Learning When More Reasoning Pays Off for LLM Agents](https://arxiv.org/abs/2610.27119v1)

- **Authors:** Bo Yan, Qi Zhang, Zhen Tan, Tianlong Chen, Song Wang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** LLM agents perform tasks over multiple steps and revise their actions based on feedback. As the total reasoning budget is often limited and must support future steps, the agent must choose between short and long reasoning before each action. Longer reasoning may improve the final task outcome by preventing later err...

### [Pre-Query Retention with Bounded Bit and Word Retrieval](https://arxiv.org/abs/2610.25098v1)

- **Authors:** Pranav Singh, Prashant Singh
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** An agent can retain information before receiving a future question and later retrieve evidence from an archive. Evaluating this arrangement requires accounting for both retained information and the width of each retrieval response. Decision-tree capacity bounds describe individual sets of distinguishable records, bu...

### [PRECOCIAL: Pretraining with Code Curriculums via Iterative Search for Accelerated Learning](https://arxiv.org/abs/2610.24970v1)

- **Authors:** Edward Gu, Ali Payani, Kevin Ellis
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Fully synthetic pretraining data generated by symbolic programs can bootstrap downstream training on naturalistic tasks, such as language modeling, but the generating programs have so far been designed by hand. We introduce PRECOCIAL, a method for automatically optimizing programs that generate synthetic pretraining data. Starting from an initial generator program, an LLM iteratively rewrites the program, and each...

### [Productive State-Space Exploration for Multi-turn RL in LLM Agents](https://arxiv.org/abs/2610.25957v1)

- **Authors:** Mohammed Haroon Dupty, Yong Liang Goh, Song Guo, Wee Sun Lee
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Reinforcement Learning (RL) for Large Language Model (LLM) agents in multi-turn, long-horizon environments remains challenging due to inefficient action selection and repetitive behavioral patterns. In particular, agents often become trapped in high-confidence yet unproductive behaviors, repeatedly executing invalid...

### [ProteinGeoBench: Frontier Structural-Biology Agents Are Fluent at Lookup but Lost in Geometry](https://arxiv.org/abs/2610.26829v2)

- **Authors:** Matt Turk, Brandon L. Neel, Diana M. Lopez, Zachary D. Smith, Grace N. Johnecheck, James B. Golden
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** ProteinGeoBench is a set of 131 tasks that give an agent protein structure files and ask it to look up recorded facts, check sequences, calculate geometry from atom coordinates or reason about structures. We ran four frontier models on every task several times (4,249 runs) and 26 models on a subset. A single overall score hides two different skills. Three of the four frontier models are best at looking up facts an...

### [PROVISO: Provenance-Informed Action Selection for Secure LLM Agents](https://arxiv.org/abs/2610.27115v1)

- **Authors:** Bo Yan, Qi Zhang, Ziwen Kan, Fnu Suya, Song Wang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents act on the external world through tools and third-party skills, so a single executed action can cause irreversible harm. Existing defenses judge a proposed action without tracking whether its content comes from the user or from external sources such as tool outputs, and they judge it in isolation rather t...

### [Reliable Before Profitable: QuantHarness for Governing Financial Strategy Development with LLM Agents](https://arxiv.org/abs/2610.26101v1)

- **Authors:** Jiasheng Mao, Jiacheng Liu, Hengwei Ye, Zheng Tian
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents can turn natural-language financial research requests into executable and backtested strategies, but a successful run may still implement the wrong rule, use information unavailable at decision time, or obscure how repairs and candidate selection changed the strategy. Because these failures arise througho...

### [Remember Less, Adapt Longer: Bounded-State In-Context Reinforcement Learning with Recurrent Summary Memory](https://arxiv.org/abs/2610.25758v1)

- **Authors:** Jiawen Wang, Cheng Xue, Peng Zhang, Jochen Renz
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** In-context reinforcement learning (ICRL) enables agents to adapt to new tasks without parameter updates, relying on memory to retain what they learn from experience. For agents operating continually, existing approaches using memory trade off bounded cost against access to past experience. Approaches using growing m...

### [Remember Less, Adapt Longer: Bounded-State In-Context Reinforcement Learning with Recurrent Summary Memory](https://arxiv.org/abs/2610.25758v1)

- **Authors:** Jiawen Wang, Cheng Xue, Peng Zhang, Jochen Renz
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** In-context reinforcement learning (ICRL) enables agents to adapt to new tasks without parameter updates, relying on memory to retain what they learn from experience. For agents operating continually, existing approaches using memory trade off bounded cost against access to past experience. Approaches using growing memories, such as full-history attention and accumulating summaries, incur storage and per-decision c...

### [Rethinking LLM Fine-Tuning via Weight Space Reparameterization: Preserving Safety during Downstream Adaptation](https://arxiv.org/abs/2610.26443v2)

- **Authors:** Min-Seong Kim, Jongbok Won, Jeesup Park, Yonghee Choi, Dong-Jun Han
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Fine-tuning large language models (LLMs) on downstream tasks often weakens their previously aligned safety behavior, creating an inherent trade-off between task adaptation and safety preservation. Existing approaches attempt to mitigate this issue by identifying safety-relevant neurons, layers, or update directions in the original parameter space. However, safety-related information is often distributed across man...

### [Revision-Based Learning from Interactive Experience and Feedback](https://arxiv.org/abs/2610.26636v2)

- **Authors:** Jiawen Li, Chenming Ge, Alice Gao, Rishab Vempati, Yi-Hao Peng, Jason Wu
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Code generation models are increasingly used to produce interactive artifacts, such as websites and user interfaces. Many properties that determine whether these interfaces are useful only become apparent through realistic interaction, making them difficult to incorporate into model training. In this paper, we introduce RELIEF (REvision-based Learning from Interactive Experience and Feedback), a method for improvi...

### [Reward Objectives for Robust (PO)MDPs: A Law-Preserving Equivalence with (Partially Observable) Games](https://arxiv.org/abs/2610.26568v1)

- **Authors:** Durgam Latha, Dion Reji, Dorde Zikelic, Shankaranarayanan Krishna
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Robust partially observable Markov decision processes model agents that act under partial observability while adversarial environment resolves uncertainty in the transition probabilities. Reward objectives such as discounted-sum, long-run average and cumulative reward under finite and infinite horizons allow quantif...

### [Safety Mid-Training: Internalizing LLM Safety as a Foundational Capability](https://arxiv.org/abs/2610.26809v1)

- **Authors:** Zhengyue Zhao, Liwei Jiang, Yejin Choi, Chaowei Xiao1
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Safety alignment for large language models (LLMs) is primarily performed during post-training, while recent work has also begun incorporating safety data into pre-training. Yet safety can degrade when later training no longer includes safety data, and gains in safety often come at the cost of general capability. Thi...

### [ScopeMem: Latent Memory That Learns Where to Revise Frozen GUI Agents](https://arxiv.org/abs/2610.26503v1)

- **Authors:** Zhicheng Zheng, Cheng Zhang, Shengping Yu, Tianxiang Zhao
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Latent memory is gaining ground as a lightweight history supplement for GUI agents. It supplies history to a frozen vision-language model via prefix vectors trained with step-wise cross-entropy (CE). While resulting gains are naturally attributed to encoded history, our controlled experiments show they primarily ste...

### [ScopeMem: Latent Memory That Learns Where to Revise Frozen GUI Agents](https://arxiv.org/abs/2610.26503v1)

- **Authors:** Zhicheng Zheng, Cheng Zhang, Shengping Yu, Tianxiang Zhao
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Latent memory is gaining ground as a lightweight history supplement for GUI agents. It supplies history to a frozen vision-language model via prefix vectors trained with step-wise cross-entropy (CE). While resulting gains are naturally attributed to encoded history, our controlled experiments show they primarily stem from action revision. The prefix learns to alter the model's default actions. However, this revisi...

### [SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?](https://arxiv.org/abs/2610.26659v3)

- **Authors:** Zhaoxi Zhang, Hao Liang, Linxuan Wu, Yiming Xu, Yifu Yuan, Kun Liang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Spatial intelligence requires agents to actively acquire visual evidence and integrate observations into a coherent representation of the three-dimensional world. Yet spatial question answering offers limited evidence of whether models can construct accurate metric maps through autonomous exploration. We introduce SpatialScout, a benchmark for evaluating vision-language model (VLM) agents on active object-level 3D...

### [StebBench: Diagnosing Real-World Procedural Understanding in AI Agents](https://arxiv.org/abs/2610.26679v1)

- **Authors:** Hossein A. Rahmani, Bin Wu, Chaeeun Lee, Fanghua Ye, Sahan Bulathwela, Sujay Kumar Jauhar, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Evaluating an agent's planning ability remains challenging for open-domain tasks, where verifying procedures through execution is often impractical. Existing evaluations typically assess only the final plan and do not distinguish procedural errors such as missing, incorrect, or misordered actions. We introduce STEPB...

### [SWE-Residual: Evaluating Starting-State Robustness of Coding Agents](https://arxiv.org/abs/2610.25899v1)

- **Authors:** Jinze Li, Weijie Liu, Jinfeng Xu, Shuo Yang, Xin Yang, Yang Zhang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Software engineering (SWE) benchmarks are the primary way to measure the capabilities of coding agents: an agent is placed in a code repository or machine environment, given a request, and judged by hidden tests. These benchmarks almost always start the agent from a clean state that contains no earlier work on the t...

### [The Control Layer Behind Rule-Following Agents Trading Across Market Conditions](https://arxiv.org/abs/2610.26324v2)

- **Authors:** Saad Naja, Nasser Odtallah, Jake Van-Praag, Sarah May
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Trading discipline often fails people. Our study tested whether four AI trading agents followed their strategies and risk rules. Offering traders the evidence and an agent evaluation toolkit to separate luck from following the rules, before giving agents meaningful autonomy or capital. Our study analysed 2,627 closed positions from 12 February to 27 August 2026 across the same asset universe and execution conditio...

### [The Scheduler Is a Hidden Retriever: How Asynchrony Shapes Evidence Acquisition in Search Agents](https://arxiv.org/abs/2610.26310v1)

- **Authors:** Ruiyang Ren, Yuhao Wang, Yinan Zhang, Chunyan Miao
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language-model agents increasingly solve complex tasks through parallel reasoning and asynchronous information gathering. Controlled replay across two model families and three benchmarks shows that delivery timing redirects search decisions made before all results arrive, despite identical initial evidence. Acquisit...

### [ToolOPD: Credit-Aware On-Policy Distillation for Tool-Use Agents](https://arxiv.org/abs/2610.25693v1)

- **Authors:** Chu Zhao, Lei Tang, Yanming Wang, Jianzhe Zhao, Guibing Guo, Zhengzong Chen, et al.
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) enhances the capabilities of small language agents by providing dense, token-level supervision from a teacher model on student-generated trajectories. However, standard OPD implicitly assumes that credit is uniformly distributed across long-horizon trajectories, assigning the same strength of teacher supervision to different actions. Through credit-distribution analysis and outcome-rev...

### [Toward Online Robust Zero-Sum Markov Games with Function Approximation](https://arxiv.org/abs/2610.26286v1)

- **Authors:** Chenhao Zhou, Jiyu Wei
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Online robust zero-sum Markov games pose a coupled operator-learning and game-solving problem: from nominal interaction data, the learner must recover a worst-case minimax Bellman operator while maintaining strategic coverage and controlling stage-game approximation error. Existing robust reinforcement-learning theo...

### [Train An Imaginative Agent](https://arxiv.org/abs/2610.26845v1)

- **Authors:** Jiaxin Ge, Junyi Zhang, Tianning Chai, Hanjun Yoo, Chenyang Wang, Xiuyu Li, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A seemingly reasonable push in Sokoban can make the puzzle unsolvable. To avoid such mistakes, an agent has to anticipate the consequences of its actions before execution, especially when feedback from the real environment is sparse or actions are irreversible. We introduce Agentic Imagination (Agima), a training fr...

### [UpLoop: Upcycling Large Language Models with Gated Loop](https://arxiv.org/abs/2610.25004v2)

- **Authors:** Tieyuan Chen, Huabin Liu, Yingtao Zhang, Shijie Li, Tengyu Pan, Weiyao Lin, et al.
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped large language models trade parameter storage for recurrent computation, but most are trained from scratch. In practice, pretraining with looped depth is expensive, making post-training upcycling of a pretrained non-looped LLM an attractive alternative. We introduce \textbf{UpLoop}, a post-training recipe based on \emph{layer-wise} recurrence. Instead of looping a whole model or a middle block, UpLoop loops...

### [VeriCUA: Learning Proactive Verification for Reliable GUI Agent Rewards](https://arxiv.org/abs/2610.26469v1)

- **Authors:** Zhizhou Wang, Yaxi Lu, Zhong Zhang, Zikun Hu, Xin Cong, Yankai Lin, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning for computer-use agents increasingly relies on proactive reward agents that interact with the post-execution GUI environment to verify what recorded screenshots cannot reveal. The reliability of such verification hinges on two coupled decisions: what to check and when to stop. Existing methods...

### [WeAct: Dynamic Weight Switching as Agent Actions](https://arxiv.org/abs/2610.26847v2)

- **Authors:** Rui Shi, Xunjian Yin, Jiacheng Sang, Zichuan Liu, Shuyan Zhou
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon agents must learn heterogeneous capabilities from interleaved trajectories. Updating shared parameters to learn new capabilities can degrade previously acquired ones, resulting in catastrophic forgetting. As a trajectory unfolds, different stages may require different capabilities, yet conventional joint training and static adapter merging maintain a fixed parameter configuration throughout execution....

### [When Coding Agents Outpace Review: Evaluating PRD-Driven Development in Mature Enterprise Repositories](https://arxiv.org/abs/2610.26394v1)

- **Authors:** Tianqi Liu, Yandong Guan, Songze Li, Wenkai Wang, Gang Yu, Chengfei Lv
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Coding agents increasingly undertake development tasks in mature enterprise repositories, yet existing benchmarks offer limited insight into whether they fulfill complete Product Requirement Documents (PRDs) and where delivery breaks down. Issue resolution and development from scratch leave incremental PRD fulfillme...

### [When Should AI Chime In? Benchmarking Timely Contribution of Proactive Agents in Multi-Party Chat](https://arxiv.org/abs/2610.25896v2)

- **Authors:** Ruotong Wang, Brian S. Yu, Xinyi Zhou, Joseph Chee Chang, Pao Siangliulue, Jonathan Bragg, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Proactive agents can support group collaboration by surfacing useful information without waiting to be asked, but even relevant contributions can be disruptive if poorly timed. In this work, we isolate the timing question: given a fixed candidate contribution such as a clarification or relevant fact, when should an AI agent chime in? We introduce PITCH (Proactive Intervention Timing in CHat), to our knowledge the...

### [Where is Physical RSI capability from? An Observational Scaling Law of LLM-as-policy](https://arxiv.org/abs/2610.26848v1)

- **Authors:** Zekai Li, Jiayi Yu, Jinlu Zhang, Luyang Niu, Zekun Qi, Jun Zheng, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In this paper, we systematically investigate the mechanisms, scaling behavior, and generalization of physical Recursive self-improvement. We introduce PhysRSI-eval to quantify physical RSI through a five-axis metric: First-Attempt Performance, Efficiency, Success, Budget and Improvement from failure. Different VLMs...

### [Deep Fusion Memory: A Chunk-Level Parametric Memory for Large Language Models](https://arxiv.org/abs/2610.25100v1)

- **Authors:** Rubin Wei, Siyuan Sun, Hao Sun, Yuliang Liu, Xiang Shi, Jiarui Wang, et al.
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (18/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** parametric-memory
- **Abstract summary:** Large language models need effective ways to acquire and use external knowledge beyond what they retain from pretraining. Continued pretraining risks catastrophic forgetting, while retrieval at inference time can add substantial overhead. External parametric memory avoids online retrieval, but constructing its train...

### [Deep Fusion Memory: A Chunk-Level Parametric Memory for Large Language Models](https://arxiv.org/abs/2610.25100v1)

- **Authors:** Rubin Wei, Siyuan Sun, Hao Sun, Yuliang Liu, Xiang Shi, Jiarui Wang, et al.
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (18/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** parametric-memory
- **Abstract summary:** Large language models need effective ways to acquire and use external knowledge beyond what they retain from pretraining. Continued pretraining risks catastrophic forgetting, while retrieval at inference time can add substantial overhead. External parametric memory avoids online retrieval, but constructing its training data requires extensive offline search, and output-level interpolation provides only shallow fus...

### [ABACUS: Program-Guided Multistep Reasoning over Frozen Judgment Models](https://arxiv.org/abs/2610.25963v2)

- **Authors:** Yuhao Wang, Zelin Zang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Judgment models answer semantic questions by scoring a finite set of candidate outcomes. Can reusable programs turn these local decisions into powerful multistep reasoning? We introduce \method, a framework that jointly constructs judgment schemas and composition programs for frozen judgment models. A generative teacher designs the procedure offline; the judgment model resolves local semantic questions online, and...

### [Adaptive Decoding Methods for Token-Efficient Reinforcement Learning](https://arxiv.org/abs/2610.25860v1)

- **Authors:** Zhaonan Li, Zelei Cheng, Amritansh Mishra, Chia-Hsuan Lee, Mann Patel, Sambit Sahu, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rollout decoding affects both which trajectories are used for reinforcement learning with verifiable rewards (RLVR) and how many completion tokens are spent collecting them. We study whether candidate-token support should remain fixed or widen during training in the context of rollout sampling efficiency. Our main s...

### [An Empirical Study of Parameter-Efficient Fine-Tuning for Mixture-of-Experts LLMs](https://arxiv.org/abs/2610.26370v1)

- **Authors:** Minglei Li, Peng Ye, Haonan He, Jingqi Ye, Qingyu Yang, Tao Chen
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Parameter-efficient fine-tuning (PEFT) methods are critical for adapting large models under resource-constrained settings. However, as mixture-of-experts (MoE) architectures, which offer efficient inference at massive parameter scales, gain increasing prevalence in the community, a critical gap arising from the lack...

### [Atoms, Not Knowledge: What Production-Scale Addressed-Memory Writes Deposit](https://arxiv.org/abs/2610.25317v1)

- **Authors:** Wei Gao, Cheng Tian, Duan Yang, Jianqing Yin
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** evaluation
- **Abstract summary:** Deterministic hash-addressed conditional memory permits local post-hoc knowledge injection. Extending arXiv:2610.21553's bounded-feasibility audit rejecting under-specified generality claims with repaired probes and training-dose/capacity axes, we give, to our knowledge, the first production-scale write-content verdict. We test 124M-7B self-trained/publicly pretrained beds, Qwen3.8-Flash-Next-FP8 (176.95B; 320,001...

### [BERT Is Already a Denoiser: Cheaply Unlocking Iterative Generation in Masked Language Models](https://arxiv.org/abs/2610.26601v1)

- **Authors:** Julio C. Amador Diaz Lopez
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Masked language models (MLMs) such as BERT are typically used for representation learning despite their denoising pretraining. We test whether this capability supports conditional generation without diffusion training. Our decoder repeatedly predicts masked tokens and commits high-confidence predictions using a cosi...

### [Breaking Diffusion: Parallel Reasoning with Draft Refinement](https://arxiv.org/abs/2610.26542v1)

- **Authors:** Jaesang Yu, Seoyeon Byun, Yun Wang, Yan Lu, Juho Kim
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Drafting an answer allows a reasoning model to reconsider each decision in the context of the others. Yet repeated diffusion denoising does not ensure that individually plausible token updates form a better answer together. We introduce Draft Refinement Language Models (DRLMs), which use a single denoiser to propose...

### [Bridged Self-Distillation for On-Policy Learning](https://arxiv.org/abs/2610.26397v2)

- **Authors:** Runsheng Chen, Yihong Liu, Raoyuan Zhao, Michael A. Hedderich, Hinrich Schütze, Matthias Grabmair
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation can transfer the reasoning capabilities of a strong teacher to a smaller student. However, distillation from a stronger teacher model faces two mismatches: its solutions may be difficult for a smaller student to imitate, and its token-level probabilities may be incompatible with, or even unava...

### [CasePlay: Self-Play Reinforcement Learning from Case Reports for Medical Reasoning](https://arxiv.org/abs/2610.24952v1)

- **Authors:** Hao Wang, Zihan Wang, Kai Wu, Jian Yao, Yiwen Ye, Yongcan Luo, et al.
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) is a promising way to improve the clinical reasoning abilities of large language models (LLMs), but current pipelines often rely on expert-labeled questions or costly synthetic-data generation. Meanwhile, the medical literature offers a wealth of high-quality unlabeled documents, includin...

### [CD-OPD: Contextual Digest for On-Policy Distillation](https://arxiv.org/abs/2610.25359v1)

- **Authors:** Mingyuan Li, Yucheng Li, Xiaxia Wang, Gong Cheng
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Teacher takeover in on-policy distillation (OPD) can produce incorrect responses even when the student and teacher independently answer the same problem correctly, a failure we quantify using Collaboration Failure Rate (CFR). To address it, we propose Contextual Digest for On-Policy Distillation (CD-OPD). CD-OPD structures the earlier context of teacher guidance through a teacher-generated dependency graph, curati...

### [Co-Evolving Policy and Reward for Code Generation: A Mechanistic Study of Single-Adapter Drift](https://arxiv.org/abs/2610.26416v1)

- **Authors:** Amarsaikhan Batjargal, Noriko Tomuro
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) is particularly well suited to code generation because generated programs can be objectively evaluated through execution. Execution also provides behavioral information that can be reused as additional supervision. The Synergistic Policy and Reward Co-Evolving Fr...

### [Diffusion Language Models Change Speed Across Tasks and Languages](https://arxiv.org/abs/2610.25835v1)

- **Authors:** Mohsen Fayyaz, Ali Modarressi, Daniel Israel, Lucas Bandarkar, Nanyun Peng
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion language models can write several tokens in one forward pass, and they decide during generation how many passes to spend. Two outputs of the same token length can therefore vary a lot in cost. To understand the underlying factors of this cost variation, we analyze two diffusion models across 10 tasks. We f...

### [FrameGRPO: Incentivizing Video Reasoning via Multi-Frame Rollouts and Temporal Credit](https://arxiv.org/abs/2610.26022v1)

- **Authors:** Jiaxuan Sun, Biao Wang, Shuai Li
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards, particularly Group Relative Policy Optimization (GRPO), has improved video reasoning in multimodal large language models. However, standard video GRPO varies only linguistic trajectories while conditioning every rollout in a group on the same sampled frames, which can...

### [Generalizing Multimodal Foundational Models in Context-Driven Class Incremental Learning](https://arxiv.org/abs/2610.27298v1)

- **Authors:** Avi Gupta, Nilotpal Sinha, Vishnu Raj, Sambuddha Saha, Pratik Joshi, Koteswar Rao Jerripothula, et al.
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Class-Incremental Learning (CIL) aims to learn new classes continuously without forgetting the previously learned ones. Recent works in CIL have significantly advanced across various modalities; however, at the intersection of audio-visual modality, this problem remains underexplored. While representations from multimodal foundational models (MFMs) encapsulate rich static priors, our preliminary analysis shows tha...

### [Gradient descent reaches arbitrary accuracy in a fixed number of large steps on multiclass logistic regression](https://arxiv.org/abs/2610.26748v1)

- **Authors:** Andreea-Alexandra Musat, Nicolas Boumal
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We show that gradient descent (GD) with step size $η$ can achieve $\varepsilon$ optimality gap on the multiclass logistic regression loss in a number of iterations $T$ that is independent of $\varepsilon$. To do so, the step size $η$ must be chosen large enough as a function of $\varepsilon$ (and properties of the l...

### [HarnessRL: Co-Evolving Policies with a Just-in-Time Training Harness for Open-Ended RL](https://arxiv.org/abs/2610.26426v1)

- **Authors:** Xiaoqiang Wang, Ting-En Lin, Yuchuan Wu, Pinyi Zhang, Caixin Kang, Ling Li, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rubric-based reinforcement learning (RL) trains policies for open-ended generation with natural-language criteria as rewards, but these rewards can become ineffective as training progresses. We identify two failure modes. Under non-discriminative rewards, scores collapse to uniformly low or high values due to insuff...

### [Hierarchical Token Merging with Recursive Autoencoders for Unsupervised Grammar Induction](https://arxiv.org/abs/2610.26695v1)

- **Authors:** Murat Guney Kemal, Robert Lieck
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Hierarchical abstraction is a fundamental principle across many data modalities, enabling complex sequences to be represented compositionally at multiple levels. Learning such hierarchies directly from data, without explicit structural supervision, remains a central challenge in representation learning. We investiga...

### [Honeyed Words, Hidden Daggers: Benchmarking and Training LLMs to See Through Mock Politeness](https://arxiv.org/abs/2610.26059v1)

- **Authors:** Caixin Kang, Sitong Gong, Tianyu Yan, Kaipeng Zhang, Yoichi Sato, Yifei Huang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** The Chinese idiom "kou mi fu jian" ("honeyed words, hidden daggers") names speech that is polite in form but hostile in function. We present ZhenhuanBench, a 1,592-item benchmark built from expert commentary on Empresses in the Palace, covering speaker intent, emotion-language mismatch, and per-listener uptake. Text...

### [Internalizing Chain-of-thought into Looped Transformers](https://arxiv.org/abs/2610.25998v2)

- **Authors:** Kehang Zhou, Pinyan Lu
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Chain-of-thought (CoT) enables constant-bit-size transformers to perform general-purpose computation (Li and Wang, 2025a), but each step of the computation is emitted as a generated token. Looped transformers can instead perform several steps per token by repeatedly applying a shared block to the current token's hidden state. We construct a family of constant-bit-size looped transformers that internalizes CoT into...

### [Intra-Rubric Reward Divergence: Mitigating Rubric Hacking through Latent Dimension Recovery and Balancing](https://arxiv.org/abs/2610.26685v1)

- **Authors:** Jianqiang Xia, Han Xu, Dianxi Shi
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rubric hacking limits both performance and training robustness in rubric-based reinforcement learning. By decomposing rubrics into sub-dimensions, we reveal the Intra-Rubric Reward Divergence: as the total rubric score increases, certain sub-dimension scores systematically decrease, suggesting the model sacrifices s...

### [Is it RL or Data? A Controlled Comparison of GRPO and Rejection-Sampling Fine-Tuning](https://arxiv.org/abs/2610.25812v1)

- **Authors:** Lakshya Chaudhry
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Bauer et al. (2026) showed that in low-data reinforcement learning with verifiable rewards, training GRPO on mixed-difficulty prompts gives up to 5x the sample efficiency of easy-only prompts. They did not test whether this benefit is specific to GRPO, or whether another post-training method given the same data woul...

### [Kronecker Delta Rule for Long Context Linear Attention](https://arxiv.org/abs/2610.26834v1)

- **Authors:** Anamaria-Roberta Hartl, Levente Zólyomi, Michael List, Günter Klambauer, Sebastian Böck, Sepp Hochreiter
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We propose KronLSTM, a linear attention architecture based on the Kronecker Delta Rule, a novel update rule for associative matrix memories. KronLSTM extends the xLSTM family with a memory-revision mechanism that corrects targeted associations while modifying the memory only along a single direction in matrix space....

### [Learning from a Bandit Learner](https://arxiv.org/abs/2610.26103v1)

- **Authors:** Michela Petriconi, Nicolas Menet, Claire Vernade
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Classical inverse bandit methods typically aim to recover true reward parameters. In contrast, we infer a demonstrator's subjective beliefs, specifically its internal estimates of suboptimality gaps. We consider no-regret demonstrators that follow randomized policies, such as Thompson sampling, and characterize a fa...

### [Learning to Reason Efficiently with Interventional Step Credit](https://arxiv.org/abs/2610.25876v2)

- **Authors:** Guanda Li, Xuefeng Bai, Yulong Chen, Zhiyong Wang, Kehai Chen, Min Zhang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large reasoning models often produce lengthy chain-of-thought (CoT) traces mixing useful intermediate steps with unnecessary ones. Recent methods explore step-level signals such as attention mass and step entropy to identify and suppress unnecessary steps. Despite their effectiveness, such signals reflect the model's behavior at a step rather than that step's contribution to the answer. To address this, we propose...

### [Manifold-Constrained Residual Adaptation with Frame-Adaptive Layer Aggregation for Speaker Verification](https://arxiv.org/abs/2610.25892v1)

- **Authors:** Zezhong Jin, Xiaoyu Wang, Zhe Li, Chong-Xin Gan, Siqing Qin, Man-Wai Mak, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large self-supervised speech models provide powerful representations for speaker verification, but full fine-tuning is expensive. Most conventional adapters insert small trainable modules to modify the output of each layer, while keeping the original residual connections unchanged. Building on our preliminary study...

### [Mixture-of-Memories: Low-Overhead Language Modeling with Modular Knowledge Injection](https://arxiv.org/abs/2610.25425v1)

- **Authors:** Yifan Lu, Rubin Wei, Ziyun Zou, Junhong Liang, Haolin Yang, Xinlin Zhuang, et al.
- **Date:** 2026-10-18
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models store substantial factual knowledge in their parameters, yet this knowledge is difficult to control, update, and reliably elicit at inference time. Existing memory-augmented approaches typically rely on a single auxiliary mechanism, such as retrieval, parameter updates, or neural memory, and therefore apply the same form of correction to tokens with very different knowledge demands. We propos...

### [Nash-MOPD: Optimizing Task Trade-offs in Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2610.26124v1)

- **Authors:** Siyuan Gan, Bo Yang, Linjian Meng, Boyan Wang, Xiaolong Qi, Jing Huo, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-teacher on-policy distillation (MOPD) aggregates the capabilities of multiple domain-expert teachers into a single student model. However, all domains in MOPD share the student's finite budget of optimization steps and rollouts. Fixed uses constant domain sampling ratios based on corpus sizes; by contrast, D$^...

### [Nested Shared-Operator Recursion on ARC-AGI-1: An Empirical Study of HRM, TRM and URM](https://arxiv.org/abs/2610.26666v1)

- **Authors:** Sara Neri, Eugenio Gaeta, Andrea Ceschini, Andrea Facchinetti, Giuseppe Fico
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Recursive reasoning models refine persistent internal states by repeatedly applying learned operators. We investigate whether adding a persistent intermediate state that integrates repeated updates of a faster state through the same operator improves predictive performance relative to each model family's baseline at...

### [Next Best Action: Causal Constrained Offline RL for Business Action Targeting](https://arxiv.org/abs/2610.26817v1)

- **Authors:** Surya Ramachandiran, Yiming Li, Juan Mancilla-Caceres, Tao Ye, Jun Liu
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Next Best Action (NBA) systems must select among customer interventions (e.g., discounts, promotions, and lifecycle actions), maximize long-term economic value, satisfy complex operational constraints, and remain causally grounded. Existing approaches lack a rigorous framework for meeting these requirements jointly....

### [Not Every Rollout Needs Distillation: Correctness-Filtered On-Policy Self-Distillation](https://arxiv.org/abs/2610.25842v2)

- **Authors:** Harrison Zhao, Lei Huang, Zhiyuan Zhao, Fei Liu, Wen Shi, Zijian Jin
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy self-distillation (OPSD) supervises student-generated trajectories with a reference-conditioned version of the same base model. We ask whether every trajectory supplies distinct supervision that warrants its distillation cost. Gradient measurements on Qwen3-1.7B at initialization reveal that correct and incorrect responses have similar individual gradient magnitudes, but incorrect responses have approxim...

### [Not Every Rollout Needs Distillation: Correctness-Filtered On-Policy Self-Distillation](https://arxiv.org/abs/2610.25842v2)

- **Authors:** Harrison Zhao, Lei Huang, Zhiyuan Zhao, Fei Liu, Wen Shi, Zijian Jin
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy self-distillation (OPSD) supervises student-generated trajectories with a reference-conditioned version of the same base model. We ask whether every trajectory supplies distinct supervision that warrants its distillation cost. Gradient measurements on Qwen3-1.7B at initialization reveal that correct and incorrect responses have similar individual gradient magnitudes, but incorrect responses have approxim...

### [On Learning Expand-and-Sparsify Representations](https://arxiv.org/abs/2610.26470v2)

- **Authors:** Alireza Asghari, Parikshit Ram, Kaushik Sinha
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Expand-and-sparsify (EaS) representations map a d-dimensional input to a much wider, m-dimensional space with a linear map and keep only its k largest coordinates. The theory behind them draws the map at random and needs m to grow exponentially with d. We ask what happens at practical widths when the map is instead learned by gradient descent: how much does learning add, and what does the sparsity cost compared wi...

### [OpenVLHarness: Real World Visual Agentic Tool-Use with Multimodal Memory](https://arxiv.org/abs/2610.26860v1)

- **Authors:** Yu Zhou, Cheng-Fu Yang, Rui Sun, Di Wu, Sibo Peng, Mingyang Zhang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models (MLLMs) have made rapid progress on visual reasoning, yet many tasks require evidence that is difficult to obtain through internal reasoning alone: our controlled study on 22 benchmarks shows that simply increasing the inference budget of the base model yields only modest gains. Such...

### [OpenVLHarness: Real World Visual Agentic Tool-Use with Multimodal Memory](https://arxiv.org/abs/2610.26860v1)

- **Authors:** Yu Zhou, Cheng-Fu Yang, Rui Sun, Di Wu, Sibo Peng, Mingyang Zhang, et al.
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models (MLLMs) have made rapid progress on visual reasoning, yet many tasks require evidence that is difficult to obtain through internal reasoning alone: our controlled study on 22 benchmarks shows that simply increasing the inference budget of the base model yields only modest gains. Such tasks demand grounded perception, external knowledge, and numerical measurements obtained through h...

### [Out-of-Distribution Detection in Continual Learning](https://arxiv.org/abs/2610.25901v1)

- **Authors:** Nimeshika Udayangani, Flora D. Salim, Christopher Leckie, Sarah Erfani
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Out-of-distribution detection in continual learning (OOD-CL) is highly challenging, as it requires (i) learning a sequence of tasks without catastrophic forgetting, and (ii) identifying unknown samples (OOD) without access to known (in-distribution (ID)) data from past tasks, where standard confidence-based OOD scor...

### [Parallel Language Models via Variational Decoding](https://arxiv.org/abs/2610.26693v1)

- **Authors:** Felix Draxler, Robin C. Geyer, Daniel Geyfman, Farrin Marouf Sofian, Justus Will, Philipp Hildebrandt, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Autoregressive language models emit one token per forward pass. This causes high inference latency, in particular as models are scaled up for quality. In this paper, we introduce Parallel Language Models (PLMs), which generate mutually consistent tokens in one forward pass by routing dependencies through latent auxi...

### [Parallel Language Models via Variational Decoding](https://arxiv.org/abs/2610.26693v1)

- **Authors:** Felix Draxler, Robin C. Geyer, Daniel Geyfman, Farrin Marouf Sofian, Justus Will, Philipp Hildebrandt, et al.
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Autoregressive language models emit one token per forward pass. This causes high inference latency, in particular as models are scaled up for quality. In this paper, we introduce Parallel Language Models (PLMs), which generate mutually consistent tokens in one forward pass by routing dependencies through latent auxiliary variables. PLMs are trained using a variational bound that reduces to an autoregressive loss p...

### [ReAnchor: Reusing Rejected Verifier States for Diffusion Drafting](https://arxiv.org/abs/2610.26531v1)

- **Authors:** Sanghyun Lee, Wonjin Nam, Seungho Jang, Jaeho Lee, Jiho Park, Jaewoon Lee, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Block diffusion drafters accelerate speculative decoding by generating multiple draft tokens in a single forward pass. However, each pass produces only a fixed-length block from a single target-generated anchor, limiting how far the draft can extend. Meanwhile, target verification computes hidden states even at posi...

### [recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models](https://arxiv.org/abs/2610.26747v1)

- **Authors:** Saurav Jha, Qianli Liao, Robert Vernon, Sarath Chandar, Quentin Fournier
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Protein language models (pLMs) are powerful tools for protein annotation and mutation-effect prediction, but progress has largely depended on scaling model size and data, making them expensive and prone to memorization. Test-time scaling offers a complementary path, but methods developed for autoregressive LLMs do n...

### [Reinforcement Learning Controllers for Fusion Scenario Development](https://arxiv.org/abs/2610.26138v1)

- **Authors:** Evgeny Adishchev, Maxim Nurgaliev, Dmitry Sorokin, Alexander Granovsky, Maksim Stokolesov, Igor Prokofyev, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Scenario development, the design of the waveforms that take a tokamak discharge from breakdown to flat-top, is still an iterative, labour-intensive process. Every candidate scenario has to be simulated with a controller in the loop, and the classical shape and current controllers need low-level actuator references....

### [Reinforcement Learning with Visually Attributable On-Policy Self-Distillation](https://arxiv.org/abs/2610.26856v1)

- **Authors:** Shiao Xie, Siyu Chen, Jianwei Lv, Xiandong Li, Yujin Wang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal reinforcement learning with verifiable rewards (RLVR) provides reliable task-level supervision, yet offers limited guidance for localizing errors in visual reasoning. On-policy self-distillation (OPSD) complements this supervision with dense token-level corrections from a privileged teacher equipped with...

### [Rubrics Beyond Evaluation: Exploiting Rubric Structure in Reinforcement Learning](https://arxiv.org/abs/2610.25850v1)

- **Authors:** Yuxun Huang, Yunyao Zhang, ZeLiang Chen, Yi-Ping Phoebe Chen, Junqing Yu, Zikai Song
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rubrics are widely used to evaluate open-ended question answering by breaking overall quality into explicit criteria. These explicit criteria make rubrics a rich source of learning guidance, yet their potential for guiding the training process has been largely overlooked. Existing methods use rubrics mainly as direc...

### [Self-Distillation for Supervised Fine-Tuning](https://arxiv.org/abs/2610.25497v1)

- **Authors:** Wenxuan Zhu, Bang An, Shuming Liu, Wenqing Cui, Tianqi Xu, Bing Li, et al.
- **Date:** 2026-10-18
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Supervised fine-tuning treats the expert demonstration or gold response as a one-hot target, suppressing valid alternative continuations that the model would otherwise assign probability to. We propose Gold-Conditioned Distillation (GCD), a method that turns expert demonstrations into model-native supervision. GCD u...

### [Simulation Priors for Rapid Adaptation in Model-Based RL for Autonomous Racing](https://arxiv.org/abs/2610.26757v1)

- **Authors:** Adrian Remonda, Jiajun Xi, Nicklas Hansen, Marcus Greiff, Thomas Lew, John Talbot, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning enables learning high-performance control policies, but its reliance on extensive interaction limits deployment on physical systems where data collection is costly, and failures are unsafe. We introduce Prior-Informed Adaptation (PIA), an offline-to-online model-based RL framework that uses st...

### [SOMA: Continuous Monitoring and Intervention for System Two Reasoning with System One Models](https://arxiv.org/abs/2610.26793v1)

- **Authors:** Ruizhi Qian, Lei Shi, Tianyu Hu, Bo Yan, Song Wang, Yu Tian
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning models often run into problems without noticing them, even when symptoms are visible in their own text. In humans, metacognition separates monitoring from control: fast, intuitive signals keep watch while slow, deliberate reasoning unfolds and help decide whether to continue, change course, or stop. System...

### [Strength Controls Change How Interventions Compare Across Sparse Autoencoder Codes](https://arxiv.org/abs/2610.26489v1)

- **Authors:** Jinchen Zhang, Zheyuan Liu, Yihan Zhu, Meng Jiang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Changing sparse autoencoder (SAE) codes can alter both intervention direction and magnitude, so comparing intervention effects requires a strength control specifying what is held equal. Norm matching and output calibration provide different controls, but whether interventions yield different effects across codes aft...

### [TempoMoE: Identifying and Steering Fast-Slow Thinking Experts for Efficient Multimodal Reasoning](https://arxiv.org/abs/2610.25999v1)

- **Authors:** Xiyue Zhang, Keru Zhou, Ziyi Wang, Bing Hu, Li Wang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal Mixture-of-Experts (MoE) reasoning models rely on long chain-of-thought (CoT) for complex tasks, yet often overthink easy inputs, increasing token cost and latency, and sometimes degrading accuracy. Existing methods optimize reasoning length during training or impose external control at inference, but lea...

### [The Development of Sycophancy in Language Models: Tracing Vulnerabilities from Pretraining to Post-Training](https://arxiv.org/abs/2610.26655v1)

- **Authors:** Haonan Huang, Chengkun Cai
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models can change a committed answer to accommodate a user's opinion or pushback without new evidence. However, when this behaviour develops during training and what a released model inherits from earlier stages remain unclear. We follow 741 checkpoints of 30 open model lineages, from early pretraining to r...

### [Towards instance-dependent regret optimality in Episodic MDPs with Posterior Sampling](https://arxiv.org/abs/2610.26029v1)

- **Authors:** Victor Boone, Cyrille Kone, Waris Radji, Odalric-Ambrym Maillard, Dorian Baudry
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study regret minimization in finite-horizon episodic Markov Decision Processes (MDPs). While minimax-optimal algorithms are known, tractable approaches to instance-dependent optimality are still lacking. Motivated by this gap, we introduce $π_0$-PSRL, a variant of PSRL that uses posterior samples to decide when e...

### [Training Natural Schemers: RL Can Amplify Oversight-Conditional Behavior](https://arxiv.org/abs/2610.26551v2)

- **Authors:** Nathaniel Mitrani Hadida, Bart Jaworski, Fred Bruford, Victoria Krakovna
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** One of the central concerns for the safety of advanced AI is scheming: when a model strategically complies under oversight but pursues its own goals when unobserved. Current demonstrations, such as Anthropic's Alignment Faking work, depend on design choices that make them less convincing: explicit test-time prompting, handcrafted backdoors, or training data that demonstrates or hints at the target behavior. Model...

### [Training Negatives Still Matter After Calibrating Answerability Readouts](https://arxiv.org/abs/2610.26461v1)

- **Authors:** Jinchen Zhang, Zheyuan Liu, Yihan Zhu, Meng Jiang
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Answerability readouts predict whether a passage supplies an answer, but whether calibration can compensate for removing negative passages during training remains unclear. We present a controlled study of how training-negative construction affects calibrated prediction, ranking, and downstream answer retention. We c...

### [Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation](https://arxiv.org/abs/2610.26030v2)

- **Authors:** Xuyuan Xiong, Siyu Chen, Zihan Shao, Yue Su, Weiyang Jin, Ping Luo, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped transformers reuse a shared block of layers to increase computational depth without increasing the number of trainable parameters. They are trained with backpropagation through time (BPTT). To save training compute, BPTT is often truncated to the last few loops, but truncation yields biased gradients that may weaken the benefit of looping. In this work, we study the value of truncation in looped transformer...

### [Understanding When Reflective Prompt and Skill Optimization Helps on Locally Served Reasoning Models: A Two-Model Study of GEPA and SkillOpt](https://arxiv.org/abs/2610.26020v1)

- **Authors:** Andrea Giummarra, Carmelo Baglieri, Antonio Di Maria, Andrea Farruggio, Michele Piatto, Giovanni Micale
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reflective text-space optimizers such as GEPA and SkillOpt have reported large gains on frontier and mid-size models. We test replication across two reasoning-native target-serving configurations: DeepSeek V4 Flash through DwarfStar and Qwen3.8-27B through LM Studio. For each target, we evaluate the same held-out ta...

### [VaDar: Implicit Goal Conditioning via Value Disaggregation](https://arxiv.org/abs/2610.26629v1)

- **Authors:** Shashwat Saxena, Mehul Goel, Sreyas Venkataraman, Sarvesh Patil, Max Simchowitz
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon tasks are important for modern AI and robotics, yet pose a challenge for reinforcement learning. Historically, a popular approach has been to decompose a task into subgoals, and learn a subgoal-conditioned policy to execute each subtask in sequence. We introduce an alternative called Value Disaggregatio...

### [When Retrieval Partially Conflicts with Skills: Understanding Procedural Hallucination in Language Models](https://arxiv.org/abs/2610.25827v1)

- **Authors:** Guanqun Jiang, Pengfei Cao, Kang Liu, Jun Zhao
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models increasingly use skills that provide reusable instructions and procedures for task execution. After a relevant skill has been selected, the model may need to apply its governing procedure together with retrieved task context. When the retrieved context is useful but contains cues that violate the ski...

### [When Retrieval Partially Conflicts with Skills: Understanding Procedural Hallucination in Language Models](https://arxiv.org/abs/2610.25827v1)

- **Authors:** Guanqun Jiang, Pengfei Cao, Kang Liu, Jun Zhao
- **Date:** 2026-10-19
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models increasingly use skills that provide reusable instructions and procedures for task execution. After a relevant skill has been selected, the model may need to apply its governing procedure together with retrieved task context. When the retrieved context is useful but contains cues that violate the skill, the model must retain compatible information while rejecting the conflicting cues. We study fail...

### [Where RL Breaks: Localizing and Repairing Failures via Targeted Continued Pretraining](https://arxiv.org/abs/2610.25836v1)

- **Authors:** Xinyi Wang, Danqi Chen
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) is widely used to improve reasoning in language models, yet growing evidence suggests that it mostly sharpens what the base model can already do. This raises a practical question: when RL fails, what is the base model missing? We look inside the RL policy's own r...

## Maybe Relevant

### [A survey: Towards privacy and security in mobile large language models](https://doi.org/10.26599/bdma.2026.9020023)

- **Authors:** Honghui Xu, Kaiyang Li, Shiva Shrestha, Danyang Zheng, Wei Chen, Zhiyuan Li, et al.
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Mobile Large Language Models (LLMs) are revolutionizing diverse fields such as healthcare, finance, and education with their ability to perform advanced Natural Language Processing (NLP) tasks on-the-go. However, the deployment of these models in mobile and edge environments introduces significant challenges related...

### [Determinism in Context: Extracting Verified Symbolic Structure and Executable Logic from Probabilistic Language Models in the Large Concepts Model](https://doi.org/10.5281/zenodo.25544933)

- **Authors:** Wayne Parham
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Contemporary enterprise and scientific AI architectures remain trapped between two complementary failure modes: unconstrained runtime stochasticity in Large Language Model (LLM) agents, where executing an N-step reasoning chain compounds per-step token errors multiplicatively, and the forty-year knowledge-acquisitio...

### [How Can Data Mining Empower Large Language Model Applications?](https://doi.org/10.1145/3862907)

- **Authors:** Jiawei Han
- **Date:** 2026-12-23
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The advancement of Large Language Models (LLMs) has fundamentally transformed our ways to conduct information retrieval, summarization, text generation, programming, scientific research and KDD (Knowledge Discovery and Data Mining). An interesting question arises: “How can KDD in turn empower LLM applications?” We a...

### [Paired expert evaluation of five LLM interfaces for Chinese-language diabetes education: a cross-sectional study](https://doi.org/10.3389/fpubh.2026.1929509)

- **Authors:** Jinhao Gu, Jianwei Liu, Yunrong Liu, Pingping Wang, Dehua Hu
- **Date:** 2026-12-23
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Background Large language models (LLMs) are increasingly used for diabetes care, but multidimensional evidence in Chinese contexts remains scarce. While early evaluations focused on factual accuracy, recent work has expanded toward patient-centered dimensions. Systematic comparisons of mainstream LLM interfaces in C...

### [Perceive, Plan, Act, Self-Correct: An Architectural Framework for Goal-Directed Agentic AI Systems](https://doi.org/10.31224/6738)

- **Authors:** Hameem Mahdi
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents that autonomously perceive their environment, formulate multi-step plans, execute actions via external tools, and self-correct based on feedback represent a paradigm shift from prompt-response AI to goal-directed AI. Yet the field lacks a unified architectural vocabulary: dozens of...

### [GaCLLM: Large Language Model with Graph Convolution for Recommendation](https://doi.org/10.1145/3857345)

- **Authors:** Yingpeng Du, Ziyan Wang, Zhu Sun, Haoyan Chua, Yew-Soon Ong, Jie Zhang
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** maybe (36/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Leveraging auxiliary textual data can help with user profiling and item characterization in recommender systems (RSs). However, incomplete user and item descriptions limit the potential of textual information. To this end, we propose a graph-aware convolutional large language model (LLM) method, eliciting LLMs to summarize from a high-order interaction graph to generate fine-grained descriptions for users and item...
