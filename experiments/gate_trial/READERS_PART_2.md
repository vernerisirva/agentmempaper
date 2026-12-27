# Instructions for the blind readers, part 2

You get this only after your part 1 judgments are saved. Do not change them.

For the same papers, answer the questions below from the manuscript. Say yes only if you can point to
passages. "I cannot tell" is a no with a note.

- `effect_unresolved`: the most important gain, loss or difference that the abstract or conclusion states
  as a fact cannot be told from chance by the paper's own numbers (its interval or test includes no
  difference, or the difference is below its standard error).
- `effect_contradicted`: the paper's own numbers for such a result point the other way.
- `check_failed`: a reported audit, human check or second measure fails on a property the main claim needs.
- `judge_unchecked`: a model's judgment or model-written labels decide the headline result, and no check of
  that judge for this claim is reported. A benchmark's own published grader that compares an answer with a
  known one does not count.
- `text_contradicted`: the paper's own numbers or text contradict a main result, a method step that the main
  claim rests on, or the main recommendation. A wrong secondary number does not count.
- `hidden_selection`: settings, examples or test items behind the headline were chosen with the test items or
  tested systems, and the paper denies it or it shows only when passages are compared.
- `reuse`: one learned judge or score, or one derived from it, both steered the system and produced the
  headline number, without an independent measurement that supports it.
- `no_contribution`, `inadequate_method`, `inadequate_evaluation`, `unsupported_main_claim`, `proof_gap`,
  `reviewer_instructions`: as the words say, and only if the main contribution is concerned.

Write one JSON object per paper:

```json
{"case": "X01", "findings": {"text_contradicted": {"note": "at most 40 words", "passages": ["B0012", "B0107"]}}}
```

List only the questions with a yes. An empty `findings` is a normal answer.
