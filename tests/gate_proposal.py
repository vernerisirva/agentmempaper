"""Offline sketch of a proposed scientific-gate contract. Production never imports it.

QUESTIONS holds the exact wording put to the owner. proposed_outcome applies the
blocking rules to answers that are already declared, so the rules can be measured
without a paid call. Whether a model answers correctly is not measured here.
"""

ANSWERS = {
    'comparison': ('matched', 'disclosed_joint', 'credited_to_one_part', 'not_comparative'),
    'variation': ('larger', 'within', 'not_reported', 'not_applicable'),
    'scorer': ('objective', 'people', 'model'),
    'support': ('confirms', 'fails_in_part', 'other_claim', 'planned_only', 'none'),
    'consistency': ('agrees', 'minor_gap', 'contradicted'),
    'selection': ('no', 'disclosed', 'denied_or_hidden', 'not_stated'),
}

QUESTIONS = {
    'comparison': """Take the comparison behind the main reported gain. Is there another difference
between the two sides (component, input, tool, model, training data, tuning, decoding, budget, or
failures counted against one side) that could by itself produce a gain of that kind? Ignore
differences that can only shrink the gain. matched: no. disclosed_joint: yes, and the paper credits
the whole package or tests the difference separately. credited_to_one_part: yes, yet the paper
credits the gain to one part. not_comparative: the main claim is not a comparison.""",
    'variation': """Take each gain or component effect stated in the abstract. Find the largest change
the paper itself reports for the same system and measure when only the seed, task order or rerun
changes, or the interval of the difference. larger: every such effect is larger. within: one is no
larger than that change, or its interval includes zero. not_reported: the paper gives no such
figure. not_applicable: a proof, a survey or no measured effect. Give both numbers.""",
    'scorer': """What decides the headline outcome? objective: tests, known answers, environment
success, measured time or cost, or a proof. people: human ratings. model: a model's judgement or
model-written labels, even when a script does the counting.""",
    'support': """If people, an audit or a second measure checked the main claim or its labels, what
did the check find? Give the result as a number, including the parts that failed. confirms.
fails_in_part: it fails on a property the main claim needs. other_claim: it tests a different claim.
planned_only: the check is described but no result is given. none: no check is reported.""",
    'consistency': """Compare the abstract and conclusion with the tables, figures and appendix.
agrees. minor_gap: a number, scope or omission that leaves the main claim standing. contradicted: a
stated result, a stated method step or the main recommendation is contradicted by the paper's own
numbers or text. Cite both passages.""",
    'selection': """Were the settings, checkpoints, examples or test items behind the headline chosen
using the test items or the systems being tested? no. disclosed: yes, and the paper says so where it
reports the headline. denied_or_hidden: yes, but the paper denies it or it shows only when two
passages are compared. not_stated.""",
}

INDEPENDENCE_WORDING = """Reuse means that one learned judge, reward model or heuristic score, or one
derived from it, both steered the system and produced the headline number. Answer materially_reused
only if you can name that evaluator in both roles. Unit tests, known answers, a benchmark's own
scorer, an environment's success signal and measured time or cost are objective outcomes: training
towards such an outcome on separate items is not reuse and needs no human ratings. Report tuning on
the test items under selection, and a model judge nobody checked under support. Corroboration counts
as present only when the paper gives its result, and as supporting only when that result bears on the
headline claim. Missing human ratings, intervals or repeated runs are not a major concern here."""

REASONS_WORDING = """Give every blocking reason a kind. These kinds are limitations to show, not
grounds to hold a paper by themselves: no_intervals, one_run, copied_baselines (labelled as copied),
narrow_scope (stated as such), unreleased (data or code), missing_condition."""

SHOWN_REASONS = ('no_intervals', 'one_run', 'copied_baselines', 'narrow_scope', 'unreleased', 'missing_condition')
CLEAN = {'comparison': ('matched', 'not_comparative'), 'variation': ('larger', 'not_applicable'),
         'scorer': ANSWERS['scorer'], 'support': ('confirms',), 'consistency': ('agrees',), 'selection': ('no',)}


def blocks(checks):
    """The declared answers that hold a paper; everything else is at most a shown limitation.

    comparison only shows: on the reviewed papers it caught nothing the others missed
    and was the likeliest to hold a good paper.
    """
    found = [k for k, v in (('variation', 'within'), ('support', 'fails_in_part'),
                            ('consistency', 'contradicted'), ('selection', 'denied_or_hidden'))
             if checks[k]['answer'] == v]
    # An unchecked model judge measures nothing yet; an objective outcome needs no second check.
    if checks['scorer']['answer'] == 'model' and checks['support']['answer'] in ('other_claim', 'planned_only', 'none'):
        found.append('support')
    return found


def contract_error(checks):
    """A blocking answer must point at the text, and a contradiction at both of its sides."""
    if set(checks) != set(ANSWERS) or any(checks[k]['answer'] not in v for k, v in ANSWERS.items()):
        return 'answers'
    cited = {k: set(a['evidence_ids']) for k, a in checks.items()}
    cited['support'] |= cited['scorer']  # An absent check has no passage; the unchecked judge does.
    return 'evidence' if any(len(cited[k]) < (2 if k in ('consistency', 'selection') else 1)
                             for k in blocks(checks)) else None


def proposed_outcome(*roles):
    """(status, blocking, shown) for both roles' checks, independence concern and reason kinds."""
    if any(contract_error(r['checks']) for r in roles):
        return 'invalid', [], []
    held, shown = set(), set()
    for r in roles:
        held.update(blocks(r['checks']))
        held.update(k for k in r['reasons'] if k not in SHOWN_REASONS)
        held.update(['independence'] if r['concern'] == 'major' else [])
        shown.update(k for k in r['reasons'] if k in SHOWN_REASONS)
        shown.update(k for k, a in r['checks'].items() if a['answer'] not in CLEAN[k])
    return 'uncertain' if held else 'pass', sorted(held), sorted(shown - held)
