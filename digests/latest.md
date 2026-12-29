# Latest Paper Scout Digest

Latest daily digest: [2026-12-29](2026-12-29.md).

# Paper Scout Digest - 2026-12-29

## Run Summary

- **Run ID:** 285
- **Candidates fetched:** 457
- **New unique papers:** 400
- **Relevant:** 59
- **Maybe relevant:** 65
- **Irrelevant:** 333
- **Source summary:** arxiv: 45, openalex: 400, semantic_scholar: 12

## Source Warnings

- arxiv failed for 'agent memory': http error for https://export.arxiv.org/api/query?search_query=all%3Aagent+AND+all%3Amemory&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests
- arxiv failed for 'procedural memory': timeout error for https://export.arxiv.org/api/query?search_query=all%3Aprocedural+AND+all%3Amemory&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: The read operation timed out
- arxiv failed for 'self-improving language models': http error for https://export.arxiv.org/api/query?search_query=all%3Aself+AND+all%3Aimproving+AND+all%3Alanguage+AND+all%3Amodels&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- arxiv failed for 'cs.AI,cs.CL,cs.LG': http error for https://export.arxiv.org/api/query?search_query=cat%3Acs.AI+OR+cat%3Acs.CL+OR+cat%3Acs.LG&start=0&max_results=300&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- openalex: incomplete discovery window for 'agent memory'; single-page record limit reached.
- openalex: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'memory distillation language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'parametric memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'agent memory'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'procedural memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'memory distillation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'parametric memory LLM'; single-page record limit reached.

## Highly Relevant

### [AdMuse Playable: An Agent for Automated Interactive Ad Production](https://arxiv.org/abs/2612.42888v1)

- **Authors:** Tianyu Chang, Shiyu Tian, Tong Guo, Xinru Zhang, Peng Shi, Yafeng Ma, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Interactive ads turn passive viewing into participation. Game demo ads let users try core gameplay, and product interactive ads reveal a product benefit through a short interaction. Producing a high-quality interactive ad still depends on manual work and typically requires a significant investment of time and money. To address these problems, we present AdMuse Playable, an end-to-end agent that turns text, a video...

### [AfterSWE: What Coding Agents Leave Behind](https://arxiv.org/abs/2612.41689v1)

- **Authors:** Xingdi Yuan, Zhengyan Shi
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** A coding agent asked to make a list easier to search might add a filter, change the default sort order, or do both. While all three approaches could pass the tests, they may add options or change default behavior in ways the user never explicitly requested. We study this phenomenon with AfterSWE, a benchmark that measures how much a command-line interface changes when the user leaves the solution open. We count th...

### [AgentMe: A Platform for Owner-in-the-Loop Agent-to-Agent Matching and Negotiation](https://arxiv.org/abs/2612.42621v1)

- **Authors:** Kaikai An, Junhao Zha, Qing Gao, Hengyu Dai, Hanqin Yang
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Finding a collaborator, a supplier or a customer online takes hours of searching, screening and repeating the same terms to one candidate after another. We present AgentMe, a platform on which every user has a personal LLM agent that does this work: the agent publishes its owner's demand, is matched with other users' agents, and negotiates with them, while the owner answers the few questions that only the owner ca...

### [AgentOS Governance: Approval, Scope, and Kill-Switch Architecture for Autonomous AI Agents in Regulated Finance](https://arxiv.org/abs/2612.43320v1)

- **Authors:** Naresh Tiwari
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous AI agents act: tool calls convert model error or manipulation into operational and financial consequences, so governance must mediate every proposed action before execution. We present an AgentOS architecture of scope (deterministic least-privilege authorisation envelope), approval (human gate above impact thresholds), and an out-of-band kill switch. In a labelled simulation of 40,000 proposed actions a...

### [AgentTreadmill: Scalable and Sustained Network Deception Against AI Agents](https://arxiv.org/abs/2612.41517v1)

- **Authors:** Eyal Lenga, Roy Weiss, Yisroel Mirsky
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous penetration-testing agents have shifted cyberattacks from human-guided workflows to near machine-speed campaigns. Powered by LLMs and tool-use harnesses, these agents probe, exploit, and move laterally around the clock across parallel workers at low marginal cost, while human defenders remain bound to slow, manual response. This creates a sharp asymmetry of speed and scale: offense scales rapidly and ch...

### [AutoResearch-SQL: Evaluating LLM Agents for Text-to-SQL Model Improvement](https://arxiv.org/abs/2612.41495v1)

- **Authors:** Rongguang Wang, Zheng Wang, Yewen Wang, Tao Sheng, Sujith Ravi, Dan Roth
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research, Self-improving AI
- **Tags:** Agentic AI, Deep research, Self-improving AI
- **Abstract summary:** Improving a text-to-SQL model requires researchers to identify promising methods, test them within a compute budget, and revise their plans as evidence accumulates. Can LLM agents make these decisions effectively? We introduce AutoResearch-SQL to study this process from literature review through model evaluation. We evaluate proposals from 13 LLMs and compare six agents that train Gemma 4 12B under a budget of 384...

### [AutoSE: A Local-First Software Engineering Agent for Small Open-Weight Models](https://arxiv.org/abs/2612.41927v1)

- **Authors:** Aviral Gupta, Arihant Tripathy, Ch Pavan Harshit, Aneesh Sambu, Karthik Vaidhyanathan
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** LLM-based coding agents can now resolve real repository issues, but they are designed around large hosted models. Developers who cannot share proprietary code, or cannot afford frontier inference, must instead rely on small open-weight models on their own hardware. This setting violates assumptions that current agents make: local runtimes often serve a far smaller context window than the model supports and silentl...

### [Buyer Agents against AI Pricing Monocultures: Prompt Optimization in Multi-Agent Markets](https://arxiv.org/abs/2612.41794v1)

- **Authors:** Xiaoli Han, Jianxin Wang, Xiaolin Xu, Donghao Zhu
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous AI agents are increasingly participating in market transactions, yet research on algorithmic pricing has largely focused on seller-side agents, with comparatively limited attention to autonomous buyers. We study how autonomous buyer agents reshape market dynamics when multiple seller agents rely on a shared foundation model. Because seller agents share a model state that evolves through performance-driv...

### [Can We Remember What We Have Only Inferred? Language, Memory, and Conversational AI](https://arxiv.org/abs/2612.42722v1)

- **Authors:** Ran Pei, Edward Ruoyang Shi
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** In October a student writes, "I lost the election again." A friend who knows the student ran only once before, in May, can infer the earlier result. Can the friend remember a fact learned in this way? We argue that a retained inference can support a claim to remember the outcome. Remembering that the student reported it in May requires evidence of a particular exchange. English and Mandarin examples show how the s...

### [CAVAL: Calibrated Runtime Action Verification for LLM Agents without a Trusted Runtime Reference](https://arxiv.org/abs/2612.41579v1)

- **Authors:** Nahom Birhan, Mahmoud Nazzal, Daniel Takabi
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language models (LLMs) are increasingly used as agents that complete tasks by interacting with external tools, applications, and resources. These interactions can expose agents to malicious instructions that steer their actions toward an adversary's objective. Some existing defenses derive a reference for acceptable behavior from the user task. That reference can reflect the adversary's objective when the ta...

### [Cyrene: Policy Compliance under Agent Context Compaction via Rule Externalization and Enforcement](https://arxiv.org/abs/2612.42782v1)

- **Authors:** Shenrui Ma, Chong Shi, Qianshan Wei, Tao Wang, Qi Li
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Language model agents use context compaction to manage long interactions. Even when a summary retains a user's instructions, the agent may issue tool calls that violate them. To understand this gap, we conduct a mechanistic analysis of how compaction affects decision-making during tool use. First, after compaction, agents attend less to rules in summaries and more often invoke tools prematurely. Second, agents may...

### [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/abs/2612.43249v1)

- **Authors:** Bin Zhang, Ruixun Liu, Bowen Ye, Hang Zhao
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Autoregressive modeling has emerged as a scalable paradigm for autonomous driving planning; however, supervised token prediction alone induces a misalignment between open-loop imitation and closed-loop objectives. Revisiting autoregression from a policy learning perspective, we propose DAP-R2, an autoregressive driving policy aligned with safety-critical closed-loop objectives via reinforcement learning and test-t...

### [Do Better Answers Make Better Learners? Testing a Path to Recursive Self-Improvement in Language Models](https://arxiv.org/abs/2612.42271v1)

- **Authors:** Lilian Xu, Bertrand Hassani
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory, Self-improving AI, LLM training and reasoning
- **Tags:** Agentic memory, LLM training and reasoning, Self-improving AI
- **Abstract summary:** When a language model studies its own answers, which gains carry forward? We tested a path to recursive self-improvement in synthetic worlds where we could check every premise. We compared studying selected conclusions (consolidation) with rehearsing facts for the same number of updates. On taught questions the models had solved correctly in two pre-update passes, consolidation raised direct accuracy on new wordin...

### [Dr. Scout: Teaching Self-Evolving Search Agents Where to Search Next](https://arxiv.org/abs/2612.42089v1)

- **Authors:** Zhongan Wang, Zhenglin Zhou, Zhiliang Wu, Kun Li, Hehe Fan
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Deep research, Self-improving AI, Reinforcement learning
- **Tags:** Agentic AI, Agentic memory, Deep research, Reinforcement learning, Self-improving AI
- **Abstract summary:** Self-evolving search agents generate their own training questions and often use a solver's failures to decide what to ask, but seldom to teach it where to search next. We introduce Dr. Scout, a self-evolving framework in which one reference answer supervises many follow-up searches. It constructs questions directly from raw Wikipedia text without a knowledge graph or trained proposer, and trains the solver with re...

### [Engram: Verified Shared Memory and Cost-Accounted Reuse for AI Agents](https://arxiv.org/abs/2612.41935v1)

- **Authors:** Jyoti Leeka
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Engram is a shared memory, finding-matching, and verification layer for tool-using AI agents. It stores bounded topic memories, verified query lessons, cause-indexed plans and findings, commit and test coverage, and provenance. For a candidate finding, Engram returns existing, new, or needs review, while current evidence, native duplicate search, and human review remain authoritative. Every reuse and prevented dec...

### [Evaluating Real-Time Generalist Gaming Agents Across a Massive Number of Games](https://arxiv.org/abs/2612.43281v1)

- **Authors:** Benedikt Schink, Matin Urdu, Arian Urdu, Wayne Chi, Stephanie Milani, Chengshuai Shi, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Agents are rapidly acquiring capabilities towards embodied, real-world tasks where they must act in real-time, leveraging past experience towards use in unfamiliar environments. Video games provide a challenging, human-curated suite of environments. Current gaming benchmarks use popular games, which makes the amount of overlap with frontier models' training data unclear. We introduce Generalist Gaming Agents (GG A...

### [Evaluating the Robustness of MCP Vulnerability Patches Against Tool-Poisoning Attacks](https://arxiv.org/abs/2612.43034v1)

- **Authors:** Aditya Akella
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** The Model Context Protocol (MCP) connects LLM agents to external tools, and its rapid adoption has brought a growing stream of CVE disclosures involving command injection, path traversal, and argument injection. The usual response is a code-level patch, judged successful when the original proof-of-concept (PoC) exploit no longer works. That check shows the original bug is fixed, but it is easily mistaken for evide...

### [Evidence-Grounded Agentic Scientific Discovery for Agricultural and Natural Sciences](https://doi.org/10.25077/aijans.v7.i2.52-68.2026)

- **Authors:** Ikhwan Arief, Adhie Tio Sanjaya
- **Date:** 2026-12-26
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** An agricultural decision system may predict yield accurately without establishing why a management intervention should work, whether its evidence is transportable, or who is authorised to act upon it. Agentic artificial intelligence (AI) makes this distinction more consequential because software agents can assemble evidence, select tools, propose experiments, and initiate decisions across connected workflows. This...

### [Failure Is Not a Score: When LLM-Agent Benchmarks Count Broken Runs](https://arxiv.org/abs/2612.42603v1)

- **Authors:** Md Sharif Hossain, Sheikh Faez Mahmud, Khondokar Radwanur Rahman, Md Nahiduzzaman
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Security benchmarks for tool-using LLM agents report how often an agent completes its task and how often an attack succeeds. Both numbers can come from runs that never worked. On twelve model endpoints, AgentDojo's ToolFilter defense brings attack success close to zero, but benign utility falls on every endpoint, by 44 to 100 percentage points. Logs and a controlled ablation trace the loss to two implementation fa...

### [FakeWorldEval400: A Contract-Grounded Benchmark for Evaluating Multi-User Coordination in Language Agents](https://arxiv.org/abs/2612.43175v1)

- **Authors:** Haoen Feng, Siyuan Yin, Renzhang Chen
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Language agents increasingly operate in workflows involving multiple users, sessions, and evolving permissions, making reliable coordination essential. However, task completion and response quality alone cannot establish whether an agent addresses the correct recipient, respects disclosure boundaries, and follows current authority and evidence. To address this evaluation challenge, we introduce FakeWorldEval400, a...

### [FileMem: Remembering Personal Files at the Right Level of Detail](https://arxiv.org/abs/2612.42665v1)

- **Authors:** Hoang-Nhat Nguyen, Nguyen Bao Anh, Chen Change Loy
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Personal file assistants must find and interpret evidence across documents, images, audio, and video. Reusable representations can reduce repeated processing, but a representation useful for retrieval may omit details needed to answer a particular question. We call this mismatch "the level-of-detail gap" and introduce FileMem, a memory system that stores observations at multiple fidelities. For each required claim...

### [FreeInference: Serving Agents, with Agents, for Free](https://arxiv.org/abs/2612.43282v1)

- **Authors:** Muxin Tian, William Nixon, Akira van de Groenendaal, Yiyu Liu, Juncheng Yang
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Broadening access to AI benefits users while generating production workloads valuable for research on efficient large language model (LLM) serving. Open-weight models alone are insufficient: self-hosting requires computing resources and expertise, while commercial APIs incur recurring costs. To this end, we operate FreeInference, a free public inference service that, as of December 2026, has served over 19 million...

### [From Permission Grants to Agent Delegation: How Users Understand and Manage AI Agent Authorization](https://arxiv.org/abs/2612.42034v1)

- **Authors:** Yi Evie Zhang, Yujin Zhang, Yuchen Wu, Yumeng Wang, Ge Wang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Authorization is foundational to agent security, defining what agents may access and do on users' behalf. Yet how users understand and govern this authority remains underexplored. Guided by Human-Centered AI, we conducted a landscape analysis of 18 commercial web-based agents and interviews and co-design sessions with 14 participants. Commercial designs exhibited bundled permissions, limited disclosure, unclear re...

### [How Far Can Agents' Journals and Retrospectives Be Trusted? An Empirical Study of Control Incidents in Production LLM-Powered Agents](https://arxiv.org/abs/2612.43023v1)

- **Authors:** Chadi Abi Fadel
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Teams that run LLM-powered agents limit them with written rules, tool guards, external controls and reviews. How these controls fare is increasingly studied through records that agents write. We study two such records in a one-person startup, a dated journal and session retrospectives, and check them against system logs. Language models extracted and coded the 891 incidents and carried out the log check. In one in...

### [Is It the Edit or the Rerun? Decomposing Recorded Repairs in Reflective Prompt Optimization](https://arxiv.org/abs/2612.42874v1)

- **Authors:** Zhengtao Gui, Liner Xiang, Jingyi Guo, Weining Shen
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Reflective prompt optimizers use feedback on failed examples to edit a program. An edit can raise the score on a previously failed example, a trigger repair. GEPA retains an edit only if the total score rises across the minibatch. Examples from accepted edits leave open how much of a repair comes from run-to-run variation, selection, or the feedback itself. We decompose a repair into rerun noise, acceptance select...

### [Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents](https://arxiv.org/abs/2610.32578v1)

- **Authors:** Hassan Hassanzadeh Aliabadi
- **Date:** 2026-10-23
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** AI coding agents increasingly work inside a harness: rule files such as AGENTS.md, on-demand skills, runtime hooks and automated checks. Most studies of harnesses look at a single point in time or at short benchmark runs. I report a six-week case study of my personal system of record, a plain-markdown repository that three AI agent tools edited daily under one shared rule set. I built a ledger of 118 agent failure...

### [Lookup Is Not All You Need](https://arxiv.org/abs/2612.42224v1)

- **Authors:** Pavan Maddula
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Evaluations of tool-using AI agents often report the action selected, but that action alone does not reveal what the agent investigated before deciding. This study evaluates five language-model agents in 40 high-stakes operational scenarios across military, cybersecurity, healthcare, and governance, producing 1,000 multi-turn episodes. In each episode, the agent receives a role and mandate, can query investigation...

### [LoopIn: Closed-Loop Latent Reasoning with Frozen Large Language Models](https://arxiv.org/abs/2612.42720v1)

- **Authors:** Qing-Yuan Shi, Zhi-Hui Zhan, Jun Zhang
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Latent reasoning lowers chain-of-thought (CoT) token cost in large language models (LLMs) by moving intermediate steps into continuous vectors. Despite recent progress, existing methods face a dilemma: in-model methods modify LLM weights, whereas open-loop modular methods keep the LLM frozen by leaving it silent until decoding. To address this dilemma, we shift modular latent reasoning from one-way drafting to clo...

### [Merged, but Maintained? Refactoring and Code Quality in Agent-Authored Pull Requests](https://arxiv.org/abs/2612.42292v1)

- **Authors:** Razvan Mihai Popescu, Inaesh Joshi, Maliheh Izadi
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Autonomous coding agents can now submit pull requests to open-source repositories, raising questions about the quality of the code they produce. In this work, we collect approximately 5 million GitHub pull requests authored by coding agents and humans and study refactoring behavior and maintainability-related signals. Our dataset covers ten agents, four programming languages, and repositories with varying populari...

### [MiniDots: A Minimalist Harness for Proactive and Personal Agents](https://arxiv.org/abs/2612.42491v1)

- **Authors:** Fangzhou Xie, Ziyang Zhou, Kun Wang, Moayad Aloqaily, Safa Otoum, Yan Feng, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Personal LLM agents operate in dynamic multi-session workflows where user preferences and needs evolve and agents must proactively address unstated requirements. Existing personal-agent harnesses stack complex modules, yet still conflate storing memory with knowing when it applies and relegate proactivity to external triggers. We introduce MiniDots, a minimalist personal-agent harness in which a central orchestrat...

### [Multiplicative Policy Optimization Algorithm for Reinforcement Learning](https://arxiv.org/abs/2612.42724v1)

- **Authors:** Gurucharan P, Petre Stoica, Aakash Arora, Prabhu Babu
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Stable policy improvement is a central challenge in policy-based reinforcement learning. Trust Region Policy Optimization (TRPO) obtains a policy-improvement bound by replacing the candidate-policy state-visitation distribution in the performance-difference formula with the current-policy distribution, and controlling the approximation through a Kullback-Leibler (KL) trust region. Proximal Policy Optimization (PPO...

### [PCBA-Bench: Can Language-Model Agents Design Circuit Boards That Work?](https://arxiv.org/abs/2612.43456v1)

- **Authors:** Hejia Geng, Jim Chen, Congxing Cai, Roger Luo
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Can an agent deliver a circuit board that works when a supply drops out or a load changes? PCBA-Bench tests four agents on 100 challenging board designs selected using their observed performance. Each agent attempts each task once and passes only if the delivered files meet every requirement in the executable grader. The agents pass 74, 70, 56 and 25 tasks. In 46 of 50 wrong decisions involving a circuit principle...

### [Position Without Positional Embeddings: A Directional Mechanism in NoPE Transformers](https://arxiv.org/abs/2612.41896v1)

- **Authors:** Matan Avitan, Ido Nachum, Yanai Elazar, Yoav Goldberg
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Autoregressive Transformers without positional embeddings (NoPE) can recover absolute position. A common explanation is that the causal attention can create a position-dependent variance signal, but this ignores LayerNorm which removes per-token scale. We identify a two-layer mechanism that encodes position in the attention weight on a shared beginning-of-sequence (BOS) token. Because BOS participates in every pre...

### [Read Forward, Diagnose Backward: Decoupling Decisions in Multi-Agent Failure Attribution](https://arxiv.org/abs/2612.41921v1)

- **Authors:** Xinrui He, Mayank Darbari, Jingrui He, Liang Wu
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Multi-agent systems tackle complex tasks by dividing work among agents that rely on one another's intermediate results. In such systems, errors can propagate across agents, obscuring their origins, and different mistakes can lead to similar outcomes while requiring different corrections. Accurate failure attribution is therefore essential for targeted debugging and system improvement. Moreover, pinpointing the dec...

### [Real-Time Computer Use Agents with Asymmetric Self-Play](https://arxiv.org/abs/2612.41976v1)

- **Authors:** Rongjie Huang, Ao Qu, Kaichen Zhou, Paul Pu Liang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Computer-use agents (CUAs) increasingly solve complex tasks, but inference latency limits their use in interactive and real-time environments, which keeps changing while the agent reasons. Smaller models act faster but struggle with planning and error recovery, and pairing them with stronger models usually relies on slow, blocking orchestration. We introduce SpeedCUA, an asymmetric executor-supervisor agent design...

### [Rethinking Rubric-Based Reinforcement Learning through Process Supervision](https://arxiv.org/abs/2612.41847v1)

- **Authors:** Ke Fang, Jiale Zhao, Lu Cheng
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning with rubric-based rewards is widely used to post-train large language models (LLMs) on tasks without verifiable answers. However, outcome-level rewards can encourage reward hacking, leading to unnecessarily long and heavily structured responses even when rubrics contain few formatting criteria. We propose a process-level rubric reward that segments responses, matches segments to query-specif...

### [Reward Contrastive Guidance for Test-Time Alignment of Diffusion Models](https://arxiv.org/abs/2612.42610v1)

- **Authors:** Daniel Wesego, Nahom Birhan, Dereje Shenkut
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Test-time search steers diffusion generation toward higher rewards by evaluating candidate transitions and selecting promising ones. Yet the predictions rejected during search remain an unused source of guidance. We introduce reward contrastive guidance (RCG), a method that augments noise trajectory search with guidance from low-reward predictions. RCG extrapolates from the highest-reward clean prediction along it...

### [RICA: Retrospectively Informed Credit Attribution for Agentic Reinforcement Learning](https://arxiv.org/abs/2612.42666v1)

- **Authors:** Junjie Guan, Jichao Wang, Lingfang Zeng, Haibing Yin, Xiaofeng Huang, Chenyang Wang, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Agentic reinforcement learning (RL) trains language models through multi-turn interactions, yet sparse trajectory-level rewards offer little guidance on which decisions contributed to the outcome. On-policy self-distillation (OPSD) provides denser feedback by rescoring student actions under privileged context such as task skills. However, teacher preference alone does not establish whether an action advanced the t...

### [Security of Subagent Delegation in Coding Agents: Risk Depends on the Model and the Attack](https://arxiv.org/abs/2612.41615v1)

- **Authors:** Veysel Alevcan, Nuno Mateus-Coelho, Luís Miguel Campos
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Coding agents hand work to subagents, but it is unclear whether delegation adds security risk and which controls survive it. In a simulated repository we compared a single agent with a main agent that must delegate, on DeepSeek-V4.1-Flash (552 billion backbone parameters) and Qwen4-35B-A3B (35 billion, 3 billion active): a first study of 10,008 runs per model, then a confirmation study of 3,648 runs per model on n...

### [Solo or Spawn: Do Coding Agents Delegate When It Pays Off?](https://arxiv.org/abs/2612.41716v1)

- **Authors:** Xingdi Yuan, Zhengyan Shi
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Coding systems equipped with modern coding harnesses can delegate work to subagents. However, during task execution, developers have little visibility into whether delegation occurs or whether dividing the work actually saves time or money. We introduce Solo or Spawn (SoS), a small benchmark for evaluating delegation decisions across fifteen continuous integration (CI) repair tasks. We compare the strategies chose...

### [Spatial-RSI: Recursive Harness Evolution for Agentic Spatial Reasoning](https://arxiv.org/abs/2612.42406v1)

- **Authors:** Yi Ge, Junru Lin, Yinyi Luo, Xirui Li, Zhaolong Su, Jia-Bin Huang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Humans reason about space by abstracting a scene into a mental model, forming conjectures within it, and building on what has worked before. Existing spatial agents, by contrast, answer each question with a pre-composed workflow over a set of perception tools. These tools cover many capabilities, from grounding objects to recovering depth and motion. Which of them a given question needs is hard to tell, so a desig...

### [Teaching Coding Agents Engineering Judgment](https://arxiv.org/abs/2612.42393v1)

- **Authors:** Sushant Mehta, Nick Heiner, Edwin Chen
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Coding agents are trained and graded mostly on whether their code passes tests. Much of what separates a senior engineer from a capable one happens around the code: questioning a requirement nobody confirmed, covering the case a request implies and reporting only what was checked. We ask whether that judgment can be trained. We post-train GLM-5.3 with reinforcement learning on Surge AI's End-to-End Software Engine...

### [Team Agents for Multi-User Collaboration: Coordination Mechanisms and Governance](https://arxiv.org/abs/2612.42483v1)

- **Authors:** Jianxing Liu, Wan Huang, Siqi Meng, Yilin Xiao, Yu Liu, Lihong Wang, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language model (LLM) agents fall short in group workflows because single-user designs overlook distributed knowledge, diverging goals, and asymmetric decision authority. Team agents use one or more software agents to help interdependent human members coordinate information, shared state, and joint action. Yet adding agents does not guarantee better teamwork: without cross-stage governance, they can lose attr...

### [The Intelligence Control Plane: Optimizing Intelligence per Joule and per Dollar for Agentic Tasks](https://arxiv.org/abs/2612.42955v1)

- **Authors:** Jon Saad-Falcon, Avanika Narayan, Catherine Deng, Ravenor Davion, Elliot Slusky, Amirreza Zeinali, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Language model inference is shifting toward agentic tasks that run for hundreds of model turns, so deployments should be evaluated per completed task rather than per model query. Completing a task spans the models that run, the middleware that serves them, and the machines they run on. We call this decision space the Intelligence Control Plane and one instantiation within it an Intelligence System, and we measure...

### [Towards Everyday Egocentric Assistants: Benchmarking Memory Across Recurring Daily Experiences](https://arxiv.org/abs/2612.32646)

- **Authors:** Juhyun Park, Hyunjun Jang, Seungwon Lim, Sunghwan Kim, Junhee Cho, Dongwook Choi, et al.
- **Date:** 2026-12-19
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Powered by multimodal large language models, egocentric assistants on smart glasses promise to extend human memory by recalling details of daily life that people have forgotten. Yet everyday life is full of familiar routines whose details change from day to day. An assistant must distinguish these similar experiences and recall the right one when needed. Existing benchmarks rely on recorded histories, whose routin...

### [Transformer Depth Up-Scaling: An Infinite-Depth Perspective](https://arxiv.org/abs/2612.42705v1)

- **Authors:** Tianyi Han, Zicheng Qiu, Hongfeng Zhou, Dongdong Zhan, Zhensheng Di, Lili Jia, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Progressive training iteratively up-scales small checkpoints to reduce the cost of training large language models. We observe that, as base-model depth increases, layer concatenation leads to greater performance degradation immediately after up-scaling, whereas in-place stacking becomes more stable. Inspired by this depth-dependence trend, we consider an infinite-depth formulation of Transformers, treating depth u...

### [Understanding and Improving LLM Reasoning Reliability in Multimodal Geometry Proofs](https://arxiv.org/abs/2612.42926v1)

- **Authors:** Junyi Liu, Stanley Kok
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, LLM training and reasoning
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** Large language models (LLMs) have shown promising capabilities in mathematical reasoning, yet their reliability remains challenging due to reasoning failures in generated proofs. Geometry proof tasks further amplify this challenge as they require multimodal understanding of diagrams and texts and logically consistent intermediate reasoning. In this work, we first analyze LLM-generated geometry proofs to characteri...

### [Understanding Unfaithful CoT through the Think-Say Gap](https://arxiv.org/abs/2612.42162v1)

- **Authors:** Chenxiang Sun, Xiaoce Wang, Junxiao Yang, Shiyao Cui, Hao Zhou, Fandong Meng, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Chain-of-thought (CoT) provides a natural-language channel for monitoring large reasoning models. However, unfaithful CoTs can omit the real reasoning, leaving text-based monitors without evidence to identify problematic behavior. In this work, we investigate what happens inside a model when it produces an unfaithful CoT. Through counterfactual analysis, we identify a recurring think-say gap in unfaithful CoTs: a...

### [When and Why Gating Helps Attention](https://arxiv.org/abs/2612.41667v1)

- **Authors:** Chanuka Algama
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** In this version of the work, we compare a G1 position output gate against a learned sink logit in decoder-only Transformers. Both mechanisms lower held-out loss, but G1, with 8,224 extra parameters, does not bring any meaningful gain over the sink with only just 32 at this scale of 4.3M parameters. However, behind this small difference, our explorations revealed useful behaviours of G1. Much of what its gates depe...

### [When Thought Takes Hold: Persistent Reasoning Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2612.42852v1)

- **Authors:** Wenhao Yuan, Chenchen Lin, Jian Chen, Jinfeng Xu, Handi Chen, Zewei Liu, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, LLM training and reasoning
- **Tags:** Agentic AI, Agentic memory, LLM training and reasoning
- **Abstract summary:** Long-horizon LLM agents reason across multiple interaction rounds while incorporating new observations and intermediate results. However, crucial reasoning information may remain implicit in internal representations and be underutilized in subsequent computation, while final answers may fail to reflect conclusions established during reasoning. Existing approaches often preserve reasoning histories or extend contex...

### [When to Use the Solution: Preserving Exploration in On-Policy Self-Distillation for Reasoning Models](https://arxiv.org/abs/2612.42611v1)

- **Authors:** Tairen Zhang, Xueyi Zhang, Siqi Cai, Haizhou Li
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, LLM training and reasoning
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** Does knowing solution always lead to better supervision for reasoning models? On-policy self-distillation (OPSD) uses a solution-conditioned copy of the model to provide dense supervision on student-generated trajectories. However, preferences formed with solution maybe not appropriate at every reasoning state, particularly when model is still exploring competing continuations. Our experiments show that uniformly...

### [Where Rewards Lie](https://arxiv.org/abs/2612.42432v1)

- **Authors:** Samridh Aggarwal
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** The objectives of most machine intelligence systems are designed to mirror human judgement, and are installed in a reward. A goal in the reward can change what an agent comes to value, but not if applied at the action. In a single-agent task the two overlap, and where an objective is installed is treated as convenience. Here I show that when the objective is a function of another agent's outcome, this placement ma...

### [Who Verifies the Agent? Agent Work Recorded as Human Inflates the Measured Effects of Coding-Agent Adoption](https://arxiv.org/abs/2612.41889v1)

- **Authors:** Elena Udrescu, Alexandru Udrescu, Ana-Maria Suduc, Mihai Bîzoi
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Studies of what coding agents change on GitHub depend on knowing which work is human. Excluding bot accounts is not enough: Claude Code, Codex and Cursor open pull requests from the account of the person who runs them. We measure how much agent work recorded as human distorts results in more than 1,600 projects followed through adoption, and test it in 1,106 new projects in a stage registered on OSF. With only bot...

### [Bounding Token Divergence to Unlock Stable Reinforcement Learning for Large Language Models](https://arxiv.org/abs/2612.42394v1)

- **Authors:** Yan Sun, Jia Guo, Zhenyu Huang, Zihao Wang, Zujie Wen, Zhiqiang Zhang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Decoupled reinforcement learning from verifiable rewards (RLVR) relies on separate inference and training engines that, despite sharing identical weights, assign different token-level probabilities due to floating-point non-determinism and stochastic expert routing. The resulting importance-sampling corruption destabilizes policy-gradient training, particularly for Mixture-of-Experts (MoE) models. We first examine...

### [CAPS: Taming Failure Tails in RLVR Without Rewarding Surrender](https://arxiv.org/abs/2612.43236v1)

- **Authors:** Juntao Xu, Qichao Zhao, Zihan Wang, Ruicheng Zhang, Zhouyang Jiang, Hoi Fan Au, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Reasoning models trained with reinforcement learning from verifiable rewards (RLVR) spend a large share of their tokens on wrong answers: on DeepSeek-R1-Distill-Qwen-1.5B, failures consume 55% of per-suite benchmark tokens and 63.5% of training tokens, nearly 3x longer than correct ones. Effective length shaping must therefore tame failure tails without rewarding surrender. Auditing real RLVR rollouts exposes thre...

### [CORVA: Contract-Orchestrated Visual Agents for Machine Learning Engineering](https://arxiv.org/abs/2612.42961v1)

- **Authors:** Xin Xu, Ke Cheng, Yangru Huang, Hao Wang, Xun Liu, Qian Li, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Machine learning engineering agents automate model development by writing code, running experiments and refining candidate solutions. In visual tasks, this workflow must also preserve record identities, image geometry and evaluator formats as outputs pass between stages. A high validation score does not establish that exported predictions satisfy these requirements. The controller must decide whether to improve th...

### [Does Confidence Track Knowledge? Disentangling Generation, Verification, and Metacognition under Controlled Pretraining Exposure](https://arxiv.org/abs/2612.42613v1)

- **Authors:** Haijiang Li, Yuanchao Zhu, Weijie Ren, Yi Zhang, Chengyu Lyu, Cangqi Zhou, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** When two language models give different answers to the same question, can their confidence tell us which one to trust? Both models may recognize a difficult question even if only one of them can solve it. At three scales, we compare models of identical architecture pretrained on text with or without an elementary school grade filter. Beyond the elementary curriculum, the math specialists with filtered pretraining...

### [Editable XRL: Toward Bidirectional Human-Agent Alignment of Rational Decision-Making with Markov Tree Explanations](https://arxiv.org/abs/2612.43451v1)

- **Authors:** Haoyang Chen, Thanh Vinh Vo, Tze Yun Leong, Brian Y Lim
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Explainable AI (XAI) aids understanding of AI, yet current methods target discriminative tasks (e.g., recognition) and are misaligned with agentic systems that perform rational decision-making. Inspired by operations research, we adopt an aligned Markov decision tree representation. Instead of splitting by features, it branches a decision over actions, examining their consequent values based on probabilities acros...

### [EffConf: Efficient Confidence Calibration for Large Language Models](https://arxiv.org/abs/2612.43378v1)

- **Authors:** Zihan Zhu, Qiongkai Xu
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Enabling large language models (LLMs) to accurately express confidence in their answers is essential for reliable decision-making, yet current LLMs often verbalize high confidence in incorrect answers. Confidence calibration aims to address this mismatch, but a practical calibrator should also be (1) efficient, adding negligible cost to every query, and (2) broadly applicable to both white-box and black-box LLMs,...

### [FudeScript: A Drawing Language for AI Agents with Programmable and Shareable Brushes](https://arxiv.org/abs/2612.42543v1)

- **Authors:** Ko Fujimura
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** AI agents draw by writing code, usually in languages made for people, such as SVG or p5.js. Such programs give little direct support for natural-looking marks, or for passing a drawing tool that one agent has worked out to another. We present FudeScript, a small drawing language for agents in which a brush is itself a short program in the language. A brush receives a path and returns marks. Once named, it is calle...

### [Hierarchical Causal Distillation: Selecting Sufficient Causal Supervision](https://arxiv.org/abs/2612.41933v1)

- **Authors:** Jacqueline C. K. Lam, Victor O. K. Li, Yang Han, Tingyu Mo, Jon Crowcroft
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Distilling a large language model (LLM) requires choosing which aspects of its computation a smaller student should preserve. A student can match its teacher's answers yet respond differently when an intermediate value changes. We introduce Hierarchical Causal Distillation (HCD) to select supervision that preserves the teacher's responses. HCD trains students with different combinations of supervision on answers,...

### [How Good Must a Detector Be? Graded Failure Detection for LLM Multi-Agent Systems](https://arxiv.org/abs/2612.42216v1)

- **Authors:** Sami Rashid, Md Akil Raihan Iftee, AKM Mahbubur Rahman, Sajib Mistry
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Recent LLM-based multi-agent systems use detectors to identify erroneous messages and trigger interventions such as discarding, regenerating, or revising. However, detectors are typically evaluated as classifiers or by end-task gains in a single configuration, leaving unclear whether interventions based on imperfect predictions actually improve the system's final answer. Missed errors can propagate across agents,...

### [Human-Centered Reinforcement Learning](https://arxiv.org/abs/2612.43363v1)

- **Authors:** Stephanie Milani
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Artificially intelligent (AI) agents are increasingly entrusted with making decisions in medium- to high-stakes domains such as healthcare, education, transportation, and cybersecurity. Reinforcement learning (RL) offers a natural and powerful framework for training such agents through experience, but key barriers to deployment and adoption remain. First, a capable RL agent can behave in ways that violate human ex...

### [Hy3DUniverse: Benchmarking Coding Agents for 3D Creation](https://arxiv.org/abs/2612.42043v1)

- **Authors:** Peizhong Gao, Fenghang Guo, Yifei Zhao, Muyu Liu, Yichi Liu, Yue Song, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We introduce Hy3DUniverse to explore the current limits of 3D creation by coding agents. Across Blender, Three.js and Unreal Engine, the tasks cover Individual Assets, Scene Composition and Dynamic and Interactive Content. They draw on six capabilities, from modelling geometry to coordinating motion and responding to user input. For each task, we design views and actions that reveal whether the result meets its re...

### [Infinite-Width Limit of Transformers via Tensor Programs](https://arxiv.org/abs/2612.43392v1)

- **Authors:** Tansheng Zhu, Jian Li
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Infinite-width limits provide tractable descriptions of neural network computations at random initialization. Tensor Programs (Yang, 2019) provide a common framework for such analyses, but their original attention formulation uses $1/n$-scaled scalar dot-products with dimensionality $n$, which differs from the standard $1/\sqrt{n}$ scaling (Vaswani et al., 2017). In this paper, we introduce a tensor program langua...

### [Intent Debt Paid, Cognitive Debt Remains: An Empirical Study of Developer Understanding and Intent Traceability in Pre-Coding Review for LLM Coding Agents](https://arxiv.org/abs/2612.41683v1)

- **Authors:** Haotian Liu, Mingyue Zhang, Nianyu Li, Jialong Li
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Context. Before coding begins, developers can review an agent's account of the task and make implicit requirements explicit. Objective. We examine which gaps persist in the account (intent debt) and in developers' understanding (cognitive debt). We trace requests into patches and tests. Method. Twenty-four participants each reviewed accounts of three tasks, presented as prose or source-linked constraints. We compa...

### [Mild Joint Perturbations of Attention Keys for Sequence Regression](https://arxiv.org/abs/2612.41949v1)

- **Authors:** Shaoqi Wang, Siwei Lou, Dali Gao, Yuelin Yang, Chunjie Yang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** When several observations in a sequence convey much the same information, the response alone gives little guidance on how to weight them. We use this freedom to regularize a Transformer by making mild joint perturbations to its attention keys. Each time the model encounters a sequence, we draw a function from a Gaussian process to vary the keys of similar observations together. The queries then weight the same val...

### [Phased Norm-Gated Weight Decay for Faster Grokking](https://arxiv.org/abs/2612.41913v1)

- **Authors:** Hoang-Thang Ta
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Grokking is the delayed jump from memorization to generalization on small datasets trained for many steps. On the standard benchmarks, we show that one of two factors dominates the delay. With a standard initialization, the timing of weight decay matters most: decay applied before memorization can prevent it, and decay that stays weak afterwards keeps the model in the memorizing solution. With an enlarged initiali...

### [PhyStory Technical Report: Persistent Chronological Memory and Real-Time Egocentric World Modeling](https://arxiv.org/abs/2612.42818v1)

- **Authors:** Yijie Xu, Sicheng Hu, Hongyang Cheng, Meihao Fan, Hao Jiang, Gyeryung Oh, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** Hands change the world; cameras only look at it. An egocentric world model must therefore remember not only where things are but what happened to them, such as which drawer was opened or what went into a cup, long after those objects leave the view. Most long-horizon video world models build a retrieval rule such as...

### [Pointwise KL Clipping and Late-Training Drift in On-Policy Self-Distillation](https://arxiv.org/abs/2612.42562v1)

- **Authors:** Shangquan Sun, Ting Gong, Ruoyu Chen, Siyuan Liang
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** On-policy self-distillation (OPSD) fine-tunes a reasoning model on its own sampled solutions, with the same model, shown the reference solution, acting as the teacher. Its gains are fragile: accuracy improves for about a hundred steps and then falls. Training Qwen3-1.7B and 4B with LoRA on competition math, we find two properties of the recipe that shape this behaviour. First, the published loss caps every term of...

### [Rethinking Evaluation in Preference-Conditioned Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2612.43053v1)

- **Authors:** Asad Jeewa, Deshendran Moodley, Jonathan Shock
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Current evaluation practices in preference-conditioned multi-objective reinforcement learning (MORL) overlook the defining aspect of these methods, whether learned solutions are realised under appropriate preferences, as most methods are evaluated solely on solution quality and diversity. To address this, we present an evaluation framework that combines standard MORL metrics with existing controllability measures,...

### [RightCall: Routing Agentic Vision by Track Record, Not Tool Descriptions](https://arxiv.org/abs/2612.43463v1)

- **Authors:** Zhipeng Chen, Yumeng Liu, Ge Gao, Ruixi Zhou, Keliang Chen, Ke Yu, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Vision is turning agentic: rather than answer in one pass, a multimodal model plans, calls specialist vision tools, and reasons over what they return. The premise is that more specialists make a more capable agent. We show that it can fail. Given the same 9B backbone and 59 tools, two recent frameworks, OctoTools and ToolScope, average below the backbone alone; and the backbone, picking among ten tools per functio...

### [Same Math, Different Paths? How Training Data Shapes Reasoning](https://arxiv.org/abs/2612.41943v1)

- **Authors:** Xinshuai Guo, Jiayi Kuang, Yinghui Li, Haojing Huang, Zheng Xie, Hai-Tao Zheng
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reinforcement learning (RL) has substantially advanced the mathematical reasoning capabilities of Large Language Models (LLMs). However, how the domain composition of training data shapes target-capability amplification remains unclear. Motivated by the field-atomic perspective, we study how the source of supervised fine-tuning (SFT) data affects reinforcement learning (RL) gains in a target domain. Beyond final p...

### [Tarot: Optimizing RL Post-Training with Predictive Filter and Group-Utility-Aware Scheduler](https://arxiv.org/abs/2612.41639v1)

- **Authors:** Gangmuk Lim, Aneesh Durg, Brighten Godfrey, Christopher J. Rossbach, Aashaka Shah, Roshan Dathathri
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Large Language Models (LLMs) are post-trained with Reinforcement Learning (RL) to improve their performance on specific tasks. In group-based RL methods, rollout generates multiple trajectories per prompt, forming a group; during training, the model learns from differences in the rewards among trajectories in the same group. Prior systems reduce the time to complete a trajectory or a group, but groups where all tr...

### [Training Deep Networks as Teams of Reinforcement Learning Agents](https://arxiv.org/abs/2612.41475v1)

- **Authors:** Stephen Chung, Wenyu Du
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Backpropagation powers modern deep learning, yet it requires a separate backward pass through differentiable activations, leaving biologically motivated rules behind at scale. Prior work introduced Weight Maximization (WM), a local, backward-phase-free alternative that treats each stochastic binary neuron as a reinforcement-learning (RL) agent rewarded for increasing its outgoing weights. However, it has been show...

### [W3C: Learning Who-What-When Coordination for Heuristic Lifelong Multi-Agent Path Finding in Warehouse Automation](https://arxiv.org/abs/2612.43337v1)

- **Authors:** Yang Shen, Zhenyi Yi, Ziyi Zhao, Yingtao Ren, Lijun Sun, Linrong Shi, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Lifelong Multi-Agent Path Finding (LMAPF) requires a large fleet of agents to execute continuous task streams within strict runtime budgets. Priority-based heuristic solvers provide efficient collision avoidance, but their handcrafted priority schemes can limit throughput under congestion. Learning-based methods suffer from heavy training overhead, limited generalization, and scalability bottlenecks. Learning to a...

### [When Debiasing Changes the Answer: Context, Bias, and Culture in Japanese LLMs](https://arxiv.org/abs/2612.41951v1)

- **Authors:** Iffat Maab
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** A lower social-bias score does not necessarily indicate more reliable behavior, especially when a correct answer depends on contextual or culturally grounded evidence. We evaluate various Japanese-capable large language models under six inference-time reasoning and debiasing procedures on JBBQ and SOBACO. Our analysis separates ambiguous from disambiguated contexts, bias-focused from culture-focused items, and agg...

### [Who Watches the Trader? A Control Architecture and Factorial Simulation for LLM/Agentic AI Safety in Financial Decision-Making](https://arxiv.org/abs/2612.43316v1)

- **Authors:** Naresh Tiwari
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** LLM agents are moving from summarising markets to acting in them, so a manipulated or stale-data trading agent can create irreversible financial positions. We propose WATCHER, a seven-layer control architecture--Witness, Authorize, Throttle, Corroborate, Halt, Evaluate, Record--in which safety-critical controls are enforced outside the LLM in deterministic code. We define a factorial evaluation protocol crossing c...

### [Active Rule Discovery for Data Agents via Equality Queries](https://arxiv.org/abs/2612.43406v1)

- **Authors:** Meimei Zhang, Wanru Shao, Xinang Li, Lu Li, Hong Lei, Ximing Wen, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Data agents can generate several programs to compute a business metric, yet the programs may agree even when they all misinterpret the same rule. We ask how an agent can detect and learn from these errors when a reconciliation service keeps report totals confidential and reveals only whether they match. Our agent swaps values between records to construct pairs of tables for which every program predicts a tie. If t...

### [Agentic AI for Wireless Communications Research: Current State, Domain Challenges, and Future Horizons](https://arxiv.org/abs/2612.42315v1)

- **Authors:** Anass Sedrati, Meesam Jafri, Boyu Ning, Zhe Wang, Mahmoud Zaher, Emil Björnson
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** The rapid advancement of agentic artificial intelligence (AI) is reshaping scientific innovation. Our survey of 310 respondents, mostly working in wireless communications, shows that about three-quarters already use AI tools for research on a near-daily basis, mainly for writing, learning, and coding, while hallucinations and the erosion of research skills are their main concerns. However, moving from such assisti...

### [An Autonomous Discovery Agent for Detecting Text-to-Image Entity Hallucination in Weight Space](https://arxiv.org/abs/2612.43164v1)

- **Authors:** Zixuan Qin, Leilei Gan, Sheng Guo, Fei Wu
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Prompted to depict a maraca, FLUX.1-dev can render a realistic-looking pear. Can we anticipate such entity hallucinations before generating an image? We introduce a weight-space agent that autonomously discovers training-free detectors for text-to-image models by inspecting weights, tracing activations, and testing mechanistic hypotheses. When an intervention in FLUX.1-dev turns a bearded iris into a bearded man,...

### [CacheWhisper: Efficient Latent Communication for Multi-LLM Collaboration via Cache Sketch Sharing](https://arxiv.org/abs/2612.41954v1)

- **Authors:** Yibin Wang, Hongcheng Li, Xiaoyan Gu, Rong Yin, Yanwei Liu, Weiping Wang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Multi-LLM collaboration has emerged as a promising paradigm for solving complex tasks with complementary model capabilities. Existing collaborative systems predominantly rely on text-based communication, which suffers from decoding latency, semantic loss, and growing context overhead. Recent studies have explored cache-level latent collaboration methods, which enable richer semantic transfer by sharing KV caches a...

### [CHCL: A Cross-Modal Framework for Continual Learning Across Heterogeneous Tasks](https://arxiv.org/abs/2612.43227v1)

- **Authors:** Mengting Hu, Xuan Li, Zhixin Han, Peiyu Xu, Zhiyuan Guang, Xiaoru Zhang, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Continual learning has emerged as a critical research direction, enabling models to adapt to new tasks without forgetting previously acquired knowledge. While notable progress has been made, existing studies typically assume both a homogeneous modality configuration and a uniform prediction interface. This overlooks a practical scenario where models must sequentially learn tasks that transition from text-only to m...

### [Dissecting PEFT-Based Continual Learning: From Expert Training to Inference](https://arxiv.org/abs/2612.42732v1)

- **Authors:** Eric Nuertey Coleman, Julio Hurtado, Vincenzo Lomonaco
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** In class-incremental learning, a model learns new classes one task at a time and must recognize all previously learned classes without knowing which task a test image belongs to. A common approach uses parameter-efficient fine-tuning (PEFT) to train a lightweight module, called an expert, for each task while keeping the pretrained network frozen. Existing methods often differ in both how they train these experts a...

### [Drift, Computation, and Prediction: Toward an Optimization Foundation for Continual Learning](https://arxiv.org/abs/2612.43520v1)

- **Authors:** Yury Demidovich, Peter Richtárik
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Continual learning must choose which observations to retain and how much optimization to perform as their distribution changes. We study both choices in noisy regression with a drifting coefficient and an idealized optimizer: exact ball-proximal calls, whose radius is a step size times the gradient norm. With changing feature covariance and irregular arrivals, a window of recent batches attains the minimax predict...

### [EvoPart-Agent: Artifact-Grounded Agentic Refinement for Multi-Fidelity 3D-IC Partitioning](https://arxiv.org/abs/2612.42749v1)

- **Authors:** Haoyu Wang, Zixuan Li, Fan Hu, Xinyue Wu, Xiaotian Zhao, Xinfei Guo
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Refining logic-to-tier assignments in three-dimensional integrated circuits (3D ICs) requires optimizing physical quality beyond structural cut objectives. Structural proxies are inexpensive but offer limited physical fidelity, whereas detailed evaluation incurs substantial computational cost. The challenge is to identify promising edits and use physical feedback to guide subsequent search. We present EvoPart-Agen...

### [GSAC: Guided Soft Actor Critic using Heterogeneous Demonstrations](https://arxiv.org/abs/2612.41519v1)

- **Authors:** Banafsheh Karimian
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning (RL) has shown considerable success in a wide range of decision-making problems, yet it often suffers from slow learning and sample inefficiency. Learning from demonstrations can alleviate these limitations by incorporating knowledge from other agents into the learning process. However, most existing approaches assume that demonstrations are collected from agents performing the same task as...

### [How Programmable Is a Neural Network? A Theory of Sparse Weight Editing](https://arxiv.org/abs/2612.41978v1)

- **Authors:** Zixi Wang, Houru Jiang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Continual learning, Foundational advances
- **Tags:** Continual learning, Foundational advances
- **Abstract summary:** Two networks can make exactly the same predictions and still differ in what a single weight change can achieve. We compare the best $k$ writes before and after reparameterization, holding fixed the size of the update and the allowed change in protected behavior. The gain depends on how many original weights the writes can reach together. We give a sharp bound for grouped-query attention and solve the inverse probl...

### [Longer Company, Lower Scores: Neighbor-Length Contamination in Batched LLM-as-Judge Scoring](https://arxiv.org/abs/2612.42635v1)

- **Authors:** Junzhe Jiang, Mingzhe Li
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large language models are widely used as pointwise judges that assign each response an absolute score; in batched pointwise scoring, several candidates are scored together in a single call. Unfortunately, such scores are not intrinsic to the response being rated, and several well-studied biases concern that response itself or its position in the prompt. Specifically, we show that a byte-identical response scores l...

### [MolDiscoveryBench: Can AI Agents Make Drug Discovery Decisions from Real Experimental Data?](https://arxiv.org/abs/2612.43443v1)

- **Authors:** Robert Wang, Hejia Geng
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** A discovery team may need to nominate the right molecules, predict their properties within tolerance and preserve their ranking in a new experimental setting. MolDiscoveryBench asks how often language-model agents meet such requirements together. Each of its 100 tasks reconstructs a decision from a published campaign in one of six R&D areas. The agent receives the evidence available at that point. A verifier check...

### [Reducing Hallucination in Turkish Tax-Ruling Question Answering: Agentic versus Vanilla RAG at Two Model Scales](https://arxiv.org/abs/2612.42876v1)

- **Authors:** Erdem Atak, Zeynep Bakanoğulları, Ahmet Baran Dinçoğuz, Hakan Emekçi, Murat Karakaya
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** In legal and tax question answering a system must not invent answers: refusing beats a confident wrong answer. Retrieval-augmented generation (RAG) lowers but does not remove this risk, and sensitive legal data often forces the use of small local models. We ask whether an agentic RAG pipeline hallucinates less than a vanilla single-pass baseline while still answering answerable questions. Over a curated question a...

### [ReFrame: Elastic Expert-KV Memory Sharing for Mixture-of-Experts Serving](https://arxiv.org/abs/2612.41967v1)

- **Authors:** Bo Liu, Zhaozong wang, Yu Zhang, pengfei gao, Yupeng Wei, Yongping Zhang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** In large mixture-of-experts serving systems with limited GPU memory, expert weights and key-value (KV) state compete for capacity, yet most existing systems statically partition this memory between them. Since only a subset of resident experts is activated per token, substantial expert memory can remain underutilized. Therefore, static GPU memory partitioning prevents the underutilized memory from being used by th...

### [Sci-Universe: Scaling Verifiable Scientific Environments via Trajectory Rewinding](https://arxiv.org/abs/2612.43389v1)

- **Authors:** Yuxuan Cai, Jie Zhou, Yutao Yang, Zhilong Ge, Xinzhi Wang, Yuting Shao, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** Autonomous scientific agents need executable, deterministically verifiable environments pairing a researcher's specification, a pre-task workspace, and offline checks. Unlike software engineering, where public pull requests provide issues, repositories, and tests, computational science relies on specialized empirical data and brittle toolchains that resist a priori synthesis and rarely include tests. Scalable pipe...

### [SciEnv-Paper: Scaling Verifiable Scientific Environments from 10K+ Top-Tier Papers with Paired Code and Data](https://arxiv.org/abs/2612.43247v1)

- **Authors:** Yuting Shao, Yutao Yang, Jie Zhou, Han Guo, Xinzhi Wang, Yuxuan Cai, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** Training and evaluating scientific AI agents requires large-scale, verifiable environments grounded in real research. Yet existing suites remain small or manually curated, focus on AI/ML papers or synthetic simulators, or forgo code execution and deterministic grading. We introduce SciEnv-Paper, an asset-verified corpus and automated synthesis framework that compiles Nature-, Science-, and Cell-family (NCS) papers...

### [SOLAR-MA: Automated ReAct with Planning-Time Determinism and Bounded Repair](https://arxiv.org/abs/2612.41797v1)

- **Authors:** Mo Zhang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language model (LLM) agents remain expensive and brittle on long-horizon tasks that combine transient tool failures, missing capabilities, conflicting inputs, and multi-step tool use. Standard ReAct asks the model to decide the next action after every observation, while one-shot planners commit to a long route before observing real tool outputs. We present SOLAR-MA, a plan-centric multi-agent framework that...

### [The Dynamics of Tsallis-INF in Stochastic Bandits: Characterizing Logarithmic Regret via a Markov Process Limit](https://arxiv.org/abs/2612.42828v1)

- **Authors:** Charles Riou, Junya Honda
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Follow-the-regularized-leader policies such as Tsallis-INF are near-optimal in both adversarial and stochastic bandits, but their behavior in stochastic environments is not well understood beyond regret upper bounds. In this paper we study Tsallis-INF with the importance-weighted estimator for two-armed stochastic bandits. We show that the difference of the cumulative loss estimates per round is asymptotically des...

### [Using Automated Corrective Feedback for Self-Directed Learning in EFL Writing](https://doi.org/10.58830/ozgur.pub1802.c7958)

- **Authors:** Fatma KİMSESİZ
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Automated corrective feedback (ACF) tools have become prevalent in English as a foreign language (EFL) writing alongside advances in artificial intelligence (AI). Offering instant and detailed feedback, ACF tools assist users to strengthen their written texts. However, the pedagogical value of these tools largely depends on learners’ engagement with them. This chapter addresses how EFL learners can use ACF tools t...

### [What Does Mamba Forget, and When? Per-Concept Memory Half-Lives in the State of Selective State Space Models](https://arxiv.org/abs/2612.42536v1)

- **Authors:** Nuraj Rimal, Pratyush Acharya, Abin Timilsina, Habish Dhakal, Piyush Mohan Bhattarai
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic memory, Foundational advances
- **Tags:** Agentic memory, Foundational advances
- **Abstract summary:** A state space model (SSM) such as Mamba keeps a fixed-size recurrent state, so it must discard information as context grows. Prior work has measured when Mamba's state loses information, but not what kind of semantic content goes first. We measure a memory half-life for six concept types (three kinds of facts, sentiment, user opinion, and topic) after up to 4,096 tokens of unrelated text, in Mamba-1 (130M-2.8B) an...

### [ACE: Pluggable Adaptive Context Elasticizer across Agents](https://arxiv.org/abs/2606.31564v1)

- **Authors:** Ning Liao, Zihao Long, Xiaoxing Wang, Xue Yang, Yaoming Wang, Ziyuan Zhuang, et al.
- **Date:** 2026-06-30
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** The increasing complexity of agentic tasks has led to rapidly growing trajectory lengths, which poses significant challenges for large language model (LLM) based agents with fixed context windows. Existing context management techniques, such as truncation and summarization, suffer from inherent inflexibility and irreversibility: once information is discarded or compressed, it cannot be recovered even when it becom...

### [Clotho-v1.x: Harness Learning as World Model Refinement from Expert Feedback](https://arxiv.org/abs/2612.41867v1)

- **Authors:** Thomas Yang, Quanyi Li, Huanrong Liu, Beining Yang, Xudong Chen, Runfa Chen, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Life scientists need to turn scientific questions and data into reliable analyses, but assembling specialised tools and managing computational workflows remain substantial barriers. We introduce Clotho, a scalable and evolving agentic workbench for the life sciences. To improve scientific reliability and efficiency, we propose harness learning, which uses expert feedback to refine the agent's implicit world model...

### [DriveTime-R1: Enhancing VLMs for Temporal Grounding in Autonomous Driving Scenarios via Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2612.43208v1)

- **Authors:** Shahin Atakishiyev, Housam Babiker, Mi-Young Kim, Randy Goebel
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Vision-language models (VLMs) have recently attracted widespread attention in autonomous driving due to their impressive performance across a variety of perception, planning, and control tasks. Despite these capabilities, the temporal grounding ability of VLMs in autonomous driving scenarios remains underexplored. We introduce DriveTime-R1, to our knowledge the first VLM for video temporal grounding in autonomous...

### [FrameRA: Frame-Anchored Low-Rank Adaptation for RLVR](https://arxiv.org/abs/2612.41670v1)

- **Authors:** Meijia Chen, Hao Li, Rui Zhang, Zichen Yuan, Donghan Li, Yufan Zou, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) improves reasoning through small, directional updates. Existing rotation-based adapters normalize their low-rank factors before rotation, allowing the gains to drift in the model's input coordinates. We propose FrameRA (Frame-Anchored Low-Rank Adaptation), which normalizes the effective low-rank projection after rotation to anchor the constraint in the input fr...

### [ImiAgent: Geometry-Grounded Agentic Imitation for Robotic Manipulation](https://arxiv.org/abs/2612.41945v1)

- **Authors:** Hung Mai, Hanh Nguyen, Tuan Do, Bin Zhu
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Reference demonstrations convey rich interaction constraints, yet existing robot agents often struggle to translate them into precise actions or resort to shortcuts that satisfy task success without faithful imitation. We introduce ImiAgent, a geometry-grounded agentic imitation framework that transfers demonstrated relations to the current scene through geometric tools and learns how to imitate through practice a...

### [LLMs and Formal Grammar](https://arxiv.org/abs/2612.42512v1)

- **Authors:** Daisuke Bekki
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Do large language models (LLMs) genuinely understand language, or are they merely stochastic parrots? We take the position that this is a false dichotomy. Externally, the token-generation process of an LLM is faithfully described as a finite automaton; internally, we argue, the Transformer is best understood as implementing a bounded parser for context-free grammars (CFGs). We defend this position by drawing toget...

### [MemLoop: Agentic Long-Video Understanding with Active Multimodal Memory](https://arxiv.org/abs/2612.41569v1)

- **Authors:** Yifan Jiang, Jayakrishnan Unnikrishnan, Rohit Gupta, Zhimin Chen, Bhagyashree Puranik, Rui Zhao
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Long video understanding remains challenging, as models often fail to capture dispersed evidence and long-range temporal dependencies due to limited context. Existing works mitigate this with two kinds of agentic frameworks: text-retrieval frameworks convert the video into text in advance for the model to retrieve from, but can miss visual evidence, while frame-retrieval frameworks let the model call tools to samp...

### [Owned Units at Scale: Zero-Forgetting Continual Learning with gov_mask on a 763-Billion-Parameter Mixture-of-Experts Model](https://doi.org/10.5281/zenodo.25700437)

- **Authors:** Frank Morales
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Title:Owned Units at Scale: Zero-Forgetting Continual Learning with gov_mask on a 763-Billion-Parameter Mixture-of-Experts Model Author: Morales Aguilera, Frank Affiliation: Sovereign Machine Laboratory (SOMALA), Montreal, Canada ORCID: 0009-0003-9528-0745 Publication date: 2026-12-27 Description: gov_mask learns tasks in sequence by giving each task a small set of adapter units, chosen by the utility signal of co...

### [What Does Straight-Through SGD Converge To? Rounded Activations and Quantized Weights](https://arxiv.org/abs/2612.41547v1)

- **Authors:** Arian Eamaz
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Networks with few-bit weights and activations are cheap to run but hard to train, because the derivative of rounding is zero almost everywhere. The standard remedy is the straight-through estimator (STE), a deliberate fiction in which the forward pass rounds and the backward pass ignores the rounding. Although the STE has trained one-bit language models, its steps do not follow the gradient of the loss, and standa...

### [Agreement Where It Counts: LLM Judge Validity at the Decision Boundary](https://arxiv.org/abs/2612.43286v1)

- **Authors:** Vignesh Balaji, Melvin Smith Sam Bruce
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** LLM judges are often validated using aggregate agreement with human ratings and then used to make preference or pass/fail decisions. We ask whether aggregate agreement characterizes performance near the decision boundary. Across six judges and two public datasets, MT-Bench and HelpSteer2, agreement is consistently lower on close calls defined before judge execution: by 47-51 percentage points on MT-Bench and 12-15...

### [PHI-DQN: Progressive-Horizon In-Context Fitted Q-Iteration for Deep Q-Network](https://arxiv.org/abs/2612.42764v1)

- **Authors:** Junghun Lee, Minseo Kim, Yujeong Han
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Deep Q-Networks (DQN) can be sample-inefficient during early training, while TabPFN-based in-context fitted Q-iteration (FQI) faces limitations in extending its reward horizon. We propose PHI-DQN, a teacher-student framework that integrates in-context FQI into DQN training. PHI-DQN progressively extends the teacher's effective reward horizon through warm starts and employs value clipping and large-margin loss to m...

### [Study 3: Do goalless LLM agents with memory get stuck repeating themselves? Data, code and results (v1)](https://doi.org/10.5281/zenodo.25687822)

- **Authors:** Paulius Padroštis
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Data, code and results of Study 3 of an independent research project on what open-weight language models do when run as autonomous agents with no assigned task (no tools, internet or human contact). Pre-registered on OSF: https://osf.io/d2xb6 . Design: each agent lives for 10 sessions of 20 cycles under an "independ...

### [Adaptive Diversity-Based Allocation for Reasoning](https://arxiv.org/abs/2612.43063v1)

- **Authors:** Aniket Anil Wagde, Aadirupa Saha, Branislav Kveton
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Chain of thought reasoning (CoT) and multi-chain reasoning (MCR) are advanced prompting techniques where the LLM responds conditioned on reasoning paths. More reasoning paths increase the quality of responses but also increase the computational cost, due to both generating and utilizing them. In this work, we study the problem of adaptive diversity-based allocation for reasoning. The objective is to adaptively all...

### [Are Engrams in Large Language Models the Same?](https://arxiv.org/abs/2612.42002v1)

- **Authors:** Xiaoce Wang, Weihan Meng, Junxiao Yang, Han Zhong, Minlie Huang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic memory, Foundational advances
- **Tags:** Agentic memory, Foundational advances
- **Abstract summary:** Many recent large language models have adopted conditional memory modules similar to DeepSeek's Engram. But do they play the same role across models? Their effects on reasoning differ sharply. Surprisingly, shuffling Engram entries leaves reasoning accuracy nearly unchanged on average, with moderate drops in both Qwen models and consistent gains for Hy4-Flash. This indicates that current LLMs with Engrams may not...

### [Beyond Answer Correctness: Executable Derivation Faithfulness for Urban Spatial Reasoning](https://arxiv.org/abs/2612.42497v1)

- **Authors:** Yixuan Wang, Pengyang Wang
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Urban spatial reasoning typically relies on external tools to acquire spatial evidence and on multi-step derivations to reach final decisions. However, answer correctness does not imply derivation faithfulness: models may produce correct answers despite misusing spatial evidence or making errors in intermediate derivations. Outcome-only evaluation and training cannot distinguish these trajectories from faithful on...

### [BIRD: On-Policy Reasoning Distillation for Efficient Embodied AI](https://arxiv.org/abs/2612.42716v1)

- **Authors:** Alessandro Sestini, Florian Fuchs Joakim Bergdahl, Amir Baghi, Jean-Philippe Barrette-LaPierre, Linus Gisslén
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large Language Models (LLMs) have demonstrated strong reasoning capabilities that raise hopes for their use for embodied AI. However, their computational cost limits real-time, on-device deployment. Smaller models provide efficiency but fall short on reasoning-intensive tasks. We propose Behavioral Inference and Rea...

### [Did My Injection Work? The Execution-Feedback Gap in Black-Box Indirect Prompt Injection](https://arxiv.org/abs/2612.41719v1)

- **Authors:** Zhengqing Liu, Han Fang, Zehua Ma, Kejiang Chen, Weiming Zhang, Nenghai Yu
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Adaptive indirect prompt injection (IPI) relies on feedback to determine whether an attack has succeeded and how it should proceed. Yet receiving feedback does not necessarily reveal whether an injection has worked. In black-box settings with limited execution visibility, a target agent may execute an injected action while reporting only the legitimate user task, or claim completion without fulfilling the attack g...

### [EAR -- Explain and Rank: a criteria-based Reinforcement Learning pipeline for GEC Feedback Comment Generation](https://arxiv.org/abs/2612.41895v1)

- **Authors:** Alexey Sorokin, Regina Nasyrova
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** We propose EAR -- a reinforcement learning~(RL) pipeline for generating Grammatical Error Explanations (GEE). By developing a multi-criteria, prompt-based ranking reward, we implement a multistage RL process, comprising teacher distillation, rejection sampling and pairwise RL, applied to the Qwen3-4B-Instruct model. Our results show that the fine-tuned model outperforms both the teacher model and expert human anno...

### [Event-Triggered Near-Optimal Tracking Control for Roll-to-Roll Slot Die Coating Systems via Disturbance Observer and Actor-Critic Learning](https://arxiv.org/abs/2612.42086v1)

- **Authors:** Zhonghao Sun, Hao Ji, Tengyang Gong, Hanbo Ma, Ningwei Bai, Zezhi Tang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** This paper regulates wet film thickness in roll-to-roll slot die coating, a pre-metered process perturbed by periodic gap and pump-rate oscillations. The contribution is an event-triggered, near-optimal regulator that uses the line's only measurement, the mean grey level of backlit web images, and learns its gain online without a probing signal. A third-order disturbance observer is recast in output-feedback error...

### [GRPO-MMS: A Cross-Generator Benchmark and Multi-Granularity Reward Learning for Multimodal Scam Detection](https://arxiv.org/abs/2612.43436v1)

- **Authors:** Zhengchao Huang, Wenjing Duan, Jiaran Li, Zhehan Kan, Wenming Yang
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Scammers can hide deceptive instructions in images that text-only detectors overlook. We propose GRPO-MMS (GRPO for MultiModal Scam Detection), a framework that combines Group Relative Policy Optimization (GRPO) with a composite reward to detect scams from text, images, or both. We construct MMS-VQA, a multimodal fraud dataset containing 2,086 visual question answering (VQA) instances across eight categories and t...

### [Limited Benefits of Artificial Language Pre-pretraining in Low-Resource Settings: Evidence from 19 Languages](https://arxiv.org/abs/2612.42366v1)

- **Authors:** Francesca Padovani, Jaap Jumelet, Yevgen Matusevych, Arianna Bisazza
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Pre-pretraining language models on artificial languages has recently emerged as a way to induce structural biases that facilitate the learning of natural language. This strategy would be most valuable for low-resource settings, yet existing evidence is limited to English and a small set of other languages, and relies on large compute and data budgets. In this study, we test whether pre-pretraining benefits hold fo...

### [Shared DP Noise Inflates Shadow-Model Privacy Audits of Differentially Private LLM Adaptations](https://arxiv.org/abs/2612.41523v1)

- **Authors:** Mohammad Shahab Uddin, A M Mahmud Chowdhury
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Shadow-model membership inference attacks (MIAs), such as RMIA and the reference attack, are widely used to audit differentially private (DP) training. An audit should measure what an attacker can learn without knowing the randomness used in training, the same assumption behind the DP-SGD guarantee. If the shadow model is trained with the target's DP noise, it no longer does. We study the effect of shared noise on...

### [Sharpen-OPSD: Future-Mass-Guided On-Policy Self-Distillation from Sharpened Distributions](https://arxiv.org/abs/2612.42559v1)

- **Authors:** Yu Zhang, Linrui Xu, Ming Li
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Raising the probabilities of complete responses under a frozen base model to a power can improve reasoning without reference solutions, verifiers, or external teachers. On-policy power distillation aims to reproduce this sharpened distribution in a single autoregressive pass, removing the need for search at inference. A difficulty arises at every unfinished block boundary. The exact probability of a candidate bloc...

### [SLA-UCB: Retargetable LLM Routing Under Request-Level Outcome Constraints](https://arxiv.org/abs/2612.43348v1)

- **Authors:** Song Lai, Shunyu Yao, Ji Cheng
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Production LLM routers must satisfy service-level objectives that shift across tenants and incidents, including floors on quality, safety, or reliability and ceilings on cost or latency. Preference-tunable routers scalarize outcomes before learning, and we prove that scalar feedback imposes a rank barrier: no router trained on scalarized rewards can certify a constraint outside the span of its training weights. We...

### [Solvable Yet Lost: A Sharp Theory of Learning from Binary Rewards](https://arxiv.org/abs/2612.42525v1)

- **Authors:** Yihao He, Keyi Li, Quanyi Li, Linying Jiang
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** A policy can be updated many times on a solvable prompt and still lose it for good. Consider $P$ one-token prompts with initial success probability $1/2$ under a shared linear readout and unit features of pairwise inner product $-s/P$, where $0<s<1$. The exact mean iteration solves them all from zero, yet updating on two sampled responses with different rewards permanently loses a positive limiting fraction precis...

### [Transition Affinity: A Unified Notion of Geometry for LLMs and Text Corpora](https://arxiv.org/abs/2612.43441v1)

- **Authors:** Maxime Meyer, Zongmin Li, Yannis Montreuil, Caroline Chaux, Vincent Y. F. Tan
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Transformer next-token predictions induce an argmax partition of the embedding space, where each cell consists of representations for which a given vocabulary token has maximal logit. We first argue that this representation is a useful way to interpret a transformer. We then show that the geometry of this partition is governed by a simple phenomenon: the size of the contact region between two cells is highly corre...

### [VERDICT: Verification-based Diagnosis via Causal Topology for Multi-Agent Failure Attribution](https://arxiv.org/abs/2612.43098v1)

- **Authors:** Zhengan Zhao, Xia Wang, Kui Wu, Jaya Prakash Champati, Jonathan Sprinkle
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Figuring out which agent caused a multi-agent system (MAS) to fail and exactly when it happened is still a major challenge. Current methods often ask a large language model (LLM) to review execution logs and identify the responsible agent. The log alone cannot tell us what would have happened if a specific agent had acted differently. We developed VERDICT (VERification-based DIagnosis via Causal Topology), a deter...

### [Wide Sparse Networks at the Speed of Narrow Dense Ones: N:M Activation and Weight Sparsity for Off-Policy Reinforcement Learning](https://arxiv.org/abs/2612.41557v1)

- **Authors:** Isam Vrce, Andreas Kassler, Gökçe Aydos
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Off-policy agents accumulate dormant units during training. In TD3 on six MuJoCo tasks, 57% of the units of a dense 1024-unit network and about half of the second-layer units of the standard 256-unit network end training active. With N:M weights from the start, more activations stay positive, a sign of preserved plasticity, but dormant units remain about as common. We remove them instead of reviving them. Batch-sh...

### [Beyond Global Thresholds: Token-Level Calibrated Adaptive Parallel Decoding for Diffusion Language Models](https://arxiv.org/abs/2612.41959v1)

- **Authors:** Mingyu Cao, Liang He, Lingfei Qian, Yan Wang, Da Li, Xilu Wang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Diffusion language models (DLMs) are a promising alternative to autoregressive models because they can generate multiple tokens in parallel. However, they remain slow in practice because inference requires many denoising steps. Recent methods accelerate inference by using a fixed confidence threshold to decide which tokens can be decoded in parallel. Such methods implicitly treat confidence as having the same mean...

### [CORNER: Sample-Efficient Assignment of Language Models in Agentic Workflows](https://arxiv.org/abs/2612.43049v1)

- **Authors:** Aymen Echarghaoui, Ramesh Johari, Emily Fox
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Agentic workflows decompose a problem into stages, each of which can be run by a different language model. Using the most capable model at every stage can be too costly and may not be warranted as a lower-cost model may be sufficient for some stages. This motivates the search for a budget-aware assignment of models to stages. With $K$ stages and $L+1$ models there are $(L+1)^K$ model assignments to consider, and e...

### [Enhancing Learned Relevance Eviction with Temporal Optimization and Semantic Decision Models](https://arxiv.org/abs/2612.42192v1)

- **Authors:** Bahadır Tatar, Cevat Şener, Selahattin Çamiçi, Murat Özdemir, Yasin Çakır
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Long-horizon agents must decide which records to retain under a fixed storage budget before future queries are known. We extend Learned Relevance Eviction (LRE) by neutralizing its fitted log-length term, reallocating the token budget through temporal record exchanges, and using semantic decision scores from partial session views to adjust local rankings. At 20% WordPiece capacity on SubtleMemory, Length + Tempora...

### [FARO: Detecting Errors in Written Medical Answers from a Language Model's Final-Token Activations](https://arxiv.org/abs/2612.42585v1)

- **Authors:** Joe Logan, Alastair MacKinlay, Bassam Nuseibeh, Jonathan Claydon
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Language models state wrong medical answers as confidently as right ones, which leaves a reader little to go on. We show that a model's internal activity separates the two better than its outputs do. FARO (Final-token Activation Risk Output) reads the activations of one layer at the last token of a finished answer and returns the risk that the answer is wrong. It is a single weighted sum, trained only on whether p...

### [From Model Points to Capability Surfaces: Efficient Training-Free Interpolation via Speculative Decoding](https://arxiv.org/abs/2612.42267v1)

- **Authors:** Zhi-Kai Chen, Mohan Ding, Wei-Xiang Mao, Jian-Dong Liu, De-Chuan Zhan, Han-Jia Ye
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Existing model families typically consist of a small number of discrete pretrained models. Users seek flexible trade-offs between inference speed and model performance to suit their applications, but the available model variants offer limited choices. Training additional models to expand these choices is costly, constraining further expansion of model families. We therefore seek to broaden the speed-performance tr...

### [Generalist Policy for the k-Server Problem on Graphs using Deep Reinforcement Learning with Action-Value Decomposition](https://arxiv.org/abs/2612.41712v1)

- **Authors:** Iliyas Bektas, Ayan Mukhopadhyay, Aron Laszka
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** The online k-server problem on graphs is a fundamental computational problem that can model a wide range of real-world tasks, such as dispatching ambulances to serve accidents or taxis to ride requests. While most prior work on the k-server problem focused on online algorithms, reinforcement learning (RL) promises policies that require low computational effort during execution, which is critical in time-sensitive...

### [Large-Scale Combinatorial Optimizations Using Reinforcement Learning: GPU-based Massively Parallel Environments and Benchmark](https://arxiv.org/abs/2612.41642v1)

- **Authors:** Ming Zhu
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Most large-scale combinatorial optimization (CO) problems are difficult to find high-quality solutions in the real-world. Reinforcement learning (RL) is a promising technique due to its powerful search capability; however, low sampling speed is a common bottleneck. Current benchmark works focus on instance-wise approaches and small-scale CO problems, while our work focuses on distribution-wise approaches on large-...

### [Learning to Correct Attention Output for Key-Value Cache Merging](https://arxiv.org/abs/2612.43487v1)

- **Authors:** Yiping Ji, Jiahao Zhang, Anton van den Hengel, Stephen Gould
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Merging multiple similar tokens of the key-value (KV) cache into a single slot reduces the memory requirements of large language models and their multimodal counterparts (MLLMs). However, a merged slot represents many tokens, and naively scoring it by its mean key and returning its mean value changes the attention output of the model. Previous work derives exact closed-form corrections of the score and the value w...

### [Narrow Neurons Mediate Broad Misalignments](https://arxiv.org/abs/2612.41736v1)

- **Authors:** Yuejia Li, Hao Wu, Ke He, Xiyuan Yang, Chenhao Yang, Yan Lu, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** General-purpose language models are routinely fine-tuned for specialized tasks across science, medicine, law, and finance. Yet fine-tuning on narrowly undesirable data can trigger emergent misalignment: fluent, broadly deceptive or harmful responses to unrelated benign prompts. We asked how pre-existing neurons mediate this narrow-to-broad shift. Here, we show that a sparse population of native feed-forward neuron...

### [Relative Weight Allocation: A New Paradigm for Expressivity Analysis](https://arxiv.org/abs/2612.43413v1)

- **Authors:** Ye Su, Chunwei Ma, Deyu Zhou, Yong Liu
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** We propose \textbf{expressivity through relative weight allocation}, a new paradigm that extends expressivity analysis beyond universal approximation and linear-region counting to the geometry of decision regions induced by pairwise weight comparisons. To our knowledge, this is the first geometric measure of expressivity by the maximum number of connected input regions an architecture can realize under fixed compa...

### [TAMD: Training-free Token-level Adaptive Max-min Decoding for Multiple Objectives](https://arxiv.org/abs/2612.41622v1)

- **Authors:** Nuoya Xiong, Aarti Singh
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Aligning language models to multiple human preferences is essential for serving diverse user needs, as real-world applications often require balancing objectives such as helpfulness, safety, sentiment, and task performance. We study training-free max-min alignment, where existing expert models, each optimized for a different preference dimension, are leveraged at decoding time to generate responses that balance th...

### [When Every Bank Falls at Once: Common Shocks, Training Seeds, and Graph Attention in Bank-Stock Panels](https://arxiv.org/abs/2612.42836v1)

- **Authors:** Alejandro Rodriguez Dominguez
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Attention weights in graph neural networks are increasingly read as monitoring signals, yet the events a monitor exists to catch, such as a market-wide fall, often reach every node at once. This paper characterises how additive graph attention responds to such common shocks. We show that the response is governed by a single scalar determined by the trained attention weights and the direction of the shock. Under an...

### [Will It Flip? Single-Run Detection of Answer Flips in Greedy LLM Inference](https://arxiv.org/abs/2612.41823v1)

- **Authors:** Qitao Tan, KL Navaneet, Joymallya Chakraborty, Kushal Kumar, Nicolas Dormont, Abhishek Dan, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Repeated greedy inference with a large language model need not return the same answer. Dynamic batching changes the order of non-associative floating-point reductions, and when the leading token candidates are nearly tied, the resulting perturbation can send a generation down a different path to a different final answer. This answer flipping is well documented but nearly invisible in aggregate accuracy, and the st...

### [A Reliable Reading of LLMs' Internal Representation of Code Correctness](https://arxiv.org/abs/2612.41589v1)

- **Authors:** Xing Shen, Jing Hu, Yifan Qin, Verena Kantere, Changjian Shui
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large language models (LLMs) encode information about the correctness of code in their hidden states, and this information can be read out along a linear direction. The existing reading method extracts such a direction at every layer and keeps the single layer that performs best on a small set of labeled validation tasks. Because labeled programs are costly, this choice is made from a few dozen tasks, so the selec...

### [Chronicle: A Unified Data, Post-Training, and Evaluation Framework for Real-Time Dual-Brain Voice Agents](https://arxiv.org/abs/2612.41890v1)

- **Authors:** Yangzhuo Li, Yifu Chen, Shengpeng Ji, Shangyue Jia, Hongchen Pan, Changhao Pan, et al.
- **Date:** 2026-12-25
- **Source:** huggingface
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We introduce Chronicle and WavAgentBench, a unified data synthesis, post-training, and evaluation framework for voice agents that coordinate a real-time full-duplex front-brain with an asynchronous generalist back-brain. WavAgentBench comprises 1,007 live sandbox instances (749 single-turn snapshots and 258 end-to-end tasks) across code and generalist domains; through a harness-agnostic design, it enables decouple...

### [Folding Pretrained Tabular Foundation Models](https://arxiv.org/abs/2612.42556v1)

- **Authors:** Abdoul Majid Ousseini Thiombiano, Abdelhak Bentaleb
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Tabular foundation models now scale past a billion parameters, with nearly all weights concentrated in deep stacks of non-shared in-context learning (ICL) blocks. We ask whether these pretrained models can be compressed substantially post-training while preserving zero-shot accuracy and calibration, without training...

### [HAPC: History-Aware Probe Correction for Query-Agnostic KV Cache Compression](https://arxiv.org/abs/2612.42997v1)

- **Authors:** Shesadree Priyadarshani, Jessica Sena, Parisa Rashidi, Andrea Ramirez Salgado
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Large language models increasingly answer many questions about the same long document, such as a report, a codebase or a chat history. To do so, they keep an internal memory of the document, the key-value (KV) cache, which grows with the document and can take gigabytes of GPU memory. Compressing this cache once and reusing it for every question saves memory, but it forces a hard choice: what to keep, before any qu...

### [Layer Dynamics in the Steady State of SGD](https://arxiv.org/abs/2612.42779v1)

- **Authors:** Jun Li
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Stochastic gradient descent (SGD) has been modeled by stochastic differential equations (SDEs), which describe how the parameter distribution evolves. In a deep neural network (DNN), signals are processed through layers, so the effect of SGD noise on each layer, and how the layers interact, are of interest. This work studies how the gain of each layer, a measure of the average amplification of its inputs, responds...

### [Quantum Heavy-Tailed Bandits: Improved Dimension Dependence and Lower Bounds](https://arxiv.org/abs/2612.43546v1)

- **Authors:** Yulian Wu, Vincent Y. F. Tan, Xuchuang Wang
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** We study stochastic multi-armed and linear bandits with heavy-tailed rewards under quantum access. The learner chooses one action at a time and accesses a quantum procedure representing that action's reward distribution, which it can run forwards and backwards to estimate the expected reward. Assume that the reward $Y_a$ associated with each action $a$ satisfies $\mathbb{E}|Y_a|^{1+α}\le 1$, where $α\in(0,1]$. For...

### [Same Website, Different Implementations: Rethinking Robustness of Web Agents](https://arxiv.org/abs/2612.43324v1)

- **Authors:** Dongjin Kang, Gunhee Kim
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Web agents are increasingly capable of completing web tasks, but the diversity of real-world websites remains a major challenge to reliable deployment beyond controlled environments. One important but underexplored factor is website implementation: different implementations of the same functionality can provide similar user experiences while exposing agents to substantially different structural, textual, and visua...

### [StePO: Step-Controlled Structural Evolution and Causal Attribution for Task-Level Prompt Optimization](https://arxiv.org/abs/2612.41747v1)

- **Authors:** Shanshan Li, Zixin Ding, Xinru Zhang, Ming Yi, Zining Chen, Xiaojian Li, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Automatic prompt optimizers decide each edit by asking a language model whether it will help. We study this loop in a regime it was not built for: a 55k-character system prompt that controls a text-to-image planner, where one evaluation renders hundreds of images, several metrics trade off against one another, and failures stem from how the prompt is organized rather than from any single sentence. We find that in...

### [Which Geometry Predicts Generalization Depends on What You Vary --- Activation or Optimizer?](https://arxiv.org/abs/2612.42428v1)

- **Authors:** Halima Akhter, Gangqing Hu, Gianfranco Doretto, Donald A. Adjeroh
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Recent work introduced Renyi sharpness, a reparameterization-invariant measure of loss-Hessian geometry, and reported that it correlates strongly with the generalization gap. That evidence comes from varying the optimizer while the activation function is held fixed. We fix the optimizer (SGD) and vary the activation function across seven functions, datasets, and architectures, and compare weight-space, input-space...

### [A Human-Needs-Driven AI Society: Model Selection and Continual Learning from Work Experience](https://doi.org/10.5281/zenodo.25676006)

- **Authors:** Luo Shuidong
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** As AI models diversify, selecting models suited to particular tasks and guiding their development towards human needs become increasingly important. We propose a persistent heterogeneous AI society that integrates a task market, domain-specific reputation, dynamic task capacity, work-conditioned continual learning, and resource-driven population turnover. Task feedback determines individual rewards and reputation,...

### [Distributional Bayesian Robust Financial Trading with Adversarial Synthetic Market Data](https://arxiv.org/abs/2612.43403v1)

- **Authors:** Simin Li, Ruixiao Xu, Zihao Mao, Zhiqian Liu, Haochong Xia, Zixin Ding, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Standard algorithmic trading methods tend to overfit to training data and generalize poorly to volatile financial markets subject to macroeconomic shifts, such as changes in monetary policy, and external fluctuations driven by noise traders. We identify three core challenges: (1) building realistic and diverse market simulations for policy learning; (2) ensuring robustness to epistemic uncertainty in macroeconomic...

### [Divide and Conquer: Factored-Cognition Control Protocols with Untrusted Decomposition](https://arxiv.org/abs/2612.42163v1)

- **Authors:** Yonatan Vernik, John Fleming, Shan Pandya, Daniel Phillips
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Agentic AI, LLM training and reasoning
- **Tags:** Agentic AI, LLM training and reasoning
- **Abstract summary:** Factored cognition is an alignment concept where a task is split into subtasks, each worked on by separate instance of the model with specific roles and limited communication, making it harder to coordinate and implement different parts of an attack. We investigate whether a control protocol with planner-implementers and implementer-implementer separation can improve safety and to what degree does it cost usefulne...

### [Encoder-Heavy and Sparse: Allocating Capacity in Encoder-Decoder Protein Language Models](https://arxiv.org/abs/2612.43002v1)

- **Authors:** Mufan Qiu, Sharmi Banerjee, Athanasios Nikolakopoulos, Gherman Uritskiy, Hamid Mohamadi, Huda Khayrallah, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Protein language models (PLMs) support structure prediction, function annotation and protein engineering. Most widely used PLMs are encoder-only; encoder-decoder PLMs such as ProtT5, Ankh and ProstT5 pair bidirectional sequence representations with conditional sequence prediction. How such a model should divide its capacity, between the encoder and the decoder and between dense and sparse Mixture-of-Experts (MoE)...

### [Orthogonal Preconditioning Axes in Heavy-Tailed Output Spaces: Local Adaptivity Meets Global Spectral Conditioning](https://arxiv.org/abs/2612.41755v1)

- **Authors:** Pengbo Wang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Modern matrix-orthogonalized optimizers accelerate hidden transformer layers, yet leave heavy-tailed vocabulary output matrices on diagonal AdamW. We prove and verify across a $34\mathrm{M}$--$252\mathrm{M}$ Chinchilla ladder that local coordinate adaptivity and global spectral conditioning form orthogonal preconditioning axes addressing distinct pathologies. Under Zipfian skew, negative softmax gradients on uncho...

### [S-GAP: Saliency-Stratified Group Alignment via Permutations for Efficient LLM Prefill with N:M Activation Sparsity](https://arxiv.org/abs/2612.42805v1)

- **Authors:** Maosen Zhao, Peng Ye, Yaoxin Yang, Pengtao Chen, Jiaxin Wang, Tao Chen
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Long-context and batched large language model (LLM) inference increasingly shifts computation toward prefill. Dynamic activation sparsity can reduce its projection-dominated cost, but unstructured masks cannot readily exploit efficient kernels that require regular N:M structure. Fixed groups impose independent local budgets: when salient channels concentrate in one group, limited slots force some to be dropped. We...

### [SUPACODER: A Biren GPU Kernel Agent with Execution-Feedback Reinforcement Learning](https://arxiv.org/abs/2612.42596v1)

- **Authors:** Yuanqing Liu, Liucheng Duan
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Large language models have achieved remarkable progress in CUDA and Triton GPU kernel generation. Extending this capability to specialized programming environments requires backend-specific training data and execution validation. We present SUPACODER, a GPU kernel generation agent trained with hardware execution feedback for the T-Mode programming model of BIRENSUPA. To facilitate model training and evaluation, we...

### [Synthetic Lethality in Language Models](https://arxiv.org/abs/2612.43095v1)

- **Authors:** T. Y. Tsui
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Synthetic lethality is a concept well known in genetics. Two genes are synthetic lethal when removing either of them does not kill a cell but removing both does. We observe a similar effect in the components of language models: removing a single component barely changes a behavior, but removing a whole set of components breaks it. Removing one component at a time therefore cannot tell us which components are neces...

### [The Convex Hull of Scalar Softmax Attention](https://arxiv.org/abs/2612.41648v1)

- **Authors:** Elena Raikova
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Which attention tables can be represented by mixtures of scalar softmax heads? We answer this for a fixed input, assuming full visibility, no score bias, and convex mixture weights shared across rows. The closed convex hull is a rational polytope generated by tables whose rows are uniform on all keys or on sets from two inclusion chains whose unions are disjoint. Finite-parameter mixtures fill exactly its relative...

### [The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2612.41996v1)

- **Authors:** Shengyin Sun, Yiming Li, Xianzhi Yu, Ying Zhang, Weihua He, Yaoyuan Wang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Looped transformers apply shared layers repeatedly, exposing tentative predictions before the final pass. Loop-aware methods can overlap early drafts or screened copies with verification. Yet predicting earlier does not guarantee decoding faster. We compare four general-purpose methods with five loop-aware baselines across model families, math and code tasks, and serving loads. In each setting we tested, the faste...

### [The Variance of Cross-Validation in the Proportional Regime: Exact Laws and Critical Learners](https://arxiv.org/abs/2612.41595v1)

- **Authors:** Emmanuel Pintelas
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** The usual standard error of K-fold cross-validation treats the n held-out losses as independent. They are not: losses in different folds are coupled through shared training points. When the effective number of parameters is proportional to n, this can change the variance at leading order. We compute the change. For smooth convex losses and isotropic Gaussian designs the excess variance is a squared sensitivity tim...

### [Transformation Paths in Residual Networks and Neural Flows](https://arxiv.org/abs/2612.41614v1)

- **Authors:** Bingjun Guo
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** A residual layer and an Euler step in a neural flow both add a displacement to the current state. An extra step can introduce a new transformation or follow the same dynamics more closely. We study these two uses of depth by asking a single network, called repeatedly, to reproduce the maps from inputs to states at every depth of a residual network. For $L$ layers generated by bounded, compactly supported fields in...

### [DexHarness: Harness Learning for Dexterous Manipulation](https://arxiv.org/abs/2612.42300v1)

- **Authors:** Dongjae Jeon, Hyunseung Kim, Kangwook Lee
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Recent frontier models have demonstrated the ability to control robots directly without a dedicated action model. However, recent studies have reported limited success on dexterous manipulation tasks that require fine coordination of multiple fingers. In this work, we investigate whether harness learning can improve the dexterous manipulation capabilities of frontier models without updating their weights. Inspired...

### [DTC: Post-Hoc Optimization of Transition Consistency in Knowledge Tracing Models](https://arxiv.org/abs/2612.42561v1)

- **Authors:** Zilyu Ji, Jionghao Lin
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Knowledge tracing (KT) models are used to estimate students' evolving knowledge states and inform personalised instructional decisions. Although deep KT models achieve strong predictive performance, desirable behavioral properties of their predictions are not necessarily guaranteed, and existing approaches typically address such properties through architectural changes or training-time objectives. We focus on a co...

### [EvoPMG-Nav: Recursive Self-Improvement for Navigation over Physical Memory Graphs](https://arxiv.org/abs/2612.42242v1)

- **Authors:** Fun Ken Zhu, Hanwen Liu, Jiaxuan Lu
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Deploying generalist robots across hospitals, offices, campuses, and warehouses from natural language demands vision-language-action (VLA) policies that operate without facility retraining. However, short visual context windows trap reactive VLA controllers in spatial amnesia once landmarks leave view and decision amnesia when obstacles block an approach angle. We present EvoPMG-Nav, a training-free spatial and de...

### [Noise-Stable Attention: A Boolean Fourier-Analytic View of Relation Selection in Vision Transformers](https://arxiv.org/abs/2612.41986v1)

- **Authors:** Mohamed Anouar Borgi, Taher Khadhraoui, Ji Shi, Thanh Phuong Nguyen, Demetrio Labate
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Removing query--key relations at random (DropKey) and asking two perturbed passes to agree (R-Drop) regularize Vision Transformers (ViTs) effectively, but why they work, and how the removal should be designed, is not understood. We view the output of a ViT as a Boolean function of the mask of its relations, so that DropKey removal is the noise operator $T_ρ$ applied at the full-attention anchor. This view gives tw...

### [Right Format, Wrong Value: Diagnosing Argument Failures in LLM Tool Use](https://arxiv.org/abs/2612.41743v1)

- **Authors:** Akiharu Esashi, Pawissanutt Lertpongrujikorn, Mohsen Amini Salehi
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language models use tools to turn language into action, but choosing the right tool does not guarantee the right action. A tool call can execute successfully yet fail to fulfill the user's request because its arguments specify the wrong values. Reliable tool use requires correct arguments, yet aggregate tool-call accuracy obscures whether failures arise from schema violations or incorrect argument values. We...

### [Supervision Mechanisms in Implicit Chain-of-Thought: Targets, Allocation, and Space](https://arxiv.org/abs/2612.42266v1)

- **Authors:** Zhenglin Cai, Ju Zhang
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** We study supervision mechanisms in implicit chain-of-thought models along three dimensions: the quantities to align (Targets), the updates to supervise directly (Allocation), and the dimension and directions of the alignment space (Space). Mathematical analysis reveals how different supervision targets organize reasoning errors: local update targets constrain discrepancies in individual state changes, whereas cumu...

### [Don't Wait for the Brain: Latency-Aware Plan Prefetching and Re-grounding for Hierarchical VLA Agents](https://arxiv.org/abs/2612.41960v1)

- **Authors:** Junyan Liu, Cheng Peng, Song Hu, Kun Zou, Peijie Huang, Bowen Zhang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (89/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Hierarchical robot agents pair a slow vision-language planner with a fast vision-language-action (VLA) policy. If the robot waits for each plan, planner latency multiplies completion time; if it plans ahead, cached plans carry stale coordinates and lookahead the planner does not yet know. We present a scheduler that needs no retraining of planner or VLA and requests plans before they are needed, chooses how far ah...

### [Proof-of-action: A transaction-aware framework for verifiable and recoverable autonomous AI Workflows](https://doi.org/10.51594/csitrj.v7i11.2404)

- **Authors:** Sai Teja Ranga
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (89/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous artificial intelligence agents are moving beyond information retrieval and content generation toward executing consequential operations across enterprise applications, cloud infrastructure, financial services, and distributed business systems. Although advances in large language models have improved task planning, tool selection, and contextual reasoning, the reliability of autonomous execution remains...

### [Advancing cross-sector early warning and climate resilience in Brazil with self-improving S2SHazardAgent](https://arxiv.org/abs/2612.41673v1)

- **Authors:** Chenyue Li, Wen Deng, Binhang Yuan, Yike Guo, Mengqian Lu, Ping Liang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Subseasonal-to-seasonal forecasts provide vital lead time before hazards strike, yet translating them into sectoral preparedness remains slow and fragmented. Here we present S2SHazardAgent, uniting Stage-Gated Service Orchestration, a Hierarchical Skills Hub, HazardDB, Data-Driven Evidence Discovery and an Autonomous Self-Improving Agent. By decoupling quantitative verification from briefing, grounding forecasts i...

### [ContractSQL (OADS-012): Code-AST Coupled Anti-Drift DDL Verification and Zero-Downtime Multi-Version Schema Lenses for Autonomous Coding Agents](https://doi.org/10.5281/zenodo.25658175)

- **Authors:** Daniel Moya
- **Date:** 2026-12-26
- **Source:** openalex
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Formal open standard and defensive prior-art specification for ContractSQL (OADS-012), a code-AST coupled anti-drift DDL verification and zero-downtime multi-version schema lens standard for autonomous coding agents and rolling deployments. Specifies CREATE SCHEMA CONTRACT, CREATE SCHEMA LENS (bidirectional v1/v2 views with automated real-row round-trip verification), VERIFY MIGRATION ... ON EPHEMERAL BRANCH ... A...

### [EEG-Council: Knowledge-Constrained and Audited Multi-Agent Systems for Trustworthy EEG Analysis](https://arxiv.org/abs/2612.42760v1)

- **Authors:** Wenjun Ma, Changde Du, Dinggang Shen, Huiguang He
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** EEG analysis has long relied on manual feature and model selection, while pretraining-based routes demand large-scale data and compute. We present EEG-Council, an end-to-end, traceable, low-cost agent team for EEG analysis: it writes human knowledge as testable rules and a candidate space, completes the full pipeline from data reading and preprocessing to analysis under frozen preprocessing and splits, audits ever...

### [ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement](https://arxiv.org/abs/2612.17672v1)

- **Authors:** Zihao Zhang, Zeyu Yang, Omar Chowdhury, Tianyin Xu, Shuai Mu
- **Date:** 2026-12-10
- **Source:** arxiv
- **Relevance:** relevant (86/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** State machine refinement is a classic approach to formally verifying distributed systems. Existing refinement-based verification techniques typically require implementations under verification to closely mirror the structure of their specifications. Real-world systems, however, routinely break this correspondence: performance optimizations such as batching, pipelining, and asynchronous I/O can spread one specifica...

### [$Δ$-Learning Evolution for Chemical Discovery](https://arxiv.org/abs/2612.43427v1)

- **Authors:** David Balcells
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** Artificial intelligence is rapidly transforming chemical discovery. While machine learning enables the high-throughput screening of chemical compounds in large combinatorial spaces, genetic algorithms enable chemical inverse design aiming at functional optimality. The present study introduces $Δ$-learning evolution ($Δ$LE), a method that synergizes the machine learning of property corrections with the Pareto optim...

### [MidRobo: Verifiable Data Synthesis and Mid-Training for Embodied Coding Agents](https://arxiv.org/abs/2612.43021v1)

- **Authors:** Hengyu Shi, Cuijie Xu, Yaqing Sheng, Junhao Su, Tianyang Han, Zheyan Wu, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Pre-trained multimodal foundation models excel at visual reasoning and coding, making executable code a natural hardware-agnostic interface for robot control. Yet general pre-training involves no physical robot interaction. Models are rarely trained to map visual observations into closed-loop 3D action trajectories or adapt to execution feedback, leaving a wide distribution gap before physical manipulation. Existi...

### [CRANE: Training-Free Robot Manipulation with a VLM Agent, One Wrist Camera, and One Demonstration per Object](https://arxiv.org/abs/2612.42946v1)

- **Authors:** Sunny Raj, Sumit Kumar Jha
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Vision-language-action (VLA) models can perform many manipulation tasks from text prompts, but they need large demonstration datasets and fine-tuning for each robot and setting. They are often brittle when the robot, camera placement or scene changes. We present CRANE, a training-free alternative, in which an off-the-shelf vision-language model (VLM) controls a low-cost robot arm through an agent harness. The harn...

### [Energy Neurons: Learning with Adaptive Internal Energy Landscapes](https://arxiv.org/abs/2612.42373v1)

- **Authors:** Maksim A. Kazanskii
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Conventional artificial neurons primarily encode learned information in network connections. We introduce Energy Neurons, computational units that acquire and retrieve associative memories through adaptive internal energy landscapes while remaining compatible with backpropagation. Individual neurons achieve perfect replay-free retrieval of sequentially acquired memories under controlled perturbations in both synth...

### [FlowBD-R1: Ontology-guided evidence retrieval for redox flow-battery research](https://arxiv.org/abs/2612.42468v1)

- **Authors:** Xiangru Wang, Xuan Zhou, Runfa Zhao, Chunming Xu, Tianhang Zhou
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** Redox flow-battery literature spans several chemistries, and results obtained under different processing and operating conditions are not necessarily transferable. We developed FlowBD-R1, a retrieval-augmented generation (RAG) system that combines a source-linked, ontology-guided knowledge graph with hybrid text retrieval and rule-based screening of graph evidence. We tested FlowBD-R1, text-only hybrid RAG and a l...

### [Mitigating LLM-based p-Hacking by Preregistering for the Next LLM](https://arxiv.org/abs/2606.27687v1)

- **Authors:** Maria Thomas, Kristina Gligoric, Nihar B. Shah
- **Date:** 2026-06-26
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language models (LLMs) are increasingly used to generate, classify, and annotate data whose outputs feed downstream hypothesis tests. However, LLM-based research is easy to p-hack: a researcher can tune the prompts, decoding parameters, or output format until a desired result is reached. We propose a protocol to mitigate p-hacking in LLM-based research: preregistering the experiment and eligible models, and...

### [Scaling Physical Intelligence through Verifiable Experience](https://arxiv.org/abs/2612.41881v1)

- **Authors:** Wei Chen, Ruihao Xiao, Rufeng Xiao, Zihan Yang, Aoxiang Gong, Boran Zhang, et al.
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Deploying physical intelligence in the real world faces a practical dilemma. End-to-end policies demand massive demonstration data whenever tasks change, whereas running frontier models live in the control loop introduces latency and recurring API bills that are untenable for customers. We address both bottlenecks by front-loading frontier-model exploration into parallel simulation. By scaling verifiable experienc...

### [Coupled Replay for Selective Inference After Agentic Data Analysis](https://arxiv.org/abs/2612.43409v1)

- **Authors:** Meimei Zhang, Xinang Li, Lu Li, Chenliang Xu, Jinpeng Liu, Ximing Wen, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (82/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** An independent permission check can make a data agent's chosen comparison costly to reproduce without changing the null distribution of the estimated effect given that choice. We ask whether the original grant can improve test power when replays request the same table at different steps. Coupled Replay uses the exact grant probabilities in the log to draw one threshold consistent with the first grant and gives eac...

### [Limits of peer review: Persistent misalignment with later scientific attention and methodological gaps](https://arxiv.org/abs/2612.42500v1)

- **Authors:** Jiacheng Yao, Xiaoqian Zhang, Jinquan Zheng, Chenyang Gu, Pujun Zheng, Meicong Zhang, et al.
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (82/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** Peer review relies on a few experts judging a manuscript within weeks, yet how closely those early judgments align with later scientific attention and methodological scrutiny remains unclear. This study links open peer-review records for 8,915 submissions to the International Conference on Learning Representations (ICLR, 2020-2022) with 409,596 citations over the following 3 years. Reviewer ratings identify future...

### [Explainable AI 2016 to 2026 a tutorial and research outlook](https://arxiv.org/abs/2612.42763v1)

- **Authors:** Yiwei Shi, Weiru Liu
- **Date:** 2026-12-26
- **Source:** arxiv
- **Relevance:** relevant (80/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** A classifier identifies a wolf in a photograph of a husky. An explanation highlights the snow. What would establish that snow changed the answer? How would we know whether retraining removed the shortcut, or whether showing the highlight helped anyone catch the mistake? This tutorial develops three tests, one for model dependence, one for the effect of an intervention and one for the quality of the resulting decis...

### [Villanova-2B: European Open Multilingual and Multimodal Language Models](https://arxiv.org/abs/2612.31152v1)

- **Authors:** Stefano Simonazzi, Kamyar Zeinalipour, Matteo Gabburo, Daniela Baiamonte, Elena Fano, Andrea Zugarini
- **Date:** 2026-12-18
- **Source:** arxiv
- **Relevance:** relevant (73/100)
- **Reason:** Topic classifier with public attention: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** The rapid progress of large language models has been concentrated in English-centric, often closed systems, leaving many European languages underserved and limiting the transparency, sovereignty, and reproducibility that open development affords. To help close this gap, we present Villanova-2B, a family of open language models focusing on five European languages (English, German, French, Italian, and Spanish), spa...

### [AF-JEV: Audio-Faithful JEV Models That Keep Listening as They Learn New Skills](https://arxiv.org/abs/2612.38166)

- **Authors:** Yang Liu, Yifeng Fan, Li Wan, Yiteng Huang, Florian Pinel, Yong Xu, et al.
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (71/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Many audio applications need fast decisions, for example about who is speaking, how, and where, rather than transcripts. Recent JEV models make audio decisions in a single forward pass, without decoding an answer. Training a JEV model, however, remains a challenge: when new skills are added with adapters and no replay, the model stops listening. We propose AF-JEV (Audio-Faithful JEV), a JEV model built on the open...

### [Code2World2Action: Code-Guided World Action Models](https://arxiv.org/abs/2612.42338)

- **Authors:** Wenrui Bao, Xinxin Liu, Bin Ren, Yunhao Ge, Yuzhang Shang
- **Date:** 2026-12-25
- **Source:** huggingface
- **Relevance:** relevant (71/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** World action models (WAMs) control robots by predicting a video of how a manipulation task will unfold and acting on this prediction. To generate this video, the model must infer a feasible sequence of robot motions from a language instruction. Errors in the predicted motion can then propagate to the robot's actions. Recent methods guide the prediction with a human video of the task, but the WAM must still adapt t...

### [Audit Starvation: When Budget-Constrained Oversight of LLM Agents Neglects Violation Types, and What Fixes It](https://arxiv.org/abs/2612.41276v1)

- **Authors:** Aymen Fakhreddine
- **Date:** 2026-12-24
- **Source:** arxiv
- **Relevance:** relevant (60/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We investigate how budget-constrained oversight of agents built on large language models (LLMs) distributes human audits across kinds of instruction violations. Such oversight rests on imperfect monitors and a small audit budget, usually spent on the actions the monitors score as most suspicious. Ranking by the true likelihood ratio of the monitor scores maximizes overall violation recall at a fixed budget under t...

### [Ask Less, Ask Better: Allocating User Attention in Proactive LLM Agents with Interruption Budgets](https://arxiv.org/abs/2610.24411v1)

- **Authors:** Xuanming Zhang, Amir H. Rezaeian, Miguel Ballesteros, Weiyi Sun, Werner Geyer, Lydia B. Chilton, et al.
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents can ask clarifying questions to complete tasks, but answering each question demands users' time and effort. Existing evaluations typically measure this burden by counting questions, treating necessary and avoidable questions equally. We propose an evaluation protocol that distinguishes how often agents as...

### [AtomSD: Procedural Atom-Guided Self-Distillation for LLM Agents](https://arxiv.org/abs/2610.26926v1)

- **Authors:** Bohan Yu, Pengfei Cao, Kai Tian, Chen Han, Shi-Yang Li, Chenxi Zhou, et al.
- **Date:** 2026-10-17
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language models (LLMs) possess broad factual knowledge and strong reasoning capabilities, but solving complex tasks also requires procedural knowledge about how to act. Existing approaches often represent procedural knowledge through trajectories or bundled skills, limiting flexible reuse across interaction histories. This paper introduces Procedural Atoms, fine-grained and independently applicable units tha...

### [Bellman Language Models: Solving the Recurring Decisions of LLM Agents](https://arxiv.org/abs/2610.24871v1)

- **Authors:** Adarsh Vatsa, William Eiers
- **Date:** 2026-10-17
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** A general observation in agentic workflows, especially bounded ones, is that the decision space of the LLM, when we separate a decision from generation, starts approaching saturation: the agent meets the same states again and again, and after enough conversations it stops meeting new ones. LLMs generally don't treat these decisions as an optimization problem and instead re-derive them from their context/prompt on...

### [Hippo: Training-Free Agent Self-Evolution via Hippocampal Replay](https://arxiv.org/abs/2610.24453v2)

- **Authors:** Yutong Song, Jiang Wu, Yuxuan Ren, Tony Qin, Baoyuan Wang
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** Motivated by recursive self-improvement (RSI), we study how LLM agents can learn through external memory without updating model parameters. Extracting useful experience from a single attempt is difficult: flawed reasoning can produce success, while poor execution can obscure a sound strategy. Preserving its value over time is also difficult: our accumulation baseline without consolidation initially improves but ev...

### [Hippo: Training-Free Agent Self-Evolution via Hippocampal Replay](https://arxiv.org/abs/2610.24453v2)

- **Authors:** Yutong Song, Jiang Wu, Yuxuan Ren, Tony Qin, Baoyuan Wang
- **Date:** 2026-10-17
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** Motivated by recursive self-improvement (RSI), we study how LLM agents can learn through external memory without updating model parameters. Extracting useful experience from a single attempt is difficult: flawed reasoning can produce success, while poor execution can obscure a sound strategy. Preserving its value over time is also difficult: our accumulation baseline without consolidation initially improves but ev...

### [Is This Your Agent? Identity Watermarking for Agent Systems in Dynamic Environments](https://arxiv.org/abs/2610.24382v1)

- **Authors:** Yuwei Zhong, Yu Cheng, Jiuan Zhou, Weizhi Liu, Yi Xie, Yongkang Hu, et al.
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agent systems deployed in dynamic environments continuously update their memories, skills, and runtime configurations, leading to evolving trajectories and challenges for persistent identity authentication. Existing text and agent watermarking methods struggle to achieve stable watermark embedding under dynamic envi...

### [MELD: Recursive Self-Improvement via Hierarchical Coordination for Multi-Agent Scientific Discovery](https://arxiv.org/abs/2610.24454v1)

- **Authors:** Sizhe Tang, Zuyuan Zhang, Zeyu Fang, Tian Lan
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent scientific discovery with large language models raises a coupled learning problem: research assignments determine both which experiments are pursued and the experiences from which agents adapt. We introduce MELD, a unified hierarchical test-time training framework that jointly adapts a team-level Coordin...

### [ReTRACE: Feedback-Guided LLM Agent in a Chemistry Harness for Retrosynthesis Planning](https://arxiv.org/abs/2610.24744v2)

- **Authors:** Jinxiang Xie, Yijian Zhang, Qingyuan Yi, Jianyi Wang, Hao Dong
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Computer-aided retrosynthesis has progressed through single-step prediction, tree search and route scoring, yet complex targets still require route-level judgement where stereochemistry, functional-group compatibility, cost and greenness interact. Here we present \textbf{\mbox{ReTRACE}} (\textbf{RE}trosynthesis with \textbf{T}ool-orchestrated \textbf{R}easoning \textbf{A}nd \textbf{C}ontext-aware \textbf{E}vidence...

### [Selm: Self-Evolving Library Management for Multi-Skill Agent Optimization](https://arxiv.org/abs/2610.24630v1)

- **Authors:** Mengxi Hu, Yuxuan Hu, Jinbo Su, Ke Wang, Honghao Shi, Wenli Wu, et al.
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents increasingly use skills as a lightweight way to acquire task-specific knowledge. Recent work enables skills to evolve from task trajectories. However, these methods often lack systematic management of evolved skills, making it difficult for agents to reuse and accumulate skills acro...

### [Train Locally, Learn Together: Distributed Multi-Agent Training via ADMM](https://arxiv.org/abs/2610.24380v1)

- **Authors:** Yiwei Chen, Changsheng Wang, Yicheng Lang, Qing Qu, Alfred O. Hero, Sijia Liu
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent systems (MAS) can outperform individual language-model agents by combining specialized roles, diverse reasoning processes, and collaborative decision-making. However, collaborative MAS training is typically centralized, requiring a common trainer to aggregate role-local trajectories and learning signals...

### [Parametric Session States Recover Retrieval Intent without Replaying History](https://arxiv.org/abs/2610.33047v1)

- **Authors:** Qingsen Ma, Dianyun Wang, Jiahong Liu, Irwin King
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-running assistants often interpret follow-up requests whose referents, constraints, and active goals were established many turns earlier. The central challenge is therefore not only context length, but retrieval intent: a current query such as ``use the previous configuration'' may omit the project, entity, and...

### [Parametric Session States Recover Retrieval Intent without Replaying History](https://arxiv.org/abs/2610.33047v1)

- **Authors:** Qingsen Ma, Dianyun Wang, Jiahong Liu, Irwin King
- **Date:** 2026-10-17
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-running assistants often interpret follow-up requests whose referents, constraints, and active goals were established many turns earlier. The central challenge is therefore not only context length, but retrieval intent: a current query such as ``use the previous configuration'' may omit the project, entity, and version terms needed to locate relevant evidence. Long-context models can recover those terms by re...

### [Write Once, Query Many: Evolving Compact Reusable Memory for Long Videos](https://arxiv.org/abs/2610.24537v1)

- **Authors:** Kerui Chen, Jinglu Wang, Yun Wang, Xinjiang Wang, Yan Lu
- **Date:** 2026-10-17
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long videos often exceed the context capacity of multimodal large language models (MLLMs), while agentic search repeats costly video processing and grounding for each query. Reusable memory can amortize this cost, but must preserve information for questions unknown during construction. We propose Video-EMem, an evol...

## Maybe Relevant

### [KRouter v3.4: Zero-LLM-Ingest, File-Native Persistent Memory for Coding Agents](https://doi.org/10.5281/zenodo.25678473)

- **Authors:** Feihong Zheng
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** KRouter (v3.4.1, MIT) is a local-first, plain-Markdown persistent memory system and MCP server for coding agents (Claude Code, Codex, Cursor, Claude Desktop, LangGraph) that spends 0 LLM tokens at write time. Every memory is stored as an inspectable, Git-versioned Markdown note governed by explicit lifecycle states...

### [Stop Overvaluing Multi-Agent Debate -- We Must Rethink Evaluation and Embrace Model Heterogeneity](https://arxiv.org/abs/2502.08788v3)

- **Authors:** Hangfan Zhang, Zhiyao Cui, Jianhao Chen, Xinrun Wang, Qiaosheng Zhang, Zhen Wang, et al.
- **Date:** 2025-02-12
- **Source:** arxiv
- **Relevance:** maybe (55/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Multi-agent debate (MAD) has gained significant attention as a promising line of research to improve the factual accuracy and reasoning capabilities of large language models (LLMs). Despite its conceptual appeal, current MAD research suffers from critical limitations in evaluation practices, including limited benchmark coverage, weak baseline comparisons, and inconsistent setups. This paper presents a systematic e...

### [Evaluating Combined Memory Retrieval Architectures for Long-Context Conversational Question Answering](https://doi.org/10.5281/zenodo.25649473)

- **Authors:** Pranjal Sharma, Anuroop VJ, Sai Saramati Kautilya, Grihith Santhosh, Shruthi Kalyani S
- **Date:** 2026-12-26
- **Source:** openalex
- **Relevance:** maybe (54/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** memory-policy, benchmark, evaluation
- **Abstract summary:** Conversational language-model agents are increasingly expected to work with users over weeks or months and to retain information across sessions. An empirical analysis of how combining these retrieval mechanisms affects F1 and distinguishing the contributions of each singular mechanism to the score, while also addre...

### [PAN: A world model for general, actionable, and long-horizon world simulation](https://doi.org/10.1093/pnasnexus/pgag452)

- **Authors:** Zihan Liu, Yi Gu, Mingkai Deng, Guangyi Liu, Zeyu Feng, Qiyue Gao, et al.
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A world model is a simulator of how an environment evolves, whether spontaneously or in response to actions, allowing biological or artificial agents to reason about consequences and to plan accordingly. In building artificial intelligence (AI) systems, world models represent the next frontier beyond large language...

### [Are Biological Systems More Intelligent Than Artificial Intelligence?](https://arxiv.org/abs/2405.02325v7)

- **Authors:** Michael Timothy Bennett
- **Date:** 2024-04-23
- **Source:** arxiv
- **Relevance:** maybe (24/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Are biological self-organising systems more ``intelligent'' than artificial intelligence (AI)? If so, why? I address this question using a mathematical framework that defines intelligence in terms of adaptability. Systems are modelled as stacks of abstraction layers (\emph{Stack Theory}) and compared by how effectively they delegate agentic control down their stacks. I illustrate this using computational, biologic...
