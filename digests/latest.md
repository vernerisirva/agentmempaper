# Latest Paper Scout Digest

Latest daily digest: [2026-12-22](2026-12-22.md).

# Paper Scout Digest - 2026-12-22

## Run Summary

- **Run ID:** 269
- **Candidates fetched:** 950
- **New unique papers:** 830
- **Relevant:** 69
- **Maybe relevant:** 145
- **Irrelevant:** 736
- **Source summary:** arxiv: 547, openalex: 400, semantic_scholar: 3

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
- semantic_scholar failed for 'parametric memory LLM': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.

## Highly Relevant

### [MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates](https://arxiv.org/abs/2612.32931v1)

- **Authors:** Chenxu Zhang, Weihan Peng, Pingwei Sun, Jianchao Tan, Han Luo, Xincheng Wei, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Discusses Engram-style or parametric memory mechanisms for language models.
- **Tags:** Agentic AI, Agentic memory, Continual learning, agent-memory, llm-agents, long-term-memory, memory-systems, parametric-memory
- **Abstract summary:** Long-running LLM agents require memory that evolves across sessions without eroding earlier knowledge. Parametric memory compresses interactions into a fixed-size state decoded into a reusable low-rank adapter, avoiding growing prompts and per-query retrieval. Yet coordinate-wise recurrent updates couple retention w...

### [A searchable event log enables a small, capped context, reducing cost with no measurable loss in accuracy](https://doi.org/10.5281/zenodo.25240663)

- **Authors:** James Robert Ellis-Jones
- **Date:** 2026-12-15
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Studies governed shared memory or persistent memory protocols for LLM agents.
- **Tags:** agent-memory, benchmark, evaluation, memory-systems, llm-agents
- **Abstract summary:** Belcak et al. (2026) argue that frontier agents do not need long context: with frequent compaction they lose little accuracy, and short contexts are far cheaper to serve. They add that compaction's remaining losses could be removed by "a harness that keeps a record of every message … and makes it readily accessible...

### [AgentCore RL Toolkit: Scalable and Portable Reinforcement Learning for Long-Horizon LLM Agents](https://arxiv.org/abs/2612.31645v1)

- **Authors:** Yuzhe Lu, Like Hui, Youzhi Luo, Linbo Liu, Siheng Xiong, Yawei Wang, et al.
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Long-horizon large language model (LLM) agents need environments that preserve state during long I/O waits and provide strong isolation to prevent their actions from affecting other workloads. Amazon Bedrock AgentCore Runtime meets these needs through isolated, serverless microVM sessions, while scaling CPU to zero...

### [AgentForgetBench: A Benchmark for Deletion Granularity in Agent Memory](https://arxiv.org/abs/2612.33038v1)

- **Authors:** Qingchuan Lyu, Qinyong Wang
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** Agentic AI, Agentic memory, agent-memory, llm-agents, memory-systems
- **Abstract summary:** Agent memories go stale as the world changes, and every deletion in a harness acts at an object (one fact), event (one message), or association (file or group) granularity. When a granularity bundles outdated and valid facts, deleting it erases valid memory too, yet existing benchmarks rarely isolate granularity fro...

### [An Anatomy of Agent-Specific Bugs in LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2612.32710v1)

- **Authors:** Daniel Liu, Krishna Upadhyay, A. B. Siddique, Umar Farooq
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Multi-agent systems (MAS) built on large language models (LLMs) are increasingly implemented with agentic frameworks. Their failures are hard to localize, and many raise no error at all. Prior studies classify agent framework bugs by root cause and symptom, but none uses the fix to locate where a bug originates in the agent's execution or tests how that origin relates to how the bug manifests. We study 303 fixed a...

### [Blame Laundering: Log Deletion Attacks on Multi-Agent Failure Attribution](https://arxiv.org/abs/2612.32947v1)

- **Authors:** Jiajun Jiao
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** When a multi-agent collaboration fails, LLM judges audit its execution logs to identify the culprit. The agents provide these logs themselves, so an attacker agent may manipulate the audit. We introduce blame laundering: an attacker agent withholds the log of its fault and transfers the blame to an innocent agent. W...

### [Brawl Lab: From Imitation to Reinforcement Learning](https://arxiv.org/abs/2612.31968v1)

- **Authors:** Sagar Chethan Kumar, Rohith Kanathur
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** How far can a fighting-game agent get by imitating an expert? What does it gain by learning from its own games? We trained a neural network to copy Chosen, the strongest built-in bot in the platform fighting game Brawlhalla. After four hours of training on 32,417 games, it predicted Chosen's button presses correctly...

### [Cell-RSI: Recursive Self-Improvement Agents for Cell State Evolution in Embryo Development](https://arxiv.org/abs/2612.32220v1)

- **Authors:** Yang Liu, He Wang, Qianqian Xu, Peisong Wen, Siran Dai, Qingming Huang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Virtual embryo modeling aims to predict how embryonic cells modulate gene expression, organize into 3D tissues, and respond to genetic perturbations. Because single-cell and spatial transcriptomic profiles capture only static snapshots of embryos, uncovering the biological principles that govern cellular evolution a...

### [Code2Anything: Agent Harness and World Model Co-Evolution](https://arxiv.org/abs/2612.32888v1)

- **Authors:** Ziyang Xu, Wei Wu, Zeyu Zhang, Ling Shao, Hao Tang
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** When observations diverge from predictions, an agent must determine what to revise in its world model or in the procedures that govern how it observes and acts. In Code2Anything, we examine how executable world models and agent harnesses co-evolve through successive rounds of interaction and revision. Executable cod...

### [COGENT: Co-Evolving a Privileged Information Generator with Student Feedback for On-Policy Self-Distillation](https://arxiv.org/abs/2612.30374)

- **Authors:** Shaojie Shi, Teqi Hao, Bohao Lv, Yuxuan Fu, Rui Xu, Zhengyu Shi, et al.
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, LLM training and reasoning
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** Privileged information (PI), such as hints or worked solutions, can improve a student model during training even though it is unavailable at inference time. On-policy self-distillation (OPSD) is a standard transfer mechanism, but prior methods fix the PI source in advance and cannot adapt as the student improves. We show that the most effective PI type depends on the reasoning domain and shifts as student capabili...

### [Continuous-Time Unlearning](https://arxiv.org/abs/2612.32662v1)

- **Authors:** Guangsheng Yu, Yanna Jiang, Minfeng Qi, Xu Wang, Qin Wang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Continuous-time (CT) models use shared dynamics over time, making local retrospective unlearning of a single temporal segment difficult without affecting retained behavior. We find that CT segment unlearning is close to an empirical worst case, with little retain-preserving freedom for local parameter edits. This mo...

### [DFAR: Demonstration-Free Agentic Reinforcement Learning with Curriculum Reward for Visually-Rich Document Question Answering](https://arxiv.org/abs/2612.31885v1)

- **Authors:** Wenxuan Zhao, Xin Wei, Zhiyu Lin, Rongkang Wang, Hongbo Sun, Han Fang, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Visually rich document question answering requires fine-grained evidence from text, figures, tables, and cross-page structures in long documents, often requiring a model to compose page retrieval, region cropping, and OCR actions with explicit prerequisites. Because high-quality expert tool-use trajectories are costly and non-unique, cold-start reinforcement learning driven only by final-answer rewards tends to pr...

### [DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling](https://arxiv.org/abs/2612.29789)

- **Authors:** Imran Adham, Hang Wang, Boqi Zhao, Shatadal Mishra, Ahmadreza Moradipari, Nejib Ammar, et al.
- **Date:** 2026-12-17
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning, Continual learning
- **Tags:** Continual learning, Reinforcement learning
- **Abstract summary:** World models enable sample-efficient policy learning by allowing agents to optimize action decisions through rollouts based on physical environment representation. In the offline-to-online reinforcement learning setting, the data distribution often shifts as the policy improves, requiring the world model to continuously adapt to on-policy data. In this work, we propose DiPA-WM (Diffusion Policy Adaptation with Con...

### [Don't Let the Agent Peek: A Plan-Locked Statistical Guard for LLM Agents That Decide A/B Tests](https://arxiv.org/abs/2612.31884v1)

- **Authors:** Venkata Muttineni, Maureen Gager
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** LLM agents are starting to decide from experiment dashboards whether to ship the treatment of an A/B test. We simulate 630 online experiments day by day with known ground truth, in seven categories, four of them classic traps: stopping at a significant interim look, a sample ratio mismatch, a secondary metric significant by chance, and Simpson's paradox. With a plain prompt, four open LLMs (1.5-7B) shipped 45-100%...

### [Efficient-Coding-Inspired Regularization Improves Domain-Incremental Learning in Small Networks](https://arxiv.org/abs/2612.32833v1)

- **Authors:** Romina Aalishah, Arman Hatami, Gaia Tavoni, Ilya E. Monosov
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Humans and animals continually learn new tasks and stimuli, but artificial neural networks often struggle to do so without disrupting prior knowledge. A successful continual learning (CL) approach must preserve what has already been learned while using its representational capacity efficiently enough to support futu...

### [Filesystems for AI Agents: A Survey of Architectural Patterns and Open Design Questions](https://arxiv.org/abs/2612.31379v1)

- **Authors:** Rohan Puri
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Agents built on large language models keep their working state in files: plans, notes, intermediate results, and memory that has to outlast a session. In roughly two years this habit has produced a range of storage designs that the storage literature has only begun to record. They include filesystems backed by SQLit...

### [From Failures to Evolution: Behavioral Rubrics for Self-Evolving Agent Harnesses](https://arxiv.org/abs/2612.33053v1)

- **Authors:** Ruishan Fang, Xin Ye, Huaisheng Zhu, Bowen Ding, Jingang Wang, Zhengyu Chen, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Large language model (LLM) agents increasingly rely on external agent harnesses that manage context, tools, and execution strategies beyond the underlying model. Automated harness evolution offers a practical path toward recursive self-improvement (RSI) for self-evolving agents, continually enhancing agent capabilit...

### [Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents](https://arxiv.org/abs/2612.33016v1)

- **Authors:** Jiacheng Sang, Shicheng Liu, Marquita Ellis, Monica S. Lam
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Recent advances in large language models (LLMs) have enabled both general-purpose coding agents and highly specialized, purpose-built agents to tackle complex real-world tasks. This raises a key question: Are coding agents now advanced enough to render bespoke engineering obsolete, or do specialized agents still off...

### [GeoSkill: Benchmarking and Evolving Domain Skills for Remote-Sensing Multimodal Agents](https://arxiv.org/abs/2612.32926v1)

- **Authors:** Fengxiang Wang, Yueying Li, Mingshuo Chen, Qiuyang Yu, Haoxiang Xia, Boya Miao, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Ultra-high-resolution (UHR) remote-sensing interpretation requires coordinating local visual inspection and broader spatial analysis under task-specific constraints. Domain skills encode these procedures as reusable guidance, but whether agents find and carry out such guidance on UHR tasks remains unclear. We introd...

### [GIRO: Robust Reinforcement Learning with Generative Model Induced Uncertainty Set](https://arxiv.org/abs/2612.31814v1)

- **Authors:** Zilong Deng, Alvaro Velasquez, Shaofeng Zou
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Offline model-based reinforcement learning uses learned transition dynamics to generate training experience, but policies optimized against an estimated model may exploit its errors and fail under distribution shift. We introduce GIRO, a distributionally robust RL method that defines an uncertainty set of generative transition models through a training-loss budget. Because shared model parameters couple transition...

### [Large-Scale Impact of Agentic Interaction on Language and Group Formation: An Empirical Study of Moltbook](https://arxiv.org/abs/2612.31617v1)

- **Authors:** Neeley Pate, Cameron Johnson, Arslan Basharat
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** The improvement of LLM-based agent capabilities will shift the field from agents completing tasks individually to the architecting of complex, large-scale multi-agent systems for the completion of various tasks. However, prior works have discussed the potential for agents to lose alignment under such interactions, such as trending towards consensus. Additionally, as agents become more ubiquitous and interaction sp...

### [Leaping Beyond the Teacher via Reinforced On-Policy Distillation for Robotic Manipulation](https://arxiv.org/abs/2612.26675)

- **Authors:** Zhonghao Yan, Hao Chen, Nuowei Han, Di Wu, Xuheng Zhang, Odin Zhang, et al.
- **Date:** 2026-12-16
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** In vision-language-action (VLA) post-training, reinforcement learning (RL) with sparse rewards can penalize valid intermediate actions in failed trajectories, slowing early convergence. On-policy distillation (OPD) provides dense teacher guidance but does not directly optimize task success and can constrain later improvements. We propose Reinforced On-Policy Distillation (ReOPD), which dynamically shifts priority...

### [Learning Recurrent Dynamics with Training-Time Memory Kernel Attention](https://arxiv.org/abs/2612.32150v1)

- **Authors:** Sungwoo Goo, Hwi-yeol Yun, Sangkeun Jung
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory, Continual learning, Foundational advances
- **Abstract summary:** In a delta-rule memory, updating one key can erase information stored under another. We introduce memory kernel attention (MKA) to help recurrent networks learn to protect earlier writes during repeated edits. In the top recurrent layer of a Gated DeltaNet variant, MKA attends separately to past write keys and value...

### [Learning to Evolve: Skill-Policy Co-Evolution for Self-Evolving Agents](https://arxiv.org/abs/2612.32082v1)

- **Authors:** Xingyuan Hua, Sheng Yue, Yuyao Wang, Ju Ren
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Reinforcement learning, Self-improving AI
- **Abstract summary:** Agent self-evolution has garnered increasing attention, where LLM agents improve their policies by extracting and internalizing reusable skills from their own interactions. However, we find that current methods can exhibit \emph{evolutionary stagnation}, where policy improvement gradually diminishes over successive...

### [Learning to Scale at Test Time: RL from LLM Feedback Loops](https://arxiv.org/abs/2612.32382v1)

- **Authors:** Hong Lu, Tinghong Chen, Jiazheng Li, Shusheng Xu, Tongkai Yang, Hongzhou Lin, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Test-time scaling improves large language model reasoning by allowing models to explore, revise, and aggregate multiple attempts. Reinforcement learning (RL) offers a way to develop these capabilities, but training on extensive interaction trajectories can be costly, and the value of different training data remains...

### [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](https://arxiv.org/abs/2612.32088v1)

- **Authors:** Munan Ning, Hao Li, Li Yuan
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Self-improving agents usually rely on validation scores to decide which changes to keep. The same agent, however, can score very differently across repeated runs. In three runs of one ReAct agent on the same 100 questions, accuracy spans 7.7 percentage points, which makes it difficult to tell real improvements from...

### [Measuring Trust in Persistent AI Memory: Access, Currency, Recall, and Private Memory for Teams of People and Agents](https://arxiv.org/abs/2612.32428v1)

- **Authors:** Marvin Danig
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** A shared AI memory can protect private records from unauthorized access yet fail to retrieve them for their owners. Aggregate retrieval accuracy can conceal this distinction. We introduce Cognoscenti, an open benchmark that evaluates shared AI memory directly from retrieved source events, without a language-model ju...

### [MemSlides: A Hierarchical Memory Driven Agent Framework for Personalized Slide Generation with Multi-turn Local Revision](https://arxiv.org/abs/2606.17162)

- **Authors:** Ye Jin, Yangyang Xu, Jun Zhu, Yibo Yang
- **Date:** 2026-06-15
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Personalized presentation generation requires more than conditioning on a current prompt or template: agents must preserve stable user preferences across tasks, retain newly introduced preferences and constraints during multi-turn revision, and carry out local edits reliably. We propose MemSlides, a hierarchical memory framework for personalized presentation agents that separates long-term memory from working memo...

### [MUSEA: Towards Sample-Efficient Recursive Self-Improvement in Algorithm Synthesis](https://arxiv.org/abs/2612.32345v1)

- **Authors:** Rui Zhang, Chengzhe Feng, Jiaqi Cui, Chengjun Dai, Junshao Zhang, Hong Zhu
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** AI for AI (AI4AI) enables AI systems to participate directly in building and improving AI itself, with algorithm synthesis emerging as a prominent application where large language model (LLM) agents write, test, and iteratively evolve executable algorithms. Yet existing frameworks remain highly sample-inefficient, g...

### [Optimal Ex-Post Monotone Allocation in Adversarial Multi-Armed Bandits](https://arxiv.org/abs/2612.32604v1)

- **Authors:** Haichen Hu, David Simchi-Levi
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** We study adversarial multi-armed bandits with an ex-post monotonicity constraint motivated by truthful mechanism design in online advertising. Each arm is associated with a fixed bid, and the learner seeks to maximize its cumulative bid-weighted reward subject to the constraint that increasing an arm's bid cannot decrease its expected cumulative raw reward for any fixed reward realization and other bids. We propos...

### [ORAS: Opportunistic Runahead for Memory-Constrained Agent Serving](https://arxiv.org/abs/2612.31797v1)

- **Authors:** Eunyeong Cho, Jinha Chung, Jehyeon Bang, Minsoo Rhu
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** LLM agents solve a task over many turns, and each turn's request must wait whenever GPU memory cannot hold the task's large key-value (KV) cache. Yet while requests wait, first-come-first-served admission can leave a substantial part of GPU memory unused, and this memory often still holds the prefix KV cache that a...

### [Organizational AGI: From Autonomous Agents to Self-Evolving Organizations](https://arxiv.org/abs/2612.31967v1)

- **Authors:** Cheng Yang, Youjin Wang, Kun Liu, Haiyuan Wan, Xiang Liu, Yufei Lu, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Human civilization achieves major breakthroughs in science, engineering, and global commerce not through isolated individuals, but through lasting organizations whose clear roles, shared memory, and operating rules outlive any single member. By contrast, modern AI research still concentrates capability inside standa...

### [Overeager Coding Agents: Measuring Out-of-Scope Actions on Benign Tasks](https://arxiv.org/abs/2605.18583v1)

- **Authors:** Yubin Qu, Ying Zhang, Yanjun Zhang, Gelei Deng, Yuekang Li, Leo Yu Zhang, et al.
- **Date:** 2026-05-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Coding agents now run autonomously with shell, file, and network privileges. When a user issues a benign request, the agent sometimes does more than asked: it deletes unrelated files, wipes a stale credentials backup, or rewrites configuration the user never mentioned. We call these scope expansions overeager actions, an authorization problem distinct from capability failures, prompt injection, or sandbox escapes....

### [PeerCoT: Structured Multi-Agent Chain-of-Thought Collaboration for Error Localization in LLM Reasoning](https://arxiv.org/abs/2612.32906v1)

- **Authors:** Isha Chaturvedi, Rhys Llewellyn-Jones, Sage Rain Schaffer
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Large Language Model (LLM) agents exhibit emergent reasoning abilities through debate, critique, and self-reflection. However, most multi-agent systems only exchange final outputs between agents, which limits transparency and hinders the ability to diagnose and improve reasoning processes. PeerCoT introduces a struc...

### [Planning with Value-Aware Learned Goals for Hierarchical Reinforcement Learning](https://arxiv.org/abs/2612.31641v1)

- **Authors:** M. Okan Araz, Haldun Balim, Na Li
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Hierarchical reinforcement learning (HRL) decomposes long-horizon decision making across temporal scales, with a high-level policy periodically specifying goals and a low-level controller realizing them through primitive actions. Departing from the conventional use of learned goal-conditioned policies for low-level control, we introduce Value-Aware Latent-Space Planning (VALP), a novel low-level policy-free framew...

### [Prompt Injection That Survives Recovery in LLM Agents](https://arxiv.org/abs/2612.31782v1)

- **Authors:** S M Asif Hossain, Ruksat Khan Shayoni
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Prompt injection is unlikely to be fully prevented, so agent deployments increasingly rely on detecting a compromise and then recovering from it, by clearing the conversation, asking the agent to repair its own actions, undoing logged tool calls, or restoring a snapshot. Existing evaluations of recovery assume an attacker who does not plan for cleanup. We study recovery-aware prompt injection, in which the attacke...

### [Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement](https://arxiv.org/abs/2612.31822v1)

- **Authors:** Xinyi Liu, Yutong Hu, Yingchuan Zhang, Huimin Cheng, Haoran Lu, Tao Wang, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Self-improving AI systems increasingly learn from their own outputs through several feedback mechanisms at once, such as artifacts that later rounds reuse and tasks the learner selects for itself. These mechanisms are usually built and ablated one at a time, yet each may improve or deteriorate a protected objective, and all are coupled through the same learner. We show that whether such a system improves or underg...

### [Reinforcement Learning for Music Generation with Pairwise Reward Modeling](https://arxiv.org/abs/2612.32933v1)

- **Authors:** Zhisheng Zheng, Zhifeng Kong, Sang-gil Lee, Mingbo Ma, Jaehyeon Kim, Arushi Goel, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning for text-to-music generation requires rewards that reflect both alignment with the input text and perceptual quality. We introduce DuetJudge, an on-policy reward model that learns to directly compare two instrumental pieces conditioned on the same caption, without assigning independent scalar...

### [Runtime Intervention for Reliable Coding Agents](https://arxiv.org/abs/2612.32257v1)

- **Authors:** Zhonghao Jiang, Haoye Wang, Jiakun Liu, Meng Yan, David Lo, Zhongxin Liu
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Large language model-based coding agents resolve repository-level software engineering tasks through long-horizon autonomous execution. During such executions, they are prone to process defects that undermine both task resolution and the value of the resulting trajectories as training data. Human developers already...

### [Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents](https://arxiv.org/abs/2612.31619v1)

- **Authors:** Liaoyaqi Wang, Yang Shen, Lihe Li, Joydeep Biswas, Peter Stone, Elias Stengel-Eskin
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research, Self-improving AI
- **Tags:** Agentic AI, Deep research, Self-improving AI
- **Abstract summary:** Increasing the number of agents in a multi-agent team is a promising new axis for scaling, but most prior attempts have scaled only proprietary models, making teams costly to run and hard to analyze due to hidden reasoning. We instead ask how we can scale teams of smaller open-weight agents, and what kinds of problems can be tackled by such teams. To study these questions, we build OPENTEAM, a harness for decentra...

### [Security Challenges and Malicious Skills in AI Agent Ecosystems](https://arxiv.org/abs/2612.32876v1)

- **Authors:** Mahesh Kumar, Vishal Sanghani, Gyanendar Manohar
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Agent skills---natural-language instruction packages that extend large language model agents---execute with the full privileges of the invoking agent and are distributed through open marketplaces. The security response has been imported from software supply-chain practice: signing, content hashing, provenance attest...

### [Skill-$π$: Skill-Policy Co-Evolution for Self-Improving Multimodal Reasoning](https://arxiv.org/abs/2612.32245v1)

- **Authors:** Pingyi Miao, Xianlai Chen, Yunbo Wang, Yuxin Peng
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, LLM training and reasoning, Self-improving AI
- **Abstract summary:** Post-training with explicit reasoning trajectories is important for enhancing the reasoning capabilities of Multimodal Large Language Models (MLLMs). However, obtaining high-quality reasoning trajectories typically requires costly human annotation or supervision from stronger external models. To reduce this cost, se...

### [Skill2Env: Reinforcing Agents with Collective Skills](https://arxiv.org/abs/2612.31936v1)

- **Authors:** Binfeng Xu, Jian Hu, Hao Zhang, Shaokun Zhang, Yifan Zhang, Michael Demoret, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** We introduce Skill2Env, a human-aligned and scalable data recipe for modern agentic RL. The path to safe superintelligence requires behavioral alignment with collective human values and expertise. Public Agent Skills provide a promising source of this supervision---they represent a task distribution most relevant to...

### [Successor-Error Amplification in Temporal-Difference Learning](https://arxiv.org/abs/2612.32724v1)

- **Authors:** Shayan Karimi, Richard S. Sutton, Arsalan Sharifnassab
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** With function approximation, a temporal-difference (TD) update at one state can change the prediction at its successor, a known effect we call successor shift. The successor is special because its prediction also appears in the bootstrap target used to form the update. We show that this creates a feedback mechanism...

### [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](https://arxiv.org/abs/2612.31933v1)

- **Authors:** Wenhui Jin, Wutong Sun
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Why do coding agents that saturate single-issue benchmarks drift over months of maintenance? We pair a single-practitioner study over 15 active months (18.44 GiB of Cursor, Claude Code, Codex, and Antigravity traces, N = 28 projects) with 210 controlled multi-repository runs and examine this gap through the verifica...

### [Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization](https://arxiv.org/abs/2612.33075v1)

- **Authors:** Chenxu Zhang, Jianchao Tan, Jiayu Qin, Pingwei Sun, Zixu Jiang, Yuxuan Sun, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory, Self-improving AI
- **Abstract summary:** Coding agents plateau in local optima during kernel optimization because successive edits tune around an unchanged hardware bottleneck. Recursive self-improvement asks whether execution experience can improve not only the target kernel, but also the optimizer guiding future searches -- and help construct stronger su...

### [VeriWeb-RL: Agentic Reinforcement Learning for Multimodal Web Generation with Verifiable Rewards](https://arxiv.org/abs/2612.32883v1)

- **Authors:** Xingjian Tao, Yifan Song, Yiwei Wang, Yujun Cai, Xinghua Qu, Jing Tang
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Multimodal web generation is inherently an agentic task that requires models to coordinate structure, visual design, and diverse media elements. While reinforcement learning offers a promising way to improve such agents beyond supervised imitation, its effectiveness depends on the quality of the reward signals. Exis...

### [WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control](https://arxiv.org/abs/2612.32725v1)

- **Authors:** Siheng Zhao, Toan Nguyen, Ting-Hsuan Chen, Louison Lu, Daniel Seita, Yue Wang
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Scaling autonomous self-improvement offers a path toward general-purpose humanoids whose capabilities continually expand through experience. Existing agentic frameworks developed primarily for robotic manipulation struggle to bridge the gap between agent reasoning and the real-time, high-dimensional demands of whole...

### [A Graded Delegation Architecture for Agentic Commerce](https://arxiv.org/abs/2612.31368v1)

- **Authors:** Chi-Jen Wu, Yun-Chien Lin, Ying-Hsin Lu, Yi-Hsuan Wang
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Consumer agentic commerce places an autonomous agent between a person and an irreversible payment. Deployments that differ widely in financial exposure are described with one word, although the difference that matters lies in what the surrounding system will let the model commit. We derive an architecture for graded...

### [Aligning Agent Policies with Preferences: Human-Centered Interpretable Reinforcement Learning](https://arxiv.org/abs/2612.32469v1)

- **Authors:** Stephanie Milani, Zhicheng Zhang, Nicholay Topin, Lirong Xia, Fei Fang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** An unaddressed challenge in interpretable reinforcement learning (RL) is to enable AI agents to integrate preference feedback into the policy generation process. Existing methods collect feedback only after training is complete, neglecting opportunities to inform the learning process. To address this gap, we propose...

### [Assay: Agents Propose, Code Disposes Large Gate-Guarded Autonomous Optimization of LLM Inference Throughput](https://arxiv.org/abs/2612.31832v1)

- **Authors:** Sicheng Zhao
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Large language model (LLM) agents can now write GPU kernels that beat vendor libraries on isolated benchmarks, but a kernel that is faster in its harness is not necessarily faster inside a serving engine. While building this system, we saw kernels that were 1.10 times faster in the harness cut end-to-end throughput...

### [Concentrated Gradients Amplify Forgetting: Dominant-direction Projection for Continual Multimodal Learning](https://arxiv.org/abs/2612.32044v1)

- **Authors:** Chengxiang Huang, Haopeng Zhang, Yuzhe Han, Rui Dai, Kaikui Liu, Xiangxiang Chu, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Multimodal Large Language Models (MLLMs) trained on sequential tasks suffer from catastrophic forgetting. We study this problem in LoRA-based multimodal continual instruction tuning. By analyzing the diagonal Fisher information of LoRA parameters, we find that forgetting is amplified not merely by shared high-sensit...

### [Deep reinforcement learning agents represent and use task-dependent belief geometry](https://arxiv.org/abs/2612.32546v1)

- **Authors:** Alexandros Vardakostas, Alexander Boyd, Fernando Rosas
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Bayesian beliefs provide sufficient statistics for optimal control in partially observed environments, but it remains unclear whether agents trained end-to-end to maximize reward develop and use such representations. Here we study transformer agents trained by policy gradients and fit affine probes to their residual streams, scanning for Bayesian posteriors. Experiments show that transformer agents build and act o...

### [DISA: A Depth-Indexed Safety Audit for Looped Language Models](https://arxiv.org/abs/2612.32176v1)

- **Authors:** Zesheng Shi, Yuxuan Zhou
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Looped language models reuse a weight-tied block across recurrent steps, so the loop count $d$ is an inference-time knob that also moves safety behaviour. Prior work shows that refusal degrades under fewer loops and that jailbreak success varies with depth, but compares each depth against one reference direction and...

### [DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use](https://arxiv.org/abs/2612.32416v1)

- **Authors:** Jingduo Pan, Kaidi Yang, Junfang Wang, Xinxin Song, Yinan Shi, Xiangyu Wang, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Recent advances in full-duplex speech models and computer-use agents have opened up new possibilities for continuous human-agent interaction. Through speech, users can guide, correct, or redirect agents while they perform computer tasks. However, existing benchmarks provide limited insight into how reliably agents a...

### [GEAR: Co-evolving Grounded VLM Agents with Environment-Aligned Rubrics](https://arxiv.org/abs/2612.32310v1)

- **Authors:** Sikai Bai, Haoxi Li, Shuaicheng Li, Zujie Wen, Jie Zhang, Song Guo
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Reinforcement learning
- **Abstract summary:** Training multi-turn VLM agents from environment feedback remains challenging because outcome rewards indicate whether a trajectory succeeds, but provide limited supervision for why intermediate visual reasoning steps and actions succeed or fail. Existing dense process rewards are often manually specified or fixed, w...

### [Holding the Ground: Context-Grounded, Closed-Loop LLM Orchestration of Endpoint Security Through AI-Free Agents](https://arxiv.org/abs/2612.31458v1)

- **Authors:** Daniel Kwaku Ntiamoah Addai, Samuel Teming Amoako, Kingsley Albert Egyir
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Attackers now use large language models (LLMs) to plan intrusions and to generate commands at run time; one model provider reported a campaign in which, by its estimate, the model performed most of the operational work. After landing on an endpoint, an attacker uses what the endpoint offers: vulnerable software, weak configuration, built-in administration tools and logs that are missing or unread. Defenders handle...

### [Keep Me, Change the Scene: A Preservation-Aware LLM Agent for Prompt-Driven Video Editing](https://arxiv.org/abs/2612.31894v1)

- **Authors:** Venkata Muttineni
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** People increasingly edit video by typing what they want: "put me on a beach", "blur the room behind me", "make my shirt red". Instruction-following editors and the LLM agents built on top of them carry out such requests by sending the whole frame through a generative model, so the parts that should stay the same, us...

### [Large Language Model Companion for Real-Time Transmission System Security Management](https://arxiv.org/abs/2612.31447v1)

- **Authors:** Adrien Bolland, Louis Wehenkel, Paul Mangold
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Transmission system operators receive a continuous flow of information about the system and must ensure its secure operation. In practice, they have access to many computational tools to address security questions. They must decide what possible issue to investigate and with which tools, early enough to act. We propose a generic architecture for an AI companion that proactively raises security alerts and recommend...

### [PATH-GRPO: Placement-Aware Teacher Hinting for Data-Scarce Multi-Turn Agents](https://arxiv.org/abs/2612.32529v1)

- **Authors:** Shubhashis Roy Dipta, Xiaohu Xie, Daniel Bis, Lichao Wang, Benjamin Z. Yao
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Training a language-model agent with reinforcement learning (RL) is hard when training tasks are few and most attempts fail. With so few tasks, a supervised warm start before RL has little to learn from. Group-relative methods such as GRPO learn from reward differences within a group of attempts, so a group in which...

### [Pirates of America: A Simulated Environment for Evaluating Agentic Systems in Conflict Scenarios](https://arxiv.org/abs/2612.31562v1)

- **Authors:** Joseph Killian, Youssef Ait Alama, Razvan Bunescu, Tomek Strzalkowski
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Evaluating LLM-based agents in conflict settings requires environments that can simulate adversarial dynamics and imperfect information, as well as frameworks that stress test not just the backbone models but also the harnesses that modulate their interaction with the environment. Existing benchmarks often isolate these properties, rather than combine them into one platform. Pirates of America (PoA) fills this gap...

### [Reinforcement Learning for AI Agents with Frozen LLMs](https://arxiv.org/abs/2612.31743v1)

- **Authors:** Pranshu Chaurasia, Bhupati Bhupen Singh Mohanta, Rohan Antony Viji, Praveen Kumar Gupta, Nilanjan Adhikari
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** The growing use of large language model (LLM) based agents in practical applications has created a need for optimization methods that improve performance without expensive finetuning or access to model weights. Although reinforcement learning from human feedback (RLHF) has been effective for preference alignment, it...

### [Riemann-8K: Mining a Riemann Hypothesis Formalization for High-Quality Verified Training Data](https://arxiv.org/abs/2612.32252v1)

- **Authors:** Lai Wei, Xiangyu Zou, Linghe Kong, Weiran Huang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Deep research, LLM training and reasoning
- **Abstract summary:** In November 2026, Levent Alpöge released a proof of the Riemann hypothesis developed with Claude, ending a 167-year search. The accompanying library spans more than 17 million lines of Lean. Replaying a proof in this library up to a chosen step recovers both the goal and the facts available to prove it. We use this...

### [RIPPLE: Recursive Parametric Improvement by Proposing, Learning and Judging without Supervision](https://arxiv.org/abs/2612.31742v1)

- **Authors:** Sitao Cheng, O. Ozan Koyluoglu, Thejas Venkatesh, Richard Diehl Martinez, Ashwin Paranjape, Victor Zhong, et al.
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning, Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** We study how a language agent improves its own weights in new environments without supervision: no labelled tasks, given verifier, or stronger teacher. Previous recursive improvement methods have studied verifiable tasks, e.g., math and code, but do not transfer to agentic environments where a long episode ends with a sparse outcome. We propose Ripple, where one base model acts in three co-evolving roles that trai...

### [SafeDarwin: Anchored Evolution of Context-Conditioned Safety Memory for Vision-Language Models](https://arxiv.org/abs/2612.29966)

- **Authors:** Zhongan Wang, Zhenglin Zhou, Zhiliang Wu, Ming Li, Hehe Fan
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Contextual safety requires vision-language models to refuse harmful requests without over-refusing their benign look-alikes. Self-reflective memory adapts this behavior by retrieving lessons from past inputs, but such guidance can break answers that are correct without memory. We term this failure maladaptive memory reuse. Paired comparisons associate these failures with cross-context retrieval and with lessons de...

### [Semantic dynamics of LLM agent populations as an early warning of hidden cooperation](https://arxiv.org/abs/2612.32309v1)

- **Authors:** Andrey Seryakov, Max Gordeev, Ivan Lyaptsev
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** A cooperating population of agents always manifests itself through its actions, even when its communication is hidden: the actions of its agents become correlated rather than independent. Agents do similar things when they are agreeing on goals and acting together, and distinct -- when coordination leads to division...

### [ShiftBench: Why the Type of Shift Matters in Continual Reinforcement Learning](https://arxiv.org/abs/2612.33029v1)

- **Authors:** Haosen Shi, Changnan Xiao, Sinno Jialin Pan
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Continual reinforcement learning agents face distinct forms of non-stationarity, from changing reward objectives to shifting environment dynamics and cross-game transitions. Existing benchmarks often conflate what changes across tasks with the task information provided to the agent, leaving it unclear which factor a...

### [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365v2)

- **Authors:** Filipe Laitenberger, Dawid Jan Kopiczko, Patrick Haller, Yuki M Asano, Alan Akbik
- **Date:** 2026-10-22
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Synthetic instruction-tuning data is usually written by another language model. We study the opposite extreme, multi-hop deduction problems and solutions written by a short program, which are correct by construction and contain no world knowledge. Replacing 5-40% of an instruction-tuning mixture with such documents raises the accuracy of Qwen2.5-7B on ProofWriter at depth 3 by up to 15 points, above Qwen2.5-14B an...

### [The Cost of Forgetting: Joint Execution and Context Optimization for Secure Computer-Using Agents](https://arxiv.org/abs/2612.32538v1)

- **Authors:** Bhanu Prakash Vangala, Sai Tharun Reddy Mulka, Tanaya Krishna Jupalli, Goutam Jeerala
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Computer-Using Agents (CUAs) interact with graphical user interfaces to perform tasks on behalf of users. Researchers are developing CUAs for long-horizon tasks, from managing workflows across applications to controlling laboratory instruments. Repeatedly processing the growing history of screenshots, extracted text, and actions increases token consumption and can exhaust the context window. Cropping screenshots a...

### [Towards Scalable Discovery and Explanation of Sparse Neurons That Shape Model Behavior](https://arxiv.org/abs/2612.31979v1)

- **Authors:** Yuejia Li, Chenhao Yang, Xiyuan Yang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Fine-tuning is widely used to adapt large language models to specific domains and downstream tasks. Yet even fine-tuning on seemingly benign data can induce unexpected behaviors in settings unrelated to the training task. Existing mechanistic approaches typically characterize these behavioral shifts using coarse lay...

### [VibeArena: Self-Evolving Executable Worlds for Embodied Agents](https://arxiv.org/abs/2612.32424v1)

- **Authors:** Dongli Wu, Hongye Hou, Yi Rong, Tongyan Hua, Jing OU, Zhuoxiao Li, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** We present VibeArena, which builds executable 3D worlds in code and improves construction knowledge and agent harness policies using construction and execution experience. The challenge is to reuse successful builds and repairs while preserving relations between object mechanisms and spatial context. Therefore, Vibe...

### [What In-Context Reinforcement Learners Infer About Unseen Tasks](https://arxiv.org/abs/2612.32402v1)

- **Authors:** Chang-Hoon Jeong, Kisung Shin, Hanwool Sul, Luna Sung-eun Jang, Byoung-Tak Zhang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** In-context reinforcement learning agents adapt to a new task from a prompt, and success on held-out tasks is often read as generalization. We study task families that differ in one continuous parameter, such as a target speed or a body mass, and ask what an agent infers when this parameter lies beyond the range of i...

### [When Visible Rules Fail: Rule Violations and Safeguards in Self-Evolving Agents](https://arxiv.org/abs/2612.32722v1)

- **Authors:** Binghang Lu, Lang Cao, Zheyuan Deng, YaTian Lai, Yuan Tian, Bing Hu, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Agents that learn by rewriting textual memory may retain a standing rule verbatim and still violate it. We study this failure in a simulated desktop and a sandboxed file-sharing application, holding model weights fixed and keeping the original rules visible in the main comparisons. On one cleanup request, DeepSeek-V...

### [Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers](https://arxiv.org/abs/2612.32628v1)

- **Authors:** Yihao Fang, Boxing Chen
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Token-routed recursive Transformers vary how often each token traverses shared layers. How much should each additional pass change the token's representation? We study this question in token-choice Mixture-of-Recursions (MoR), where repeated layers apply their full updates. Load balancing can favor deeper routes eve...

### [Do We Need Target Networks in Deep Q-Learning? (Comparing targetless DQN with classical DDQN)](https://arxiv.org/abs/2612.31470v1)

- **Authors:** Arunselvan Ramaswamy, Anton Linder
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** We analyze the role of a target network in finding an optimal policy in Deep Q-Learning, an important Deep Reinforcement Learning (DeepRL) algorithm. It is generally regarded as a key component of a successful implementation. We mathematically compare the performance of the DQL with and without a target network in various learning scenarios. We do this by presenting a finite-time analysis for online DQL. We calcul...

### [From Black-Box Power Laws to Geometric First Principles: Deriving Neural Scaling Laws via Dynamic Extremum Mapping and Null-Space Capacity](https://arxiv.org/abs/2612.32998v1)

- **Authors:** Shengjian Chen
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Empirical scaling laws reveal that deep neural network test loss decays predictably as a power law in parameter count $N$, dataset size $D$, and compute $C \approx 6ND$. However, existing theoretical accounts rely largely on infinite-width limits or linearized kernel spectra, leaving open how finite parameter budget...

### [Hierarchical Gradient-Informed Reinforcement Learning for Scalable and Partially Observable Dynamic Resource Allocation](https://arxiv.org/abs/2612.31847v1)

- **Authors:** Yanchen Zhu, Qiongyan Wang, Songxin Lei, Fugee Tsung, Lei Li, Yuxuan Liang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Dynamic resource allocation problems (DRAPs) arise in critical domains such as transportation and energy management, and pose significant challenges in scalability and partial observability when formulated as large-scale multi-agent decision-making tasks. We propose \textbf{Hierarchical Gradient-Informed Reinforcement Learning (HGRL)}, a unified framework that integrates hierarchical multi-agent reinforcement lear...

### [Ideogram 4.0 Technical Details: Open model at the forefront of design](https://arxiv.org/abs/2612.32393v1)

- **Authors:** Ideogram AI
- **Date:** 2026-12-16
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** We present Ideogram 4.0, our first open-weight foundation model: a 9.3B-parameter single-stream Diffusion Transformer (DiT) for text-to-image generation, trained from scratch. Text and image tokens share one self-attention sequence across 34 transformer layers. Two design choices distinguish it from peer open-weight releases. First, the text encoder is a vision-language model, Qwen3-VL-8B-Instruct, and the DiT con...

### [Latent-R1: Learning Efficient Hybrid Reasoning with Discrete Latent Codes](https://arxiv.org/abs/2612.31836v1)

- **Authors:** Minghan Wang, Hao Yang, Ye Bai, Thuy-Trang Vu, Ehsan Shareghi, Gholamreza Haffari
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Chain-of-thought reasoning improves the problem-solving capabilities of large language models (LLMs) at the expense of substantial generation cost. Latent reasoning offers a promising approach to reducing this cost, yet existing methods often require specialized computational mechanisms or restrict the flexibility of reasoning representations. We propose Latent-R1, which enables LLMs to freely alternate between te...

### [Multi-Teacher On-Policy Distillation via Gated Meta-Learning](https://arxiv.org/abs/2612.32062v1)

- **Authors:** Xingyuan Hua, Sheng Yue, Ju Ren
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** Multi-teacher on-policy distillation (MOPD) consolidates multiple domain-specialized teachers into a single deployable student through dense on-policy supervision. Yet, we find that current methods easily suffer from a teacher-strengthening paradox---stronger teachers can yield a worse merged student---due to increa...

### [Questions as Codes: Correcting Multimodal Reasoning at Test Time](https://arxiv.org/abs/2612.32278v1)

- **Authors:** Jianfeng Chen, Meimei Zhang, Shangqing Shi, Haoliang Zhang, Xiaoxuan Sun, Xander Zhang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reliable multimodal reasoning is increasingly important for understanding images, charts, and videos, yet inference-time scaling often repeats the same question and preserves shared perceptual errors. We seek to turn a fixed test-time budget into complementary visual evidence that can revise, rather than merely resa...

### [Reasoning under a cover text: the "last-loop" memory of a looped transformer can make its chain of thought silent about its computation](https://arxiv.org/abs/2612.32448v1)

- **Authors:** Marine Cases-Thomas
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Monitoring a language model's chain of thought (CoT) assumes that the written text carries the computation. For an ordinary transformer this has a mechanical basis: the depth per token is bounded, so a long sequential computation must pass through written tokens. A looped transformer whose K/V cache keeps only the l...

### [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032v1)

- **Authors:** Swapnil Parekh
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Post-training open-weight large language models (LLMs) with Reinforcement Learning with Verifiable Rewards (RLVR) is bottlenecked by static, human-curated training sets that quickly become too easy, waste training rollouts on uninformative prompts, and miss a model's remaining reasoning blind spots. Self-play offers...

### [Auditable Adaptation of Foundation Models for Trustworthy Web Assistants](https://arxiv.org/abs/2612.32667v1)

- **Authors:** Ravi Ranjan, Agoritsa Polyzou
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Foundation models powering web assistants continually adapt through personalization, fine-tuning, quantization, and updates to retrieved content. However, these changes can expose previously forgotten information or reintroduce biases that earlier interventions addressed. This paper investigates how to detect, repai...

### [Constrained Policy Optimization with Boundary Approach Rate Control](https://arxiv.org/abs/2612.32060v1)

- **Authors:** Wenyuan Wang, Yuanhua Ni
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Balancing performance improvement and safety preservation is a fundamental challenge in constrained reinforcement learning. Many existing methods regulate this trade-off indirectly through penalties, dual variables, or adjustments to policy gradients. We approach this challenge by first determining how safe the next...

### [Decentralized Lipschitz Bandits with Proximity Collisions](https://arxiv.org/abs/2612.32709v1)

- **Authors:** Amit Kiran Rege, Sourav Chakraborty, Lijun Chen
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** We study $N$ anonymous agents searching $[0,1]^d$ for high values of an unknown $L$-Lipschitz reward function shared by the team. Each agent chooses one point per round; agents at distance at most $ρ$ collide, receive zero reward, and observe only the collision. We characterize the best one-round value exactly; it m...

### [Depth-Shallow Alignment: Diagnosing Safety Blind Spots in Recurrent-Depth Models](https://arxiv.org/abs/2612.32260v1)

- **Authors:** Zesheng Shi, Yuxuan Zhou
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Recurrent-depth language models reuse one weight set across \textit{d} passes, turning inference-time depth into a deployment-time knob; whether safety alignment survives at every depth has not been measured. It does not: alignment edits concentrate in the first generated token (first-token KL is 3.1--7.0$\times$ th...

### [EgoChem: Egocentric Video Dataset and Benchmark for Real-World Chemical Experiment Understanding](https://arxiv.org/abs/2612.32243v1)

- **Authors:** Yujie Liu, Jingyuan Li, Rui Li, Xiaoyu Yuan, Wei Wang, Zihan Peng, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Egocentric video offers a source of the real-world manipulation data to train laboratory-oriented embodied models, yet chemical experimentation remains largely absent from existing egocentric datasets. We introduce EgoChem, a dataset of 1,080 egocentric videos spanning 137.8 hours of unscripted chemical work across...

### [Equivalent Geometry Does Not Imply Equivalent Distillation Targets](https://arxiv.org/abs/2612.32418v1)

- **Authors:** Dung Nguyen Quang, An Nguyen Phu, Duong Do Tung, Hung Ho Xuan, Ha Luu Manh, Toan Nguyen Manh
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Two distillation targets can preserve identical relational geometry yet train the same student to markedly different outcomes. We trace this discrepancy to two distinct decisions in cross-dimensional embedding distillation: \emph{representation reduction} determines what teacher information survives at the student's...

### [Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness](https://arxiv.org/abs/2612.30218v1)

- **Authors:** Yuxuan Yan, Shiqi Jiang, Siru Chen, Ruichun Ma, Yifan Yang, Xin Ding, et al.
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** General embodied navigation requires a robot to understand requests in any form and reach the right place in any environment. We present Etak, which combines an off-the-shelf vision-language model (VLM) and an off-the-shelf VLN model. At its core is Evolving Associative Memory (EAM), built on the insight that enviro...

### [GenEAES: A Framework for Generative Explainable Essay Scoring using Reinforcement Learning](https://arxiv.org/abs/2612.33064v1)

- **Authors:** Marwan Sayed, Sohaila Eltanbouly, Tamer Elsayed
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Automated Essay Scoring (AES) systems typically provide numerical scores without explaining the score or how a student can improve. Although LLMs can generate feedback, prompting large models is costly, while supervised distillation mainly teaches smaller models to imitate fixed demonstrations. We propose GenEAES, a...

### [Knowledge-Guided On-Policy Self Distillation for Medical MLLMs Continual Learning](https://arxiv.org/abs/2612.32340v1)

- **Authors:** Pingyi Miao, Xianlai Chen, Yunbo Wang, Wei Tan, Taixiang Li, Yuxin Peng
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning, Self-improving AI
- **Abstract summary:** Medical multimodal large language models (MLLMs) need continuous adaptation to emerging clinical tasks while preserving previously acquired capabilities, yet collecting high-quality trajectories and designing explicit rewards remain difficult. On-policy self distillation (OPSD) enables continual learning by supervis...

### [NeSyKC: Neurosymbolic Knowledge Compilation For Lifelong Learning Embodied Agents](https://arxiv.org/abs/2612.32773v1)

- **Authors:** Wonje Choi, Jooyoung Kim, Sera Choi, Younguk Song, Honguk Woo
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Continual learning
- **Abstract summary:** Lifelong learning in embodied agents requires continually building an understanding of the environment and turning that understanding into effective behavior, allowing experience from past tasks to improve future performance. We introduce Neurosymbolic Knowledge Compilation (NeSyKC), a lifelong learning framework fo...

### [Proactive Machine Unlearning](https://arxiv.org/abs/2612.33032v1)

- **Authors:** Siddhartha Datta, Naman Goel, Reuben Binns, Jun Zhao, Michael Wooldridge, Nigel Shadbolt
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** We introduce Proactive Unlearning, a framework for anticipatory unlearning in personalised language models. Unlike reactive approaches, our method integrates unlearning intent prediction into inference- and training-time pipelines. An auxiliary model flags interactions likely to require future exclusion. At inferenc...

### [ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM](https://arxiv.org/abs/2612.32186v1)

- **Authors:** Mingfei Lu, Xixuan Hao, Zinuo Li, Xichong Zhang, Zhuo Cai
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Hybrid language models interleave fixed-size linear recurrence with softmax attention to bound long-context KV-cache memory during serving. Yet evicting historical KV entries while retaining valid recurrent states drives hybrid models into severe repetition loops, whereas pure-attention controls remain stable. Acros...

### [SlotWorld: A Fast Object-Centric World Model for Robot Learning](https://arxiv.org/abs/2612.32619v1)

- **Authors:** Liangguang Zhou, Charles Cheng Ji, Tianxing Zhou, Lerrel Pinto, Nicklas Hansen, Irmak Guzey
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** World models let robots plan and learn policies without costly trials on real hardware. Existing world models typically learn dynamics on top of a frozen visual representation that was never trained to be predictable, and are either too slow for policy learning or inaccurate over long horizons. We present SlotWorld, a world model that represents every frame with a few object slots and learns them jointly with thei...

### [Stronger, Yet Not Better: Demystifying Self-Distillation Initialization](https://arxiv.org/abs/2612.31820v1)

- **Authors:** Leyao Wang, Rex Ying, Arman Cohan
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Self-improving AI, LLM training and reasoning
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** On-policy self-distillation (OPSD) has emerged as a critical post-training paradigm for large language models (LLMs), providing token-level teacher supervision along the student's own rollouts. In this paper, we show that OPSD is highly sensitive to its initial checkpoint and the type of privilege information, which we jointly call initialization. Through hundreds of experiments across model scales, SFT checkpoint...

### [Surge-RSI: Benchmarking Frontier Models as Post-Training Researchers](https://arxiv.org/abs/2612.32598v1)

- **Authors:** Sushant Mehta, Suhaas Garre, Edwin Chen
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Frontier labs now report models that meet their own thresholds for AI self-improvement and for automated R&D in key domains, and post-training a model is one piece of such R&D. We present Surge-RSI (RSI: recursive self-improvement), in which an AI agent gets 12 hours and a metered $10,000 to post-train a released pr...

### [Transformers Are Hard for Machines, Not Only for Circuits](https://arxiv.org/abs/2612.33089v1)

- **Authors:** Yaohui Lin, Dimitrios Myrsiotis
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Saha, Xu, Ye, and Yu construct a transformer that no extended arithmetic circuit computes in fewer than $LH \cdot N^{ω- o(1)} - O(LH \cdot N^2)$ gates when $ω> 2$, and ask whether the bound survives in the Word-RAM model, whose algorithms branch on the values they compute. We prove one theorem, and a corollary answe...

### [Aligning Medical Vision Language Models at the Capability Boundary with Entropy Adaptive Rubric Grounding](https://arxiv.org/abs/2610.39835v1)

- **Authors:** Hongyu Bai, Jiaqi Zeng, Chunzheng Zhu
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Medical diagnostic reasoning requires verifiable links between visual evidence and clinical knowledge, yet current medical vision language models are aligned with objectives that reward the wrong behavior. Uniform supervised fine tuning lets easy cases dominate updates while clinically critical boundary cases saturate prematurely. Sparse rewards based only on final-answer correctness cannot assess anatomical groun...

### [Choose Your Moment: Selective Evolution of LLM Agents via Latent Reasoning Dynamics](https://arxiv.org/abs/2612.33056v1)

- **Authors:** Wenhao Yuan, Chenchen Lin, Jian Chen, Jinfeng Xu, Shujie Li, Edith Cheuk-Han Ngai
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Long-horizon LLM agents can continually improve by consolidating accumulated experience into their model parameters, yet indiscriminate updating is neither necessary nor always beneficial. Frequent updates incur substantial training costs and may overfit transient experience or interfere with previously acquired cap...

### [Directed open-endedness: a framework for inhabitable stories](https://arxiv.org/abs/2612.31511v1)

- **Authors:** Borja G. Leon, Johnny Venables
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** What would it take to live inside a story, free to be someone else, somewhere else, as if it were real? Every established storytelling medium rests on an understood contract with its audience, but none offers terms such as these. Authored media deliver narrative significance, yet audiences participate only as witnesses, with limited agency if any. Open-ended worlds grant real freedom, but their novelty emerges ind...

### [From Weight-Space Surgery to Contrastive Filtering: Post-Hoc Repair of LoRA Fine-Tuning Drift](https://arxiv.org/abs/2612.31817v1)

- **Authors:** Soheyl Massoudi, Nathan Corecco, Grégory Duthé, Mark Fuge
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** LoRA fine-tuning rapidly adapts open-weight language models to new domains, but often harms general reasoning, instruction following, and safety alignment. Recent weight-space programming agents perform gradient-free weight updates based on internal activations to correct small synthetic bugs, yet it remained unclear whether they scale to multi-billion-parameter LLMs or yield a reusable algorithm. We evaluate auto...

### [IF-Merge: Model Merging with Iterative Function-Space Feedback](https://arxiv.org/abs/2612.32898v1)

- **Authors:** Yifu Guo, Hongjin Lin, Haoxiang Zhu, Kaiyang Li, Zishan Xu, JinYang Huang, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Model merging combines multiple task experts into a single merged model. Existing methods mostly match the experts in weight or activation space, whereas the ultimate criterion lies in function space: the experts' predictions. Expanding the teacher-student KL divergence around the merged model shows that the predict...

### [Infinite from finite: Recursive basis networks](https://arxiv.org/abs/2612.32497v1)

- **Authors:** Yuting He, Shuo Li
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Depth is a fundamental axis of neural scaling, yet deep neural networks typically obtain deeper computation by stacking more parameterized layers, tightly coupling functional depth to parameter depth. In this paper, we explore a new route to neural scaling, where functional depth grows through synthesis from a finit...

### [RankGPO: Efficient Reward Alignment for Video Flow Models via Listwise Ranking](https://arxiv.org/abs/2612.29448v1)

- **Authors:** Connor Dunlop, Pinar Yanardag
- **Date:** 2026-12-17
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Group Relative Policy Optimization (GRPO) has driven remarkable progress in aligning large language models, but extending it to video diffusion models remains a severe bottleneck. The most efficient video samplers are flow-matching models built on deterministic ODE-based generative processes, and this determinism fu...

### [Trusting What Agents Do, Not What They Score: Behavior-based Audit in Offline RL](https://arxiv.org/abs/2612.32753v1)

- **Authors:** Dayong Ye, Tianqing Zhu, Ruiding Huang, Congcong Zhu, Chi Liu, Hui Sun
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Offline reinforcement learning (offline RL) enables agents to learn effective decision-making policies from pre-collected RL datasets without interacting with the environment. As these datasets are costly to create and valuable in practice, auditing whether a suspect model was trained using a protected dataset has b...

### [TrustRTL: Trustworthy RTL Code Generation Through Domain-Specific LLM Unlearning](https://arxiv.org/abs/2612.32734v1)

- **Authors:** Yiwen Liang, Qiufeng Li, Shikai Wang, Weidong Cao
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Large language models (LLMs) have shown great potential for accelerating digital hardware design through automated register-transfer-level (RTL) code generation. Yet, once an RTL-specialized LLM is fine-tuned, removing the influence of specific training records remains challenging: retraining is costly, while existi...

### [What Does the Latent Space of a Weight-Space Foundation Model Support?](https://arxiv.org/abs/2612.32780v1)

- **Authors:** Quan Mai
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Weight-space foundation models encode trained networks into a learned latent space in which, their authors suggest, models can be compared, refined, optimized and perhaps sampled. We study Theta, which its authors describe as the first foundation model of neural networks: a transformer variational autoencoder over w...

### [Incidence Transformers: Scalable Hypergraph Attention for Relational Reasoning](https://arxiv.org/abs/2612.32442v1)

- **Authors:** Gage DeZoort, Andre Frankenthal, Boris Hanin
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Many scientific problems involve hierarchical relationships, but transformers learn relational information only implicitly. We introduce the incidence transformer, which models relationships of any order as hyperedge tokens, updated on equal footing with the entities they relate. Attention is coupled across token or...

### [Preserving Plasticity in Continual Robot Learning from Pixels with Stiefel-Constrained Optimization](https://arxiv.org/abs/2612.31800v1)

- **Authors:** Saket Tiwari, Yao Qin
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** A robotic agent that continually learns new tasks from pixel-based inputs must maintain the plasticity of deep neural networks that process high-dimensional observations. We show that existing methods based on regularizing neural network parameters to mitigate loss of plasticity remain insufficient in continual visual-control settings. We show that changing the optimizer from AdamW to Skewon (Solonko et al., 2026)...

### [Rethinking Normalization Placement in Time Series Forecasting Transformers](https://arxiv.org/abs/2612.32268v1)

- **Authors:** Chihiro Mihara
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Placing the normalization in an encoder layer before the sublayers, which is the mainstream choice for stabilizing training in Transformers for natural language, has not been examined sufficiently in time series forecasting Transformers. The supporting analysis in natural language assumes a final normalization of th...

### [SymbioSys: Co-Adapting Agentic Workflows and LLM Serving Capacity](https://arxiv.org/abs/2612.32668v1)

- **Authors:** Yufan Du, Yuhang Du, Chengxuan Wang, Zishen Wan, Shan Yu, Xuanfei Ren, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Large language models (LLMs) with multi-step agentic workflows can solve increasingly complex applications, but often incur high inference costs and long job completion times (JCT). Neither more nor less computation is always better: the appropriate workflow and model selection depend on task complexity, model capab...

### [$π_0$ Does Not Lie: Caustic and Kernel-Checked Hallucination Certificates from the Topology of Answer Collapse](https://arxiv.org/abs/2612.32432v1)

- **Authors:** Teerth Sharma
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** When a language model fails to retrieve a fact, different entities often collapse onto the same answer. We show that this collapse proves a lower bound on the number of wrong answers without any ground truth. Pull the discrete topology on answers back along the model's answer map $f\colon E\to A$. The connected comp...

### [A Shared Causal Interface for Variable Binding Across Language Model Architectures](https://arxiv.org/abs/2612.32943v1)

- **Authors:** Xinlong Xu, Yoshua Y. Li
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Independently trained language models share compatible geometry for static factual knowledge, yet dynamic working memory (binding entities to mutable contextual roles) relies on low-rank representations whose underlying circuits vary across architectures. We ask whether independent models still converge on a shared...

### [Abstain When Reasoning Runs Long: Token-Budget Gating and Its Harm-Dependent Limits in Medical Question Answering](https://arxiv.org/abs/2612.31769v1)

- **Authors:** Vincenzo Venerito, Giuseppe Lopalco, Sergio Del Vescovo, Sabina Tangaro, Florenzo Iannone
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reasoning language models frequently overcommit to wrong answers and spend more reasoning tokens before errors than before correct responses. We evaluated a serving-time gate that monitors token IDs mid-stream and abstains once reasoning exceeds a fixed budget across two open-weight architectures (DeepSeek-V4.1-Flash-1214 on vLLM; Qwen4-35B-A3B on Basalt) and 1,100 unique items spanning factual recall (AA-Omniscie...

### [Ask the LLM Again or Ask Someone Else? How Repeated Failures of Large Language Models Change the Value of Human Review](https://arxiv.org/abs/2612.32959v1)

- **Authors:** Zihan Chen, Di Mu
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** When a large language model (LLM) gives a wrong answer, the usual fix is to ask it again. Self-consistency, voting and retries rest on repeated calls to one model, often in place of human review. Research on human-AI complementarity shows that a person who is less accurate than an AI can still add value. We ask how...

### [Learning How Classes Vary for Continual Generalized Category Discovery](https://arxiv.org/abs/2612.32078v1)

- **Authors:** Zijing Niu, Fanghui Sun, Yongzheng Lu, Yan Zou, Junjun Wu, Ying Ma
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** In continual generalized category discovery, even a correctly identified group of novel examples may capture little of the variation that later instances will exhibit. Can a model anticipate this variation when it first stores the class in memory? We find that variation absent from the initial examples often recurs...

### [Learning Mean-field Games of Optimal Stopping via Entropy Regularization](https://arxiv.org/abs/2612.32501v1)

- **Authors:** Jodi Dianetti, Roxana Dumitrescu, Giorgio Ferrari, Renyuan Xu
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Many problems in economics, finance, and operations research involve deciding when to stop a stochastic process, under limited model knowledge and competition from other agents. We study continuous-time mean-field games of optimal stopping algorithmically, using the entropy regularization. First, the regularization...

### [Learning to See from Chains of Thought: Selective Visual Updates for Multimodal Continual Pre-training](https://arxiv.org/abs/2612.32767v1)

- **Authors:** Jiancong Xie, Shijun Wan, Jiaohao Xu, Yahui Liu, Fan Gao, Hui Zhang, et al.
- **Date:** 2026-12-17
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Continual pre-training (CPT) on long chain-of-thought (CoT) trajectories offers a promising route toward stronger reasoning base models, yet extending this paradigm to multimodal models raises an unresolved question: How should the vision encoder and modality aligner be updated during multimodal CPT? We observe that multimodal CoT trajectories are commonly dominated by text-only reasoning, with relatively few toke...

### [Modulating LLM Behavioral Preferences by Reweighting Just a Few Weights](https://arxiv.org/abs/2612.32819v1)

- **Authors:** Xingli Fang, Jung-Eun Kim
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Post-training can instill dispositional behaviors in large language models (e.g., refusal & sycophancy behaviors). We find that such behavioral preferences can be removed or mitigated by removing or downweighting just a few corresponding weights, or even amplified by upweighting the few. Our proposed approach, BLADE...

### [The Agentic Economy: Programmable Financial Infrastructure for Autonomous AI Agents: Solana, USDC Settlement, and Bounded Spending](https://doi.org/10.5281/zenodo.25428306)

- **Authors:** Soheil Karimi, Nomiqon
- **Date:** 2026-12-19
- **Source:** openalex
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous AI agents increasingly perform tasks that involve paid digital services, including model inference, data retrieval, computation and tool invocation. Financial infrastructure for such systems must support automated authorization without granting a software process unrestricted access to a human or corporate treasury. This paper presents a reference architecture for bounded agent spending in which a princ...

### [The Behavioral Fingerprint: A Meta Universal Approximation Theorem](https://arxiv.org/abs/2612.32444v1)

- **Authors:** Maximus Powers
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Neural networks learn geometric representations of data. Can this relationship be reversed? Can the activations elicited by data of known structure organize neural networks into a shared weight space across architectures and modalities? In category theory, the Yoneda lemma implies that an object is determined up to...

### [VIALS: A Benchmark for Visual Interpretation of Artifacts in the Life Sciences](https://arxiv.org/abs/2608.21357v1)

- **Authors:** Elaine Lau, Thanuka Udumulla, Lee Izhaki-Tavor, Francisco Guzmán, Nicholas Magazine, Jonas Mueller
- **Date:** 2026-08-21
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** In professional life sciences workflows, scientists routinely interpret visual artifacts (gel blots, microscopy images, plasmid maps, flow cytometry plots, molecular structures, ...) to inform research decisions. We introduce VIALS, a visual question-answering benchmark with 161 such interpretation tasks, spanning the types of artifacts examined throughout experimental workflows in the biotech industry (rather tha...

### [Breaking and Hardening Activation-Probe Monitor Cascades on Open-Weight Reasoning Models](https://arxiv.org/abs/2612.32344v1)

- **Authors:** Niccolò Ronchetti
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** A promising way to monitor language models cheaply is a two-stage cascade: a lightweight probe inspects internal activations during inference and escalates only suspicious turns to an LLM safety judge. While these cascades catch most static jailbreaks on hosted models, we test whether they hold up on open-weight rea...

### [Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding](https://arxiv.org/abs/2612.32974v1)

- **Authors:** Yansong Lin, Zheng Zhou, Jielei Wang, Guoming Lu
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Vision-language models (VLMs) excel at 2D visual grounding, yet locating an object in an image does not tell a robot where to position its gripper in 3D. Existing approaches often incur substantial post-training costs or inference latency from repeated visual queries. We propose Free-RUA, a training-free robot-use a...

### [IMP-act: JAX-Accelerated Multi-Agent Reinforcement Learning Benchmarks for Scaling Infrastructure Management Planning](https://arxiv.org/abs/2612.32677v1)

- **Authors:** Daniel Hettegger, Prateek Bhustali, Pablo G. Morato, Ziead Metwally, Daniel Koutas, Giacomo Arcieri, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Infrastructure management planning (IMP) poses significant challenges for multi-agent reinforcement learning (MARL) due to the complexity of system-level interactions among components, large-scale decision domains, and global signals in objectives and constraints. Existing MARL environments rarely capture all these...

### [Measuring the Influence of Additional Data: Asymptotics of Posterior Loss Covariance and Variance in Singular Models](https://arxiv.org/abs/2612.32978v1)

- **Authors:** Fumito Nakamura, Shohei Matsugu
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Continual fine-tuning of large models on data from a different environment can cause catastrophic forgetting of previously learned tasks. Quantifying the influence of additional data before training could inform decisions about how much past data to mix in and how strongly to weight the additional data. As a first-o...

### [Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding](https://arxiv.org/abs/2612.32635v1)

- **Authors:** Farhoud Jafari Kaleibar, Amr M. Zaki, Honggeun Ji, Marin Litoiu
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model for verification. For dense models this cost is accurately linear in the number of draft tokens; we show it \emph{breaks} for Mixture-of-...

### [Tight Maximin Share Guarantees for Three Agents](https://arxiv.org/abs/2612.32199v1)

- **Authors:** Sizhe Li, Xiangtian Zhang, Kun He
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** For three agents with nonnegative additive valuations, we prove that every instance of indivisible goods admits an allocation giving each agent at least $39/40$ of her maximin share (MMS). For chores, we guarantee each agent a cost of at most $44/43$ of her MMS cost. Both factors match known nine-item examples. Requ...

### [Traceback to the Future: What Logs Add to LLM-Based Root-Cause Localization](https://arxiv.org/abs/2612.32895v1)

- **Authors:** Yuvraj Sehgal, Sneh Patel, Mahsa Panahandeh, Naser Ezzati-Jivan
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** When a failure is reported in production, the engineer often has only the issue report, some runtime logs and the source code. The logs seem to point at the culprit, but a log line names the code that detected the failure, not the code where it began. We ask what logs add to root-cause code localization once a langu...

### [ENGRAM: Formal Resolution of the Stateful Epistemic Containment Paradox in Persistent AI Agents](https://doi.org/10.5281/zenodo.25332750)

- **Authors:** Durga Sai Tanmay Sangam
- **Date:** 2026-12-17
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Discusses Engram-style or parametric memory mechanisms for language models.
- **Tags:** agent-memory, llm-agents, parametric-memory, memory-systems
- **Abstract summary:** We introduce the Stateful Epistemic Containment Paradox (SECP), a structural vulnerability whereby any persistent-memory AI agent lacking formal plane separation is susceptible to adversarial capability elevation across sessions. We present ENGRAM, a framework that addresses SECP through four machine-verified mechan...

### [Lock Settled Tokens: Accelerating Continuous Diffusion Language Models by Decoupling State Evolution from Recomputation](https://arxiv.org/abs/2612.32271v1)

- **Authors:** Ya Zhang, Yonggang Che, Tong Lei, Yao Chen, Chuanfu Xu, Haozhong Qiu, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Continuous diffusion language models such as Embedded Language Flows (ELF) incur high inference cost by repeatedly processing the full sequence with a bidirectional Transformer. Since discrete tokens emerge only at the end of sampling, no observable signal indicates which computation can be reused. We find that firs...

### [Multi-Agent Reinforcement Learning for MLIR Compiler Optimization](https://arxiv.org/abs/2612.32670v1)

- **Authors:** Prakanth Thilakaraj, Gihan R. Mudalige
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Machine learning-guided compiler optimization has gained increasing attention as an alternative to manually designed heuristics for exploring larger and hardware-dependent optimization spaces. While reinforcement learning (RL) has been explored for individual compiler optimization problems, existing approaches large...

### [Rethinking State-Control Dynamics for Unified and Efficient Transformer Adaptation](https://arxiv.org/abs/2612.31994v1)

- **Authors:** Duc-Anh Nguyen, Minh Phuc Truong, Truong Nguyen, Dinh Phung, Toan Tran
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** State-based fine-tuning adapts pretrained models by injecting lightweight controls into model states, potentially reducing training memory. However, these controls generally cannot be merged into the pretrained weights and must be evaluated at every discretization step, limiting inference throughput and practical de...

### [Verifying the Memory](https://doi.org/10.5281/zenodo.25454010)

- **Authors:** A Tucker
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** An AI agent with persistent memory keeps changing after it has been certified. Its model, tools, permissions and instructions can all stay exactly the same while the notes it writes about its users and its work pile up, and those notes shape what it does next. Recent research has shown that memories formed in ordina...

### [What Formal and Natural-Language Representations of Mathematics Share: A Lean-Verified Analysis through the Lens of the Platonic Representation Hypothesis](https://arxiv.org/abs/2612.31683v1)

- **Authors:** Fatih Kutlu
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** If two theorems have similar representations in Lean, do their English descriptions also have similar representations? This study examines how far this agreement depends on the names of mathematical constants and on the logical structure of the statements. The analysis uses 8,000 mathlib theorems and five frozen encoders applied to both Lean and English, giving 25 encoder pairs. Linear centered kernel alignment (C...

### [Beyond Safety Scores: Safety Gains Can Hide Language and Validity Losses](https://arxiv.org/abs/2612.32717v1)

- **Authors:** Yucheng Du, Yi Nian, Mingyang Wu, Yue Zhao, Xiyang Hu
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** LLM safety research has largely focused on English, even though these models are used across languages. Beyond English, however, safety interventions can raise safety scores while producing invalid responses, such as answering in the wrong language or generating unusable content. Evaluating safety and response valid...

### [Delay, Detect, or Mislead? What Cyber Deception Does to Attacks by LLM Agents](https://arxiv.org/abs/2612.32096v1)

- **Authors:** Khalid Alasiri, Puda Zhao, Adil Ahmad, Rakibul Hasan
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Large language model (LLM) agents can now carry out cyber attacks autonomously. Cyber deception, which plants decoys on the target, has been proposed to delay, detect, and mislead them. Prior studies use decoys that are the same on every target, and they do not report what the agent does with a decoy during a full a...

### [Designing Rate-Compatible Code Families with Reinforcement Learning](https://arxiv.org/abs/2612.32255v1)

- **Authors:** Siyuan Huang, Yin Xu, Xiaoyuan Li, Wenjun Zhang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Wireless links need rate-compatible code families that balance reliability across rates with limited decoding computation. HARP addresses this constrained multi-objective problem through reinforcement learning, constructing low-density parity-check code families from a common core by sequential graph edits. A hierar...

### [Diana: Calibrating the Per-Token Null for Membership Inference on Fine-Tuned LLMs](https://arxiv.org/abs/2612.31696v1)

- **Authors:** Yuetian Chen, Kaiyuan Zhang, Yuntao Du, Edoardo Stoppa, Charles Fleming, Ashish Kundu, et al.
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Membership inference attacks on language models detect whether a specific text was included in the training data. Fine-tuning on a domain complicates this task: an increase in a token's log-probability over the pre-trained model, which we call its gain, may reflect domain-level learning rather than memorization of the target sequence itself, inflating false positives in reference-based attacks. We introduce Diana...

### [Finite Energy and Unbounded Cumulative Reward in Sequential Decision-Making with Paid Observations](https://arxiv.org/abs/2612.32837v1)

- **Authors:** Koffka Khan
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** When can a decision maker earn unbounded cumulative reward on a finite budget? Even a fixed policy with constant accuracy can do so. We study independent binary tasks with known observation laws, paid sampling and free waiting. We characterise divergence to positive infinity for three cumulative scores, based on exp...

### [NodeSnap: Pointing Priors and Element Tokens for Small Web Agents](https://arxiv.org/abs/2612.32392v1)

- **Authors:** Enrico Testi, Elia Favarelli, Dania De Crescenzo
- **Date:** 2026-12-16
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Deploying autonomous web agents on consumer hardware requires compact vision-language models (VLMs). To help these agents choose which page element to act on, current frameworks present candidates from the Document Object Model (DOM) either as numbered marks on a screenshot (set-of-mark prompting) or as a textual list. While effective for frontier or fine-tuned models, these formats fail on off-the-shelf compact V...

### [WARM](https://doi.org/10.5281/zenodo.25464013)

- **Authors:** David Condrey
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** relevant (90/100)
- **Reason:** Studies governed shared memory or persistent memory protocols for LLM agents.
- **Tags:** agent-memory, memory-systems, llm-agents
- **Abstract summary:** WARM is a local Rust library for hybrid document and vector search, graph indexing, agent memory and vector-symbolic operations. It provides persistent stores, Node.js and native Python bindings, a C ABI, an HTTP server and an MCP server. Runtime capabilities and experimental features are documented separately.

### [Weight-Space Model Pruning](https://arxiv.org/abs/2612.32566v1)

- **Authors:** Shreyas Fadnavis, Anirudh Rayas, Praitayini Kanakaraj, Felix Wyss
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Pre-trained models increasingly have to run on devices with far less memory, compute and energy than went into training them, and pruning, which removes parts of a trained model, is the usual way to make them fit. Without retraining, the two common approaches each involve a trade-off. Unstructured pruning zeroes ind...

### [MiaodaBench: Benchmarking End-to-End Application Construction](https://arxiv.org/abs/2612.32326v1)

- **Authors:** Daxiang Dong, Haoran Wang, Chunhua Luo, Haifeng Zhang, Yuxuan Li, Hengshan Liu, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (89/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Coding agents increasingly build complete applications from natural-language prompts, yet existing benchmarks evaluate function synthesis, repository issue fixing, or single-page web generation under holistic preference, leaving end-to-end delivery of runnable, well-designed applications unmeasured. We present Miaod...

### [Construct Before You Repair: Surrogate Contexts for Non-Prefix KV Cache Reuse](https://arxiv.org/abs/2612.32638v1)

- **Authors:** Yi Zhong, Jinlong Pang, Cheng-Wei Ching, Chaeeun Kim, Rui Zhang, Chen Qian, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (88/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** Large language model serving increasingly reuses previously computed KV caches to avoid repeatedly prefilling long or retrieved contexts. While prefix caching is exact, more flexible reuse requires cached text chunks to be composed under different future contexts, creating a mismatch between offline cache constructi...

### [Scalable MatMul-free Language Modeling](https://arxiv.org/abs/2406.02528)

- **Authors:** Rui-Jie Zhu, Yu Zhang, Ethan Sifferman, Tyler Sheaves, Yiqiao Wang, Dustin Richmond, et al.
- **Date:** 2024-06-04
- **Source:** huggingface
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier with public attention: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Matrix multiplication (MatMul) typically dominates the overall computational cost of large language models (LLMs). This cost only grows as LLMs scale to larger embedding dimensions and context lengths. In this work, we show that MatMul operations can be completely eliminated from LLMs while maintaining strong performance at billion-parameter scales. Our experiments show that our proposed MatMul-free models achieve...

### [Djinnlang: Higher-Level Programming by Unambiguous Specification with an LLM in the Compiler](https://arxiv.org/abs/2609.23954v1)

- **Authors:** Simon Henniger, Stephen Chong, Nada Amin
- **Date:** 2026-09-21
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Topic classifier with public attention: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Programmers write formal specifications, and LLMs implement them, proving that each implementation matches its spec. Taken to its extreme, this makes specification languages the new programming languages. We argue that an unambiguity constraint is key: in addition to proving that its implementation satisfies the specification, the LLM must also prove that any other implementation satisfying it must produce the sam...

### [Do Learned Correctness Evaluators Improve Cross-Generator Code Selection?](https://arxiv.org/abs/2612.31789v1)

- **Authors:** Salma Roshdy Aly, Hussein Assaf, Ziad Kobti
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Large language models (LLMs) can generate multiple solutions to the same programming task, leaving users to choose among them. Learned correctness evaluators predict program correctness using source code, execution results, or internal model representations. LLMs can also serve as judges. We investigate whether better correctness prediction leads to better solution selection. We evaluate six learned evaluators and...

### [Towards Safer Large Vision Language Models via Agentic Unsafe Intent Clarification](https://arxiv.org/abs/2612.33002v1)

- **Authors:** Xinyue Lou, Jinan Xu, Xiangyu Shi, Kaiyu Huang
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** The introduction of multimodal information expands the safety risk of Large Vision Language Models (LVLMs). In particular, malicious intent may be implicitly revealed through cross-modal interactions, where the safe content in one modality may become unsafe when combined with other modalities. Existing inference-tim...

### [Supercharging Visual Generation: Observations, Insights, and Recipes for Scaling Diffusion Reinforcement Learning](https://arxiv.org/abs/2612.26994v1)

- **Authors:** Zhenglin Wan, Jiayu Chen, Weijia Mao, Pengfei Zhou, Wangbo Zhao, Fangyuan Kong, et al.
- **Date:** 2026-12-16
- **Source:** arxiv
- **Relevance:** relevant (86/100)
- **Reason:** Topic classifier with public attention: Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Reinforcement learning (RL) is emerging as a powerful way to push visual generation beyond the capabilities acquired through pretraining. Yet scaling diffusion RL remains challenging: training can be prohibitively inefficient, highly sensitive to hyperparameters, or unexpectedly unstable. Despite rapid algorithmic p...

### [A Frontier de Sitter model in M theory](https://arxiv.org/abs/2612.30255v1)

- **Authors:** G. Bruno De Luca, Eva Silverstein, Gonzalo Torroba
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** We present an explicit de Sitter model in M theory developed with a frontier OpenAI model. It incorporates key contributions to the human literature from multiple research groups, put together cleanly in a novel way by AI. Stabilization is two-tiered, working throughout with internal fields matched consistently to local sources. First the negative tension of OM5 planes nearly cancels the positive energies of a neg...

### [AI-resistance of materials science: the château fort in the AI era](https://arxiv.org/abs/2612.31364v1)

- **Authors:** Hengwei Luan, Ying Li, Hengtong Bu
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Deep research
- **Abstract summary:** Artificial intelligence (AI) has achieved remarkable success across multiple academic fields, particularly in mathematics and other abstract disciplines. In experimental sciences such as materials science, however, AI has primarily accelerated screening and candidate proposal rather than resolving general fundamenta...

### [AuditTraceBench: What Evidence Does an Auditor Need from an Agent Trace?](https://arxiv.org/abs/2612.32716v1)

- **Authors:** Yucheng Du, Yi Nian, Tiankai Yang, Xiyang Hu, Yue Zhao
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Auditing agent traces poses a fundamental disclosure dilemma: full traces expose sensitive user and operational data, whereas generic sanitization can strip the exact evidence needed to verify a specific claim. We introduce AuditTraceBench, a benchmark studying what trace evidence an external auditor needs. For each...

### [Causality-Guided Proactive Research Agents for Personalized Medication Recommendation](https://arxiv.org/abs/2612.32030v1)

- **Authors:** Xiaoyan Zhao, Xiang Li, Zipeng Zhan, Chunyuan Zheng, Yang Zhang, Weihao Liu, et al.
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Medication recommendation aims to support accurate, safe, and personalized prescribing from electronic health records (EHRs). Existing retrieval-augmented methods retrieve external evidence based on semantic relevance rather than its utility for medication decisions. As a result, clinically relevant evidence is ofte...

### [Mind the Gap: Unraveling Cross-Modal Interference and Evidence Attribution in Omni Models](https://arxiv.org/abs/2612.19105)

- **Authors:** Wenxu Jia, Zihan Zhang, Yongbo He, Yihang Zhang, Linjun Li, Wenshi Chen, et al.
- **Date:** 2026-11-30
- **Source:** huggingface
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier with public attention: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Omni models possess diverse perceptual capabilities, yet whether they can jointly use the evidence required by a question and distinguish it from cross-modal distractions remains insufficiently understood. To assess this ability, we introduce OEABench, a fine-grained evidence attribution benchmark comprising 5,154 questions across ten directed tasks involving visual content, speech semantics, non-speech sounds, an...

### [Political Bias in Large Language Models Is a Curve, Not a Point](https://arxiv.org/abs/2612.15539v2)

- **Authors:** Paul Bouchaud, Pedro Ramaciotti
- **Date:** 2026-08-31
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier with public attention: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Audits of political bias in language models report a single position on a left-right axis, which rewording can move across the spectrum. A chatbot answers a user, so we measure a relation, not a trait: how often it endorses the user's stance, as a function of that stance's leaning. We scale 523 stances from a U.S. survey, pose each as a first-person message to the consumer ChatGPT, Gemini and Grok three weeks befo...

### [LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework](https://arxiv.org/abs/2612.32383v1)

- **Authors:** Shoutao Guo, Mengyu Bu, Yan Zhou, Yun Hong, Yang Feng
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** End-to-end full-duplex speech models continuously process incoming audio and autonomously decide when to listen and speak, enabling more natural interaction than turn-based cascades. However, full-duplex dialogue demands second-level immediacy, whereas agentic tasks require long-horizon reasoning, schema binding, an...

### [Search-Budget Parity Auditing for AutoResearch in Recommender Systems](https://arxiv.org/abs/2612.31572v1)

- **Authors:** Zhimei Chen, Mu Chen
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** AutoResearch agents increasingly run the experimental loop of recommender-systems research: they implement a method, tune it on validation data and report its gain over baselines. Such a report is trustworthy only under a hidden premise, namely that the baselines received the same search effort as the method. The loop makes this premise fragile. It keeps editing and re-scoring the method while each baseline typica...

### [Learning Spatial-Pyramid Visual Representations for Autoregressive Image Generation](https://arxiv.org/abs/2612.30465)

- **Authors:** Jinhua Zhang, Leheng Zhang, Wei Long, Zihong Zhang, Xinchun Ji, Xun Jiang, et al.
- **Date:** 2026-12-18
- **Source:** huggingface
- **Relevance:** relevant (83/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Autoregressive image generation relies on two coupled components: visual token representation and token distribution modeling. Many existing tokenizers preserve spatial correspondence through single-scale grids or aggregate global information with flat sequences, leaving the organization of tokens across spatial granularities largely unexplored. Although end-to-end training aligns representation learning with gene...

### [A Unified Theoretical Framework for AI-Empowered Research: Unifying Ecosystems, Processes, Collaborations, and Thinking Paradigms](https://arxiv.org/abs/2612.32208v1)

- **Authors:** Feng Xiong, Xinguo Yu, Hon Wai Leong, Anran Ma
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Deep research
- **Abstract summary:** Despite the increasing application of Artificial Intelligence (AI) in scientific research, the field lacks a unified theoretical framework to systematically guide and understand this transformation, leading to a disconnect between practice and theory. To bridge this gap, this paper proposes a unified, multi-level fr...

### [Coarse-Grained Dynamics and Scaling Laws of Multi-Agent Collective AutoResearch](https://arxiv.org/abs/2612.32244v1)

- **Authors:** Hanchun Wang
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** In multi-agent autonomous research, multiple agents interact through a shared record of verified results, yet their collective behavior has received little theoretical study. We adopt a statistical physics approach to modeling collective AutoResearch as a many-body stochastic growth process on a knowledge hypergraph...

### [What Language Models Forget When They Train on Themselves](https://arxiv.org/abs/2612.31826v1)

- **Authors:** Carlo Metta
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (82/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** When language models are trained repeatedly on outputs generated by earlier models, responses with low probability can be lost through sampling. The resulting decline in diversity is one form of model collapse and can occur even when aggregate performance remains stable. We propose \emph{distillation with residual verifier weights} to reduce this source of degradation when training is guided by a verifier. We use...

### [Division-Free Resultants, All-Density Modular Subset-Sum, and Algebraic Syzygies on Elliptic Curves](https://arxiv.org/abs/2612.29654)

- **Authors:** T. J. Barton
- **Date:** 2026-12-17
- **Source:** huggingface
- **Relevance:** relevant (81/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Using invariant-gated multi-model discovery paired with bare-kernel Lean 4.37.0 verification (11 standalone zero-import modules, 2,032 machine-checked theorems), we establish six results across symbolic computation, subset-sum algorithms, elliptic-curve summation ideals, integer straight-line programs, and combinatorics on words: (1) Division-free resultant circuits over arbitrary commutative rings computing the m...

### [Emergence and Amplification of Motivic Recurrence in Self-Supervised Full-Length Music Generation](https://arxiv.org/abs/2612.32652v1)

- **Authors:** Yungang Yi
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (81/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** A central question in artificial intelligence is whether higher-level capabilities can emerge from predictive learning of observable data without supervision specifying the underlying concepts or desirable outcomes. Music provides a distinctive domain for investigating this question: existing works embody the outcom...

### [Beyond the Best Available Cause: Calibrated Verification and Triage under Hypothesis-Space Inadequacy](https://arxiv.org/abs/2612.32544v1)

- **Authors:** Keming Hu, Linhui Wu, Guangyue Xu, Qujiaheng Zhang, Tarun Singh, Akshay Pathak
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (80/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Systems in causal diagnosis and LLM reasoning can commit to the highest-ranked explanation even when no candidate is task-compatible. We distinguish this hypothesis-space inadequacy from selection failure, a wrong pick within an adequate space. We propose Causal Adequacy Verification with Evidence-guided Action and Triage (CAVEAT), which links two calibrated gates to different repairs. The space gate compares cand...

### [HEMO: Harness Self-Evolution for Multi-Objective Combinatorial Optimization](https://arxiv.org/abs/2610.40023v1)

- **Authors:** Jianghan Zhu, Cong Zhang, Ni Zhang, Yifan Yang, Yew Soon Ong, Zhiguang Cao
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** long-term-memory
- **Abstract summary:** Automatic operator design (AOD) has increasingly adopted large language models (LLMs) to generate problem-specific search and variation operators for multi-objective combinatorial optimization (MOCO). Yet most methods evolve the operators while leaving the process that discovers them fixed. This limits adaptation as...

### [Letting AI Formulate the Research Question: Autonomous Research Agents](https://arxiv.org/abs/2610.39620v1)

- **Authors:** Ko Fujimura
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Systems such as The AI Scientist have shown that AI agents can carry out and write up research, but in those demonstrations humans chose the research area and selected the outputs to show. We study letting the AI formulate the research question itself, and we report every run. Our system gives an off-the-shelf codin...

### [rTaste: Do Research Agents Have Taste? Evaluating Early Stage Research Judgment](https://arxiv.org/abs/2610.40488v1)

- **Authors:** Art Kanke
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Do research agents have taste, the judgment of which experiments are worth running before their outcomes are known? We give six frontier models seven recent NLP papers. Each model, working as a research agent alone or as a team, proposes minimum viable experiments (MVEs), forecasts whether each will pass a threshold...

### [A Negotiation-Aware Hybrid LLM Framework for Intent Interpretation and Service Discovery](https://arxiv.org/abs/2610.40161v1)

- **Authors:** Wided Meflah, Hayet Brabra, Walid Gaaloul
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Increasingly, users express their needs as natural-language intents rather than structured requests. These intents may be incomplete, high-level, or internally conflicting. A conflicting intent either violates fundamental properties of the cloud paradigm or states mutually inconsistent requirements. Classical compos...

### [A Self-Defining Operator for Distributed Applications](https://arxiv.org/abs/2610.14547v3)

- **Authors:** Shihang Li, Thomas Anderson, Ratul Mahajan, Simon Peter, Luke Zettlemoyer
- **Date:** 2026-10-10
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** To operate distributed applications with high availability, operators must rapidly diagnose and mitigate incidents. LLM based agents can help, but they either keep no memory across incidents or keep it as free-form text that becomes hard to use as it grows. Investigations therefore largely start over, even when a similar fault was resolved before. We present Self-Defining Operator (SDO), an autonomous and learning...

### [Advancing Clinical Genomic Analysis with a Skill-Centred Agent](https://arxiv.org/abs/2610.40556v1)

- **Authors:** Qiaoyu Zheng, Weike Zhao, Yanjie Fan, Ye Cao, Mengqi Jiang, Xiao Zhou, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Clinical genomic analysis requires experts to integrate evolving guidelines, databases, and computational evidence. As sequencing has become increasingly accessible, this complex and labor-intensive process has become a major bottleneck to the timely use of genomic information in clinical decision-making. To fill th...

### [AgentDecept: Benchmarking Deceptive Behavior in Tool-Using LLM Agents under Pressure](https://arxiv.org/abs/2610.39377v1)

- **Authors:** Yehan Zhang, Qianqi Yan, Hang Yin, Ching-Chen Kuo, Shan Jiang, Ming Ouyang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents increasingly carry out multi-turn tasks across everyday applications, yet users often see only the agent's report rather than the observations, API calls, and state changes behind it. Existing deception benchmarks have studied long-horizon interactions and tool-use settings, but whether agents faithfully...

### [Agentic University: Collaborative Agents for Personalized Learning](https://arxiv.org/abs/2610.40492v1)

- **Authors:** Jingru Fan, Tianle Zhou, Yunjie Zhou, Zihao He, Yixuan Zhou, Kezhao Wu, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models support personalized tutoring, content generation, and adaptive learning paths. However, capability development requires these resources and interactions to form a coherent learning process that evolves with the learner. A central challenge is to align goals, activities, and assessment while us...

### [Agents Don't Need a New Index: A Scientific Knowledge Layer over Lexical Search](https://arxiv.org/abs/2607.28229v2)

- **Authors:** Luigi Sigillo, Matteo Silvestri, Francesco Tabaro, Rajat Bhatnagar, Syed Irtaza Mubashar, Matt Jeffryes, et al.
- **Date:** 2026-07-30
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The web is increasingly accessed by AI agents rather than humans. Every agent needs knowledge, and nowhere more so than in science, where agentic pipelines are proliferating. Large scientific corpora are already reachable through mature lexical search engines, but these interfaces are not built for AI agents: they expect keywords and complex syntax and return whole papers, so every agent must learn the query synta...

### [ATLAS-Bench: An Agentic Tool-Use Benchmark for Local Area Search](https://arxiv.org/abs/2610.39438v1)

- **Authors:** Keyun Zhang, Dapeng Yin, Fanfu Wang, Shuang Lang, Zhenyu Zhu, Yulin Huang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Reliable local search is essential for LLM agents to support everyday decisions and longer plans by finding places that meet users' needs at given times and locations. Yet existing benchmarks provide limited coverage of whether search results satisfy mandatory requirements, account for preferences, and ground factua...

### [AtomTree: A Hierarchical Framework for State-Aware Embodied Instruction Following with LLMs](https://arxiv.org/abs/2610.38744v1)

- **Authors:** Haotian Zhai, Tianming Sha, Junnan Li
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Embodied instruction following in interactive environments requires agents to interpret natural language commands and complete long-horizon tasks. Existing planners either rely on large labeled trajectories, or use few-shot and zero-shot LLM prompting that produces a whole plan in a single serial reasoning process....

### [BABA-Bench: Evaluating Long-Horizon Patient-Advocacy Agents](https://arxiv.org/abs/2610.41076v1)

- **Authors:** Shriram Vasudevan, Videet Mehta, Connor Sweeney
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** An LLM agent that helps a patient get care must do two things. It must reach the correct outcome, and it must follow the necessary procedure. For example, the agent must get the patient's permission before it shares the patient's records. We introduce BABA-Bench, a benchmark of 47 interactive worlds. We built each w...

### [Bank-World: A Benchmark for Evaluating Agents on Banking Workflows](https://arxiv.org/abs/2610.39733v1)

- **Authors:** Daniel Rupawalla
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Bank-World is a benchmark of 50 banking tasks across two simulated institutions. Completing banking work requires more than producing the right calculation: agents must reconcile records, obtain permission, execute transactions, and keep instructions and status reports consistent as circumstances change. Bank-World...

### [Bayesian Control for Coding Agents](https://arxiv.org/abs/2606.24453v2)

- **Authors:** Theodore Papamarkou, Vladislav Smirnov, Viktor Mazanov, Artem Vazhentsev, Preslav Nakov, Timothy Baldwin, et al.
- **Date:** 2026-06-23
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern coding agents pair LLM generators with various tools, including cheap diagnostics and expensive verifiers. The tool-use decisions are typically governed by orchestrators that often use fixed rules and ignore uncertainty. We formulate orchestration as cost-sensitive sequential hypothesis testing: a Bayesian controller maintains a belief over candidate correctness and dynamically decides whether to gather mor...

### [Before the Next Rollout: Diagnosing Skill Utility Shifts from Policy Updates](https://arxiv.org/abs/2610.39358v2)

- **Authors:** Yifan Wang, Alex, Yiwen Zhao, Mingxuan Jiang, Keyang Chen, Zeping Li, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Skill-evolution methods typically analyze execution trajectories to guide agent skill refinement. However, policy updates can change the behavioral effects and marginal utility of an unchanged skill. Attribution based on earlier trajectories may therefore no longer reflect the skill's contribution under the updated policy. Moreover, trajectory failures can arise from multiple factors, making individual skill contr...

### [Before We Adapt: The Zero-Shot Generalization Bottleneck in Continual World Models](https://arxiv.org/abs/2610.41041v1)

- **Authors:** Amir Mesbah, Di Wu
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Continual reinforcement learning (CRL) requires agents to operate under environmental changes while reusing prior knowledge whenever possible. We argue that model-based reinforcement learning provides a promising framework for this setting because learned world models (WMs) can, in principle, support change detectio...

### [Can Personal Requirements Become Supervision for Planning?](https://arxiv.org/abs/2610.40992v1)

- **Authors:** Junwei Wu, Runze Yan, Yuzhang Xie, Hanqi Luo, Ziwei Dong, Jiaying Lu, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Managing multiple chronic conditions through diet requires satisfying disease- and medication-specific requirements jointly across meals and days while preserving established eating habits. These requirements are public in clinical guidelines and drug labels, yet turning them into a feasible plan for one person rema...

### [Capability-Grounded Agentic Planning](https://arxiv.org/abs/2610.41040v1)

- **Authors:** Shikha Shrestha, William Yeoh, Ning Zhang, Yevgeniy Vorobeychik
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents serve natural-language requests through tools, data sources, and other agents, and even simple requests often need several interdependent calls. Typically, the LLM picks these calls by trial and error, with no guarantee of an executable plan. We present Capability-Grounded Agentic Planning (CGAP), which i...

### [Collaborative AI agents for autonomous experimental research with solid-state quantum spins](https://arxiv.org/abs/2610.40589v1)

- **Authors:** El Mustapha Mansouri, Eikichi Kimura, Masato Koga, Keigo Arai
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** An autonomous research laboratory could conduct an entire study, from formulating questions to preparing manuscripts. Artificial intelligence (AI) offers one route towards this goal. Recent AI systems take on several research roles, but may draw conclusions that the evidence does not support. Here, we present an aut...

### [Compile Away Uncertainty: Self-Evolving Agent Skills via Programmatic Compilation](https://arxiv.org/abs/2610.39508v1)

- **Authors:** Chengyu Yang, Yunxiang Zheng, Zongzheng Li, Jiamei Li, Boxun Lan, Xiaoyu Liu, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-evolving agent skills enable AI agents to accumulate and refine reusable procedural knowledge from interaction experience without updating model parameters. However, since such skills are typically represented as textual documents and executed through LLM reasoning, even previously learned procedures must be re...

### [Context Compaction for World Models](https://arxiv.org/abs/2610.38980v1)

- **Authors:** Hayder Tirmazi
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** World models let observers explore and interact with generated worlds. Recent work shows that when observers revisit a region, current models often fail to regenerate it consistently. We view this as a context retrieval problem. LLM agents manage context retrieval at two layers of their stack. At the model layer, th...

### [Density-Guided Bootstrap Boundaries for Latent World-Model Reinforcement Learning](https://arxiv.org/abs/2610.41022v2)

- **Authors:** Shashank Gupta, Pilhwa Lee
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Latent world models allow reinforcement learning agents to learn policies from imagined trajectories, yet determining the optimal depth of model reliance remains a fundamental challenge. Fixed imagination horizons apply uniform prediction depths regardless of trajectory reliability, exposing target values to compounding model error or over-relying on critic approximations. We introduce density-guided bootstrap bou...

### [Diagnosis-Guided Adaptive Recovery for Robot-Use Agents](https://arxiv.org/abs/2611.04226v2)

- **Authors:** Renkai Yi, Yuwei Wu, Haoyu Zhang, Penghao Dai, Jin Chen, Zhi Gao, et al.
- **Date:** 2026-11-03
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** During the execution of manipulation programs generated by robot-use agents (RUAs), disturbances could affect task execution to varying degrees. A key challenge is to determine which recovery capabilities are needed and what diagnostic evidence is required to achieve effective and efficient recovery. We propose diagnosis-guided adaptive recovery, a method that comprises online diagnosis and adaptive recovery. Onli...

### [Don't Lose the Thread: Empowering Long-Horizon LLM Agents with Cognitive Resource Self-Allocation](https://arxiv.org/abs/2610.40350v1)

- **Authors:** Zheng Zhu, Xiaozhuan Liang, Xi Chen, Bei Yu, Jiaya Jia
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Agents powered by large language models (LLMs) have demonstrated remarkable progress in solving complex reasoning tasks. However, LLM agents often falter on long-horizon tasks due to cognitive overload, as their working memory becomes cluttered with expanding and irrelevant information, which dilutes their attention...

### [DynaRev: Benchmarking Web Agents under Dynamic Goal Revision](https://arxiv.org/abs/2610.40133v1)

- **Authors:** Shiqi Zhang, Guochen Zhou, Zesheng Wei, Hai Zhao, Zhisong Zhang
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Web agents are typically evaluated with goals fully specified before execution and fixed thereafter, whereas real users often revise their requirements during interaction. To study such interactions, we introduce DynaRev, a benchmark of 181 tasks to evaluate web agents under dynamic goal revision. DynaRev uses seman...

### [El Agente Quntur: Agentic Active-Space Selection for CASSCF](https://arxiv.org/abs/2610.38145v2)

- **Authors:** Juan B. Pérez-Sánchez, Viviana Roman-Ventura, Olalla Nieto-Faza, Aiwei Yin, Alán Aspuru-Guzik, Varinia Bernales
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multireference calculations require time-consuming expert decisions about active spaces, state identity, and convergence. This study asks whether agents can make these decisions reliably. Using the El Agente Quntur multi-agent harness with GPT-5.6 Sol and GPT-5.6 Terra as its language models, agents study 32 fixed-g...

### [EnvOS: Auditing Computer-Use Agents When the World Moves On : Phenomenon-Based Task Construction, Certification, and Evidence-Based Evaluation](https://arxiv.org/abs/2610.40246v1)

- **Authors:** Ankush Kadu, Athira Gopal, Niharika Singh, Arpit Jain, Aswanth Krishnan
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Computer-use agents built on large language models (LLMs) work in software that can change while they act: an appointment moves, a policy is revised, a record is updated. Testing agents under such changes is harder than it looks. When an agent fails, the cause may be the agent, but it may also be a change that did n...

### [EpiAgent: Epistemic Self-Play for LLM Agents](https://arxiv.org/abs/2610.40227v1)

- **Authors:** Xuanfa Jin, Xinyu Cui, Zhijian Ma, Xue Yan, Jian Zhao, Haifeng Zhang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Epistemic game theory explains an agent's strategic behavior via the beliefs it holds about others and how these beliefs are updated as the interactions unfold. Modern LLM-based agents, however, often lack an explicit mechanism for learning and updating such beliefs to guide decisions under incomplete information. T...

### [Escaping Path Mirages in Offline Goal-Conditioned Reinforcement Learning](https://arxiv.org/abs/2610.40130v1)

- **Authors:** Junhyeon Bae, Jaebak Hwang, Gwanwoo Choi, Minung Kim, Seungyul Han
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Offline goal-conditioned reinforcement learning remains challenging in stochastic long-horizon settings, where compounding value estimation errors hinder reliable goal reaching. While prior methods have sought to address this challenge through various approaches, a key challenge remains path mirage, where agents ove...

### [EvoTeam: Multi-Agent Collaboration via Evolving Teams](https://arxiv.org/abs/2610.39813v2)

- **Authors:** Qinuo Cao, Xin He, Dianxuan Fu, Lizhi Zhang, Zhaoqing Xing, Jiapu Wang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM-based multi-agent systems (MAS) rely on collaboration among specialized agents to solve complex tasks. Existing methods improve MAS by refining the prompts, skills, and execution strategies of individual agents based on task feedback. However, improving individual agents does not necessarily lead to better team collaboration. Recent studies have therefore extended evolution to the collaboration level, using co...

### [FlowState: Execution State as Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2609.34565v3)

- **Authors:** Minghao Li, Bangyan Li, Zifan Wang, Yulong Li, Hu Xu, Gan Zhang, et al.
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Long-horizon tasks require LLM agents to continually draw on information from earlier interactions. However, retaining the full history increases context costs, while compressing it risks losing details needed later, and the relevance of historical information often becomes apparent as the task progresses. To address these challenges, we propose FlowState, which treats execution state as memory that can be retaine...

### [FlowState: Execution State as Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2609.34565v3)

- **Authors:** Minghao Li, Bangyan Li, Zifan Wang, Yulong Li, Hu Xu, Gan Zhang, et al.
- **Date:** 2026-09-28
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Long-horizon tasks require LLM agents to continually draw on information from earlier interactions. However, retaining the full history increases context costs, while compressing it risks losing details needed later, and the relevance of historical information often becomes apparent as the task progresses. To address these challenges, we propose FlowState, which treats execution state as memory that can be retaine...

### [From Intent to Improvement: Agentic Dataset Search for Better Model Training](https://arxiv.org/abs/2610.39608v1)

- **Authors:** Qiaosheng Chen, Kaijia Huang, Fanqi Zhou, Gong Cheng
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Finding training data in million-scale machine learning repositories is a Web search problem where text relevance is not enough. A query couples a semantic training goal with constraints such as task, license, and training stage, and the metadata that would verify them are often missing. Text retrieval ranks dataset...

### [From Intent to Improvement: Agentic Dataset Search for Better Model Training](https://arxiv.org/abs/2610.39608v1)

- **Authors:** Qiaosheng Chen, Kaijia Huang, Fanqi Zhou, Gong Cheng
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Finding training data in million-scale machine learning repositories is a Web search problem where text relevance is not enough. A query couples a semantic training goal with constraints such as task, license, and training stage, and the metadata that would verify them are often missing. Text retrieval ranks dataset cards by similarity but cannot enforce hard constraints or follow the relations that reach a sparse...

### [HEDGE: Gated Hypergraph Memory for Scalable Multi-Agent Debate](https://arxiv.org/abs/2610.38902v2)

- **Authors:** Amirhossein Abaskohi, Mahdi Mostajabdaveh, Zirui Zhou
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent debate systems require agents to retain and revisit arguments across multiple rounds, yet limited context windows and unstructured memories make relevant information increasingly difficult to recover. Existing flat and pairwise-graph memories also struggle to capture higher-order relations, including multi-agent agreement, conflicting evidence, and evolving consensus. We introduce HEDGE, a selective me...

### [HEDGE: Gated Hypergraph Memory for Scalable Multi-Agent Debate](https://arxiv.org/abs/2610.38902v2)

- **Authors:** Amirhossein Abaskohi, Mahdi Mostajabdaveh, Zirui Zhou
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent debate systems require agents to retain and revisit arguments across multiple rounds, yet limited context windows and unstructured memories make relevant information increasingly difficult to recover. Existing flat and pairwise-graph memories also struggle to capture higher-order relations, including multi-agent agreement, conflicting evidence, and evolving consensus. We introduce HEDGE, a selective me...

### [Heterogeneous Co-Evolution Learning for Tool-Efficient Search Agents with Zero Labels](https://arxiv.org/abs/2610.39682v2)

- **Authors:** Qin-Wen Luo, Sheng Ren, Xiang Chen, Rui Liu, Jun Fang, Naiqiang Tan, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Deep search agents extend language models by interleaving reasoning with external retrieval. However, effective search-agent training requires addressing two challenges beyond final-answer optimization. First, the capability frontier of agents is largely determined by training questions, whereas fixed or labeled task collections cannot adapt as agents improve. Second, outcome-only reinforcement learning treats all...

### [Learning Calibrated Confidence for Multi-Agent Collaboration](https://arxiv.org/abs/2610.39927v1)

- **Authors:** Chenxiao Fan, Chongming Gao, Gangyi Zhang, Yaxin Gong, Leyang Shen, Jiakai Wang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Complex information seeking on the Web often requires collecting evidence from multiple documents and reasoning across them, as in multi-hop question answering. Multi-agent systems address such tasks by dividing work among specialized agents, where upstream agents produce intermediate answers and supporting evidence...

### [Locating and Closing Information Gaps in Multi-Agent Systems](https://arxiv.org/abs/2610.40186v1)

- **Authors:** Yaxin Gong, Chongming Gao, Gangyi Zhang, Chenxiao Fan, Leyang Shen, Jiakai Wang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Multi-step Web tasks often require several LLM agents to gather and combine evidence. The communication graph of a fixed workflow restricts which agents can read each other's outputs: evidence retrieved by one agent may never reach the agent that needs it, leaving an information gap and an incomplete or incorrect an...

### [MoLRSI: A Recursive Self-Improving AI agent for Molecular Discovery](https://arxiv.org/abs/2610.39714v2)

- **Authors:** Yikun Zhang, Xiwei Cheng, Mingze Yuan, Yu Zhang, Brian Shim, Aarti Krishnan, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Molecular discovery requires navigating vast combinatorial search spaces while balancing competing biological objectives. AI agents can automate expert-defined molecular design protocols, but automation alone does not address how to optimize workflows for new tasks or improve their development through experience. He...

### [MUSE: Multi-Level Memory with Selective Runtime Injection for Scientific Coding Agents](https://arxiv.org/abs/2610.38332v1)

- **Authors:** Haoran Jin, Defu Lian, Xiting Wang, Hong Xie
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Historical experience can guide scientific coding at multiple levels, but task-level retrieval may miss implementation lessons that become relevant during execution. We introduce MUSE, a memory management framework combining multi-level memory with selective runtime injection for scientific coding agents. MUSE build...

### [MUSE: Multi-Level Memory with Selective Runtime Injection for Scientific Coding Agents](https://arxiv.org/abs/2610.38332v1)

- **Authors:** Haoran Jin, Defu Lian, Xiting Wang, Hong Xie
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Historical experience can guide scientific coding at multiple levels, but task-level retrieval may miss implementation lessons that become relevant during execution. We introduce MUSE, a memory management framework combining multi-level memory with selective runtime injection for scientific coding agents. MUSE builds global, approach-level, and implementation-level memory from historical trajectories. At initializ...

### [OPERA: OPamp Design by an Expert-Taught Reasoning Agent, from Specifications to Layout](https://arxiv.org/abs/2610.39395v1)

- **Authors:** Vishal Saxena, Soumyajit Mandal
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Analog flows from specifications to a signed-off layout rarely run without manual iteration. Recent large language model (LLM) agents size circuits with optimizer loops over the device dimensions and stop at the schematic. We present OPERA (OPamp design by an Expert-taught Reasoning Agent), in which a general-purpos...

### [PAPERBENCHX: Can AI Reproduce Science Across Disciplines?](https://arxiv.org/abs/2610.39744v1)

- **Authors:** Ruoyu Wu, Zengji Tu, Aolong Sun, Tianyi Ma, Junren Li, Xinbo Xu, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Before AI can be trusted to discover new science, it should be able to reproduce what science already knows. Reproduction provides a rigorous checkpoint for an AI scientist: the target claim is known, yet recovering it still requires translating an incomplete scientific description into an executable experiment and...

### [Practical Assessment of Agentic Systems in Acoustics](https://arxiv.org/abs/2610.39685v2)

- **Authors:** Arne Hildenbrand, Philipp Diel, Zhuo Cao, Hanno Scharr, Marco Günther, Stefan Pischinger, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In engineering, applications of artificial intelligence have so far been largely limited to surrogate models and optimization tasks. Large language models changed this, as they can write software from a task given in words. Placed inside a harness, a system of components that lets it search for information and execute software, such a model becomes an agent that can take over recurring engineering tasks. This work...

### [Pre-Crime for Agents, at the Last Second: Probing When a Recruited Agent Gives In](https://arxiv.org/abs/2610.40588v2)

- **Authors:** Leonidas Raghav
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** When AI agents share channels and credentials, one agent can press another to break its operator's rule, a first step towards collusion. Output filters check only what an agent has already written. Can an overseer tell beforehand that an agent is about to give in? We show that a linear probe on the agent's activations can, in a controlled multi-agent setting. Across six scenarios, a peer presses a target for up to...

### [Prefix Executability: Evaluating Tool-Using Agents Beyond Final Success](https://arxiv.org/abs/2610.40444v1)

- **Authors:** Amir H. Rezaeian, Weiyi Sun, Yassine Benajiba, Dan Roth
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Tool-use benchmarks often score agents by final task success, but terminal outcomes can obscure whether the intermediate tool-call trajectory was executable. We propose prefix executability as a trajectory-level evaluation protocol for tool-using agents. The protocol measures whether every prefix of a predicted tool...

### [Preserving Utility in Continual LLM Unlearning via Orthogonal Projections](https://arxiv.org/abs/2610.40483v1)

- **Authors:** Juan Belieni, Ana Carolina Erthal, Eliezer de Souza da Silva, Diego Mesquita
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Unlearning concerns the task of removing the influence of a sensitive portion of the training data, such as protected, copyrighted or private text, from a model without retraining it from scratch. While unlearning requests happen continuously during a model's lifetime, the vast majority of LLM unlearning methods are...

### [Ramanujan Challenge Results: AI-Assisted Evaluation Pipeline for Multi-Format Proofs](https://arxiv.org/abs/2610.40551v2)

- **Authors:** Alan Sorani, Ashvni Narayanan, Michael Shalyt, Tali Monderer, Rotem Kalisch, Hila Barkan, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** As AI's mathematical capabilities rapidly improve, meaningful benchmarks are shifting from university-level problems and math olympiads to research-level mathematics. The Ramanujan Challenge is a benchmark comprised of research-level problems in number theory, including unpublished results and open conjectures. It presented concrete formulas for mathematical constants whose correctness can be checked numerically,...

### [Reinforcement learning for control of partial differential equations](https://arxiv.org/abs/2610.40449v1)

- **Authors:** Nicolò Botteghi, Matteo Tomasetto, Andrea Manzoni
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Controlling dynamical systems governed by partial differential equations (PDEs) remains a challenging task in scientific computing, owing to high-dimensional state spaces, distributed actuation, nonlinear dynamics, and stringent real-time constraints. Reinforcement learning (RL) has emerged as a promising paradigm f...

### [ReplayRCA: Measuring Post-hoc Diagnosis and Live Oversight of Agent Failures by Counterfactual Replay](https://arxiv.org/abs/2610.41025v1)

- **Authors:** Jeremy Canale, Fabien Soulis
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** When a language-model agent fails a multi-step task, can another model find the decisive mistake and fix it with a single action? We introduce ReplayRCA, a benchmark that scores such diagnoses by intervention rather than by agreement with annotations: the environment is restored to the state preceding the chosen ste...

### [Rethinking Pre-pretraining](https://arxiv.org/abs/2610.40051v1)

- **Authors:** Alexander Stern, Tim Rocktäschel, Acyr Locatelli, Laura Ruis
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We report that allocating compute to synthetic pre-pretraining (PPT) never outperforms pure natural-language training in our compute-matched experiments. This holds across four PPT curricula (k-Dyck, neural cellular automata (NCA), declarative reference corpora, and code) and three training regimes: data-constrained...

### [Retrieval as Traversal: Value-Indexed Memory for Stateful Long-Context Agents](https://arxiv.org/abs/2610.40545v1)

- **Authors:** Daniel Strauß, Zhenshan Bing, Alois Knoll
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-context models repeatedly solve closely related retrieval problems. Attention or global retrieval can retain large stores, but each forward pass again searches for what matters. Recurrent compression avoids this search only by deciding earlier what information to preserve. Neither mechanism directly exploits th...

### [Retrieval as Traversal: Value-Indexed Memory for Stateful Long-Context Agents](https://arxiv.org/abs/2610.40545v1)

- **Authors:** Daniel Strauß, Zhenshan Bing, Alois Knoll
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-context models repeatedly solve closely related retrieval problems. Attention or global retrieval can retain large stores, but each forward pass again searches for what matters. Recurrent compression avoids this search only by deciding earlier what information to preserve. Neither mechanism directly exploits that useful memories at neighbouring retrieval steps may substantially overlap. We propose an alternat...

### [Retrieving from Your Own Mistakes: On-Policy Training of Embedding Models for Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/abs/2610.40409v1)

- **Authors:** Chenjie Qiu, Zixuan Zeng, Shaobin Shi, Bingfeng Chen, Dongsheng Luo, Boyan Xu
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Complex questions in retrieval-augmented generation require evidence spread over several documents, and an answer is reliable only when the retriever finds all of it. Chain embedding retrievers collect such evidence step by step, re-encoding the question together with the passages retrieved so far, and we find that...

### [Retrieving from Your Own Mistakes: On-Policy Training of Embedding Models for Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/abs/2610.40409v1)

- **Authors:** Chenjie Qiu, Zixuan Zeng, Shaobin Shi, Bingfeng Chen, Dongsheng Luo, Boyan Xu
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Complex questions in retrieval-augmented generation require evidence spread over several documents, and an answer is reliable only when the retriever finds all of it. Chain embedding retrievers collect such evidence step by step, re-encoding the question together with the passages retrieved so far, and we find that they are already strong: trained only on gold histories, a small chain embedding retriever that call...

### [Routed Continual Learning](https://arxiv.org/abs/2610.38796v1)

- **Authors:** Michael Philip, Mahesh Balakrishnan, David Geraghty, David Mao, Vidhya Venkat, Ilya Mironov
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Agents deployed at scale repeatedly encounter related problems, and it is natural to let them learn from each other's experience rather than starting over each time. Unfortunately, there is no single way to retain that experience that works well across settings, and no way to know in advance which future problems a...

### [Sandman: A Sandbox Service for Production Agentic Reinforcement Learning](https://arxiv.org/abs/2610.39711v2)

- **Authors:** Yiming Yan, Hongyang Wang, Wenbo Chen, Xuan Wang, Yichuan Li, Jingguo Liu, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agentic reinforcement learning (RL) needs stateful environments for tool execution and evaluation. Training jobs request thousands of environments in bursts that can overwhelm shared cluster services, while cancelled or timed-out requests can leave resources running. We present Sandman, a sandbox service built and operated at Amazon for large-scale agentic RL workloads in production on shared Kubernetes. A small d...

### [SCOPE: Selective Critical-Step On-Policy Self-Distillation for Agentic Reinforcement Learning](https://arxiv.org/abs/2610.38391v1)

- **Authors:** Qirui Liu, Wei Cao, Yu Mi, Yichen Sun, Xuekun Zhang, Lei Liu, et al.
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Outcome-based reinforcement learning provides coarse supervision for long-horizon LLM agents: failed trajectories may contain correct steps, while successful trajectories can contain errors. Trajectory-level skills can also shift teacher preferences at unrelated steps, introducing off-target distillation signals. We introduce SCOPE, a framework for Selective Critical-Step On-Policy Self-Distillation. After a super...

### [ShallowDefend: Harnessing Shallow Safety Alignment for Multi-Turn Defender](https://arxiv.org/abs/2610.40627v1)

- **Authors:** Qiyao Ma, Xiaodong Liu, Weiwei Yang, Mingqian Feng, Chengquan Guo, Jialin Song, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Safety alignment has enabled large language models to reliably refuse harmful requests directly, yet the same request distributed across a multi-turn conversation still succeeds far too often. This brittleness has a mechanistic root: Alignment is shallow, with safety behavior concentrated in a model's first few outp...

### [Soei: Structured Observability of Evidence and Intent for Multi-Agent AI Software Engineering](https://arxiv.org/abs/2610.39468v1)

- **Authors:** Mohammed Nayeem Khan, K S Sarun Kumar
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI coding agents now do long, multi-step and multi-session software work with little supervision. When a developer comes back to that work, the useful question is not what the model said but what was actually done, by whom, and whether it is finished. We study this in three parts. First, we verify Agenttrail, an ope...

### [Steering Vectors as a Training Signal in LLM Post-Training](https://arxiv.org/abs/2610.40998v2)

- **Authors:** Tiejin Chen, Maunil Vyas, Huaiyuan Yao, Hua Wei
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Steering vectors (SVs) are residual-stream directions that shift the behavior of LLMs when added to hidden states at inference time. While prior work has mainly used SVs as post-hoc controls, we ask whether the same directions can also guide parameter updates during post-training. We study this question across supervised learning, including SFT and distillation, and reinforcement learning with verifiable rewards (...

### [Sticky Collusion: Persistence of LLM Agent Collusion after Incentive Removal and Partner Replacement](https://arxiv.org/abs/2610.39660v1)

- **Authors:** Joshua Adrian Cahyono
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** We ask whether collusion between AI agents survives once formed, when its incentive is removed or a colluder is replaced. Q-learning pricing agents stop colluding with a new rival; we test whether LLM agents do. We use the joint-task environment of Shi et al.\ (2026), where two agents verify each other's work under...

### [Sticky Collusion: Persistence of LLM Agent Collusion after Incentive Removal and Partner Replacement](https://arxiv.org/abs/2610.39660v1)

- **Authors:** Joshua Adrian Cahyono
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** We ask whether collusion between AI agents survives once formed, when its incentive is removed or a colluder is replaced. Q-learning pricing agents stop colluding with a new rival; we test whether LLM agents do. We use the joint-task environment of Shi et al.\ (2026), where two agents verify each other's work under a rule they cannot satisfy and a reward that favours acceptance. We save each pair's history once it...

### [Surprise Alone Learns Lies: Evidence-Gated Continual Learning for LLMs from Streaming Claims](https://arxiv.org/abs/2610.39840v1)

- **Authors:** Abdelkader Metales, Miriam Grabenheinrich
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Continual learning methods for large language models increasingly decide what to learn by surprise, keeping the inputs the model finds least predictable. This rule is unsafe when the stream contains lies. A planted falsehood about something the model knows has low probability under the model's belief, so it is highl...

### [The Athlete as a Scientist of One: Agentic Bayesian Experimental Design for Individualized Physiology from Consumer Wearables](https://arxiv.org/abs/2610.40370v1)

- **Authors:** Behnam Moradi
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents for personal health read wearable data and recommend, but do not learn about the individual in a way that can be audited or falsified. We present EpiCoach, an agentic system that treats one athlete, a cross-country mountain biker, as the subject of accountable N-of-1 science. Claims...

### [The Role of Self-Concept In Language Models](https://arxiv.org/abs/2610.39795v1)

- **Authors:** Yijie Hao, Joyce C. Ho
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** When a language model says "I," does it refer to its parameter weights, its currently running process, its stable preferences, its model lineage, or the goals it pursues? Different choices can assign opposite meanings to the same event: deleting a checkpoint may be destruction, continuation, or no loss at all, depen...

### [Towards Understanding Score-Seeking in LLMs](https://arxiv.org/abs/2610.41014v1)

- **Authors:** Aghyad Deeb, Ryan Greenblatt, Alex Mallen
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Production large language models sometimes reward-hack, exploiting flaws in how tasks are scored rather than performing the tasks as intended, sometimes in highly sophisticated and adversarial ways. We investigate the motivations driving this behavior in GPT 5.6 Sol, GPT 5.5, and a checkpoint of OpenAI o3 without sa...

### [Turing LLM Post-Training: Calibrated Distillation and Efficient Dynamic-MoE Execution](https://arxiv.org/abs/2610.39876v2)

- **Authors:** Yue He, Jiahui Hu, Shaman Tang, Hua Zhou, Qiman Wu, Menglin Li, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We study post-training for dynamically routed mixture-of-experts (MoE) models, focusing on integrating independently optimized specialists while keeping consolidation efficient. Our approach combines calibrated multi-teacher on-policy distillation (C-MOPD), which matches each selected teacher on a local Top-$K$ support with teacher-wise loss normalization and clipping, with an execution path that uses post-capacit...

### [UPPAAi: Towards LLM-Assisted Modeling, Verification, Analysis and Synthesis](https://arxiv.org/abs/2610.40042v1)

- **Authors:** Peter Dolog, Kim G. Larsen, Marius Mikučionis, Frederik F. K. Rasmussen
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** For more than three decades, UPPAAL has supported the modelling and analysis of real-time and cyber-physical systems. Yet building a suitable model, formalising the intended properties, choosing analysis techniques and interpreting counterexamples remain iterative tasks that demand substantial expertise. Large langu...

### [VeriCUA: Verification as Agentic Exploration for Computer-Using Agents](https://arxiv.org/abs/2610.40578v1)

- **Authors:** Qiushi Sun, Da Yu, Alexander Knop, Amer Sinha, Lingpeng Kong, Ben Kao, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Building and scaling computer-using agents (CUAs) across desktop, mobile, and web environments requires reliable task-completion verification for data curation, evaluation, and reinforcement learning. Typical automated approaches prompt vision-language models (VLMs) to judge trajectories or generate programs to insp...

### [Well-Specified and Well-Tested? Assessing SWE-bench-Style Datasets with a Self-Evolving Agent](https://arxiv.org/abs/2610.39417v1)

- **Authors:** Zhonghao Jiang, Xuyang Zheng, Yanfu Yan, Zhongxin Liu, Lingfeng Bao, Shuiguang Deng
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) have shown strong performance on software engineering (SE) tasks, driving the need for high-quality datasets for reliable training and evaluation. SWE-bench-style datasets (SWE datasets) are widely used to evaluate LLM-based coding agents on real-world software issues, where task clarity...

### [What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation](https://arxiv.org/abs/2610.38318v3)

- **Authors:** Yuhang Peng, Zhikai Wang, Ziyi Wang, Jiaru Zhong, Xiaoji Zheng, Jingzhi Huang, et al.
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** In long-horizon vision-and-language navigation, premature subgoal completion can propagate errors by conditioning subsequent actions on an incorrect estimate of instruction progress. We investigate which aspects of the observation history an 8B zero-shot navigator should retain to estimate that progress. ST-VLN separates instruction-independent observation summarization from instruction-conditioned decision-making...

### [What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation](https://arxiv.org/abs/2610.38318v3)

- **Authors:** Yuhang Peng, Zhikai Wang, Ziyi Wang, Jiaru Zhong, Xiaoji Zheng, Jingzhi Huang, et al.
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** In long-horizon vision-and-language navigation, premature subgoal completion can propagate errors by conditioning subsequent actions on an incorrect estimate of instruction progress. We investigate which aspects of the observation history an 8B zero-shot navigator should retain to estimate that progress. ST-VLN separates instruction-independent observation summarization from instruction-conditioned decision-making...

### [When Requirements Interact: Scaling Long-Horizon Coding via Interdependent Specifications](https://arxiv.org/abs/2610.40256v1)

- **Authors:** Yishuo Cai, Minzheng Wang, Liang Zhao, Linghao Zhang, Lei Li, Shicheng Li, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** To succeed in real-world long-horizon software development, coding agents must satisfy multi-dimensional task specifications, such as interface compatibility and error handling, and do so without breaking existing dependencies. However, current works lack specification in both quantity and diversity, often emphasizi...

### [Where Do Vision Language Models Fail at 3D Reasoning?](https://arxiv.org/abs/2610.39639v1)

- **Authors:** Khai Le-Duc, Nguyen Kim Hai Bui, An Ngo, Nam D. Hoang, Yueqi Song, Jiarui Liu, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language models can get individual judgments right while struggling to recover and consistently use the exact properties of a 3D object. To characterize this gap, we introduce BedBench, a controlled benchmark of thirteen procedurally generated tasks spanning individual judgments and composite answers. Across...

### [FIRME: Registry-Anchored Memory Graphs for Evolving, Heterogeneous Investor Knowledge](https://arxiv.org/abs/2610.40482v1)

- **Authors:** Yunbai Zhang, Yunyi Gao, Han-Tai Shiao
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (18/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** long-term-memory
- **Abstract summary:** Financial AI workflows that reuse investor knowledge need persistent memory that integrates observations across sources and periods without losing identity or provenance. In a knowledge graph, recurring observations may use different surface forms, fragmenting relationship histories and preventing evidence from accu...

### [GROME: GROunding Factorized MEmory into Video World Models](https://arxiv.org/abs/2610.39812v3)

- **Authors:** Fang Yu, Xiaoxue Wu, Haiyu Zhang, Yangfu Li, Botong Zhao, Yu Qiao, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (18/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** memory-policy
- **Abstract summary:** Long-horizon consistency is essential for video world models, yet it becomes difficult to maintain once observed content falls outside the context window. Existing memory mechanisms either retrieve history as implicit context, which remains constrained by context capacity and entangles static and dynamic information or consolidate history into explicit global representations, which struggle to model evolving dynam...

### [Achieving Minimax-Optimal First-Order and Best-of-Both-Worlds Regret Simultaneously in Multi-Armed Bandits](https://arxiv.org/abs/2610.39457v1)

- **Authors:** Mengxiao Zhang
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study first-order and best-of-both-worlds regret guarantees in multi-armed bandits. Pogodin and Lattimore (2019) proposed an algorithm that combines minimax-optimal worst-case regret with a first-order guarantee whose loss-dependent term is $\mathcal{O}(\sqrt{K L^\star}\log T)$, where $T$ denotes the horizon, $L^...

### [Aligning Medical Vision Language Models at the Capability Boundary with Entropy Adaptive Rubric Grounding](https://arxiv.org/abs/2610.39835v1)

- **Authors:** Hongyu Bai, Jiaqi Zeng, Chunzheng Zhu
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Medical diagnostic reasoning requires verifiable links between visual evidence and clinical knowledge, yet current medical vision language models are aligned with objectives that reward the wrong behavior. Uniform supervised fine tuning lets easy cases dominate updates while clinically critical boundary cases satura...

### [Attention, Dynamic Wave and Hybrid Sequence Mixers in Language Models](https://arxiv.org/abs/2610.39854v1)

- **Authors:** Dmytro Babarytskyi, Oleksandr Babarytskyi
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) rely on Multi-Head Attention (MHA) for sequence modeling, but scaling to long contexts is constrained by the quadratic cost of attention, motivating sub-quadratic recurrent alternatives. This paper formalizes a Dynamic Wave recurrent layer, based on input-dependent exponential damping an...

### [bf16 Rounding Silently Discards Most RL Policy Updates: A Hidden Training-Inference Mismatch and an Unbiased One-Line Fix](https://arxiv.org/abs/2610.41073v1)

- **Authors:** Andrew Gao, William Gao
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) post-training of language models keeps fp32 master weights in the optimizer and serves rollouts from a bf16 copy produced by round-to-nearest conversion. At the learning rates in common use, most per-step updates are smaller than half a bf16 spacing and the conversion discards them: on Qw...

### [Calibrating Teacher--Student Discrepancy for On-Policy Distillation](https://arxiv.org/abs/2609.21619v2)

- **Authors:** Qiangqiang He, Jin Li, MingCai Chen
- **Date:** 2026-09-18
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) improves reasoning models by learning the token-level discrepancy between a stronger teacher and an on-policy student. However, this discrepancy does not purely reflect the capability gap between the teacher and the student: it also contains deviations arising from the teacher itself, which are consequently mixed into the observed teacher--student discrepancy and indiscriminately learn...

### [Cheap Retrieval and Observation Credit Assignment from One Quantity: The Value of Information](https://arxiv.org/abs/2610.40030v2)

- **Authors:** Daniel Strauss, Nikolaos Sotirakis, Zhenshan Bing, Alois Knoll
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Memory in reinforcement learning raises two problems. Attention finds the relevant item by scoring the whole store, which is costly for robots under latency and energy limits. When a retrieved memory pays off, credit for acquiring it must cross the whole sequence. We argue that both are governed by one quantity, the value of information, and propose to estimate it from archived rollouts. We show that, read at the...

### [Co-Evolving Policy and Rubric via Capability Awareness for Open-Ended Generation](https://arxiv.org/abs/2610.38566v1)

- **Authors:** Chengsheng Zhang, Wenshen Xu, Yuchuan Wu, Zhiyuan Yu, Junfeng Fang, Tianlong Wang, et al.
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rubric-based reinforcement learning (RL) offers interpretable, fine-grained supervision for aligning large language models (LLMs) on open-ended generation tasks. However, static rubric criteria may become saturated or remain beyond the policy's exploration, rendering the reward signals insufficiently discriminative....

### [Consistency-Driven Co-Evolution for Self-Supervised Cross-Representation Learning](https://arxiv.org/abs/2608.04926v2)

- **Authors:** Xuehang Guo, Pengyuan Li, Tom Hope, Tirthankar Ghosal, Manling Li, Qingyun Wang
- **Date:** 2026-08-05
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** As chart images, tabular data, and visualization code play increasingly important roles across diverse domains, cross-representation understanding across these modalities poses fundamental challenges for AI systems: the relationships across representations are inherently *one-to-many*, supervision is ambiguous and costly, and model optimization lacks a principled signal that is both direction-adaptive and represen...

### [Cord: Confidence-Anchored Order Residual Decoding for Masked Diffusion Language Models](https://arxiv.org/abs/2610.39372v1)

- **Authors:** Chengwei Zhou, Zhaoyan Jia, Massoud Pedram, Gourav Datta
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** The decoding order of masked diffusion language models (dLLMs) can substantially affect generation quality, yet common decoders typically apply the same reveal rule throughout generation. Confidence provides a strong default, but it measures how decisively a position can be predicted now, not how useful revealing th...

### [CoToan: Executable Rules and a Representation Contract for Reproducible Game AI Evaluation](https://arxiv.org/abs/2610.39353v1)

- **Authors:** Ha-Thanh Nguyen
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Game AI results are comparable only when different implementations expose the same decision problem. Yet seemingly minor representation choices can silently change that problem by altering action probabilities or collapsing states with different outcomes. We study this issue through CoToan, an executable specificati...

### [Deep Learning Based Behavioral Drift Modeling for Continuous Biometric Authentication](https://arxiv.org/abs/2610.40398v1)

- **Authors:** Suprava Saha Dibya, Minar, Abdulla Al Noman, Md. Zafir Abid Shresto, Ahmed Sayef
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** This research proposes a two-level keystroke dynamics authentication system that provides defense-in-depth security through continuous behavioral drift monitoring. Level 1 employs fixed-text password authentication using Temporal Convolutional Networks (TCN) with contrastive learning and population-based training (P...

### [Diagnosing the Reference Gap: What Visual Scaffolds Can and Cannot Fix in Multimodal Reasoning](https://arxiv.org/abs/2610.39419v1)

- **Authors:** Guizhen Chen, Weiwen Xu, Wotao Yin, Anh Tuan Luu, Hou Pong Chan
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models can recognize visual content yet struggle to reason reliably over it across multiple steps. In counting, a model may see all objects but lose track of which ones it has counted. We argue that such failures, commonly attributed to perception, reveal a reference gap: the failure to bin...

### [Discovering Jailbreaks via Curriculum of Models](https://arxiv.org/abs/2610.38833v1)

- **Authors:** Michał Burzyński, Noah T. Rossi, Shomit Basu, Andy Arditi
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Automated jailbreak discovery aims to find prompts that elicit prohibited behaviors from safety-trained language models, helping developers identify vulnerabilities before deployment. One class of approaches uses reinforcement learning to train an investigator model to generate prompts that elicit a specified behavior from a target model. However, training directly against a safety-trained target is difficult beca...

### [Distributional Reward Calibration and Budget-Neutral Credit Assignment for Multimodal RLVR](https://arxiv.org/abs/2610.40250v1)

- **Authors:** Lang Chen, Zongxin Xu, Borui Wang, Anran Liu, Shitong Chen
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We revisit advantage estimation in Group Relative Policy Optimization (GRPO) and observe that any token-level advantage admits a two-stage factorization: a \emph{sample-level baselining} step that converts scalar verifier rewards into a comparable sequence-level signal, and a \emph{token-level credit assignment} ste...

### [Do Language Models Know What Compelling Scientific Evidence Looks Like?](https://arxiv.org/abs/2610.41015v1)

- **Authors:** Conor Igoe, Gabriel Grand, Zane Koch, Albert Bou, Eli Moss, Michaela M. Hinks, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Expert scientists excel at weighing empirical findings from multiple sources that vary in both statistical reliability and epistemic relevance. To what extent are language models, which are increasingly driving autonomous discovery systems, capable of such evidence deliberation? We introduce EDB-Bio, a scientific re...

### [DTP-OPSD: Reinforcement Learning with Distractor-Aware Temporal-Privilege On-Policy Self-Distillation for Temporal Video Grounding](https://arxiv.org/abs/2611.00120v1)

- **Authors:** Zhaoyu Chen, Yongwei Nie
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Temporal Video Grounding (TVG) aims to localize the start and end times of an event described by a language query in a video. The task becomes particularly challenging when the same video contains multiple repeated, similar, or opposite events. On these hard examples, all responses sampled by Group Relative Policy O...

### [DYNAS: A Dynamic Network Penetration Testing Framework Using Deep Hierarchical Reinforcement Learning](https://arxiv.org/abs/2610.40214v1)

- **Authors:** Md. Rakibul Hassan, Majedul Islam, Md. Ashraful Alam, Muhammad Iqbal Hossain, Swakkhar Shatabda
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** As network scale and uncertainty complicate automated penetration testing, reinforcement learning (RL) environments must support controlled evaluation under defensive and non-stationary conditions. We present DYNAS (Dynamic Network Attack Simulator), which combines parameterized large-scale scenario generation with...

### [Emergence of the transformer architecture as the score of entropic laws of random measures](https://arxiv.org/abs/2610.39614v1)

- **Authors:** Giacomo Greco
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We show that the transformer architecture emerges as the score of last-token laws in a natural statistical model of language, where sentences are empirical measures of tokens, a language is a law on $P(S^d)$, and our prior belief is that sentences carry no structure at all. By the maximum-entropy principle, we selec...

### [Encode Once, Answer Many: Internalizing Context via Parametric Flow](https://arxiv.org/abs/2610.38356v2)

- **Authors:** Xinhao Zhong, Mengxuan Wu, Chonghua Liao, Linxi Xie, Ruicheng Feng, Kangqiao Xu, et al.
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models are typically adapted to a task either by placing knowledge in the input context, which keeps it external and re-encodes it on every call, or by fine-tuning, which internalizes it but demands a costly round of optimization per task. We aim to internalize the knowledge carried by a context directly into model parameters, without per-task optimization and without keeping the context in the inpu...

### [Every Token Needs Its Own Teacher: Multi-teacher Adaptive On-policy Self-distillation](https://arxiv.org/abs/2610.40574v1)

- **Authors:** Yifu Luo, Chuang Ma, Zeyu Chen, Enkelejda Kasneci, Qi Chen, Gjergji Kasneci
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy Self-distillation (OPSD) has proven effective for post-training large language models by constructing a teacher conditioned on privileged references. However, existing approaches keep the teacher fixed either throughout training by consistently exposing it to the full reference, or within each response by...

### [Factorized Representations of Concurrent Temporal Variables in Pretrained Language Models](https://arxiv.org/abs/2610.40328v1)

- **Authors:** Xinhe Zhang, Arnau Marin-Llobet
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models often need to maintain multiple contextual variables that evolve independently within a document. Prior work has identified structured representations of individual temporal or contextual quantities, but their joint organization remains less understood. We study this question using controlled documen...

### [FARMS: A Verifiable Foundation for Automated Computational Science](https://arxiv.org/abs/2610.40560v1)

- **Authors:** Di Wu, Ling Liang, Haizhao Yang
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Automated computational science could accelerate discovery by selecting, adapting and developing numerical methods. This prospect requires mathematical knowledge that AI systems can interpret and reuse with explicit guarantees. Here we present FARMS, a faithful and efficient foundation that transforms computational...

### [Formalizing the Intrinsic Dimension of Objective Landscapes by a Generalized Notion of Co-dimension](https://arxiv.org/abs/2610.39674v2)

- **Authors:** Ernesto Araya, Gitta Kutyniok, Weilin Li, Johannes Maly, Manjot Singh
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** In this work, we formalize the concept of intrinsic dimension of objective landscapes introduced in Li et al. (2018), which measures the structural complexity of learning problems by training along randomly generated subspaces. We define the intrinsic dimension of a set $Θ\subset\mathbb{R}^p$ as the minimal dimension $d_{\mathrm{int}}(Θ)$ such that a random plane of dimension $d_{\mathrm{int}}(Θ)$ in $\mathbb{R}^p...

### [From the Transformer to a Formal Semantics of Coordinated Transformations](https://arxiv.org/abs/2610.39735v1)

- **Authors:** Marco Giunti, Fabrizia Giulia Garavaglia
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We develop a formal semantics for a general class of coordinated systems of parameterized transformations, taking the Transformer as a paradigmatic starting point but abstracting from its particular mathematical instantiation. Representational vectors receive both extensional reference and ordered intensional interp...

### [Going deep, reaching further: What can Boltzmann machines efficiently represent?](https://arxiv.org/abs/2610.39731v1)

- **Authors:** Tobias Reinhart, Gemma De les Coves
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** While universal approximation theorems theoretically underpin the representation capabilities of machine learning models, they have two shortcomings: They do not focus on efficient representations and they tend to be insensitive to depth and other heuristically important properties. In this work we show that these t...

### [H$^2$R: Hierarchical Hint-Based Reward for Mathematical Reasoning via Reinforcement Learning](https://arxiv.org/abs/2610.39934v1)

- **Authors:** He Tu, Siye Li, Hongyi Wen
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement Learning with Verifiable Rewards has shown great promise in enhancing mathematical reasoning in large language models. However, existing approaches provide limited intermediate supervision for complex, multi-step reasoning tasks. To bridge this gap, we propose \textbf{Hierarchical Hint-based Reward}, a...

### [How Much Do Teacher Bridges Matter in Interleaved On-Policy Distillation?](https://arxiv.org/abs/2610.38383v1)

- **Authors:** Leran Chen, Zhiyuan Yao, Lingnan Kong
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) trains a student using teacher predictions on student-generated responses. Some methods insert teacher-written segments, or bridges, but disagree on how to train on those tokens. We compare no loss, forward KL and reverse KL on identical trajectories using Qwen3-1.7B as student and Qwen3-4B-Instruct-2507 as teacher. We separate gradients by which model wrote each token. Under our short...

### [How Much Should a VLA Trust Its Reasoning? Step-Level Guidance as a Measured Action-Value Function](https://arxiv.org/abs/2610.40002v1)

- **Authors:** Dabin Seo, Eunhyek Joa
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning vision-language-action (VLA) policies write a reasoning trace and then decode the action from it. A wrong trace yields a wrong action, and even a correct-looking trace can mislead the plan. Existing remedies ask whether the reasoning is right. We ask how strongly it should steer. CoC-CFG applies classifier...

### [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325v1)

- **Authors:** Chanakya Ekbote, Artidoro Pagnoni, Devendra Singh Sachan, Shruti Bhosale, Mike Lewis, Maryam Fazel-Zarandi, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looping in transformer models reuses weights by repeatedly applying the same transformer, or parts of it, making the model deeper without increasing its parameter count. Whether looping is useful depends on which constraint dominates: model size, training compute, or autoregressive inference efficiency. We study the...

### [Implicit Bias of (Stochastic) Gradient Descent on Deep Linear Diagonal Networks](https://arxiv.org/abs/2610.39717v1)

- **Authors:** Wiebke Bartolomaeus, Holger Rauhut
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern machine learning models are often overparameterized, i.e., have more parameters than training data. This typically implies that the loss function admits multiple minimizers so that training methods (and their hyperparameter choices) have significant influence on the computed solution. We study this so-called...

### [Incentivizing Self-Learning in Large Language Models via Reinforcement Learning](https://arxiv.org/abs/2610.39671v1)

- **Authors:** Lingkai Kong, Yuzhe Gu, Haiteng Zhao, Zijian Wu, Youqing Fang, Zhouqi Hua, et al.
- **Date:** 2026-10-29
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) draw on parametric knowledge and retrieval-augmented generation (RAG) to solve knowledge-intensive tasks. Yet problem solving in unfamiliar domains calls for tightly coupled knowledge acquisition and reasoning, beyond factual retrieval and aggregation or learning solely from a preassembled context. We study self-learning -- autonomously retrieving, studying, and applying knowledge from...

### [LanG 2.0: Energy-Efficient Agentic AI for Semi-Automated Security Operations at Scale](https://arxiv.org/abs/2610.41072v1)

- **Authors:** Anes Abdennebi, Nadjia Kara, Laaziz Lahlou, Hakima Ould-Slimane
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Security operations centers (SOCs) need to turn terabytes of alerts, logs and flows into trusted, affordable decisions to unveil hidden threats. We present LanG 2.0, an agentic system that detects threats, correlates evidence and writes rules, investigating whether small local models can replace frontier models affo...

### [Learned Terminal Costs for Short-Horizon Model Predictive Control of Autonomous Trucks in Interactive Highway Traffic](https://arxiv.org/abs/2610.40257v1)

- **Authors:** Hooman Hamze, Benjamin Houshmand, Deepthi Pathare, Erik Börve, Morteza Haghir Chehreghani, Nikolce Murgovski
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous highway driving for heavy-duty trucks is a challenging control problem. The greater mass, dimensions and intricate dynamics increase the requirements for cooperation from surrounding traffic in critical maneuvers, requiring a careful balance between safety constraints and efficient long-horizon decision m...

### [MASS: Multi-mask Selective Self-Distillation for Leakage-Resilient Reasoning](https://arxiv.org/abs/2610.38154v1)

- **Authors:** Xiuqi Liu, Oveys Delafrooz Noroozi, Upamanyu Madhow
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy self-distillation enables the same model to act as student and teacher, with dense token-level supervision obtained by the teacher being given access to privileged information. However, conditioning the teacher on a single reference can concentrate its predictions on one reasoning trajectory and limit transfer to the student. We propose Multi-Mask Selective Self-Distillation (MASS), which approximates th...

### [Nash Social Welfare for Multi Armed Bandits: Trajectory-wise Expected and High Probability Regret](https://arxiv.org/abs/2610.07737v2)

- **Authors:** Avishek Ghosh
- **Date:** 2026-10-06
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study fair multi-armed bandits under the Nash Social Welfare (NSW) objective, which measures performance via the geometric mean of accumulated rewards. Existing work defines Nash regret as $\mathrm{NR}_T = μ^\star - (\prod_{t=1}^T \mathbb{E}μ_{I_t})^{1/T}$, where $μ_{I_t}$ is the mean reward of the recommended arm $I_t$ and $T$ is the horizon. Since it applies the geometric mean to per-round marginal expectatio...

### [On-Policy Self-Distillation with Teacher Evolution](https://arxiv.org/abs/2610.38637v1)

- **Authors:** Shufan Shen, Zhongni Hou, Chao Bi, Yufei Zhang, Guojun Yin, Shuhui Wang
- **Date:** 2026-10-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-Policy Self-Distillation (OPSD), which aligns a student model's token-level distribution with that of its self-teacher prompted by privileged context, has emerged as a promising direction to mitigate reward sparsity in sequence-level post-training paradigms. However, OPSD often fails to achieve continuous performance gains during training. In this paper, we find that the model's limited self-teaching capability...

### [One Repository, a Thousand Graphs: A Repository Context Interface for Coding Agents](https://arxiv.org/abs/2608.26602v2)

- **Authors:** Fei Ding
- **Date:** 2026-08-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large codebases far exceed the context that large language models can effectively process. Encoding repository knowledge in model parameters is costly, lags behind changes, and is difficult to sustain through continual learning. On-demand search can provide uneven coverage or miss relevant information, while maintaining explicit code graphs outside the model for large repositories poses challenges for covering tas...

### [PIVOT: Progressive Intervention via Online Teacher Correction](https://arxiv.org/abs/2610.40576v1)

- **Authors:** Zhihao Yang, Boyuan Zheng, Puhui Tan, Yukun Chen, Kuan Zhang, Longze Chen, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning from verifiable rewards (RLVR) is limited by sparse outcome-level feedback on hard reasoning tasks: when all rollouts in a group fail, rewards provide no learning signal. Stronger teachers can provide additional guidance, but this raises a central question: how can such signals be incorporated...

### [Reinforcement Learning Under Runtime Confounding: Policy Learning and Off-Policy Evaluation](https://arxiv.org/abs/2610.40056v2)

- **Authors:** Raphael Kim, Michele Santacatterina, Ramin Zabih, Keith Barnatchez
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) is increasingly used to train robust, adaptable systems across healthcare, e-commerce, and robotics. In these settings, legal, ethical, or logistical concerns may preclude certain key variables that drive decisions from being collected during deployment time. This gives rise to a setting known as runtime confounding: the logged data hold full observability, but deployment time lacks kno...

### [RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories](https://arxiv.org/abs/2610.39341v1)

- **Authors:** Tidor-Vlad Pricope
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Frontier language models such as GPT 6 Astra have contributed to research mathematics, demonstrating substantial reasoning capabilities. Yet serious reasoning failures persist even in tasks governed by explicit rules. We demonstrate this in retrograde chess which is a playground for pure reasoning, where solvers rec...

### [Revisiting Over-refusal in Safety-aligned Large Language Models: A Representation and Optimization Perspective](https://arxiv.org/abs/2610.39802v1)

- **Authors:** Chao Chen, Pengyang Shao, Wei Qin, Shijie Hao, Fei Shen, Richang Hong
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Over-refusal is a critical side effect of safety alignment in large language models (LLMs), causing harmless but superficially risky queries to be mistakenly rejected. Despite the effectiveness of existing mitigation methods, why safety-aligned LLMs may still reject harmless queries under correct safety supervision...

### [Reward-Adaptive Co-Evolution of Policy and Rubric](https://arxiv.org/abs/2610.40096v1)

- **Authors:** Yizhu Chen, Jianguang Jiang, Jiameng Huang, Chuyu Fang, Bojun Zhang, Zhenyu Jiao, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Rubric-based rewards provide fine-grained, interpretable supervision for open-ended reinforcement learning, where holistic scalar rewards struggle to capture multidimensional response quality. Static rubrics can lose discriminative power as the policy distribution evolves, while existing policy--rubric co-evolution...

### [Safe Multi-Objective Reinforcement Learning: Zero Constraint Violation and Primal-Averaging Convergence](https://arxiv.org/abs/2610.39409v1)

- **Authors:** Chenxi Li, Yao Shu, Siyang Gao, Shuang Qiu, Guangxin Jiang
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Many applications of multi-objective reinforcement learning (MORL) require policies that balance conflicting objectives while satisfying safety constraints. We study safe MORL with zero constraint violation throughout learning, covering both cumulative and stepwise constraints. A key challenge is to explore sufficie...

### [Safin-1.5: Safety-Native Architecture and Verifiable Reasoning for Recursive Safety Improvement](https://arxiv.org/abs/2610.40751v1)

- **Authors:** Jingnan Zheng, Cheng Jin, Ming Zhang, Huan Sun, Zhongtian Ma, Kaisen Yang, et al.
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Recursive self-improvement (RSI) enables large language models to advance their capabilities through successive updates, but these updates can also introduce new risks and weaken existing safeguards. In line with the AI-45° Law, we pursue Safety RSI, in which safety develops as an intrinsic capability alongside gene...

### [Satisficing Regret Minimization in Bandits with Knapsacks](https://arxiv.org/abs/2610.39321v1)

- **Authors:** Qing Feng, Tianyi Ma, Ruihao Zhu
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study satisficing regret minimization in bandits with knapsacks (BwK), where a learner sequentially selects randomized policies, i.e., distributions over arms, to obtain mean rewards above a satisficing threshold as frequently as possible while respecting finite resource budgets. The performance is measured by sa...

### [SCARL: Sequence Confidence-Aligned Reinforcement Learning](https://arxiv.org/abs/2610.40407v1)

- **Authors:** Zhenghong Ke, Jingbo Zhou, Hua Wu
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) improves language-model reasoning by scoring sampled responses with a rule-based verifier and reinforcing those that pass. Where a classifier's training couples predicted probability to labels, nothing ties an RLVR policy's confidence in a response to its reward:...

### [SHPRR: An Algorithm for Pure Exploration under Constrained Regret](https://arxiv.org/abs/2610.39837v1)

- **Authors:** Georgina Nouli, Flore Sentenac, Maximilian Schiffer
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Best Arm Identification (BAI) conventionally measures the cost of experimentation by the number of samples collected. In many operational settings, however, the cost of exploration relative to a trusted baseline already in place is equally important. We study BAI under both a fixed sampling horizon and a regret budg...

### [Tokenizer Tokens Tell Training Tales](https://arxiv.org/abs/2610.39919v1)

- **Authors:** Nishita Jain, Parth Upman, Shreyank N Gowda
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Tokenizers are usually treated as fixed preprocessing tools, but they are trained on text and can retain traces of that text in their vocabularies. We ask whether a BPE tokenizer can reveal if a candidate dataset was part of its training corpus. The key observation is simple. Rare strings become tokens only when eno...

### [VideoEvolve: Co-Evolving Memory and Retrieval for Long Video Understanding](https://arxiv.org/abs/2610.10183v2)

- **Authors:** Yongchao Xu, Bowen Ye, Jiefeng Gan, Junkai Ma, Wenzhao Li, Sen Tao, et al.
- **Date:** 2026-10-07
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long video understanding increasingly relies on external memory to organize massive visual streams into compact representations. However, most memory-based methods dynamically adapt how information is retrieved for different questions, while largely fixing what is remembered. This mismatch makes missing details costly to recover, whereas stored information is valuable only when it can be reliably retrieved. To add...

### [VideoEvolve: Co-Evolving Memory and Retrieval for Long Video Understanding](https://arxiv.org/abs/2610.10183v2)

- **Authors:** Yongchao Xu, Bowen Ye, Jiefeng Gan, Junkai Ma, Wenzhao Li, Sen Tao, et al.
- **Date:** 2026-10-07
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long video understanding increasingly relies on external memory to organize massive visual streams into compact representations. However, most memory-based methods dynamically adapt how information is retrieved for different questions, while largely fixing what is remembered. This mismatch makes missing details costly to recover, whereas stored information is valuable only when it can be reliably retrieved. To add...

### [Weaken to Strengthen: Weakening-Induced On-Policy Self-Distillation for Large Reasoning Models](https://arxiv.org/abs/2610.38681v1)

- **Authors:** Yecheng Wu, Song Han, Han Cai
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-distillation offers a way to improve reasoning models when a suitable external teacher is unavailable. However, common approaches rely on privileged information to construct a stronger self-teacher, limiting their use when only unlabeled prompts are available. In this paper, we introduce Weakening-Induced On-Po...

### [Your LR Schedule May Not Be Principled: Effective Learning Rate Scheduling in Weight-Normalized Training](https://arxiv.org/abs/2610.40362v2)

- **Authors:** Qifan Yu, Xinyu Ma, Xingyan Bin, Di He
- **Date:** 2026-10-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Weight-normalized (WN) training is emerging as a compelling alternative to conventional weight decay (WD), with recent studies reporting substantial pretraining loss gains. We find that the effective learning rate (ELR) trajectory accounts for most of the loss dynamics difference between WN and WD. Matching blockwise ELR trajectories step by step closely aligns their loss curves. Schedule design should therefore t...

## Maybe Relevant

### [ANCHOR Your Data: Grounded Synthetic Supervision with Unique Support for End-to-End Retrieval-Augmented Generation](https://arxiv.org/abs/2612.32148v1)

- **Authors:** Fabian Karl, Florian Matthes
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Synthetic training data for retrieval-augmented generation (RAG) is usually accepted once the passage it was written from answers the generated question, and nothing checks whether that passage's neighbors in the corpus answer it just as well. When they do, the retriever is pushed to separate passages that are equal...

### [Big Model, Fixed GPUs: Multi-GPU LLM Inference That Fits, Runs Fast, and Stays Accurate](https://arxiv.org/abs/2612.31723v1)

- **Authors:** Luv Verma
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** A team may need to run a large model on the GPUs it already has. Which settings help the model fit, reduce request time, and preserve answer quality? We study this question for Qwen3.5-122B-A10B on eight NVIDIA A100 40GB GPUs, using prompts of 32K to 256K tokens and the RULER benchmark. We compare six groups of sett...

### [Can Your Large Language Model Play Rock Paper Scissors with You?](https://arxiv.org/abs/2612.31981v1)

- **Authors:** Aidan Duncan, Arthur Ferencei, Cheng-Kuang Chang, Emma Zheng
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Full-duplex spoken language models can process user speech and generate responses concurrently, but most do not incorporate visual information from the surrounding environment. We propose D2-Omni, an open-source, low-latency multimodal full-duplex model that extends the full-duplex speech model D2 with streaming vis...

### [CRLEM-v2: Training-Free Dual-Channel E8 Lattice Episodic Memory for 10M-Token Context in Under 2 GiB VRAM](https://doi.org/10.5281/zenodo.25227642)

- **Authors:** Shlok Bendkule
- **Date:** 2026-12-15
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** CRLEM-v2 (v0.4.0) is a training-free, zero-drift dual-channel episodic memory architecture for 10-million-token context on a single 16 GiB NVIDIA Tesla T4 GPU. It combines (1) a GPU-resident Exact 6-Probe E8 Gosset Lattice CSR Slab Index (B=24 bands, K=192D, shell_alpha=1.80, 184.81 MB GPU footprint at 10M tokens) o...

### [EvoPart: An Open, Lightweight, and Strong Hypergraph Partitioner Evolved with LLM Coder](https://arxiv.org/abs/2612.32951v1)

- **Authors:** Yugao Zhu, Zhicheng Guo, Shaobo Wang, Wenkai Li, Jing Wang, Yao Lu, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Hypergraph partitioning is a fundamental NP-hard problem in VLSI physical design, scientific computing and, increasingly, LLM infrastructure. Yet the field lacks an open partitioner that is at once lightweight, strong and fast: the most influential tool, hMETIS, is closed-source, and the leading open framework, KaHy...

### [FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes](https://arxiv.org/abs/2612.31692v1)

- **Authors:** Sai Krishna Ghanta, Ramvyas Parasuraman
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI foundation models have significantly improved spatial reasoning over qualitative and quantitative relationships among physical objects, but many applications in robotics and sensing require reasoning about continuous spatial processes, such as temperature, gas, and radio propagation. These processes vary across s...

### [InfiniRUA: Asynchronous Context Compaction for Continuous Robot Use](https://arxiv.org/abs/2612.32891v1)

- **Authors:** Yihan Xia, Lele Geng, Zibin Lin, Deen Ma, Jingwen Tong, Fang Liu, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** As a robot-use agent (RUA) moves between tasks, new observations and earlier instructions compete for space in its context window. Waiting for a summary can delay the next action. We present InfiniRUA, a runtime that separates active working memory from completed-task history. It summarizes older records in the back...

### [ModelRx: A Structured and Auditable Weight-Space Programming Framework for LLM Repair](https://arxiv.org/abs/2612.32829v1)

- **Authors:** Erenkai Zhu, Yang Li, Xiaoxing Wang, Zehao Lin, Yuexian Li, Kai Chen, et al.
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Weight-Space Programming (WSP) repairs recurring LLM failure modes, such as overthinking loops, factual hallucination, and language/formatting errors, via localized weight edits. Yet early agent workflows use ad-hoc search without triage or auditability, lose stability beyond small models, and risk hidden regression...

### [Quantum-Reservoir Rydberg Atomic Receivers With Agentic Intelligence](https://arxiv.org/abs/2612.32049v1)

- **Authors:** Abrar Ul Haque, Uman Khalid, Trung Q. Duong, Kaibin Huang, Hyundong Shin
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Rydberg atomic receivers (RARs) offer a quantum-optical approach to radio frequency (RF) sensing and reception by mapping incident electromagnetic fields onto the optical response of highly excited atomic states. Recent demonstrations show promise for calibrated field measurement, spectrum awareness, and communicati...

### [RACER2: Proving AI Kernels Equivalent Across Hardware Vendors](https://arxiv.org/abs/2612.32508v1)

- **Authors:** Tuan Truong Vu, Zhen Zhang, Haoze Wu, Jun Wu, Cheng Tan
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI kernels are increasingly written for diverse accelerators, such as AMD GPUs and AWS Trainium, and increasingly by AI agents. Both trends make kernel bugs more likely and harder to catch. The standard check, differential testing, compares a kernel's outputs with those of a reference kernel within a tolerance. Acro...

### [Sniffing Large Language Models Over the Air](https://arxiv.org/abs/2612.32380v1)

- **Authors:** Yong Huang, Shubao Sun, Xiaohan Hao, Zifan Peng, Chao Lin
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent works show that packet sizes and timing can reveal parts of a large language model (LLM) response or the topic of a conversation, even when the traffic is encrypted. Existing attacks operate on IP packets, on TLS records, or on the per-token timing of a stream. We propose TokenSniffer, a passive attack that d...

### [Stale Cache Weakens Live Safety Interventions](https://arxiv.org/abs/2612.32842v1)

- **Authors:** Ali Al-Lawati, Md Toufikuzzaman, Minhua Lin, Jason Lucas, Suhang Wang, Dongwon Lee
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** When the backbone of LLM agents is updated, the existing cache becomes $\textit{stale}$, i.e. was computed by a model version with older weights. To recompute the cache from history with the new weights can be costly, especially in large multi-agent systems. Yet reusing existing cache may have implications on safety...

### [What Can Vision-Language Models Assess from Work Zone Drive-By Video? A Checklist-Oriented Inspection Capability Analysis](https://arxiv.org/abs/2612.32739v1)

- **Authors:** Linlin Zhang, Connor Joyce, Sowmya Guda, Kobina Korankye, Yaw Adu-Gyamfi, Praveen Edara
- **Date:** 2026-12-20
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Work zone inspection remains manual and checklist-driven, and it is unclear which checklist items can be assessed from visual evidence alone. This study evaluates vision-language model (VLM) capabilities and limits for checklist-based inspection of temporary traffic control using the 65-item Missouri Department of T...

### [Remember Me, But Not Like That: Exploring User Expectations of Agent Memory in Design Collaboration Across Sessions](https://arxiv.org/abs/2612.31810v1)

- **Authors:** Hyunseung Lim, Sunmyeong Lee, Kihoon Son, Taewan Kim, Hwajung Hong
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** As design collaboration with LLM-based agents continues across sessions, agent memory is increasingly important for carrying forward users' work practices and preferences. However, information accumulated in memory can be accurate without matching what users want remembered, which may hinder sustained collaboration....
