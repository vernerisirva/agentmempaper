"""Offline diagnostic cases. Expected labels are human-authored, not model outputs.

These do not change the production rubric or make deterministic scientific judgments.
They pin the structural acceptance of the intended labels and provide paired texts
for a future blind model test. The opposite label may also be structurally valid;
the production contract cannot interpret manuscript prose.
"""
import unittest

from paper_scout.promotion_protocol import evaluation_independence_error
from evaluation_independence_scenarios import block

# Each pair differs in the relation between adaptation and the headline outcome.
# signal_reuse / corroboration / direction / concern / decision
CLEAR = ("independent", "absent", "unavailable", "none", "pass")
REUSED = ("materially_reused", "absent", "unavailable", "major", "uncertain")
UNCERTAIN = ("uncertain", "absent", "unavailable", "moderate", "uncertain")
SUPPORTED = ("materially_reused", "present", "supports", "moderate", "pass")
MIXED = ("materially_reused", "present", "mixed", "moderate", "uncertain")
OPPOSED = ("materially_reused", "present", "contradicts", "major", "uncertain")

CASES = (
    ("objective_training", "RL uses task completion on training layouts. Frozen policy is tested on disjoint layouts with the official binary success predicate.", CLEAR),
    ("test_selection", "The investigators select the best of 30 policies by success on the test layouts, then report that same maximum as generalization.", REUSED),
    ("fixed_exam", "A coach selects a playbook against an incumbent on a validation world. The final playbook is frozen and evaluated on previously unseen worlds with a fixed inventory exam.", CLEAR),
    ("adaptive_exam", "A coach changes the playbook after inspecting every evaluation world; the best playbook is reported on those same worlds.", REUSED),
    ("same_author", "A scripted scorer checks known reference values. The author wrote both the intervention and the scorer; the scorer is fixed before trials.", CLEAR),
    ("author_changes_scoring", "The intervention's inventor changes which answers count after seeing outputs; the new score is the only evidence for superiority.", REUSED),
    ("agent_not_grader", "A memory agent selects context, but escape success is determined by the simulator's goal state for fixed levels.", CLEAR),
    ("memory_agent_grades_itself", "A memory agent selects context and decides whether its own agent solved a task; no objective success log is collected.", REUSED),
    ("learned_judge", "A policy is optimized to maximize a frozen learned preference judge. Test outputs are rated only by that judge, even on disjoint prompts.", REUSED),
    ("reporting_only", "A fixed classifier was not trained or selected using the LLM evaluator; that evaluator reports an exploratory score once.", CLEAR),
    ("corroborating_humans", "The same learned judge is used for optimization and final scoring; blinded humans independently rate the final outputs and confirm the scoped gain.", SUPPORTED),
    ("limited_humans", "The same learned judge is used for optimization and final scoring. A small blinded panel supports one but not all claimed outcome dimensions.", MIXED),
    ("contradiction", "The same learned judge is used for optimization and reporting; the independent objective metric declines against the baseline.", OPPOSED),
    ("unknown_split", "Training and test success use the same named benchmark. The paper does not disclose whether layouts or checkpoint selection were held out.", UNCERTAIN),
    ("synthetic_family", "A language model proposes training examples. A related model grades the final outputs, but its relationship to the training generator and labels is not documented.", UNCERTAIN),
    ("objective_answers", "A language model generates candidate training problems. The frozen policy is tested against externally supplied, disjoint ground-truth answers.", CLEAR),
    ("difficulty_calibration", "Pilot agents filter trivial games. A frozen agent plays new levels scored by engine state. Difficulty selection limits population scope.", CLEAR),
    ("test_feedback", "Each agent sees its final game scores and chooses which levels to retain. The reported advantage uses only those levels.", REUSED),
    ("shared_reader", "A fixed reader produces answers from retrieved files. External reference file IDs determine recall. No reader score selects the files.", CLEAR),
    ("reader_selected", "Reader probabilities rank file sets. Only the same reader probabilities establish the selected set is more useful.", REUSED),
    ("synthetic_labels", "A teacher scores generated training traces. A separate held-out task uses fixed labels never supplied to that teacher.", CLEAR),
    ("teacher_acceptance", "Only traces preferred by the final learned judge are retained. The downstream win rate is that same judge's preference.", REUSED),
    ("controller", "The model chooses when to intervene. A physical instrument logs whether the device reaches the preset target.", CLEAR),
    ("self_report", "The controller can repeatedly edit its report to pass an internal check. Passing that check is the sole reported success.", REUSED),
    ("partial_validation", "Blinded raters support perceived quality but disagree on motion. The headline combines both traits from a reused reward model.", MIXED),
    ("proxy_conflict", "A reused learned reward improves. Independent blinded observers rate the same claimed outcome worse on the same trials.", OPPOSED),
    ("cross_validation", "Predictor selection may have used all subjects. Only fold scores are given and the nesting of selection is undocumented.", UNCERTAIN),
    ("nested_validation", "Variables are selected inside each training fold only. Outcomes are independently recorded on untouched outer folds.", CLEAR),
)


class TrainingSelectionCases(unittest.TestCase):
    def test_declared_labels_are_coherent_for_both_roles(self):
        for case, passage, (reuse, corr, direction, concern, decision) in CASES:
            for role, key in (("primary", "decision"), ("adjudicator", "promotion_decision")):
                with self.subTest(case=case, role=role):
                    declared = block(optimization_signal=passage, final_evaluation_signal=passage,
                                     signal_reuse=reuse, independent_corroboration=corr,
                                     corroboration_direction=direction, concern=concern)
                    self.assertIsNone(evaluation_independence_error(
                        {key: decision, "evaluation_independence": declared}, role))
                    if concern == "major":
                        self.assertEqual(evaluation_independence_error(
                            {key: "pass", "evaluation_independence": declared}, role), "independence")

    def test_control_pairs_distinguish_scoring_from_selection(self):
        pairs = ((0,1), (2,3), (4,5), (6,7), (8,9), (14,15), (16,17), (18,19), (20,21), (22,23), (26,27))
        for a,b in pairs:
            self.assertNotEqual(CASES[a][2][0], CASES[b][2][0])
        self.assertEqual(len({case[0] for case in CASES}), len(CASES))
