# Blinded provider comparison, December 19, 2026

**Keep Gemini 3.8 Flash and DeepSeek V4 Pro as the production pair.** GPT-5.4 mini was economical and usually met the response contract. Its frequent disagreement with earlier vetoes needs independent scientific resolution. Nano failed too many identity and output checks. This experiment has no promotion path.

## Sampling and controls

We drew from the audit side of the [416-paper manifest](../science_audit/README.md), excluding its 131 reserved cases. We matched immutable private receipts to public cards by paper, source hash, assessment time and evidence context. We required a unique, successful blind receipt with the production pair, passing coverage and zero omitted body characters, a public arXiv source and a distinct manuscript hash. This yielded **14 promotions, 14 disagreements and three uncertain primaries** in the deterministic draw. The earlier judgments came from December 1–18. We did not pay to repeat DeepSeek judgments.

The models saw the versioned evidence blocks in full, role instructions and bounded coverage fields. They did not receive another reviewer's verdict or the sampling stratum. The documents themselves can identify authors and research groups. We used low reasoning effort and structured output, with local identity, evidence and response validation. OpenAI used pinned March 17, 2026 snapshots of GPT-5.4 mini and nano with storage disabled on chat requests. The wire schema omits an unsupported uniqueness keyword. Local validation still enforces the original contract.

## Direct observations

| New role | Valid / sent | Pass / valid | Input tokens | Output tokens | Mean seconds | Conservative USD |
|---|---:|---:|---:|---:|---:|---:|
| Mini independent | 31/31 | 26/31 | 1,003,662 | 22,441 | 4.36 | 0.853731 |
| Nano independent | 22/31 | 7/22 | 1,003,662 | 25,592 | 5.64 | 0.232722 |
| Mini primary | 11/12 | 7/11 | 418,776 | 12,183 | 5.92 | 0.368906 |
| Gemini independent | 12/12 | 9/12 | 476,973 | 10,759 | 8.04 | 0.542050 |

The last two roles used the first 12 cases. Nano failed seven identity checks and two other response checks. Mini failed one identity check as primary. All consumed usage counted, including failures. The 95% Wilson interval for **response validity** was 89.0–100% for mini independent and 53.4–83.9% for nano independent. Mini cost $0.02754 per valid independent response, nano $0.01058. Zero OpenAI cached prompt tokens were reported. Mini's independent input count was 73.1% of the original Gemini primary input count on these cases. Tokenizers, role prompts and coverage serialization differ.

| Paired judgments with valid decisions | Agree | Both pass |
|---|---:|---:|
| Earlier Gemini primary and earlier DeepSeek | 16/30 | 14/30 |
| Earlier Gemini primary and mini independent | 27/31 | 25/31 |
| Earlier Gemini primary and nano independent | 9/22 | 7/22 |
| Mini primary and Gemini independent | 10/11 | 7/11 |
| Mini primary and earlier DeepSeek | 8/10 | 5/10 |
| Earlier DeepSeek and mini independent | 16/30 | 13/30 |

Three reviewers agreed on 13 passes and one uncertainty among 30 complete triples. Mini would have accepted **12 of 14** earlier DeepSeek vetoes of a Gemini pass, and withheld one previous joint pass. Selecting a cheaper judge for routine cases or using a two-vote override could materially change decisions. One uncertain primary had no earlier second opinion. Paired denominators vary with eligibility and validity. The table counts votes before final integrity checks.

These comparisons test agreement on a disagreement-enriched set. They cannot establish accuracy, causal route effects or a population promotion rate. Even a perfectly parseable response can misread a paper. [Evidence checks](../science_audit/README.md) show why expert labels are needed.

## Batch and screening

One [OpenAI Batch](https://developers.openai.com/api/docs/guides/batch) request reconciled all 36 items, with no pending charges. Six repeated the exact mini independent payloads for the first six previously assessed manuscripts, including older work. Four decisions matched and two changed from pass to uncertain. This small repeat shows variability. It cannot isolate a Batch effect. The six used 213,869 input and 4,238 output tokens.

The other 30 requests used the [partially blinded scope cases](../science_audit/scope.csv), title and abstract excerpts only. They consumed 6,608 input and 2,296 output tokens. Mini matched 17/30 five-way labels and 19/30 binary core-or-adjacent labels. It placed **all 30** in the top two tiers, including four previously marked outside. These labels are AI opinions without expert adjudication. This version would save no reviews on these cases. Keep the local admission rule and preserve uncertain cases.

[Standard OpenAI prices](https://developers.openai.com/api/docs/pricing) give $1.455359 for 74 synchronous calls and $0.194761 for the batch at full rates. The published 50% discount implies $0.097380 for the batch and $1.552739 in total. The ledger conservatively counted $1.650120. [Google list prices](https://aistudio.google.com/docs/pricing#gemini-3.8-flash) give $0.398076 from the visible tokens. With no separate thinking count the ledger charged the entire output allowance, $0.542050 including input. These are nominal estimates. Neither provider confirmed incremental billing or grant coverage.

The [capacity scenarios](../scout_capacity/results.md) intentionally predate this trial. Their hypothetical 5% OpenAI failure rate is especially optimistic for nano, which failed 9/31. They also assume token-based pricing and immediate discounts. Current reservations require more headroom. **Do not use the 200+ scenarios as deployment forecasts.**

## Reproduction and restart safety

- In an isolated checkout of this experiment, put the [dated public inputs](https://github.com/vernerisirva/agentmempaper/tree/46c4bf1df92339bf8a41cad9cfb0479c8434e450) at that checkout's own `docs/`. Supply its repository root as `public` to `openai_batch.items` and a separate private snapshot directory as `root`. The latter contains the corresponding historical receipts. `benchmark.cases` reads public cards relative to the code, even when scope cards come from a different directory. The public manifest alone cannot reproduce private context or new judgments. `cases` and `payload_for` can construct requests offline. Use the same frozen files through reconciliation. No key is required to run the regression tests.
- A paid run requires the production writer lock or equivalent exclusive operation, a durably checkpointed UTC reservation and an active provider ledger. Issue each synchronous request at most once, recording the judgment privately. Use a fresh credential directly in memory. Do not retry unknown outcomes. These experiments never run from ordinary discovery or CI.
- Stage all Batch items in one transaction. The single-use sender checks that the private snapshot with the submitting marker and individual commitments has been published before upload. After an interrupted acknowledgement, locate the unique remote job by marker and link it to the persisted intent. If identity is ambiguous, keep the commitments and investigate. Do not submit a replacement.
- A later exclusive worker can reconstruct the identical items, verify the job and settle responses by ID. Persist the reconciled snapshot and verify it after restore. A terminal job with an error file remains marked unresolved even if some or all individual charges settle. Inspect each commitment. Missing or contradictory usage must remain held.
- The pilot used 122 benchmark slots and generated no new production scientific decisions. It was operator-driven. Recurring OpenAI adjudication and automated Batch submission remain disabled.
