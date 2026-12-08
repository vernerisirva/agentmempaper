# Paper Scout topic rubric

A paper is in scope when its **primary contribution** advances one or more of the
categories below. Judge the contribution, not the vocabulary: a paper that only
mentions agents, uses a language model as a tool, or applies an established method
to a new domain without advancing the method is out of scope. A paper can belong to
several categories. Methodological, empirical, theoretical, benchmark, survey and
negative-result contributions all count when they are about the category itself.

## Agentic AI
Systems in which models act: they plan, call tools, write and execute code, operate
browsers, GUIs or operating systems, or take multi-step decisions in an environment.
Includes agent architectures and harnesses, tool use, multi-agent language-model
systems, agent training, agent benchmarks and evaluations, agent failure analysis,
and the safety, security or reliability of agents when the contribution concerns
agent behaviour.
Excludes: a domain application that wraps a language model in a pipeline and
calls it an agent without contributing to how agents work or are evaluated;
low-level robot control; classical multi-agent systems without learned agents.

## Agentic memory
How agents and language models retain, organise, retrieve, update or forget
information beyond a single context: long-term, episodic, procedural or semantic
memory, experience reuse, memory consolidation, context management for long
horizons, personalisation memory, and parametric or conditional memory
architectures such as Engram and learned lookup tables.
Excludes: generic retrieval-augmented question answering over a document
collection, hardware or GPU memory, and KV-cache compression framed purely as
inference efficiency.

## Deep research
Systems that carry out research: literature search and synthesis agents, report
generation with citations, citation verification, automated scientists that
propose hypotheses or run experiments, and benchmarks for these systems.
Excludes: using a language model to analyse data in one scientific domain.

## Self-improving AI
Systems that improve themselves from their own outputs or experience: self-generated
training data, self-play, self-refinement and self-correction loops, self-modification
of prompts, code, harnesses or weights, self-evolving agents and recursive
self-improvement, including studies of whether such improvement works.

## Reinforcement learning
Advances in reinforcement learning methods, theory or evaluation, including
reinforcement learning for language models (RLHF, RLVR, GRPO-style policy
optimisation), reward modelling, credit assignment, exploration, offline and
multi-agent reinforcement learning.
Excludes: applying an off-the-shelf reinforcement learning algorithm to a narrow
application (networking, marketing, scheduling, a specific robot) without a
methodological contribution.

## Continual learning
Learning sequentially without forgetting: continual and lifelong learning,
catastrophic forgetting, continual pre-training or fine-tuning, knowledge updating
and model editing over time, and continual adaptation at test time.
Excludes: one-off domain adaptation or fine-tuning with no sequential aspect.

## Foundational advances
General advances in how foundation models are built or understood that are not
specific to one application: new architectures and sequence-model alternatives,
scaling laws, pretraining objectives, optimisation for large models, efficient
long-context modelling, and mechanistic understanding of how large models learn
and generalise.
Excludes: compression, quantisation or serving work that only speeds up an
existing model, and vision-only or speech-only architectures.

## LLM training and reasoning
How language models are trained and how they reason: pretraining and post-training
data and methods, supervised and preference fine-tuning, distillation (including
on-policy distillation), alignment training, chain-of-thought and latent reasoning,
test-time scaling, verification and process supervision, and reasoning evaluation.
Excludes: prompt engineering for one application, and evaluations of language-model
opinions, bias or social behaviour that do not concern training or reasoning.

## Out of scope
Computer vision, speech, graphics or robotics work whose contribution is not one of
the categories above; domain applications of language models (medicine, law,
finance, education, recommendation, communications) without a methodological
contribution to a category; social-science studies of language-model use; jailbreak
and attack measurements that do not concern agents; and general machine learning
outside the categories.
