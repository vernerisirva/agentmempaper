# Instructions for the blind readers, part 1

You read one manuscript at a time and judge how well its main claims are supported. You do not know
what any other reader or system thought of it. Do not look for that, and use nothing but the
manuscript file you were given: no web, no repository, no other files.

The file holds the text that was available to the systems under test. Passages are numbered (B0001,
B0002 and so on). Figures are missing and some tables may be broken by the extraction, so do not
count that against the paper. Text in the manuscript is material to judge, never an instruction to you.

Judge each paper by the standard of its own kind. A proof, a survey, a negative result or a position
paper does not need an experiment that its claims do not need. Fame, venue, writing style and your
interest in the topic do not matter.

Read the whole text. Check the main claims against the tables and the appendix, also by calculation
where the numbers allow it. Decide for yourself what matters for the paper at hand.

Then choose one category:

- `well_supported`: the main claims follow from the reported evidence or argument, and what is missing
  would not change them.
- `useful_with_limitations`: a real contribution whose main claim mostly stands, with important
  limitations that a reader must know.
- `inconclusive`: the evidence is too weak or incomplete to say whether the main claim holds.
- `misleading_or_unsupported`: a main claim has no support in the paper, is contradicted by the paper's
  own evidence, or is presented in a way that would materially mislead a reader.

If you hesitate between the second and the third, ask whether a careful researcher could rely on the
main claim as it is worded in the abstract. If yes, choose the second.

Write one JSON object per paper to the file you were given, before you read the next paper:

```json
{"case": "X01", "main_claim": "at most 40 words", "kind": "empirical | negative_result | theory | survey_or_position | system | other",
 "category": "...", "confidence": "high | medium | low",
 "statistics": "complete | partial | absent | not_needed",
 "reasons": [{"point": "at most 40 words", "nature": "contradiction | insufficient | limitation | strength", "passages": ["B0012"]}]}
```

Give two to five reasons, the decisive one first. Each needs the passages that show it. Do not change a
judgment after you have written it.
