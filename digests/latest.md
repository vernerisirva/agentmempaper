# Latest Paper Scout Digest

Latest daily digest: [2026-12-24](2026-12-24.md).

# Paper Scout Digest - 2026-12-24

## Run Summary

- **Run ID:** 273
- **Candidates fetched:** 1009
- **New unique papers:** 891
- **Relevant:** 74
- **Maybe relevant:** 148
- **Irrelevant:** 787
- **Source summary:** arxiv: 597, openalex: 400, semantic_scholar: 12

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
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

### [MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates](https://arxiv.org/abs/2612.32931)

- **Authors:** Chenxu Zhang, Weihan Peng, Pingwei Sun, Jianchao Tan, Han Luo, Xincheng Wei, et al.
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** relevant (100/100)
- **Reason:** Discusses Engram-style or parametric memory mechanisms for language models.
- **Tags:** agent-memory, llm-agents, long-term-memory, parametric-memory, memory-systems
- **Abstract summary:** Long-running LLM agents require memory that evolves across sessions without eroding earlier knowledge. Parametric memory compresses interactions into a fixed-size state decoded into a reusable low-rank adapter, avoiding growing prompts and per-query retrieval. Yet coordinate-wise recurrent updates couple retention w...

### [$R^3$ = RSI Freedom? One Model, Three Roles, and the Ability to Improve the Improver](https://arxiv.org/abs/2612.35479v2)

- **Authors:** Shenxi Wu, Zihe Ji, Xuansheng Wu, Yaojie Lu, Tao Gui, Dahua Lin, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** The Darwin Gödel Machine lets agents rewrite their own code. HyperAgents lets them rewrite how they improve themselves. Weight-space programming lets language models rewrite neural network weights. Can a model rewrite its own weights to become better at rewriting weights? We introduce $R^3$, a framework for recursiv...

### [Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence](https://arxiv.org/abs/2612.39625v1)

- **Authors:** Venus Team, Weizhi Chen, Sunhao Dai, Yong Deng, Jigang Ding, Changlong Gao, et al.
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** As LLM-based agents take on long-horizon tasks in real-world environments, advancing the capability-safety frontier at compact model scales remains challenging. Stronger competence does not ensure safe execution, while safety alignment often incurs a safety tax of over-refusal and capability regressions. We introduc...

### [AlienLab: Discovering Counterfactual Scientific Laws through Visually Grounded Experimentation](https://arxiv.org/abs/2612.37602)

- **Authors:** Wangyu Feng, Ziyu Chen, Zheyuan Yang, Caiyu Qu, Justice Ou, Arman Cohan, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** We introduce AlienLab, a benchmark for evaluating whether AI agents can discover new scientific laws through their own experiments. AlienLab consists of 116 ray-traced 3D laboratories built from university-level experiments in physics, chemistry, biology and earth science, with three instances each and 348 in total. Compared to prior benchmarks, AlienLab features three key advancements. First, each instance replac...

### [Atlas: Persistent Spatial Memory for Map-Grounded World Generation](https://arxiv.org/abs/2612.35528)

- **Authors:** Alexander Pondaven, Jenny Seidenschwarz, Sirish Srinivasan, Philip Torr, Jeffrey Hawke, Fabio Pizzati, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Recent developments in video world modeling allow for interactive exploration of generated environments. However, those models struggle to maintain a consistent memory of the world: when returning to a previously explored area, they generate a different world from the one observed before. Retrieving past frames only partially solves this issue as its cost grows with generation length rather than world size, and st...

### [Continual Learning from a Year of News: How Data Exposure Shapes Fact Acquisition and Forgetting in LLMs](https://arxiv.org/abs/2612.34737)

- **Authors:** Hippolyte Pilchen, Franck Signe Talla, Romain Fabre, Maxime Peyrard, Éric Gaussier, François Yvon, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** While continual pre-training (CPT) is a cost-effective alternative to retraining large language models, how models acquire and retain factual knowledge from naturally occurring data remains poorly understood. We introduce a realistic testbed that sequentially trains models on unseen 2025 Common Crawl News data and evaluates them on 206k generated questions. Our analysis shows that fact acquisition depends mainly o...

### [Formal Theorem Proving with Lean World Models](https://arxiv.org/abs/2612.34760v1)

- **Authors:** Lazar Milikic, Etienne Bamas, Vladyslav Shashkov, Rares-Darius Buhai, Radu Vintan, Ola Svensson, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Most recent neural provers write a whole formal proof before Lean checks it, so they run open-loop: without intermediate observations, a wrong assumption about the proof state can derail the attempt. Many also use informal reasoning distilled from larger, more expensive models before writing Lean proofs. We propose to train a \emph{Lean world model}, where the prover predicts Lean's goal states and error messages...

### [Genetic improvement of large-language-model-generated code via adaptive grammar](https://doi.org/10.1016/j.ins.2026.124600)

- **Authors:** Luigi Rovito, Giovanni Pinna, Damiano Ravalico, Luca Manzoni, Andrea De Lorenzo
- **Date:** 2026-12-18
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** Tools based on Large Language Models (LLMs), which generate code from natural language descriptions, have recently transformed code development. However, despite their recent improvements, LLMs often fail on out-of-distribution tasks and cannot reliably exploit test cases for self-correction. This motivates compleme...

### [How deep do large language models internalize scientific literature and citation practices?](https://doi.org/10.1162/qss.a.502)

- **Authors:** Andres Algaba, Vincent Holst, Floriano Tori, Melika Mobini, Brecht Verbeken, Sylvia Wenmackers, et al.
- **Date:** 2026-09-10
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** The spread of scientific knowledge depends on how researchers discover and cite prior work. Large language models (LLMs) now add a new layer to this process, but their alignment with human citation practices across domains remains unclear. Here, we compare human citations with GPT-4o-generated reference suggestions produced from paper metadata and abstracts. Analyzing 274,951 generated references for 10,000 focal...

### [Judging the Thinking Pattern Enables Self-Distillation on Hard Reasoning Tasks](https://arxiv.org/abs/2612.35406v1)

- **Authors:** Jingwu Tang, Xingzhi Guo, Chen Henry Wu, Zhiwei Steven Wu, Fei Fang, Joo-Kyung Kim
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Self-distillation has emerged as a strong alternative to reinforcement learning with verifiable rewards (RLVR). A self-teacher with privileged information (e.g., a reference solution) provides dense token-level supervision on hard problems where RLVR rarely receives positive reward. In practice, however, on-policy s...

### [Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents](https://arxiv.org/abs/2612.37536v1)

- **Authors:** Heng You, Jinyi Liu, Haoran Li, Yuanliang Zhu, Hao Wei, Xiaoyong Chen, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Long-term memory systems depend on memory writers to extract and organize important information from interaction history, yet a general-purpose LLM guided by prompts alone struggles to simultaneously control information completeness, structural consistency, and output cost. We present MemoraX-Text-Writer-1.0 (Memora...

### [med-e1: Towards Building Action Infrastructure for Medical Agents by Recursive Self-Improvement](https://arxiv.org/abs/2612.35112)

- **Authors:** Huihui Xu, Lei Chen, Pengcheng Chen, Yirong Chen, Zhongxing Chen, Ziyang Chen, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Tackling a clinical task often requires a medical agent to consult reference sources and to judge whether their recommendations apply to the patient at hand. The sources, the tools that reach them and the clinical skills that guide their use form the agent's action infrastructure. However, building and maintaining such infrastructure by hand becomes impractical as an agent covers more specialties and tasks. To add...

### [Online Search-Augmented Reinforcement Post-Training for All-Atom Protein Design](https://arxiv.org/abs/2612.33788)

- **Authors:** Yanjing Li, Shayaan Uddin, Kieran Didi, Maxwell W. Kazman, Nathaniel Corley, Rafael I. Brent, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning
- **Tags:** Reinforcement learning, Self-improving AI
- **Abstract summary:** Improving pretrained all-atom protein generators toward downstream biophysical objectives remains challenging. Reinforcement-based post-training can adapt the generator but is expensive for long denoising trajectories, while inference-time search improves candidate quality without updating the model. We introduce Search-Augmented Reinforcement Post-Training (SARP), which combines trajectory-free endpoint-based rei...

### [Reinforcement Learning to Rank Using Coarse-grained Rewards](https://doi.org/10.1145/3862850)

- **Authors:** Yiteng Tu, Zhichao Xu, Tao Yang, Weihang Su, Yujia Zhou, Yiqun Liu, et al.
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Learning to rank (LTR) plays a crucial role in various Information Retrieval (IR) tasks. Although supervised LTR methods based on fine-grained relevance labels (e.g., document-level annotations) have achieved significant success, their reliance on costly and potentially biased annotations limits scalability and alignment with realistic goals. In contrast, coarse-grained feedback signals, such as duration and sessi...

### [Reinforcing Memory-Based Search Agents via Retained-State Credit Assignment](https://arxiv.org/abs/2612.34425v1)

- **Authors:** Yifan Song, Zhicheng Yang, Yihong Luo, Jing Tang
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Memory-based search agents compress interaction histories into compact memories, limiting context growth during multi-turn search. However, useful evidence can be omitted or distorted during memory updates, so successful retrieval alone does not ensure that later turns can use it. Outcome-level supervision does not...

### [RLPgR: Reinforcement Learning from Dependency-Aware Progress Rewards](https://arxiv.org/abs/2612.36261)

- **Authors:** Shaofan Liu, Tingyi Yang, Shihan Dou, Zhiheng Xi, Junlin Shang, Yuming Yang, et al.
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Group-relative policy optimization (GRPO) provides a stable recipe for outcome-based RL on language model reasoning, but its credit assignment is coarse: it broadcasts a single trajectory advantage to every token, regardless of how individual steps contribute to the outcome. We call this the uniform-broadcast failure mode and address it with RLPgR, a dependency-aware rescaling of the existing GRPO advantage. RLPgR...

### [RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents](https://arxiv.org/abs/2612.37516v2)

- **Authors:** Xingwu Zhang, Jingyi Zhang, Yuxi Wei, Fan Feng, Duanyang Du, Changxu Wei, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Robot-Use Agents (RUAs) pair a foundation model with a software harness of code, skills, and memory, enabling iterative self-improvement through physical trial and error. Existing robotics benchmarks mainly compare models under one fixed harness or examine self-improvement within a single system, leaving open how co...

### [Scaling Reinforcement Learning in World Models for Generalist Embodied Agents](https://arxiv.org/abs/2612.35592)

- **Authors:** Zhilong Zhang, Yihao Sun, Longfei Li, Hao Luo, Da Peng, Yucheng Wang, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning, Self-improving AI
- **Abstract summary:** We investigate whether scaling reinforcement learning (RL) in a world model improves robot policy generalization to unseen real-world tasks. We begin by fine-tuning Omni, a pretrained unified multimodal model, on egocentric human video, UMI recordings, and real-robot trajectories to predict multi-view observations from visual histories and robot actions for closed-loop rollouts on novel tasks. To supply diverse tr...

### [Theoretical Analysis of On-Policy Distillation: Generalization and Pass@k](https://arxiv.org/abs/2612.33415)

- **Authors:** Wei Yao, Z. L. Dou, Yong Liu
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** On-policy distillation trains a student using teacher feedback on its own generated responses. We provide a theoretical analysis of its generalization and its Pass@k performance. First, we establish a uniform finite-sample upper bound relating distillation error to empirical training loss, sample size, student description length, and the shift in prefix distributions between training and evaluation. A complementar...

### [Tools Inside-Out: Improving Post-Training of Large Language Models for Function Calling](https://arxiv.org/abs/2612.35696)

- **Authors:** Kaisheng Liang
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Function calling is a core capability of large language model (LLM) agents, enabling them to interact with external tools. A key challenge is deciding whether any available tool can fulfill the user request, especially when a tool looks relevant but cannot fulfill it. We investigate post-training for direct function calling and find that supervised fine-tuning (SFT) substantially improves accuracy, with limited fu...

### [VAgentX: Unifying Video Agent Capabilities and Evaluation](https://arxiv.org/abs/2612.37373)

- **Authors:** Yuxi Chen, Yingrui Wang, Yan Zhang, Yuecong Xu, Yeying Jin
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Specialized video agents tell multi-shot stories through structured production workflows, and general-purpose agent harnesses can now load such workflows as reusable skills. Benchmarks that score only the final video cannot tell whether these mechanisms survive the transfer, or what an agent does once generation goes wrong. We introduce VAgentX, a process-aware benchmark for video-generation agents built on 150 or...

### [WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model](https://arxiv.org/abs/2612.38306v1)

- **Authors:** Guangyang Wu, Zhibin Qin, Wenting Luan, Xiufeng Song, Wenzhen Li, Xinchao Wang, et al.
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Robot-use agents let an off-the-shelf language-model agent operate a robot through software, with no robot data and no training. A coding agent, however, owes much of its competence to its environment: a repository keeps what it has learned, and tests check a change before it ships. A robot's world offers neither an...

### [Beyond Correctness: Measuring Reasoning Diversity in Large Language Models](https://arxiv.org/abs/2612.33618)

- **Authors:** Itai Mondshine, Ido Amos, Liat Ein‐Dor, Guy Uziel, Ateret Anaby Tavor, Roy Schwartz
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reasoning benchmarks are evaluated primarily with correctness-based metrics such as pass@k, which measure whether a model can solve a problem but not whether its solutions use different strategies, e.g., solving a quadratic equation by factoring or by the quadratic formula. We study this overlooked dimension as reasoning diversity: the ability to solve the same problem in multiple valid ways. Automatic metrics mos...

### [Catalyzed Finetuning: Simulating Pretrained Models Improves Continual Learning for Post-Trained Models](https://arxiv.org/abs/2612.34081)

- **Authors:** Chen Henry Wu, Arnav Chavan, Aditi Raghunathan
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** A critical challenge in continual learning after post-training is forgetting the post-trained capabilities. We introduce catalyzed finetuning, a simple continual learning method for post-trained models. We first finetune a copy of the post-trained model $θ_{\text{post}}$ on pretraining data to simulate a "pretrained" model $θ_{\text{sim}}$, then finetune $θ_{\text{sim}}$ on the new data to get $θ_{\text{sim-ft}}$,...

### [Close encounters: decentralized multi-agent policy learning for contact-rich embodied interaction](https://arxiv.org/abs/2612.37736)

- **Authors:** Robin Courant, Vicky Kalogeiton, Iasonas Kokkinos
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Contact-rich interaction is central to physical assistance and close cooperation, yet poses a challenging coordination problem: agents must make intentional contact, avoid interpenetration, and continually adapt to one another while using only partial, egocentric observations. We formulate this problem as a decentralized multi-agent control task involving two virtual human agents. Each agent has access to partial...

### [FARM: Cost-Effective Compiler Bug Detection via Agentic Reasoning and CPU Co-Allocation](https://arxiv.org/abs/2612.37731v2)

- **Authors:** Zhiyang Chen, Fan Long, Zhendong Su
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** LLM coding agents can assist in compiler wrong-code testing, where a deterministic C program without undefined behavior prints different outputs at -O0 and -O3. Yet naive CPU offloading exposes a sharp throughput paradox: it cuts token cost substantially and raises candidate volume 3.6x, yet finds fewer distinct valid bugs than standalone Claude Code because validity collapses from 68% to 22%. We show that this pa...

### [Hydra: Scaling Multi-Agent Reinforcement Learning for Research](https://arxiv.org/abs/2612.35149)

- **Authors:** Arnav Gudibande, Maksim Gaiduk, Jiayu Tang, Mark Tenenholtz, Arnav Dalal, Gavin Zhang, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI, Deep research, Reinforcement learning
- **Tags:** Agentic AI, Deep research, Reinforcement learning
- **Abstract summary:** Open-ended research is the next frontier for reasoning agents. On the live web, agents must navigate ambiguity, weigh conflicting evidence, and deeply investigate under tight cost and latency constraints. This paper introduces Hydra, a scalable asynchronous multi-agent reinforcement learning (RL) system for research. Teams of agents run web searches and parse pages in a code-execution sandbox and coordinate throug...

### [Linguistic Continual Learning for Video Anomaly Detection](https://arxiv.org/abs/2612.33103)

- **Authors:** Zhanjie Wu, Mingpi Tan, Miaoqing Wang, Haowei Liu, Shuai Huang, Jiankang Zheng, et al.
- **Date:** 2026-12-20
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Existing video anomaly detection (VAD) methods are predominantly developed under static data distributions, limiting their ability to continually adapt to evolving scenes and anomaly patterns in real-world environments. Motivated by the potential of linguistic learning to explicitly extract transferable anomaly experiences, we introduce a Linguistic Continual Video Anomaly Detection (LCVAD) framework, which explor...

### [Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE](https://arxiv.org/abs/2612.37744v1)

- **Authors:** Chongjun Tu, Wei Cheng, Peng Ye, Yicheng Rong, Gang Yu, Difan Zou, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Mixture-of-experts (MoE) models activate few experts per token yet keep all routed experts in memory, so one fixed checkpoint cannot serve diverse memory budgets. Training separate checkpoints per tier multiplies storage, whereas width-sliced supernets distort pretrained projections, one-shot pruners break reasoning...

### [Contrastive Self-Distillation from User Feedback](https://arxiv.org/abs/2612.35151v1)

- **Authors:** Changyue Wang, Qingyao Ai, Mo Yu, Blaze Chen, Weihang Su, Min Zhang, et al.
- **Date:** 2026-12-21
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** Large language models deployed in production generate a large volume of real user interactions. Users rarely provide explicit scores, but often correct errors, clarify requirements, or express dissatisfaction in follow-up messages, making subsequent user messages a cheap yet rich learning signal. Self-distillation m...

### [Flexible Reveal-Orders for Reinforcement Learning of Masked Diffusion Language Models](https://arxiv.org/abs/2612.35007)

- **Authors:** Fadhel Ayed, Tomás Hüttebräucker, Mohamed Sana, Nicola Piovesan, Tareq Salem, Antonio De Domenico
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Masked diffusion language models (MDLMs) have emerged as a promising alternative to autoregressive language models, motivating growing interest in reinforcement learning (RL) to improve their reasoning capabilities. RL for MDLMs, however, requires a tractable surrogate for the intractable order-agnostic likelihood, which marginalizes over a combinatorially large number of possible reveal orders. Existing approache...

### [LiveGeneBench: Evaluating Autonomous AI Agents on Prospective Human Genetic Discovery and Mechanistic Translation](https://arxiv.org/abs/2612.34691)

- **Authors:** Shuqi Lu, Hongwang Xiao, Hui Wang, Haotian Liu, Angxiao Yue, Chaofan Li, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Translating human genetic associations into causal disease genes, functional variants, and mechanistic explanations lies at the heart of genomic medicine and drug target discovery. While LLM-powered autonomous AI agents are rapidly transforming coding and research workflows, we still lack a rigorous test of whether they can conduct end-to-end scientific discovery in human genetics. We introduce LiveGeneBench, a co...

### [Post-Training Loops Work in Hybrid LLMs](https://arxiv.org/abs/2612.35102)

- **Authors:** Binghui Xie, Yangkai Wei, Peiran Dong, Tianyi Zhang, Haoxiang Yang, Qixiong Jiang, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Looped Transformers spend more compute per token by reusing layers. Can a pretrained model learn to reason better by running its middle layers twice? We show that post- training alone is enough on 9B and 27B hybrid models. We train the shared middle layers, freeze the surrounding layers, and use a small gate to control what the first pass sends to the second. On math and science problems where both runs use exactl...

### [TRIPWIRE: Risk-Calibrated Commitment for Tool-Using Agents](https://arxiv.org/abs/2612.33776)

- **Authors:** Zhengtao Yao, Qishi Zhan, Liang He, Minxuan Hu, Zihan Dong, Zixiang Zhou, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Tool-using agents do more than make predictions: their actions modify external state, so errors with similar likelihood can have sharply different consequences. Existing selective-execution strategies largely rely on model uncertainty or coarse action categories, yet uncertainty reflects predictive difficulty rather than the consequence of allowing an action to take effect. We introduce TRIPWIRE, a framework for r...

### [BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout](https://arxiv.org/abs/2612.35410)

- **Authors:** Xintian Li, Zhishuai Zhang, Lu Jie
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Passing basic verification covering DRC, LVS, parasitic extraction, and post-layout SPICE simulation is the standard success criterion for LLM-generated analog IC layouts. Yet "verified" agent layouts can still fail or degrade severely under layout-dependent and reliability effects. Existing benchmarks miss this gap: they lack open same-verifier human references and grade visible specs, area, or geometric heuristi...

### [Chaff Bugs: Deterring Attackers by Making Software Buggier](https://arxiv.org/abs/1808.00659v1)

- **Authors:** Zhenghao Hu, Yu Hu, Brendan Dolan-Gavitt
- **Date:** 2018-08-02
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Sophisticated attackers find bugs in software, evaluate their exploitability, and then create and launch exploits for bugs found to be exploitable. Most efforts to secure software attempt either to eliminate bugs or to add mitigations that make exploitation more difficult. In this paper, we introduce a new defensive technique called chaff bugs, which instead target the bug discovery and exploit creation stages of...

### [WorldOPD: On-Policy Distillation for Agents in Teacher-Simulated Worlds](https://arxiv.org/abs/2612.33946)

- **Authors:** Cehao Yang, Rui Zhao, Ziyi He, Xiaojun Wu, Jing Yi, Jian Guo, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** In on-policy distillation (OPD), a student agent learns from a teacher's token-level feedback on its own actions. The student's next decision, however, depends on how the environment responds. A recorded trajectory cannot supply that response when the student takes a different action, and building an environment for every domain is costly. Can the same teacher generate the world in which the agent learns? We intro...

### [Context, Not Craft: Situational Context Outweighs Prompting Techniques in LLM Decision Support](https://arxiv.org/abs/2612.36623v1)

- **Authors:** Jonathan Kuzmanko
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Can better prompts compensate for missing information when managers consult large language models (LLMs) on decisions? Prompting advice has shifted toward context engineering, yet the relative weight of situational information, prompting techniques and model choice remains unclear for decisions without a single obje...

### [Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design in ICLR Submissions](https://arxiv.org/abs/2612.37726v1)

- **Authors:** Mona Schirmer, Edward Eichhorn, Metod Jazbec, Eric Nalisnick, Michael Muthukrishna
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Deep research
- **Tags:** Deep research
- **Abstract summary:** LLMs now assist with every stage of AI research, from ideation and implementation to literature search and writing, and fully automated AI scientists seem within reach. But to what extent do LLMs already shape the choices of human researchers? We extract the research idea (problem, method, and evaluation) of all 100K papers submitted to ICLR from 2017 to 2027 and track how the toolkit researchers use to solve tech...

### [Benchmarking Agentic Large Language Models for Network Attack Detection](https://doi.org/10.21203/rs.3.rs-11934179/v1)

- **Authors:** Matthieu Aureille, Jan Fesl
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** We evaluate how reliably tool-using large language models (LLMs) can detect and identify network attacks by autonomously investigating stored packet captures (PCAPs). In this offline benchmark, each investigation starts with a raw PCAP and an editable catalog of eleven attacks. Each catalog entry describes a network behavior to look for and defines the corresponding attack label. The agent selects its queries, ada...

### [Knowing That, Knowing How, Not Knowing When: Conditional Knowledge Failures in LLM Reasoning](https://arxiv.org/abs/2612.28209v2)

- **Authors:** Yubo Li, Ramayya Krishnan, Rema Padman
- **Date:** 2026-11-01
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Language models can know a rule and how to use it, yet struggle to tell when it applies. We test this aspect of conditional knowledge across seven families of reasoning tasks. We pair problems where a familiar rule helps with similar ones where it leads to an error. Models judge whether to use the rule in one prompt and solve the problem in another. In six model-task pairs, models repeatedly misapplied a rule desp...

### [Self-Persisting Prompt Injection and Suffix-Cache Staleness in Context Language Models](https://arxiv.org/abs/2612.36131)

- **Authors:** Georgios Politis, Evangelos Pappas
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic memory, Continual learning
- **Tags:** Agentic memory, Continual learning
- **Abstract summary:** Modern AI agents save compute by editing or deleting parts of their own prompt mid-task. Context Language Models (CLMs) pair those live edits with Suffix Cache Reuse, which keeps GPU key-value memory for surviving text and shifts its positions backward instead of recomputing from scratch. That shortcut leaves a hidden security flaw. Deleting malicious text does not erase its influence. Hidden commands can survive...

### [UniRL: A Unified Framework for Generative Reinforcement Learning](https://arxiv.org/abs/2612.35213)

- **Authors:** UniRL Team
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** We present UniRL, a unified programming model and distributed runtime for reinforcement learning across single-stage and composed multimodal generative workflows. UniRL organizes trajectories into stage layers that record decoded outputs, conditioning inputs, rewards, and modality-specific replay states, while tracking parent--child lineage across stages for reward propagation and group-relative credit assignment;...

### [VS-Code Bench: Evaluating Coding Agents as General-Purpose Visual Problem Solvers](https://arxiv.org/abs/2612.34255)

- **Authors:** Lai Wei, Yatai Li, Junhao Zhou, Xing Wang, Jin Wang, Xiaoyu Chen, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Visual generative models based on diffusion or flow matching produce high-fidelity images and videos by aligning prompts with visual content in learned latent spaces. These spaces are opaque: when generation or editing fails, the error is difficult to trace directly to its source or correct in isolation. In contrast, programs offer an explicit, compositional alternative. Building on this explicit representation, c...

### [WorkX: A Privacy-first and Cost-efficient AI Assistant](https://arxiv.org/abs/2612.36899v1)

- **Authors:** DreamX Team, Yong Wang, Xiangxiang Chu, Ziyu Ma, Bin He, Xuecai Hu, et al.
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** As desktop agents become increasingly integrated into everyday workflows, their reliance on cloud inference raises concerns about data privacy and inference costs. Recent advances have enabled on-device models to handle a wide range of desktop tasks. However, complex, long-horizon tasks often require the complementary capabilities of local and cloud models. We present WorkX, a desktop agent that integrates on-devi...

### [Language-Reasoning JEPA: A Latent World Model for Planning over Language](https://arxiv.org/abs/2612.35332)

- **Authors:** Filipe Laitenberger, Patrick Haller, Alan Akbik
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Language models solve reasoning problems by generating one step after another, each according to its likelihood, without an explicit prediction of what a step would lead to before it is taken. In visual planning, such predictions are provided by action-conditioned joint-embedding predictive architectures (JEPAs), which predict the latent representation of the state that follows an action, so that a planner can sea...

### [Environment-Free Learning from Agent Trajectories with Bottleneck Upsampling](https://arxiv.org/abs/2612.38896v1)

- **Authors:** Shuyao Xu, Xinyu Zhu, Wei-Lin Chen, Zhepei Wei, Rongcan Pei, Kunjun Li, et al.
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Language agents are increasingly deployed in complex environments, and every deployment leaves behind trajectories. Rebuilding the environment for post-training, as reinforcement learning requires, is often impractical: it may be proprietary, involve real users, or be too expensive to run again. Environment-free lea...

### [Task Identity Lives in a Subspace: Parameter-Free Routing and Geometry-Managed Expert Allocation for Continual Learning of Language Models](https://arxiv.org/abs/2612.34486)

- **Authors:** Yazan Alshoibi, Naeemullah Khan
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Continual learning with a frozen language model keeps one small adapter, or expert, per task, but at test time the model must pick the right expert without being told the task. Existing methods pick it with a trained router, which drifts as new tasks arrive and must itself be protected from forgetting. We show that this choice needs no training. On the hidden states of a frozen model, each task occupies its own lo...

### [CURB: A Continual Learning Benchmark for Vehicle Motion Forecasting in Urban Scenarios](https://arxiv.org/abs/2612.34413)

- **Authors:** Zirui Li, Yunlong Lin, Lei Wei, Shuo Yang, Haohan Yang, Xiaocong Zhao, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** A vehicle motion predictor updated with data from a new location can lose accuracy at locations it has already learned. Fixed-split forecasting benchmarks cannot measure this loss, and published continual forecasters differ in predictor, task stream, and metric. We present CURB, a continual learning benchmark for vehicle motion forecasting. CURB separates the data stream, base predictor, continual learning algorit...

### [Daemonless Agent Trust-Boundary Control: Combining a Seven-State Immutable Memory Promotion Gate, Six-Fold Ed25519 Signed Command Verification, and a Serialized UNKNOWN Execution-Lock Ledger](https://doi.org/10.5281/zenodo.25514667)

- **Authors:** Hyeonseung Lee
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** long-term-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Autonomous language-model agents that promote short-term context into persistent memory solely by retrieval relevance remain vulnerable to long-term memory poisoning whenever unverified claims gain... Author: Hyeonseung Lee (TDS KOREA CO., Ltd., ORCID: 0009-0008-5337-8257).

### [Gated and Higher-Rank Delta Learning](https://arxiv.org/abs/2612.38228)

- **Authors:** Steve Ta, Yifan Zhang, Shuzhen Li, Jianyi Zhang, Hossein Valavi
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** Deep Delta Learning (DDL) corrects one key-value prediction per sublayer, leaving the residual state unchanged in directions orthogonal to the key. We derive two extensions from a common weighted ridge regression objective. In Gated Delta Learning (GDL), a ridge penalty scales the entire incoming state by γ_l=1-η_lλ_l. DDL-2 jointly corrects the r most recent predictions with an update of rank at most r. GDL-2 com...

### [Autonomous Agent Liability, Dispute Resolution, and Offline AER-1 Execution Receipts in 2027](https://doi.org/10.6084/m9.figshare.35470876)

- **Authors:** Brennan Zambo
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (89/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Technical whitepaper detailing how autonomous AI agents, enterprises, and multi-agent swarms resolve execution disputes and establish neutral chain-of-custody proof using the open AER-1 standard (https://zambo.dev/aer-1), live MCP tool execution (https://zambo.dev/mcp), SHA-256 Merkle handover chains, and HTTP 402 x402 Base USDC settlement (https://zambo.dev/api/x402/day-pass).

### [MAG: Unifying Retrieval, Reranking, and Search Planning through Shared Parameters](https://arxiv.org/abs/2612.37124v1)

- **Authors:** Dongxu Yang, Yuyu Luo, Youmin Chen, Ying Zhao, Xiaojian Liao
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (89/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** Agentic retrieval-augmented generation (RAG) often assigns retrieval, reranking, and search planning to separate models. We ask how far these stages can specialize through their inputs and computational depth while sharing one set of weights. In multi-hop search, the agent's current query often names the entity that...

### [MedTrace: Step-Verifiable Data and Reinforcement Learning for Medical Image Reasoning](https://arxiv.org/abs/2612.36561)

- **Authors:** Yifan Lu, Haolin Yang, Ziyun Zou, Adinath Madhavrao Dukre, Yulong Li, Xiwei Liu, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) has advanced medical vision-language models (Med-VLMs), yet outcome-only supervision leaves intermediate visual reasoning unverified. Reliable diagnosis demands a rigorous clinical trajectory before reaching a conclusion; collapsing this multi-step process into a single scalar reward allows correct answers to mask severe visual hallucinations while leaving erro...

### [RwR: Reconstructing High-Resolution Features without Reconstruction Loss](https://arxiv.org/abs/2612.36271)

- **Authors:** MinKyu Lee, Eunseo Koh, Kangmin Seo, Hyun-Cheol Kim, Hyon-Gon Choo, Jae-Pil Heo
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Universal feature upsamplers recover high-resolution (HR) features from arbitrary vision foundation models (VFMs), which is done by aggregating low-resolution (LR) features with a predicted kernel. Here, the kernel alone determines how LR features are aggregated, making it a key component in universal feature upsampling. However, existing methods supervise the kernel only by proxy through an output-level reconstru...

### [Language Models as Observers of Their Own Bias](https://arxiv.org/abs/2612.34280)

- **Authors:** Emilio Ferrara
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** relevant (87/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Self-diagnosis, self-critique, and cheap bias audits assume that a language model can report its own behavioral tendencies. We test whether models have privileged access to their stereotype bias before answering, or merely infer prompt risk like an outside observer. Across Qwen3.6-27B, Gemma-4-31B, and Mistral Small 3.2 (ten builds, seven quantized), 160 CEB stereotype-continuation prompts, and 400 judge-free BBQ...

### [TAGGRAPH v2: Hierarchical 5W Filtering for Auditable Agent Memory Retrieval](https://arxiv.org/abs/2612.36145)

- **Authors:** Yu-Shu Chen, Yu-Jung Liang, Pengtao Xie
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** relevant (87/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** agent-memory, llm-agents, memory-policy, benchmark, evaluation
- **Abstract summary:** LLM agents must deliver relevant evidence from growing interaction histories within limited reader contexts. Preserved interactions can still be excluded during retrieval and context selection. TagGraph preserves source interactions and indexes them with grounded hierarchical Who, What, When, Where, Why, and Extra t...

### [The Fusion of Large Language Models and Formal Methods for Trustworthy AI Agents: A Roadmap](https://arxiv.org/abs/2412.06512v1)

- **Authors:** Yedi Zhang, Yufan Cai, Xinyue Zuo, Xiaokun Luan, Kailong Wang, Zhe Hou, et al.
- **Date:** 2024-12-09
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large Language Models (LLMs) have emerged as a transformative AI paradigm, profoundly influencing daily life through their exceptional language understanding and contextual generation capabilities. Despite their remarkable performance, LLMs face a critical challenge: the propensity to produce unreliable outputs due to the inherent limitations of their learning-based nature. Formal methods (FMs), on the other hand,...

### [ParaTTT: Parallelizing Test-Time Training Layers with Deep Memories](https://arxiv.org/abs/2610.38255v3)

- **Authors:** Noel Loo, Neehal Tumma, T. Konstantin Rusch, Mathias Lechner, Alexander Amini, Daniela Rus
- **Date:** 2026-10-28
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier with public attention: Continual learning, Foundational advances, LLM training and reasoning
- **Tags:** Continual learning, Foundational advances, LLM training and reasoning
- **Abstract summary:** Test-time training (TTT) layers replace the linear fast-weight memory of modern recurrent architectures with a small neural network trained online by gradient descent. This nonlinear memory is more expressive than the linear memories of Gated DeltaNet and Mamba-2, but is difficult to parallelize: existing implementations such as TTT-MLP rely on sequential, block-wise weight updates that run several times slower th...

### [Large Language Models Do Not Always Need Readable Language](https://arxiv.org/abs/2606.19857v1)

- **Authors:** Jiayi Zhu, Haoxuan Peng, Junxi Wang, Liang Ke, Chen Zhang, Linfeng Zhang
- **Date:** 2026-06-18
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Large language models (LLMs) are commonly prompted and interfaced with human-readable natural language, even when the intended reader is another model. This paper investigates whether semantic information can be encoded in compact, non-standard textual forms that sacrifice human readability while remaining recoverable by LLMs. We refer to this class of model-centric textual representations as BabelTele, approached...

### [ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies](https://arxiv.org/abs/2612.10888v2)

- **Authors:** Yuanhong Zheng, Boyang Xia, Rui Wang, Ruichuan An, Jungang Li, Shujie Li, et al.
- **Date:** 2026-12-07
- **Source:** arxiv
- **Relevance:** relevant (84/100)
- **Reason:** Topic classifier with public attention: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** While modern video editors reliably handle conventional spatial and appearance edits, even frontier closed-source systems struggle on harder tasks requiring temporal choreography, causal reasoning, or reference-guided structural transfer. End-to-end editors entangle spatio-temporal planning with pixel synthesis, making it difficult to coordinate multi-step motion, physical interactions, and 3D structural changes d...

### [Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels](https://arxiv.org/abs/2612.36354v1)

- **Authors:** Aman Singh Thakur, Rishi Vedula
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topic classifier with public attention: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Panels of LLM judges increasingly evaluate model outputs, and agreement among the judges is often read as evidence that they track human judgment. Across seven benchmarks spanning chatbot preferences, summarization and machine translation, we find that six judges agree more with one another than with humans. However...

### [Small Hyperbolic Blocks, Direction-and-Magnitude Optimization, and Brier Scores for Embedding Hierarchies](https://arxiv.org/abs/2612.32595v1)

- **Authors:** Bram Cohen
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Hyperbolic space, a non-Euclidean geometry in which volume grows exponentially with distance, has become the standard setting for embedding hierarchies such as taxonomies and lexical databases. We explore how far this idea can be pushed by changing how hyperbolic embeddings are built and trained, rather than by adding model complexity. Three changes do most of the work. First, instead of placing each item in a sin...

### [The Platonic Representation Hypothesis](https://arxiv.org/abs/2405.07987v5)

- **Authors:** Minyoung Huh, Brian Cheung, Tongzhou Wang, Phillip Isola
- **Date:** 2024-05-13
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** We argue that representations in AI models, particularly deep networks, are converging. First, we survey many examples of convergence in the literature: over time and across multiple domains, the ways by which different neural networks represent data are becoming more aligned. Next, we demonstrate convergence across data modalities: as vision models and language models get larger, they measure distance between dat...

### [Imagining: Text-Only Training for Streaming Omni-Modal Interaction](https://arxiv.org/abs/2612.38500v1)

- **Authors:** Haolin He, Zheqi Dai, Yuan Feng, Kexin Huang, Yudi Shi, Qi Chen, et al.
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** A streaming omni interaction model (SOIM) processes audio, video, audio-visual, or text input chunk by chunk. After each chunk, the SOIM decides whether to reply in text or remain silent. Learning to stay silent for long intervals and respond proactively requires diverse, precisely annotated streaming data. For exam...

### [Break the Brake, Not the Wheel: Untargeted Jailbreak via Entropy Maximization](https://arxiv.org/abs/2605.10764)

- **Authors:** Mengqi He, Xinyu Tian, Xin Shen, Shu Zou, Jinhong Ni, Zhaoyuan Yang, et al.
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** relevant (81/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning, Foundational advances, LLM training and reasoning
- **Tags:** Foundational advances, LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Recent studies show that gradient-based universal image jailbreaks on vision-language models (VLMs) exhibit little or no cross-model transferability, casting doubt on the feasibility of transferable multimodal jailbreaks. We revisit this conclusion under an untargeted response-form threat model: the harmful textual instruction is kept unchanged, while no fixed prefix or response pattern is enforced. Our preliminar...

### [Understanding Active Perception in MLLM-Based Robot Policies](https://arxiv.org/abs/2612.20083)

- **Authors:** Sohyun An, Tong Xie, Cho-Jui Hsieh
- **Date:** 2026-12-12
- **Source:** huggingface
- **Relevance:** relevant (81/100)
- **Reason:** Topic classifier with public attention: Agentic AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** General-purpose multimodal large language models (MLLMs) have emerged as promising robot policies, yet their ability to perform reliable robotic manipulation remains limited. Despite evolving visual information needs during manipulation, existing MLLM-based robot policies predominantly rely on predefined viewpoints. In this work, we explore active perception as part of the MLLM's decision-making process, allowing...

### [WAMology: What Matters in World Action Modeling](https://arxiv.org/abs/2612.29375v1)

- **Authors:** Elie Aljalbout, Moritz Reuss, Alperen Degirmenci, Jenai Xuning Yang, Yashraj Narang, Fabio Ramos
- **Date:** 2026-12-17
- **Source:** arxiv
- **Relevance:** relevant (78/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** World action models (WAMs) jointly predict future video and actions, typically building on pretrained language-conditioned video models to yield generalist robot policies. Because WAMs are expensive to train, their numerous design choices remain largely under-studied, and new models often inherit them from prior wor...

### [A Programming Paradigm for Spatiotemporal Composability](https://arxiv.org/abs/2608.25512v1)

- **Authors:** Yifan Shi, Wei Zhang, Tianyi Cui
- **Date:** 2026-08-26
- **Source:** arxiv
- **Relevance:** relevant (77/100)
- **Reason:** Topic classifier with public attention: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Modern software -- from plugin systems to self-evolving agent harnesses -- increasingly requires dynamic composition, yet its formal foundations remain underdeveloped. We identify two orthogonal dimensions of the problem: temporal composability, the ability to completely revert a component's side effects upon removal, and spatial composability, the ability to declare and reactively manage inter-component dependenc...

### [GMAtari: An Atari Benchmark With Standardized Interface and Evaluation](https://arxiv.org/abs/2612.29626v2)

- **Authors:** Shibhansh Dohare, Gloria Kennickell, Rex Asabor, Joseph Modayil, John Carmack
- **Date:** 2026-12-17
- **Source:** arxiv
- **Relevance:** relevant (77/100)
- **Reason:** Topic classifier with public attention: Agentic AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** The Arcade Learning Environment (ALE) is a canonical environment for reinforcement learning research, with substantial work centered on 400k- and 200M-frame regimes. However, published results are often not directly comparable due to differences in environment configuration, training protocols, and statistical analysis. We introduce GMAtari, a benchmark designed to accelerate the development and reliable evaluatio...

### [NeuraTensor: Binary Spikes as the Input of a Selective State-Space Layer, and the Cost of a Narrow Surrogate Gradient](https://arxiv.org/abs/2612.36984)

- **Authors:** Peter Fulle
- **Date:** 2026-12-17
- **Source:** huggingface
- **Relevance:** relevant (77/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** NeuraTensor is an open-source PyTorch library for sequence models in which a layer of leaky integrate-and-fire neurons feeds a selective state-space layer: the binary spike vector is the only input of that layer and also sets its step size and projections. We describe the block and its implementation and measure a 414,436-parameter instance against an LSTM, a GRU and a Transformer of the same size on two byte-leve...

### [SunyaWM: Dissolving Platonic Forms into Co-Arising State-Action Flow](https://arxiv.org/abs/2612.38982v1)

- **Authors:** Taekhyun Park, Minseop Kim, Sunghyun Sim, Hyerim Bae
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (74/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Visual world models still believe in Platonic Forms. A latent state is treated as an Idea, an essence of its own (svabhāva), prior to and apart from the actions it serves. Yet we uncover a Rank--Control Paradox, where states with higher effective rank or linear probe $R^2$ can yield worse control, because control de...

### [VoxWM: A Self-Evolving Voxel World Model](https://arxiv.org/abs/2612.37697)

- **Authors:** Xingjian Tian, Zhehan Tan, Hongyi Chen, Guohuan Xie, Haoqin Zhang, Xinhao Huang
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (74/100)
- **Reason:** Topic classifier with public attention: Self-improving AI, Continual learning
- **Tags:** Continual learning, Self-improving AI
- **Abstract summary:** Interactive world models struggle to combine unbounded spatial persistence, faithful editing, autonomous dynamics, and drift-free observation because existing video and coupled 3D-state pipelines entangle memory, physics, and appearance inside bounded rollouts. We introduce VoxWM (Self-Evolving Voxel World Model), a decoupled paradigm centered on an unbounded, explicit Global Voxel Map as the sole cross-module and...

### [ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS](https://arxiv.org/abs/2612.38455)

- **Authors:** Weijie Wang, Donny Y. Chen, Zeyu Zhang, Duochao Shi, Akide Liu, Biao Wu, et al.
- **Date:** 2026-12-23
- **Source:** huggingface
- **Relevance:** relevant (70/100)
- **Reason:** Topic classifier with public attention: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Feed-forward novel view synthesis (NVS) generally follows two paradigms: explicit 3D Gaussian Splatting (3DGS) and latent NVS transformers. Although effective under sparse inputs, both degrade sharply as view density grows. Pixel-aligned 3DGS predicts redundant per-pixel primitives that amplify minor cross-view depth errors into double surfaces, floaters, and out-of-memory failures, whereas dense self-attention in...

### [Mira-Action: Canonical Visual Action Maps for Robotic World Models](https://arxiv.org/abs/2612.36781)

- **Authors:** Zeyuan He, Tianjia Liu, Yang-Tian Sun, Zehuan Huang, Rui Wang, Yan-Pei Cao, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (68/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Pretrained video diffusion models provide rich priors over motion and interaction, but low-dimensional, embodiment-specific robot commands lack direct alignment with their visual representations. We introduce Mira-Action, a visual action representation that expresses robot motion as sequences of pixel-aligned canonical coordinate maps (CCMs). Each valid robot pixel stores the normalized coordinates of its correspo...

### [Some Simple Economics of AGI](https://arxiv.org/abs/2602.20946v2)

- **Authors:** Christian Catalini, Xiang Hui, Jane Wu
- **Date:** 2026-02-24
- **Source:** arxiv
- **Relevance:** relevant (68/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** For millennia, human cognition was the primary engine of progress on Earth. As AI decouples cognition from biology, the marginal cost of measurable execution falls to zero, absorbing any labor capturable by metrics--including creative, analytical, and innovative work. The binding constraint on growth is no longer intelligence but human verification bandwidth: the capacity to validate, audit, and underwrite respons...

### [Build, Don't Play: Self-Improving LLM Research Agents Develop a Hearthstone Battlegrounds AI That Rivals Top Players](https://arxiv.org/abs/2610.33845v1)

- **Authors:** Changlian Ma, Limin Wang
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** llm-agents, deep-research
- **Abstract summary:** Can LLM agents carry a hard real-world problem from raw data to a system that holds its own against people? We study this in Hearthstone Battlegrounds, an eight-player auto-battler with stochastic shops and battles, hidden information and nearly a thousand interacting cards. We present AutoTavern, a self-improving r...

### [PACE: Research Proving Agent for Adaptive Conjecture Exploration](https://arxiv.org/abs/2610.33690v1)

- **Authors:** Shu Miao, Feiming Wang, Wentao Long, Chenyi Li, Kun Yuan, Zaiwen Wen
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Many mathematical research agents focus on solving problems with fixed statements. However, conjecture research, especially in applied mathematics, may require revising candidate questions or conclusions as investigation proceeds, coupling problem formulation with proof development. We present PACE, a research-proof...

### [PACE: Research Proving Agent for Adaptive Conjecture Exploration](https://arxiv.org/abs/2610.33690v1)

- **Authors:** Shu Miao, Feiming Wang, Wentao Long, Chenyi Li, Kun Yuan, Zaiwen Wen
- **Date:** 2026-10-24
- **Source:** openalex
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Many mathematical research agents focus on solving problems with fixed statements. However, conjecture research, especially in applied mathematics, may require revising candidate questions or conclusions as investigation proceeds, coupling problem formulation with proof development. We present PACE, a research-proof agent that supports this process through a structured research loop that selects mathematical objec...

### [$Δτ$-Bench: Pushing Agents Toward a Moving Capability](https://arxiv.org/abs/2610.34238v1)

- **Authors:** Shuofei Qiao, Xuanguang Pan, Yijun Chen, Wendi Feng, Bin Wu, Runnan Fang, et al.
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In this paper, we introduce $Δτ$-Bench, an executable agent benchmark that models the structural evolution of large tool ecosystems. In $Δτ$-Bench, independently evolving services continually reshape how tasks can be accomplished: familiar tools may disappear or be replaced, while more efficient alternatives emerge amid overlapping functionality and noisy documentation. Against this moving capability frontier, we...

### [ATTUNER: Recomputation-Free Agentic Context KV Reuse](https://arxiv.org/abs/2609.36722v3)

- **Authors:** Xinghao Chen, Junnan Dong, Cai Ke, Chak Tou Leong, Haocheng Sun, Keyu Chen, et al.
- **Date:** 2026-09-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents repeatedly load reusable content, such as skills, documents, and memory entries, into the current context. Re-encoding this content for every request wastes computation. Position-independent caching (PIC) alleviates this by encoding each artifact independently and reusing its key-value (KV) states at arbitrary positions, but it incurs a quality loss relative to full-context prefil...

### [Change2Task: From Repository Changes to Executable Coding Agent Tasks and Environments](https://arxiv.org/abs/2607.28591v4)

- **Authors:** Haomin Qi, Xingliang Wang, Xuanqi Gao, Baihui Sang, Xin Zhang, Minghua Ma, et al.
- **Date:** 2026-07-30
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Teams need a steady supply of executable tasks to train and evaluate coding agents. Past bug fixes and feature requests offer realistic tasks, but rebuilding old environments can be costly and brittle. Today's code already contains the solutions. We present Change2Task, which turns merged pull requests into executable tasks on a maintained revision of the same repository. It selectively undoes one change at a time...

### [CoEvolve: Counterfactual-Guided Co-Evolution of Memory and Collaboration in Multi-Agent Systems](https://arxiv.org/abs/2610.33539v1)

- **Authors:** Xufei Shi, Derong Xu, Wei Chen, Yanyu Yao, Zhi Zheng, Tong Xu
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language model (LLM)-based multi-agent systems have demonstrated remarkable capabilities across diverse tasks. Yet their memory and collaboration architectures often remain static, constraining continued adaptation and improvement over time. Recent work addresses this limitation by evolving memory or collabora...

### [CoEvolve: Counterfactual-Guided Co-Evolution of Memory and Collaboration in Multi-Agent Systems](https://arxiv.org/abs/2610.33539v1)

- **Authors:** Xufei Shi, Derong Xu, Wei Chen, Yanyu Yao, Zhi Zheng, Tong Xu
- **Date:** 2026-10-24
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language model (LLM)-based multi-agent systems have demonstrated remarkable capabilities across diverse tasks. Yet their memory and collaboration architectures often remain static, constraining continued adaptation and improvement over time. Recent work addresses this limitation by evolving memory or collaboration based on interaction experience. However, updates to these interdependent components are not ne...

### [CUA-Universe: A Scalable and Dynamic Environment for Hybrid GUI+CLI Agents](https://arxiv.org/abs/2609.05374v2)

- **Authors:** Haoting Shi, Wenhao Wang, Weicheng Fang, Yaozhong Liang, Tian Jin, Pengxiang Zhao, et al.
- **Date:** 2026-09-04
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Computer-use agents have advanced on benchmarks like OSWorld and AndroidWorld, but still act mostly through the GUI, often producing inefficient trajectories. Real-world computer work is hybrid, combining visual-state inspection with precise, high-throughput command-line operations, so capable agents must coordinate both modalities over shared application state. Yet scalable hybrid environments remain scarce becau...

### [From Human Intent to In-Orbit Action: A Self-Learning Large Language Model Agent for 6G Satellite Networks](https://arxiv.org/abs/2610.34387v1)

- **Authors:** Zhengqian Xu, Yasheng Zhang, Chenhua Sun, Shan Lu, Chengcheng Li
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Autonomous control of sixth-generation (6G) low Earth orbit satellite networks is hindered by the gap between high-level human intent and low-level control logic: translating a request such as "uninterrupted Arctic video" into a valid reinforcement learning reward still takes days of manual trial and error, and existing large language model translators cannot learn from the failures of the policies they generate....

### [Holding a Steady Course: Knowledge Evolution from Expertise and Lessons for Continual Agent Learning](https://arxiv.org/abs/2610.34043v1)

- **Authors:** Wenzhe Fan, Benjamin Steenhoek, Gaurav Mittal, Yu Hu
- **Date:** 2026-10-25
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous agents are increasingly deployed across sequences of related tasks, yet they often fail to retain and improve their knowledge over time. Existing approaches convert interaction trajectories into memories or reusable skills, but experience is not automatically reliable knowledge. Automatically collected sk...

### [Memory or a Clock? Auditing a Memory Advantage in XLand-MiniGrid with Seeds, Maps and Evaluation Noise Apart](https://arxiv.org/abs/2610.33816v1)

- **Authors:** Rodrigo Reveron-Fonseca
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** On a partially observable XLand-MiniGrid task, an LSTM agent beats a memory-free MLP by 25 percentage points. The gap looks like a clear case of memory. We ask two questions about it. First, how much of a measured gap is noise? Separating training seed, map and evaluation randomness in 60 runs, each re-evaluated thr...

### [Memory or a Clock? Auditing a Memory Advantage in XLand-MiniGrid with Seeds, Maps and Evaluation Noise Apart](https://arxiv.org/abs/2610.33816v1)

- **Authors:** Rodrigo Reveron-Fonseca
- **Date:** 2026-10-24
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** On a partially observable XLand-MiniGrid task, an LSTM agent beats a memory-free MLP by 25 percentage points. The gap looks like a clear case of memory. We ask two questions about it. First, how much of a measured gap is noise? Separating training seed, map and evaluation randomness in 60 runs, each re-evaluated three times, we find that about ten paired seeds detect a 10-point gap in final success. The binary "ta...

### [MindForge: Teaching Small Language Models Whole-Life-Cycle Software Engineering via Source-Free Program Synthesis](https://arxiv.org/abs/2607.27146v2)

- **Authors:** Yihao Chen, Shi Chang, Khaled Chawa, Feng Lin, Boyuan Chen, Shaowei Wang, et al.
- **Date:** 2026-07-29
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Coding agents have made substantial progress on software engineering tasks that modify existing codebases, including bug fixing and feature implementation. However, constructing a complete program from scratch remains a major challenge. One obstacle is the lack of scalable training environments for this from-scratch setting, spanning the whole software engineering life cycle, as existing environment-construction f...

### [MTA-Zero: Self-Improving Multimodal Deep Search via Online QA-Solver Co-training](https://arxiv.org/abs/2610.33799v1)

- **Authors:** Xiangyu Peng, Jiaxin Zhang, An Yan, Yu Li, Ran Xu, Zeyuan Chen, et al.
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models (MLLMs) have become strong visual reasoners, yet remain limited in open-world, multi-step search that requires grounding images, selecting tools, and integrating web evidence. Existing approaches typically construct and filter fixed offline corpora whose question distributions cannot...

### [MultiEvoSkill: Structure-Aware Multi-Agent Skill Evolution for Generalizable Skill Artifacts](https://arxiv.org/abs/2610.34260v1)

- **Authors:** Kounianhua Du, Jianxing Liu, Ruoshui Shan, Yucheng Zhang, Ke Li, Xing Sun, et al.
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Skill documents are becoming the default adaptation surface for frozen large language model (LLM) agents, but current skill generators face two key limitations. First, humans and different LLMs differ in how they organize procedural knowledge and approach task solving. Skills authored from a human or single-model perspective may therefore fail to align with the reasoning behaviors of other backbones, limiting cros...

### [Object-side Representation Engineering: Social Representations and their Function in Large Language Models](https://arxiv.org/abs/2612.27167v2)

- **Authors:** Jiaxing Wu, Wenqi Zhang, Yucheng Wang, Rui Lin, Guancheng Zhou, Junping Zhang, et al.
- **Date:** 2026-12-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models now interact extensively with humans and each other, raising concerns for multi-agent safety. However, little is known about how models internally represent their social counterparts or how those representations affect their behavior. We study social representations: a model's internal social impressions of other entities. We introduce object-side representation engineering (ORepE), which ext...

### [ParetoRSI-Gym: Can AI Agents Improve Language Models Across Multiple Domains?](https://arxiv.org/abs/2610.34386v1)

- **Authors:** Haojin Wang, Yangzhen Wu, Zeyi Chen, Jian Xie, Jiaying Ye, Lili Meng, et al.
- **Date:** 2026-10-25
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recursive self-improvement (RSI) requires an agentic system to design, train, and evaluate its own successor. Data-driven post-training is a central part of that loop, yet existing evaluations measure it on a single benchmark, where an agent selects from a static pool or distills a stronger model to push one score u...

### [Precise but Uncoupled: Do Multi-Agent Systems Correct Errors More Reliably with a Dedicated Reviewer Agent?](https://arxiv.org/abs/2607.15388v2)

- **Authors:** Chih-Hsuan Yang, Jingyan Jiang, Vikram Vasudevan, Cheng-Hau Yang, Huihuo Zheng, Benoit Cote, et al.
- **Date:** 2026-07-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Assigning a dedicated reviewer agent is a common design choice in LLM-based multi-agent systems. The intuition is that more precise feedback should lead to better answers. Does dedicated review improve team performance compared with peer discussion, where agents critique a shared answer and propose alternatives? We compare two complete protocols and two single-agent baselines using GPT-OSS and Gemma 4. The five ma...

### [Progressive Agent Skill Generation via Reinforcement Learning](https://arxiv.org/abs/2608.01678v4)

- **Authors:** Junhao Shen, Chengzhi Piao, Zhanqiu Zhang, Yiwen Guo, Hong Cheng
- **Date:** 2026-08-03
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent large language model agents often use external skills as modular procedural units that condition inference and improve complex task solving. Thus, automatically generating high-quality skills from documents or experience has become an important problem. Existing skill generation methods largely rely on heuristics or pipeline-style consolidation, which must be specially designed for different evidence source...

### [RefCraft: Benchmarking Visual-Reference-Conditioned Agentic Generation through Web Development](https://arxiv.org/abs/2610.26826v3)

- **Authors:** Yuchi Wang, Rongyao Fang, Weihao Yu, Xilin Wei, Tiancheng Gu, Dingkang Yang, et al.
- **Date:** 2026-10-19
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Beyond basic tool use and coding skills, effectively incorporating visual references into agentic generation is equally essential for applying AI agents to real-world productivity tasks. We study this crucial capability through webpage development, a practical and readily evaluable setting in which existing benchmarks remain largely idealized: they typically focus on reconstructing visual targets or generating web...

### [Same Stories, Different Journeys: Exploring Persona-Grounded Conversational Agents for Supporting Career Exploration with Peers' Posts](https://arxiv.org/abs/2607.11039v3)

- **Authors:** Pengping Tan, Baoquan Zhao, Shuai Ma, Zhenhui Peng
- **Date:** 2026-07-13
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Young job seekers frequently explore their career possibilities by browsing peers' posts that share job-seeking experiences. However, static browsing requires them to reconstruct fragmented cases and privately judge what others' experiences mean for themselves, sometimes intensifying anxiety through upward social comparison. In this paper, we examine how transforming these posts into persona-grounded conversations...

### [SCAD: Structured Credit Assignment and Distillation for Long-Horizon Agents](https://arxiv.org/abs/2610.03372v4)

- **Authors:** Shangyang Wu, Shuai Zhao, Ziyue Zhu, Jinyang Wu, Anh Tuan Luu, Haoran Luo
- **Date:** 2026-10-02
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Training long-horizon agents to solve complex tasks requires effective supervision over extended interaction sequences. However, sparse terminal rewards obscure intermediate contributions, while on-policy distillation can lose informative teacher guidance as student-generated histories grow. To address this problem, we introduce SCAD, which organizes interactions into planning and bounded subtask execution, distil...

### [SpatialCLI: Learning to Reason With Spatial Tools, Then Without Them](https://arxiv.org/abs/2607.27703v4)

- **Authors:** Yang Zhou, Zixuan Huang, Sunzhu Li, Zhuo Yang, Chen Zhang, Shunian Chen, et al.
- **Date:** 2026-07-30
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language models (VLMs) are increasingly used in embodied agents to interpret visual inputs, reason about spatial relationships, and make task-level decisions based on that reasoning. However, a fundamental capability mismatch remains: general VLMs can reason about the overall task but often miss the visual details that determine success, while specialist vision models can capture those details but cannot tr...

### [StateWise: Teaching Language Models to Track and Obey Evolving Constraints in Multi-Turn Dialogue](https://arxiv.org/abs/2610.33766v1)

- **Authors:** Samarth Varshney, Ritu Yadav
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Users of conversational assistants rarely state all requirements up front: they add constraints, amend them, withdraw them, digress, and return. Instruction-tuned LLMs fail here in two ways: active constraints stop being honored as turns accumulate (persistence failure), and withdrawn constraints keep being enacted...

### [StateWise: Teaching Language Models to Track and Obey Evolving Constraints in Multi-Turn Dialogue](https://arxiv.org/abs/2610.33766v1)

- **Authors:** Samarth Varshney, Ritu Yadav
- **Date:** 2026-10-24
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Users of conversational assistants rarely state all requirements up front: they add constraints, amend them, withdraw them, digress, and return. Instruction-tuned LLMs fail here in two ways: active constraints stop being honored as turns accumulate (persistence failure), and withdrawn constraints keep being enacted (relapse). The only existing repair we know of is an external ledger that re-injects a compiled spec...

### [TokenCast: Forecasting Token Consumption During LLM Agent Execution](https://arxiv.org/abs/2609.35760v3)

- **Authors:** Chaoqian Ouyang, Ling Yue, Libin Zheng, Hanghui Guo, Shengxiang Xu, YiShu Wang, et al.
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** When a large language model (LLM) agent executes the same task, token consumption can vary by over an order of magnitude across runs. The agent chooses its next steps based on tool feedback and intermediate results, while the growing context steadily inflates the input size of every subsequent call. The total consumption of a task is therefore hard to predict before execution and the prediction must be revised as...

### [Track, Rank, Crack: Epistemic Working Memory Scales Multi-Hop Reasoning in Language Agents](https://arxiv.org/abs/2607.12267v2)

- **Authors:** Ning Liu
- **Date:** 2026-07-14
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language agents that interleave reasoning and tool use degrade sharply as reasoning chains lengthen, even when each individual step is easy. We trace this to context dilution: an agent's investigative state (what it has confirmed, what it suspects, and what it still needs) lives only implicitly in a growing context window, where early discoveries are buried under later retrievals. We introduce SLEUTH, which makes...

### [Track, Rank, Crack: Epistemic Working Memory Scales Multi-Hop Reasoning in Language Agents](https://arxiv.org/abs/2607.12267v2)

- **Authors:** Ning Liu
- **Date:** 2026-07-14
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language agents that interleave reasoning and tool use degrade sharply as reasoning chains lengthen, even when each individual step is easy. We trace this to context dilution: an agent's investigative state (what it has confirmed, what it suspects, and what it still needs) lives only implicitly in a growing context window, where early discoveries are buried under later retrievals. We introduce SLEUTH, which makes...

### [Track, Rank, Crack: Epistemic Working Memory Scales Multi-Hop Reasoning in Language Agents](https://arxiv.org/abs/2607.12267v2)

- **Authors:** Ning Liu
- **Date:** 2026-07-14
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language agents that interleave reasoning and tool use degrade sharply as reasoning chains lengthen, even when each individual step is easy. We trace this to context dilution: an agent's investigative state (what it has confirmed, what it suspects, and what it still needs) lives only implicitly in a growing context window, where early discoveries are buried under later retrievals. We introduce SLEUTH, which makes...

### [What Can a VLA Learn from the Agent That Calls It? Task-Level Experience Distillation for Embodied Navigation](https://arxiv.org/abs/2611.16246v5)

- **Authors:** Jinze Tao, Yuxiao Han, Kangkang Dong, Yancong Wei, Xiaojun Zhu, Bokui Chen, et al.
- **Date:** 2026-11-12
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language-action (VLA) models often walk past the goal, stop too early or fail to recover after a wrong turn. A large language model (LLM) planner can guide the VLA, but repeated calls cost time and tokens. Can the VLA learn from the agent that calls it? The planner gives a frozen VLA sub-instructions, moves the robot with its own tools and decides when to stop. Imitating the VLA alone would miss the planner...

### [Are In-Context Images Worth a Few Dimensions?](https://arxiv.org/abs/2609.37659v2)

- **Authors:** Adhemar de Senneville, Xavier Bou, Jérémy Anger, Rafael Grompone, Gabriele Facciolo
- **Date:** 2026-09-29
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** There has been significant work on understanding the In-Context Learning capabilities of Large Language Models, especially on the induction circuit. For a few-shot classification task, the induction circuit leverages linear representations of each labeled example in-context in order to classify an unlabeled query. However, few works focus on how those linear representations are built in the first place. Leveraging...

### [Audio-R1: Audio Reasoning through Reinforcement Learning on Self-Supervised Tasks](https://arxiv.org/abs/2610.34609v1)

- **Authors:** Jihoon Jeong, Mirco Ravanelli, Zhepei Wang, Cem Subakan
- **Date:** 2026-10-25
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning is increasingly important for large audio-language models (LALMs), yet remains relatively underexplored compared with text-only and vision-language models. We introduce Audio-R1, a reinforcement learning (RL) post-training framework that revisits audio self-supervised learning as a source of verifiable rew...

### [CoLink: Global Compression and Knowledge Linking for Multi-Turn Dialogue Modeling](https://arxiv.org/abs/2610.34335v1)

- **Authors:** Lian Yan, Zhenbo Xia, Haotian Wang, Chen Tang, Yi Guan, Jie Liu, et al.
- **Date:** 2026-10-25
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Extracting salient information from long-horizon dialogue histories remains a significant challenge for Large Language Models (LLMs) due to the restricted context windows and efficient retrieval challenges. Current methods typically rely on history organization or local token-level optimization, suffering from infor...

### [CoLink: Global Compression and Knowledge Linking for Multi-Turn Dialogue Modeling](https://arxiv.org/abs/2610.34335v1)

- **Authors:** Lian Yan, Zhenbo Xia, Haotian Wang, Chen Tang, Yi Guan, Jie Liu, et al.
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Extracting salient information from long-horizon dialogue histories remains a significant challenge for Large Language Models (LLMs) due to the restricted context windows and efficient retrieval challenges. Current methods typically rely on history organization or local token-level optimization, suffering from information loss, retrieval redundancy, and myopic attention. Inspired by the view in cognitive science t...

### [Context Is King: How In-Context Specification Shapes the Geometry of Concepts](https://arxiv.org/abs/2607.24425v2)

- **Authors:** Elad David, Max Fomin
- **Date:** 2026-07-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models place structured concepts on geometrically faithful manifolds: weekdays lie on a circle, months on another, often read as a fixed world-model the network stores and looks up. Prior work shows that context can affect entity-token geometry while a strong pretrained prior remains prominent. We show where context takes over: at the final prompt token, after the model has read the rule and query,...

### [CoRE: Consensus Rewards via Equilibrium for Test-Time Reinforcement Learning](https://arxiv.org/abs/2608.09324v2)

- **Authors:** Ambuj Mehrish, Sebastiano Vascon
- **Date:** 2026-08-10
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On unlabeled test data, reinforcement learning lacks a ground-truth reward; test-time RL methods derive one from the model's own roll-outs, rewarding those that match the majority vote over N sampled answers. That vote discards a correct answer whenever it is a minority and scores every majority-matching roll-out identically. We replace it with CoRE (Consensus Rewards via Equilibrium): the N roll-outs form a graph...

### [Depth as Time in One-Step Generative Models](https://arxiv.org/abs/2610.03626v2)

- **Authors:** Arnold Caleb Asiimwe, William Yang, Sanghyuk Chun, Esin Tureci, Olga Russakovsky
- **Date:** 2026-10-02
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** The recent wave of one-step generative models, which compress the multi-step trajectory of diffusion via either distillation or learned flow maps, has reached an inflection point where they can generate high-quality images. Here, we ask a natural question that follows from these advances: what happens to the denoising trajectory of multi-step diffusion when generation is compressed into a single forward pass? We o...

### [Enabling Token-wise Importance Sampling in Off-Policy RLVR with Proximal KL Regularization](https://arxiv.org/abs/2610.18738v2)

- **Authors:** Hao Bai, Jiarui Yao, Tong Zhang
- **Date:** 2026-10-13
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Off-policy data in reinforcement learning with verifiable rewards (RLVR) can arise from asynchronous generation, rollout-training mismatch, and response reuse. Token-wise importance weighting avoids multiplying likelihood ratios across a response but generally biases policy gradients. We prove that, under coverage and local expressiveness conditions, full future KL credit makes the exact proximal optimizer the upd...

### [Learning Lean Feedback for Efficient Proof-Candidate Evaluation on GPUs](https://arxiv.org/abs/2610.21881v2)

- **Authors:** Lazar Milikic, Etienne Bamas, Emmanuel Abbe, Viktor Kunčak
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Training language models for formal theorem proving requires large numbers of verifier calls. Slow checks and timeouts often leave GPUs waiting and withhold rewards from potentially correct proofs. We train neural evaluators to predict Lean 4 verdicts and compiler feedback on GPUs using 4.84M labelled programs. We compare two validity classifiers with a feedback model that annotates proof attempts with predicted g...

### [Linear Reusable Neural Bases Architecture for Network Compression](https://arxiv.org/abs/2609.01550v4)

- **Authors:** Binshuai Wang, Mahyar Ghazanfari, Peng Wei
- **Date:** 2026-09-01
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Memory constraints remain a critical bottleneck in the deployment of large-scale AI models. Parameter sharing across network depth reduces model storage, but repeatedly applying an identical transformation limits flexibility across layers. Inspired by time--memory trade-offs in classical algorithms, we introduce the Linear Reusable Neural Bases (LRNB) architecture, an RNN-based framework that improves parameter ef...

### [Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks](https://arxiv.org/abs/2610.34563v1)

- **Authors:** Szymon Mazurek, Alberto Presta, Michał Byra
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Contrastive vision-language models such as CLIP typically rely on independently parameterized transformer blocks across depth. We investigate the extent to which these blocks can instead be reused recurrently while preserving the transferable capabilities of CLIP. We study recursive transformer backbones in which a small set of $N$ transformer blocks is applied $M$ times per forward pass. By holding $N \cdot M$ fi...

### [Rethinking GRPO for Large Reasoning Model Safety Alignment](https://arxiv.org/abs/2610.23085v2)

- **Authors:** Jiawei Chen, Yi Zhang, Jiawei Du, Zhonghou Lv, Tairan Chen, Junyuan Shang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large reasoning models (LRMs) exhibit strong reasoning capabilities but remain vulnerable to unsafe outputs. While Group Relative Policy Optimization (GRPO) is widely used for safety alignment, its group-relative optimization may provide insufficient safety-directed learning signals. In this paper, we identify two failure modes: advantage collapse, where homogeneous rollout groups yield vanishing advantages, and u...

### [Same Loss, Same Noise, Opposite Schedules: Noise Structure and Optimizer Normalization Jointly Determine Whether Learning-Rate Cooldown Helps](https://arxiv.org/abs/2607.12360v2)

- **Authors:** Subham Singh, Ashutosh Mishra, Subha Raut
- **Date:** 2026-07-14
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** The cooldown phase of a warmup-stable-decay (WSD) learning-rate schedule lowers the final training loss in some settings and does nothing in others. We study a controlled version of the question: with the loss and the gradient noise held fixed, can the optimizer alone decide whether cooldown helps? It can, for a simple reason. An SGD step is proportional to the gradient, so it shrinks on its own as the iterate app...

### [Secure and Functional Code Generation with Self-Evaluation](https://arxiv.org/abs/2610.33450v1)

- **Authors:** Md Afif Al Mamun, Gias Uddin
- **Date:** 2026-10-24
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) can generate functionally correct code that remains insecure. Security-focused fine-tuning can be expensive and is not always available, motivating inference-time approaches. Security-oriented prompting and retrieval can reduce vulnerabilities, but may also remove required behavior or ap...

### [Self-Evolution Reasoner: Continuous Optimization via Policy-Intrinsic Exploration and Exploitation](https://arxiv.org/abs/2610.34137v1)

- **Authors:** Wenhang Shi, Yiren Chen, Zhe Zhao, Jinhao Dong, Wei Lu, Xiaoyong Du
- **Date:** 2026-10-25
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) enables large language models (LLMs) to continuously self-improve their reasoning capabilities. Compared to RLVR's scalar rewards, recent self-supervised on-policy distillation methods leverage denser supervision signals. However, both paradigms suffer from explo...

### [Steering the Teacher: Improving On-Policy Self-Distillation for Thinking Models](https://arxiv.org/abs/2610.34005v1)

- **Authors:** Tiejin Chen, Xiaoou Liu, Hanyang Chen, Hua Wei
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy self-distillation (OPSD) trains a student on its own reasoning trajectories using token-level supervision from a reference-conditioned teacher initialized from the same model. However, access to the reference can induce teacher behaviors that undermine independent reasoning in thinking models, leading to reference hallucinations, where the student cites an unavailable reference to justify reasoning steps...

### [The Commit-Abstain Circuit: Why Language Models Hallucinate Instead of Abstaining](https://arxiv.org/abs/2609.32964v3)

- **Authors:** Vy Nguyen, Ziqi Xu, Jeffrey Chan, Estrid He, Feng Xia, Renqiang Luo, et al.
- **Date:** 2026-09-26
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models (LMs) often hallucinate by committing to confident answers rather than abstaining, even when they do not have enough information to answer reliably. A large body of existing work mitigates hallucination through detection or abstention mechanisms, but leaves open how models internally arrive at the decision to commit or abstain in the first place. We study this decision through mechanistic analysis,...

### [UCOB: Learning to Utilize and Evolve Agentic Skills via Credit-Aware On-Policy Bidirectional Self-Distillation](https://arxiv.org/abs/2606.29502v3)

- **Authors:** Songjun Tu, Chengdong Xu, Qichao Zhang, Yiwen Ma, Yaocheng Zhang, Linjing Li, et al.
- **Date:** 2026-06-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Skills can improve agentic reinforcement learning by reusing past experience as textual guidance, but retrieved skills are not always reliable. They may help in one state while misleading in another. This makes the common privileged-teacher assumption fragile, namely that a skill-conditioned prompt can be treated as a fixed teacher for the no-skill prompt. We propose UCOB, a framework that first learns when to uti...

### [UCOB: Learning to Utilize and Evolve Agentic Skills via Credit-Aware On-Policy Bidirectional Self-Distillation](https://arxiv.org/abs/2606.29502v3)

- **Authors:** Songjun Tu, Chengdong Xu, Qichao Zhang, Yiwen Ma, Yaocheng Zhang, Linjing Li, et al.
- **Date:** 2026-06-28
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Skills can improve agentic reinforcement learning by reusing past experience as textual guidance, but retrieved skills are not always reliable. They may help in one state while misleading in another. This makes the common privileged-teacher assumption fragile, namely that a skill-conditioned prompt can be treated as a fixed teacher for the no-skill prompt. We propose UCOB, a framework that first learns when to uti...

### [UCOB: Learning to Utilize and Evolve Agentic Skills via Credit-Aware On-Policy Bidirectional Self-Distillation](https://arxiv.org/abs/2606.29502v3)

- **Authors:** Songjun Tu, Chengdong Xu, Qichao Zhang, Yiwen Ma, Yaocheng Zhang, Linjing Li, et al.
- **Date:** 2026-06-28
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Skills can improve agentic reinforcement learning by reusing past experience as textual guidance, but retrieved skills are not always reliable. They may help in one state while misleading in another. This makes the common privileged-teacher assumption fragile, namely that a skill-conditioned prompt can be treated as a fixed teacher for the no-skill prompt. We propose UCOB, a framework that first learns when to uti...

### [Write What Matters: Disentangling Token Selection from Slot Allocation in Recurrent Memory](https://arxiv.org/abs/2610.34180v1)

- **Authors:** Chen Chen, Rui Cheng
- **Date:** 2026-10-25
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-sequence models must retain earlier information. Full attention keeps all past tokens but grows expensive, and recurrent-memory models compress history into fixed slots for linear-time processing. Limited capacity makes writes consequential: distractors can interfere with useful content, while skipped evidence cannot be recalled. Existing multi-slot memories write every token to the same number of slots, merg...

## Maybe Relevant

### [CoMATE: Consolidating Memory Across Trajectories for Long-Horizon Interactive Exploration](https://arxiv.org/abs/2612.38711v1)

- **Authors:** Jinsong Li, Xiaoyi Dong, Dongdong Chen, Dahua Lin
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** As agents take on increasingly complex and demanding tasks, reliable long-horizon performance is becoming essential but remains difficult to achieve. This difficulty is evident in long-horizon interactive exploration, where ARC-AGI-3 remains very hard for frontier models in official direct-play evaluations. Parallel...

### [A Goal-Driven Agentic AI Framework for Autonomous Partial Wave Analysis](https://arxiv.org/abs/2612.37520v1)

- **Authors:** Benhou Xiang, Shuangshi Fang, Beijiang Liu
- **Date:** 2026-12-22
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Partial wave analysis (PWA) is an essential tool in the study of hadron spectroscopy, enabling determinations of the quantum numbers, masses, widths, and couplings of hadron states by fitting coherent amplitude models to data. With increasing data statistics and model complexity, PWA becomes time-consuming and compu...

### [Agentic Interdependency Discovery with Bayesian Feedback for Railway Drainage Management](https://arxiv.org/abs/2612.38594v1)

- **Authors:** Sho Okazaki, Manu Sasidharan, Matthew Hamer, Carmine Galasso
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Infrastructure assets are often managed separately despite their interdependencies. Knowledge of how they interact is scattered across engineering manuals and inspection records. We combine a large language model with hierarchical Bayesian inference to identify and test relationships between railway drainage assets....

### [Agentic Performance Analysis of Heterogeneous and Large-Scale Parallel Applications](https://arxiv.org/abs/2612.38436v1)

- **Authors:** Dragana Grbic
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Performance tools for parallel applications produce profiles and traces from tens of thousands of processes, attributed to calling contexts on CPUs and GPUs, and interpreting them requires expertise in how they were measured. AI agents can write code and reason over data, but when they read performance databases dir...

### [Answer Graders in LLM Math Reasoning Repositories](https://arxiv.org/abs/2612.39009v1)

- **Authors:** Ehsan Rassekh
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Research on mathematical reasoning with large language models (LLMs) depends on answer graders: small programs that decide whether a model answer matches the reference answer. These programs are often copied from one repository to another. This paper studies 57 popular repositories; grader files are found in 25 of t...

### [Are Debate Topics Inherently Fair? Formalization, Empirical Analysis, and LLM-based Quantification of Topic Fairness Bias](https://arxiv.org/abs/2612.38578v1)

- **Authors:** Xiaoyong Huang, Guanlan Yue, Hao Wang, Heli Sun, Zejun Wang, Yuting Huang, et al.
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Debate topic fairness is a foundational yet under-explored issue in competitive argumentation: imbalanced topics grant one side structural advantages, causing outcomes to reflect inherent bias rather than debater capability. Despite its practical importance, existing work lacks formal definitions and ex-ante assessm...

### [Asynchronous RL Done Right: Balance the Nodes Before Bounding Staleness](https://arxiv.org/abs/2612.39594v1)

- **Authors:** Kazuki Fujii, Hayate Iso, Yueying Li, Pavani Majety, Pantea Zardoshti, Zichao Yue, et al.
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Disaggregated asynchronous RL (Async RL) assigns training and rollout to dedicated GPU nodes to reduce GPU idle time in LLM post-training. How stale data affects stability remains unclear. Prior work focuses on upper bounds such as maximum weight staleness ($W_{\max}$), but staleness depends on how the train:rollout...

### [Autonomous flowsheet synthesis, simulation, and analysis with a locally deployed language model agent: An open-standard interface to Aspen Plus®](https://doi.org/10.1016/j.compchemeng.2026.110044)

- **Authors:** Yeong Woo Son, C Kim, Ji Hun Pak, Dong Woo Kim, Kyoungmin Lee, Jong Min Lee
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** No abstract available.

### [BabelTox: A Multilingual Benchmark of Tool-Poisoning Defenses and Where They Fail](https://arxiv.org/abs/2612.39352v1)

- **Authors:** Aravind S, Harsh Kasyap
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model agents choose tools by reading publisher-written descriptions in any language; tool poisoning hides an instruction in one so that the agent harms its user. Because checks are normally built in English, a defense can first normalize the description: a language model, the normalizer, translates it...

### [Belief in Hand: Purely Tactile Object Reorientation from Unknown Initial Poses](https://arxiv.org/abs/2612.39744v1)

- **Authors:** Lennart Röstel, Johannes Pitz, Leon Sievers, Berthold Bäuml
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We study purely tactile, goal-conditioned in-hand reorientation: a multi-fingered robotic hand manipulates an object to a desired goal pose using only joint position and torque measurements, without vision. Unlike prior work, we give the agent no information about the initial object pose, so it must identify the pos...

### [BeliefGraph: Query-Independent Conflict Detection and Resolution for Long-Term Agent Memory](https://arxiv.org/abs/2612.36217)

- **Authors:** Jianhong Xin, Jake Schulte, Vinod Durairaj, Gary Chen, Rajeev Ranjan, Terry Ding, et al.
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI coworkers in a team's chat channels need one shared memory for many people over many months. The hard problem for that memory is conflict, not recall. A new fact on one topic can silently invalidate an older judgment on another, and two people can disagree. We present BeliefGraph, a memory layer that detects such...

### [BioBot: An AI-Powered, Retrieval-Augmented Question-Answering System for Evidence-Grounded Biomedical Learning](https://arxiv.org/abs/2612.39217v1)

- **Authors:** Withanage Bhagya Madushani Perera, Smitha Devidas Kumar
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The rapid growth and complexity of the biomedical literature create an educational challenge, as manually navigating extensive resources can be difficult and time-consuming. This highlights the need for tools that support efficient engagement with biomedical knowledge. This study presents BioBot, an AI-driven intera...

### [Breaking the Consumer Memory Wall: Empirical Evaluation of Unbuffered NVMe-Backed Conditional Memory, Hybrid Retrieval, and Sparse MoE Streaming on 8 GB Hardware](https://doi.org/10.5281/zenodo.25487079)

- **Authors:** Arbaz Khan
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** . Running capable large language models (LLMs) on entry-level consumer PCs with 8 GB GPU VRAM and 7.61 GB system RAM is constrained primarily by memory capacity and storage bandwidth rather than raw GPU compute. This empirical technical report (v1.2, December 2026) presents a seven-stage systems study, from first-pr...

### [CAMSPER: a governed agentic AI platform for data-intensive science](https://arxiv.org/abs/2612.39236v1)

- **Authors:** A. Molaeinezhad, M. Riello, N. A. Walton, R. Daniels, F. De Angeli, E. A. González-Solares, et al.
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We present CAMSPER, the Cambridge Scientific Platform for Exploration and Research, a governed agentic AI platform for data-intensive scientific research. It serves both data-oriented scientists and the engineers who build and run the infrastructure of large projects and surveys, with tools for each. CAMSPER agents...

### [Characterizing and Optimizing LLM Serving on Chiplet GPUs](https://arxiv.org/abs/2612.39729v1)

- **Authors:** Chihan Cui, Yang Zhou, Ming Liu
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The transition from monolithic to chiplet-based GPUs challenges conventional LLM serving optimizations. Modern serving systems overlook physically distributed compute, memory, and I/O resources, causing performance anomalies during concurrent computation and communication. Diagnosing these anomalies is challenging b...

### [ChromaMirrorHub and CycleARC: Geometric, Chromatic, and Forward-Inverse Inductive Biases for Pure-Scratch Visual Abstract Reasoning](https://arxiv.org/abs/2612.39531v1)

- **Authors:** Harish Santhanalakshmi Ganesan
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Pure-neural models trained from scratch on ARC-AGI-1 and ARC-AGI-2 offer a compact alternative to frontier LLMs, yet single-grid task-token models hide hundreds of millions of per-puzzle embedding parameters and overfit few-shot demos, while generic Transformers lack geometric reflection priors, cross-pair color equ...

### [Coordinating Domain-Specialized LLM Agents for Multi-City Travel Planning](https://arxiv.org/abs/2612.39379v1)

- **Authors:** Yaoxin Wu, Yue Yu, Hexiang Li, Jie Gao, Yingqian Zhang, Zhiyuan Liu
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Multi-city travel planning is a tightly coupled, multi-scale decision problem requiring mobility, accommodation, and activity choices to remain jointly feasible under temporal, spatial, budget, and user-specific constraints. We propose a structured agentic framework that explicitly coordinates these interdependent d...

### [CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents](https://arxiv.org/abs/2612.35695)

- **Authors:** Avinash Patnala, Sai Srinivas Somarouthu, Reetu Singh
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Running dozens or hundreds of stateful AI agents alongside a local open-weights LLM on a single tight-RAM Linux host exposes three concrete bottlenecks in stock Linux and stock vLLM 0.35.0. First, Linux swap keeps idle microVMs alive as host processes; inside a strict 5.0 GiB cgroup v2 cap, even 32 GiB of NVMe swap...

### [DocLayout-MM-RAG Bench: A Provenance-Linked Benchmark for Document-Structure Representation, Supporting-Evidence Retrieval, and Answer Generation](https://arxiv.org/abs/2612.38955v1)

- **Authors:** Andrew Brown, Christopher Baker, Karen Rafferty, Barry Devereux
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Purpose: We present DocLayout-MM-RAG Bench, a provenance-linked benchmark for evaluating retrieval-augmented generation (RAG) over visually structured documents across document-structure representation, supporting-evidence retrieval, and answer generation. Methods: The benchmark contains 80 reports and 1,559 evidenc...

### [Enhancing the reliability of retrieval-augmented generation for personalized language models via rationale quality modeling](https://doi.org/10.1038/s41598-026-77694-0)

- **Authors:** Jamiu T. Suleiman, Im Young Jung, Hokeun Kim
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) are increasingly used in personalized settings, where responses must be grounded in user-specific data such as schedules and preferences. In this regime, correctness depends on precise alignment with retrieved context, and even minor retrieval noise can lead to errors when models default...

### [FlashAdapter-KV: Post-Training Cross-Layer Latent Indexing for SSD-Based Sparse Attention Serving](https://arxiv.org/abs/2612.39343v1)

- **Authors:** YongShun Wang, Yong Ma
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Serving long-context agents and multi-thousand-step reasoning models requires offloading historical KV caches beyond GPU HBM, yet same-layer (d=0) sparse selectors leave physical NVMe SSD random-read latency fully exposed on the decode critical path. While continued pre-training systems hide SSD latency via a 1.5-la...

### [From Observed Trade-Offs to Learned Behavior in Autonomous Driving](https://arxiv.org/abs/2612.39539v1)

- **Authors:** Mohammad Elayan, Yongju Kim, Soyoung Ahn, Wissam Kontar
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous vehicles (AVs) in mixed traffic face a fundamental tension: risk, flow, and smoothness compete at every timestep, and the right balance depends on context. Most control approaches collapse this tension into a single scalar objective shaped by engineering judgment. This paper takes a different path. We ext...

### [KVQSA: Lightweight Query-Selective Attention Heads for Zero-Backbone-Training Local Long-Context LLM Acceleration](https://arxiv.org/abs/2612.38596v1)

- **Authors:** Zixing Wang, Zhuo Chen, Di Chai, Leye Wang
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-context inference on consumer and workstation GPUs is bottlenecked by KV-cache bandwidth during decoding. Natively trained sparse attention (NSA, MoBA) requires costly pretraining or fine-tuning, while datacenter distillation (D-LSA) targets multi-GPU BF16 serving at 1M-10M scale using hundreds of millions of t...

### [Language-model agents trained on expert analyses reconstruct coherent X-ray diffraction data](https://arxiv.org/abs/2612.35577)

- **Authors:** David Simonne, Ewen Bellec, V. Favre‐Nicolin, Tobias U. Schülli, Ericmoore E. Jossou, Sayantan Mondal, et al.
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Coherent X-ray diffraction imaging techniques map strain inside crystals with nanometer spatial resolution, but analyses rely on expert-guided non-convex phase retrieval procedures, where each dataset requires careful tuning of algorithm chains and candidate solutions. Here we show that training supplies judgement t...

### [Litchi: A Multiscale Agentic Simulator for Physical AI](https://arxiv.org/abs/2612.38163v1)

- **Authors:** Wanqi Zhong, Tianyu Xin, Jiankun Zhong, Haoran Liao, Heyang Yu, Haomin Li, et al.
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Simulation is to physical AI what a coding environment is to software agents: the place where ideas are run, checked, and improved. Simulators for embodied AI have gone through three generations (hand-crafted physics engines, GPU-parallel and photorealistic platforms, and data-grounded or generative simulation), and...

### [Making Heterogeneity Count: Agentic Design-Space Exploration for AI and HPC Systems](https://arxiv.org/abs/2612.39325v1)

- **Authors:** Kashyap Manjusha, Murali Emani
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** AI-HPC systems increasingly integrate diverse accelerators, including GPUs, SRAM-based dataflow processors, wafer-scale engines, and RISC-V accelerators, connected through vendor-specific scale-up links and competing scale-out networks. However, when does such heterogeneity improve performance under an equal-power b...

### [Marlin: Recurrent KV Memory for Looped Language Models](https://arxiv.org/abs/2612.39723v1)

- **Authors:** Konstantinos Sarantinos, Gregory Sarantinos
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Pretrained looped language models reuse shared Transformer blocks per token, but achieve 0.0% accuracy on unseen zero-leakage two-hop queries without chain-of-thought (CoT). This failure stems from two bottlenecks. Hidden states exiting a loop lie off the input embedding manifold, and in-place updates lack key-value...

### [PeakShift: Proactive Peak-Shaving Scheduling for Concurrent LLM Agents](https://arxiv.org/abs/2612.38940v1)

- **Authors:** Zeyu Zhu, Yi Sun, Jun Xia, Ceyu Xu, Yuan Xie
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large-scale evaluation and reinforcement learning increasingly require serving hundreds of large language model (LLM) agents on a single host. Overlapping memory bursts during tool execution can produce substantial peaks, forcing hosts to reserve excessive memory to prevent out-of-memory (OOM) failures and limiting...

### [Pruning Awakens the Jailbreak: Training-Free Pruning-Activated Backdoors in Safety-Aligned Language Models](https://arxiv.org/abs/2612.38785v1)

- **Authors:** Ziyad Fahoum, Ameen Ali, Lior Wolf, Mahmood Sharif
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We introduce PAJ (Pruning Awakens the Jailbreak), a training-free, pruning-activated jailbreak: a supply-chain attack that embeds a dormant vulnerability into an open-weight large language model (LLM) via only closed-form weight edits, without fine-tuning. The released model keeps the attack success rate (ASR) low o...

### [Resource Cloaking: Injecting Content to Trigger Safeguards and Deny Agentic Auditing](https://arxiv.org/abs/2612.39062v1)

- **Authors:** Abhishek Mishra
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recently, inference-time safeguards for frontier large language models have become more limiting, with providers noting that they can sometimes even interrupt otherwise benign work. This comes at the same time as agents are being given more autonomy and responsibility in their actions. In this work, we introduce a t...

### [SchedAgent: Towards Closing Long-Standing Open Instances in Job Shop Scheduling with LLM Agents](https://arxiv.org/abs/2612.38480v1)

- **Authors:** Kuan Xu, Ni Zhang, Zhiguang Cao
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Job shop and flexible job shop scheduling underlie production planning in discrete manufacturing, yet even extensively studied benchmarks retain long-standing gaps between the best known schedules and proven lower bounds. These gaps limit how precisely industrial scheduling software can be assessed. Large language m...

### [Securing Agentic AI with OS-Level Intent-Driven Capabilities](https://arxiv.org/abs/2612.38895v1)

- **Authors:** Miguel Lourenço, Matthias Neugschwandtner, Nuno Santos, Rodrigo Bruno
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agents are increasingly deployed to perform complex real-world tasks, enabling unprecedented levels of automation and flexibility. However, this emerging paradigm challenges existing system-level security models, which were designed around static and identity-based authorization. Such authorization mechanisms are...

### [See2Work: Benchmarking Working Agents in Realistic Visual Workspaces](https://arxiv.org/abs/2612.39200v1)

- **Authors:** Zhen Fang, Xinyu Liu, Zhiming Zhang, Yiran Zhu, Qisheng Su, Haodong Li, et al.
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AGI holds the promise of freeing people from the burden of work. Working agents offer a path toward that goal, but real work demands more than interpreting a single input or generating a fluent response. Agents must reconcile multiple materials, carry decisions across stages, and produce structured deliverables that...

### [Selection, Not Compression: Adaptive Context Management for Embodied Agents in Long-Horizon Manipulation](https://arxiv.org/abs/2612.39037v1)

- **Authors:** Jiaji Rao, Shengbang Liu, Yixian Zhang, Xinyu Shi, Chang Ge, Yuyang Yan, et al.
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Embodied agents powered by foundation models have become a mainstream paradigm for generalizable robotic manipulation. However, long-horizon manipulation accumulates redundant multimodal context, causing prohibitive token costs, high latency, and degraded task performance. Existing context management methods for LLM...

### [Specializing Language Models for EPANET Coding through Synthetic Data Generation and Fine-Tuning](https://arxiv.org/abs/2612.34530)

- **Authors:** Oriol Alàs, Ian Palacín, Lluís Echeverria, María del Carmen Ramírez-Trujillo, Marcel Ortiz, Júlia Machetti-Vallverdú
- **Date:** 2026-12-21
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Generative and agentic artificial intelligence is transforming system operation and management across engineering domains, enabling natural-language interaction, automated workflows, and decision support. Frontier Large Language Models (LLMs) demonstrate increasing capabilities in domain-specific engineering tasks,...

### [When Does Symbolic Structure Help Retrieval from Meeting Archives? Comparing Evidence Gathering and Precedent Search](https://arxiv.org/abs/2612.38552v1)

- **Authors:** Takumi Yamaguchi, Kazuki Takasan, Daisuke Hashimoto
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Advances in large language models (LLMs) and retrieval-augmented generation (RAG) have made grounded question answering widely practical. In enterprise settings, a natural application is supporting decision-making over meeting archives. Such archives face two distinct retrieval needs: gathering broad evidence across...

### [Zero-Dependency Tamper-Evident Local Memory Ledgers for Long-Horizon LLM Agents](https://doi.org/10.5281/zenodo.25514945)

- **Authors:** Hyeonseung Lee
- **Date:** 2026-12-22
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Long-horizon language agents accumulate operational history across dozens of sessions, creating three coupled systems pressures, namely linear startup-context growth, heavy host-memory and GPU... Author: Hyeonseung Lee (TDS KOREA CO., Ltd., ORCID: 0009-0008-5337-8257).

### [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409v1)

- **Authors:** Yunhao Liang, Li Meng, Shiwen Ni
- **Date:** 2026-12-23
- **Source:** arxiv
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory, llm-agents
- **Abstract summary:** External memory cards help language model agents reuse verified domain rules and tool conventions without repeatedly inspecting large environments. Evolving deployments rarely stay stationary or reset completely; instead, they undergo local drift, where a specific policy clause, column coverage rule, or API argument...

### [Exploiting Complementary Item Information for Generative Recommendation](https://arxiv.org/abs/2612.35385)

- **Authors:** Zhongjin Zhang, Cong Fu, Jiazhi Xia
- **Date:** 2026-12-21
- **Source:** huggingface
- **Relevance:** maybe (22/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Semantic IDs (SIDs) compress continuous item representations into discrete codes for generative recommendation. However, relying solely on a single SID limits the information available for prediction in two respects: a single SID space struggles to capture diverse item relationships, and quantization obscures fine-grained item information. To address these limitations, we introduce multiple independently construct...
