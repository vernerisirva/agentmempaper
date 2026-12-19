# Evidence-first reading briefs

This offline development arm has no inference client, runner, persistence or publication path.
The separately pinned eight-case screen continues to use the unchanged candidate in
[evidence_candidate.py](evidence_candidate.py). Keep the original result, cost, failures and
reader labels even when a diagnostic explains them.

## Comparing three approaches

The original pilot allowed one opaque block ID per field. To test a serialization failure,
`diagnostics.citation_replay` removes at most one exact pair of square brackets around a full
eligible ID in a copy and runs the original parser. It returns counts and local references only.
Pass only an already authenticated archived response and its bound source. A match does not prove
entailment. The numeric count is lexical. Units, rounding, ranges, derivations and identity of
the experiment still need review.

The simpler candidate uses local integers, up to three exact passages and number presence within
each field. It keeps free prose. This arm instead compares literal excerpts with the same complete
ordered text and local indices. The following functions take an authenticated source and untrusted
model content strings. Keep the references returned by each builder with the corresponding request.

1. `evidence_first.request(source)` builds a strict extraction request. `extract(source, raw,
   expected_reference=reference)` resolves the question, contribution, method, result, author
   caveat and observed design constraint to exact offsets, block IDs and pages. Empty lists mean
   insufficient evidence. The optional typed comparison or ablation requires a complete sentence
   with the model size, protocol, metric, dataset, configuration and two labels with adjacent signed
   percentages in the prescribed order. It is intentionally narrow. Retain ordinary tables as
   quoted evidence for review. Never manufacture a row, transpose arms or infer a missing baseline.
2. `brief` takes the same arguments and regenerates one leading quotation per topic. Keep the
   supporting passages with the excerpts. No second prose generator or arithmetic joins separate
   results. The only free interpretation is a clearly marked hypothetical reading question.
   Missing core evidence or both kinds of constraint leads to abstention. A reading action invites
   checking the source. It grants no scientific credit.
3. `verification_request` builds an optional independent check of every populated field.
   Use the risk flags only to order that review. A single plain-language qualifier can reverse
   an experimental design even with no numerals or obvious risk words. The verifier sees the full text
   so it can also look for missing consequential conditions. `verify(source, raw, checks,
   expected_reference=reference, expected_check=check_reference)` validates the echoed extraction
   key, required keys, anchors and supporting spans. A contradiction or uncertainty holds the
   brief. Invalid outputs raise and must be withheld. Even unanimous support leaves
   `publishable=False`. A digest binds data, it does not authenticate a provider.

A quote can omit a negation, address the wrong question or hide a selection effect. The labels of
comparison arms, ablation interpretation, relevance and any premise in the question still need
independent semantic review. Fresh held-out readers must see the evidence and judge the actual
reading decision. Measure omissions, false alarms, abstention and missing quantitative coverage
alongside mistakes. Reject a design that gains apparent precision by dropping key findings.

## Reproducible development controls

Run from the root with the repository's test dependencies installed.

```sh
PYTHONPATH=tests:. python3 -m unittest test_evidence_candidate test_evidence_first test_preliminary_diagnostics
```

The paired perturbations use a single constructed example with known arm order. Both accept the
clean example. A comparable design constraint with a missing transfer caveat survives both. This
is a regression test for deterministic behavior, with different output contracts and no estimate
of generalization. Measure applicability on actual documents before considering a paid pilot.

`diagnostics.bound_pair` computes two alternative **single-call** liabilities. Independent checking
requires its own full request, attempt and reservation. Passing `targeted=True` to both verification functions omits
low-priority fields for cost diagnostics. It retains full manuscript input and always holds the
result, with a separate binding that cannot stand in for the full check. No experimental action may compete with protected production
capacity. Use the existing single-writer reservation and reconciliation protocol for any future
authorized study. An interrupted or uncertain request must remain charged or held. Never infer
availability from a local estimate or retry an uncertain call.
