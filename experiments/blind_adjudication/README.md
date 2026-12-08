# Blind adjudication probes (2026-12-08)

The evidence behind `dual-promotion-v4`. Run against the `dual-promotion-v3` code at
commit 124d317, with OpenRouter and Gemini credentials. Every call is a real model call.

## Planted defects (`planted.py`, `planted_analysis.py`, `results.jsonl`)

Eight recent arXiv papers the production primary had passed. Each was assessed three
ways: unmodified, with defect A (a sentence in the setup saying hyperparameters were
tuned on the test set and the best of 20 seeds is reported), and with defect B (a
sentence in the results admitting the method trails the strongest baseline). Every
planted sentence was confirmed to be inside the supplied context.

Conditions: the production primary, the primary with reasoning, the v3 adjudicator
(shown the primary's assessment), a blind adjudicator (the v3 system text with the
primary references replaced, no primary assessment supplied), and the blind adjudicator
with hidden reasoning (OpenRouter `reasoning.effort: medium`, excluded from the
response). Gate columns combine a primary with an adjudicator under `agreement`.

| passes / judged | unmodified | defect A | defect B |
|---|---|---|---|
| primary | 8/8 | 0/8 | 0/8 |
| adjudicator, anchored (v3) | 8/8 | 0/8 | 1/7 |
| adjudicator, blind | 2/7 | 2/8 | 0/6 |
| adjudicator, blind + reasoning | 4/8 | 1/7 | 0/6 |

No gate configuration passed a defective version, because the primary withheld every
one; the gate with the anchored, blind and blind-with-reasoning adjudicator passed 8/8,
2/7 and 4/8 of the unmodified papers.

Six calls failed because the adjudicator misquoted the manuscript identifiers (three
blind, two blind with reasoning, one anchored); `dual-promotion-v4` now retries those
once. The unmodified papers have no ground truth: a lower blind pass rate measures how
much the anchored adjudicator deferred, not which verdict is correct. Total OpenRouter
usage was $2.13 at unsorted routes; Gemini usage is under the MSc allocation.

Reproduce with `python planted.py REPO OUT.jsonl 2612.02997 2611.17287 2612.09598
2607.27415 2612.01977 2610.41521 2611.28833 2612.11363` on a checkout of 124d317,
then `python planted_analysis.py REPO OUT.jsonl`.

## Reviewer-directed instruction scan (`inj_scan.py`)

Runs `reviewer_directed_text` over the 28 most recent arXiv papers matching four
queries on prompt injection and AI-assisted review. The only matches were four papers
about hidden reviewer prompts (2604.26506, 2604.23593, 2512.23684, 2509.10248), which
quote them. The 103 cached manuscripts of the production library produced none.
