# Does a 98% primary pass rate mean the papers are good?

**No reliable accuracy estimate is available.** The December 18 bulk run selected unusually relevant papers, Gemini rarely raised a scientific objection, and the independent reviewer sometimes challenged the same evidence. The strongest recurring disagreement concerned whether a system was evaluated using the same signal that trained or selected it. Preserve full manuscripts, independent review and the existing promotion gate. Do not select providers on their promotion rate.

This is an offline analysis of the [December 19 snapshot](https://github.com/vernerisirva/agentmempaper/tree/46c4bf1df92339bf8a41cad9cfb0479c8434e450). The analysis made no external requests, incurred no inference charges and changed no production decisions. An AI reviewer examined partially blinded excerpts. There were no human scientific labels. Intervals below are descriptive 95% Wilson intervals over papers. Closely related papers, shared dates, biased labels and route selection can make the actual uncertainty larger.

## What the production numbers measure

In the [December 18 bulk run](../../reports/paper_scout/operational-metrics-2026-12-18-local-20261218-bulk-1.json), the worker walked 84 candidates and attempted 63. Of 60 valid new primary judgments, 59 passed (98.3%, interval 91.1–99.7%). Of those passes, 11 still needed a second judgment. The 48 completed adjudications yielded 47 promotions and one veto. The uncertain primary brought the completed total to 49. Technical failures were never counted as scientific rejections.

The 60 public cards in the run interval all scored at least 90 for topic relevance, 50 scored at least 95, and all 60 primary judgments reported no evaluation-independence concern. The score is the **public snapshot** value, which can change across discoveries. Of the 63 attempts, 36 came from trending research. Only available manuscripts that cleared identity and coverage checks reached judgment. This selection favors clearly relevant, readable papers. It cannot establish scientific rigor or importance.

| UTC day | Valid primary passes | Vetoes / required reviews completed | Attempts | Incomplete | Completed | Promoted | OpenRouter per completion | Per promotion | Worker seconds per completion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec 16 | 102/105 | 55/101 | 110 | 5.5% | 104 | 46 | $0.02673 | $0.06044 | 26.1 |
| Dec 17 | 62/66 | 3/65 | 72 | 4.2% | 69 | 62 | $0.04068 | $0.04527 | 21.7 |
| Dec 18 | 61/62 | 1/50 | 71 | 28.2% | 51 | 49 | $0.05374 | $0.05593 | 36.8 |

These are all runs each day, including recovery. Resumed reviews explain why new primary and completed review counts can differ. The costs include failed OpenRouter calls. Historical Gemini dollars were unavailable. Dividing aggregate assessment wall time by completions measures worker throughput. A paper's time waiting in the queue is a separate, unmeasured latency here.

### Where the models disagree

Across **483** publicly visible completed pairs from the blind v4/v5 gates, 249 both passed and 10 both returned uncertain. The models agreed on **53.6%** (49.2–58.0%). One double pass was withheld by the integrity scan. The independent reviewer vetoed 224/473 primary passes (47.4%, 42.9–51.9%). The v5 policy usually omits second reviews of primary uncertainty, so these paired outcomes disproportionately represent primary passes. A veto withholds promotion and does not establish that the paper is wrong.

| Evaluation-independence dimension | Primary | Independent adjudicator | Among 224 vetoes |
|---|---|---|---:|
| Concern | None | Major | 220 |
| Signal used to measure performance | Independent | Materially reused | 202 |
| Independent corroboration | Present | Absent | 189 |

The same case can occur in multiple rows. The [rubric](../../paper_scout/promotion_protocol.py) requires a substantive, sufficiently supported contribution and permits appropriate review or theoretical validation. Its two outcomes cannot distinguish an incremental but solid advance from an exceptional one. The [adjudicator instruction](../../paper_scout/promotion_gate.py) emphasizes counterevidence and blocking reasons. The primary has a shorter role instruction. These differences could affect behavior. This observational comparison does not isolate a prompt effect from a model effect.

The recovery team's separate aggregate of private receipts for December 16–19 matched completed blind adjudications conditional on primary pass. Vetoes were 55/90 for Baidu (61.1%, 50.8–70.5%), 1/66 for DigitalOcean (1.5%, 0.3–8.1%), 3/50 for Wafer (6.0%, 2.1–16.2%) and 0/11 for Nebius (0–25.9%). All observed Baidu cases were on December 16. Day, route, manuscript and changing request settings are confounded. These aggregates cannot be reconstructed from public exports alone. Compare routes on the **same frozen manuscripts**, including known defects, before drawing conclusions about quality. The existing [planted controls](../blind_adjudication/README.md) test overt defects under older settings. They do not establish current performance.

## Does the topical screen admit marginal work?

We reran the frozen local classifier over complete listings for December 3 and 7 in the four monitored arXiv categories. The [reference labels](../topic_screen/README.md) came from independent Gemini and DeepSeek classifications with a third model resolving disagreements. The first two agreed on 827/940 inclusion decisions. Training labels also came from Gemini, so shared errors are possible. Recall below is relative to this reference within these two days. The result cannot measure the rest of the literature, other submission windows, revisions or the effects of downstream admission routes.

| Rule | True positives | False positives | False negatives | True negatives | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary admission | 247 | 50 | 121 | 522 | 83.2% (78.5–87.0) | 67.1% (62.2–71.7) |
| Admit everyone at the lower attention floor, hypothetical | 329 | 194 | 39 | 378 | 62.9% (58.7–66.9) | 89.4% (85.8–92.2) |

Actual use of the lower floor requires independent attention. Applying it indiscriminately could bring in 82 additional true matches alongside 144 additional false positives in these listings. Ordinary admission surfaced 133/165 agent papers and 28/34 agent memory papers, but only 18/47 foundational advances and 62/114 LLM training and reasoning papers. These counts allow surfacing under another category. Different topic labels can overlap.

A separate [partially blinded screen](scope.csv) of 30 public titles and truncated abstracts found **15 core, 4 strong adjacent, 4 uncertain, 3 peripheral and 4 outside**. Six were sampled from each of five groups, including the three waiting groups, promotions and disagreements. Seven peripheral or outside cases in this deliberately balanced set (23.3%, 11.8–40.9%) do not directly estimate the rate in the library. Potential distractions included pure inference acceleration, domain exam questions, low-level robot control and agent-oriented serving. Conversely, testing persistent failures in agent-written robot programs is central to agent evaluation. A blanket robotics or application exclusion would lose such work.

## Evidence and criticism

- In 128 sampled pairs, 2,186 primary and 2,438 adjudicator citation references resolved to exported text blocks with matching content hashes. Reconstructing the cited spans checks internal traceability. It cannot verify the underlying PDF, resolve unsupported inference or show that the entire manuscript was evaluated accurately.
- The reviewer inspected [16 cases](evidence.csv), eight each from the promoted and disagreement strata. The reviewer received the primary evaluation and limitations with the two cited blocks having greatest lexical overlap with the evaluation. Additional cited blocks were inspected where needed. The case prompts omitted paper status, votes, score and model names as metadata. Manuscripts and self-identifying text remained recognizable. Of the 16 designs, 14 had clear support for the central reported test or comparison (87.5%, 64.0–96.5%). Two had initially unresolved method names. After unblinding, normalizing spacing and punctuation recovered both terms. This limited check leaves the broader claims and causal interpretations unverified. One case came from the older v3 gate.
- The reviewer judged that 14/16 limitation fields named a concrete validity threat, such as a proxy for human effort, replay instead of live interaction, low absolute success or limited independent testing. Two focused on prerequisites or coverage. Specific caveats alone cannot show whether criticism was proportionate or all important weaknesses were found. One report praised multiple seeds, although the cross-family comparison explicitly used a single training seed. The main comparison did have multiple seeds.
- A supplementary scan looked for distinct percentage values per paper and role in evaluation, alignment, limitations, rationale, blocking reasons and evaluation-independence prose. Eleven of 78 primary values and four of 49 adjudicator values had no exact numeric counterpart in that role's cited blocks. The check ignores signs and units, misses numbers split by extraction and cannot interpret arithmetic. For example, 53/60 supports a stated 88.33% even if the excerpt only gives the fraction. Treat these signals as prompts for inspection. No credible overall unsupported-claim rate follows.
- An inspected disagreement on [SiliconCoder](https://github.com/vernerisirva/agentmempaper/blob/46c4bf1df92339bf8a41cad9cfb0479c8434e450/docs/papers/siliconcoder-learning-to-code-professionally-across-the-semiconductor-design-flow-ac2b9b3e.json) illustrates both risks. The primary described a rise from 52.47% to 70.93% as +18.46%. The difference is 18.46 **percentage points**, about 35.2% relative. The adjudicator attributed final gains to the same verifier used for training selection, but other blocks describe independent execution sandboxes. A full review should check how each benchmark was graded before endorsing that objection. The paper remains withheld.

## Recommendation

1. Keep the existing rubric and blind independent promotion requirement. When the judges disagree, audit the **training signal, final measurement, independence and uncertainty** as separate claims with specific cited blocks. A third reviewer can flag an unresolved dispute for inspection. Do not turn two positive votes into an automatic override.
2. Trial five relevance tiers only in shadow mode. Core work directly contributes to a research objective. Strong adjacent work has a plausible transferable mechanism. Uncertain cases lack enough information. Peripheral work chiefly applies a standard method. Outside papers lack a meaningful connection. Preserve metadata, sample the lower tiers and protect an aging lane. Do not hard-exclude based on these model judgments.
3. Separate scientific soundness, degree of validation, novelty and significance from topical fit, attention and citation impact. This lets a display distinguish important advances, solid relevant work, incremental contributions, promising but under-tested ideas and methodological concerns. Keep insufficient evidence, out-of-scope work and technical failure distinct. Version and validate any new decision policy before activation.
4. Obtain independent expert labels on the untouched evaluation split for support, overclaims and methodological criticism. Include strong counterexamples and compare identical versioned inputs across providers and roles. Prefer cost per grounded, completed review to promotion volume.

## Who reviewed the cases

One OpenAI Codex agent (GPT-6 family) inspected both sets on December 19, 2026. The same agent built the sampling code and had seen aggregate outcomes, examples of public cards and parts of the manifest. The case prompts concealed verdicts and selection metadata, but the reviewer had prior context. This was a spot check with partial blinding. It provides neither a fresh independent replication nor an expert reference standard. No separate inference endpoint, precise model build, sampling settings or standalone reviewer prompt were recorded.

The following instructions reconstruct the review criteria for a second reviewer. They summarize the original task and judgments. They were documented after labeling.

- **Scope** — Read the title and abstract summary. Apply the [topic rubric](../../config/topic_rubric.md) to the primary contribution. Mark direct advances as core, transferable adjacent mechanisms as adjacent, ambiguous cases as uncertain, narrow applications as peripheral and clearly unrelated work as outside. Give one short reason. Keep unusual domains eligible when the underlying research contribution transfers.
- **Evidence** — Compare the primary evaluation summary with the supplied excerpts. Check the central test design or comparison and any distinguishing quantities. Inspect further cited blocks from the same public card if necessary. Mark supported when the design is identifiable in the excerpts and partial when a material detail remains unresolved. Separately mark whether the limitations identify a concrete threat to validity. Record a short observation. Keep unsupported and contradictory claims explicit. Do not equate an omitted excerpt with a defect in the manuscript.

## Reproduction and limits

The [frozen manifest](sample.csv) contains **416 unique IDs**, with 285 audit cases and 131 held out. We reserved one fifth of each ordinary stratum rounded down and every prior topic-control case. The controls include 30 classifier misses and 30 reference negatives absent by canonical ID from the feed. A simulated exclusion by the frozen screen does not prove a specific production run fetched and rejected that paper. No prompt tuning, training or policy changes used the held-out split. Existing population summaries and the pre-existing two-day topic evaluation include some of the reserved papers.

The feed strata include 80 verified promotions, 80 disagreements, 10 uncertain primaries, the one available explicitly insufficient record, 20 technical cases and 50 each from the waiting recent, trending and historical groups. Positive public trend takes precedence, then feed dates from December 13 onward count as recent. This period-specific proxy can differ from operational queue assignments. The remaining 15 cases are arXiv-linked papers from the top 50 citation classics, for future stress tests. Citation counts play no role in scientific labels. The 273 feed records in the audit split cover all eight categories and relevance scores below 90 (38), 90–94 (75) and 95 or higher (160).

The manifest stores public identifiers and paths only alongside split and sampling labels. Keep stratum, publication status, model verdicts, authorship metadata and metrics out of new review prompts. The full 416 is a **sampling frame for evaluation**, not 416 new scientific assessments. Prior reviews were analyzed on their own terms. Only the selected subsets received new qualitative inspection.

Run with the project's Python dependencies and pinned encoder already cached. Use the same classifier code and configuration as the snapshot. From the repository root, an example for later checkouts follows.

```sh
snapshot=$(mktemp -d)
git archive 46c4bf1df92339bf8a41cad9cfb0479c8434e450 docs experiments/topic_screen reports/paper_scout | tar -x -C "$snapshot"
HF_HUB_OFFLINE=1 python -m experiments.science_audit.audit --root "$snapshot"
HF_HUB_OFFLINE=1 python -m experiments.science_audit.audit --root "$snapshot" --blind scope
HF_HUB_OFFLINE=1 python -m experiments.science_audit.audit --root "$snapshot" --blind evidence
python -m unittest discover -s tests -p test_science_audit.py
```

The script draws a fixed sample independently of input order, compares it with the checked-in manifest, checks aliases, recomputes public metrics and tallies the **recorded** annotations. Each interval reports numerator, denominator, proportion, lower and upper bounds. Each annotation records its ordinal, public paper ID and a digest over the task, ID, exact numbered prompt and, for evidence checks, all available cited block texts. The digest bindings were added after labeling and checked against the unchanged prompt text. A different paper, order or input causes replay to stop. The two blind commands reproduce the initial case prompts without displaying those bindings or labels. A new reviewer's discretionary follow-up reading and judgment may differ.
