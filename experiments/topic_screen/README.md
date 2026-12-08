# Topic screen: training data and held-out evaluation

The research monitor decides which new papers enter the library. Until December 2026 it
compared each abstract with a few hand-written topic descriptions. A review found that
this missed most in-scope work, especially agent papers. This folder holds the data and
script behind its replacement, the per-category classifiers in
[config/topic_head.json](../../config/topic_head.json).

## Scope definition

[config/topic_rubric.md](../../config/topic_rubric.md) defines the eight categories and
their exclusions. A paper is in scope when its primary contribution advances a category.
The rubric was the labelling instruction for every label below.

## Data

| File | Contents |
|---|---|
| `train.jsonl.gz` | 12,451 arXiv submissions to cs.AI, cs.CL, cs.LG or cs.MA, 2 November to 7 December 2026, excluding the held-out days. Title, abstract and categories. |
| `heldout.jsonl` | Every submission of 3 and 7 December 2026 to the same categories (940 papers), with consensus categories and both labellers' raw labels. |

The papers are complete submission days fetched with the production arXiv fetcher, not a
keyword sample, so the evaluation measures recall over everything the monitor reads.

**Training labels.** `gemini-3.8-flash`, temperature 0, strict JSON schema, given the
rubric as its instruction. 4,947 of 12,451 papers (40%) were labelled in scope.

**Held-out labels.**
- Two model families labelled the held-out days independently: `gemini-3.8-flash` and `deepseek-v4-pro-0813`.
- They agreed on 827 of 940 papers (Cohen's κ = 0.758 for in scope versus out of scope).
- Claude (a third model family) adjudicated the 113 disagreements against the rubric and kept 9 as in scope.
  - In these disagreements DeepSeek was the more inclusive labeller: 100 of the 113 were DeepSeek-only positives, mostly general machine learning.
- The final set has 368 in-scope papers.
- Agreed papers carry the Gemini categories. The `adjudicated` field marks the 113 decided by Claude.

Spot checks of 30 agreed positives and 15 agreed negatives found the positives mostly in
scope, with a few borderline cases, and the negatives correct.

## Method

- Features: [potion-base-8M](https://huggingface.co/minishlab/potion-base-8M) at the pinned revision. The title and the title plus abstract are embedded separately and concatenated, giving 512 dimensions.
- One logistic regression per category, with C = 1 and balanced class weights.
- The screen evaluates the heads with numpy alone; scikit-learn is needed only to retrain.

```bash
python experiments/topic_screen/train_head.py          # report held-out results
python experiments/topic_screen/train_head.py --write  # also rewrite config/topic_head.json
```

Larger encoders (potion-base-32M, potion-retrieval-32M) raised held-out precision by two to
five points at similar recall. The pinned 8M encoder was kept because the broad-AI comparison
is calibrated on it and one encoder keeps the monitor simple; switching is a reasonable
later improvement.

## Results on the held-out days

| Screen | In-scope papers admitted (recall) | Admitted papers in scope (precision) | Admitted per day |
|---|---|---|---|
| Previous description similarity | 15% | 71% | 39 |
| Classifier, admission thresholds | 67% | 83% | 149 |
| Classifier, attention floor 0.6 | 89% | 63% | 262 |

The admission thresholds are 0.80 for Agentic AI, Agentic memory, Deep research and
Self-improving AI, and 0.90 for the four broader categories. At these thresholds:
- recall on papers in the four agentic categories is 80%;
- recall on Agentic AI is 73%, against 1% (2 of 165) for the previous screen.

The 0.6 floor applies only to papers with public attention: votes, stars, posts or
citations. Popularity is then independent evidence that a likely in-scope paper matters.

On the Hugging Face trending list of 8 December 2026, agent papers that the review had
found missing, such as Freehand, Harness^2 and Lumine 2, scored between 0.92 and 1.00.

## Known limitations

- **Feature-level errors.** The classifier sees word-level embeddings, not reasoning.
  - Most false positives are adjacent machine learning: diffusion acceleration, speculative decoding, neural operators.
  - Document retrieval is sometimes read as agent memory.
  - Very short records, such as a one-sentence abstract, are scored with less confidence.
- **Limited evaluation.** The held-out days are two dates from the same five weeks as the training data, so drift in later research is not measured. Relabel a fresh pair of days and retrain when the categories or the literature move.
- **Adjacent arXiv categories are not read.** cs.SE, cs.IR, cs.NE and stat.ML submissions that are not cross-listed were measured on the same two days. cs.SE contributed about three genuine agent papers a day, at roughly 50% precision. The others contributed almost nothing.
