# Selective scientific review, version 1

This document and the code at their first merged revision are the frozen protocol for
`selective-shadow-v1`. Freeze follows offline regression and independent review.
The experiment is off by default. It cannot issue requests, change production
eligibility, create a verified promotion, write a receipt or publish its results.
The production worker continues to use the v5 gate. No production model, price,
daily allocation, discovery filter or circuit breaker changes.

## Reproduce the development analysis

Use the verified December 19 generation 52 private snapshot from a protected
location. The code only opens SQLite in read-only mode. No keys are needed.

```sh
PAPER_SCOUT_SCIENCE_POLICY=selective-shadow-v1 python -m experiments.selective_validation.replay /path/to/snapshot
```

The [development panel](development.csv) pins 109 manuscript contexts from the
[existing split](../science_audit/sample.csv). The replay checks immutable membership,
verifies both original scientific roles, rebuilds the exact independent mini request,
and checks its binding to the settled provider record and typed result. The historical
mini experiment retained validated parsed outputs, without raw response text.
Only the original scientific receipts support byte-level response revalidation.
Reject a partial or ambiguous panel. Never derive new categories from old binary votes.

| Retrospective routing | Requested / 108 valid pairs | Historical thirds found | Historical USD for available thirds | Extra objections in joint passes |
|---|---:|---:|---:|---:|
| Binary disagreement only | 19 | 19 | 0.344 | 0 |
| Plus random audit | 26 | 26 | 0.433 | 4 |
| Plus independence and evidence checks | 39 | 38 | 0.732 | 11 |
| All valid pairs | 108 | 107 | 2.644 | 34 |

One invalid mini response remains a technical failure. Its cost is included in
$3.176921 for all 109 regular independent calls. One paper lacks a DeepSeek opinion.
These are final, post-retry opinions. Attempt and first-response failure counts
are separate. Provider prices and manuscript mix vary.
An objection is a review signal. The independently inspected comparison groups
include three concerns about the main claim in 20 Gemini–mini joint passes.
None of those three would be escalated by the selective rule on the old fields.
There is insufficient evidence to activate this route. Keep it as a candidate.
No model votes are human labels.

## Frozen candidate and comparators

Give Gemini 3.8 Flash and GPT-5.4 mini (2026-03-17) the identical complete verified
manuscript, current rubric and a separate discovery assessment. Do not send one
review to another family. Score all primary uncertainties independently in this study.
Model-specific transport formatting can only narrow the wire schema if full local
validation still runs. A new task binds the context, policy, output schema, family
and instruction. Verify returned model, provider, request and completion before use.
The transport must supply authenticated provenance. Merely constructing an offline
envelope does not establish that a provider served it.
This first experiment defers even a wholly omitted references page. Report this
conservative coverage exclusion separately from scientific decisions.

Use DeepSeek V4 Pro 0813 when any of these apply.

- Binary or category disagreement, different anchors, low confidence, independence
  concerns, discrepant material reuse, mixed or contrary corroboration.
- Evidence-ID Jaccard similarity at most 0.20. This is a review trigger only.
- An unsupported central claim, methodological threat, weak or contradictory
  evidence, ambiguous grounding, or uncertainty about a consequential conclusion.
- The first eight hex digits of SHA-256 of `selective-v1|` plus the source hash,
  interpreted as an integer modulo 100, below 5. This samples agreements and keeps
  the decision stable across aliases and retries.

A missing required opinion defers the case. A third opinion never cancels a
material objection by majority. A low-overlap or random audit can clear only with
matching, supported judgments. Other conflicts require a human. Stronger OpenAI
review is an advisory sensitivity analysis only. It cannot add another model family.
When the mini budget is exhausted, defer. Compare replacing mini with DeepSeek
offline, with the same evidence standard. It cannot simultaneously fill a third
seat. Do not enable this option without its own valid paired evaluation.

Primary comparator is the unchanged Gemini–DeepSeek gate with its conditional
independent audit of uncertain primaries. Secondary comparators are disagreement-only,
disagreement plus audit and all three. Compare the same manuscript hashes.
Do not score a missing judgment as agreement. Report the first response,
technical failures and all attempts including failures. Reuse an old judgment only
for a byte-identical task. Score the enriched contract separately.

## Category definitions

A means the stated central claims stand on adequate evidence. B identifies a
worthwhile measured result with material limitations. Both independent reviewers
must identify the supported contribution, limitations, unsupported extension and
traceable evidence for B. C records a promising direction awaiting validation.
D means a material defect or missing scientific support defeats the claim.
C and D have no promotion meaning. Identical anchors cannot establish semantic
agreement. A human must verify agreement on scope, direction, effect and population
before any B publication. Never show B, C or D as a verified pass.

Manuscript unavailable, technical failure, deferred review, incomplete coverage,
revision, missing receipt and outside scope remain distinct non-scientific states.
A revised version needs its own assessment. A technical issue cannot become D.
Keep reliability, usefulness, novelty, topical fit, citation impact, popularity
and assessment confidence separate. Citation and attention measures are excluded
from voting. Preserve all prior judgments with their original policy and version.

## Protected evaluation and stop rules

1. Complete offline tests, freeze this protocol, and archive the reviewed revision.
   Do not tune on any of the 131 held-out outcomes. Development calibration comes
   first. Resolve the three flagged joint passes with experts and confirm reviewers
   can consistently distinguish an overclaim from an unsupported underlying effect.
2. Before spending, count mechanical availability once without revealing paper
   identities or decisions. Report all 131 reserved units in the denominator,
   including missing manuscripts, missing exact contexts, and topic-only controls.
   Do not replace unavailable units. Deduplicate aliases and versions. An unavailable
   manuscript cannot count as a scientific failure. Never infer quality for a
   topic-control record from its inclusion status.
3. Two independent human readers blind to model names, prior verdicts and queues
   record the central claim, any supported narrower result, decisive evidence,
   serious methodological threats, overstatement, missed limitations and A–D or
   unresolved. Record pre-resolution labels. Resolve conflicts with a third human
   who gives written evidence. If experts or adequate coverage are unavailable,
   report the unmeasured endpoints and retain the protected set for one scored run.
4. Lock references before unblinding outputs. Run each policy once on identical
   eligible contexts with private append-only task IDs, UTC reservations and
   provider-specific commitments. Resume only missing tasks. Preserve failed
   attempts and all unresolved liabilities. No experimental results may alter
   production scientific tables or availability. If more data are needed, reserve
   a separate prospective panel rather than adapting to this holdout.
5. Independent scientific review follows scoring. Shadow comparison on live arrivals
   follows a successful review. A bounded pilot requires the safety gates below.
   Start at most ten cases, recheck every receipt and website label, then expand
   only after verifying persistence and reconciliation. Permanent deployment
   requires separate explicit approval.

### Predeclared endpoints

Use the paper as the unit. Count each applicable error once per manuscript.
The one-sided 95% exact binomial upper limit from [criteria.py](criteria.py)
must be at or below every applicable threshold. Report missing denominators as
unmeasured and imprecise results as inconclusive. Require zero critical errors
(invented decisive evidence, unsupported serious conclusions displayed as A, or
an unreviewed B). Show unresolved cases separately and repeat the analysis
counting unresolved cases adversely. Require both analyses to meet the thresholds.

| Error | Denominator | Upper limit |
|---|---|---:|
| A with unsupported central claim | All proposed A | 5% |
| B without a defensible, evidenced narrower contribution or explicit boundary | All proposed B | 5% |
| Useful finding missed, including unresolved deferrals at study close | Human A or B with a manuscript | 15% |
| Wrong, unlocatable or non-entailing decisive evidence | Candidate A and B combined | 5% |
| Unsupported material blocking criticism | Papers with material blocking criticisms | 10% |
| Central overstatement remains in wording presented as supported | A and B | 5% |
| Missed material methodological limitation | Reference cases with material limitations | 10% |
| At least one invalid first response | Each requested role separately | 5% |
| Unresolved technical failure | All eligible attempted papers | 5% |
| Opposing independent binary decisions | All pairs with valid first decisions | 30% |

Disagreement measures escalation load. It cannot establish truth. Report paired
differences from production for false support and missed useful work, with 10,000
paired bootstrap draws by paper, seed 20261219, and equal-tail 95% intervals.
Compare final outcomes within seven UTC days of each paper's first task. Count
production pass as a claim of full support and a surfaced contribution, A as
full support and surfaced, B as surfaced only for its explicitly limited claim,
and C, D and every pending status as unsurfaced. A missed-usefulness numerator
requires a human A or B with no corresponding supported contribution surfaced.
For paired false support use the same denominator of all eligible manuscript
pairs, scoring one if either a full claim or the narrower published B claim lacks
support. For paired missed usefulness use the same human A/B denominator.
Compute candidate minus production. No observed increase in false support is
acceptable. A zero denominator in either arm or a resample is inconclusive.

After reference lock, separate human scorers independently inspect anonymized,
randomly ordered policy outputs against the same source and reference, with
model and vote history removed. They verify the actual wording, evidence and
limitations. Resolve scorer disagreements by the same third-reader procedure.
For each endpoint exclude unresolved references or scores from the primary
estimate. For the adverse analysis add each unresolved applicable case to both
the denominator and error count. When applicability is unknown, assume applicable.
For paired comparisons assign the adverse outcome to the candidate and the
favorable outcome to production on the unresolved cases. No AI-only reference
can release this gate. Report raw counts by
domain, age, length and source stratum. Do not generalize selected strata to
the feed. Related papers, multiple endpoints and reader bias limit precision.
With zero events, 59 independent examples are needed for a 5% upper bound.
Even a clean result on this reserved set may require new prospective examples.

### Operational gates

Before a pilot require seven complete UTC days of shadow accounting with zero
limit breaches, unresolved provider liabilities, duplicate dispatches, changed
historical receipts, missing protected aliases or unplanned public changes.
Reconcile all runs against the same single writer. Count successful final
decisions only. Report technical failures, deferrals and human queues separately.
Count every benchmark request against the 300 daily slots shared with production
paper attempts. Two fresh shadow calls per paper permit at most 150 papers even
before third reviews, retries or competing live work. Use observed shadow costs,
service time, queue mix and availability to size a pilot. Only after a safe pilot
can authorized production count one model-consuming paper as one attempt.
For expansion, target at least 170 measured completions per day on average with
inclusive cost at most $18/170 per completion, within $10 Google, $5 OpenAI,
$3 OpenRouter and 300 daily starts. No daily budget transfers. Time and tokens for retries,
third opinions and random audits count. Measure wall time and age of waiting
papers as well as time to completion. The reliability gates outrank capacity.
A forecast, discounted price or simulated week cannot satisfy a live gate.
