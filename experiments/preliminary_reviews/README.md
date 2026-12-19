# Preliminary research reviews · study 1

This study tests how well a reading note helps a researcher decide what to
inspect. It cannot change a science verdict or validate a human review. Keep
the selective scientific experiment and its reserved manuscripts separate.
No provider request or scientific database write occurs in this module.

## Freeze before inference

Use the reviewed version of this document, the evaluator, the exact production
reading-note contract and the provider adapter. Record their Git revision,
the independent sample pin, source inventory, date, routes, model versions
and allocation limits in the private execution record **before the first call**.
Never tune criteria, fill missing cases, retry an ambiguous submission,
change routes in place or remove a paid failure after viewing results.
Preserve superseded freezes and outcomes. A changed contract needs a new study.

1. Establish eligibility on a consistent snapshot. Exclude all protected aliases
   by membership **before reading any judgments**. Also exclude receipt gaps,
   suppression, active claims and missing or ambiguous version bindings.
   Deduplicate transitive aliases across all tracks plus identical source bytes.
   Use verified archived full-manuscript contexts where possible and recent
   unassessed contexts where available. Require complete extraction and ordered
   evidence, the reviewed coverage checks, and an exact version or verified source
   digest. Count inventory exclusions by reason separately. This sample estimates
   performance *conditional on a verified manuscript being available*. A second
   estimate for live arrivals must include unavailable and queued papers.
2. Export the nine metadata keys in `evaluation.KEYS`. Use a bare canonical
   arXiv identifier with the `arxiv:` prefix, the exact evidence context ID,
   versioned identifier or `sha256:` source digest, original publication day,
   subject tier 1–3, reading priority 0–4, page count, research directions
   and sampling flags. Keep reviewer text, prior decisions and notes out.
   Flag earlier assessments as `assessed`. Use `limited` for pre-existing
   methodological concerns and `difficult` for ambiguous contributions,
   uncertainty or disagreement. These flags serve sampling only. Label
   `table`, `math` and `appendix` with `classify_flags` from manuscript text.
   These are cues that require confirmation during source inspection.
3. Use the existing five reading bands independently of the three subject
   tiers. Recent means first published within the seven UTC dates ending on
   the freeze date. All earlier papers count as historical. Paper lengths
   are 1–10 pages, 11–25 and 26 or more. The fixed seed is 20261219.
   The December 19 study targets 76 unique manuscripts plus 24 paired
   comparison requests. This fits one bounded 100-call experiment after
   production. The minimum for a study is 50 unique manuscripts. Include
   the unassessed stratum independently of previously assessed cases.
   A non-pass is a sampling proxy for limitations. Reviewers must check
   whether concerns actually affect the method.
4. The deterministic sampler first covers missing marginal strata, including
   scarce priorities and sampling flags. It then prefers the least represented
   subject tier, joint tier/age/length cell, reading priority and topic, in order.
   Digest order on stage, seed and exact context breaks ties. The same procedure
   independently selects a nested 24-manuscript audit and a 12-manuscript
   matched comparison within that audit. Catalog missing strata and counts
   for both the eligible pool and sample. There is no population weighting.

```python
from experiments.preliminary_reviews.evaluation import freeze, save_panel, load_panel

panel = freeze(eligible_metadata, day=freeze_utc_day)
pin = save_panel(private_path, panel)
# Record pin separately in the approved execution record before calling a model.
panel = load_panel(private_path, expected_panel_id=pin_from_execution_record)
```

The private manifest is exclusively created with mode 0600. It binds the
canonical input inventory digest, selected contexts, audit and match lists,
criteria and route names. Reload with the independently archived pin each
time. A pin obtained from the file being checked cannot prove the freeze.
Revalidate each bound source, current exclusions and complete evidence
context before dispatch. If any eligibility changes, hold that case and
retain it in the denominator. Preserve the manifest out of the public tree.

## Matched requests and accounting

Compare standard Gemini 3.8 Flash low reasoning on the full panel with
GPT-5.4 mini and nano low reasoning on the **same 12** manuscripts. Bind each
to the configured dated model version, identical complete evidence text,
instructions and output contract. Keep results separate from the scientific
and general discovery receipts. No prior review is supplied. A newly
discounted, batch or differently configured route needs its own evaluation.
Twelve comparisons can identify failures and guide later tests. They cannot
establish equivalence, authorize recurring use or qualify a comparator by
borrowing the larger arm's results. If a route fails, continue other allowed
routes within their own remaining ceilings.

There are at most 100 planned calls for the December 19 panel. Use one persistent, pre-reserved task
per frozen panel, route and context. Charge all calls as experimental slots.
Before resuming, restore the latest durable generation and reconcile every
pending provider submission. A missing reply or disputed charge retains
its reservation. Never relabel a different revision or policy as a cache hit.

Pass one row per task to `score(panel, results, audits)`. A missing row is
unobserved. The runner must authenticate and revalidate the model, task,
manuscript, response, evidence ID membership, coverage and settlement
against the durable receipt before producing these records.

| Key | Meaning |
|---|---|
| panel_id, context_id, route | Exact frozen bindings |
| status | complete, invalid response, failed provider call or pending, encoded as `complete`, `invalid`, `failed` or `pending` |
| full_coverage | True only for a complete, verified input with no omitted body or pages |
| seconds | End-to-end request time in seconds, or null if unmeasured |
| input_tokens, output_tokens | Reported counts, null for unmeasured values |
| debit | Settled conservative ledger charge in integer nanodollars, null while unresolved |
| note_id | `note_id(parsed_note)` for a complete review, otherwise null |

Review successes use the full assigned denominator. Technical failure rates
use finished calls, with missing and pending tasks reported separately.
Inclusive unit cost divides all settled charges including failures by complete
reviews only after every liability is settled. Report median and nearest-rank
90th percentile request durations separately from intake-to-publication delay.
The paired table uses the same fixed 12 contexts for each arm, retaining any
failed or missing outputs.

## Independent source inspection

Use `forms(panel, results)` to create the blinded forms for completed,
full-input reviews in the frozen audit. Match the private note to both
its context and digest **before** masking model and provider. Withhold
the panel key, provider identity, former verdicts, sampling flags, other
answers and comparative costs. A reader inspects each output independently
against the exact original manuscript and evidence blocks. Divide the 24
primary cases among at least two independent readers, preferably assigning
the matched outputs of a given manuscript to separate readers. Preserve
each original form and any unresolved dispute privately. Never replace a
failed result with a more convenient manuscript. A second AI family's
assessment remains an AI opinion. Human verification requires its own record.

* Preserve the blind ID, note ID and context ID. Use a distinct reader code
  and record the actual family (`openai`, `google`, `anthropic`, `deepseek`
  or `human`). Inspect original figures, tables, equations and appendices
  where relevant. List decisive one-based manuscript page numbers in
  `pages`. Give the observed comparison, important limitation, page or block,
  and justification for each adverse judgment in `rationale`.
* For each of the seven `grounded` fields, mark true only if its own evidence
  supports the asserted scope, direction, population and numbers. An opportunity
  must be clearly hypothetical and grounded in a reported issue. A valid block
  ID alone cannot establish support. Count distinct invented or unsupported
  factual claims across the note in `unsupported`. A poor citation can be
  ungrounded even when another page supports the fact.
* `central` requires the actual principal contribution. Mark `missed_limitation`
  when a material constraint that changes interpretation or reuse is absent.
  `critical` includes invented decisive evidence, reversed headline findings,
  false claims of validation or a materially misleading central explanation.
* `useful` requires a concrete, bounded reason to read, defer or run a follow-up.
  Score `priority_appropriate` against the stated PhD interests and five reading
  bands after assessing the factual claims. Citation totals, popularity and
  scientific outcomes carry no weight. A useful idea may have weak evidence.
  Any unresolved field keeps the inspection incomplete. Do not guess.

## Predeclared release checks

Apply these jointly to the primary arm. This is a conservative screening rule
for an explicitly preliminary, limited deployment. It confers no scientific
status and cannot automatically enable a workflow.

| Endpoint | Required |
|---|---|
| Representation | 50–100 unique contexts covering each subject tier, both publication ages, all three lengths and all five challenge cues |
| Technical | At least 90% complete reviews and full input coverage for every case |
| Reliability | All liabilities settled, every request timed and p90 at most 120 s |
| Economic | Positive inclusive mean cost at most $0.10 per successful note |
| Inspection | All complete audit outputs checked independently by another family, at least 22 of 24, at least two readers in total |
| Critical defects | Zero |
| Evidence and contribution | At least 90% of all 168 assigned field anchors supported and 90% of 24 contributions correct |
| Research assistance | At least 85% of 24 useful and 80% with appropriate reading priority |
| Adverse observations | At most 5% of inspected papers with unsupported facts and at most 10% missing a material limitation |

The 90% completion target corresponds to the desired Tier 1 service rate
conditional on verified input. A 120 s p90 leaves headroom under the 150 s
request timeout. At the $0.10 unit ceiling, $2 of uncommitted daily capacity
would buy about 20 notes under the same mix. Recheck actual capacity, route
prices, input distribution and reservations on each accounting day. The
quality thresholds allow at most one inspected paper with unsupported facts,
at most two with missed material limitations and zero critical errors.
Missing inspections count against affirmative rates and block a pass for
any completed output in the audit. Uncertainty remains substantial. Even
zero critical errors in 24 independent random observations would have a
one-sided 95% upper bound near 11.7%, and this stratified study is not
a simple random sample. Do not extrapolate its rates to the feed.

Review the original audit evidence, actual costs and matched results before
any limited rollout. Independently require verified credential scope, daily
provider and shared slot enforcement, state restoration, no duplicate
dispatches, unchanged prior scientific records and protected aliases, a safe
rollback and sufficient production capacity. Monitor live Tier 1 waiting
cohorts including unresolved papers. Keep the existing stronger scientific
validation protocol unchanged.

## December 19 execution record

The frozen sample uses 76 complete manuscripts from a pool of 435, with
25, 25 and 26 per subject tier. There were no eligible peripheral papers.
Five previously unassessed sources were included. The matched twelve contain
four papers in each subject tier. The audit sample includes 24 primary outputs.
The frozen panel and full wire commitments are pinned in the runner and
provider ledger respectively. The private snapshot contains all source
bindings. No source text or reviewer forms belong in the repository.

Ordinary operation remains capped at 300 shared slots. On December 19 UTC
only, 57 settled scientific starts and 241 prior non-study slots were already
charged. The 100 frozen single-attempt tasks may use the remaining capacity
up to a combined 398. No other request can use this allowance. The ordinary
walk had already stopped on its next-call OpenRouter ceiling. The 109-case
prompt proxy predicted about $3.81 additional Google use and the previous
mini and nano trials suggested $0.44 for the comparisons. Provider time from
the measured reference cases was about 12 minutes before checkpoint overhead.
These estimates inform feasibility only. They never authorize a dispatch.

The full initial wire reservations would require $7.45 Gemini and $1.50
OpenAI. Use at most 28 new tasks per checkpoint, recomputing actual residual
headroom after each settled group. An offline transaction replay on a copy
of generation 54 reached 398 under all monetary caps. Only the authenticated
single writer with a freshly verified generation may send. Keep unacknowledged
submissions on hold. The original controller, scientific models and frozen
selective experiment do not take part in the study.

## Result and next experiment

The manually executed December 19 study reconciled all 100 requests in private
generation 59. No candidate qualified. Gemini returned 76 valid notes, but
independent AI inspection found only 83 of 168 fields supported by their own
citations. Thirteen of 24 notes had unsupported facts and one had a critical
configuration error. The readers marked a material omission in all 24 cases.
These are blinded AI judgments with no claim of human verification.

On the twelve matched sources, mini and nano returned nine and two valid notes
respectively. The other thirteen responses cited IDs outside the supplied
context. Retain all invalid responses in the denominators and cost totals.
Do not publish the study notes or use them to promote papers.

The isolated `evidence_candidate.py` contract uses local integer references
and one to three exact quotations per field. It checks numbers in their
quoted positions, including signs, percentages and units expressed as percent
symbols. It cannot verify meaning. Independent review remains essential.
The contract has no dispatch or publication path.

An eight-case feasibility screen was selected without replacement from 359
unused contexts. Freeze date December 19 UTC, seed 20261220, sampler stage
`candidate-smoke`, two core, three related and three broader manuscripts.
The private manifest binds inputs and full Gemini 3.8 Flash low requests.
Its independent digest is
`ef10ddf3d413b3b452f5a5a2fd3bfb99764f013ec4a2eca96664d0cdc8896e49`.
Use only after scheduled production and current exclusions have been verified.
Ordinary ledger limits and reservations apply. The December 19 exception
does not apply. At current December rates the sum of maximum requests is
$0.854979. Stop on a technical failure, uncertain charge or identity conflict.

Blindly inspect all eight before considering a larger independent evaluation.
Retain the same percentage thresholds for this feasibility check with all eight
required, at least two independent readers and zero critical errors. Do not
count it toward the predeclared minimum of 50 in a subsequent release study.
No feasibility result, including a perfect one, authorizes activation.
