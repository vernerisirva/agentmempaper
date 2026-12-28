# Gate trial: protocol

Approved by the owner on 27 December 2026. Fixed before any sample paper was sent to a model.
`FROZEN.json` holds the hash of every file here that decides what is asked, of whom and how it is
judged. The runner and a test refuse a changed file. `manifest.json` names the papers only by a hash of
their private receipts, because the site publishes decisions and this sample must stay unknown until the end.

## Question

Does the proposed scientific gate separate papers whose main claims can be relied on from papers whose
main claims cannot, better than the present gate does? A gate that only holds more papers is not better,
so false acceptances and false rejections count together.

Nothing here changes a decision about any paper, and nothing activates the proposed gate.

## Papers

The frame is every paper that the present gate (`dual-promotion-v5`) assessed between 16 December
08:30 UTC, when the present request layout began, and 27 December 09:00 UTC 2026, without:

- the 131 papers with protected outcomes and every other reserved, suppressed or claimed paper. Their
  aliases are removed before any stored outcome is read;
- every paper that earlier studies used (2,341 papers, listed privately);
- manuscripts with text addressed to reviewers.

645 papers remain: 575 passes, 36 papers held by DeepSeek and 34 held by Gemini. `sample.py` sorts them
into seven groups and takes the papers with the lowest hash of a fixed seed and the paper's private receipt.
A draft draw that used public identifiers was discarded before any request, because the site's data could have
rebuilt it.

| Group | Frame | Drawn | Read twice |
|---|---:|---:|---:|
| Passed: mostly theorems and proofs | 35 | 6 | 1 |
| Passed: abstract reports a negative or critical result | 25 | 6 | 1 |
| Passed: no sign of repeated runs or statistics | 114 | 10 | 2 |
| Passed: one or two such signs | 71 | 6 | 1 |
| Passed: three or more | 330 | 12 | 2 |
| Held after DeepSeek's review | 36 | 12 | 2 |
| Held after Gemini's review | 34 | 8 | 1 |

Which papers are strong, weak or borderline is decided by the blind readers, not by the sampler. The
planned confirmation sample of 60 later papers has not been drawn and is not touched. The 60 papers here
become development cases and must be left out of it.

## What is asked

`form.py` holds the questions. Gemini 3.8 Flash and DeepSeek V4 Pro get the same questions, the same
manuscript text and the same technical settings as in the present gate. Neither sees the other's answers,
the present decision or a paper's group. Both always answer. Each request's hash is in `manifest.json`.
The runner sends a request once, plus one retry in a later run after a broken answer format or a failure in
transport.
Ten papers are read again on a later day with the same request. The host that served DeepSeek is recorded.

The present gate is not paid for again. Its stored decision on the identical text is used.

## How answers become a decision

`rules.py` does this. One reviewer is enough to hold a paper. The findings that hold a paper are of three kinds.

- **Contradiction**: the paper's own numbers or text speak against a main result, a reported check fails,
  a selection is denied or hidden, an independent measurement contradicts a reused score, or the text
  instructs reviewers. Category: misleading or unsupported.
- **Missing support**: the reported evidence is about something else than the main claim, or a step that the
  main theorem needs is missing or wrong. Category: misleading or unsupported.
- **Insufficient evidence**: the most important stated result cannot be told from chance, a model judge
  that nobody checked decides the headline, one evaluator both steered and scored the system without an
  independent measurement, the method or evaluation is inadequate, or there is no contribution beyond the
  cited work. Category: inconclusive.

Every other finding is shown as a limitation. If one reviewer has no usable answer and the other does not
hold the paper, there is no decision.

### Statistical variation

A gain smaller than the spread between seeds is not by itself insignificant. What counts is the
uncertainty of the difference, which shrinks with the number of repeats and with pairing. The rule uses,
in this order:

1. the paper's own 95% interval or p value of the difference;
2. six or more repeats that all point the same way (sign test, p < 0.05);
3. a standard error computed from the printed spreads and numbers of repeats. Standard deviations,
   standard errors, half intervals and ranges are converted first. The interval uses Welch's degrees of
   freedom. A single run can borrow the spread printed for the same system and measure. If only one side has
   a printed spread, it stands for both sides and counts as one estimate;
4. otherwise no verdict, also when a printed number is unclear or its unit does not fit.

A result counts as *established* above the 95 percent point. It counts as *unresolved*, and can hold a paper,
if the paper's own test does not separate the sides or if the difference is below one standard error. Between
one standard error and the 95 percent point it is called *weak* and only shown. When the comparison is paired but only unpaired
spreads are printed, the computed error is too large, so there is no verdict. A claim that there is *no*
difference is never held for a missing test. Statistics that are not reported are shown, not held.

Only the most important stated result can hold a paper this way. A weak secondary result is shown.

## Reference judgment

Two AI readers (Claude Opus and Claude Sonnet, a different model family from both reviewers) read every
manuscript separately. They get the text under a code and know neither decision, group nor answers.
They first choose one of four categories with evidence (`READERS.md`). Only after that is saved do they
get the questions about single findings (`READERS_PART_2.md`), so those questions cannot steer the category.
The wording of the four categories comes from the owner's request and is shared with the form's last question.
The main rule does not use that question.

"Should pass" means well supported or useful with limitations. "Should be held" means inconclusive or
misleading or unsupported. If the readers disagree on that, a third blind reader (Claude Opus,
`THIRD_READER.md`), who sees both sets of reasons without their authors, settles it from the manuscript with
quoted passages. If they agree on it but not on the category, the more critical category counts. The code
derives this and refuses anything else. The judgments are hashed before they are compared with any gate.

These readers are models too. They are not ground truth, and the owner can check any case from the
quoted passages.

## Analysis

`analysis.py` is fixed too. It reports:

- confusion tables, false acceptance and false rejection rates for both gates, as counted and weighted back
  to the frame, because held papers and rare kinds were deliberately drawn more often;
- the change in Youden's J, which is one minus both error rates, with a 95 percent interval, and an exact
  McNemar test on the papers where only one gate is right. The interval comes from 10,000 draws of a Dirichlet
  posterior for each group with a prior worth one paper, weighted to the frame. Plain resampling was replaced
  before any sample paper was sent, because simulations showed its upper end to be too low, which could have made
  an inconclusive result look like evidence against the gate;
- agreement between the two reviewers, between the two readers and between the first and second reading,
  overall and for each question, with Cohen's kappa;
- for each finding, how often a reader confirms it and how often it misses what both readers see;
- the same results for papers on which both readers agree, for holding only misleading papers, and for four
  ways of counting missing answers;
- the variants named in `rules.py`. They are exploratory. Among them is the simple rule that calls any gain below
  the seed deviation noise.

## Acceptance criteria

The first three were approved with the trial, the others are added here. All six must hold:

1. the proposed gate holds at least half of the passed papers that both readers would hold;
2. it holds at most a tenth of the passed papers that both readers would pass;
3. among held papers it frees, those that should be held do not outnumber those that should pass;
4. the weighted change in J is at least 0.10;
5. at least eight of the ten repeated papers get the same decision. Three differences fail it, and anything
   between cannot be judged;
6. at most one answer in twenty is missing.

## Smallest improvement that matters

A gain of 0.10 in J. It means, for example, that of 100 papers that should be held ten more are held, while no
more good papers are lost. Changing the production gate splits the archive into papers judged by the old and by the
new rules, and a smaller gain would not be worth that. The value is a judgment, set before any sample paper was sent.

## Expected power

`power.py` simulates whole trials with known error rates and judges them by the frozen rules. The table assumes
that 30 percent of the present passes and 65 percent of the present holds should be held, that the new gate holds
6 percent of good papers, that both readers agree on 80 percent, that nine of ten repeats agree and that 2 percent of
answers are missing (800 trials a row). It also assumes that the two gates err independently on papers of the same
quality, and it takes the readers' judgment as the truth. "True change" therefore means the change that these
readers would find in the whole frame. They make errors too, so the real power is probably lower.

| True change in J | Shown to be better | Better and all criteria met | Inconclusive | No meaningful gain | Shown to be worse |
|---:|---:|---:|---:|---:|---:|
| 0 | 3% | under 1% | 85% | 9% | 2% |
| +0.1 | 11% | 2% | 84% | 4% | under 1% |
| +0.2 | 28% | 9% | 71% | 1% | 0% |
| +0.3 | 51% | 20% | 49% | under 1% | 0% |
| +0.4 | 74% | 39% | 26% | 0% | 0% |
| +0.5 | 91% | 56% | 9% | 0% | 0% |

The standard error of the change is about 0.16 here. It is about 0.14 if 45 percent of the passes are weak, and 0.20 to
0.23 if only 15 percent are. So the trial can reliably show only a large improvement: 80 percent power needs a true
gain of about 0.4 to 0.45 with many or some weak passes, and with few of them even 0.5 is shown only three times in four.
**An improvement of the smallest meaningful size will most likely end as inconclusive.** The interval
held the true value in 91 to 98 percent of the trials of every scenario. A gate with a true gain of 0.1 or more was
called worse in under 1 percent, and one that is exactly as good as the present gate in at most 4 percent.

## What each outcome means

The conclusion has two separate parts. `evidence` comes only from the interval of the change in J, `screen` only
from the six criteria.

| Evidence | When | What may be said |
|---|---|---|
| better | the whole interval is above 0 | The proposed gate discriminates better. If the screen is met, the trial supports activation. If not, the report names the criterion that is not met or cannot be judged |
| inconclusive | the interval includes 0 and reaches 0.10 or more, or too few papers have every answer (fewer than 48, or fewer than half of any group) | The trial cannot tell. **This is not evidence that the proposed gate is inferior.** Nothing changes, and the report says what a larger confirmation would need |
| no meaningful gain | the interval includes 0 but stays below 0.10 | An improvement worth a change is unlikely |
| worse | the whole interval is below 0 | The proposed gate discriminates worse. Only this counts as evidence of inferiority |

A missed criterion alone never means "worse". It means that the gate as it stands did not pass this screen. The
report states the estimate, its interval and the evidence label together, and never a missed criterion alone.

Whatever the outcome, the owner decides. No code path activates the proposed gate.

## Missing answers

- A request that fails, or whose answer breaks the format, gets one retry in a later run. After that the answer is missing.
- The main comparison uses only papers with an answer from both reviewers. A paper that one reviewer holds is left
  out too when the other's answer is missing. Otherwise only passes could go missing, which would favour holds.
  The weights are computed from the papers that remain.
- Four further comparisons show how much missing answers could matter: all such papers held, all passed, all
  counted for the new gate and all counted against it.
- Every missing answer is listed with its technical reason. More than one in twenty fails criterion 6, which speaks about
  reliability, not about judgment.
- If the money or the days run out, the unsent papers are a random part of the sample. Below 48 complete papers,
  or below half of any group, the evidence is inconclusive, whatever the numbers say. Otherwise a group
  whose papers fail together, such as very long ones, could leave the weighting unnoticed.
- A repeated paper counts for repeatability only when all four of its answers arrived.
- The readers' judgments cost nothing, so a missing one is made up. The analysis refuses to run without all of them.

## Money and days

At most $8.70 in all, counting failed and interrupted requests at their largest possible cost, inside the
unchanged daily limits (Google $10, OpenRouter $3, OpenAI $0). The technical tests count too. The runner
holds money before it sends anything, and a hold is never larger than what is left of the $8.70. It uses
the price of the day (Google's price doubles in the ledger on 31 December) and starts only after the day's scientific
walk. It leaves production's reserves on Google alone.

The runner may work on more days than production reserves money for. This is intended:

| Days | OpenRouter | Why |
|---|---|---|
| 27 December | only what production left | The technical tests and the first Gemini readings, before Google's price rises. Production had finished |
| 28 December to 3 January | ordinary reviews leave $0.50 of the $3 | The seven approved days, ten DeepSeek papers a day |
| 4 and 5 January | only what production left | Retries and repeats that are still open. Nothing is reserved |

The days at both ends add time, not money. Every request on any day counts against the same $8.70. Google requests are
always paid from what production, recovery and the reading list leave free. On all days fresh Tier 1 papers may
use the whole $3. Papers are sent in one random order. The runner stops for good after 5 January or once every answer
has arrived.

## What else the result cannot show

- Criteria 1 to 3 and the McNemar test describe this sample, in which held papers and rare kinds are
  overrepresented. Only the weighted rates describe the frame.
- The reference measures whether claims are supported. The present gate also asks for contribution, positioning
  and stated limitations, so some of its justified holds count as false rejections here.
- The rule is harder on papers that print a test. A printed p of 0.06 can hold a paper, while similar evidence
  that must be computed from standard deviations is only called weak. Results are therefore also shown by
  the kind of evidence behind them.
- The present gate's own repeatability is not measured. Some papers on which the gates differ may be rerun noise.
- If the paper does not say that runs were paired, they are treated as separate, which overstates the error of a
  paired comparison.
- DeepSeek is served by different hosts, which have differed before. The host of every answer is shown.

## Technical tests before freezing

Two papers from earlier work were read by both reviewers on 27 December to test the form. All four answers were
valid at the first try, and the copied numbers matched the papers. Three questions were made clearer because of
what the answers showed: a benchmark's own published grader is now an answer of its own, a score without a comparison
should no longer be listed as a result, and the scorer question names the result it is about. The same two papers were
then read again with the clearer questions. All four answers were valid, the grader was recognised, and an unchecked
side measure no longer held a paper. Neither paper is in the sample. The two tests cost $0.19, which counts
towards the $8.70.

## Changes after freezing

A technical fix that alters a request needs a new version, and it will be listed here with the reason and the
number of answers seen before it.

**28 December 2026, the sending order within a day.** 40 Gemini and 10 DeepSeek answers had arrived. Nobody had
looked at any of them, only at counts, costs and failures. The random order still picks each day's ten DeepSeek
papers, but the longest of them is now sent first. A request has to fit into what the earlier ones left of the
day's money. In queue order the last long paper often did not fit, so mostly long papers would have stayed
unread, and the unsent papers would not have been the random part that "Missing answers" describes. No question,
request, sample, rule or limit changed. All other text here is as it was frozen in commit 37ca82115955.
