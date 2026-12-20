# Automatic table candidates

This offline experiment proposes cell addresses for inspection. It does not
choose a paper's key result, write any note or scientific receipt, or verify
that two configurations are comparable.

Use a development source after transitive alias and protected-set checks.
Verify the PDF bytes against the stored source hash before parsing. In a
resource-limited worker, extract every page with pdfplumber using x tolerance
1 and y tolerance 2. Keep the original word order, page sizes, page numbers
and parser version. Adapt those trusted results with `cached_page`. Never
accept serialized geometry or a page identity from the manuscript or a model.
A hash on a page object alone cannot authenticate its origin.

Pass all pages, the exact versioned arXiv HTML URL and HTML bytes to
`discover`. There is no input for table position or expected answers.
The PDF and HTML version stamps must agree. Rows, headers, groups and
signed estimates require corresponding PDF anchors. Only a caption opening
is aligned. Qualifiers in the rest of the caption, footnotes, dataset and
model identity, units and exclusions require a separate check. An empty
result or an Abstain exception carries no negative scientific evidence.

No rendering or external fetching occurs. The parser is restricted to a
subset of LaTeXML. It cannot infer CSS visibility or recover arbitrary
spanning layouts. Multi-page continuations, repeated rows, formulae and
damaged geometry can force abstention. Keep the HTML and PDF digests private
along with all replay inputs.

## Development evaluation

Generate candidates on all verified pages before reading reference tables.
Report the fraction of manuscripts with any candidate, then the subset with
a candidate on the correct page and table number. Separately test signed
values, row and column alignment, section, backbone and dataset. Repeated
values across backbones must remain distinct. A match somewhere in the
candidate set measures retrieval only. Measure precision separately with
one randomly sampled candidate per emitting manuscript so a large appendix
does not determine the result. Keep assisted positions and question-guided
visual checks separate from automatic retrieval.
