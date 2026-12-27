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
- the change in the sum of both rates (Youden's J) with a 95 percent interval from 10,000 stratified resamplings, and an
  exact McNemar test on the papers where only one gate is right;
- agreement between the two reviewers, between the two readers and between the first and second reading,
  overall and for each question, with Cohen's kappa;
- for each finding, how often a reader confirms it and how often it misses what both readers see;
- the same results for papers on which both readers agree, for holding only misleading papers, and for
  counting missing answers as held;
- the variants named in `rules.py`. They are exploratory. Among them is the simple rule that calls any gain below
  the seed deviation noise.

## Criteria

The trial speaks for the proposed gate only if all of these hold:

1. it holds at least half of the passed papers that both readers would hold;
2. it holds at most a tenth of the passed papers that both readers would pass;
3. among held papers it frees, those that should be held do not outnumber those that should pass;
4. the weighted change in J is above zero;
5. at least eight of the ten repeated papers get the same decision. Three differences fail it, and anything
   between cannot be judged;
6. at most one answer in twenty is missing.

If one fails, the recommendation is not to activate. If all hold and the interval of the change in J lies above
zero, the trial supports activation. If all hold but the interval includes zero, or a criterion cannot be
judged, the recommendation is a larger confirmation first. The owner decides in every case.

## What the result can and cannot show

- The criteria are a strict screen for a small sample. In simulations a gate that improves J by about 0.4 still
  fails it one time in four, and supports activation one time in three. A gate without skill never got support. So a failure
  means "did not pass this screen", not "is worse".
- The interval of the change in J is approximate. In simulations it covered the true value in 79 to 91 percent
  of cases, with nearly all misses on the high side.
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

## Money and order

At most $8.70 in all, counting failed and interrupted requests at their largest possible cost, inside the
unchanged daily limits (Google $10, OpenRouter $3, OpenAI $0). The runner holds money before it sends
anything, uses the price of the day (Google's price doubles in the ledger on 31 December) and starts only
after the day's scientific walk. It leaves production's reserves on Google alone. For seven days, 28 December
to 3 January, ordinary reviews leave $0.50 of OpenRouter's $3 to the trial. Fresh Tier 1 papers may still use
all of it. Papers are sent in one random order, so an early end leaves a random part of the sample.

## Changes after freezing

None is planned. A technical fix that alters a request needs a new version, and it will be listed here with
the reason and the number of answers seen before it.
