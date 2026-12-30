# December 30 reliability work (2026, UTC)

This is a public engineering and scientific diagnostic, not a promotion decision, pilot
authorization, or new experiment. Base observation:
[main 394f4d5](https://github.com/vernerisirva/agentmempaper/tree/394f4d5c0744ff9574d119e5d8ecdb7037f6fd3c),
[coverage](https://github.com/vernerisirva/agentmempaper/blob/394f4d5c0744ff9574d119e5d8ecdb7037f6fd3c/docs/data/coverage.json),
[Radar](https://github.com/vernerisirva/agentmempaper/blob/394f4d5c0744ff9574d119e5d8ecdb7037f6fd3c/docs/data/radar.json).
No private state was opened and no paid request was sent.

## Discovery

The scientific coverage snapshot at 06:24 UTC marks December 24, 25, 26, 28 and 30
incomplete; this is not five proven empty dates. The [interest report](https://github.com/vernerisirva/agentmempaper/blob/394f4d5c0744ff9574d119e5d8ecdb7037f6fd3c/reports/paper_scout/interest-2026-12-30.json)
actually reports separate successful listing retrievals for 26 (151),
28 (391), and 30 (0 at that early time). This does not establish that the scientific
classifier saw all records or that a same-day zero is final. A rolling incomplete
date is now eligible for bounded history recovery seven UTC dates later rather than
waiting until the 30-day sweep. The first eligibility dates are Dec 31, Jan 1, 2, 4,
and 6. The actual schedule, arXiv availability, and retry backoff determine completion.
One priority date plus one sweep date in the normal two-date run; successful dates,
mature verified scans and existing plan IDs are retained. The existing Catalog, strict
counts/metadata, revision isolation, shared throttling, and cross-track deduplication
are used unchanged. A failed refresh cannot erase a mature verified observation.
No live recovery is asserted until normal serialized backfill publishes verification.

## Budget transition

The existing date switch restores interest to $2.50/UTC day from
December 31; Gemini ledger rates become $1.50/$7.50 per million input/output tokens.
Google $10, OpenRouter $3, effective OpenAI $0 unchanged. History now checks the
actual current list and pending score/text receipts after the transition, not just
a report that may precede the latest intake. Reserved identities and judged abstract
fallbacks are not treated as pending. The $0.50 second-list reserve remains in case
listing coverage is incomplete. Main picks are explained first, then the wildcard
and reserves. At new rates no draft is dispatched unless the hold can also retain
the conservative minimum for a check. This is only an admission floor: the actual
check still needs its own full commitment and no unchecked draft is published.
No new model or cheaper unverified scoring rubric. No score, explanation receipt,
or existing selection is overwritten.

On Dec 30 the daily list used $1.390407 for 914 first scores, comparisons, checks and
explanations including the reviewed section. Unchanged token usage at doubled rates
would cost $2.780814; this is not today's bill or a guarantee. First scores alone
cost $0.8385555 (about $0.001835 per paper at new rates). The 55% tail on a full
$2.50 hold leaves $1.125 for scoring (roughly 610 papers by average cost before
conservative reservations and retries). On high-volume days, later unscored papers
and optional explanations wait; the existing author-abstract fallback is used.
The daily first-score volume and matched demand drive any residual history capacity.
At Dec 30's observed science cost, 40–50 daily completions during the protected trial
and roughly 50–60 afterwards are planning sensitivities, not commitments or new
provider assumptions.

## Routing and financial preflight

[Public endpoint catalogue](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4-pro-0813/endpoints)
read on Dec 30, no authenticated account request: Wafer/MXFP4 listed $0.77/$4.30
and Wafer/US $0.90/$2.60 per million input/output; cache reads $0.274/$0.0873.
Inworld/US and DigitalOcean listed $1.32/$3.96, cache reads $0.044. Both Wafer
variants advertise 1,048,576 context, 943,718 max completion, temperature, reasoning,
max_tokens, response_format and structured_outputs, with 100% listed 30-minute uptime.
These are endpoint metadata, not a guarantee of effective routing or contract validity.
Production has a strict schema, reasoning disabled, 4096 output max, Alibaba excluded,
price sort and normal caps $1.65/$4.95 with zero fixed fee. The tight $0.26/$0.80
limits exclude both Wafer endpoints. Inworld served 38/44 Dec 30 replies, Wafer
1/44, DigitalOcean 5/44. Prior 10-day automatic baseline: Wafer 449/731.
Cache pricing, routing availability, account preferences, endpoint choice and
quantization may matter. The public data does not show candidate elimination or
actual reason for each selection. A lower prompt price does not mean uniformly lower
completion price. The disabled Wafer preference uses provider order with allowed
fallback inside the unchanged parameter and price filters, as documented by
[OpenRouter](https://openrouter.ai/docs/guides/routing/provider-selection).
No experiment or non-operational payload is changed by the flag. Keep it off pending
the approved pilot and independent review, including wrong-route, fallback,
technical error, cost and scientific validity tests.

The [previous public route-pair protocol](../preliminary_reviews/ROUTE_PAIRS.md)
identifies a private lock and does not expose a reproducible financial manifest or
new $9.50 pilot's exact request bytes. Do not edit that frozen lock based on inference.
The offline calculator in this directory separates verified catalogue forecast, for a
specific endpoint or conservative family maximum, from the frozen wire ceiling. It
requires matching SHA-256, strict Wafer-only/no-fallback bounded request, zero request
fee and unchanged wire budget. A current list rate is not a contractual guarantee.
It cannot lower the safety commitment if a frozen request permits a higher price.
Actual amendment requires the original frozen financial record (redacted budget rows
and request hashes suffice for review if computed by the owner), exact endpoint/cap,
remaining approved dependencies, an independent review of old/new totals and a
verified no-change digest for scientific inputs. The $9.50 conditional limit is
not permission to execute now. Do not substitute the separate $8.70 gate trial.

## Evaluation-independence diagnostic

The public Radar yields 45 distinct Dec 29–30 rows with disagreement (24 + 21).
The aggregate science reports give 25 + 21 disagreements; neither proves the
identity of the referenced 44 evaluation-independence objections. The public text
is a reviewer's claim, not a private receipt or ground-truth label. The table
below triages **all 45 visible cases**, with separate full-text checks where
specified. No vote is reversed and no false-rejection rate is estimated.

- R: plausible materially reused learned judge/reward; verify the exact metric,
  validation, result direction and claim.
- S: selection/data overlap or benchmark contamination; distinguish held-out
  instances from repeated selection of the same evaluation panel.
- O: apparent objective-score, reporting-only, actor/grader or common authorship
  confusion; check fixed scorer, data split, leakage, independent outcome.
- M: mixed or unresolved signal/measurement relationship; inspect additional
  comparators and corroboration. Legitimate limitations can coexist with an
  incorrect independence objection.
- N: primarily other methodological issue; inspect exact evaluation signal,
  do not infer reuse from lack of public data or narrow scope.

These are initial routing categories for human investigation, not adjudications.
For the source-checked examples:
* [Cadence, §§2–3](https://arxiv.org/html/2612.46053v1): promotion uses a fixed
  validation world, but evaluation uses separate seeds/worlds; an objective exam
  common to both is not itself reuse of a test panel. One selected revision and
  few runs still limit causal/generalization inference.
* [Incomplete Schemas, Table 6](https://arxiv.org/html/2612.46553v1): the repair
  selected on one set is tested on 200 new facts (47% to 3% for Haiku without a
  schema, one current value). Same authorship alone does not establish material
  evaluator dependence; scorer validation remains a legitimate concern.
* [PodeRUA, §6](https://arxiv.org/html/2612.45377v1): official benchmark success,
  perturbed held-out conditions and real robot results should be distinguished
  from training data generation; evaluate overlap and uncertainty separately.
* [PuzzleMixEscape, Table 4 and Appendix B.1](https://arxiv.org/html/2612.00725v1):
  escape rate is the fraction of episodes meeting the level's escape condition.
  The memory agent selects context, not the escape outcome (52.9 to 57.1%).
  The construct validity of the broader knowing/doing claim is a separate issue.
* [SpeedCUA, Table 4/C2](https://arxiv.org/html/2612.41976v1): 35% vs Skydive 90%
  really is a comparator/overclaim problem, even if a fixed objective success
  check on independent test episodes is not circular.
* [MemGist, Appendix B.5](https://arxiv.org/html/2612.45943v1): three benchmarks
  use a learned judge; PersonaMem and PersonaMem-v2 use exact answer choices,
  so claiming all headline outcomes depend on the same judge is too broad.
  Verify the GRPO reward relation and matched-budget comparisons per outcome.
* [EvoMA, Table 4](https://arxiv.org/html/2612.00098v1): actual human evaluation
  (21 participants, 105 comparisons) reports 70.7% overall for EvoMA. Its small
  sample limits corroboration, but absence of human measurement is not correct.
* [Decision Assistants, §3 and Appendix A](https://arxiv.org/html/2612.37771v1):
  the different-family reader answers verifiable questions; train/test split
  is reported. That is a more meaningful check than changing a prompt on the
  same judge, although alternate metrics can disagree and scope may remain limited.

| Paper | Triage | Check to resolve |
|---|---|---|
| [Cadence: bounded two-tempo recursive self-improvement in language-model agents](https://arxiv.org/pdf/2612.46053) | S/O | Separate promotion world from evaluation seeds; causal scope. |
| [MemGist: Towards Autonomous Hybrid Memory for Large Language Models](https://arxiv.org/pdf/2612.45943) | R/M | Judge reward vs exact-choice outcomes; matched reasoning budgets. |
| [The Cost of Incomplete Schemas: Write-Time Reconciliation in LLM-Agent Memory Systems](https://arxiv.org/pdf/2612.46553) | O | Fixed scorer vs method authorship; 200 fresh facts; scorer validation. |
| [SPECTRA: Structured Pointer Evidence Compilation over Trajectories for Long-Horizon Agentic Memory](https://arxiv.org/pdf/2612.44151) | R | Same teacher-trace judge and final score; frontier construction. |
| [PodeRUA: Pointing and Coding Turn Small VLMs into Robot-Use Agents](https://arxiv.org/pdf/2612.45377) | O/S | Official goal checks vs training rollout filtering; perturbations and independent real trials. |
| [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/pdf/2612.43249) | M | NAVSIM reward alignment vs held-out scenarios; HUGSIM comparison. |
| [Evaluating Real-Time Generalist Gaming Agents Across a Massive Number of Games](https://arxiv.org/pdf/2612.43281) | S | Model-selected games and private contamination claim; finite sample. |
| [FakeWorldEval400: A Contract-Grounded Benchmark for Evaluating Multi-User Coordination in Language Agents](https://arxiv.org/pdf/2612.43175) | O/M | Final-only semantic judge vs tuning; arbitration instability is real. |
| [Sim-to-Real Distillation and Adapter Scaling for Autonomous Laboratory Agents](https://arxiv.org/pdf/2612.44020) | O/M | Simulation execution supervision vs physical LLM grading; domain expert validation. |
| [LongMemEval-S Agent Memory Retrieval Benchmark: 500-Question Evaluation Records for a Local-First Hybrid Memory Engine](https://doi.org/10.5281/zenodo.25658540) | O/N | Session-ID retrieval matches externally labelled task; archived-run comparator. |
| [AdMuse Playable: An Agent for Automated Interactive Ad Production](https://arxiv.org/pdf/2612.42888) | M/N | Internal QA dimensions vs reviewers; CTR and spend confound. |
| [FileMem: Remembering Personal Files at the Right Level of Detail](https://arxiv.org/pdf/2612.42665) | R/M | Same Qwen backbone acting vs judging; confirm whether separately grounded. |
| [Real-Time Computer Use Agents with Asymmetric Self-Play](https://arxiv.org/pdf/2612.41976) | O/N | Objective programmatic grader and data split; table contradicts broad superiority. |
| [Chronicle: A Unified Data, Post-Training, and Evaluation Framework for Real-Time Dual-Brain Voice Agents](https://arxiv.org/pdf/2612.41890) | R/M | First-person experience reward vs final GPT judge; harness comparability. |
| [MetaEnv: Learning to Build an Agent-Native World](https://arxiv.org/pdf/2612.39189) | S | Adapter selection using evaluation samples; transfer certificate limits. |
| [Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent](https://arxiv.org/pdf/2612.36607) | M/N | Converted benchmarks vs training; proprietary model scope. |
| [Decision Assistants](https://arxiv.org/pdf/2612.37771) | R/M | Reader-family reward, independent reader/ground truth; OOD and alternate objectives. |
| [VS-Code Bench: Evaluating Coding Agents as General-Purpose Visual Problem Solvers](https://arxiv.org/pdf/2612.34255) | M | Generator/judge family overlap vs tuning; fixed seed anomaly. |
| [AuraWorld: An Agent Harness for Self-Evolving Code to World](https://arxiv.org/pdf/2612.26709) | R | Checkpoint-selected rubric vs final judges; calibration and three-world scope. |
| [MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages](https://arxiv.org/pdf/2612.27322) | M | Synthetic generator versus learned evaluator; missing controlled baseline. |
| [C^{3}-Edit: Rethinking Complex Instruction-Guided Image Editing across Scenes, Constraints, and Compositions](https://arxiv.org/pdf/2612.16893) | R/M | Optimization and Gemini judge; human alignment not output ratings; metric tautology. |
| [What Memory Do World Models Need?](https://arxiv.org/pdf/2612.13504) | R/S | Same judge for head allocation; tiny three-seed gain. |
| [ParaOmniAgent: Towards Native Omnimodal Agent with Active Tool Use and Parallel Collaboration](https://arxiv.org/pdf/2612.10424) | O/S | Answer matching/IoU objective vs learned judge; verify benchmark split. |
| [Worlds at Anchor: Consistent Multi-Agent World Generation with 3D Anchors](https://arxiv.org/pdf/2612.09618) | R | Shared geometry stack supervises and measures consistency. |
| [Copanion: Towards a Trustworthy Autonomous Research Agent](https://arxiv.org/pdf/2612.04936) | S/R | Official PostTrainBench feedback used iteratively; independent evaluation needed. |
| [DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models](https://arxiv.org/pdf/2612.03900) | R | VideoReward/VA-Judger reward and final scores; external metrics. |
| [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/pdf/2612.02452) | R | DINO/DA3 scoring reuse and known metric blind spots. |
| [Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents](https://arxiv.org/pdf/2612.00978) | M/R | Harness/PPO selection vs benchmark success; Robometer selection result separately. |
| [GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots](https://arxiv.org/pdf/2612.02290) | S | Repeated test layouts and post-evaluation task selection; freeze history. |
| [PuzzleMixEscape: Let Multimodal Large Language Models Explore, Think, and Act](https://arxiv.org/pdf/2612.00725) | O | Agent selects context, simulator decides escape; scope of knowing/doing. |
| [EvoMA: Evolving Entity Memory Agent for Consistent Long Video Generation](https://arxiv.org/pdf/2612.00098) | R/M | Qwen judge reuse and small but real independent human study. |
| [VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation](https://arxiv.org/pdf/2611.38151) | M/O | Executable verifier vs final video metrics and human assessment. |
| [MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds](https://arxiv.org/pdf/2611.36484) | M/N | Trace-based learning vs objective cost; quality/cost controls and sample. |
| [HiMEM: Hippocampus-Inspired Memory Consolidation, Pruning, and Composition for Vision-Language-Action Models in 3D Scenes](https://arxiv.org/pdf/2611.09355) | O/S | Simulator success, tuning vs held-out layouts; small margins. |
| [Behaviour analysis for large language model-driven agents](https://arxiv.org/pdf/2610.32087) | S | Cross-validation reused for selection and inference; post-hoc claims. |
| [Agentic Music Post-Production](https://arxiv.org/pdf/2610.29093) | R/M | Audio-distance selection and metrics; human listening test scope. |
| [Interruption-Aware Recurrent Reinforcement Learning for UAS Navigation Under Temporary Overrides](https://arxiv.org/pdf/2610.28121) | O/S | Task reward vs independent test episodes; one training seed. |
| [Hy-Memory-30B-A3B: Attributed Reinforcement Learning for Long-Term Memory Writing](https://arxiv.org/pdf/2610.22196) | R/M | Frozen judge/answer reward and final scoring; unresolved ranking margins. |
| [PlayPolicy: Dexterity from Supervised Play](https://arxiv.org/pdf/2610.22340) | M/N | World model action selection vs hardware success; provisional results. |
| [Sci$Π$vot: Benchmarking Principal-Investigator Judgment at Pivotal Moments of Scientific AutoResearch Agents](https://arxiv.org/pdf/2610.21082) | S | Model-in-loop benchmark case selection; diagnostic population scope. |
| [Robust Reinforcement Learning for Dynamic Treatment Regimes under Model and Measurement Uncertainty](https://arxiv.org/pdf/2610.22336) | M | Trained adversary vs separate best response; limited clinical simulation. |
| [Writability and the Pathway: A Controlled Study of Knowledge Injection into Addressed Memory](https://arxiv.org/pdf/2610.21553) | N | Restricted initialization and lexical hit vs exact match; not proof of judge reuse. |
| [MemoryCPT: An End-to-End Agent Memory Framework for Cost-Performance Trade-off](https://vernerisirva.github.io/agentmempaper/papers/memorycpt-an-end-to-end-agent-memory-framework-for-cost-performance-trade-off-78281b4a.html) | M/O | Token F1 is objective on held-out data; verify split and judge direction. |
| [FinPerMA: A Theory-Informed, Event-Grounded Personalized-Memory Benchmark for LLM Agents](https://vernerisirva.github.io/agentmempaper/papers/finperma-a-theory-informed-event-grounded-personalized-memory-benchmark-for-llm-agen-05f20596.html) | R/M | Judge scoring preference alignment, synthetic label validation. |
| [AttriMem: Attribution-Guided Process Feedback for Agent Memory Construction](https://vernerisirva.github.io/agentmempaper/papers/attrimem-attribution-guided-process-feedback-for-agent-memory-construction-583ec8e7.html) | R/M | Answer model rewards vs external correctness; GPT scoring gold-coverage dependency. |

The sixteen anonymized paired diagnostic texts in `tests/test_independence_training_selection.py`
are offline regression cases with explicit expected dimension labels. They test structural
coherence and make contrasting scenarios available for a future blinded review. They do
**not** test a serving model's understanding or modify the frozen gate, rubric or verdicts.

## Gate trial

[Last paid trial run](https://github.com/vernerisirva/agentmempaper/actions/runs/52497295487)
closed Dec 29 10:13 UTC with 65/70 primary answers, 24/70 adjudicator answers,
zero listed problems, $2.831218 Google and $1.057458 OpenRouter, $3.888676 committed
of $8.70. Later [16:26](https://github.com/vernerisirva/agentmempaper/actions/runs/52563479155),
[18:52](https://github.com/vernerisirva/agentmempaper/actions/runs/52590200192)
and [21:56](https://github.com/vernerisirva/agentmempaper/actions/runs/52622295426)
UTC runs explicitly refused with no_money_left_today and skipped inference.
No Dec 30 gate run was visible at initial read. Three cron opportunities are
08:10, 11:20, 15:50 UTC, with shared serialized state; their timestamps are not
guaranteed starts. Do not manually dispatch, repeat, change frozen dates, or draw
a scientific conclusion from incomplete pairs. The clock already has tomorrow's
waiting target. Frozen gate file digest validation passes offline.
