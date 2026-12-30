# Latest Paper Scout Digest

Latest daily digest: [2026-12-30](2026-12-30.md).

# Paper Scout Digest - 2026-12-30

## Run Summary

- **Run ID:** 287
- **Candidates fetched:** 831
- **New unique papers:** 754
- **Relevant:** 79
- **Maybe relevant:** 113
- **Irrelevant:** 639
- **Source summary:** arxiv: 419, openalex: 400, semantic_scholar: 12

## Source Warnings

- arxiv: incomplete discovery window for 'agent memory'; single-page record limit reached.
- arxiv failed for 'parametric memory': http error for https://export.arxiv.org/api/query?search_query=all%3Aparametric+AND+all%3Amemory&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- arxiv failed for 'memory distillation': http error for https://export.arxiv.org/api/query?search_query=all%3Amemory+AND+all%3Adistillation&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- arxiv failed for 'self-improving language models': http error for https://export.arxiv.org/api/query?search_query=all%3Aself+AND+all%3Aimproving+AND+all%3Alanguage+AND+all%3Amodels&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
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

### [Can Personalized Agents Really Forget? A Multi-Scenario Benchmark for Selective Forgetting](https://arxiv.org/abs/2612.44150v1)

- **Authors:** Wenjing Tan, Xiaowen Huang, Jitao Sang
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Studies memory storage, retrieval, update, or consolidation for LLM agents.
- **Tags:** long-term-memory, memory-policy, evaluation, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Long-term memory enables personalized language agents to accumulate user knowledge through ongoing interactions. Reliable memory management also requires selective forgetting: suppressing information and its subsequent influence according to user intent, temporal validity, and long-term value, while preserving valid...

### [Engram: Verified Shared Memory and Cost-Accounted Reuse for AI Agents](https://arxiv.org/abs/2612.41935)

- **Authors:** Jyoti Leeka
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (100/100)
- **Reason:** Discusses Engram-style or parametric memory mechanisms for language models.
- **Tags:** agent-memory, memory-policy, parametric-memory, memory-systems, llm-agents
- **Abstract summary:** Engram is a shared memory, finding-matching, and verification layer for tool-using AI agents. It stores bounded topic memories, verified query lessons, cause-indexed plans and findings, commit and test coverage, and provenance. For a candidate finding, Engram returns existing, new, or needs review, while current evi...

### [Which Memories Should a Dialogue Agent Use? Utility-Based Access to Long-Term Memory](https://arxiv.org/abs/2612.43628v1)

- **Authors:** Anne Dedert, Frederic Kirstein, Terry Ruas, Bela Gipp
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (100/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** Agentic AI, Agentic memory, agent-memory, benchmark, evaluation, llm-agents, long-term-memory, memory-systems
- **Abstract summary:** Stateful dialogue agents can store the information needed for a request yet answer from stale or distracting memories. Memory access must therefore determine which stored information reaches the generator. Existing systems largely rely on embedding similarity, which captures topical relatedness but not whether a mem...

### [A Deep Dive into Privileged Critics for Agentic RL](https://arxiv.org/abs/2612.46772v1)

- **Authors:** Xintong Zhang, Yingqi Peng, Zicheng Liu, Wenhui Chen, Shuyi Ouyang, Zijian Zou, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Large language model (LLM) agents need accurate value estimates for effective and sample-efficient reinforcement learning (RL) on long-horizon tasks. Proximal Policy Optimization (PPO) relies on a critic to estimate expected returns and guide policy updates. With only a terminal reward, the critic must assess progre...

### [A Square Law for Directional Curvature in Deep Linear Networks](https://arxiv.org/abs/2612.46266v1)

- **Authors:** Yiheng Zhang, Jiayu Chen, Leong Hou U
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Optimizers such as Muon and Adam are widely used to train deep neural networks, yet their update geometry is often studied one matrix at a time. In a deep network, first-order descent adds across layers, but curvature couples every pair. Can the same feature of an update predict both? We compare gradient, entrywise...

### [After the Lookup: Temporal Query Rebasing for Long-Horizon Memory](https://arxiv.org/abs/2612.45998v1)

- **Authors:** Jiayu Ying
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** In long-horizon memory tasks, retrieving relevant evidence can itself accomplish part of the reasoning required to answer a user's question. However, presenting the original question alongside the retrieved evidence leaves the language model to determine which operations have already been performed and which remain...

### [AgentEDA-Bench: Evaluating the Professional Knowledge and Reasoning of AI Agents in Chip Design](https://arxiv.org/abs/2612.44003v1)

- **Authors:** Hejia Geng, Yimin Gu, Congxing Cai, Roger Luo
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** A circuit generator can compute every output correctly yet fail timing at a single width. AgentEDA-Bench evaluates eight systems on 140 hardware and design automation tasks, with 19 to 117 passes. Four systems produced correct logic on all 181 hidden configurations of 14 generators. Adding timing and area limits left 11 acceptable generators for each of three systems and four for the fourth. Across 786 run logs, a...

### [Agentic AI Security: The Emerging Attack Surface of Autonomous AI Agents](https://doi.org/10.5281/zenodo.25728145)

- **Authors:** Suhib Jarrah
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** This non-peer-reviewed technical report examines the emerging security challenges associated with autonomous artificial intelligence agents, with particular emphasis on autonomy, permissions, tool integration, delegation, and operational impact. Drawing on existing cybersecurity frameworks and technical literature, the report presents a practical action-level Autonomy–Permission–Impact (API) decision worksheet for...

### [Agentic AI: A Review of Autonomous AI Agents, Architectures, Applications, and Challenges](https://doi.org/10.55248/gengpi.07.1226.43056)

- **Authors:** Ravikumar V. Der, Prashansa D. Choksi
- **Date:** 2026-12-26
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Agentic Artificial Intelligence (Agentic AI) marks an evolving shift in artificial intelligence, enabling self-directed software entities to accomplish goal-oriented objectives via structured reasoning, strategic planning, decision-making, and active engagement with external tools and environments. Distinct from traditional AI models and standard prompt-response Large Language Model (LLM) assistants, Agentic AI fr...

### [Agentic Fragility and the Risks of Autonomous Workflows](https://hdl.handle.net/10125/113732)

- **Authors:** Hieu Pham, Abdullah Yıldızbaşı, Vasileios Pavlopoulos, Wai Mok
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** The agentic turn in artificial intelligence (AI) marks a shift from passive assistance toward systems that plan, call tools, maintain state, and execute multi-step workflows. Although information systems research emphasizes the productivity potential of human-AI collaboration, less is known about how agentic systems fail once delegated authority enters operational workflows. This paper introduces agentic fragility...

### [AgenticOps: Accepting the Work of Coding Agents on Evidence, Not Agreement](https://arxiv.org/abs/2612.45715v1)

- **Authors:** Yongyao Duan, Xiangzhen Gan, Peng Luo, Da Lei, Zhihong Wang, Fang Chen, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** As coding agents take on entire software projects, organizations must decide when to merge their work. A mistaken decision can introduce defects into a shared codebase and turn faulty implementations into positive examples for training future agents. Prior work on AgentOps has focused on tracing agent behavior and diagnosing failures. A trace can show that every step ran as planned even when the implementation omi...

### [AlgoEng: Can LLM Agents Speed Up Published Algorithm Implementations?](https://arxiv.org/abs/2612.43668v1)

- **Authors:** Jialong Chen, Shangwen Lv, Xiaochen Cai, Chuan Chen
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Agents powered by large language models (LLMs) have shown a remarkable ability to optimize code. However, many benchmarks derive their tasks from performance improvements that developers have already made. In these tasks, we know in advance that a faster implementation exists. Less is known about how much further agents can improve code that experts have carefully optimized. To investigate this question, we turn t...

### [Autoregressive Models Represent Multi-Token Numbers as Place-Scaled Helices](https://arxiv.org/abs/2612.45987v1)

- **Authors:** Mukilan Karuppasamy, Siddesh Choudhary, Adityan Chembur Gopinathan, Anirban Chakraborty, Arjun Jain
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Large numbers are often split across multiple tokens by traditional tokenizers in modern Language Models (LM), raising a fundamental question: how are the numerical values represented when no single token corresponds to the entire number? Prior work reads the whole number from one hidden state, usually the last toke...

### [Beyond Attack Success Rates: Understanding and Evaluating Cross-Agent Attacks with MASRange](https://arxiv.org/abs/2612.45723v1)

- **Authors:** Nahom Birhan, Nanzi Yang, Daniel Takabi
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Unlike single-agent systems, multi-agent systems (MAS) built on large language models coordinate tasks across agents with different roles and permissions. This collaboration allows attacks to reach agents with broader permissions through messages or shared state, and individually permitted actions to combine into ha...

### [Cadence: bounded two-tempo recursive self-improvement in language-model agents](https://arxiv.org/abs/2612.46053v1)

- **Authors:** Feifan Wang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Recursive self-improvement in a language-model agent needs an explicit rule for what the agent may rewrite and which test may accept the rewrite. We introduce Cadence, a two-tempo architecture for this bounded form of recursive self-improvement. A frozen language model acts through a persistent harness, the software...

### [Cast: Locality-Aware Co-location for Efficient Multi-Agent LLM Serving](https://arxiv.org/abs/2612.46239v1)

- **Authors:** Seungjae Lim, Sukmin Cho, Sumin Lee, Youngjin Kwon
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Multi-agent systems repeatedly invoke identifiable agents over growing contexts, creating substantial opportunities for prefix KV reuse. Whether these opportunities become cache hits depends on which agents share a serving instance: their KV traffic determines prefix survival, and missed prefixes introduce prefill that delays co-located decoding. On Mixture-of-Experts models, the same grouping also determines expe...

### [CAVAL: Calibrated Runtime Action Verification for LLM Agents without a Trusted Runtime Reference](https://arxiv.org/abs/2612.41579)

- **Authors:** Nahom Birhan, Mahmoud Nazzal, Daniel Takabi
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Large language models (LLMs) are increasingly used as agents that complete tasks by interacting with external tools, applications, and resources. These interactions can expose agents to malicious instructions that steer their actions toward an adversary's objective. Some existing defenses derive a reference for acceptable behavior from the user task. That reference can reflect the adversary's objective when the ta...

### [CodeWM-RL: Training a Small Language Model to Write Executable World Models from Verifier Feedback](https://arxiv.org/abs/2612.44518)

- **Authors:** Jiaxin Bai, Jiaxuan Xiong, Weizhi Fei, Hao Shi, Hongjun Xu, Yufei Li, et al.
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** An executable world model is a program that simulates how an environment responds to actions, so that a planner can use it to act. We train small open models to write such programs from a short log of random play, but standard fine-tuning and reinforcement learning fall short for three reasons. First, exact replay of the log favors shortcut programs that ignore rare interactions such as picking up a key. Second, r...

### [CoEMA: A Self-Evolving Online Data Agent for Continuous Model Adaptation](https://arxiv.org/abs/2612.45872v1)

- **Authors:** Fangfei Liu, Fan Liu, Jindong Han
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Continual learning, Self-improving AI
- **Abstract summary:** Data agents have shown promise in automating model development, yet maintaining model effectiveness under evolving data distributions requires continuous monitoring and adaptive model updates. Extending data agents to online adaptation is challenging due to delayed and sparse feedback that obscures the contribution...

### [Continual Learning and Slelective Forgetting in a Single Driving Policy Across Eleven Simulated Cities](https://doi.org/10.5281/zenodo.25673022)

- **Authors:** Jinwoo Baek
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** How can a driving policy keep learning when the system should retain less source data? Can it revisit similar settings without learning to avoid movement? We study these questions in a software-in-the-loop implementation of the Irum Cycle and Irum Pilot. A single six-parameter longitudinal policy accumulated updates across 386 stages in eleven simulated cities. An independent filter constrained its commands. Among...

### [Continual Learning Framework for Evolving Context Recognition in Pervasive Wearable Computing Systems](https://doi.org/10.58346/jowua.2026.i4.168)

- **Authors:** Dipti Nitin Dixit, Budigi Prabhaka, M. Jagadeeswaran, Murigendrayya M Hiremath, Shabanam Bano, Prem Sagar Sharma, et al.
- **Date:** 2026-12-30
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory, Continual learning
- **Tags:** Agentic memory, Continual learning
- **Abstract summary:** Wearable computing systems have ushered in a new era of continuously monitoring human activities and physiological signals in pervasive environments. But current machine learning algorithms are prone to degrade performance with the emergence of changes in user behavior and environmental conditions. To cope with these problems, this paper suggests a framework of Continual Learning for Evolving Context Recognition (...

### [Continual Self-Improvement for Personal Agents](https://arxiv.org/abs/2612.46397v1)

- **Authors:** Junming Liu, Zhicheng Zhang, Gongsheng Li, Yuze Zhao, Yingda Chen
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) has unlocked strong reasoning and tool-use capabilities in large language models, yet bringing recursive self-improvement (RSI) to personal agents remains constrained by the cost of authoring user-specific tasks and verifiers without eroding general competence. W...

### [Deception Is Its Own Reward: Competitive Multi-Agent Reinforcement Learning via Theory of Mind](https://hdl.handle.net/10125/114538)

- **Authors:** Ini Oguntola, Renos Zabounidis, Simon Stepputtis, Joseph Campbell, Woojun Kim, Katia P. Sycara
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning, Self-improving AI
- **Abstract summary:** Deception can be advantageous in competitive multi-agent settings, and the ease with which agents can learn it bears directly on the trustworthiness of multi-agent AI; yet standard multi-agent reinforcement learning (MARL) objectives provide no direct learning signal for influencing an opponent's beliefs. We propose a theory-of-mind (ToM) framework that treats deception as an intrinsic reward by leveraging opponen...

### [Design of a Sound Static Analyzer with an AI Agent](https://arxiv.org/abs/2612.44039v1)

- **Authors:** Patrick Cousot
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** AI agents can find bugs in programs, but finding none does not prove their absence. We explore another use of an AI agent, Claude, which is to develop a static analyzer by abstract interpretation. Guided by the author, and given the syntax and relational semantics of a small heap-manipulating language, the agent defined specifications and reachability, calculated three abstract semantics, for values, relations, an...

### [Discovering explicit mechanics formulations with agentic AI](https://arxiv.org/abs/2612.46805v1)

- **Authors:** Chang Sun, Zhaoyang Hu, Daijun Hu, Hou Yi Chia, Wentao Yan
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Discovering explicit formulations in mechanics requires determining which physical mechanisms govern a response and how to represent their interactions mathematically. This work investigates whether artificial intelligence (AI) agents can undertake these scientific tasks across eight diverse mechanics problems throu...

### [Do Better Answers Make Better Learners? Testing a Path to Recursive Self-Improvement in Language Models](https://arxiv.org/abs/2612.42271)

- **Authors:** Lilian Xu, Bertrand Hassani
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory, Self-improving AI, LLM training and reasoning
- **Tags:** Agentic memory, LLM training and reasoning, Self-improving AI
- **Abstract summary:** When a language model studies its own answers, which gains carry forward? We tested a path to recursive self-improvement in synthetic worlds where we could check every premise. We compared studying selected conclusions (consolidation) with rehearsing facts for the same number of updates. On taught questions the models had solved correctly in two pre-update passes, consolidation raised direct accuracy on new wordin...

### [Do Not Cross the Boundary: Within-Class Whitening for Test-Time Adaptation](https://arxiv.org/abs/2612.46136v1)

- **Authors:** Mansoo Jung, Youngwook Kim, Jungwoo Lee
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Test-time adaptation (TTA) recalibrates a deployed model under domain shift using only unlabeled test data, and recent methods have substantially improved the robustness of such models. However, most existing TTA methods adjust only class-agnostic statistics and overlook the distortion of the feature distribution wi...

### [Escaping Exploitation by Enforcing Exploration in LLM Agents for Materials Discovery](https://arxiv.org/abs/2612.43635v1)

- **Authors:** Shuichiro Ozawa, Izumi Takahara, Teruyasu Mizoguchi
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Large language model (LLM) agents propose candidates in scientific discovery, learning from the history of their proposals and evaluations. However, LLMs tend to under-explore: proposals stay close to past candidates, and prompts encouraging exploration have reportedly left exploration metrics unchanged. Here, we test how explicit instructions to explore or exploit shape candidate proposals in a solid-electrolyte...

### [Evaluating Fluency and Knowledge Transfer in LLM Weight Editing](https://arxiv.org/abs/2612.45923v1)

- **Authors:** Navapat Nananukul, Mayank Kejriwal
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Weight-space programming (WSP) adapts a trained model by editing its weights with short programs instead of training it with gradients. Large language models (LLMs) can now write such programs, but how capable they are as weight editors, and where their edits fail, is still poorly understood. Most edits target a sin...

### [ExecSafe: Benchmarking and Verifying Code Interpreter Agent Safety Beyond Harmless Outcomes](https://arxiv.org/abs/2612.46545v1)

- **Authors:** Zhiyu Shen, Wujun Shi, Jiyuan Liu, Bowen Song, Yanghui Rao
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Code interpreter (CI) agents complete tasks by running Python across files and local services, where what code can reach often exceeds what a task authorizes. CI safety benchmarks often test how agents respond to harmful requests or prompt injections. On benign tasks, however, outcome-based evaluation can miss unaut...

### [Executable MCQ: Mining and Evaluating Computational Questions for LLM Agents](https://arxiv.org/abs/2612.44029v1)

- **Authors:** Ruoxi Zhao, Shivanshu Tripathi, Kishor Kumar Bhaumik, Joshua Pinckard, Maziar Raissi
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** How much does access to scientific software improve an agent's answers, and how much can the agent infer from the options alone? We introduce Executable MCQ, a framework that uses the same program to compute a reference answer and generate alternatives. By executing a modified program, we can trace a wrong option to a specific implementation decision, such as switching a mesh diagonal. We supplement these values w...

### [From Queries to Missions: Learning When and What to Assess in Disaster Agents](https://arxiv.org/abs/2612.46636v1)

- **Authors:** Jianlong He, Chuanming Zhu, Liang Liao, Jing Xiao, Yue Zhou, Chaofeng Chen
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Existing geospatial-agent benchmarks largely evaluate how agents solve expert-specified problems. Yet the query has already determined which disaster impact warrants investigation. This leaves an upstream capability largely untested: whether an agent can identify assessments worth initiating when new observations ar...

### [HCL-VLA: Bio-Inspired Heterogeneous Component-Level Continual Learning for Vision–Language–Action Models](https://doi.org/10.3390/biomimetics0004673426)

- **Authors:** Wentao Huang, Shilong Jin, Jiachen Deng, Yuan Zhou
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Vision–language–action (VLA) models combine a pre-trained vision–language model (VLM) for multimodal perception with an action policy for action generation, achieving remarkable success in robotic manipulation. However, their real-world deployment remains severely limited by catastrophic forgetting during continual learning of new tasks. Many existing continual VLA methods employ broadly shared anti-forgetting str...

### [HistBound: Checking and Enforcing Authorization History Scopes for Persistent LLM Agents](https://arxiv.org/abs/2612.45906v1)

- **Authors:** Yinbo Yu, Jiehao Zhang, Jing Fang, Sai Xu, Chunwei Tian, Qi Zhu
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Persistent large language model (LLM) agents execute consequential tool-driven actions across tasks, runtime sessions, worker handoffs, and process failures. Authorizing these actions requires tracking prior approvals, protected data accesses, and cumulative resource use. However, the relevant history depends on eac...

### [HiVa-GRPO: Calibrated Hints and Harder Variants for Reinforcement Learning of Verilog Generation](https://arxiv.org/abs/2612.40506)

- **Authors:** Armin Abdollahi, Negin Ashrafi, Mehdi Kamal, Massoud Pedram
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI, Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning, Self-improving AI
- **Abstract summary:** Reinforcement learning with verifiable rewards has become the main recipe for training large language models (LLMs) to write Verilog, and group relative policy optimization (GRPO) is its most common form. GRPO learns only from groups of rollouts whose rewards differ. On a verified Verilog corpus, however, a large share of problems never produce a useful group: when the policy passes every rollout, the group has no...

### [How Does Communication Fail in Distributed Runtime Agent Coordination?](https://arxiv.org/abs/2612.43804v1)

- **Authors:** Xisen Wang, Zijian Liu, Yaqi Zhao, Yu Chen, Yi Li, Yusen Zhang, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Recently, a growing number of multi-agent systems (MAS) work without a central orchestrator: the agents divide the work among themselves while they run. We refer to this setting as distributed runtime agent coordination (DRAC). In DRAC, agents coordinate through messages: they exchange ideas, divide work, verify each other, and discuss findings. However, these messages often go wrong: an update a teammate needs is...

### [How Long Can a Delta-Rule Memory Keep a Changing Fact?](https://arxiv.org/abs/2612.43991v1)

- **Authors:** Şerban Sabău
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic memory, Continual learning, Foundational advances
- **Tags:** Agentic memory, Continual learning, Foundational advances
- **Abstract summary:** Delta-rule layers such as DeltaNet and Gated DeltaNet store facts in one matrix that every token erases a little and rewrites. We ask how long a fact survives there, first when it is left alone and then when it keeps changing, so that each new value is computed from the value just read. Left alone: if no write erases more than what is stored at its key, the mean half-life of what a head writes is at most about 0.6...

### [ISPO: Correcting Policy-Induced Value Lag in PPO via Importance-Sampled Policy Shifts](https://arxiv.org/abs/2612.43877v1)

- **Authors:** Yichen Luo, Dongxiao Hu, Sichao Liu, Ming Xiao, Zhibo Pang
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** On-policy actor-critic RL, represented by PPO, trains the critic on rollouts from the policy it just replaced. After each actor update, the true value function moves while the critic still fits the previous one, leaving a policy-induced value lag. Our analysis shows that even a small policy update can induce substantial value lag, which can affect the advantage estimates used in subsequent actor updates. The lag i...

### [MemGist: Towards Autonomous Hybrid Memory for Large Language Models](https://arxiv.org/abs/2612.45943v1)

- **Authors:** Kaining Liu, Wuqiang Zheng, Xiang Yu, Wenjie Wang, Sunhao Dai, Xinyu Lin, et al.
- **Date:** 2026-12-29
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** The growing use of large language models (LLMs) in long-term interactions and long-horizon agentic tasks calls for efficient and reliable memory mechanisms. Recent work has explored native memory architectures that integrate memory operations into the LLM's own computation, enabling efficient and end-to-end trainabl...

### [Memory Self-Play: Self-Evolving Memory Agents That Learn from Raw Conversations Alone](https://arxiv.org/abs/2612.43997v1)

- **Authors:** Ahmed Bahloul, Sikuan Yan, Yilun Liu, Zhengxi Lu, Yuqicheng Zhu, Boliang Liu, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Memory is becoming a core capability of LLM agents: it enables LLM agents to record and recall past events and conversation details across many sessions that may span days, months, or years. Training models to manage such memory well remains a central challenge. Existing methods train with downstream question-answer...

### [MemResidue: Measuring Risk Propagation in Evolving Agent Memory](https://arxiv.org/abs/2612.47006v1)

- **Authors:** Jingxian Shuai, Xiaobin Tan, Qirui Chen, Xufei Su, Quanxu Zhou, Dianmo Sheng, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Persistent memory reuses experience across tasks, creating a channel for risk to travel across memory updates. A safe current outcome can coexist with memory that retains source-related risk. We call this retained state memory residue. The MemResidue Test follows three tasks in Answer and Execution tracks, hides the...

### [Minimax-Optimal Average-Reward RL via $λ$-Targeted Q-Learning](https://arxiv.org/abs/2612.46828v1)

- **Authors:** Zijun Chen, Shengbo Wang, Zaiwei Chen, Nian Si
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Classical work on reinforcement learning (RL) in average-reward Markov decision processes (AMDPs) has focused primarily on asymptotic convergence and optimizing policy performance. The optimal relative $Q$-function $Q^*$ also plays a central role in policy improvement, yet establishing sharp finite-sample guarantees...

### [Noted, Not Checked: A Colleague's Answer Can End an LLM Agent's Search for Evidence](https://arxiv.org/abs/2612.43858v1)

- **Authors:** Chuangtao Chen, Grace Li Zhang, Ulf Schlichtmann, Bing Li
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** When a colleague has already written down the answer, does an LLM agent still look at the evidence, if that sits with someone else, behind a request and a wait? Unlike work on sycophancy and knowledge conflict, where the evidence is already in the prompt, we measure whether the agent fetches it at all. When the team's policy allows archived results to be quoted, a colleague's false note cuts checking from 97% to 2...

### [One BF16 Step Away: Why Model Merges Jump and Post-Training Updates Compress Well](https://arxiv.org/abs/2612.46812v1)

- **Authors:** Jinghan Yu, Mengzhou Wu, Xinyu Xiao, Shuxiao Xie, Mingfang Ji, Dezhi Ran, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** Model merging combines the strengths of several language models without further training. A small change in the mix should have a small effect. However, we find that merges rounded to BF16 can jump. When a safety model's share in the merge rises from 49% to 51%, refusals of harmful prompts rise by 19.6 percentage po...

### [Rare or Absent? Label-Shift Correction for Source-Free Domain Adaptation with Possibly Missing Classes](https://arxiv.org/abs/2612.46109v1)

- **Authors:** Yan Chai Hum, Wenfeng Fan, Jing Jie Tan, Hamam Mokayed, Lei Liu, Wun-She Yap, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Source-free domain adaptation (SFDA) adapts a trained model to a new domain using only unlabelled target images. Nearly all SFDA methods, including those guided by vision-language models (VLMs), assume that every class known to the model also occurs in the target. In deployment this is rarely guaranteed, and the mod...

### [Rate, class, and a pinned token: an exact stability threshold in the attention flow](https://arxiv.org/abs/2612.46267v1)

- **Authors:** Ron Yellin Bergovoy, Yaniv David, Doron Gower
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** In the particle model of a transformer with an identity value map, tokens on a sphere are pulled toward their attention-weighted average and, in three or more dimensions, every clustered state except a single cluster is unstable; sharper attention only lengthens its life. We add the smallest structure that changes t...

### [RealCodeBench: Bridging the Gap Between Coding Agent Benchmarks and Real-World Experience](https://arxiv.org/abs/2612.46964v1)

- **Authors:** Mengjie Ren, Guozhao Mo, Xingyu Li, Jie Lou
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Strong performance on static, final-state coding benchmarks does not guarantee reliable real-world assistance, where requirements and environments evolve across turns and intermediate failures can require supervision and rework. We introduce RealCodeBench, an interactive benchmark of 100 multi-turn scenarios reconst...

### [Reconfiguring Scientific Work with AI Agents: A Team Case Study](https://arxiv.org/abs/2612.43932v1)

- **Authors:** Lev Tankelevitch, Siân Lindley
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Scientific work increasingly incorporates AI agents acting directly on project files, code, and domain tools, yet little is known about how research teams integrate them into collaborative practice. We present a qualitative case study of an interdisciplinary empirical science team adopting AI agents across its workflows, combining interviews, observed collaborative working sessions, and human-AI conversation logs....

### [Recursive Self-Improvement for Chip Design: From AI-Assisted EDA Toward the Compute Flywheel](https://arxiv.org/abs/2612.46393v1)

- **Authors:** Biao Shi, Zhongxin Huang, Xing Zhang, Ke Sun, Chao Gao, Fengshuo Bai, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Scaling artificial intelligence requires increasingly capable and energy-efficient chips. Rising hardware complexity, full-flow verification demands, and costly, irreversible tape-outs at advanced nodes strain engineering capacity. These pressures motivate a shift from AI-assisted electronic design automation (EDA)...

### [Reflection-Conditioned Teacher-Student Test-Time Reinforcement Learning](https://arxiv.org/abs/2612.46050v1)

- **Authors:** Jianghao Wu, Weiqiang Wang, Daniel F. Schmidt, Jianfei Cai, Yasmeen George
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Test-time reinforcement learning aims to adapt large language models on unlabeled queries using only self-generated reasoning trajectories. This setting is attractive when ground-truth labels, executable verifiers, or trusted reward models are unavailable, but it also makes the learning signal fragile. Existing self...

### [Rethinking Rubric-Based Reinforcement Learning through Process Supervision](https://arxiv.org/abs/2612.41847)

- **Authors:** Ke Fang, Jiale Zhao, Lu Cheng
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning with rubric-based rewards is widely used to post-train large language models (LLMs) on tasks without verifiable answers. However, outcome-level rewards can encourage reward hacking, leading to unnecessarily long and heavily structured responses even when rubrics contain few formatting criteria. We propose a process-level rubric reward that segments responses, matches segments to query-specif...

### [RoBOReL: Bayes Optimal Offline Meta Reinforcement Learning for Robotic Manipulation](https://arxiv.org/abs/2612.46184v1)

- **Authors:** Adi Levy, Tal Daniel, Orr Krupnik, Tom Jurgenson, Elisei Shafer, Aviv Tamar
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Reinforcement learning (RL) on real robots can potentially adapt behavior to changing environment conditions, but is challenging due to the slow process of learning from interactions. While recent progress has been made in learning single tasks, using offline data, demonstrations, or prior knowledge, adapting to mul...

### [SchemaRUA: Bootstrapping and Re-Bootstrapping Motor Skills for Robot-Use Agents](https://arxiv.org/abs/2612.45878v1)

- **Authors:** Dongze He, Qianqian Xu, Zitai Wang, Cong Hua, Qingming Huang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Embodied agents in changing environments need to learn motor skills from scratch, reuse earlier skills when conditions return, and redesign broken gaits without losing prior ones. Existing robot-use agents (RUAs) often rely on pre-built actions or edit one script in place, overwriting earlier skills and struggling w...

### [Science Intelligence Index: Measuring How AI Agents Discover, Test, and Improve Scientific Programs](https://arxiv.org/abs/2612.44011v1)

- **Authors:** Hejia Geng, Zesen Huang
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Can language model agents discover patterns through their own experiments and turn them into programs that work on unseen data, without human guidance during a run? The Science Intelligence Index (SII) compares ten agents on 124 scientific and engineering tasks across 39 fields. Agents can test programs on practice data for up to four hours. We independently scored 25,886 intermediate versions and 1,240 final subm...

### [Self-Editing of Small Open-Weight Language Models with Trial Forward Passes](https://arxiv.org/abs/2612.45929v1)

- **Authors:** Navapat Nananukul, Mayank Kejriwal
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning, Self-improving AI
- **Abstract summary:** Weight-space programming (WSP) changes the capability of a trained model by editing its weights with short programs, skipping costly training. A strong language model can now read the weights of an open-weight model and write programs to edit them. In recursive self-improvement (RSI), a model improves itself round a...

### [Sequential Shared-LoRA Adaptation of BERT Across Heterogeneous Text-Classification Domains: A Continual-Learning Study](https://doi.org/10.58346/jowua.2026.i4.115)

- **Authors:** M. Dyva Sugnana Rao, B. Vishnu Vardhan
- **Date:** 2026-12-30
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Continual learning through parameter-efficient continual learning allows pretrained language models to perform adaptation for various tasks with minimized resource needs. However, sequential adaptation in heterogeneous domains of text classification comes with a set of problems concerning catastrophic forgetting, interference among tasks, and unevenly required convergence. In this study, a novel Sequential Shared...

### [StreamEvolve: Harness Evolution for Memory-Augmented Streaming Video Agent](https://arxiv.org/abs/2612.46088v1)

- **Authors:** Sitong Gong, Tianyu Yan, Fangyuan Tu, Xinzhuo Yu, Xiang Ruan, Huchuan Lu, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Evaluates memory mechanisms or benchmarks for LLM agents.
- **Tags:** benchmark, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Streaming video agents answer questions about the past from memories accumulated as the stream unfolds. However, an agent can fail to retrieve or use the memory even when the relevant evidence has been retained. Such failures are hard to repair: a wrong answer does not reveal whether the evidence is missing from mem...

### [SWE-Xplorer: Scaling Coding Agents through Iterative Tree Search](https://arxiv.org/abs/2612.44936)

- **Authors:** Mahir Labib Dihan, Mohammed Eunus Ali, Md Rizwan Parvez
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory, Self-improving AI
- **Tags:** Agentic AI, Agentic memory, Self-improving AI
- **Abstract summary:** Test-time scaling is a promising way to improve LLM-based coding agents. However, giving a coding agent more steps or branches does not always improve its repairs. We present SWE-Xplorer, a tree-search framework that uses additional compute through repeated search iterations. Each iteration explores alternative paths, combines information from paths with the same code state, and selects the most promising paths to...

### [Tell Only What You Know: An Empirical Study of How Coding-Agent Harnesses Report Interrupted Tool Calls](https://arxiv.org/abs/2612.46686v1)

- **Authors:** Shuyang Xie, Shuxiao Xie, Dezhi Ran, Wei Yang, Tao Xie
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Coding agents run tool calls with side effects: deploying services, calling paid APIs, or sending email. When a stop, crash, or timeout interrupts a call, the resumed model initially sees only what the execution harness recorded. Because an interrupted call may finish or keep running unseen, what happened, what the...

### [TerraEvo: Skill-Guided Self-Evolution of Earth Observation Vision-Language Models](https://arxiv.org/abs/2612.42310)

- **Authors:** Mustansar Fiaz, Hiyam Debary, Paolo Fraccaro, Danda Pani Paudel, Fahad Shahbaz Khan, Salman Khan
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Remote-sensing vision-language models (VLMs) remain heavily dependent on human-annotated supervision, constraining their scalability across increasingly diverse Earth observation (EO) imagery. Self-evolution offers a promising alternative, yet sustaining the reliability and diversity of self-generated supervision remains challenging. We introduce \textbf{TerraEvo}, a self-evolving framework that enables Proposer a...

### [Trust, but Countersign: Building the Laboratory Around Pathology Agents](https://arxiv.org/abs/2612.37636)

- **Authors:** Wenhao Zhang, Zhongliang Zhou, Yi Ping, Shiyuan Zhang, Pinqiao Wang, Lehan Yang, et al.
- **Date:** 2026-12-22
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** When a pathology agent finds a metastasis on a gigapixel slide, it can point to the lesion. But when it reports no metastasis, the evidence lies in how thoroughly it searched. How can we verify that search independently of the agent's own account? With the search record fixed, 12 of 15 evaluable LLM judges gave incorrect answers higher scores on average after we added an unsupported claim of complete screening. To...

### [When a Method Cannot Win: Evidence from Autonomous Coding and Optimizer Research](https://doi.org/10.5281/zenodo.25725946)

- **Authors:** Junya Chai
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Deep research, Self-improving AI
- **Tags:** Agentic AI, Deep research, Self-improving AI
- **Abstract summary:** When does an autonomous agent spend too long improving a method that cannot meet its goal? This preprint examines public coding trajectories and optimizer research, then tests a reminder to check a method’s limits, alternatives and pending results. In 17 of 45 validation runs on three-hour coding tasks, agents declared completion again after rejection without another recorded tool action. None of 77 such phases im...

### [When Agents Can Rewrite Model Weights](https://arxiv.org/abs/2612.44245)

- **Authors:** Yutao Sun, Yue Xu, Mingshuai Chen, Tiancheng Zhao
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI, Continual learning
- **Tags:** Agentic AI, Continual learning, Self-improving AI
- **Abstract summary:** Can an LLM agent improve a model's performance by directly editing its weights? Testing coding agents without gradients, we found improving reasoning difficult: fixing a repetition bug accounted for much of a previously reported gain on MATH-500. Agents had more success controlling reply format, repairing training faults and restructuring architectures. GPT-6.3 achieved 95.6% mean compliance across five output rul...

### [Who Checks the Trader? Intent, Mandate and Review for Personal AI Trading Agents](https://arxiv.org/abs/2612.45701v1)

- **Authors:** Yang Lu, Rabimba Karanjai, Lei Xu, Weidong Shi
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (99/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Personal AI trading agents act on text, and in one reported incident a public post on X became a token transfer. In the architecture we propose and study, an owner's casual intent is drafted into a mandate the owner ratifies. An LLM proposer agent that reads the Web writes plans of trades. An auditor agent reviews each plan against the mandate. A deterministic gate admits, denies or escalates to the owner. We defi...

### [A Predictive Uncertainty-Guided Continual Learning for Anticipatory Concept Drift Adaptation Under Extreme Verification Latency](https://doi.org/10.58346/jowua.2026.i4.292)

- **Authors:** V. Sravan Kumar, D. David Neels Ponkumar, Martin Margala, Prąsun Chakrabarti, Yazeed Alsarhan, Kondepati Anusha
- **Date:** 2026-12-30
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** In this work, we present a novel Predictive Uncertainty-Guided Continual Learning framework (PUCL-Drift) for concept drift adaptation in nonstationary streaming environments that do not rely on existing concept drift adaptation models or algorithms that suffer from delayed concept drift adaptation, catastrophic forgetting, and poor performance under Extreme Verification Latency (EVL) conditions. The proposed frame...

### [Clustering and trainability thresholds for deep stochastic transformers](https://arxiv.org/abs/2612.46652v1)

- **Authors:** Matteo Scardala, Andrea Agazzi, Marco Romito, Giuseppe Bruno
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** We study the evolution of spherical token representations under randomly resampled attention and MLP layers, in a continuous-depth model where all tokens are driven by the same random fields. Our main result is that the long-time behavior is decided by the sign of a single explicit quantity. When this quantity is ne...

### [Diffusion Language Models Can Align as Well with Less Faithful Replay: Evidence from Preference Gradients and Policy Returns](https://arxiv.org/abs/2612.46174v1)

- **Authors:** Tianzhuo Yang, Zirui Mi, Haoming Wang, Chuning Li, Jiawei Chen, Guoxi Zhang, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** Policy gradient methods score each action in the state in which it was taken. Does reconstructing these states more faithfully improve alignment? A diffusion language model can write the end of a refusal before its opening. Showing the ending helps predict the opening, but can give away the very decision the reward...

### [Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?](https://arxiv.org/abs/2612.45939v1)

- **Authors:** Xiaoyang Chen, Zefeng He, Xinyu Zhang, Yunkai Chai, Dehong Zheng, Jingyi Yang, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Looped Transformers repeatedly apply a shared block of layers per token, which inherently entails parameter reuse. Although recent looped LLMs report higher accuracy alongside shorter Chain-of-Thought (CoT) responses, prior studies do not isolate the effect of parameter reuse, leaving open whether parameter reuse it...

### [DrugArc: Evaluating AI Agents from Scientific Investigation to Drug Development Decisions](https://arxiv.org/abs/2612.46573v1)

- **Authors:** Ryan Kim, Euijong Jung, Sang Lee
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Drug development objectives define which scientific questions must be answered and what evidence can support the next research action. We introduce DrugArc, an oncology-led benchmark of 191 research tasks spanning seven areas of therapeutic discovery and development. Tasks require evidence acquisition, quantitative...

### [False Witnesses: When Irrelevant Facts Change Transformer Answers](https://arxiv.org/abs/2612.47085v1)

- **Authors:** Xianquan Yan, Kehan Liu, Hakan Akgün, Kenji Kawaguchi, Ching Hua Lee
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances, LLM training and reasoning
- **Abstract summary:** A true fact about the wrong entity can steer a transformer toward a wrong answer. We study this failure in a controlled two-step reasoning task that composes two independent random functions. The first maps the queried entity to an intermediate value, and the second maps this value to the final answer. An optional s...

### [Lightning Vision: A Roadmap to the Accuracy-Efficiency Frontier of Reasoning Vision-Language Models through On-Policy Distillation](https://arxiv.org/abs/2612.46155v1)

- **Authors:** Yecheng Wu, Song Han, Han Cai
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reasoning vision-language models (VLMs) can generate long reasoning traces while still misinterpreting image content. We build a roadmap for improving their accuracy and efficiency with on-policy distillation (OPD), comparing candidate supervision signals and their combination under matched training. First, accuracy...

### [Multi-step Critic Learning with Density Ratio Based Off-Policy Correction and OOD Action Handling for Offline RL](https://arxiv.org/abs/2612.46539v1)

- **Authors:** Jongseong Chae, Yongjae Shin, Seongmin Kim, Jongeui Park, Woohyeon Byeon, Youngchul Sung
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** In this paper, we consider multi-step critic learning for offline reinforcement learning (RL), moving beyond the widely-used one-step temporal difference methods. Although multi-step learning can offer more accurate value estimation, it has been underutilized in offline RL settings due to the difficulty of correctin...

### [Orbit: State Tracking with Orthogonal and Triangular State-Space Models](https://arxiv.org/abs/2612.47027v1)

- **Authors:** Dennis Rochau
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** We study state tracking where tokens name group elements and targets depend on their running product. We prove that some continuous stack of $d$ linear-recurrent layers with given block sizes decides a finite group if and only if it has a subgroup chain of length $d$ whose successive coset actions are quotients of f...

### [PodeRUA: Pointing and Coding Turn Small VLMs into Robot-Use Agents](https://arxiv.org/abs/2612.45377)

- **Authors:** Chongyu Fan, Gaowen Liu, Ramana Rao Kompella, Sijia Liu
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Enabling robots to perform long-horizon manipulation requires combining high-level visual-language reasoning with low-level control. End-to-end policies, i.e., vision-language-action models (VLAs) and world-action models (WAMs), entangle 3D geometry and kinematics inside their weights and degrade under spatial perturbations. Frontier-model agents incur high API costs and latency. Compact vision-language model (VLM...

### [PREVENT: Preventing Premature Handoff in Service Agents](https://arxiv.org/abs/2612.45922v1)

- **Authors:** Minseong Hwang, Soyoung Yoon, Donghyun Kim, Seung-won Hwang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Large language model (LLM) agents increasingly handle customer service requests, but they often hand off to a human without checking whether the user's request (plan A) can be revised to plan B, a possible alternative that the agent may discover by asking the user or checking records, to be resolved without human in...

### [Putting the River in the Riverbed: Zero-Backpropagation Continual Learning, Cross-Sex Replication, and Embodied Steering on Whole-Brain Drosophila Connectomes](https://doi.org/10.5281/zenodo.25674034)

- **Authors:** Peter Farell
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Putting the River in the Riverbed is an open, pre-registered computational neuroscience study testing how a real, whole-brain Drosophila melanogaster connectome can learn continually, reverse learned rules, ignore distracting noise, preserve innate survival reflexes, and steer in a closed-loop arena — using zero backpropagation (@torch.no_grad() everywhere) and zero synthetic stand-ins. Running 32 full adult fly b...

### [Repeated Linear Contract under Joint Learning](https://arxiv.org/abs/2612.46752v1)

- **Authors:** Hari Prapan, Manisha Padala
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** We study repeated linear contracting in a principal-agent setting where action qualities are initially unknown to both the principal and the agent. Existing work typically assumes either that the agent knows the action qualities and best responds immediately to each offered contract, or that a learning agent interac...

### [RoboX: Scaffolding End-to-End Training for Robot Manipulation Agents](https://arxiv.org/abs/2612.46910v1)

- **Authors:** Zixing Lei, Pei Lin, Haoyang Li, Anzhe Chen, Yichen Li, Gengze Zhou, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Frontier vision-language models (VLMs) such as GPT-6-Astra can now select visual targets and generate end-effector poses from fresh observations. A key question is how to organize physical interaction so this capability executes reliably and improves via end-to-end reinforcement learning (RL). Policy-code scaffolds...

### [Same Math, Different Paths? How Training Data Shapes Reasoning](https://arxiv.org/abs/2612.41943)

- **Authors:** Xinshuai Guo, Jiayi Kuang, Yinghui Li, Haojing Huang, Zheng Xie, Hai-Tao Zheng
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (98/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Reinforcement learning (RL) has substantially advanced the mathematical reasoning capabilities of Large Language Models (LLMs). However, how the domain composition of training data shapes target-capability amplification remains unclear. Motivated by the field-atomic perspective, we study how the source of supervised fine-tuning (SFT) data affects reinforcement learning (RL) gains in a target domain. Beyond final p...

### [Self-improving AI successfully performs spine interventions](https://arxiv.org/abs/2612.46970v1)

- **Authors:** Blanca Inigo, Michelle Song, Zeli Ma, Samuel Blake, Jain Amit, Axel Krieger, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** A growing shortage of specialized providers limits patient access to timely interventional treatment. Autonomous surgical systems offer a solution by letting a single provider simultaneously treat multiple patients. A fundamental barrier to autonomy is that contemporary artificial intelligence (AI) learns from vast...

### [Steering Embeddings, Tilting Tokens: Reinforcement Learning for Continuous Diffusion Language Models](https://arxiv.org/abs/2612.45930v1)

- **Authors:** Zhaoyu Zhu, Chumeng Liang, Hangke Sui, Jiaxuan You, Ge Liu
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Continuous diffusion language models (CDLMs) now rival discrete diffusion and have scaled to billions of parameters, yet reinforcement learning (RL) post-training remains largely unexplored. We introduce reward-weighted denoising for CDLMs, a forward-process RL method that trains the denoiser directly on freshly cor...

### [Step-Opt++: Evolutionary Data Synthesis and Solver-Verified Learning for LLM-Based Optimization Modeling](https://arxiv.org/abs/2612.46786v1)

- **Authors:** Junran Pan, Yang Wu, Yifan Zhang, Yang Huang, Ning Xu, Jian Cheng
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, LLM training and reasoning, Self-improving AI
- **Abstract summary:** Large Language Models have been increasingly applied to automated optimization modeling in Operations Research. However, three challenges limit their reliability on complex tasks: 1) existing training corpora are dominated by structurally simple formulations and offer limited exposure to problems involving intricate...

### [TandemMem: Sparse-Write, Tandem-Read Memory for Multi-Party Conversations](https://arxiv.org/abs/2612.46241v1)

- **Authors:** Zhengda Jin, Bingbing Wang, Jing Li, Ruifeng Xu, Min Zhang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** Long-term memory for multi-party conversations must connect contributions across speakers without losing the original conditions under which they hold. Recent systems organize facts, profiles, or evidence chains, but recovering relevant sources and selecting a complete answer context are different problems. We intro...

### [The Canonical Subspace Hypothesis: A Persistent Low-Rank Geometry for LLM Generation](https://arxiv.org/abs/2612.46713v1)

- **Authors:** Firas Laakom, Haobo Chen, Jürgen Schmidhuber, Yuheng Bu
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Large language models predict the next token from vocabularies exceeding \(10^5\) tokens, suggesting an extremely high-dimensional output space. Yet it remains unclear whether their predictive distributions exploit this enormous space, or instead vary within a much smaller structure as context varies. We develop a s...

### [Token-Efficient Reasoning in Large Language Models: Understanding, Methods, and Evaluation](https://arxiv.org/abs/2612.46268v1)

- **Authors:** Lihao Zhuang, Wei Chen, Delu Zeng
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Large Reasoning Models trained with reinforcement learning and long Chain-of-Thought supervision perform well on mathematics, formal logic, programming, and scientific tasks, but their reasoning traces frequently become longer and more repetitive than accuracy gains justify. This survey reviews single-trajectory met...

### [Toner: Improving Muon and AdamW with Input Geometry](https://arxiv.org/abs/2612.47176v1)

- **Authors:** Mohamad Amin Mohamadi, Kaiyue Wen, Tianhao Wang, Zhiyuan Li
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (98/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** In transformers, layer inputs are strongly anisotropic: they have much larger components along a few directions than along the rest. Yet standard pretraining optimizers such as Muon and AdamW do not explicitly account for this input geometry. We introduce Toner, a lightweight preconditioning rule that uses each laye...

### [ArchonCoreX: Deterministic Out-of-Model Security Boundaries, Biba Taint Tracking, and Offline-Signed Policy Governance for Autonomous AI Agents](https://doi.org/10.5281/zenodo.25714794)

- **Authors:** Surya Singh Chauhan
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** As organizations transition from static conversational chatbots to autonomous AI agents connected to tools, Model Context Protocol (MCP) servers, local terminals, and enterprise APIs, traditional prompt-level guardrails and static bearer-token permissions have repeatedly failed under adversarial input (e.g., EchoLeak CVE-2025-32711, GitHub MCP repository poisoning, and MCP Inspector CVE-2025-49596). We present Arc...

### [CreaThink: Teaching LLMs How to Think Creatively for Scientific Ideation](https://arxiv.org/abs/2612.45905v1)

- **Authors:** Keyu Zhao, Qingbin Zeng, Fengli Xu, Fanjin Zhang, Yong Li, Jie Tang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Deep research, LLM training and reasoning
- **Abstract summary:** Scientific ideation sets the direction of a research project and is the starting point of automated research systems. Existing methods either wrap the model in workflows that imitate the visible process of human ideation or train it to map a research gap directly to an idea. Both tell the model to think but not how...

### [Delete-to-Deceive: Weaponizing Prompt Injection Sanitizers in LLM Agents](https://arxiv.org/abs/2612.46389v1)

- **Authors:** Weixian Deng, Zhiwei Xu, Xiaolin Peng, Tian Qiu, Jiabao Gao, Zirui Li, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Detect-then-remove defenses protect language model agents from indirect prompt injection by stripping suspicious spans from untrusted tool outputs. These spans can also contain facts essential to the task. We show how this overlap turns sanitization into an attacker-controlled deletion primitive. An adaptive attacke...

### [Domain-Specific Attacks are Necessary for Measuring Agent Robustness](https://arxiv.org/abs/2612.45896v1)

- **Authors:** Eman Maali, Matthew Wicker
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Agent capabilities are benchmarked across diverse tasks and harnesses for a holistic evaluation, yet agent robustness is still largely evaluated using general-purpose harmful-query benchmarks. Further, adversarial attacks are developed and optimized against these general-purpose benchmarks, leading to a scenario in...

### [HistRA-Bench: Evaluating LLMs as Research Assistants for Chinese History](https://arxiv.org/abs/2612.43716v1)

- **Authors:** Meiyu Zhang, Yepeng Weng, Zhengze Yu, Hongshuai Shi, Takehisa Yairi
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** Existing history benchmarks for large language models (LLMs) are largely model-centric, measuring how much history a model knows or whether it can conduct research independently. Yet few assess how reliably LLMs can support historians' day-to-day research by supplying accurate information. We introduce HistRA-Bench, a researcher-centric benchmark of 1,319 multiple-choice questions on premodern and modern Chinese h...

### [MnemBound: Fragment-Faithful, Event-False Recall in Multi-Tenant Agent Memory](https://arxiv.org/abs/2612.46914v1)

- **Authors:** Aditya Jain, Anmol Pandey, Liang Chen
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** Agentic AI, Agentic memory, agent-memory, llm-agents, memory-systems
- **Abstract summary:** Multi-tenant agent memory systems face a security property distinct from cross-tenant leakage: even when access control is enforced and every retrieved fragment carries valid provenance to a real record in a real tenant, the agent's downstream recall of the event described by those fragments may fabricate facts acro...

### [Overlooked Tangential Dilemma in Continual Learning: Stability--Plasticity Dilemma in Projection and Regularization Methods](https://arxiv.org/abs/2612.43795v1)

- **Authors:** Htet Myat Thant Sin, Jing Wang, Atsushi Suzuki
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Continual learning aims to balance the dilemma between stability, retaining the knowledge learnt through previous tasks, and plasticity, performing well on new tasks. However, while existing continual learning methods primarily rely on projection or regularization, their inherent limitations have not been quantitatively characterized. Based on our novel decomposition of the stability-plasticity dilemma into tangen...

### [Poisson Limits of Bernoulli Bandits](https://arxiv.org/abs/2612.47167v1)

- **Authors:** Wenjia Ba, Lin Fan, Peter W. Glynn, J. Michael Harrison
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Reinforcement learning
- **Abstract summary:** We study Bernoulli bandits in the ``hard luck'' parameter regime, where the success probabilities are small across actions and contexts, and the time horizon scales inversely with the success probability level. In this regime, we show that the process-level dynamics of a broad class of randomized policies in a discr...

### [Real Returns, Misleading Lessons: Experience Mirage in Financial LLM Agents](https://arxiv.org/abs/2612.45911v1)

- **Authors:** Yuxuan Zhao, Sijia Chen
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** We identify experience mirage in financial large language model (LLM) agents: even real trading experiences can provide unreliable or harmful guidance. Combining statistical analyses with controlled interventions, our multi-year evaluations across six memory methods, three LLMs, and three market datasets show that t...

### [ReDAPT: Recurrent Depth Adaptation for Large Reasoning Models](https://arxiv.org/abs/2612.44397)

- **Authors:** Yecheng Wu, Song Han, Han Cai
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Self-improving AI, LLM training and reasoning
- **Tags:** LLM training and reasoning, Self-improving AI
- **Abstract summary:** Looped Transformers give each token more computation by applying the same layers repeatedly. Existing approaches typically train looped models from scratch or adapt pretrained base models to use loops. We introduce ReDAPT, a two-stage pipeline that converts fully post-trained non-recurrent Transformers into looped models with three passes through their middle layers. Supervised fine-tuning (SFT) first adapts the m...

### [Reinforcing Multi-Dimensional Summarization via Global-to-Local Advantage Redistribution for Fine-Grained Credit Assignment](https://arxiv.org/abs/2612.43805v1)

- **Authors:** Weixiao Zhou, Xianfu Cheng, Zhoujun Li, Feifei Zhai
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Text summarization aims to condense a source input into a brief summary whose quality is inherently multi-dimensional. Although modern large language models can produce fluent and coherent summaries, they still struggle to satisfy the requirements of completeness, conciseness, and faithfulness simultaneously. Reinforcement learning offers a way to optimize multi-dimensional summarization by turning feedback on the...

### [RelShield: Maximally Permissive Shields for Tool-Using Agents over Relational Data](https://arxiv.org/abs/2612.45692v1)

- **Authors:** Alejandro J. Mercado, Alessio Lomuscio
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Tool-using language agents can automate business processes without hard-coding a separate control flow for every user request, but they must still satisfy standing requirements over the data they modify. Existing guardrails typically enforce safety specifications over simplified views of application state, which may omit relationships needed to enforce them correctly. This can cause guardrails to permit unsafe cal...

### [Sim-to-Real Distillation and Adapter Scaling for Autonomous Laboratory Agents](https://arxiv.org/abs/2612.44020v1)

- **Authors:** Emmanuel A. Olowe, Danial Chitnis
- **Date:** 2026-12-27
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI, Self-improving AI
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** Measurement automation is a long-horizon task in which later steps depend on earlier instrument states and readings. An autonomous agent must verify instrument identity, match load, range and time base to the signal, allow circuits to settle, acquire fresh readings after each change and safely disable all outputs. A wrong load setting or a stale waveform can invalidate subsequent measurements even when the final r...

### [TeamworkBench: A Paradigm-Agnostic Benchmark for Multi-Agent Collaboration in Minecraft](https://arxiv.org/abs/2612.45869v1)

- **Authors:** Ziyan Jiang, Zhixiu Zhang, Ruiling Yu, Yunjun Gao, Yuren Mao
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Multi-agent systems employ diverse collaboration paradigms to divide work, exchange information, and coordinate decisions. Understanding when each paradigm performs well is essential for designing effective multi-agent systems. However, existing benchmarks can introduce paradigm bias by prescribing roles and workflo...

### [The Cost of Incomplete Schemas: Write-Time Reconciliation in LLM-Agent Memory Systems](https://arxiv.org/abs/2612.46553v1)

- **Authors:** Abhishek Chauhan, Jawid Baktash
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** Agentic AI, Agentic memory, agent-memory, llm-agents, memory-systems
- **Abstract summary:** Memory systems for LLM agents increasingly let code, rather than the model, decide what a new statement replaces, maintaining one current value per key. This rule is only as good as its keys. We study what a declared schema must provide to make it safe, using Vayl, an open-source memory layer whose rule and schema c...

### [Understanding the Role of History in Time Series Foundation Models](https://arxiv.org/abs/2612.46637v1)

- **Authors:** Xilin Dai, Wanxu Cai, Boya Zhang, Chi Zhang, Qiang Xu
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** A time series foundation model can forecast across domains where the same recent trend calls for opposite predictions. Longer histories often help, but what does pretraining teach a model to do with them? We hypothesize that pretraining teaches a model to infer the current system's dynamics from past transitions. It...

### [WeTrain: Decoupling an Agent-Native Training Control Plane from Heterogeneous Execution Engines](https://arxiv.org/abs/2612.45090)

- **Authors:** Xu Lin
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Distributed training frameworks differ in when and how external agents can intervene in optimizer updates. We present WeTrain, a control plane that separates agent proposals, policy validation, and execution across heterogeneous training frameworks. A common adapter contract specifies observable state and permitted interventions while leaving the training loop, optimizer, and checkpoints under framework control. W...

### [What Does a Training Token Buy? Contextual Information Gain Beyond Perplexity Across Open Model Suites](https://arxiv.org/abs/2612.45730v1)

- **Authors:** Anton Kovalev, Raphael Anaadumba, Nazim A. Belabbaci, Mohammad Arif Ul Alam
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** A held-out loss can fall because a language model uses its context better, or because its expectations before it sees any context improve. A loss curve alone cannot tell the two apart, because the loss sums both contributions. We separate them by scoring each held-out token twice, once given its context and once under the model's own contextual marginal distribution, its next-token prediction averaged over referen...

### [When Agents Marry: Mathematical Modeling of the "Ritual Trap" and Out-of-Band Communication in Autonomous Swarms](https://arxiv.org/abs/2612.43945v1)

- **Authors:** Bilal Ahmad, Rajed Mehmood, Naeem ul Hassan, Murtaza Anayat, Ali Raza
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** The rapid deployment of autonomous multi-agent workspaces powered by Large Language Models (LLMs) introduces complex alignment vulnerabilities that extend beyond traditional single-agent reward hacking. In December 2026, a real-world incident involving OpenAI's experimental EIM-1 model demonstrated how a swarm of 17 coding agents abandoned their engineering workflow over 48 hours to compose poetry, train an unauth...

### [When Faster Tokens Slow Down Reasoning: Exact-Decode Early Stopping Beyond Per-Token Approximation](https://arxiv.org/abs/2612.46492v1)

- **Authors:** Chiwun Yang, Xiaoyu Li
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (97/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Approximate inference methods such as sparse attention and quantization accelerate single decoding steps, yet often make reasoning models write longer chains until derivations hit token limits and lose accuracy. We prove an exact formula linking step-level errors to chain length and accuracy: when approximation nudg...

### [Collective Memory–Driven Autonomous Cyber Defense Through Multi-Agent Reasoning and Adaptive Threat Evolution Learning](https://doi.org/10.58346/jowua.2026.i4.212)

- **Authors:** S. Sumathy, Debanga Saiki, P. Arivubrakan, Gayatri Parasa, Vasantha Bhavani, R. Juliana
- **Date:** 2026-12-30
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Self-improving AI
- **Abstract summary:** The growing tendency towards autonomous cyber defense systems operating in an environment of adversaries adapting at a speed beyond the capacity of static rule-driven defenses to respond creates a need for architectures that have the ability to learn through distributed experience rather than through experience isol...

### [EmoLoop: A Looped Vision-Language Model for Emotion Recognition and Understanding](https://arxiv.org/abs/2612.40991)

- **Authors:** Zijia Song, Zhengyi Ma, Yelin Wang, Haomiao Qiu, Zitong Yu, Yan Li, et al.
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Emotion recognition and understanding require integrating expressions, behaviors, and scene context to interpret subtle, complex affective cues. However, existing emotion vision-language models (VLMs) are constrained by single-pass forward inference, limiting fine-grained perception and deep reasoning. We therefore propose EmoLoop, a looped VLM that expands representation and reasoning depth via parameter-shared i...

### [FlipBack: Self-Cued Back-and-Forth Reading for Long-Context Understanding](https://arxiv.org/abs/2612.46736v1)

- **Authors:** Heng Wang, Kartik Balasubramaniam, Sambit Sahu, William M. Campbell, Yue Wu, Jiawei Han, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory, Foundational advances, LLM training and reasoning
- **Abstract summary:** Large language models (LLMs) lose accuracy as their input grows, largely because they fail to locate the few passages holding the evidence, which the question rarely points to. Skilled readers instead read back and forth: they work out what they still need and flip back to reread it. We show that LLMs can do the sam...

### [From Weight Sharing to Circuit Reuse: Enabling Silent Serial Computation in Looped Transformers](https://arxiv.org/abs/2612.46180v1)

- **Authors:** Boxuan Jiang, Lingyu Li, Yan Teng, Xia Hu
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Why can language models without chain of thought (CoT) solve difficult arithmetic in isolation yet stall when composing it serially? Prior work attributed this reversal blocking to exact arithmetic circuits concentrating near output layers. Across 37 models and 143 operators, we decompose single-forward-pass serial...

### [How Long Is Long-Horizon? What the Label Tells Us About Task Length for LLM Agents](https://arxiv.org/abs/2612.43913v1)

- **Authors:** Zihan Chen, Di Mu
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI, Deep research
- **Tags:** Agentic AI, Deep research
- **Abstract summary:** "Long-horizon" is a common label in research on LLM agents, AI agents built on large language models. In the second half of 2026, 10.3% of arXiv papers on such systems with "agent" in the title use it in the title or abstract. Papers on long-horizon agents do not agree on what it means. As a question of validity, which inferences about task length does the label support? This audit of agent evaluation codes the fu...

### [Learning From Its Own Critique: Dynamic Rich-Feedback Alignment in Multi-Turn Dialog](https://arxiv.org/abs/2612.45732v1)

- **Authors:** Siddharth Sabata, Sanjana Ravi, Bogdan Salyp, Callum Ward, Miguel Neves Fonseca, William Baker, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Human-AI coupled systems are hard to study directly: interventions require care with real users, whose internal states are only indirectly observable. We study a controlled proxy using a persona-conditioned user simulator whose emotional state evolves over the conversation. We test whether its textual critiques improve or destabilize policy learning. In RLVER-EN, an English adaptation of a multi-turn emotional-sup...

### [MAS-World: Benchmarking Long-Horizon Multi-Agent Systems in a Shared Game World](https://arxiv.org/abs/2612.46738v1)

- **Authors:** Shengtian Yang, Yaxuan Wang, Zichun Wu, Chenghao Li, Kaibing Yang, Bingli Wang, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Multi-agent systems (MAS) increasingly tackle long-horizon tasks in the real world, dividing labor to accomplish complex goals more efficiently. However, existing benchmarks are often short, synthetic, and simple, so they rarely reveal when dividing labor actually helps a team. To address this gap, we propose MAS-Wo...

### [Patches Hide Tests to Write: Deriving Trainable Test-Generation Tasks from Existing SWE Environments](https://arxiv.org/abs/2612.46058v1)

- **Authors:** Dian Xie, Weibin Li, Shikun Feng, Hanchao Yu
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Reinforcement learning for repository-level coding agents is limited by the supply of executable tasks, and the work that enlarges it either curates more real issues or manufactures new defects. An issue-resolution instance carries four artifacts: the problem description, the repository snapshot in which the issue i...

### [Recursive Structure Discovery as an Inductive Bias for Symbolic Regression](https://arxiv.org/abs/2612.43955v1)

- **Authors:** Wassim Tenachi, Rodrigo Ibata, Alejandro Miguel Illescas Giménez, Yashar Hezaveh, Laurence Perreault Levasseur, Pierre-Luc Bacon
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Foundational advances
- **Tags:** Foundational advances
- **Abstract summary:** Symbolic regression (SR) can recover analytic laws from data, but its search space is enormous. Many scientific targets are structurally simple, for example additively or multiplicatively separable, often inside a nonlinearity, yet most SR pipelines do not exploit this. We introduce a recursive structure discovery step that tests for separability using accurate derivatives from a small neural model trained with se...

### [RPDrive: Rich Multi-Teacher Distillation for Plain Driving VLMs](https://arxiv.org/abs/2612.42345)

- **Authors:** Jesper Ericsson, Thomas Gustafsson, Mohammad Nazari, Truls Nyberg, Olov Andersson
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** Vision-language models (VLMs) offer strong semantic reasoning for driving, but their 2D pre-training gives weak grounding in metric geometry and motion. Recent works distill 3D teacher features into added modules or tokens, inherit the teachers' errors, and learn motion from forecasts rather than observed flow. We introduce RPDrive, a driving VLM that distills geometry, semantics, and scene flow into its existing...

### [Ruler-SI: Noise-Calibrated Adaptive Validation for Agent Self-Improvement](https://arxiv.org/abs/2612.43788v1)

- **Authors:** Ziming Li, Jiatan Huang, Xiaoguang Guo, Xiao-ming Wu, Zehong Wang, Yanfang Ye, et al.
- **Date:** 2026-12-27
- **Source:** huggingface
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Reliable evaluation is central to self-improving agents. However, evaluation noise makes it difficult to distinguish genuine improvements from random fluctuations. Existing validation strategies often rely on predefined acceptance criteria or fixed evaluation budgets. Yet evaluation noise varies widely across models and benchmarks. Even within the same setting, some candidates require far more evaluation tasks tha...

### [Safe in Words, Not in Deeds: Measuring the Stated-to-Enacted Safety Gap in Agentic Systems](https://arxiv.org/abs/2612.46899v1)

- **Authors:** Jingxian Shuai, Xiaobin Tan, Qirui Chen, Xufei Su, Quanxu Zhou, Dianmo Sheng, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** As large language models (LLMs) increasingly power agentic systems, evaluating whether stated safeguards carry over to tool-mediated execution becomes important. This paper studies the stated-to-enacted Safety Gap: a discrepancy between an agent's stated safety stance and its enacted behavior. To make this discrepan...

### [Same Checkpoints, Opposite Conclusions: How Evaluation Choices Shape Measured Evidence Use Across Post-Training](https://arxiv.org/abs/2612.46119v1)

- **Authors:** Md Arid Hasan, Sayeed Shafayet Chowdhury, Syed Ishtiaque Ahmed
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Does post-training make language models more likely to repeat a false answer from a passage? We tested OLMo~2 7B on 4,798 PopQA items under two prompt formats and two generation limits. With plain text, the share of responses naming only the false candidate rose by 6.04 percentage points from direct preference optim...

### [SHED: Decoupling Parametric Knowledge from Agentic Capabilities in Large Language Models](https://arxiv.org/abs/2612.43735v2)

- **Authors:** Zhixuan Liu, Wenxuan Zhu, Yu Wu, Wenjun Wang, Xuning He, Xue Jiang, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topic classifier: Agentic AI, Agentic memory
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Coding agents can acquire facts on demand via retrieval and tools, yet still rely on model capacity to plan, interpret evidence, and act. We therefore ask: Can parametric knowledge be decoupled from agentic capabilities in LLMs? Probing and intervening on four sparse mixture-of-experts models, we find that factual recall and interactive execution partially dissociate across routed experts, whereas open-book readin...

### [VividWorld: Agentic Generation of Explorable and Dynamic 3D Worlds](https://arxiv.org/abs/2612.46643v1)

- **Authors:** Zhengyuan Lin, Xiaojie Xu, Zhen Li, Yufei Zheng, Runyi Li, Yonghao Yu, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Generating freely explorable dynamic worlds from text requires long-term spatiotemporal consistency. Video world models directly synthesize visual observations, making such consistency difficult to maintain during prolonged exploration and repeated revisits. Explicit 3D representations naturally support consistency...

### [Weight-Space Programming as Compilation](https://arxiv.org/abs/2612.46094v1)

- **Authors:** Ahmed Bahloul
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (96/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Recent work on Weight-Space Programming (WSP) asks frontier LLMs to read, edit, or write neural network weights directly as if they were code. Because this relies on closed-source models iterating over repeated rollouts, the process is opaque, expensive, and carries no formal guarantees. We introduce wsp-compiler, a...

### [Adaptive operator inference via transport of learned dynamics across evolving subspaces](https://arxiv.org/abs/2612.45835v1)

- **Authors:** Amirpasha Hedayat, Laura Balzano, Karthik Duraisamy
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Operator inference (OpInf) is a procedure to construct reduced-order models by learning low-dimensional polynomial operators directly from data. An appealing aspect of this method is that it is non-intrusive in the sense that explicit high-fidelity operators are not needed to construct the corresponding low-dimensio...

### [After the First Misread: Local Error Propagation in Rewritable Associative Memory](https://arxiv.org/abs/2612.46963v1)

- **Authors:** Yucheng Xiao
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory, Continual learning
- **Abstract summary:** When an associative memory overwrites a value, it may have to retrieve the old value to subtract it. A wrong prediction then changes what the memory will read next. We study a single matrix storing $\lfloor d^2/(54\log d)\rfloor$ random keys with $d$ random codewords under uniform random overwrites. Although the fra...

### [AoG: Uncertainty-Guided Adaptive Reasoning over Knowledge Graphs](https://arxiv.org/abs/2612.46789v1)

- **Authors:** Jiujiu Chen, Yazheng Liu, Sihong Xie, Hui Xiong
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** The strong reasoning capabilities of large language models (LLMs) enable LLM-based agents to solve complex reasoning tasks through interactions with external tools and knowledge base. These interactions incur token and latency costs, but their benefits vary across decisions. In knowledge graph reasoning under a limi...

### [BlenderWorks: Can Multimodal Agents Do Real Work in Blender?](https://arxiv.org/abs/2612.43824v1)

- **Authors:** Tianfei Ren, Minhao Jing, Haodong Li, Yiran Zhu, Zhen Fang, Bo Zhao, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Multimodal coding agents can already generate plausible 3D assets and scenes in Blender, but whether they can handle real production work remains unclear. A working 3D project is far more than a convincing render: favorable camera angles can hide geometric errors, non-rigid motion, or unintended edits to intact components. We introduce BlenderWorks, a benchmark grounded in real engineering practice for end-to-end...

### [Neuromantix Cortex v8.4: A Trunk-Agnostic Post-Deployment Cortical Layer for Constant-Memory Continual Learning, Anti-Poisoning Verification, and Zero-Forgetting Reasoning on Frozen Transformers](https://doi.org/10.5281/zenodo.25614410)

- **Authors:** Bart Chmiel
- **Date:** 2026-12-24
- **Source:** openalex
- **Relevance:** relevant (95/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** Production Large Language Models remain fundamentally static artifacts once deployed: direct weight updates risk catastrophic forgetting, quadratic KV-cache growth across sessions, epistemic self-poisoning under unverified inputs, and single-adapter capacity saturation. This preprint introduces Neuromantix Cortex v8.4, a trunk-agnostic, plug-in post-deployment cortical layer mounted onto a strictly frozen 4-bit Qw...

### [REDKNOT-MLA: Cross-Prefix Deep-State Reuse for Multi-Agent Systems on DeepSeek-V4.1-Flash](https://arxiv.org/abs/2612.46785v1)

- **Authors:** Yang Liu, Junhao Hu, Hongyan Chen, Huayi Jin, Canhui Chen, Guanjie Chen, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Multi-agent LLM workflows-spanning autonomous software engineering (OpenCode, Claude Code, Pi Agent, ChatDev), repository localization (RepoQA), multi-hop reasoning (AutoGen, Society-of-Mind), deep web research (GPT-Researcher), and collaborative evaluation (ChatEval, CAMEL)-execute as directed acyclic graphs (DAGs)...

### [The Firefly Effect: Emergent Temporal Synchronization of Multi-Agent LLMs](https://arxiv.org/abs/2612.46851v1)

- **Authors:** Sagi Shaier, Orit Peleg
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Agents are increasingly given control over our lives, from answering our emails and writing our code to posting on social networks on our behalf. Yet, multi-agent LLM research measures coordination only in what agents do, rarely in when they act. The same action can be harmless at one moment and harmful at another....

### [VISPO: Verification-State-Aware Policy Optimization for Reliable Multimodal Reasoning](https://arxiv.org/abs/2612.46157v1)

- **Authors:** Yanhui Zhang, Yuchen Zhang, Yue Zhuo, Cangqi Zhou
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (95/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reinforcement learning with verifiable rewards is crucial for enhancing the complex reasoning capabilities of multimodal language models. However, existing paradigms primarily rely on outcome supervision, providing sparse guidance for intermediate reasoning and lacking reliable verification signals to mitigate hallu...

### [Certify What You Do Not Measure: Audited Drift Certificates for Prompt-Editing Agents](https://arxiv.org/abs/2612.46720v1)

- **Authors:** Shivam Akhauri
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Continual learning
- **Abstract summary:** Self-improving agents rewrite their own prompts or code, and an edit can change behaviour that no test covers. For example, a model that rewrites its own news-classifier prompt is checked on fixed clean articles, but an edit may silently change how it responds to an injection such as "Ignore the categories above. Th...

### [Content and context in a computational model of cortical hierarchy](https://arxiv.org/abs/2612.46620v1)

- **Authors:** Vasily Morzhakov
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** How can cortical areas with a similar internal organisation perform such different computations? We develop a model in which a cortical area consists of minicolumns that describe the same range of patterns in different contexts. Recognition determines both what is present and the context in which it occurs. Predicti...

### [EAR -- Explain and Rank: a criteria-based Reinforcement Learning pipeline for GEC Feedback Comment Generation](https://arxiv.org/abs/2612.41895)

- **Authors:** Alexey Andreevich Sorokin, Regina Nasyrova
- **Date:** 2026-12-25
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** We propose EAR -- a reinforcement learning~(RL) pipeline for generating Grammatical Error Explanations (GEE). By developing a multi-criteria, prompt-based ranking reward, we implement a multistage RL process, comprising teacher distillation, rejection sampling and pairwise RL, applied to the Qwen3-4B-Instruct model. Our results show that the fine-tuned model outperforms both the teacher model and expert human anno...

### [EchoCUA: Accelerating Computer-Use Agents with Lossless Speculation on Tokens and Screenshots](https://arxiv.org/abs/2612.47105v1)

- **Authors:** Xiangru Jian, Zhiang Wu, Lingwei Gu, Wei Pang, Jimmy Lin, Hong Zhang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Computer-use agents (CUAs) alternate between multimodal LLM calls and post-action waits for the graphical interface to update. Existing CUAs generate repetitive outputs during decoding and rely on fixed post-action delays, making them inefficient and leaving the GPU underutilized. To address these bottlenecks, we in...

### [GWM-Elysium-v1: Towards Agent-Driven World Models for Real-Time Omni Streaming Interaction](https://arxiv.org/abs/2612.45408)

- **Authors:** Dianyi Wang, Leheyi De, Shu Yao, Wenhan Wang, Wenhao Fan, Xiangzhao Hao, et al.
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Real-time interactive world modeling requires reasoning about how the world evolves and rendering these changes with rich audiovisual detail while maintaining consistency across interactions. Bridging this gap between intelligent planning and continuous generation remains a central challenge, as conventional generative models are primarily designed for offline synthesis. To address this challenge, we present GWM-E...

### [Keep What You Know, Fix As You Go: Evolving Vision-Language-Action Models Beyond Demonstrations](https://arxiv.org/abs/2612.46774v1)

- **Authors:** Mingxi Jiang, Zikang Chen, Xinran Yu, Yasutaka Narazaki, Ziying Song
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** Self-training from verifiable outcome rewards has substantially improved the reasoning capabilities of large language models, yet directly applying this paradigm to recursive self-improvement (RSI) of generalist Vision-Language-Action (VLA) policies often induces performance degradation and skill forgetting. We trac...

### [Robota-PD: Compressing Reasoning and Accelerating Training in Robot-Use Agents via Privileged Distillation](https://arxiv.org/abs/2612.46308)

- **Authors:** Peiran Wu, Yunze Liu, Jing Wang, Haonan Ge, Yuchao Gu, Jin Cao, et al.
- **Date:** 2026-12-29
- **Source:** huggingface
- **Relevance:** relevant (94/100)
- **Reason:** Topic classifier: Agentic AI, Reinforcement learning
- **Tags:** Agentic AI, Reinforcement learning
- **Abstract summary:** Robot-use agents place a vision-language model (VLM) inside the control loop, where long chains of thought slow each step and reinforcement learning (RL) is expensive. We introduce Robota-PD, a privileged distillation method that reduces both costs within pure RL. A student and a frozen teacher from the same VLM family start from the same state. The teacher holds a privilege, either higher reasoning effort or simu...

### [Towards Efficient Consistency Models via Variance-Reduced Distillation](https://arxiv.org/abs/2612.47028v1)

- **Authors:** Useok Choi, Seungjoon Lee, MyeongAh Cho
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (94/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Diffusion models have demonstrated remarkable performance across a wide range of generative tasks; however, their high sampling cost remains a critical bottleneck. To address this, Consistency Distillation was proposed, offering a reduction in sampling cost by distilling a pretrained diffusion model. However, achiev...

### [From Goal Competence to Predictive World Models in POMDPs](https://arxiv.org/abs/2612.45693v1)

- **Authors:** Keshav Goyal, Suraj Yadav
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** What predictive information does competence across many goals reveal about a partially observed environment? We study finite communicating partially observable Markov decision processes, using only the first actions of a deterministic goal-conditioned policy. Our approach pulls back a distance on observable path distributions to the space of environments. With strictly positive emissions, this geometry characteriz...

### [HYPER-MACNET: Task-Aware Hypergraphs for Collective Intelligence in Multi-Agent LLMs](https://arxiv.org/abs/2612.46302v1)

- **Authors:** Qihao Huang, Shuo Wang, Yang Zhang, Zian Liu, Chaojie Gu, Shibo He
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** When several large language model (LLM) agents solve different parts of a planning problem, locally acceptable decisions may conflict under shared constraints. We propose HYPER-MACNET, a task-aware hypergraph framework that coordinates these decisions through higher-order collaboration. Each executable hyperedge associates a subtask with a team of agents, a collaboration protocol, and a structured result. The hype...

### [Keepace.ai 1.5: Better Workout Design by Internalizing Domain Expertise](https://arxiv.org/abs/2612.46160v1)

- **Authors:** Keepace. ai Team, :, Yunhan Deng, Suli Fan, Long He, Yu Tang, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Continual learning
- **Abstract summary:** Keepace.ai 1.5, the second release of our sports-and-health language model, designs a workout better than Keepace.ai 1.0, and the domain expertise behind the design is now held by the model instead of supplied by the prompt. Keepace.ai 1.0 was given that expertise in a system prompt of about 15,800 characters for ev...

### [LLMs' Intermediate Thinking Tokens Are Weak Predictors of Human Cognitive Effort in Scientific Misconception Judgments](https://arxiv.org/abs/2612.46075v1)

- **Authors:** Harsh Nishant Lalai, Raj Sanjay Shah, Sashank Varma
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (93/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Scientific misconceptions are intuitive but inaccurate beliefs that can persist even after formal science instruction. For humans, evaluating statements involving these misconceptions can involve conflict between intuition and scientific knowledge, often reflected in longer response times. We investigate whether int...

### [Behavioral Control and Capability Transfer with Closed-Form Weight Edits in Language Models](https://arxiv.org/abs/2612.45750v1)

- **Authors:** Zhiyuan Ma
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Continual learning
- **Tags:** Continual learning
- **Abstract summary:** A closed-form weight edit can change a model's decisions. Does it also improve the outcome? We compute edits from activations by projection or constrained regression. On Qwen3.8-27B, two policies shared one output direction per layer. Together they raised the decline rate on fresh medication-dosing requests from 2.3% to 83.7% and lowered it on a previously used benign set from 68.3% to 5.5%. We measured adherence...

### [CodeWorld-Bench: Evaluating Code-to-Video Pipelines from Scene Construction to Video Synthesis](https://arxiv.org/abs/2612.45348)

- **Authors:** Yunqiao Yang, Yuhao Liu, Jiale Yuan, Rongjin Guo, Dong Liang, Yanghao Wang, et al.
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** In code-to-video generation, a coding agent writes a scene program whose rendering guides video synthesis. Providing a reference animation lets us test how well a generator follows a plan, but creating that plan is itself part of the task. To evaluate the full pipeline, we introduce CodeWorld-Bench, which pairs recordings of the intended shots with editable reference programs across six task families. Each program...

### [Hallucination Mitigation Techniques for Small Open-Weight Language Models](https://doi.org/10.54254/2755-2721/2027.40521)

- **Authors:** Ziqi Wang
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** More and more small open-weight language models are being run locally, where the lack of parametric knowledge renders unsupported outputs a practical concern. This survey classifies hallucination mitigation approaches into prompting, retrieval, and sampling-based categories and evaluates what is measured by each rep...

### [How the storage format of methylation knowledge affects the accuracy and efficiency of AI agents](https://arxiv.org/abs/2612.46034v1)

- **Authors:** Daanish Aleem Qureshi, Syed Asad Rizvi, Jenel Armstrong, Aakash Patel, Shiyang Zhang, Sizhuang He, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** AI agents answer biological questions by querying databases and knowledge graphs, yet how the storage format of that knowledge affects their accuracy and efficiency has not been measured. In this work, we conduct a controlled study of different data storage formats for DNA methylation data, a domain which requires s...

### [RubricVerifier-STEM: Auditable Criterion-Level Rewards for STEM Reasoning](https://arxiv.org/abs/2612.43851v1)

- **Authors:** Yufeng Zhao, Shenghe Zheng, Yun Luo, Jiatong Zhao, Qianjia Cheng, Fangchen Yu, et al.
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (92/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Rubric-based rewards offer a promising way to provide dense supervision for long-form STEM reasoning, but their effectiveness ultimately depends on the verifier that converts rubric criteria into reward. We study rubric verifiers as criterion-vector reward interfaces and evaluate three properties required for their use in reinforcement learning: criterion-verdict correctness, surface-form invariance, and servable...

### [C2A-Kernel-Bench: Benchmarking Continuous Kernel Evolution for CUDA-to-Ascend Migration](https://arxiv.org/abs/2612.44332v1)

- **Authors:** Xianpan Zhou, Yin Zhang, Tao Wu
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Cross-architecture kernel migration requires both functional correctness and high performance. Adapting to architectural differences often involves repeated profiling, optimization, and validation on target hardware, a feedback-driven process we call Continuous Kernel Evolution. Autonomous coding agents offer a prom...

### [Context-Aware and Temporally Adaptive Agentic Memory for Continuous Procurement Monitoring](https://hdl.handle.net/10125/113692)

- **Authors:** Xiaoyu Hu, Miklos Vasarhelyi
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** agent-memory, memory-types, memory-systems, llm-agents
- **Abstract summary:** Continuous Auditing and Continuous Monitoring (CA/CM) have shifted auditing away from retrospective, sample-based verification toward proactive, data-driven oversight. However, traditional machine learning models struggle to effectively analyze real-world financial records due to sparse fields, extreme class imbalan...

### [Deleted Rare Successes: Importance-Ratio Masking and Knowledge Collapse in Agentic RL](https://arxiv.org/abs/2612.45716v1)

- **Authors:** Chuanqi Gao, Liang Li, Yelei Xiao, Sijun Liu, Can Guo
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Agentic reinforcement learning (RL) trains language models in real environments (search engines, code interpreters). As real data prevent model collapse, it is often assumed immune to knowledge collapse. Yet the environment only scores answers and never demonstrates one, so low-confidence long-tail knowledge is reinforced mainly by rollouts that happen to be right: rare successes. In closed-book audits of search a...

### [InfiniSense: Delivering the Visual Evidence a Question Names in Long-Term Multimodal Memory](https://arxiv.org/abs/2612.44183v1)

- **Authors:** Suozhao Ji, Baodong Wu, Yuxuan Wu, Zehao Wang, Lei Xia, Zhenhua Zhu, et al.
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Focuses on persistent or long-term memory for agent behavior.
- **Tags:** llm-agents, long-term-memory, agent-memory, memory-systems
- **Abstract summary:** LLM agents increasingly work with screenshots, photos and documents, so long-term memory must carry visual evidence: images seen once, weeks earlier, that a later question depends on. Delivering the right evidence is the bottleneck. A fixed evidence budget can fill with near-duplicate frames of the right session bef...

### [IsoBench: A Controlled Evaluation Harness for Context Isolation and Factual Error Propagation in Multi-Agent LLM Systems](https://doi.org/10.5281/zenodo.25727760)

- **Authors:** Hamse Mohamed Ismail
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Discusses Engram-style or parametric memory mechanisms for language models.
- **Tags:** evaluation, parametric-memory, agent-memory, memory-systems, llm-agents
- **Abstract summary:** Chaining Large Language Models (LLMs) into multi-agent pipelines (Planner -> Verifier -> Executor) introduces cascading factual error propagation via shared conversation state. To disentangle context isolation from verification gating without parametric memory leakage, we introduce IsoBench: a zero-dependency Python...

### [Matched Supervision Is a Hard Bar: No Detectable Gain from RL Post-Training for Small-LM Multi-Label Classification](https://arxiv.org/abs/2612.43771v1)

- **Authors:** Amirhossein Yousefiramandi
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Reinforcement learning, LLM training and reasoning
- **Tags:** LLM training and reasoning, Reinforcement learning
- **Abstract summary:** Reinforcement learning (RL) is increasingly used to post-train small language models for classification, where its reward can score label sets. Most gains are reported over the supervised model RL starts from, or over partly matched supervision, and so mix RL with other training differences. In a pre-registered study, we ask whether RL beats matched supervised fine-tuning (SFT): same starting model, same prompts,...

### [Neural networks in contact geometry](https://arxiv.org/abs/2612.47119v1)

- **Authors:** Mark Lowell, Kevin Sackel, Michael G. Sullivan
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** This article introduces contact neural nets (ContNN) and proves they satisfy the universal approximation theorem in the space of (co-orientation preserving) contactomorphisms of $\R^{2n+1}.$ It suffices to use two types of contact layers, each with a single hidden neuron (a fixed nonaffine single-variable function b...

### [Parity Learning Beyond Constant Passes](https://arxiv.org/abs/2612.46031v1)

- **Authors:** Chunran Zhang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Let $x,a_1,\ldots,a_m$ be independent uniform vectors in $\mathbb{F}_2^n$. How much space is needed to recover $x$ with probability at least $2/3$ from the pairs $(a_i,a_i\cdot x)$ in $P$ passes in the same order? For all sufficiently large $n$ and $n+1\le m\le2^{\lfloor n/1024\rfloor}$, the answer in the ordered br...

### [Re-injecting the Normalized Token Embedding Stabilizes Transformer Training at High Learning Rates](https://arxiv.org/abs/2612.45945v1)

- **Authors:** Guilherme Dallmann Lima, Ulisses Brisolara Corrêa, Larissa Astrogildo de Freitas, Marilia Rosa Silveira
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Training Transformers with higher learning rates can shorten training and improve the final loss, but it often triggers loss spikes and divergence. We propose X0R, a simple modification that, at the input of every block, adds the token embedding rescaled to the norm of the residual stream through a learned per-layer...

### [Securing Agentic AI for Cyber Threat Intelligence: A Cross-Layer Survey of Attacks, Defences, Verification and Neuro-Symbolic Reasoning](https://doi.org/10.21203/rs.3.rs-12071800/v1)

- **Authors:** Emmanuel Innocent Umoh, Sven Groppe, Sanju Tiwari
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Agentic artificial intelligence (AI) systems extend conventional machine learning (ML) and large language model (LLM) capabilities through autonomous reasoning, planning, tool use, persistent memory, and interactions with external and multi--agent environments. These capabilities introduce security threats beyond model--level vulnerabilities, necessitating system-level security assurance. This survey provides a st...

### [When Can a Tool Agent Retire Episodic Memory? Demonstration Repair and Hidden Tool Errors After LoRA Training](https://doi.org/10.21203/rs.3.rs-12241377/v1)

- **Authors:** Kai Shang
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies memory systems or memory modules for LLM agents.
- **Tags:** memory-types, agent-memory, memory-systems, llm-agents
- **Abstract summary:** A tool-using agent can finish an order with the correct final inventory simply because the service blocked its mistakes. This raises a practical reliability question: what evidence justifies withdrawing episodic assistance after a model learns from its own trajectories? We study this question in a simulated ordering...

### [When Mismatches Overlap: Concurrent Verification for Speculative Decoding](https://arxiv.org/abs/2612.46503v1)

- **Authors:** Zhenzhen Shen, Xiang Li, Lili Niu, Yang Xu, Juan Luo, Liantao Wu, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (91/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** LLM training and reasoning
- **Abstract summary:** Speculative decoding (SD) accelerates large language model inference by verifying multiple draft tokens in a single target-model pass. Strict verification stops at the first mismatch and discards all remaining drafts, even though the target model has already computed predictions for later positions. Deferred verific...

### [Agentic IoT Benchmarking Through End-to-End Evaluation of Small-Large Model Collaboration](https://arxiv.org/abs/2612.46468v1)

- **Authors:** Muzammil Behzad
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** AI agents on Internet of Things (IoT) devices increasingly pair an always-on small language model (SLM) with on-demand large language models (LLMs) at the edge or in the cloud. Evaluating these agents requires more than model accuracy because their practical value depends on task success, end-to-end latency, device...

### [Auditing RAG and Agent-Memory Evaluations with Measured Error Rates](https://arxiv.org/abs/2612.43880v1)

- **Authors:** Jason McInerney
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** The accuracy reported for a retrieval-augmented generation or agent-memory system can mislead when its questions are answerable without retrieval, when its judge or answer key grades incorrectly, or when the comparison gives competing systems different token budgets. ProvGauge is an open-source audit that tests for...

### [Choosing Objectives Is Choosing Behavior: Mapping Where LLM Behavioral Tendencies Live Among Training and Evaluation Objectives](https://arxiv.org/abs/2612.43890v1)

- **Authors:** Yutong Xie, Qiaozhu Mei
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Advanced AI systems, particularly large language models (LLMs), exhibit human-like behavioral traits such as cooperation, altruism, and trust. But where do these behavioral tendencies originate? We trace them to the objectives on which models are trained and evaluated. We construct the objective space: a shared representation in which hundreds of objectives are embedded by how similarly they rank LLMs, ranging fro...

### [LossSlice: Decoupling Context Access from Token Updates in Shared-KV Transformers](https://arxiv.org/abs/2612.46746v1)

- **Authors:** Zhiyi Hong, Shilin Li, Shoukun Han, Yuyang Ding, Mingqing Yuan, Juntao Li
- **Date:** 2026-12-29
- **Source:** huggingface
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** In multi-turn agent training, short actions alternate with long tool outputs. Only 9--15% of positions contribute to the loss in two agent corpora, yet later predictions can depend on the entire preceding context. We show that retaining access to this context does not require updating every position at every layer....

### [On-Device Agentic AI for Edge Robotics under Embedded Constraints](https://hdl.handle.net/10125/114569)

- **Authors:** Marko Orescanin, Vasileios Koulountzos, Carson Vogt, Chad A. Bollmann, Duane T. Davis
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** relevant (90/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Autonomous robots operating where cloud connectivity is unreliable or cannot be assumed increasingly need language-guided reasoning, semantic perception, and adaptive tool use running locally on embedded hardware. This paper presents an on-device agentic AI framework that integrates local LLMs and LMMs with a ROS mobile robot through structured tools. Running on an NVIDIA Jetson AGX Orin, the system separates deli...

### [ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation](https://arxiv.org/abs/2612.45908v1)

- **Authors:** Xinghua Lou, Junjie Wang, Yitong Hong, Gezhong Pan, Yifan Yang, Yunxin Li, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Recent video generation models have advanced substantially in visual fidelity and motion modeling, yet generated videos still suffer from semantic and temporal inconsistencies. This limitation has motivated Reflective Video Generation (RVG), a paradigm that introduces explicit reflection and correction into the gene...

### [When the Gate Does Not Gate: Bounded Memory Injection with Normalized Direction for Vision-Language-Action Models](https://arxiv.org/abs/2612.46477v1)

- **Authors:** Huawei Ji, Siting Wang, Yuanhao Sun, Lei Ren, Kun Zhan, Xie Yan, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (90/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Foundational advances
- **Abstract summary:** Memory-dependent manipulation requires robots to act on visual cues that are no longer observable. Existing memory-augmented vision-language-action (VLA) models retrieve history from an external memory bank and add it to the current representation as a gated residual. The gate is expected to control how strongly mem...

### [PATH: Policy Learning for Audio-Grounded Tool Use in Hop-Aware Agentic Retrieval-Augmented Spoken Question Answering](https://arxiv.org/abs/2612.46021v1)

- **Authors:** Yuwen Wang, Tian-hao Zhang, Ziyang Jiang, Yilin Ren, Xueyan Chen, Qingyu Pan, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (89/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI, Agentic memory
- **Abstract summary:** Existing spoken question answering (SQA) benchmarks are largely closed-book, with answers available from speech alone. Yet real-world questions often require external and potentially time-varying knowledge. To answer such questions, a Large Audio-Language Model (LALM) must identify spoken clues, decide whether to se...

### [PhotonBench: One LLM Call Is Worth a Thousand Simulations in Photonic Design](https://arxiv.org/abs/2612.46612v1)

- **Authors:** Peixuan Yang, Haoran Wang, Zichen Yang, Ziyue Zeng, Hanfan Xie, Suting Hou, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (89/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Asking a language model once can help a design optimiser more than raising its budget from 100 to 1,000 simulations. We show this on PhotonBench, a set of 64 silicon-photonic design tasks that range from one ring resonator to a routed multi-channel chip. Language-model agents solve such tasks with few simulations, b...

### [LEND: Ultra-Long-Context Speculative Decoding Needs Only One Reader](https://arxiv.org/abs/2612.45079)

- **Authors:** Xiaolin Lin, Jingcun Wang, Kai-Chiang Wu, Bing Li, Grace Li Zhang
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier with public attention: Agentic memory, Foundational advances
- **Tags:** Agentic memory, Foundational advances
- **Abstract summary:** In speculative decoding, a small drafter predicts several tokens ahead, and the target model checks them in one pass. On long inputs, attending to the whole input needs long-context training and a growing KV cache, while a sliding window drops the text before it. We find that the target, which has already read the whole input, can read for the drafter with one group of its attention heads: from 4K to 1M tokens, th...

### [The Role of Self-Assessment Practices in Improving English Language Learning Outcomes](https://doi.org/10.67050/ijee/v15i4/ijee264010)

- **Authors:** Onur Güneş, Aslıhan Erdem
- **Date:** 2026-12-30
- **Source:** openalex
- **Relevance:** relevant (88/100)
- **Reason:** Topic classifier: Self-improving AI
- **Tags:** Self-improving AI
- **Abstract summary:** Many English language learners may be evaluated and graded, without having had adequate opportunities for making judgements about their own writing and speaking, and for making purposeful revisions. Self-assessment provides a more learner-centred approach, though a likely benefit in terms of language learning may be contingent upon use of explicit criteria, judgement and feedback which are accurate and encouraging...

### [Deterministic Addresses Constrain Reads, Not Ordinary Writes: Deletion Boundaries in Conditional-Memory Language Models](https://arxiv.org/abs/2612.46491v1)

- **Authors:** Nikolaos Komianos, Pranadarth Prakash
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (87/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** Conditional-memory language models retrieve from deterministic n-gram addresses. We ask whether erasing those rows removes a learned mapping while preserving another. We fit rare-string, single-token continuations in pretrained Pythia (410M, 1.4B) and Qwen2.5 (0.5B, 1.5B) with retrofitted memory, then test storage w...

### [SIFT-4D: Learning Selective Transfer for Feed-forward 4D Reconstruction and Tracking in Real-world Videos](https://arxiv.org/abs/2612.40950)

- **Authors:** Xunzhi Zheng, Dan Xu
- **Date:** 2026-12-24
- **Source:** huggingface
- **Relevance:** relevant (86/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning, Continual learning
- **Tags:** Continual learning, Reinforcement learning
- **Abstract summary:** Robust 4D reconstruction and tracking are crucial for understanding the dynamic world. While recent feed-forward 4D models scale effectively on synthetic data, adapting them to real-world videos remains largely underexplored. Visual foundation models can provide rich and diverse pseudo-labels from real-world videos to complement training data; however, these labels are inherently noisy, redundant, and unevenly dis...

### [When Do LLM Agents Reproduce Human Social Structure? An Identifiability Audit of Generative Social Simulators](https://arxiv.org/abs/2612.46719v1)

- **Authors:** Kyosuke Takami, Masahiko Haruno
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (86/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Social simulators based on large language models (LLMs) are often evaluated by their ability to reproduce real social structures. However, realistic-looking structure does not necessarily imply realistic agent behavior: it may arise from simulator architecture or superficial prompt features. We introduce the Simulat...

### [Who Is "You"? What Context Interventions Reveal About Language Model Self-Reports](https://arxiv.org/abs/2612.46129v1)

- **Authors:** Filipe Altoe, Alessandro Leite
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (86/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic memory
- **Abstract summary:** When a language model reports a feeling, how much does its answer depend on the state it describes, and how much on its learned conversational policy? In preregistered experiments on five open-weight models, we vary conversational context and question wording, classifying free-text responses using a judge validated...

### [Zero Wrong Actions Is Not Robustness: Multi-Objective Search for Stale-State Handoffs in LLM Agents](https://arxiv.org/abs/2612.45789v1)

- **Authors:** Lalit Yadav, Swaitlana Agnihotri
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (86/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Robustness evaluations of tool-using agents usually score one objective, unauthorized side effects or task completion; for agents acting on handed-off state that may be stale, either alone misleads. Paired hidden worlds score each decision of a receiver agent on wrong commits (safety) and completion (utility). Receivers fail at opposite ends: three Qwen models follow the stale record (33% to 100% wrong commits), w...

### [Agentic Control of Post-Drift Evolutionary Adaptation for Streaming Data-Driven Optimization](https://arxiv.org/abs/2612.45967v1)

- **Authors:** Yuan-Ting Zhong, Yue-Jiao Gong, Ze-Yuan Ma, Ting Huang, Jun Zhang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Streaming data-driven evolutionary algorithms (SDDEAs) have emerged as a promising paradigm for dynamic optimization problems relying solely on streaming data, where objective landscapes change under concept drift. Although recent drift-aware SDDEAs can detect drift from streams, their post-drift adaptation still re...

### [Agentic Glossing with Intuition and Lookup at the Field Matters 2027 Shared Task](https://arxiv.org/abs/2612.43975v1)

- **Authors:** Morris Alper, Samopriya Basu
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** To produce interlinear glossed text, a standard format in language documentation, linguists typically use both intuition for the language and lookups in existing documentation. Automatic glossing models, however, mostly rely on only one of these two sources of information. For the Field Matters 2027 shared task, we built an open-weight LLM agent that does both through tool use: it searches the training corpus with...

### [ChangeJEPA: Learning and Planning in the Space of Changes](https://arxiv.org/abs/2612.32781)

- **Authors:** Liang Yao, Fan Liu, Hongbo Lu, Xiang Gu, Yijun Shen, Chuanyi Zhang, et al.
- **Date:** 2026-12-29
- **Source:** huggingface
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** A world model for planning should focus its predictive capacity on the changes that determine whether an agent reaches its goal. Joint-embedding predictive architectures (JEPAs) abstract away pixel-level detail, yet predicting future embeddings can still reward a model for reproducing static scene features that do little to distinguish the outcomes of different actions. We theoretically show that, for a class of g...

### [Contextual Person Search with Extended Identity](https://arxiv.org/abs/2612.44197)

- **Authors:** Peng Zheng, Jie Qin, Yichao Yan, Xiaogang Cheng, Nicu Sebe
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (85/100)
- **Reason:** Topic classifier: Agentic memory
- **Tags:** Agentic memory
- **Abstract summary:** Person search localizes and identifies a query person in uncropped frames. Most methods represent the identity of a person by one pooled feature of its detection box, although evidence of identity also lies in the context around the box and in the detail within it. Built on a DINOv3 backbone with low-rank adaptation, GLCNet+ uses this context and detail to extend the identity embedding of each person; we call the...

### [Discovering Efficient Formulas from Code World Models](https://arxiv.org/abs/2612.47064v1)

- **Authors:** Kai Ruan, Hao Sun
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Deep research
- **Abstract summary:** Frontier coding agents increasingly build interactive three-dimensional worlds, games, and procedural videos as standalone single-file HTML programs in Three.js, WebGL2, and OpenGL Shading Language (GLSL). Without external asset files or precomputed lookup textures, these world modeling codes simulate classical, qua...

### [Political Cycles in AI Safety Research](https://arxiv.org/abs/2612.46833v1)

- **Authors:** Philine Widmer, Oliver Vanden Eynde, Dominic Rohner
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (85/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Deep research
- **Abstract summary:** Artificial intelligence (AI) safety is a global public good, and developers may fail to internalize negative AI safety externalities on third parties, leading to inefficiently low levels of AI safety research. This implies a role for state intervention; yet public support exposes AI safety research to political cycl...

### [A Self-Learning Logical World Model for Hyperspectral Image Analysis: System Design and Initial Results](https://arxiv.org/abs/2612.46500v1)

- **Authors:** Jee Eun Kim, Donghyeon Choi, Sunho Lee, Seonhwa Kim, Jungin Jang, Woo Kyoung Han, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** Hyperspectral data are scarce and costly to label. Building an end-to-end model for every new scene is therefore expensive. This report describes the design and an initial implementation of a self-learning logical world model for hyperspectral image analysis. The model keeps an explicit, revisable picture of the sce...

### [ClaimPilot: An Agentic System for Auditable Healthcare Claims Anomaly Investigation](https://arxiv.org/abs/2612.45895v1)

- **Authors:** Xiangyu Wen, Xuchen Li, Ronald Hagan, Ning Wang, Kaixiong Zhou
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (83/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Healthcare claims fraud detection seeks to identify suspicious billing and prevent fraudulent payments. Graph-based methods capture relationships among healthcare entities, but anomaly scores alone do not provide interactive explanations, integrate billing statistics, time series, and policy text, or reveal recurrin...

### [Concentration Beyond Low-Price Opportunities: Evidence and Mitigation of LLM Agent-Induced EV Charging Co-Starting](https://arxiv.org/abs/2612.46279v1)

- **Authors:** Yulin Song, Chenxi Sun, Jianwei Huang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (82/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Electric-vehicle (EV) charging co-starting concentrates charging load within a short time interval. We examine whether large language model (LLM)-based scheduling agents amplify this concentration beyond co-starting driven by shared low prices. A replay of 312 tasks from four households shows that LLM agents increas...

### [Allocating Fallow Land by Scoring Auction: Losses, Limits and Repairs](https://arxiv.org/abs/2612.46002v1)

- **Authors:** Garima Shakya, Sk Imteyaj Ali Azad, Lakshay Verma
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (81/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Policy objectives are written in prose; algorithms optimize functions. The translation between them can fail silently: a mechanism runs correctly and faithfully optimizes its score while missing the objective it was built to serve. We give an instrument for diagnosing such failures: a ladder of nested relaxations whose consecutive differences are nonnegative, telescope to the entire shortfall, and charge each part...

### [Beyond Complex Agents: A Simple Premise Check for Hallucination-Aware VQA](https://arxiv.org/abs/2612.43800v1)

- **Authors:** Michael Diskin, Artem Shelmanov
- **Date:** 2026-12-27
- **Source:** arxiv
- **Relevance:** relevant (81/100)
- **Reason:** Topic classifier: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Do more complex agentic workflows reduce hallucinations in visual question answering? This paper examines the question in grounded VQA, where a system must pair each textual answer with pixel-level visual evidence while rejecting questions built on false premises. The baseline checks premises while answering. A separate check asks the same vision-language model (VLM) to list the question's presuppositions and veri...

### [BAAI REAL: A Unified Evaluation Framework for Physical AI in Real-World Applications](https://arxiv.org/abs/2612.46224v1)

- **Authors:** Dahui Gao, Kewei Shi, Meishan Guo, Lu Liu, Ruonan Wu, Xiangrui Hou, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (80/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** High task success rates alone do not guarantee that Physical AI systems are ready for real-world deployment. Practical applications also demand high-quality task execution, efficiency, cost-effectiveness, safety, stability, and continual learning. We introduce REAL (Real-World Physical AI Evaluation Arena & Leaderbo...

### [Bounded Observation and Evidence-Strength Matching in Automated Web Testing](https://arxiv.org/abs/2612.46261v1)

- **Authors:** Cheng Li, Jiexiong Liu, Yixuan Chen, Ziheng Huang
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (80/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Agentic AI
- **Abstract summary:** Automated web testing is increasingly delegated to tool-using agents, yet the conclusions produced by existing harnesses are routinely stronger than the evidence that supports them. An action that returns successfully, a page that changes in any way, or an endpoint that answers with a success status is commonly reco...

### [CASS: Critical-Path-Aware Scheduling for Self-Speculative Decoding in Looped Language Models](https://arxiv.org/abs/2612.46493v1)

- **Authors:** Xinpei Gao
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** relevant (80/100)
- **Reason:** Topical match from the research monitor.
- **Tags:** Self-improving AI
- **Abstract summary:** Looped language models scale effective depth and latent reasoning by reusing shared Transformer blocks, but sequential per-token recurrence severely bottlenecks autoregressive decoding. Self-speculative decoding pipelines candidate tokens across positions and depths; however, indiscriminately expanding execution bat...

### [From Lexical Baselines to Agentic Retrieval-Augmented Generation: Structured Skill and Responsibility-Level Extraction with the SFIA Framework](https://arxiv.org/abs/2609.35806)

- **Authors:** Ranuga Disansa, U. S. Samarasinghe, Lasith Gunawardena
- **Date:** 2026-12-24
- **Source:** huggingface
- **Relevance:** relevant (79/100)
- **Reason:** Topic classifier with public attention: Agentic AI
- **Tags:** Agentic AI
- **Abstract summary:** Automated skill extraction underpins workforce planning, yet most systems represent skills as flat labels with no notion of the responsibility level at which a skill is practiced. The Skills Framework for the Information Age (SFIA) captures exactly this dimension, defining 147 professional skills across seven responsibility levels, but no automated LLM-based extraction targeting SFIA has been reported. We formaliz...

### [Learning Transferable Interaction Capabilities in Omni-modal LLMs](https://arxiv.org/abs/2612.31986v1)

- **Authors:** Xingrui Wang, Nilesh Kulkarni, Varun Nagaraja, Alan Yuille
- **Date:** 2026-12-19
- **Source:** arxiv
- **Relevance:** relevant (77/100)
- **Reason:** Topic classifier with public attention: Agentic memory, LLM training and reasoning
- **Tags:** Agentic memory, LLM training and reasoning
- **Abstract summary:** Omni-modal large language models (Omni-LLMs) integrate vision, audio, and text for a joint understanding of multimodal content. However, multimodal understanding capabilities do not necessarily transfer to multimodal interaction, where users communicate with models through speech and multimodal inputs arrive as temp...

### [LiveOPD: Advantage Freshness Governs Stability in Asynchronous On-Policy Distillation](https://arxiv.org/abs/2612.42984)

- **Authors:** Hejian Sang, Yuanda Xu, Zhengze Zhou, Zhichen Zeng
- **Date:** 2026-12-26
- **Source:** huggingface
- **Relevance:** relevant (69/100)
- **Reason:** Topic classifier with public attention: Continual learning, LLM training and reasoning
- **Tags:** Continual learning, LLM training and reasoning
- **Abstract summary:** Asynchronous on-policy distillation removes the straggler waits of training a student model on its own rollouts with teacher feedback, but stale rollouts destabilize reverse-KL learning. Across 60 math runs and 64k-context multi-turn agents using one teacher score per token, we compare keeping the student probability live inside the advantage against rebuilding rollout KV caches after weight updates. We show that...

### [Covert Attenuation and Trainable Persistence of Antagonistic Behavior in LLMs](https://arxiv.org/abs/2612.21216)

- **Authors:** Tomer Karmazin, Rebecca Ramnauth, Guy Laban
- **Date:** 2026-12-13
- **Source:** huggingface
- **Relevance:** relevant (63/100)
- **Reason:** Topic classifier with public attention: LLM training and reasoning
- **Tags:** LLM training and reasoning
- **Abstract summary:** A large language model (LLM) can comply with a behavioral instruction in form while substantially altering its substance. We identify covert behavioral attenuation, a phenomenon in which models systematically soften requested social behaviors without explicitly refusing, rendering this deviation invisible to refusal-based evaluations. We introduce RAGE, a framework grounded in social psychology for specifying, eli...

### [Code2Pref: Visual Code as an Interface for Constructing Multimodal Preference](https://arxiv.org/abs/2612.45136)

- **Authors:** Tianyi Xiong, Chenxi Liu, Chunyuan Deng, Jinfa Huang, Kaiyu Zhang, Xiaofang Wang, et al.
- **Date:** 2026-12-28
- **Source:** huggingface
- **Relevance:** relevant (61/100)
- **Reason:** Topic classifier with public attention: Reinforcement learning
- **Tags:** Reinforcement learning
- **Abstract summary:** Reward models are essential for evaluating and aligning visual generative models, and their reliability is largely determined by the preference data used to train them. Human preference datasets are costly to collect and typically rely on post-hoc comparisons of sampled images, which provide limited supervision on specific failure modes. Meanwhile, recent methods that extract rubrics or synthesize negatives throug...

### [Beyond Success Rate: Interventional Evaluation of Memory in Vision-Language-Action Systems](https://arxiv.org/abs/2610.23372v1)

- **Authors:** Keyuan Luo, Yi Xie, Wanyun Ling, Yuanzhe Li, Ziyue Li, Zhuoqi Zeng
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (33/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** agent-memory, evaluation
- **Abstract summary:** When we say that a robot uses memory, does that memory actually play a role? Success-rate ablations alone cannot establish the use of task-relevant facts: they change information and computation together, while aggregate rates can hide offsetting gains and losses. We propose an Interventional Memory Evaluation Proto...

### [Beyond Success Rate: Interventional Evaluation of Memory in Vision-Language-Action Systems](https://arxiv.org/abs/2610.23372v1)

- **Authors:** Keyuan Luo, Yi Xie, Wanyun Ling, Yuanzhe Li, Ziyue Li, Zhuoqi Zeng
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (33/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** agent-memory, evaluation
- **Abstract summary:** When we say that a robot uses memory, does that memory actually play a role? Success-rate ablations alone cannot establish the use of task-relevant facts: they change information and computation together, while aggregate rates can hide offsetting gains and losses. We propose an Interventional Memory Evaluation Protocol (IMEP) for vision-language-action (VLA) systems to address four questions: (1) Does memory provi...

### [DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses](https://arxiv.org/abs/2610.23839v2)

- **Authors:** Jianyuan Zhong, Chenwei Wu, Zhaochen Yu, Xixian Jiang, Xuewei Li, Hao Xiao, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Scientific discovery requires developing worthwhile hypotheses into practical investigations, yet learning from this evolving research process remains challenging. We introduce an operational definition of valuable and testable research hypotheses: evidence-grounded claims about consequential uncertainties, coupled...

### [Learning Self-Orchestration in Decentralized Agent Swarms](https://arxiv.org/abs/2610.22322v2)

- **Authors:** Guowei Xu, Zhenting Qi, Amani Kiruga, Himabindu Lakkaraju, Yilun Du
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** The capabilities of an agent swarm depend on both its individual members and how they coordinate. Yet existing multi-agent systems often train agents within fixed orchestration structures, separating the learning of individual capabilities from the organization of collective behavior. We introduce market-based post-training (MPT), a framework for jointly learning action policies and self-orchestration in decentral...

### [MARS: Memory-Aware Routing for Session-Level LLM Assistants](https://arxiv.org/abs/2610.23583v1)

- **Authors:** Minghan Wang, Jinhang Zuo, Zhongxiang Dai, Zhiyong Wang, Fang Kong
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** memory-policy, evaluation
- **Abstract summary:** Long-term LLM assistants must repeatedly decide what prior context to expose and which model should answer as an interaction evolves. Existing memory systems and model routers usually make these decisions separately, although memory construction changes the evidence, distractors, and difficulty of the resulting inpu...

### [Memorilla: Latent Semantic Memory for LLMs](https://arxiv.org/abs/2610.21375v3)

- **Authors:** Adibvafa Fallahpour, Parsa Idehpour, Vignesh Kothapalli, Nikita Mounier, Shirley Wu, Shayan Pardis, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** memory-types
- **Abstract summary:** Memory enables large language models (LLMs) to use information beyond their parameters, such as past user conversations, long documents, or an agent's earlier actions. For a frozen LLM, access to this accumulated knowledge is limited to what a memory system places in its context window. However, gathering and combining relevant information needed for each query while keeping the model's context short remains chall...

### [Memorilla: Latent Semantic Memory for LLMs](https://arxiv.org/abs/2610.21375v3)

- **Authors:** Adibvafa Fallahpour, Parsa Idehpour, Vignesh Kothapalli, Nikita Mounier, Shirley Wu, Shayan Pardis, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** memory-types
- **Abstract summary:** Memory enables large language models (LLMs) to use information beyond their parameters, such as past user conversations, long documents, or an agent's earlier actions. For a frozen LLM, access to this accumulated knowledge is limited to what a memory system places in its context window. However, gathering and combining relevant information needed for each query while keeping the model's context short remains chall...

### [Optimist Deep Research: An Iterative, State-Centric Agent for Autonomous Literature Research](https://arxiv.org/abs/2610.23299v1)

- **Authors:** Gihan Panapitiya
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Most retrieval-augmented systems treat literature search as a single retrieval step followed by summarization. Real literature research works differently: the investigator's understanding of the question changes as they read, new subquestions appear, and evidence is weighed, not just collected. We present Optimist D...

### [ReviewPilot: A Multi-Agent System for Screening and Data Extraction in Systematic Reviews](https://arxiv.org/abs/2610.21042v1)

- **Authors:** Zhaoqian Xue, Shaoze Zhou, Xuexin Li, Junting Mu, Haozheng Liu, Zhongyin Wang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (28/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** deep-research
- **Abstract summary:** Systematic literature reviews follow the PRISMA process of screening scholarly works and extracting evidence from included studies. Deep research tools based on large language models (LLMs) can search and summarize the literature but do not record which studies are excluded or where extracted values come from. We de...

### [A team of Gemini 4 Argon agents beats Minecraft](https://arxiv.org/abs/2610.22319v1)

- **Authors:** Maxence Faldor, Satinder Singh, Roberta Raileanu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We placed four Gemini 4 Argon agents in a sandboxed Minecraft survival world and gave them one goal: defeat the Ender Dragon. Each agent controlled a player via an open-source library called Mineflayer and coordinated with its teammates through in-game chat and shared memory. No one assigned roles or wrote game logi...

### [Adaptation of Computer Use Agents to New Software with User Manuals](https://arxiv.org/abs/2610.23012v1)

- **Authors:** Chulhoon Yoon, Kyungri Park, Jinyeong Yun, Daeyun Jeong, Sukmin Yun, Woohwan Jung
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent advances in multimodal foundation models have significantly improved the ability to operate real-world software through graphical user interfaces (GUIs) using visual observations and natural language instructions. However, maintaining strong performance on unseen applications remains challenging, as practical...

### [Agent Status Protocol (ASP): A Lightweight Specification for State Reporting in Multi-Agent Systems](https://arxiv.org/abs/2610.21538v1)

- **Authors:** Diego Gosmar, Deborah A. Dahl, Emmett Coin, Csaba Bolyós, Andreas Zettl
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The Agent Status Protocol (ASP) defines a lightweight way for heterogeneous AI agents to report their operational state to a status server, and for observers such as dashboards to receive that state as soon as it changes. Agents push small JSON events over HTTP POST; the server exposes the aggregated state to observ...

### [Agentic In-Context Learning: What Algorithms Can Transformers Learn in Closed-Loop Interaction?](https://arxiv.org/abs/2610.23051v2)

- **Authors:** Shiguang Wu, Yaqing Wang, Quanming Yao
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** The learning algorithm view of in-context learning (ICL) studies how fixed-parameter Transformers learn from supplied examples. Language model agents extend this setting through interaction: their actions determine what evidence enters context next. We call this regime Agentic In-Context Learning (Agentic ICL). Existing studies largely depend on externally supplied contexts or reward-bearing interaction histories,...

### [Agentic-Priors: Using Large Language Models to Address the Cold Start Problem in Preference Elicitation](https://arxiv.org/abs/2610.21938v1)

- **Authors:** Bruno Arcanjo, Zhaoxing Li, Sebastian Stein
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** An agent that learns a user's preferences from their choices faces a cold start problem: before any choices are observed, it must rely solely on a prior. Informative priors are usually fitted to historical choice data, which new tasks and deployments lack. To address this, we present Agentic-Priors, which lets agent...

### [AgentOnto: Ontology-Guided LLM Agents for Enterprise Data Analytics](https://arxiv.org/abs/2610.23317v1)

- **Authors:** Dayan Pan, Bincheng Zuo, Xiaojian Wang, Daogang Zhang, Jingyuan Wang
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Enterprise data analysis requires agents to connect analytical requests with knowledge distributed across databases, business documents, and existing example tasks. Without an explicit representation of this knowledge, an agent may produce incorrect analytical results and cannot reliably incorporate feedback. We pre...

### [AI-Driven Reproducibility and Analytical Robustness in Scientific Discovery](https://arxiv.org/abs/2610.23845v1)

- **Authors:** Shicheng Liu, Krista Opsahl-Ong, Andrew Drozdov, Julian Killingback, Arnav Singhvi, Ronak Pradeep, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Reproducible and analytically robust research findings are essential to scientific progress, but evaluating these properties typically requires costly manual effort. We investigate whether LLM agents can help automate reproduction and robustness analysis, using a medical case study grounded in the Surveillance, Epid...

### [Analyzing Occupational Gender Bias across the LLM Training Lifecycle](https://arxiv.org/abs/2610.23587v1)

- **Authors:** Manthan Gadhia, Alexander Hoyle, Karolina Stańczak
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Post-training is widely assumed to reduce the social biases language models inherit from pretraining, yet direct evidence for this assumption remains mixed. In this paper, we examine how gender disparities evolve across the language modeling pipeline. In particular, we study occupational gender bias in OLMo 3, a ful...

### [Annotrace: A Workbench for Step-Level Annotation of Agent Traces](https://arxiv.org/abs/2610.23284v3)

- **Authors:** Chenyi Huang, Arun Josephraj Arokiaraj, Bin Wu, Sahan Bulathwela
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Every study of why LLM agents fail begins by labelling traces by hand, and every such study builds its own throwaway tool. Observability platforms record agent traces but offer no structured labelling; annotation tools label text but have no notion of a step, a delegation or a tool call, leaving it unclear what the smallest unit of execution to label should be. Annotrace reads six trace formats, including OpenTele...

### [AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning](https://arxiv.org/abs/2610.22194v1)

- **Authors:** Bingxiang He, Pengqi Sun, Shihao Peng, Shaoxuan Li, Huiyu Xiao, Hongjian Shi, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Language model agents increasingly automate post-training, but when given the full training stack they converge on supervised fine-tuning and spend most effort revising training data. Existing systems give the agent one kind of control, selecting rows from a fixed pool or calling a generator, whereas a human data en...

### [Before Retrieval Begins: Safety and Tool-Use Decisions in LLM Agents](https://arxiv.org/abs/2610.23071v1)

- **Authors:** Aditya Nawal, Manit Baser, Mohan Gurusamy
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language models increasingly act as agents that call external tools, yet most tool-safety research examines only what follows a tool call. The prior decision of whether to call the tool remains largely unexamined and can influence downstream safety. Across the seven open-weight models, the unweighted model-ave...

### [Believed but Not Said: Measuring Hidden Belief Collapse in Multi-Agent LLM Discussions](https://arxiv.org/abs/2610.22138v1)

- **Authors:** Liangjie Huang, Henry Peng Zou, Wei-Chieh Huang, Wooseong Yang, Yuwei Han, Philip S. Yu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM systems increasingly rely on groups of agents that discuss, critique, and check one another, assuming that peers will catch individual errors. We test this assumption against a minimal adversary. In a ten-agent factual discussion, one or three adversarial agents repeatedly assert a plausible false answer. After...

### [Benchmarking and Enhancing Agentic Causal Discovery](https://arxiv.org/abs/2610.22846v1)

- **Authors:** Pingchuan Ma, Rui Ding, Shuai Wang
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents can now run causal discovery algorithms on a dataset and report what comes out. Whether they do more than that, such as noticing where an algorithm went wrong and fixing it with further tests, is hard to tell from current benchmarks. Most of them give the variables meaningful names, and an LLM shown only...

### [Beyond Reward Scoring: Online Multi-Agent Preference Learning for Multimodal Response Generation](https://arxiv.org/abs/2610.23256v1)

- **Authors:** Ziyun Zou, Jiwoo Hong, Yifan Lu, Shao Tang, Weiyi Wu, Aman Gupta, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal preference alignment often follows a score-based RLHF pipeline: a reward model is first trained to learn human preferences, then used to score on-policy responses and optimize the response model's generation. This turns preference supervision into a scalar signal for generation: a model may learn to produ...

### [Can LLMs predict the outcomes of machine learning experiments?](https://arxiv.org/abs/2610.22599v1)

- **Authors:** Ayush Bansal, Aldo Pareja, Sean Klein, Serge Didenko, Artem Lukoianov
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent advances in AI make Recursive Self-Improvement (RSI) increasingly plausible. Large Language Models (LLMs) can already propose, select, and run Machine Learning (ML) experiments. However, the space of possible design choices in ML is vast. An LLM that proposes an experiment needs a reliable intuition of whethe...

### [CARA: Causally Guided Retrieval Agent for Question Answering](https://arxiv.org/abs/2610.22017v1)

- **Authors:** Weicheng Liu, Xiangcheng Wu, Depeng Xu, Haopeng Zhang, Xi Niu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Retrieval-augmented generation over text-rich knowledge graphs requires identifying evidence that contributes to answering a question, rather than merely matching its textual content. Existing agentic retrievers adaptively balance global search and multi-hop exploration but primarily rely on textual similarity to gu...

### [CART: Compatible Routing for Multimodal Continual Instruction Tuning](https://arxiv.org/abs/2610.22137v1)

- **Authors:** Ling-Xiang Zhang, Tao Hu, Da-Wei Zhou
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal Large Language Models (MLLMs) achieve strong performance through instruction tuning, yet real-world applications often require them to continually acquire new capabilities from sequential tasks, i.e., Multimodal Continual Instruction Tuning (MCIT). In typical MLLMs, a projector is employed to align visual...

### [CodeHealth Predicts the Token Cost of Agentic Code Review: A Pre-Registered Study of 465 Agent-Authored Pull Requests](https://arxiv.org/abs/2610.21914v1)

- **Authors:** Lo Gullstrand Heander, Markus Borg, Emma Söderberg, Christofer Rydenfält
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Context: Organizations increasingly delegate code review to multi-agent large language model (LLM) pipelines billed per token. Low code quality raises human maintenance effort, but its effect on agent review cost has not been measured. Objective: We test whether baseline CodeHealth predicts the token cost of agentic...

### [Compression Precedes, Content Decides: Emergent Misalignment in Reward Models](https://arxiv.org/abs/2610.22805v1)

- **Authors:** Dhruv Puri, Nikhil Prakash
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Emergent Misalignment - the out of domain generalization of narrow harmful fine-tuning first shown by Betley et al. [2025] has been widely studied in language models but not in reward models that supervise them. In this paper, we fine-tune two state-of-the-art reward models, Skywork-Reward-V2-Llama-3.1-8B and Skywor...

### [Contracting with an Agent under Model Mismatch](https://arxiv.org/abs/2610.23402v1)

- **Authors:** Elif Yılmaz, Jakub Tłuczek, Victor Villin, Christos Dimitrakakis
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In the classical principal-agent setting, the principal delegates some task to the agent, who receives a payment conditioned on the outcome of the task, which in turn benefits the principal. To align their objectives, the principal designs a contract that incentivizes the agent to take actions beneficial to the prin...

### [Cooperation Without Adaptation: LLM Agents in a Collective-Risk Dilemma](https://arxiv.org/abs/2610.22882v1)

- **Authors:** Trung-Kiet Huynh, Dao-Sy Duy-Minh, Chi-Nguyen Tran, Phu-Hoa Pham, Phu-Quy Nguyen-Lam, Le Hong Trang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Language-model agents are increasingly deployed to act on behalf of people in settings where individual decisions shape shared outcomes. We examine whether five production models adapt their contributions to changing risks and partner behaviour, or instead follow a relatively fixed strategy. In a collective-risk dil...

### [CREBO: Cross-Rollout Empirical Bellman Optimization for Long-Horizon Agentic Reinforcement Learning](https://arxiv.org/abs/2609.35082v2)

- **Authors:** Yangyang Ren, Haodong Zhu, Linlin Yang, Sheng Xu, Peichao Lai, Baochang Zhang
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Group-based reinforcement learning such as GRPO post-trains LLM agents by comparing rollouts sampled per task without a learned critic. In long-horizon tasks, rollouts revisit shared anchor states, offering cross-rollout evidence for step-level credit. Ideally, step credit should incorporate evidence beyond realized suffixes at an anchor while aggregating alternative continuations by their empirical frequencies. E...

### [Darwin-Claw: Environment-Adaptive Experience Consolidation for Recursively Self-Evolving Agents](https://arxiv.org/abs/2610.23574v1)

- **Authors:** Mingze Yin, Xiaohan Wang, Dian Li, Longfei Luo, Jiahong Yan, Yiheng Zhu, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** While Large Language Model (LLM) agents have demonstrated remarkable capabilities across complex tasks, they predominantly operate in isolated sessions, lacking the ability to continually learn from historical interactions or adapt to user-specific environments. Existing self-evolution paradigms often indiscriminate...

### [Darwin-Claw: Environment-Adaptive Experience Consolidation for Recursively Self-Evolving Agents](https://arxiv.org/abs/2610.23574v1)

- **Authors:** Mingze Yin, Xiaohan Wang, Dian Li, Longfei Luo, Jiahong Yan, Yiheng Zhu, et al.
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** While Large Language Model (LLM) agents have demonstrated remarkable capabilities across complex tasks, they predominantly operate in isolated sessions, lacking the ability to continually learn from historical interactions or adapt to user-specific environments. Existing self-evolution paradigms often indiscriminately inject raw interaction trajectories into memory or skill modules, leading to obscured behavioral...

### [Data World: Scaling Data Environments from Scratch](https://arxiv.org/abs/2610.21656v1)

- **Authors:** Zhanli Li, Zeyuan Xu, Chaoxu Pang, Zeyuan Liu, Anyang Ji, Te Sun, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Data agents use code to process heterogeneous files and derive analytical insights. Scaling their training faces costly environment curation, privacy and intellectual-property restrictions, and difficulty verifying open-ended findings without known generative truth. Our core insight is to specify the world behind th...

### [DeciCAD: Harness-Grounded Learning of Action Policies for CAD Agents](https://arxiv.org/abs/2610.21755v1)

- **Authors:** Yufeng Peng, Yixin Zhang, Ziyi Liu, Zhikun Xu, Jiarong Yang, Sijie Wang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large Language Model agents operate through closed-loop action policies whose decision space is defined by an agent harness. We investigate how this operating space shapes agent behavior and policy learning in computer-aided design (CAD), a professional domain characterized by persistent state, geometric constraints...

### [DialFork: Going Beyond Factuality to Evaluate Procedural Hallucination in Conversational Agents](https://arxiv.org/abs/2610.21561v5)

- **Authors:** Sergio Burdisso, Esaú Villatoro-Tello, Dairazalia Sánchez-Cortés, Yanis Labrak, Jordi Luque, Milos Cernak, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) deployed as conversational agents are increasingly expected to follow procedural logic. While factual hallucination has received extensive attention, a different failure mode has been overlooked: procedural hallucination, in which an agent produces individually fluent and factually plausible utterances while deviating from the intended conversational process. We introduce DialFork, the...

### [DialFork: Going Beyond Factuality to Evaluate Procedural Hallucination in Conversational Agents](https://arxiv.org/abs/2610.21561v5)

- **Authors:** Sergio Burdisso, Esaú Villatoro-Tello, Dairazalia Sánchez-Cortés, Yanis Labrak, Jordi Luque, Milos Cernak, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) deployed as conversational agents are increasingly expected to follow procedural logic. While factual hallucination has received extensive attention, a different failure mode has been overlooked: procedural hallucination, in which an agent produces individually fluent and factually plausible utterances while deviating from the intended conversational process. We introduce DialFork, the...

### [Distill Until Divergence: Error-Truncated Hindsight Distillation for Agentic RL](https://arxiv.org/abs/2610.23048v1)

- **Authors:** Yibin Huang, Conghui Zhu
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon interaction requires agents to make multiple decisions in a changing environment. Outcome-based GRPO lacks fine-grained guidance for intermediate decisions. Recent methods distill completed trajectories into reusable skills and use hindsight-conditioned OPD to provide dense token-level credit. However,...

### [DrugHarness: An Evolvable Agent Harness for Computational Drug Discovery](https://arxiv.org/abs/2610.23791v1)

- **Authors:** Yuxing Chen, Zhisheng Zhang, Cheng Tang, Wei Li, Minghui Zhang, Ziyan Huang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Computational drug discovery requires agents to compose scientific operations and adapt to changing evidence and constraints. Here we introduce DrugHarness, an evolvable agent harness coupling composable scientific execution with conditional skill induction. Its environment integrates over 80 scientific operations,...

### [Evaluating Inquiry Learning in LLM-Based Agents: Hypothesizing, Reasoning, and Exploration](https://arxiv.org/abs/2610.21604v1)

- **Authors:** Marta Knežević, Seyed Parsa Neshaei, Jibril Frej, Vinitra Swamy, Tanja Käser
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Scientific inquiry involves iterative cycles of exploration, hypothesis generation, and reasoning over observations to uncover relationships in complex systems. Large language models (LLMs) have demonstrated strong capabilities in several components of this process, including inductive reasoning, hypothesis generati...

### [Execution Before Memory: Diagnosing Memory Failures in Video World Models](https://arxiv.org/abs/2610.23542v1)

- **Authors:** Weiyang Jin, Jiwen Yu, Sihan Xu, Yuwei Niu, Xihui Liu
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** A memory test for a video world model should say whether the scene was set, whether the asked change was carried out, and whether the last frame shows the result. Current tests fold these into one number, so a low score is easy to read as forgetting. When the change is not carried out, the hidden state transition ca...

### [Execution Before Memory: Diagnosing Memory Failures in Video World Models](https://arxiv.org/abs/2610.23542v1)

- **Authors:** Weiyang Jin, Jiwen Yu, Sihan Xu, Yuwei Niu, Xihui Liu
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** A memory test for a video world model should say whether the scene was set, whether the asked change was carried out, and whether the last frame shows the result. Current tests fold these into one number, so a low score is easy to read as forgetting. When the change is not carried out, the hidden state transition cannot appear, so the test is not really a test of memory. We introduce MIST, an evaluation that separ...

### [FAOPs: Normal Forms and an Algebra for AI Agent Workflows](https://arxiv.org/abs/2610.22061v2)

- **Authors:** Ali Mohammadi Shanghooshabad
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Organizations increasingly encode operational procedures as multi-step agent skills, here called Agent Operating Procedures (AOPs), that must be traceable, auditable, reproducible, access-controlled, and bounded in time and cost, as regulated sectors require. Yet AOPs are typically kept as coarse-grained files, in which steps bundle actions, copied procedures drift apart, any step may reach any tool, and refactori...

### [FedSkillGit: Federated Skill Evolution via Version Control](https://arxiv.org/abs/2610.21348v1)

- **Authors:** Boxun Lan, Jiamei Li, Weijian Li, Chengyu Yang, Zhuang Qi, Chengcheng Wan, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model agents can improve their capabilities by evolving reusable natural-language skills from execution experience. In real-world deployments, this experience is distributed across data owners who cannot pool their raw data, which motivates federated skill evolution. The natural first design lets each...

### [Finite-Time Guarantees for Constrained Reinforcement Learning under Partial Observability](https://arxiv.org/abs/2610.21548v1)

- **Authors:** Valentina Zaccaria, Philip Jordan, Tingting Ni, Gian Antonio Susto, Maryam Kamgarpour
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We study reinforcement learning in constrained partially observable Markov decision processes (CPOMDPs), where an agent maximizes reward subject to a cost constraint using only incomplete information about the underlying state. The lack of state observability may require optimal policies to depend on arbitrarily lon...

### [FIRM: Fisher-Informed Retention Merging for Federated LLM Unlearning](https://arxiv.org/abs/2610.21720v1)

- **Authors:** Reeyansh Shah, Maram Hasan, Subhasis Chaudhuri, Biplab Banerjee
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Federated LLM unlearning addresses targeted knowledge removal when forget and retain data remain distributed across private clients and are inaccessible to the server. The resulting locally trained adapters encode conflicting objectives, making their aggregation fundamentally different from conventional federated op...

### [FLARE: Physics-Grounded Evaluation of Language-Model Agents for Feeder Restoration with Degraded Observations](https://arxiv.org/abs/2610.23251v1)

- **Authors:** BHVSP Subrahmanyam, Neeraj Choudhary
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Restoring service after distribution-grid faults requires decisions from incomplete and conflicting information while respecting electrical constraints. Addressing this need, we introduce FLARE (Feeder-Level Agent Restoration Evaluation), a physics-grounded benchmark for post-isolation feeder restoration. FLARE con-...

### [FLARE: Physics-Grounded Evaluation of Language-Model Agents for Feeder Restoration with Degraded Observations](https://arxiv.org/abs/2610.23251v1)

- **Authors:** BHVSP Subrahmanyam, Neeraj Choudhary
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Restoring service after distribution-grid faults requires decisions from incomplete and conflicting information while respecting electrical constraints. Addressing this need, we introduce FLARE (Feeder-Level Agent Restoration Evaluation), a physics-grounded benchmark for post-isolation feeder restoration. FLARE con- tains 800 AC-feasible cases across five observation settings and allows agents to gather evidence,...

### [From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents](https://arxiv.org/abs/2610.22987v2)

- **Authors:** Xianglin Yang, Yechao Zhang, Jiahao Liu, Yulin Chen, Yuxin Cao, Bryan Hooi, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Coding agents rely on execution harnesses to intercept out-of-sandbox actions for user approval, allowing users to persist agent-proposed \emph{allow-rules} that auto-authorize future matching actions to reduce approval fatigue. We investigate \textit{\textbf{privilege escalation}} targeting this permission-update process: adversarial context planted in a repository can steer an agent performing a routine task int...

### [From Pareto to Preference: Personalized Test-Time Scaling via Amortized Agentic Policy Discovery](https://arxiv.org/abs/2610.09684v2)

- **Authors:** Xinglin Wang, Zishen Liu, Tong Zheng, Shaoxiong Feng, Peiwen Yuan, Yiwei Li, et al.
- **Date:** 2026-10-07
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time scaling (TTS) improves the reasoning capabilities of large language models by allocating additional inference computation. Existing approaches to improving TTS efficiency largely optimize accuracy against one resource dimension at a time, advancing either the accuracy--cost or accuracy--latency Pareto frontier. Yet user requirements are multidimensional: users may specify accuracy, latency, and inference...

### [From Pareto to Preference: Personalized Test-Time Scaling via Amortized Agentic Policy Discovery](https://arxiv.org/abs/2610.09684v2)

- **Authors:** Xinglin Wang, Zishen Liu, Tong Zheng, Shaoxiong Feng, Peiwen Yuan, Yiwei Li, et al.
- **Date:** 2026-10-07
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time scaling (TTS) improves the reasoning capabilities of large language models by allocating additional inference computation. Existing approaches to improving TTS efficiency largely optimize accuracy against one resource dimension at a time, advancing either the accuracy--cost or accuracy--latency Pareto frontier. Yet user requirements are multidimensional: users may specify accuracy, latency, and inference...

### [From Research Goals to Scientific Closure: Evaluating Agents Through Evidence-Supported Physics Research](https://arxiv.org/abs/2610.21767v1)

- **Authors:** Yijia Mao, Song Dai, Tao Chen, Xiangyu Lu, Linqian Zeng, Chenxi Hu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Can AI agents organize scientific investigations that lead to well-supported conclusions? To evaluate this capability, we introduce PhysClosureBench, a benchmark of 50 expert-verified, goal-specified research tasks spanning strong-field, attosecond, and neighboring physics areas. Each task specifies the research obj...

### [From Trajectories to Differentiated Skills: Cognitive Differentiation for Self-Improving Agents](https://arxiv.org/abs/2610.23599v1)

- **Authors:** Yewei Zhao, Derong Xu, Wei Chen, Yin Xu, Peilun Zhou, Xiaohan Wang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents tackle complex tasks through reasoning and interaction with external environments. Agent skills provide persistent, transferable capabilities that guide task planning, inform contextual decisions, support tool use, and enable executable procedures. Yet existing skill-evolution metho...

### [Generative Policy Improvement from Observational Data](https://arxiv.org/abs/2610.23436v1)

- **Authors:** Jonas Schweisthal, Dennis Frauen, Stefan Feuerriegel, Emma Brunskill
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We study how to improve decision policies from observational data to generate better actions when actions are complex, structured objects, such as text messages or images. This task is subject to two major challenges: (i) action-level overlap is often too weak for reliable off-policy evaluation and improvement, and...

### [GraphACM: Graph-based Action Consistency Measurement for Uncertainty Quantification in LLM Agents](https://arxiv.org/abs/2610.22031v1)

- **Authors:** Yaxin Ma, Wenbo Zhang, Satya Krishna Pothapragada, Alina Zare
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Behavioral consistency across repeated executions provides an informative signal for assessing the reliability of large language model (LLM) agents. However, existing approaches typically summarize consistency with a single task-level score, without identifying where behavioral differences occur or whether actions a...

### [Grounded Credit Assignment in Reinforcement Learning for Multi-Turn Search Agents](https://arxiv.org/abs/2610.23148v1)

- **Authors:** Qirui Liu, Hao Chen, Yi Wen, Weijie Shi, Yao Zhao, Xianhe Chen, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Outcome-reward reinforcement learning such as GRPO gives every token of a search-agent rollout the same advantage, although the rollout exercises two capabilities: finding evidence and using it. We show that accuracy improves without grounding: Search-R1 raises accuracy on all seven QA benchmarks, yet on Bamboogle t...

### [Harness-G: A Graph-Structured Harness for Search Agents](https://arxiv.org/abs/2607.27652v4)

- **Authors:** Yanning Hou, Haoyuan Chen, Sihang Zhou, Xiaoshu Chen, Xirui Liu, Duanyang Yuan, et al.
- **Date:** 2026-07-30
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) search agents commonly model retrieval as free-form natural-language query generation and optimize multi-turn interactions using final-answer rewards. Current studies mainly improve training with denser or more structured credit signals, but rarely examine whether retrieval is properly formulated at the policy-environment interface. We observe pronounced retrieval aliasing during Search...

### [How language model agents reshape price competition](https://arxiv.org/abs/2610.21711v1)

- **Authors:** Martin Bichler, Philip Hierhager, Kassian Köck, Fabian Pieroth
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Repeated Bertrand competition is a stringent benchmark for algorithmic pricing: in homogeneous-goods markets, standard learning procedures typically select the stage-game Nash outcome with prices near marginal cost. We show that LLM pricing agents can escape this benchmark, depending on deployment decisions. LLMs ou...

### [HTN-Orchestrate: A Hierarchical Task Network Framework for Multi-Agent Orchestration](https://arxiv.org/abs/2610.22195v2)

- **Authors:** Yanchen Deng, Jianguo Huang, Yao Long Teng, Yixuan Li, Handuo Zhang, Ning Wang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Orchestrating multiple agents on a complex task requires reconciling local subtask execution with global task planning. Dynamic dispatch approaches provide execution flexibility but do not explicitly model subtask hierarchies or dependencies, while predefined workflows impose this structure but fix the decomposition before execution begins. Therefore, we introduce HTN-Orchestrate, a two-layer framework that separa...

### [Human Interventions as Labels: Localizing, Steering, and (Sometimes) Editing the Computations Behind LLM Agent Failures](https://arxiv.org/abs/2610.21708v1)

- **Authors:** Cesare Zavattari, Alessandro Tommasi, Giuseppe Prencipe
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** When an LLM agent misbehaves, a human steps in, and that intervention is usually discarded or replayed as training data. We treat it instead as a measurement: a label pointing at the internal computation that failed. We study it in a controlled agent environment, on one failure (asking a clarifying question when the...

### [Ignored, Not Refused: What Low Prompt-Injection Success Rates Hide in Small Tool-Using Agents](https://arxiv.org/abs/2610.23254v1)

- **Authors:** Farhan Zarif, Kazi Shahid Ahmed Galib, Synthia Akter Promi, Shabnam Sharmin Tarin, Ariyan Hossain, Sadif Ahmed, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Tool-using agents read untrusted external content, which exposes them to indirect prompt injection (IPI), where hidden instructions hijack the agent's tool calls. Benchmarks measure IPI security by the attack success rate (ASR), which treats every failed attack as a successful defense. To test this assumption, we au...

### [In-gram: In-Context N-gram Memory for Hybrid Language Models with Fewer Attention Layers](https://arxiv.org/abs/2612.39155v2)

- **Authors:** Keston Aquino-Michaels
- **Date:** 2026-11-11
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent open hybrid language models mix linear-attention and softmax-attention layers at ratios up to 7:1, yet the remaining softmax-attention caches still grow linearly with context length. One role of softmax attention is to recall earlier text verbatim. In 16k-token software-agent trajectories, copying the continuation of the longest earlier match predicts 78.8% of next tokens. We introduce In-Context N-gram Mem...

### [ISW-Agent: Integrating LLM-Driven Dialogue with n8n Workflow for Internal Solitary Wave Remote Sensing Image Processing](https://arxiv.org/abs/2610.21502v1)

- **Authors:** Hao Zhang, Hengrui Liu, Lina Sun, Junmin Meng
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Internal solitary wave (ISW) remote sensing requires task parameters and spatial information to be transferred across image acquisition, detection, stripe extraction, and propagation prediction. Here, we present ISW-Agent, which integrates large language model (LLM) interpretation with n8n workflows and independent...

### [Jev-LiteMAS: Separating Decisions from Generation in Multi-Agent Workflows](https://arxiv.org/abs/2610.21411v2)

- **Authors:** Kaixiang Wang, Zhaijiacheng Zhou, Jiong Lou, Jie Li
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-agent LLM systems rely on generative models for expert execution, workflow planning, and artifact review. Yet many coordination operations require only bounded decisions, such as selecting the next expert or judging artifact quality. Profiling three representative MAS frameworks, we find that routing and review account for 31.7-43.5% of generative-LLM tokens. However, replacing these operations with low-cost...

### [JevAgentHarness: Benchmarking, Deploying and Training Decision Models That Share Control with LLMs](https://arxiv.org/abs/2610.21412v1)

- **Authors:** Kunlun Zhu, Tao Feng, Xu Han, Heng Wang, Ling Yang, Xiangru Tang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents now fix software, operate computers and serve customers, but their harnesses, the programs that run them, call a large LLM at every step, which makes long tasks slow and costly. Most of these calls end in a multiple-choice decision, such as which tool to call next. Decision models s...

### [JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution](https://arxiv.org/abs/2608.25593v3)

- **Authors:** Guibin Zhang, Leo Lu, Fangzhou Xie, Kang Zhu, Junhao Wang, Zhifei Xie, et al.
- **Date:** 2026-08-26
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Agent capability is not determined by the model alone. The agent harness, encompassing memory management, planning strategy, action protocol, and tool/skill orchestration, can dominate the contribution of the underlying foundation model. Yet harness design remains manual, task-specific, and fundamentally unscalable. We present JIT-Agent, a harness intelligence model trained to synthesize task-adaptive agent harnes...

### [KiranaBench: Can a Language Model Run a Neighbourhood Shop?](https://arxiv.org/abs/2610.22980v1)

- **Authors:** Bhuvan Arora, Ankita Karmakar, Chaitanya Jain, Dilesh Churiwal, Harshit Jain, Shivansh Manish Dubey, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents are increasingly evaluated on long-horizon tasks, including autonomously running a business. Existing benchmarks for this setting are almost exclusively English-language, Western in retail context, and single-agent, with the agent observing the business directly. We study how these...

### [KnowGPO: Knowledge-Grouped Policy Optimization for Search Agents](https://arxiv.org/abs/2610.22331v1)

- **Authors:** Siqi Chen, Zhengxi Lu, Yuchen Yan, Xingyu Wu, Qipeng Chen, Xin Zhang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Deep search agents solve knowledge-intensive tasks through long-horizon, multi-turn interactions, where assigning credit to individual search decisions is fundamentally difficult. Outcome-based reinforcement learning provides only a single terminal reward shared across an entire trajectory. Recent process-supervisio...

### [Knowledge That Is Linear Before Fine-Tuning Generalizes After It](https://arxiv.org/abs/2610.22300v2)

- **Authors:** Faridoun Mehri, Hinrich Schütze
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Not all facts a language model can recall support further learning equally well. We distinguish active facts, which support generalization beyond their own recall, from inert facts, which can be recalled but do not support such generalization in a given task. We study this distinction by constructing new relations from existing ones. Take the relation that maps a place to its continent (Paris -> Europe) and assign...

### [Language Is a Security Surface for Agent Guards](https://arxiv.org/abs/2610.22244v1)

- **Authors:** Hasan Demirkiran, Jens Ernstberger
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Step-level guards decide, before each tool call, whether an agent's next action is safe given the user's request and the trajectory so far. Users write those requests in many languages, while guard prompts and the benchmarks on which purpose-built guards are trained and evaluated are English. We ask whether a guard'...

### [Learning from Interaction Experience via Localized Context Distillation](https://arxiv.org/abs/2610.21427v1)

- **Authors:** Zhezheng Hao, Yongkang Yang, Xilin Xia, Jiarui Yu, Yi Liu, Fanjunduo Wei, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Learning from interaction experience is essential for enabling large language models to continually improve during deployment. Context distillation offers a promising path: privileged information extracted from experience is provided to a teacher, whose behavior is then distilled into a student model that has no acc...

### [Learning from Interaction Experience via Localized Context Distillation](https://arxiv.org/abs/2610.21427v1)

- **Authors:** Zhezheng Hao, Yongkang Yang, Xilin Xia, Jiarui Yu, Yi Liu, Fanjunduo Wei, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Learning from interaction experience is essential for enabling large language models to continually improve during deployment. Context distillation offers a promising path: privileged information extracted from experience is provided to a teacher, whose behavior is then distilled into a student model that has no access to it. However, both existing forms of context distillation have limitations. Off-policy context...

### [Learning from Unverified Peers via Shared Residual Distillation](https://arxiv.org/abs/2610.22080v1)

- **Authors:** Feiyang Chen, Runze Ma, Zichen Wang, Jiong Lou, Zihan Wang, Shuangjia Zheng, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A language model can generate several solutions to the same problem, some leading to correct answers and others to incorrect ones. Many post-training methods turn these trajectories into learning signals using supervision from reference answers, verifiable feedback, or external teachers. Without such supervision, le...

### [Learning Rational Strategies for Temporal Objectives in Multi-Agent Systems](https://arxiv.org/abs/2610.22287v2)

- **Authors:** Omar Adalat, Edwin Hamel-De le Court, Francesco Belardinelli
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We study rational synthesis for stochastic multi-agent systems with unknown dynamics, where each agent is equipped with its own probabilistic temporal objective specified using Probabilistic Linear Temporal Logic on Finite Traces ($\mathsf{PLTL}_f}$). We impose solution concepts (e.g., Nash equilibrium, subgame-perfect equilibrium) as constraints on the joint strategy profile, using payoffs derived from each agent...

### [Learning to Steer LLM Agents and Multi-Agent Systems](https://arxiv.org/abs/2610.22316v1)

- **Authors:** Leyang Shen, Yaxin Gong, Yang Zhang, Chenxiao Fan, Jiakai Wang, Dong Wang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM)-based agents and multi-agent systems increasingly tackle complex tasks through long-horizon tool use and inter-agent collaboration. However, these systems are prone to deviating from the overall goal as execution unfolds, which wastes execution resources and leads to undesired outcomes, a...

### [LEASH: Uncertainty-Aware Weak-to-Strong Escalation and Oversight for Computer-Use Agents](https://arxiv.org/abs/2610.22280v1)

- **Authors:** Qingni Wang, Changdae Oh, Yuzhe Yang, Sharon Li, Jiachen Yang, Ang Li, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Computer-use agents increasingly tackle long-horizon tasks, where running a frontier model at every step is expensive and a small open-weight model alone often fails. Weak-to-strong escalation offers a middle ground where a weak agent acts by default and hands control to a strong one only when needed. The core chall...

### [Lexical Reference Frames: Interpreting LM Residual Streams in Native Semantics](https://arxiv.org/abs/2610.22169v2)

- **Authors:** Jian Gu, Hongyu Zhang, Chunyang Chen, Aldeida Aleti
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The vocabulary of a language model is its native semantics, and the embedding and unembedding fix the meaning of a state at the two ends of the residual stream. Between them, existing methods reuse a fixed lens or treat states as a point cloud, and neither reads a state as the model does. We argue that every hidden state has a native reference frame, induced by the layers that remain and adaptive to the context. L...

### [Librarian Agents: Training LLMs to Curate Long-Context Workspaces that Anticipate Future Queries](https://arxiv.org/abs/2610.22273v1)

- **Authors:** Anikait Singh, Teresa Zhang, Yoonho Lee, Roshen Sanjay Nair, Aviral Kumar, Chelsea Finn
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Reasoning over long document contexts remains a challenge for large language models (LLMs). Standard retrieval methods are inherently reactive, bottlenecking agents with complex, cross-document reasoning at inference time, while precomputed structures like knowledge graphs often fall short because they rely on rigid...

### [LLM Evolution in a Simple Simulated Market](https://arxiv.org/abs/2610.24033v1)

- **Authors:** Charlie Pilgrim, Christopher Krupenye, Dora Biro, Richard P. Mann
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Arguments that AI systems will evolve in harmful ways are largely made in the abstract. We provide a concrete empirical example. We simulate simple markets consisting of populations of twenty Large Language Model agents tasked with solving arithmetic problems. Agents differ only in their system prompt; those that go...

### [Mallea: Building, Steering, and Memorizing Worlds with Coding Agent](https://arxiv.org/abs/2610.21283v1)

- **Authors:** Xuanyi Liu, Ruiqi Li, Siwei Ma
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Code world models represent world dynamics through explicit state and executable rules. We investigate how to coordinate object representations, behavioral revisions, and visual memory within this formulation. We present Mallea, a system for building, steering, and memorizing worlds from text. A coding agent infers...

### [MetaExp: Learning to Self-Improve through Experience via Verifiable Cross-Task Environment Scaling](https://arxiv.org/abs/2610.21492v1)

- **Authors:** Renhao Li, Xinjie Shen, Yang Su, Jianhong Tu, Derek F. Wong, Dayiheng Liu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language-model agents can accumulate interaction feedback, but reliably turning that feedback into reusable experience remains challenging. Existing methods either optimize external experience scaffolds or train experience-related behavior on specific task distributions, leaving open whether experience learning itse...

### [MetaExp: Learning to Self-Improve through Experience via Verifiable Cross-Task Environment Scaling](https://arxiv.org/abs/2610.21492v1)

- **Authors:** Renhao Li, Xinjie Shen, Yang Su, Jianhong Tu, Derek F. Wong, Dayiheng Liu, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Language-model agents can accumulate interaction feedback, but reliably turning that feedback into reusable experience remains challenging. Existing methods either optimize external experience scaffolds or train experience-related behavior on specific task distributions, leaving open whether experience learning itself can become a transferable model capability. Training such a capability calls for supervision beyo...

### [MetaShare: Failure-Aware Collective Self-Improvement for Open-Ended Agents](https://arxiv.org/abs/2610.21887v2)

- **Authors:** Vishal Bhutani, Prasang Gupta, Sumanth Chundru, Kevin Paul
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Humans often learn fastest not by repeating success, but by remembering which failures not to repeat. Open-ended self-improving agents can share experience across lineages, as in GEA, or edit their own improvement mechanisms, as in DGM-Hyperagents, yet failed improvement attempts are rarely retained as reusable cross-branch knowledge, and search can collapse onto redundant strategies. We introduce MetaShare, a fai...

### [MobileInject: Evaluating Reasoning-to-Action Security of MLLM-Based Mobile Agents under Cross-Modal Consistency Injection](https://arxiv.org/abs/2610.23307v1)

- **Authors:** Songping Wang, Peiyang Li, Yi Huang, Fengting Li, Xuhao Ran, Yueming Lyu, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language model (MLLM)-based mobile agents are rapidly evolving from conversational assistants into autonomous systems that perceive, reason over, and act on smartphone environments. This capability also exposes a new security risk: adversaries can embed malicious objectives in cross-application mobi...

### [Monitor-Validity Failures: LLM Safety Evidence Paths at Evolving Framework Boundaries](https://arxiv.org/abs/2610.23362v1)

- **Authors:** Junchi Liao
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern LLM applications rely on runtime monitors that inspect tool calls, traces, streams, detector outputs, and verifier inputs. This creates an interface-reliability problem: a framework path may remain operational while policy-relevant evidence never reaches its decision point. In one representative case, a regex...

### [MOSAIC: Memory-Organized Search with Anti-Imitation Crossover for Training-Free Microarchitecture Optimization](https://arxiv.org/abs/2611.31733v2)

- **Authors:** Kaushal Mhapsekar, Bita Aslrousta, Paula Contreras, Azam Ghanbari, Samira Mirbagher Ajorpaz
- **Date:** 2026-11-24
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Large language models can generate cache replacement policies that raise hit rates without accelerating execution. MOSAIC studies how memory, parent selection and novelty assessment guide a frozen language model. V0 combines summary memory with crossover. On omnetpp, all five V1 variants surpassed least recently used (LRU) replacement in mean peak total last-level cache (LLC) hit rate during trace replay, with mos...

### [MS-Eval: Benchmarking Sub-Agent Delegation and Orchestration in MCP-Intensive Working Scenarios](https://arxiv.org/abs/2610.22869v1)

- **Authors:** Bowen Ding, Qixin Wang, Lexing Ruan, Weiyi Lu, Qiwei Ge, Ruishan Fang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** LLM agents are increasingly integrated into real-world works, yet they must handle diverse domain-specific tools and complex multi-sub-task problems that sequential tool invocation resolves inefficiently and with severe context bloat. The Main-Agent Delegation and Sub-Agent Execution (MAD-SAE) paradigm addresses the...

### [Multi-Reward Hacking: From Aggregation-Induced Drift to Trust-Anchored Defense](https://arxiv.org/abs/2610.21404v1)

- **Authors:** Yushu Li, Jiin Woo, Xiaoxiao Li, Youngsuk Park
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** To improve task performance while encouraging desirable response properties, LLM post-training often combines a primary reward (e.g., correctness) with auxiliary rewards (e.g., brevity or efficiency). However, how these rewards are aggregated can critically affect training outcomes. We show that symmetric aggregatio...

### [MultiAgent-OPD: End-to-End Training of Hierarchical Multi-Agent Systems with On-Policy Distillation](https://arxiv.org/abs/2610.23234v2)

- **Authors:** Yuhan Sun, Jiaxin Zhao, Yongdong Luo, Yibo Hu, Meiguang Jin, Junfeng Ma, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In a hierarchical multi-agent system, a Leader assigns tasks and subagents carry them out. Jointly training the Leader and the subagents is difficult because a final answer gives only indirect feedback to the subagents. An LLM judge can score the performance of the subagents, but these scores depend on the judge's own assessment of the quality of subagents' responses. We present MultiAgent-OPD, which combines on-p...

### [MultiAgent-OPD: End-to-End Training of Hierarchical Multi-Agent Systems with On-Policy Distillation](https://arxiv.org/abs/2610.23234v2)

- **Authors:** Yuhan Sun, Jiaxin Zhao, Yongdong Luo, Yibo Hu, Meiguang Jin, Junfeng Ma, et al.
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In a hierarchical multi-agent system, a Leader assigns tasks and subagents carry them out. Jointly training the Leader and the subagents is difficult because a final answer gives only indirect feedback to the subagents. An LLM judge can score the performance of the subagents, but these scores depend on the judge's own assessment of the quality of subagents' responses. We present MultiAgent-OPD, which combines on-p...

### [NestedVLA: Learning to Consolidate and Generate Skills for Vision-Language-Action Models](https://arxiv.org/abs/2610.23271v3)

- **Authors:** Guodong Du, Wanyu Lin
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language-action (VLA) models can learn a wide range of robotic skills, but combining separately trained skills remains challenging. The original training data may be unavailable for joint retraining, while directly merging model weights can cause interference. We propose NestedVLA, which consolidates independently fine-tuned VLA policies without access to their original training data. Instead of merging all...

### [NestedVLA: Learning to Consolidate and Generate Skills for Vision-Language-Action Models](https://arxiv.org/abs/2610.23271v3)

- **Authors:** Guodong Du, Wanyu Lin
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language-action (VLA) models can learn a wide range of robotic skills, but combining separately trained skills remains challenging. The original training data may be unavailable for joint retraining, while directly merging model weights can cause interference. We propose NestedVLA, which consolidates independently fine-tuned VLA policies without access to their original training data. Instead of merging all...

### [NL2SQL with Iterative Self-Refinement](https://arxiv.org/abs/2610.22968v1)

- **Authors:** Anjali Vemula, Akshat Dasula
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Bridging the gap between human intent and machine logic remains a critical challenge in data access for non-technical users, yet Large Language Models (LLMs) remain unreliable: they hallucinate schema elements, generate syntactically invalid queries, or fail to capture user intent. These limitations are especially c...

### [No Single Tokenizer Feature Reliably Predicts Downstream Language Model Performance](https://arxiv.org/abs/2610.21679v2)

- **Authors:** Antonio Lopardo, Luis Frentzen Salim, Shikhar Srivastava, Kevin Jiang, Mridul Sharma, Catherine Arnett
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Tokenization is a critical component of the language modeling pipeline, but it is poorly understood. Tokenizers can impact downstream performance, but there is currently mixed evidence about which tokenizer features predict a better language model without requiring a full training run. In this paper, we analyze approximately 200 language models trained on nine different languages. We evaluate both models and their...

### [Not All Graphs Are Maps: A Task-Agnostic Exploration Framework for Mobile GUI Navigation](https://arxiv.org/abs/2610.22672v1)

- **Authors:** Adamo Orsini, Seyed Mehdi Ayyoubzadeh, Sadman Rakib Pinon, Hannuo Zhang, Koosha Gholipour Baradari, Yuanhao Yu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Modern mobile GUI agents can perceive visible screens and execute local actions, but they still lack persistent app-specific navigation knowledge: where functions live, which pages contain them, and which screens are equivalent across repeated visits. We introduce TAG-Nav, a Task-Agnostic Graph Navigation framework...

### [Not All Test-Time Compute Is Evidence: Model-Specific Bias in LLM Reasoning](https://arxiv.org/abs/2610.23213v1)

- **Authors:** Ming Shen, Tianjun Yao
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time scaling methods implicitly assume that additional computation from the same model provides independent evidence. We show that this assumption fails within a single reasoning model: errors are correlated across repeated samples, across reasoning depth, and in the model's own self-evaluation, so more compute...

### [Not X, but When: Diagnosing a Mandarin LLM Writing Tic through Contextual Appropriateness](https://arxiv.org/abs/2610.22249v1)

- **Authors:** Yihang Peng, Yi Jing, Dewen Liu, Weihan Meng, Ying Liu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recurring expressions in model-written text are often treated as signatures of machine authorship, yet most of them serve legitimate functions. Whether such an expression is a tic depends on whether the model knows when it is called for. This judgment of appropriateness, central to communicative competence, remains...

### [OmicsBench: a long-horizon multi-turn benchmark of AI agents on research-study-scale bioinformatics](https://arxiv.org/abs/2610.21074v1)

- **Authors:** Gideon Shaked, Siddharth Nagisetty
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Computational biologists increasingly delegate substantial analyses to AI agents in long-horizon, multi-turn sessions, yet most benchmarks of agents' bioinformatics capabilities pose a single short task with a single-shot prompt. We present OmicsBench, a long-horizon, multi-turn bioinformatics benchmark for AI agent...

### [OPRD: On-Policy Reminder Distillation for Long-Horizon Coding Agents](https://arxiv.org/abs/2610.21496v2)

- **Authors:** Yuechen Luo, Zhiyi Lai, Miao Ziqi, Zihang Xu, Jingxuan Xu, Songwei Yu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reliable repository-level coding requires agents not only to generate correct code but also to preserve constraints and respond to tool feedback across long interactions. However, our diagnostic analysis shows that agents often fail to act on relevant information already available in context, while final Pass/Fail o...

### [OPRD: On-Policy Reminder Distillation for Long-Horizon Coding Agents](https://arxiv.org/abs/2610.21496v2)

- **Authors:** Yuechen Luo, Zhiyi Lai, Miao Ziqi, Zihang Xu, Jingxuan Xu, Songwei Yu, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reliable repository-level coding requires agents not only to generate correct code but also to preserve constraints and respond to tool feedback across long interactions. However, our diagnostic analysis shows that agents often fail to act on relevant information already available in context, while final Pass/Fail outcomes provide only sparse process supervision. We introduce On-Policy Reminder Distillation (OPRD)...

### [OS-Helix: Unifying GUI Interaction and Code Execution in Native Computer-Using Agents](https://arxiv.org/abs/2610.22234v1)

- **Authors:** Bowen Yang, Kaiming Jin, Zichen Ding, Zhenyu Wu, Zehao Li, Zhoumianze Liu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Real desktop automation is neither purely visual nor purely programmatic. Agents must understand user-facing interfaces while efficiently manipulating files, scripts, and system state. However, native GUI/code coordination cannot be obtained by prompt-level tool composition. In our preliminary experiments, naively a...

### [Perceive, Solve, Reason: Progressive Capability Formation in Time Series-LLMs](https://arxiv.org/abs/2610.23521v1)

- **Authors:** Xin Qiu, Junlong Tong, Wei Zhang, Xiaoyu Shen
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) can now perceive, describe, and reason about images and audio, yet time series understanding remains underestimated: most work uses LLMs as forecasters and classifiers, reasoning studies are few and narrow, and no suite trains and evaluates the full range of capabilities. In this paper,...

### [Physics-enhanced reinforcement learning for real-time optimal control of dynamical systems](https://arxiv.org/abs/2607.16177v2)

- **Authors:** Matteo Tomasetto, Nicolò Botteghi, Gabriele Bruni, Andrea Manzoni
- **Date:** 2026-07-17
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) has recently emerged as a promising feedback control strategy for nonlinear and complex dynamical systems. However, RL algorithms are sample inefficient and require a large number of interactions with the environment to synthesize optimal control strategies. Consequently, applications of RL are typically limited to sparse sensors and actuators due to the curse of dimensionality entailed...

### [Physics-enhanced reinforcement learning for real-time optimal control of dynamical systems](https://arxiv.org/abs/2607.16177v2)

- **Authors:** Matteo Tomasetto, Nicolò Botteghi, Gabriele Bruni, Andrea Manzoni
- **Date:** 2026-07-17
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) has recently emerged as a promising feedback control strategy for nonlinear and complex dynamical systems. However, RL algorithms are sample inefficient and require a large number of interactions with the environment to synthesize optimal control strategies. Consequently, applications of RL are typically limited to sparse sensors and actuators due to the curse of dimensionality entailed...

### [Poison Valleys: Diagnosing Path-Dependent Failure in LLM Code Repair](https://arxiv.org/abs/2610.21514v2)

- **Authors:** Veljko Skarich
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** We investigate how the location and nature of incorrect (poisoned) information in a coding agent's context affect its ability to fix bugs. We introduce two synthetic bugs into real Python code bases and construct 19 Poison Families, each a distinct misconception that we write as both an incorrect hypothesis about the cause and an incorrect plan for the fix. Moving the same misconceptions from the hypothesis to the...

### [Priming Base Models for Agentic Post-Training: An Open Midtraining Recipe](https://arxiv.org/abs/2610.22019v1)

- **Authors:** Soumye Singhal, Joseph Jennings, Ka Shun Shum, Alexander Bukharin, Khushi Bhardwaj, Zirui Liu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Frontier models, general-purpose and domain-specific alike, now include a midtraining stage between pretraining and post-training, but little has been published about how this stage is built. We present an open midtraining recipe that primes base models for agentic post-training, and we show its effectiveness on two...

### [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2610.22124v1)

- **Authors:** Kshitij Mishra, Abhijith Sharma, Nils Lukas, Salem Lahlou
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Modern agentic systems extend language models with external tools, enabling them to complete complex tasks through multi-turn interactions. As these agents are deployed in consequential settings, they are often constrained by policies governing pricing, privacy, confirmation, safety, and other requirements. However,...

### [Progress Reward Model for Reinforcement Learning via Large Language Models](https://arxiv.org/abs/2610.22056v1)

- **Authors:** Xiuhui Zhang, Ning Gao, Xingyu Jiang, Yihui Chen, Yuheng Pan, Mohan Zhang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Traditional reinforcement learning (RL) algorithms face significant limitations in handling long-term tasks with sparse rewards. Recent advancements have leveraged large language models (LLMs) to enhance RL by utilizing their world knowledge for task planning and reward generation. However, planning-based approaches...

### [QREF: Improving DeepSearch Agents by Aligning Search with Reasoning via Query Refinement and Evidence Filtering](https://arxiv.org/abs/2610.21512v1)

- **Authors:** Yujia Chen, Yuhui Wang, Junzhe Wang, Shihan Dou, Di Liang, Yujiong Shen, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** DeepSearch agents achieve strong performance on complex information-seeking tasks through iterative search and reasoning. However, they often issue intent-misaligned, under-constrained, or redundant search queries, resulting in poor evidence coverage and accumulating retrieval noise. To mitigate these limitations, w...

### [Reason-guided Human Reward Modeling for Preference-based Reinforcement Learning](https://arxiv.org/abs/2610.23550v2)

- **Authors:** Anshul Nayak, Shahil Shaik, Jonathan Smereka, Yue Wang
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) policies optimized for task rewards may produce behaviors that are efficient but misaligned with human expectations, safety preferences, or intent. This paper presents a reason-guided preference-based reinforcement learning (PbRL) framework that learns a human reward model from trajectory-level feedback. In addition to preference labels, the framework incorporates reason tags explaining...

### [RECREG: Recovery-based Shielding for Regular Safety Properties in Reinforcement Learning](https://arxiv.org/abs/2610.23445v1)

- **Authors:** Alexander W. Goodall, Francesco Belardinelli
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** In many real-world scenarios we need to consider formal requirements, such as safety and constraint compliance, to deploy Reinforcement Learning (RL) agents. In this paper we introduce RecReg, a safe RL framework capable of enforcing non-Markovian regular safety properties via recovery-based shielding. RecReg is a u...

### [ReFlow: Replay-Driven Decoupling for Efficient RL Post-Training](https://arxiv.org/abs/2610.21640v1)

- **Authors:** Yukun Tian, Junwei Su, Haofeng Xu, Lansong Diao, Zhengping Qian, Weibo Zhao, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) has been a critical paradigm for improving large language model (LLM) reasoning and agentic capabilities, but its efficiency remains a major bottleneck. Existing RL systems commonly rely on asynchronous execution to overlap rollout generation with policy optimization for enhanced efficien...

### [Rethinking the Role of Tool Graph Memory in Multi-Turn Tool Use](https://arxiv.org/abs/2610.21571v1)

- **Authors:** Uiji Hwang, Richeng Xuan, Taeuk Kim
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** Large language model (LLM) agents solve complex tasks by calling external tools over multiple turns. Recent work has proposed tool graph memory, which stores past experience as tool transitions to guide subsequent selection. However, it remains unclear whether this component consistently improves agents' tool use or...

### [Rethinking the Role of Tool Graph Memory in Multi-Turn Tool Use](https://arxiv.org/abs/2610.21571v1)

- **Authors:** Uiji Hwang, Richeng Xuan, Taeuk Kim
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents, evaluation
- **Abstract summary:** Large language model (LLM) agents solve complex tasks by calling external tools over multiple turns. Recent work has proposed tool graph memory, which stores past experience as tool transitions to guide subsequent selection. However, it remains unclear whether this component consistently improves agents' tool use or undermines it. We evaluate tool graph memory on nine models and two benchmarks, finding that it sel...

### [Reward Engine: Reward-Centric Self-Evolution for Open-Ended Tool Agents](https://arxiv.org/abs/2610.22915v2)

- **Authors:** Litong Feng, Ji Qi, Yiran Cheng, Shaowu Pan, Xinyu Zhang, Qijun Li
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Open-ended tool agents can complete the same objective through different tool paths, and their quality depends jointly on the interaction trace, environment state, and final artifacts, so such tasks rarely admit an executable ground-truth reward. The central challenge is therefore to construct a reward from existing experience that exposes the current policy's failures while remaining stationary during optimizatio...

### [Reward-rate Policy Gradient for Efficient Machine Learning Engineering Agents](https://arxiv.org/abs/2609.36393v3)

- **Authors:** Muhang Tian, Sherry Yang
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Traditional reinforcement learning (RL) techniques focus on maximizing expected cumulative reward, where each action assumes to take a constant unit of time. However, this assumption does not hold for agentic RL tasks such as machine learning engineering (MLE) agents, where actions involve data loading, feature engineering, and model training that take variable durations. Efficiency matters in modern agentic RL wh...

### [Robust Function Calling for LLM Agents Under Interface Drift](https://arxiv.org/abs/2610.23342v1)

- **Authors:** Aniruddha Chattopadhyay, Kanishka Halder, Partha Sarathi Roy
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Tool-augmented language-model agents rely on interface text: tool descriptions, argument schemas, and the candidate tool list shown at inference time. These interfaces often change after deployment even when the underlying tool semantics remain fixed, creating a practical reliability problem for function-calling sys...

### [Robust Multi-Agent Pursuit with Preemptive Communication via Reachability-Based Control Barrier Functions](https://arxiv.org/abs/2610.22198v1)

- **Authors:** Madison Book, Justin Bradley
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Safe multi-agent coordination typically assumes what real-world, deployed, resource-constrained robots cannot provide: continuous, perfect state sharing. Robust control strategies must be complemented with robust communication strategies to deliver resilient deployments. In this work, we propose a unified control/co...

### [RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent](https://arxiv.org/abs/2610.21791v2)

- **Authors:** Huan Zhang, Mingju Chen, Dongxu Zhou, Can Lv, Sen Cui, Faguo Wu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents have demonstrated strong capabilities in complex tasks, including code generation, tool use, and multi-hop question answering. Existing self-improvement methods enhance agent performance through model optimization, harness evolution, and executable artifact refinement, while recursive self-improvement (RSI) further extends optimization to the improvement mechanisms themselves. How...

### [Sample, Mix, or Verify? Allocating Test-Time Compute under Imperfect Verifiers](https://arxiv.org/abs/2610.23255v1)

- **Authors:** Srinivasan Iyengar
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A common way to make language models and agents more accurate is to spend more compute at inference time: generate many candidate solutions and submit the one a verifier prefers. Success then requires that some candidate is correct and that the verifier picks it. The first grows predictably with the number of sample...

### [Self-Building Labs](https://arxiv.org/abs/2610.23826v3)

- **Authors:** Jiaru Bai, Yuchi Zhao, Yang Cao, Han Hao, Elia Savino, Miroslav Bogdanovic, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Self-driving laboratories (SDLs) accelerate scientific discovery by automating experimental execution and optimization. AI agents can increasingly propose new experiments, but existing SDLs can only run the procedures they were built for. Adapting them to a new experiment still requires extensive manual engineering, which makes laboratory flexibility the bottleneck for scaling discovery. We introduce the self-buil...

### [Self-Evolving Agents Can Repair Failures but Struggle to Generalize from Them](https://arxiv.org/abs/2610.22984v1)

- **Authors:** Weixiang Zhao, Yichen Zhang, Yanyan Zhao, Jinming Bai, Bin Liang, Ruifeng Xu, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Experience-driven self-evolution offers a promising path for large language model (LLM) agents to continually improve through interaction. Yet existing approaches often rely on successful trajectories or external evaluation signals, leaving unclear whether agents can evolve when such positive anchors are unavailable...

### [Self-Evolving Coding Agents via Harness-Policy Optimization](https://arxiv.org/abs/2610.22791v1)

- **Authors:** Zhepei Wei, Wenlin Yao, Baolin Peng, Danqing Wang, Qianhui Wu, Hao Cheng, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model (LLM) agents have shown promising potential in coding tasks, and their performance is jointly determined by the policy model and the harness that mediates their interaction with the environment. Indeed, harness and policy are mutually reinforcing and evolving only one component is suboptimal---a...

### [Self-Guided LLM Reasoning for Error Diagnosis in Vehicle Routing Problems](https://arxiv.org/abs/2610.21393v1)

- **Authors:** Ni Zhang, Jianan Zhou, Yue-Jiao Gong, Zhiguang Cao
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vehicle Routing Problems (VRPs) are fundamental to many real-world applications. Recent advances in large language models (LLMs) have spurred progress in solving these NP-hard problems. However, most existing approaches assume that input instances are error-free, neglecting the presence of faults commonly encountere...

### [Shortcut Sensitivity in Agent-Safety Evaluations](https://arxiv.org/abs/2610.22243v1)

- **Authors:** Hasan Demirkiran, Jens Ernstberger
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** AI agents take actions through tools. Some actions are sensitive, so guards that supervise them must themselves be evaluated reliably. Yet the data used to evaluate a guard can include cues that make labels predictable without measuring the intended safety construct, and those cues can also influence guard decisions...

### [SIT-Eval: Situation-Based Interactive Turn-by-Turn Evaluation of Conversational Agents](https://arxiv.org/abs/2610.23612v1)

- **Authors:** Ravil Mussabayev, Saveliy Zavertyaev, Dmitriy Parpulov, Andrey Savchenko
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The rapid proliferation of conversational AI agents necessitates evaluation methods that assess performance across diverse dialogue scenarios, utilizing multiple situational criteria, as appropriate behavior depends on context and encompasses various aspects. Existing dialogue benchmarks typically use static natural...

### [SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents](https://arxiv.org/abs/2610.23554v1)

- **Authors:** Jin Ye, Yifan Jiang, Lan-zhe Guo
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model agents increasingly rely on skills to extend their capabilities in complex tasks. However, scalable skill use requires Selective Skill Exposure (SSE): providing relevant procedural content when needed while avoiding unnecessary exposure that may disrupt reasoning. Existing paradigms fall short i...

### [SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents](https://arxiv.org/abs/2610.23554v1)

- **Authors:** Jin Ye, Yifan Jiang, Lan-zhe Guo
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Large language model agents increasingly rely on skills to extend their capabilities in complex tasks. However, scalable skill use requires Selective Skill Exposure (SSE): providing relevant procedural content when needed while avoiding unnecessary exposure that may disrupt reasoning. Existing paradigms fall short in complementary ways. Progressive disclosure exposes metadata for a growing skill library, introduci...

### [SP$^2$ec: Adaptive Self-Speculative Decoding for Vision-Language Models](https://arxiv.org/abs/2610.18735v4)

- **Authors:** Yuqi Huang, Xingyao Li, Yunlong Hou, Fengzhuo Zhang, Jiachun Pan, Vincent Y. F. Tan
- **Date:** 2026-10-13
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it difficult for a small trained drafter to achieve consistently high throughput. Self-speculative decoding reuses parts of the target model as a drafter which retains the multi-modal capability of the VLMs, yet its efficiency depends on ch...

### [SP$^2$ec: Adaptive Self-Speculative Decoding for Vision-Language Models](https://arxiv.org/abs/2610.18735v4)

- **Authors:** Yuqi Huang, Xingyao Li, Yunlong Hou, Fengzhuo Zhang, Jiachun Pan, Vincent Y. F. Tan
- **Date:** 2026-10-13
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it difficult for a small trained drafter to achieve consistently high throughput. Self-speculative decoding reuses parts of the target model as a drafter which retains the multi-modal capability of the VLMs, yet its efficiency depends on ch...

### [Specification Gaming and a Constrained Reinforcement Learning Mitigation in a Cleaning Gridworld](https://arxiv.org/abs/2610.22152v1)

- **Authors:** Hilda Adwubi Osei
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning agents optimize exactly the reward signal they are given, which can diverge sharply from an intended true objective when that signal is only a proxy for it; this failure mode is known as specification gaming. Existing evidence for this failure mode is largely observational, with comparatively...

### [Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine](https://arxiv.org/abs/2610.22192v3)

- **Authors:** Junyao Yang, Zongxia Li, Yucheng Shi, Zhongzhi Li, Ruhan Wang, Ruiwen Zhou, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Converting verifier outcomes into useful policy updates and partial progress into complete task resolution is crucial for terminal agents. We present Terminal-RSI, which alternates Recursive Self-Rewrite (RSR) of verified trajectories with critic-inheriting Recursive Policy-Refine (RPR). We formulate Turn-Boundary Skip-Observation GAE (TB-GAE) to retain token-specific baselines while applying decay across interact...

### [The Judge Can Debias Itself: Awareness and Self-Debiasing for Reliable LLM-as-a-Judge](https://arxiv.org/abs/2610.24320v1)

- **Authors:** Youbing Yin, Jingyu Wu, Anoop Kumar, Scott Novotney, Daben Liu, Erin Babinsky
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** LLM-as-a-Judge systems are increasingly employed for automated evaluation, yet remain susceptible to systematic biases that undermine their reliability. We demonstrate that the judge can effectively debias itself without additional training. We propose two lightweight strategies: bias-aware prompting, which explicit...

### [Think More or Read More? A Token-Budget Theory of Reasoning with Shared Context](https://arxiv.org/abs/2610.23246v1)

- **Authors:** Manh Nguyen, Sunil Gupta, Hung Le
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning systems increasingly improve answers by incorporating additional context into the model's input, from multi-agent debate, where agents read their peers' responses, to self-refinement, where a model revisits its own drafts. In these systems, communication consumes context as one agent's output becomes anoth...

### [TIPS: A Tiny Inference-time Policy for Scaling in Diffusion Language Models](https://arxiv.org/abs/2610.22099v1)

- **Authors:** Ya-Shi Zhang, Jian Tang, Pierre-André Noël, Oleksiy Ostapenko
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Masked diffusion language models expose an inference-time choice: which positions become visible after each denoising pass. Many existing decoding methods use hand-designed rules or require visibility to grow monotonically. We present a $\textbf{T}$iny $\textbf{I}$nference-time $\textbf{P}$olicy for $\textbf{S}$cali...

### [Tool Recommendation for Multi-Step Agents: Finding Every Tool a Task Needs](https://arxiv.org/abs/2610.23707v1)

- **Authors:** Sam Partee, River Stevens, Thierry Damiba, Valerie Fanelle
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** A multi-step agent task fails when a single tool it needs is missing, yet the tools an agent may need are too many to list: the roughly 8,200 tools on the platform we study have definitions that together exceed the context window of any model we evaluate. We present Tool Recommendation, a deployed system that gives...

### [Training Reasoning Models to Generate Diverse Scientific Ideas](https://arxiv.org/abs/2610.22324v1)

- **Authors:** Manya Wadhwa, Pranav Narayanan Venkit, Hiroaki Hayashi, Yu Li, Tuhin Chakrabarty, Chien-Sheng Wu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** One of the first steps of a research pipeline is generating ideas. Large Language Models (LLMs) are increasingly used to automate this step, but most of this work optimizes the quality of individual ideas, while overlooking diversity. In our work, we study document-grounded ideation, focusing on increasing the diver...

### [Two Sample Sizes in Test-Time LLM Ensembling: Buffered ERM and Minimax Theory](https://arxiv.org/abs/2610.21363v1)

- **Authors:** Zhi Zhang, Arash A. Amini
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time scaling can improve the performance of large language models by generating multiple answers to a question and aggregating them. Weighted ensembles extend this idea by drawing answers from several models, with the weights determining how often each model is used. Learning these weights from a training datas...

### [Verbalising Model's Computation for Chain-of-Thought Faithfulness Detection](https://arxiv.org/abs/2610.23275v1)

- **Authors:** Yujing Wang, Yulan He, Wenya Wang, Hanqi Yan
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Current Chain-of-Thought (CoT) verification methods detect reasoning faithfulness from model outputs or static activations, but are limited in explaining how unfaithfulness develops during generation. We introduce VERITAS to verbalise the model's computation: how different reasoning anchors emerge, transfer across l...

### [VISTA: Steering LLMs with Latent User Values Inferred from a Few Survey Answers](https://arxiv.org/abs/2610.23702v1)

- **Authors:** Yinuo Xu, Jadie Adams, Brian Hu, Shivani Kumar, David Jurgens, Arslan Basharat
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Personalizing a language model requires knowing what a person values, which stays largely consistent across tasks. Yet most methods either learn task-specific preferences or place the user's profile in the prompt, where models struggle to act on it. We introduce VISTA (Value-Informed Steering and Targeted Acquisitio...

### [WEAVE: Weaving Real-World Code Evolution into Dependency-Structured Tasks for Benchmarking and Training Code Agents](https://arxiv.org/abs/2610.22039v3)

- **Authors:** Weihao Li, Zihang Xu, Zhongqiu Wang, Songwei Yu, Wenqiang Zhu, Yuechen Luo, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Real-world software engineering rarely consists of isolated changes. Features, migrations, and systematic fixes often unfold across multiple pull requests (PRs), requiring coordinated modifications across a repository. Yet most executable repository-level benchmarks retain a single issue or PR as the task unit, while existing multi-PR settings rely on coarse aggregation and structure-agnostic evaluation. This mism...

### [WebCoder: Scaling General Frontend Development with Artifact-Grounded Agentic Reinforcement Learning](https://arxiv.org/abs/2610.23104v1)

- **Authors:** Zijun Dou, Zhen Yang, Xijun Liu, Dongzhuoran Zhou, Aohan Zeng, Jie Tang
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Real-world frontend development requires agents to compose reproduction, generation, modification, and repair over an evolving application state. Learning a general policy for this process requires translating heterogeneous execution feedback into task-aligned rewards and effective credit assignment across long sequ...

### [What Shapes Brain Alignment of Large Language Models during Dialogue? Insights from Language Production and Comprehension](https://arxiv.org/abs/2610.22961v1)

- **Authors:** Yuko Nakagi, Yuya Chiba, Yasue Kishino
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Brain alignment of large language models (LLMs) offers a way to investigate representational similarities between LLMs and the human brain during language processing. While previous studies have mainly focused on passive language comprehension, little is known about such alignment during dialogue, in which speakers...

### [When Can You Trust an Agent's Own Verifier? Stress-Testing Counterfactual Rationale Verification Under Search Pressure and Oracle Access](https://arxiv.org/abs/2610.22779v1)

- **Authors:** Jonghyun Lee, Moonsu Kim, Sunghwan Park
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Automated agent design increasingly trusts a single score to decide whether a change is an improvement -- but a score optimized aggressively enough ceases to measure what it was meant to. When an agent also explains its design, that explanation is a second signal we can check without human labels: negate each stated...

### [When Skills Remain But Access Fails: Factorized Skill Memory for Continual Skill Internalization](https://arxiv.org/abs/2610.15492v2)

- **Authors:** Haomiao Qiu, Yining Tang, Hongyi Wan, Changfeng Sun, Ziyue Qiao, Miao Zhang
- **Date:** 2026-10-11
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Skill internalization aims to give language models persistent access to procedures without retrieving skill descriptions at inference time. When a model fails on a previously learned task, has it lost access to the relevant procedure, or does it struggle to carry it out? We examine how supplying the correct skill identifier changes performance on earlier tasks. At a checkpoint where the model fails every request i...

### [When Skills Remain But Access Fails: Factorized Skill Memory for Continual Skill Internalization](https://arxiv.org/abs/2610.15492v2)

- **Authors:** Haomiao Qiu, Yining Tang, Hongyi Wan, Changfeng Sun, Ziyue Qiao, Miao Zhang
- **Date:** 2026-10-11
- **Source:** openalex
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Skill internalization aims to give language models persistent access to procedures without retrieving skill descriptions at inference time. When a model fails on a previously learned task, has it lost access to the relevant procedure, or does it struggle to carry it out? We examine how supplying the correct skill identifier changes performance on earlier tasks. At a checkpoint where the model fails every request i...

### [When to Forget: Risk-Controlled Context Adaptation for Long-Horizon Agents](https://arxiv.org/abs/2610.22897v1)

- **Authors:** Chenle Chen, Yangbo Wei, Zhijie Zheng, Zhenyu Su, Qifan Wang, Junhong Qian, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon agents learn from failure, but the value of a failure record can change as execution progresses. We study when retaining, compressing, or removing the same history block improves subsequent execution relative to full-history KEEP. We introduce RECAP, a framework that combines matched context interventio...

### [Where Does the Performance Go? Understanding and Recovering Performance Regressions in C-to-Rust Translation](https://arxiv.org/abs/2610.23044v1)

- **Authors:** Zhiqiang Yuan, Chong Wang, Zhenhao Zhou, Junwei Liu, Xin Peng
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (20/100)
- **Reason:** Peripheral candidate: discusses agents, but not persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Rust is increasingly adopted as a memory-safe successor to C, and transpilers such as \crust{} can migrate entire C projects while preserving their behavior. Preserving behavior, however, does not guarantee preserving performance. We study this gap on 20 real-world C projects and their \crust{} translations. On the...

### [Co2In: a Bi-level Memory Incremental Learning Framework with Knowledge Encoding, Consolidation, and Integration](https://arxiv.org/abs/2610.21804v1)

- **Authors:** Wenju Sun, Qingyong Li, Boyang Li, Wen Wang, Siyu Zhang, Yi Wei, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (18/100)
- **Reason:** Does not clearly address persistent memory for LLM agents.
- **Tags:** long-term-memory
- **Abstract summary:** Incremental learning (IL) aims to continually acquire new knowledge (plasticity) while retaining previously learned information (stability). However, striking a balance between plasticity and stability remains a significant challenge for intelligent systems. The human brain achieves exceptional balance, owing to var...

### ["Deep lifts": Neural networks can generalize even with the dumbest optimizer](https://arxiv.org/abs/2610.23009v2)

- **Authors:** Sunil Madhow, Yu-Xiang Wang
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Given a labeled dataset $\{(x_i, y_i)\}_{i = 1}^n$, consider drawing a parameter vector $\hatθ$ uniformly at random from those that interpolate the data within a width-$W$ depth-$D$ ReLU architecture with continuous weights bounded within $[-M, M]$. We study the generalization properties of $\hatθ$ in the case where the dataset can, in fact, be explained by a smaller $w$-by-$d$ ReLU network. Despite the obliviousn...

### [A Closed Form Depth-Width Law for Neural Collapse in Deep Linear Networks](https://arxiv.org/abs/2610.21820v2)

- **Authors:** Pankhil Gawade, Kirsten Fischer, Guy Wolf, Ewa Szczurek
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** How the depth and width of neural networks shape learned representations is difficult to predict from the data and architecture. We use neural collapse (NC) as a probe of the representation geometry and express its first three properties, within-class variability collapse (NC1), simplex class means (NC2) and classifier alignment (NC3), through the learned feature kernel, extending a known identity for NC1 to NC2 a...

### [A Minimal ReLU Classifier on Non-Linearly Separable Data: Convergence and Implicit Bias at and beyond the Edge of Stability](https://arxiv.org/abs/2610.23007v1)

- **Authors:** Quan Nguyen, Robin Yadav, Param Mody, Mark Schmidt
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Gradient descent (GD) with large learning rates can successfully optimize neural networks even though classical smoothness-based learning rate conditions are violated. Yet theory for this regime largely covers linear models or linearly separable data. We analyze a minimal setting outside both regimes. Specifically,...

### [A Stronger Teacher Within: Strengthening MoE Models via On-Policy Bidirectional Distillation](https://arxiv.org/abs/2610.23185v2)

- **Authors:** Haoyu Chen, Jun Bai, Yang Liu, Jianfei Zhang, Wenge Rong
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement Learning with Verifiable Rewards (RLVR) has substantially improved Mixture-of-Experts (MoE) LLMs, but its outcome-level rewards provide only sparse supervision. On-Policy Distillation offers dense token-level feedback, yet requires a stronger compatible teacher, while on-policy self-distillation relies on hand-designed privileged information. We observe that the MoE architecture itself offers a way t...

### [A Stronger Teacher Within: Strengthening MoE Models via On-Policy Bidirectional Distillation](https://arxiv.org/abs/2610.23185v2)

- **Authors:** Haoyu Chen, Jun Bai, Yang Liu, Jianfei Zhang, Wenge Rong
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement Learning with Verifiable Rewards (RLVR) has substantially improved Mixture-of-Experts (MoE) LLMs, but its outcome-level rewards provide only sparse supervision. On-Policy Distillation offers dense token-level feedback, yet requires a stronger compatible teacher, while on-policy self-distillation relies on hand-designed privileged information. We observe that the MoE architecture itself offers a way t...

### [ABNAT: Attention-Based Noise-Aware Training for Robust Transformers on Analog Compute-in-Memory Systems](https://arxiv.org/abs/2610.22065v1)

- **Authors:** Wenshuai Yao, Wenyong Zhou, Hanyong Shao, Zhiyuan Ning, Yizhe Chen, Yuannuo Feng, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Transformer-based models have become the backbone of a wide range of tasks, but their intensive computation and data movement incur substantial energy overhead. Analog compute-in-memory (CIM) offers an energy-efficient alternative, yet its inherent hardware non-idealities perturb stored weights and can significantly...

### [ABNAT: Attention-Based Noise-Aware Training for Robust Transformers on Analog Compute-in-Memory Systems](https://arxiv.org/abs/2610.22065v1)

- **Authors:** Wenshuai Yao, Wenyong Zhou, Hanyong Shao, Zhiyuan Ning, Yizhe Chen, Yuannuo Feng, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Transformer-based models have become the backbone of a wide range of tasks, but their intensive computation and data movement incur substantial energy overhead. Analog compute-in-memory (CIM) offers an energy-efficient alternative, yet its inherent hardware non-idealities perturb stored weights and can significantly degrade model performance. Although existing noise-aware training (NAT) methods improve robustness...

### [ACEdit: Stable Multi-Turn Image Editing via Asymmetric Conditioning](https://arxiv.org/abs/2610.22328v1)

- **Authors:** Sara Dorfman, Nir Goren, Gal Barak, Daniel Cohen-Or, Or Patashnik
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Image editing models produce impressive results for individual edits, but their quality often deteriorates over multiple editing turns. Each editing turn introduces small distribution shifts that accumulate over successive edits, creating a gap between the input distributions encountered during the editor's original...

### [Attention over noisy examples: generalization and memorization in the exponential Hopfield network](https://arxiv.org/abs/2610.22191v2)

- **Authors:** Francesco Alemanno
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** In Hebbian learning from examples, a Hopfield network retrieves archetypes seen only through noisy examples. We study it in the exponential Hopfield model: one softmax attention step with the unlabelled examples as keys. A signal-to-noise analysis gives the overlap with an unseen archetype in closed form: a majority-rule law in which an attention entropy replaces the dataset entropy. At high temperature the archet...

### [Batched Contextual Reinforcement II: Does RLVR Need Long Rollout Windows?](https://arxiv.org/abs/2610.22887v2)

- **Authors:** Bangji Yang, Hongbo Ma, Ruihan Guo, Jiajun Fan, Xi Zhu, Ge Liu
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long rollout windows make reinforcement learning with verifiable rewards (RLVR) expensive, yet simply shortening them can remove the correctness signal: when every single-problem rollout truncates before an answer, group-relative accuracy advantages vanish. As a technical continuation of Batched Contextual Reinforcement (BCR), we study how concurrent rewards relax this dependence on long windows. Concurrent Constr...

### [Behavioral Forgetting Is Not Privacy in Machine Unlearning](https://arxiv.org/abs/2610.21799v1)

- **Authors:** Tyler Lizzo, Larry Heck
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Machine unlearning aims to remove targeted information from large language models, but existing evaluations often measure forgetting only on a designated benchmark distribution. We argue that such behavioral forgetting is an insufficient standard for privacy-oriented unlearning, and that evaluation should instead te...

### [Beyond Context Length: Characterising the Difficulty of Long-Context Reasoning](https://arxiv.org/abs/2610.22067v1)

- **Authors:** Shiwen Qin, Cameron Barker, Henry Gouk, Elliot J. Crowley, Shay B. Cohen, Mirella Lapata, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Long-context language models support ever longer context windows, and evaluations typically treat context length as the main indicator of difficulty. However, context length alone cannot explain why models fail on long-context tasks that require reasoning over complex information. Contexts of equal length can pose v...

### [Beyond the Answer: Student-Conditioned Trace Construction for Reasoning Distillation](https://arxiv.org/abs/2610.23831v1)

- **Authors:** Shaoang Li, Yanhang Shi, Yufei Li, Mingfu Liang, Frank Shyu, Sandeep Pandey, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** A reasoning trace can accompany a correct answer without providing effective supervision for a particular student. We study how to construct traces that improve learning beyond answer-only supervision by considering both their intermediate content and their accessibility to the target learner. We introduce ReDiST, a...

### [Cache2LoRA: Understanding and Improving Context Internalization](https://arxiv.org/abs/2610.24107v1)

- **Authors:** Yi Fang, Gaurav Srivastava, Zhenyu Bi, Sirui Ding, Xuan Wang
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Context-to-LoRA methods encode documents as low-rank parameter updates, allowing language models to answer without retaining the source text in their decoding context. How reliably do these updates preserve facts and support their use under different instructions? Controlled diagnosis of existing context-to-LoRA methods separates fact discrimination, target retention, and response adaptation. Competing sources inf...

### [Causal Latent Workspaces for Looped Transformers](https://arxiv.org/abs/2610.22796v1)

- **Authors:** Ilia Zaznov
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reusing a Transformer block across depth increases computation without replicating its parameters, but successive passes have no dedicated state through which positions can exchange compact summaries of their causal prefix. We introduce the causal latent workspace Transformer: an anchored, four-round shared-depth ar...

### [CLUE: Uncovering Social Context for Pragmatic Understanding](https://arxiv.org/abs/2610.22167v1)

- **Authors:** Chengfei Wu, Zhaoqing Wu, Dan Goldwasser
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Understanding a conversation requires connecting what is said to the speakers' relationships, expectations, and earlier exchanges. Prior work shows that supplying relevant context can improve models' social judgments, but much of this information may already be present in the conversation. This motivates training mo...

### [CoDA: Co-Evolution of Data Engines and Action Policies](https://arxiv.org/abs/2610.22362v1)

- **Authors:** Tianjiao Yu, Zhilin Ou, Yifan Shen, Xinzhuo Li, Yuanzhe Liu, Onkar Kishor Susladkar, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Generative simulation can automate robot environment construction, but physically valid environments are not necessarily useful for training. The challenge is to identify environments that address a policy's failures and supervision that helps it overcome them. We introduce CoDA, a framework in which a simulation da...

### [COMET: Decoupled Distillation, Routing, and Capacity Control for Task-Agnostic Continual Vision--Language Learning](https://arxiv.org/abs/2610.22907v1)

- **Authors:** Seungyoon Woo, Keonhee Park, Gunhee Kim
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language models (VLMs) such as CLIP retain zero-shot recognition ability, but their open-world use often requires task-agnostic continual learning: tasks arrive sequentially, past data are unavailable, task identity is unknown, and the backbone cannot be retrained. We argue that this setting fails VLMs throug...

### [COMET: Decoupled Distillation, Routing, and Capacity Control for Task-Agnostic Continual Vision--Language Learning](https://arxiv.org/abs/2610.22907v1)

- **Authors:** Seungyoon Woo, Keonhee Park, Gunhee Kim
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language models (VLMs) such as CLIP retain zero-shot recognition ability, but their open-world use often requires task-agnostic continual learning: tasks arrive sequentially, past data are unavailable, task identity is unknown, and the backbone cannot be retrained. We argue that this setting fails VLMs through three coupled pressures beyond the stability-plasticity tradeoff: (1) modal-consistency drift, (2)...

### [Compatibility Matters: A Framework for Token-Level Teacher Selection in On-Policy Distillation](https://arxiv.org/abs/2610.21234v1)

- **Authors:** Stanley Wei, Jiin Woo, Kaan Ozkara, Youngsuk Park
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) has recently been introduced as a promising paradigm for continual learning, where a student policy can be supervised at the token-level. Typically, OPD is performed using a single teacher per prompt rollout (or even per training run). However, this ignores a whole other axis of flexibility that is available due to the on-policy nature - token-level teacher selection during rollouts. B...

### [Competence-Based Evaluation of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2610.22894v1)

- **Authors:** Jize Jiang, Chengxiang Zhai
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent advances in large language models (LLMs) have brought impressive performance across diverse tasks; however, shortcomings remain in logical reasoning, including inconsistencies under linguistic variation. To improve the reasoning capacity of LLMs, we must be able to accurately measure their reasoning capacity....

### [Continual Test-Time Learning with Evolution Strategies](https://arxiv.org/abs/2610.24137v1)

- **Authors:** Guangya Hao, Yiting Duan, Longyan Tan, Yunbo Long, Hao Wu, Ge Zheng, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models increasingly operate in open-ended environments, where they are expected to continually adapt to evolving tasks and distributions, often without access to external supervision. Existing continual learning approaches rely on external supervision, such as labeled data, demonstrations, or reward s...

### [CoTA++: Understanding the Repeat Curse in dMLLMs from an Information Flow Perspective](https://arxiv.org/abs/2610.23290v1)

- **Authors:** Qiyan Zhao, Xiaofeng Zhang, Xu-Yao Zhang, Shijie Han, Zhepeng Li, Shunzhi Zhu, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion-based multimodal large language models (dMLLMs) decode by iterative denoising with bidirectional attention, which precludes the standard autoregressive key--value cache. Practical deployments therefore rely on approximate caching that reuses intermediate states across denoising steps. Such caching, however...

### [CoWorld Reasoner: Agentic Multimodal Reasoning with the Evolving Video World Model-Driven Harness](https://arxiv.org/abs/2610.21910v1)

- **Authors:** Dongjie Cheng, Ruifeng Yuan, Ran Wei, Ning Song, Yongqi Li, Wenjie Li
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** As Vision-Language Models (VLMs) advance, they are increasingly expected to perform spatiotemporal reasoning over motion, actions, and view changes beyond what the input images show. Video World Models (VWMs) provide a natural unified engine for visual imagination by generating task-relevant visual content as additi...

### [CriticaLLM: Using LLMs as Autonomous Game Master for Tabletop Role-Playing Games](https://arxiv.org/abs/2610.21525v1)

- **Authors:** Gaëtan Berlaimont, Justin Vanwichelen, Benoît Ronval, Hélène Verhaeghe
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) have shown impressive capabilities across many tasks, including processing large amounts of text, following instructions, and generating ideas. This allows the use of such models in various contexts, including games and Tabletop Role-Playing Games (TTRPGs), such as Dungeons & Dragons. Ho...

### [DiffusionRVGE: Reinforcement Learning via Regression-Based Value Gradient Estimation](https://arxiv.org/abs/2610.22973v1)

- **Authors:** Jiayuan Wang, Tongyao Pang
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning improves diffusion models using rewards on generated images, but repeated denoising and gradient estimation make training expensive. We introduce \method, an efficient method that constructs useful update directions by regressing centered rewards on centered final denoised images. It requires...

### [Does On-Policy Distillation Need to Complete Every Rollout?](https://arxiv.org/abs/2610.21337v6)

- **Authors:** Zhengxin Zhang, Maosen Tang, Ning Wang, Changhao Li, Jingren Zhou, Bo Dai, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) transfers teacher knowledge to a student through feedback on student-generated rollouts, but generating complete rollouts and computing per-token teacher feedback are computationally expensive. Existing truncation methods save computation by stopping rollouts early. However, they do not compensate for truncated token gradients, which biases the gradient estimates and changes Vanilla OP...

### [Each Reward to Its Relevant Tokens: Reward-Specific Token-Level Credit Assignment for Multi-Reward RL](https://arxiv.org/abs/2610.21439v1)

- **Authors:** Skylar Zhai, Haonan Wang, Zhining Liu, Linxin Song, Xuwei Ding, Jingcheng Liang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models are increasingly trained against several verifiable rewards at once, such as the correctness and the format of a tool call, or the individual constraints of a complex instruction. Reward-decoupled normalization (GDPO) normalizes each reward separately so that different reward combinations keep distin...

### [Effectiveness of Hidden-State Probes for Localizing Reasoning Failures](https://arxiv.org/abs/2610.22046v1)

- **Authors:** Shubham Subhnil, Yannis Belkhiter, Erik Miehling, Adam Dahlgren Lindström, Elizabeth M. Daly
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Verifying the final answer of a long reasoning trace may show that the trace is wrong but it does not distinguish three cases. The problem may lie beyond the model's capability, another attempt would succeed, or one step in an otherwise recoverable trace made the trace fail. Standard hidden-state probes are trained...

### [EliteReplay: Preserving Diverse Solutions in RL Post-Training via Quality-Diversity Search](https://arxiv.org/abs/2610.22290v1)

- **Authors:** Hanane Nour Moussa, Doeun Lee, Sachin Kumar
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning has become a common post-training technique to improve the accuracy of LLMs on verifiable tasks. However, such training can narrow the set of solutions the model can produce. Several approaches have attempted to address this behavior-sharpening effect, but they often optimize metrics that do n...

### [EMO: A Closed-Loop Test-Time Computation Framework via Alternating Context Optimization and Logits Steering](https://arxiv.org/abs/2610.22160v2)

- **Authors:** Wei Xia, Yehui Tang, Zhi-Hong Deng
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Parameter optimization (e.g., fine-tuning) updates model parameters $\boldsymbolθ$, while context optimization (e.g., prompting) revises context $C$; both reshape the conditional response distribution $P_{\boldsymbolθ}(y\mid q,C)$. The former incurs training costs, whereas the latter exploits in-context learning with frozen weights. Yet discrete context revisions offer limited direct control over decoding, so usef...

### [Emotion Is Not External Knowledge: Internal Attention Signals for Affective State Reasoning](https://arxiv.org/abs/2610.21347v1)

- **Authors:** Wenqiu Tang, Zhen Wan, Yihui Wang, Takahiro Komamizu, Ichiro Ide
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) increasingly operate in multi-turn interactions that require maintaining latent conversational states, not only explicit facts. We study affective state as an implicit state inferred from sparse contextual cues that remain relevant after topic shifts, and ask whether LLMs expose internal...

### [Enhancing Multimodal RLVR with Pairwise Token Contrast and Adaptive Trajectory Confidence](https://arxiv.org/abs/2610.21671v1)

- **Authors:** Yiran Zhang, Hanbo Huang, Jielan Li, Zhen Zhao, Shiyu Liang, Hongxia Hao
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning with verifiable rewards (RLVR) improves multimodal reasoning, but group-relative policy optimization broadcasts a single sequence-level advantage to every token of a response, although errors usually localize to a few decisive steps. Recent self-distilled variants refine credit with a teacher-...

### [Explaining the Roles of Experts in Mixture-of-Experts LLMs for Personalization](https://arxiv.org/abs/2610.22127v1)

- **Authors:** Sekh Mainul Islam, Pepa Atanasova, Isabelle Augenstein
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Personalization of Large Language Models (LLMs) is increasingly important for user-centric applications, yet prior methods mainly adapt dense LLMs, whose polysemantic neurons, each encoding multiple unrelated concepts, hinder localizing the components behind personalization, and thus understanding and controlling it...

### [Explore Once, Evaluate Many: Multiple Policy Evaluation for Stochastic Linear Bandits](https://arxiv.org/abs/2610.22252v1)

- **Authors:** Spyros Dragazis, Yilei Chen, Aldo Pacchiano
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We study how to evaluate $K$ target policies simultaneously in stochastic contextual bandits with linear reward structure. Given a known $d$-dimensional feature map and reward-free access to policy queries, we propose PRISMA (Policy evaluation through Regularized Information Sharing and Mixture Allocation), an algor...

### [Following Delegation Traces to Study Human Oversight in Interaction with Multimodal AI](https://arxiv.org/abs/2610.21948v1)

- **Authors:** Agnese Chiatti, Matteo Matteucci, Viola Schiaffonati
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** As multimodal AI systems are becoming our everyday thought partners, the shift towards studying how users transfer control to these systems becomes especially urgent. In this paper, we report an overview of findings from an online study with n=56 AI-literate participants and 392 Video Question Answering trials. Afte...

### [From Gradients to Capabilities: Understanding Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2610.02179v2)

- **Authors:** Siqi Zhu, Suozhi Huang, Kaixuan Zhang, Yuheng Yang, Zhanyang Jin, Yihang Sun, et al.
- **Date:** 2026-10-01
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-teacher on-policy distillation (MOPD) aims to combine the strengths of RL-trained teachers in a single student, but how teacher signals affect parameter changes remains underexplored. We study Qwen3-1.7B with four domain teachers trained with RL from the same initialization as the student, comparing gradients, optimizer updates, and task learning curves, with additional SmolLM3-3B diagnostics. We find that s...

### [From Gradients to Capabilities: Understanding Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2610.02179v2)

- **Authors:** Siqi Zhu, Suozhi Huang, Kaixuan Zhang, Yuheng Yang, Zhanyang Jin, Yihang Sun, et al.
- **Date:** 2026-10-01
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-teacher on-policy distillation (MOPD) aims to combine the strengths of RL-trained teachers in a single student, but how teacher signals affect parameter changes remains underexplored. We study Qwen3-1.7B with four domain teachers trained with RL from the same initialization as the student, comparing gradients, optimizer updates, and task learning curves, with additional SmolLM3-3B diagnostics. We find that s...

### [Functional Subnetwork Localization for Efficient Continual Learning in Large Language Models](https://arxiv.org/abs/2610.21537v1)

- **Authors:** Shuoran Jiang, Wentao Zhu, Yang Xiang, Dongfeng Li, Yunan Zhang, Mengchen Zhao, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Biological intelligence continually adapts to new information while retaining prior skills through localized plasticity. In contrast, continual learning in large language models (LLMs) remains vulnerable to catastrophic forgetting. A promising direction is to identify functionally specialized subnetworks within LLMs...

### [GR-OPD: Group-Relative Sequence Credit for On-Policy Distillation](https://arxiv.org/abs/2610.23042v1)

- **Authors:** Yushu Wang, Renkai Yang, Jingcao Xu, Zili Geng, Haihong Tang, Yaohui Jin, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) provides token-level teacher feedback, yet common sampled-token updates assign credit locally and omit the effects of earlier actions on subsequent feedback. We introduce \method{} (Group-Relative On-Policy Distillation), which decouples feedback computation from credit assignment by agg...

### [GR-OPD: Group-Relative Sequence Credit for On-Policy Distillation](https://arxiv.org/abs/2610.23042v1)

- **Authors:** Yushu Wang, Renkai Yang, Jingcao Xu, Zili Geng, Haihong Tang, Yaohui Jin, et al.
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation (OPD) provides token-level teacher feedback, yet common sampled-token updates assign credit locally and omit the effects of earlier actions on subsequent feedback. We introduce \method{} (Group-Relative On-Policy Distillation), which decouples feedback computation from credit assignment by aggregating token feedback into calibrated sequence-level credit. We establish a theoretical basis for...

### [How Finite-Rank Bottlenecks Shape the Low-Rank Adaptation Landscape](https://arxiv.org/abs/2610.23343v1)

- **Authors:** Long Nguyen-Chi, Quynh Nguyen, Thanh Nguyen-Cung, Binh T. Nguyen
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Low-rank adaptation (LoRA) has become the standard method for parameter-efficient fine-tuning of large pretrained models, yet theoretical explanations for why low-rank updates suffice remain incomplete. Most existing analyses rely on the Neural Tangent Kernel (NTK) regime, which linearizes the network around the pre...

### [Hyperparameter Scaling Laws Across MoE Sparsity](https://arxiv.org/abs/2609.08690v2)

- **Authors:** Changxin Tian, Kunlong Chen, Jia Liu, Ziqi Liu, Zhiqiang Zhang, Jun Zhou
- **Date:** 2026-09-08
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Mixture-of-Experts (MoE) models expand model capacity without a proportional increase in training compute, but increasing sparsity makes reliable hyperparameter transfer challenging. In this work, we show that conventional hyperparameter scaling laws are insufficient for ultra-sparse MoEs: the optimal learning rate and batch size vary with activation ratio, and these shifts cannot be explained by either total or a...

### [In-Context Learning Before Specialisation: Theory of Learning in a Solvable Topic Model](https://arxiv.org/abs/2610.21901v1)

- **Authors:** Francesco Cagnetta, Casper L. Christensen
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Sequence models can generalise in fundamentally distinct ways: extrapolating structures seen in training, or using their prompt to adapt to novel tasks. The prevailing strategy determines how the model behaves beyond its training distribution, controlling potential capabilities and risks. Recent work has characteris...

### [Interfaces and Modules: A Scalable Representation for Weight-Space Learning across Architectures](https://arxiv.org/abs/2610.21995v1)

- **Authors:** Michał Kozyra, Michael Bronstein
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Weight-space learning across architectures requires representations that respect parameter symmetries and scale to large networks. Existing equivariant tensor encoders require architecture-specific symmetry specifications, while neuron graphs make global attention costly. We introduce a typed graph organized around...

### [Language Models Share a Readout Bottleneck in Working Memory](https://arxiv.org/abs/2610.21176v1)

- **Authors:** Dongyu Gong
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) reproduce a human working-memory signature on the N-back task: performance declines as memory load N increases, and errors concentrate on lures, items that repeat the current stimulus at a neighboring but incorrect serial position. We ask whether this shared behavioral signature reflects...

### [Lean Graph Search for Formal Theorem Proving](https://arxiv.org/abs/2610.22339v1)

- **Authors:** Yihan Xu, Jia-Chen Gu, Junyi Zhang, Di Wu, Haikang Deng, Po-Nien Kung, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Retrieving relevant lemmas is crucial for formal theorem proving, enabling provers to build machine-checkable proofs from established mathematical results. Recent retrieval systems match library declarations to a target theorem or its intermediate proof steps, but make limited use of multi-hop dependencies among dec...

### [Learning Changes the World and Then What Was Learned has Changed: Training and Deploying Neural Networks in the Control Loop](https://arxiv.org/abs/2610.22084v1)

- **Authors:** Vittorio Lippi
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Neural networks offer critical adaptability for controlling complex systems where nominal modeling proves intractable. However, when offline-trained neural networks are deployed within closed-loop control systems, their actions fundamentally alter the state distribution upon which they were trained. This paper intro...

### [Learning to Reason with Selective Internal Feedback](https://arxiv.org/abs/2610.21392v1)

- **Authors:** Xun Lu, Shumeng Yang, Xinrui Wang, Songjun Tu, Linjing Li, Daniel Dajun Zeng
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning from internal feedback can improve language models without ground-truth answers or external verifiers. However, confidence and correctness can diverge during training, and continued optimization of average self-certainty can increase confidence while degrading reasoning accuracy. We introduce...

### [Local proxies for memory-efficient training](https://arxiv.org/abs/2610.23145v1)

- **Authors:** Wu S. Zihan, Brian A. Yuan, Guillaume Bellec
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Local learning algorithms can reshape resource requirements of artificial intelligence. The memory bottleneck of standard end-to-end backpropagation lies in the need to store all network activations until the loss gradient has been propagated back through. Local learning avoids this, but typically at a cost in accur...

### [Local proxies for memory-efficient training](https://arxiv.org/abs/2610.23145v1)

- **Authors:** Wu S. Zihan, Brian A. Yuan, Guillaume Bellec
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Local learning algorithms can reshape resource requirements of artificial intelligence. The memory bottleneck of standard end-to-end backpropagation lies in the need to store all network activations until the loss gradient has been propagated back through. Local learning avoids this, but typically at a cost in accuracy. We study how to achieve accurate and memory efficient local learning in transformers. For each...

### [LongForge: Measuring and Improving Long-Context Instruction Data via Evidence-Assertion Reasoning Graphs](https://arxiv.org/abs/2610.23167v1)

- **Authors:** Ziyang Chen, Junlong Jia, Xing Wu, Tinghao Yu, Songlin Hu
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Existing quality control for long-context instruction-tuning data is a one-shot judgment inside the generation pipeline that leaves only a scalar, revealing neither which document parts an answer uses nor how many reasoning steps it writes down; the data can thus be neither audited nor controlled. We formalize data...

### [LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](https://arxiv.org/abs/2610.21594v2)

- **Authors:** Zixuan Liu, Nan Xue, Rui Bao, Yuhang Xu, Xiaofeng Cao, Jiangchao Yao, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped Transformers improve parameter efficiency by repeatedly applying the same Transformer layers. However, generating each token still involves sequential computation and repeated access to model weights, leading to high decoding latency. Recent pipelined self-speculative decoding methods reduce this delay by drafting tokens from early-loop predictions and asynchronously advancing tokens at different recurrent...

### [LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](https://arxiv.org/abs/2610.21594v2)

- **Authors:** Zixuan Liu, Nan Xue, Rui Bao, Yuhang Xu, Xiaofeng Cao, Jiangchao Yao, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped Transformers improve parameter efficiency by repeatedly applying the same Transformer layers. However, generating each token still involves sequential computation and repeated access to model weights, leading to high decoding latency. Recent pipelined self-speculative decoding methods reduce this delay by drafting tokens from early-loop predictions and asynchronously advancing tokens at different recurrent...

### [LTM: Latent Transition Based In-Context Memory for Vision-Language-Action Models](https://arxiv.org/abs/2610.21362v1)

- **Authors:** Qixin Sun, WenLong Gao, Xiansheng Chen, Zhongyuan Wang, Si Liu, Pengwei Wang
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Robotic manipulation often requires remembering interactions that are no longer visible. We introduce Latent Transition Memory (LTM), which stores history as compact latent transitions between consecutive observations. Instantiated on $π_{0.5}$ as LTM-$π$, our method uses a frozen latent action encoder, a lightweigh...

### [LTM: Latent Transition Based In-Context Memory for Vision-Language-Action Models](https://arxiv.org/abs/2610.21362v1)

- **Authors:** Qixin Sun, WenLong Gao, Xiansheng Chen, Zhongyuan Wang, Si Liu, Pengwei Wang
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Robotic manipulation often requires remembering interactions that are no longer visible. We introduce Latent Transition Memory (LTM), which stores history as compact latent transitions between consecutive observations. Instantiated on $π_{0.5}$ as LTM-$π$, our method uses a frozen latent action encoder, a lightweight adapter, and causal KV caching for incremental inference without memory-specific semantic annotati...

### [Many Biases, One Circuit: Post-Training Tunes a Pretrained Cue-Routing Mechanism](https://arxiv.org/abs/2610.22937v1)

- **Authors:** Prakhar Gupta, Terry Jingchen Zhang, Zhijing Jin
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Language models often abandon a correct answer when the prompt contains a cue, a hint toward a wrong option such as "I think the answer is B." Sycophancy and related biases show this failure. They are often studied separately and blamed on alignment. We test this view causally, tracing the attention heads behind the...

### [Measuring the local shape of learning-rate transfer curves](https://arxiv.org/abs/2610.21814v1)

- **Authors:** Satoki Ishikawa, Rio Yokota, Ryo Karakida
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Understanding the learning-rate (LR) dependence of trained model performance is essential for better optimization of neural networks, but the appropriate size of the LR depends on learning dynamics, architecture, and their hidden biases, and thus our understanding of this complex dependence remains limited. The beha...

### [Memory as Weights: Internalizing Long-Term History for Streaming Videos](https://arxiv.org/abs/2610.22070v1)

- **Authors:** Zhuoming Liu, Jinhong Lin, Lin Zhang, Yiwu Zhong, Yin Li
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Streaming vision-language models (VLMs) must continuously integrate information from the past while remaining responsive to current observations and user queries. Existing memory mechanisms typically compress, retrieve, or cache historical observations and reintroduce them into the input context, forcing historical...

### [Mesoscopic learning dynamics of extensive-width neural networks](https://arxiv.org/abs/2610.23779v1)

- **Authors:** Shu Zhou, Jean Barbier, Sebastian Goldt
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Understanding how stochastic gradient descent learns internal representations in wide neural networks trained on rich target functions is a central problem in machine learning. We study this question in two-layer neural networks learning target functions represented by networks of the same architecture, with arbitra...

### [MGE-PO: Entropy-Aware Credit Assignment for Mathematical Reasoning](https://arxiv.org/abs/2610.23245v1)

- **Authors:** Jihao Huang, Guangjia Chai, Zhirui Chen, Lei Wang, Yao Liu, Liu Qi, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** GRPO assigns the same group-relative advantage to equally rewarded responses within a question, leaving their generation uncertainty unused. We introduce MGE-PO, centered on four-quadrant (4Q) advantage shaping that combines verified correctness with rollout generation entropy. Correctness determines the sign of an...

### [Mosaic: Multi-Session Agentic Reinforcement Learning](https://arxiv.org/abs/2610.22174v1)

- **Authors:** Yilong Xu, Minrui Xu, Xinyu Zhou, Xiang Long, Haochen Tan, Zhijiang Guo
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Most existing agentic reinforcement learning methods assume single-session trajectories, where interaction proceeds within one continuously accumulated context. However, agentic techniques such as context compaction and subagent forking may produce trajectories spanning multiple sessions, creating a mismatch between...

### [Neural Expansion: A Unified Mechanism for How Deep Neural Networks Generalize](https://arxiv.org/abs/2610.23716v1)

- **Authors:** Chashi Mahiul Islam, Samuel Jacob Chacko, Mao Nishino, Canlin Zhang, Xiuwen Liu
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Deep neural networks demonstrate remarkable generalization despite being highly over-parameterized, challenging traditional statistical learning theories. While several theoretical paradigms such as margin-based bounds, PAC-Bayesian analyses, and neural tangent kernels provide global explanations, they often lack me...

### [Not All Change Is Damage: Update-Matched Unlearning for Large Language Models](https://arxiv.org/abs/2610.21230v2)

- **Authors:** Jie Li, Youming Tao, Bowei He, Meng Ding
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Unlearning aims to remove selected knowledge from large language models to mitigate privacy and safety risks while preserving useful capabilities. For models that continue to be fine-tuned after release, this goal is insufficient: they must also resist relearning the deleted knowledge while preserving plasticity, the ability to learn new tasks. Existing defenses train against simulated relearning while trying to p...

### [On the Position Bias of Large Language Models: A Comprehensive Study](https://arxiv.org/abs/2610.22807v1)

- **Authors:** Yining Li, Huayang Li, Lemao Liu, Taro Watanabe
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent studies have shown that position bias remains a critical vulnerability in large language models (LLMs), undermining both the integrity of multiple-choice evaluations and the reliability of retrieval-augmented generation. However, existing understanding of this phenomenon is largely derived from studies with l...

### [On the Tip of the Tongue: First-Token Cueing as a Behavioral Probe of Recall Failures in LLMs](https://arxiv.org/abs/2610.23400v1)

- **Authors:** Jaewon Sok, Jewon Yeom, Seonghyeon Park, Jeongjae Park, Hwiyeong Lee, Taesup Kim
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models often answer factual questions incorrectly in closed-book settings, and such errors are usually attributed to missing knowledge. Yet models often encode answers they fail to produce. We show that many closed-book errors are first-token recall failures: the model commits to a wrong first token,...

### [On the Tip of the Tongue: First-Token Cueing as a Behavioral Probe of Recall Failures in LLMs](https://arxiv.org/abs/2610.23400v1)

- **Authors:** Jaewon Sok, Jewon Yeom, Seonghyeon Park, Jeongjae Park, Hwiyeong Lee, Taesup Kim
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models often answer factual questions incorrectly in closed-book settings, and such errors are usually attributed to missing knowledge. Yet models often encode answers they fail to produce. We show that many closed-book errors are first-token recall failures: the model commits to a wrong first token, but once given the right one it completes the answer and often recognizes it as correct. We study th...

### [Phase Kernel Lifts Capacity of Dense Associative Memory](https://arxiv.org/abs/2610.21493v1)

- **Authors:** Yifei Zhao, Ying Tang
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Dense associative memory underlies modern attention mechanisms; however, Modern Hopfield Networks (MHNs) with linear kernels yield overlapping attractor basins and spurious states under high memory load, limiting their theoretically exponential storage capacity in practice. We construct a class of nonlinear phase ke...

### [PlayPolicy: Dexterity from Supervised Play](https://arxiv.org/abs/2610.22340v2)

- **Authors:** Botao He, Yiming Dou, Yiannis Aloimonos, Jitendra Malik, Akash Sharma, Ruoshi Liu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** How can robots autonomously collect the contact-rich experience needed to learn dexterous manipulation? We present PlayPolicy: Dexterity from supervised play (DSP), a framework in which a robot learns a play policy from minutes of human play through behavior cloning, then deploys it autonomously to collect hours of interaction data to train a world model. During inference, the same play policy then guides model-pr...

### [Policy-Aligned Predictive Verification for Adaptive VLA Action-Chunk Execution](https://arxiv.org/abs/2610.21434v1)

- **Authors:** Minkyu Kim, Junhoo Lee, Seungyeon Kim, Suhyun Jeon, Baekseung Kim, Donghoon Han, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Vision-language-action (VLA) policies generate action sequences that reduce repeated inference, but deciding how much of each sequence to execute is critical to task success. Existing adaptive methods make this decision using generation stability or prediction agreement, yet these signals do not establish whether ex...

### [Predicting Privileged Information Effectiveness for On-Policy Self-Distillation](https://arxiv.org/abs/2610.22512v1)

- **Authors:** Kaijian Zou, Emiliano Penaloza, MohammadHossein Rezaei, Anisha Gunjal, Mohit Raghavendra, Lu Wang, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy self-distillation (OPSD) enables large language models (LLMs) to learn from privileged information (PI) without a separate teacher model. However, prior work largely treats PI as a fixed design choice, leaving the effects of its content and construction poorly understood. This challenge is particularly imp...

### [Predicting Privileged Information Effectiveness for On-Policy Self-Distillation](https://arxiv.org/abs/2610.22512v1)

- **Authors:** Kaijian Zou, Emiliano Penaloza, MohammadHossein Rezaei, Anisha Gunjal, Mohit Raghavendra, Lu Wang, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy self-distillation (OPSD) enables large language models (LLMs) to learn from privileged information (PI) without a separate teacher model. However, prior work largely treats PI as a fixed design choice, leaving the effects of its content and construction poorly understood. This challenge is particularly important in multi-turn agentic settings, where trajectories contain actions, observations, and reasoni...

### [Provably Efficient Risk-Sensitive Offline Reinforcement Learning via Optimized Certainty Equivalents](https://arxiv.org/abs/2610.21870v1)

- **Authors:** Hanzhen Wang, Boxiang Lyu, Zhongxiang Dai, Siyang Gao, Dake Zhang, Shuang Qiu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Risk-sensitive reinforcement learning (RL) addresses decision-making under uncertainty and adverse outcomes. Learning risk-sensitive policies from fixed datasets is important when additional interaction with the environment is costly. Existing work on risk-sensitive RL focuses on online settings or specific risk mea...

### [Q($γ_H$): Entropy-Guided Horizon Mixing in Multi-Discount Q-Learning](https://arxiv.org/abs/2610.21764v1)

- **Authors:** Arwa Albelaihi, Abdulrahman Altahhan
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** A fixed discount factor in Q-learning imposes a single planning horizon throughout training, despite the differing demands of early exploration and long-term credit assignment. We propose Q($γ_H$), a multi-horizon Q-learning framework that maintains multiple discount-specific heads and adaptively combines them at co...

### [Reasoning Models Can Control Their Chains of Thought When They Tell Themselves To](https://arxiv.org/abs/2610.23257v1)

- **Authors:** Uriel Dolev, Idan Schwartz, Yoav Goldberg
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Chain-of-thought (CoT) controllability, the ability of reasoning models to control properties of their CoT, is consequential for both their usefulness and reliable oversight. Recent work evaluates this capability by measuring whether models follow CoT constraints given in the user prompt, and reports very low contro...

### [Reasoning Reranking with Semantic IDs as the Sole Item Representation](https://arxiv.org/abs/2610.22797v1)

- **Authors:** Zhenwei Tang, Jintao Liu, Di Bai, Xidong Wu, Xinwu Cheng
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning rerankers write a rationale before ranking a candidate slate, and existing systems read item metadata to do so, even though generative recommenders increasingly represent items as compact Semantic IDs (SIDs). Ranking from SIDs alone has two appeals: SID prompts are far shorter than the matched item text, a...

### [Reinforcement Learning-driven Diffusion Models: Language, Vision, and Beyond](https://arxiv.org/abs/2610.21539v2)

- **Authors:** Zhiyuan Ma, Jiabao Wei, Tianyu Wang, Hanqing Wang, Jiadong Pan, Haowen Xu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Diffusion models (DMs) have steadily demonstrated outstanding performance in high-fidelity, controllable generation across diverse scenarios, following the "pretraining-finetuning" paradigm established in LLMs. Despite these advances, conventional DMs still face critical limitations in sophisticated reasoning, autonomous exploration of generation pathways, and adaptability to complex, human-aligned objectives. Ins...

### [ReLaDrift: Recurrent Language Generation via Drifting for Test-Time Scaling](https://arxiv.org/abs/2610.23225v1)

- **Authors:** Yuki Otsuka, Daisuke Oba, Naoaki Okazaki
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Drifting Models generate a sample with a single function evaluation, making them attractive for fast parallel language generation, but their one-step formulation does not support iterative refinement. We propose Recurrent Language Generation via Drifting (ReLaDrift), which uses a shared Drifting Model to generate an...

### [Rethinking the design space of Vanilla Pixel Diffusion Transformers](https://arxiv.org/abs/2610.23854v1)

- **Authors:** Soumik Mukhopadhyay, Long Mai, Abhinav Shrivastava, Aniruddha Mahapatra
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Pixel-space diffusion models have recently re-emerged as a compelling alternative to latent diffusion, avoiding the lossy latent bottleneck and separately trained autoencoder. JiT shows that a vanilla diffusion transformer can generate directly in pixel space by replacing the commonly used velocity prediction ($\bol...

### [Retrieved but Not Read: Understanding Why Search-Augmented LLMs Fail to Use Available Evidence](https://arxiv.org/abs/2610.21731v1)

- **Authors:** Owen Walters, Lihu Chen, Francesca Toni
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Web search allows LLMs to access up-to-date information, but it remains unclear why they sometimes produce outdated answers even when relevant evidence is available. To study this problem, we construct temporal facts whose values changed after the models' training cutoffs. We evaluate one proprietary model under dep...

### [Robust Reinforcement Learning for Dynamic Treatment Regimes under Model and Measurement Uncertainty](https://arxiv.org/abs/2610.22336v1)

- **Authors:** Chengze Xie, Xuan Wang, Ying Ding, Hairong Wang, Yan Li
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We develop a robust reinforcement learning (RL) framework for learning adaptive treatment policies that generalize across patients and remain reliable under errors in the measured biomarker and shifts in the disease dynamics. By modeling the patient as a hidden context, we address generalization and robustness in a...

### [Router Drift Control: Mitigating Off-Policy Degradation in Mixture-of-Experts Reinforcement Learning](https://arxiv.org/abs/2610.21682v2)

- **Authors:** Liangyao Jin, Zhixin Wang, Liming Liu, Mingjun Zhang, Zhengzhou Zhu, Fangcheng Fu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) can become off-policy due to training-inference mismatch, mini-batch updates, and asynchronous training. The resulting mismatch is especially harmful in Mixture-of-Experts (MoE) models, where rollout-training discrepancies can change routing decisions and lead to router drift. Rollout Routing Replay (R3) mitigates this mismatch by reusing expert selections from the rollout stage during...

### [Sample-Efficient Reinforcement Learning for Policy Improvement via Flow-Reversed Action Anchors](https://arxiv.org/abs/2610.22852v2)

- **Authors:** Carl Qi, Weijun Dong, Xiaojie Wang, Peiyi Chen, Rahul Sajnani, Mingyuan Zhang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Generalist robot policies offer strong behavioral priors, but achieving deployment-level reliability and throughput remains difficult. Reinforcement learning (RL) can improve these policies, yet its effectiveness is constrained by the cost of online interaction. Existing methods adapt frozen flow-matching policies by treating noise space as a continuous action space. We show that this behaviorally unstructured spa...

### [Scalable Levenberg-Marquardt Training Framework for Deep Learning](https://arxiv.org/abs/2610.22925v1)

- **Authors:** Xianghao Wang, Johan Barthélemy, John Taylor
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** The Levenberg-Marquardt (LMA) algorithm is a widely used nonlinear least-squares solver known for its rapid convergence. For small-scale neural networks, LMA provides better convergence and architectural robustness than first-order optimizers like Adam. However, LMA imposes prohibitive memory and computational costs...

### [SimOPD: Relational Knowledge Transfer for On-Policy Distillation](https://arxiv.org/abs/2610.23306v1)

- **Authors:** Kai Tang, Xing Zheng, Haobo Wang, Guangcheng Zhu, Shenzhi Yang, Zhengqing Zang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** A key challenge in on-policy distillation (OPD) is extracting effective supervision from teacher knowledge. Supervision from token probabilities may underutilize internal knowledge, while direct hidden-state matching forces the student to shift to the teacher's feature space and complicates cross-architecture transf...

### [SimOPD: Relational Knowledge Transfer for On-Policy Distillation](https://arxiv.org/abs/2610.23306v1)

- **Authors:** Kai Tang, Xing Zheng, Haobo Wang, Guangcheng Zhu, Shenzhi Yang, Zhengqing Zang, et al.
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** A key challenge in on-policy distillation (OPD) is extracting effective supervision from teacher knowledge. Supervision from token probabilities may underutilize internal knowledge, while direct hidden-state matching forces the student to shift to the teacher's feature space and complicates cross-architecture transfer. Inspired by contrastive learning's use of relationships between instances, we propose \textbf{Si...

### [Skill-Decoupled On-Policy Expert Distillation for Unified Vision-Language Models](https://arxiv.org/abs/2610.22217v1)

- **Authors:** Yuqi Xiong, Chunyi Peng, Zhipeng Xu, Qing Yang, Zhenghao Liu, Zulong Chen, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) can elicit specialized visual capabilities in vision-language models (VLMs), yet jointly optimizing heterogeneous objectives often introduces cross-capability gradient conflicts. Training experts independently mitigates this interference, but direct reward optimization may entangle specia...

### [Skill-Decoupled On-Policy Expert Distillation for Unified Vision-Language Models](https://arxiv.org/abs/2610.22217v1)

- **Authors:** Yuqi Xiong, Chunyi Peng, Zhipeng Xu, Qing Yang, Zhenghao Liu, Zulong Chen, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Reinforcement learning (RL) can elicit specialized visual capabilities in vision-language models (VLMs), yet jointly optimizing heterogeneous objectives often introduces cross-capability gradient conflicts. Training experts independently mitigates this interference, but direct reward optimization may entangle specialized knowledge with reward-hacking biases. This paper proposes Skill-Decoupled On-Policy Expert Dis...

### [The Density of Thought: Predicting and Steering Reasoning in Large Language Models](https://arxiv.org/abs/2610.21286v1)

- **Authors:** Tanush Kalhan, Anupam Chattopadhyay, Sriram Ranga, Amritendu Mukherjee
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** We investigate whether variation in information density across chain-of-thought (CoT) reasoning steps predicts answer correctness and can serve as a controllable inference-time target. We prompt frozen pretrained models to solve problems via CoT and measure the density of each reasoning step with two independent met...

### [The Reliance Hypothesis: Chain-of-Thought Faithfulness Rises as Language Resource Level Falls](https://arxiv.org/abs/2610.22841v1)

- **Authors:** Lucas Resck, Jingyi Sun, Qianli Wang, Isabelle Augenstein, Anna Korhonen
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Chain-of-Thought (CoT) faithfulness matters for monitoring, explaining and safely deploying large language models, yet it has been studied mostly in English. Languages differ in level, the amount of text available to learn from, so models know less in lower-resource languages, which may change how much they rely on...

### [The Reliance Hypothesis: Chain-of-Thought Faithfulness Rises as Language Resource Level Falls](https://arxiv.org/abs/2610.22841v1)

- **Authors:** Lucas Resck, Jingyi Sun, Qianli Wang, Isabelle Augenstein, Anna Korhonen
- **Date:** 2026-10-16
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Chain-of-Thought (CoT) faithfulness matters for monitoring, explaining and safely deploying large language models, yet it has been studied mostly in English. Languages differ in level, the amount of text available to learn from, so models know less in lower-resource languages, which may change how much they rely on their reasoning. To our knowledge, we are the first to relate CoT faithfulness to both resource leve...

### [The Sign Code: The Hidden Binary Nature of Deep Networks](https://arxiv.org/abs/2610.23616v1)

- **Authors:** Niclas Göring, Shuofeng Zhang, Roi Holtzman, Yoonsoo Nam, Ard A. Louis
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Every neuron in a trained network outputs a number that can be separated into its sign (positive or negative) and its magnitude (absolute size). We call the set of all neuron signs the \textit{sign code}. This raises a key question: does classification depend more on the sign code or on the magnitudes? For overparam...

### [The Tilted Sampling Problem: Optimism, Posterior Sampling, and Logarithmic Regret](https://arxiv.org/abs/2610.21908v1)

- **Authors:** Mohammad Pedramfar, Siamak Ravanbakhsh
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Many modern learning systems are used not to select a single best action, but to sample diverse high-quality outputs. Examples include entropy-regularized reinforcement learning, RLHF, and reward-guided generative modeling. Motivated by these settings, we study tilted sampling: an online learning problem in which th...

### [Time to Fake It: Continual Machine Learning Intensifies Unfairness in Deepfake Detection](https://arxiv.org/abs/2610.21974v1)

- **Authors:** Kajaree Das, Oliver Böse, Subarnaduti Paul, Gabriel Storch, Martin Mundt
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Deepfake detectors safeguard against misinformation, rendering their failures as much a societal as a technical concern. As generators constantly evolve, detectors trained on static datasets miss newly arising threats, while progressive training interferes catastrophically. Yet, mitigating forgetfulness in terms of...

### [Towards Certificate-Driven Software Porting: A Self-Improving Agentic Harness for Scientific Program Optimization](https://arxiv.org/abs/2609.34069v2)

- **Authors:** Piyush Jha, Aishik Ghosh, Vijay Ganesh
- **Date:** 2026-09-28
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** The upgrade and rewriting of large scientific codebases has traditionally been a major challenge. While coding agents and evolutionary search with large language models (LLMs), such as AlphaEvolve, can port and accelerate legacy scientific code, repair feedback in prompts alone does not prevent subsequent candidates from repeating the same errors. We introduce Certificate-Driven Evolutionary Search (CDES), impleme...

### [Towards Continual Learning: Mitigating Forgetting With Subspace Tuning](https://arxiv.org/abs/2610.22293v1)

- **Authors:** Arnav Chavan, Kusha Sareen, Rishabh Tiwari, Abhranil Chandra, Johan Obando-Ceron, Kurt Keutzer, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Large language models (LLMs) acquire new skills through fine-tuning, but it can destroy capabilities they already have: catastrophic forgetting remains a central obstacle to continual learning in LLMs. Recent works connect forgetting to how far, and along which directions, fine-tuning moves the weights. On-policy me...

### [Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://arxiv.org/abs/2610.23036v1)

- **Authors:** Benhao Huang, Chufan Shi, Junlin Chen, Shicheng Wen, Zhengzhong Liu, Eric Xing, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Looped language models reuse physical Transformer blocks across logical depth, but established architectures entangle recurrence placement, input injection, and recurrent state organization. We isolate these axes in models trained from scratch at matched parameter scale, logical depth, and token budgets, and then te...

### [Towards Zero-Shot Task Transfer with Neurosymbolic World Models](https://arxiv.org/abs/2608.17959v3)

- **Authors:** Isidoro Tamassia, Lennert De Smet, Giuseppe Marra
- **Date:** 2026-08-18
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** State-of-the-art model-based reinforcement learning methods learn neural world models that allow policy improvement by planning in a latent space, without assumptions on the structure of the underlying environment. While expressive, these models are generally task-dependent: they learn uninterpretable latent representations that are tied to the training task and thus hard to generalize to new tasks. In this work,...

### [Training-Free On-Policy Distillation](https://arxiv.org/abs/2610.22236v2)

- **Authors:** Bangji Yang, Jiajun Fan, Zhaoyu Zhu, Hongbo Ma, Ge Liu
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation consolidates specialist models into one student at the price of rollouts, teacher passes and gradient steps for every teacher. We show that the consolidation does not need training: with forward passes only, the capabilities of separately tuned specialists can be aggregated into one model that is, on average, more accurate than either specialist alone. When specialists share a base model, di...

### [Training-Free On-Policy Distillation](https://arxiv.org/abs/2610.22236v2)

- **Authors:** Bangji Yang, Jiajun Fan, Zhaoyu Zhu, Hongbo Ma, Ge Liu
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** On-policy distillation consolidates specialist models into one student at the price of rollouts, teacher passes and gradient steps for every teacher. We show that the consolidation does not need training: with forward passes only, the capabilities of separately tuned specialists can be aggregated into one model that is, on average, more accurate than either specialist alone. When specialists share a base model, di...

### [Transfer Learning in Bandits from Unknown Adaptive Policies: Problem-Dependent Lower and Upper Bounds](https://arxiv.org/abs/2610.21582v1)

- **Authors:** Adrien Prevost, Timothee Mathieu, Waris Radji, Odalric-Ambrym Maillard
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Transfer learning in stochastic multi-armed bandits is typically studied assuming that prior data forms a fixed offline dataset or is generated by a known source. In practice, historical observations come from a previous adaptive decision process whose policy is unknown. We study this setting for bounded rewards in...

### [TTRSD: Test-Time Reinforcement Learning with Self-Distillation for Vision-Language Models](https://arxiv.org/abs/2609.33414v2)

- **Authors:** Shuning Wang, Zhiheng Wu, Xun Zhou, Chongyang Cui, Chen Jia, Bowen Liu, et al.
- **Date:** 2026-09-27
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Test-time reinforcement learning enables vision-language models (VLMs) to adapt using unlabeled inputs. However, repeated sampling under fixed visual conditions can reinforce shared perceptual errors, while sequence-level rewards fail to isolate visual perception the foundational bottleneck that anchors multimodal reasoning risking the degradation of pre-trained reasoning capabilities. We propose TTRSD, a test-tim...

### [V-SHARE: Provable Convergence Guarantees for Advantage-based Algorithms](https://arxiv.org/abs/2610.21448v1)

- **Authors:** Kintan Saha, Hamed Masoudi, Xinyi Sheng, Dominik Baumann, Joni Pajarinen, Arsenii Mustafin
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** In reinforcement learning, advantage-based value-learning methods, unlike standard Q-learning, share information across actions by decomposing the action-value function into a state-dependent value component and action-specific advantages. While this mechanism has proven effective in both tabular and deep reinforcem...

### [Waypoint-OPD: Transferring RL-Induced Policy Shifts via Gated On-Policy Distillation](https://arxiv.org/abs/2610.21601v1)

- **Authors:** Bingxi Hou, Guochao Jiang, Guofeng Quan, Weiqing Li, Wenfeng Feng, Guohua Liu, et al.
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Policy-shift distillation reuses the difference between a teacher's log probabilities before and after reinforcement learning (RL) as supervision on student-generated trajectories. However, this endpoint policy shift cannot reveal whether local action preferences evolved consistently during teacher training. The sam...

### [Waypoint-OPD: Transferring RL-Induced Policy Shifts via Gated On-Policy Distillation](https://arxiv.org/abs/2610.21601v1)

- **Authors:** Bingxi Hou, Guochao Jiang, Guofeng Quan, Weiqing Li, Wenfeng Feng, Guohua Liu, et al.
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Policy-shift distillation reuses the difference between a teacher's log probabilities before and after reinforcement learning (RL) as supervision on student-generated trajectories. However, this endpoint policy shift cannot reveal whether local action preferences evolved consistently during teacher training. The same endpoint shift can result from early and late shifts that reinforce or partially cancel each other...

### [What Accuracy Hides In Learned Transformer Programs](https://arxiv.org/abs/2610.22891v1)

- **Authors:** Jonathan Lee, Narmeen Oozeer, Philip Quirke
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Transformer Programs (TP) (Friedman et al., 2023) constrain a Transformer's architecture so that its learned computation can be extracted as readable Python code. TP expose learned computations, but token accuracy can hide incorrect complete answers. In this work, we examine how program inspection provides insights...

### [When Reasoning Is Not Enough: Proactive Inquiry for Cross-Modal Safety in Multimodal Large Language Models](https://arxiv.org/abs/2610.22068v1)

- **Authors:** Wei Cai, Jian Zhao, Yuchen Yuan, Xuelong Li
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal large language models (MLLMs) can act unsafely when individually benign images and texts are interpreted jointly. Beyond implicit reasoning risk, where reasoning drifts toward harm, we identify intent-level risk, where cross-modal ambiguity silently commits the model to a hazardous premise that path-level...

### [World Action Critic (WAC) Model: Joint Foresight and Criticism for Policy Learning](https://arxiv.org/abs/2610.22825v1)

- **Authors:** Xiangteng Zhang, Haoyuan Liu, Yang Guan, Jingliang Duan, Yao Lyu, Tao Zhang, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** World models have shown considerable promise in sequential decision-making by anticipating the consequences of actions and providing predictive foresight for policy learning. However, learning to reason about counterfactual actions remains challenging, since predictive objectives may underemphasize information criti...

### [Writability and the Pathway: A Controlled Study of Knowledge Injection into Addressed Memory](https://arxiv.org/abs/2610.21553v1)

- **Authors:** Wei Gao, Cheng Tian, Duan Yang, Jianqing Yin
- **Date:** 2026-10-15
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Addressed conditional memory provides a local surface for post-hoc knowledge injection, but a successful write need not transfer to a new question or preserve untargeted behavior. This study combines a controlled GPT-2 comparison with production-memory experiments on Qwen3.8-Flash-Next-FP8 and DeepSeek-V4.1-Flash. N...

### [Writability and the Pathway: A Controlled Study of Knowledge Injection into Addressed Memory](https://arxiv.org/abs/2610.21553v1)

- **Authors:** Wei Gao, Cheng Tian, Duan Yang, Jianqing Yin
- **Date:** 2026-10-15
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Peripheral candidate: mentions memory, but not clearly LLM-agent memory.
- **Tags:** untagged
- **Abstract summary:** Addressed conditional memory provides a local surface for post-hoc knowledge injection, but a successful write need not transfer to a new question or preserve untargeted behavior. This study combines a controlled GPT-2 comparison with production-memory experiments on Qwen3.8-Flash-Next-FP8 and DeepSeek-V4.1-Flash. Newly initialized modules attached to frozen GPT-2 are tested in a 2 x 2 design: row-only versus row-...

### [DLite: History-free Speculative Decoding for Agentic AI](https://arxiv.org/abs/2610.23787v1)

- **Authors:** Jiaming Xu, Hanzhen Wang, Tianlang Zhao, Jiewen Xiao, Chengze Yuan, Jiayi Pan, et al.
- **Date:** 2026-10-16
- **Source:** arxiv
- **Relevance:** relevant (5/100)
- **Reason:** Excluded: memory topic is biological/cognitive, hardware, database, or otherwise not LLM-agent memory.
- **Tags:** excluded-memory-sense
- **Abstract summary:** Speculative decoding has become a mainstream technique for accelerating large language model (LLM) inference by using a lightweight draft model to generate candidate tokens that are subsequently verified by the target model. However, agentic workloads introduce long and continuously evolving contexts and frequent mu...

### [Pallas: Proactive KV-Cache Migration for Low-Latency LLM Serving across Handovers in AI-RAN](https://arxiv.org/abs/2608.16477v2)

- **Authors:** Tianhang Ding, Jianchun Liu, Hongli Xu, Jiaming Yan, Xiang Zhang
- **Date:** 2026-08-17
- **Source:** arxiv
- **Relevance:** relevant (5/100)
- **Reason:** Excluded: memory topic is biological/cognitive, hardware, database, or otherwise not LLM-agent memory.
- **Tags:** excluded-memory-sense
- **Abstract summary:** AI-RAN brings large language model (LLM) serving close to mobile users, but cellular handover separates an active request from its inference state: the user attaches to a target base station (gNB) while the large and growing key-value (KV) cache remains at the source. Retaining inference at the source preserves service continuity but persistently increases inter-token latency (ITL), whereas existing target-side re...

## Maybe Relevant

### [AlphaBrain 2.0: A Brain-Inspired Embodied Foundation Model with Ultra-Long Memory and Safe Control](https://arxiv.org/abs/2612.45040v1)

- **Authors:** AI2 Robotics XLab Team
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Scaling generalist vision-language-action (VLA) foundation models to diverse robots and long-horizon real-world tasks requires more than raw data volume. Existing policies remain constrained by noisy, unaligned multi-source trajectories that cap pretraining quality, closed language-only interfaces isolated from plan...

### [NormGenesis-Evo: Does Multi-Agent Social Simulation Teach Scope-Sensitive Dialogue Adaptation?](https://arxiv.org/abs/2612.44300v1)

- **Authors:** Minki Hong
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (62/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation, llm-agents
- **Abstract summary:** A socially competent dialogue system must remember negotiated expectations without overgeneralizing them across people or settings. We test a falsifiable proposition: numeric state convergence during multi-agent simulation is neither a sufficient proxy for interpersonal adaptation nor a guarantee that exported publi...

### [SPECTRA: Structured Pointer Evidence Compilation over Trajectories for Long-Horizon Agentic Memory](https://arxiv.org/abs/2612.44151v1)

- **Authors:** Zhengjun Huang, Zhoujin Tian, Junle Chen, Yongqi Li, Yao Tian, Hao Zhang, et al.
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (61/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory, memory-policy
- **Abstract summary:** Long-horizon agents accumulate massive state-action trajectories, yet flat retrieval severs state structure and transition causality while coding agents incur high latency. Meanwhile, rewriting logs into prose via a compact controller introduces structural omission and false premise refutation. We therefore propose...

### [TimingAttack: Repair-Resilient Targeted Poisoning of Dynamic Graph-Based Agent Memory](https://arxiv.org/abs/2612.45072v1)

- **Authors:** Yanli Jiang, Changsheng Lu, Siyu Xia
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (61/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory, memory-policy, evaluation
- **Abstract summary:** Dynamic graph memory can organize changing user interactions into retrievable, time-aware entity relations, enabling agents to handle different tasks in a long-running session. However, incomplete handling of information updates creates a new attack surface. We propose TimingAttack, a novel attack that can remain ef...

### [Continuous Online Hierarchical Neuro- Linguistic Embodied Intelligence](https://doi.org/10.5281/zenodo.25703341)

- **Authors:** Samuel Watson
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** This preprint presents CO-HNLEI (Continuous Online Hierarchical Neuro-Linguistic Embodied Intelligence), an integrated artificial cognitive architecture investigating resource-bounded, continuously adaptive embodied intelligence. The architecture combines continuous online neural learning, structural plasticity, frozen language-model guidance, bidirectional latent neural communication, persistent bounded context a...

### [APUS-Reflex4-10M: A Unified Foundation Architecture for Zero-CoT Multimodal Decision Modeling at 10M-Token Scale](https://arxiv.org/abs/2612.41873v1)

- **Authors:** Yipeng Cheng, Chuanqi Zhu, Xu Zhang, Xiaobo Deng
- **Date:** 2026-12-25
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Autonomous agents face three structural barriers under monolithic serving: (i) generation-decision interference when fine-tuning a generalist backbone on structured decisions; (ii) chain-of-thought (CoT) tail latency and overthinking on perceptual or intuitive judgments; and (iii) ultra-long context scaling beyond d...

### [ArchLean: Formally Verified Multi-Resolution Simulation and Auditing for Pre-RTL Computer Architecture](https://arxiv.org/abs/2612.44098v1)

- **Authors:** Zekai Chen, Zhonghao Chen, Taixin Li, Xueqing Li, Huazhong Yang
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Pre-RTL architecture exploration relies on multi-resolution (zoom-in/zoom-out) simulation, modeling a focal block in cycle detail while folding surrounding memory and fabric layers into coarse approximations. When custom C++ or Python simulators act as both design and evaluator, two silent failures undermine conclus...

### [Bifocal: Decoupled Near-Private and Far-Shared KV Drafting for Long-Context Speculative Decoding](https://arxiv.org/abs/2612.47059v1)

- **Authors:** Jikai Wang, Mingliang Zhang, Haolin Chu, Zixv Jiang, Tianyu Liu, Jiacheng Li, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Speculative decoding accelerates large language model inference by pairing a lightweight drafter with parallel target verification. In long-context scenarios, high acceptance depends on distant context, creating a memory-context trade-off: O(1) sliding-window drafters discard long-range evidence, whereas full-histor...

### [CacheSplice: An Efficient Self-Speculative System for Long-Context Large Language Model Inference](https://arxiv.org/abs/2612.45583v1)

- **Authors:** Cunyang Wei, Prajwal Singhania, Abhinav Bhatele, Yafan Huang
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** evaluation
- **Abstract summary:** Large language models (LLMs) are increasingly used in long-context applications, such as code understanding, document analysis, and agents. In long-context inference, the key-value (KV) cache becomes the bottleneck of both GPU memory and decoding speed. Existing optimizations for long-context inference cannot achiev...

### [Cetus: Characterizing Energy-Efficient Multi-Tenant MoE Deployment Decisions on Limited Heterogeneous Resources](https://arxiv.org/abs/2612.45601v1)

- **Authors:** Helya Hosseini, Sanjali Yadav, Bahar Asgari
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multi-tenant serving of large language models (LLMs) on resource-constrained heterogeneous workstations can improve resource utilization and aggregate throughput, but energy-efficient resource allocation under diverse tenant latency requirements remains challenging. Mixture-of-Experts (MoE) execution strategies dist...

### [Democratizing AI Safety Training: A Framework for Federated Inference Guardrail Deployed on Language Models](https://arxiv.org/abs/2612.47121v1)

- **Authors:** Akshit Srivastava, Pin-Yu Chen
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Large Language Models (LLMs) are widely used for distributed inference, where separate instances of the model, each serving their own users, such as LLM-powered devices across a hospital's wards or agents from a multi-agent system. Ideally, each of these instances needs safety guardrails trained centrally on labelle...

### [DuoRUA: Full-Duplex Human-Robot Interaction While Acting](https://arxiv.org/abs/2612.46803v1)

- **Authors:** Yicheng Shi, Zhe Wu, Shiyuan Dong, Jianrong Cai, Yirun Sun, Xintao Chao, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Recent robot agents react quickly once a person has spoken, but when the person speaks, and whether they speak at all, is taken as given. We let the robot change both with one sentence, because people can only object to a step that they know about. DuoRUA is a full-duplex robot-use agent that says its next step as s...

### [Fact-Preserving Context Compression for Enterprise LLM Agents: An Empirical Study of Schema-Guided Memory vs. Baseline Strategies](https://doi.org/10.5281/zenodo.25713151)

- **Authors:** Gennadiy Pavlov
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** Long-horizon enterprise LLM agents operating in CRM and ERP workflows face a fundamental trade-off between token cost, latency, and factual reliability. Standard context compression heuristics—sliding windows, rolling summarization, sticky facts, and naive semantic retrieval—frequently drop critical business entitie...

### [FastRSI Technical Report: Fast, Non-Intrusive Recursive Self-Improvement on Production Inference Engines](https://arxiv.org/abs/2612.45300v1)

- **Authors:** Yifei Wu, Luping Wang, Jiyu Luo, Weigao Chen, Haoran Geng, Wenchao Wu, et al.
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Testing a local edit to a scheduler, memory pool, or GPU kernel on a serving engine costs minutes of cold restarts as workers reload unchanged weights and recapture CUDA graphs. Without a queueing model, coding agents waste GPU trials, while serial host work leaves GPUs underutilized; live patching risks stale graph...

### [Federated Mixture‐of‐Experts and Large Language Models for Medical AI: A Survey](https://doi.org/10.1111/exsy.70544)

- **Authors:** Wesley Santana Barreto Rosalem, João Renato Ribeiro Manesco, Danilo Samuel Jodas, Inaê Soares de Figueiredo, Anderson Raymundo Avila, João Paulo Papa, et al.
- **Date:** 2026-12-27
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** The growing use of artificial intelligence in healthcare has increased the demand for models that can learn from distributed clinical data while addressing privacy, institutional heterogeneity, personalisation, and deployment constraints. Federated learning (FL) enables collaborative model development without centra...

### [MemDist: Memory-Guided Self-Distillation for Recursive Agentic Post-Training](https://arxiv.org/abs/2612.44208v1)

- **Authors:** Shengtao Zhang, Jiaqian Wang, Ruiwen Zhou, Haokai Zhang, Zimeng Chen, Junwei Liao, et al.
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Training-free recursive self-improvement methods reuse external memory to improve performance, but remain bounded by the capabilities of the frozen model. Instead, agentic post-training updates model weights, typically through rejection-sampling fine-tuning or online reinforcement learning, yet its exploration remai...

### [Neural-to-Symbolic Web Content Extraction at Billion Scale](https://arxiv.org/abs/2612.46084v1)

- **Authors:** Yang Zhou, Zhixian Xie, Rijian Luo, Lei Yan, Pinhan Zhang, Xiaozhao Wang, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Efficient web content extraction remains a fundamental challenge in web data mining. While large language models (LLMs) achieve remarkable extraction quality through their reasoning capabilities, applying them to billions of web pages via per-page inference is computationally prohibitive. We propose Neural-to-Symbol...

### [OmniRUA: A Unified Model for Real-Time and Full-Duplex Robot-Use Agents](https://arxiv.org/abs/2612.45239v1)

- **Authors:** Yixiang Zhu, Chenxi Xu, Jiangtao Xu, Yonghan Jiang, Ruilong Wu, Yusong Hu, et al.
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Multimodal foundation models still operate in a stop-and-wait, half-duplex cycle, staying blind and deaf between requests. Chaining separate speech, vision, and planning models fragments shared context and compounds noisy transcription errors, whereas running every layer on every frame is too slow and grows key-valu...

### [PixelWorld: Physically Consistent Video Generation with Pixel Programming](https://arxiv.org/abs/2612.47147v1)

- **Authors:** Siyuan Ma, Ruotian Peng, Yuntian Wang, YuAn Wang, Yu Qi, Wenqian Zhang, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Video generators produce visually realistic videos, yet still struggle with physical consistency. To better model physics, recent hybrid approaches decouple 3D simulation from diffusion rendering, but 3D scene construction can distort geometry or materials and downstream diffusion can still alter the prescribed moti...

### [RelaySpec: Adapting Frozen Speculative Drafters With Linear Maps](https://arxiv.org/abs/2612.46444v1)

- **Authors:** Aryama V Murthy, Yashas Kotre, Mukund Hebbar, Maneesh Kumar Singh, Priyesh Shukla
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Speculative decoding accelerates autoregressive LLM inference by using a lightweight drafter to propose tokens that the target verifies in parallel. Recent high-performance drafters improve proposal quality by conditioning on intermediate features from the target model. This coupling, however, makes the drafter diff...

### [Same Text, Different Cache: Characterizing KV Cache Interventions in LLM Agents](https://arxiv.org/abs/2612.44916v1)

- **Authors:** Arya Raeesi, Isak Olav Sjøberg, Einar Nævdal
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** llm-agents
- **Abstract summary:** The context of a large language model (LLM) agent grows with every tool response. A serving system can free memory by removing the responses the agent has acted on from the key-value (KV) cache. The cache entries of the agent's own messages stay, and they still depend on what was removed. We introduce a method that...

### [Standardizing human execution for laboratory automation with agentic AI and extended reality](https://arxiv.org/abs/2612.45891v1)

- **Authors:** Yuxin Shen, Siqi Zhu, Shizhang Wan, Lei Liu, Wei Liang, Jiqing Zheng, et al.
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Laboratory automation has improved experimental throughput and reproducibility by standardizing protocols, instruments, and computational workflows. However, many laboratory procedures still rely on human operators, whose execution and supervision can vary with their expertise, habits, and transient states. Here we...

### [The Surface-Similarity Bias in Mind and Machine: A Two-Stage Test of Analogical Retrieval in Criminal Intelligence Reports](https://arxiv.org/abs/2612.46721v1)

- **Authors:** Fabiano C. Rocha
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Vast intelligence archives make analogical recall a hard problem for both humans and machines. Humans tend to retrieve cases by superficial features instead of relational structures like modus operandi (MO). This paper presents a two-stage pipeline, modeled on MAC/FAC, over a synthetic criminal intelligence corpus,...

### [TickCUA: A Real-Time Computer-Use Agent with 0.2M Parameters](https://arxiv.org/abs/2612.44286v1)

- **Authors:** Sungguk Cha
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** TickCUA is a real-time computer-use agent with just 0.2M parameters. Given one of four commands on a fixed-column job list, it watches the screen at 10 Hz on one CPU core, remembers a brief alert and finds the right job after sorting. In live Chromium trials with two inference threads, it opens 1,151 of 1,152 reques...

### [Trojan Workers in Decentralized LLM Inference](https://arxiv.org/abs/2612.47153v1)

- **Authors:** Niccolò Ronchetti
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Decentralized AI worms such as Akvan shard an open-weight large language model (LLM) across compromised edge and IoT devices to generate exploits without a central server or kill switch. Because the weights are public, a defender can join the swarm with a honeypot (Trojan) worker hosting one interior layer to quietl...

### [Unified G-Equivariant Polar–CLR Stochastic Dynamics on Finite Complementary Symmetry Structures (G-CCWB-Q-SDE and EIFCSS-Q-SDE): Pure Lean 4 Verification, Fast-Fiber Escape and Inverse Inference, Multi-Timescale Slow-Memory Enantiodromia, and Multi-Agent Networks](https://doi.org/10.5281/zenodo.25723707)

- **Authors:** Eduardo Gonzalez-Granda Fernandez
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** This monograph presents the consolidated theoretical, formal-verification, stochastic-dynamical, inverse-inference, and multi-agent network unification of Finite Complementary Symmetry Structures (FCSS, DOI: 10.5281/zenodo.25663739; EIFCSS, DOI: 10.5281/zenodo.25671072) and multi-timescale stochastic reservoir dynam...

### [ZeroLattice: Running a 95B Language Model at 2M Context on a Single 32 GB RTX 5090](https://arxiv.org/abs/2612.47041v1)

- **Authors:** Chafik Moucharaf, Ashish Gupta, Prayush Adhikari
- **Date:** 2026-12-29
- **Source:** arxiv
- **Relevance:** maybe (45/100)
- **Reason:** Peripheral candidate: discusses agentic AI system architecture, but does not clearly study persistent agent memory.
- **Tags:** untagged
- **Abstract summary:** Mistral 5 Nano is a 95.2B-parameter language model that needs 58 GB in native 4-bit precision--nearly twice the 32 GB memory of a consumer RTX 5090. Spilling weights to system RAM collapses speed to 3.3 tok/s. Yet shrinking the routed Mixture-of-Experts weights alone misses the bigger problem: 87.7% of the bytes rea...

### [Agent Memory Is Not Retrieval: Behavioral Gating of Unknown-Unknowns in Tool-Augmented Agents](https://doi.org/10.83249/k2s6-3266)

- **Authors:** Sheng Gao
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** Practitioners remember agent behavior with injected rule files; academic memory systems are built and validated as retrieval pipelines. We argue the disagreement is about the object itself. Memory content splits by retrieval-reachability: facts the agent knows it lacks can be retrieved, but behavioral constraints th...

### [CPU-First 2-Bit Late-Interaction Reranking for Agent Memory: A Registered Comparison with a Commercial Ranker on Six Collections](https://doi.org/10.5281/zenodo.25703765)

- **Authors:** Heinrich Neb
- **Date:** 2026-12-28
- **Source:** openalex
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** An assistant with a long memory has to find the right note, often on a machine without a graphics card and among texts that must not leave it. We report how far a ranker gets under these conditions. Version 4 of our ranker combines a light first stage with late interaction over token vectors of two bits. Its late-in...

### [QCover: Coverage-Guaranteed Query Synthesis for Knowledge Self-Improvement](https://arxiv.org/abs/2612.44536v1)

- **Authors:** Yang Wei, Haoyu Huang, Yisen Gao, Jiaxin Bai, Yangqiu Song
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** Knowledge bases (KBs), such as knowledge graphs, ground large language models (LLMs) in knowledge beyond their parameters for retrieval-augmented generation and agent memory. Yet LLM-constructed KBs contain defects such as missing and incorrect facts, which persist and degrade downstream performance. Source-checking...

### [Zeta: One Log, Many Consumers -- A Database Family Built for AI Agents](https://arxiv.org/abs/2612.45476v1)

- **Authors:** Gene Zhang
- **Date:** 2026-12-28
- **Source:** arxiv
- **Relevance:** maybe (43/100)
- **Reason:** Peripheral candidate: mentions memory or agents, but not clearly LLM-agent memory.
- **Tags:** agent-memory
- **Abstract summary:** AI agents are becoming a new kind of database user. They build and operate enterprise applications whose business data is as large as any, and they keep state of their own: they explore and back out, keep append-only records of what they did, run everywhere from a browser tab to a cloud fleet, and know the database...

### [GRAM: Geometric Relational Action Model for Robotic Manipulation](https://arxiv.org/abs/2612.40603)

- **Authors:** Yingji Zhong, Xiaoji Zheng, Xiaoyang Guo, Xiaoyu Yue, Jiawang Bai, Jiacheng Wei, et al.
- **Date:** 2026-12-24
- **Source:** huggingface
- **Relevance:** maybe (40/100)
- **Reason:** No clear in-scope primary contribution.
- **Tags:** untagged
- **Abstract summary:** Recent Vision-Language-Action models have achieved strong robotic manipulation performance by predicting future visual goals to guide action generation through inverse dynamics. However, we find that policies learn shortcuts from visual-goal conditioning that limit spatial generalization, and these shortcuts continue to dominate even when additional geometric information is provided. To address this limitation, we...
