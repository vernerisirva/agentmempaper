"""The trial's decision rules and its frozen analysis, on made-up answers."""
import copy
import json
import random
import unittest

from experiments.gate_trial import analysis, form, power, rules, sample
from experiments.gate_trial.rules import decide, effect_status, findings


def effect(**changes):
    return {**{k: "" for k in form.NUMBERS}, "claim": "c", "says": "difference", "stated_as": "fact",
            "spread_kind": "none", "paired": "not_stated", "own_numbers": "agree", "evidence_ids": [1], **changes}


def answer(effects=(), reasons=(), overall="well_supported", **changes):
    value = dict(effects=list(effects), reuse=dict(signal_reuse="not_applicable", corroboration="not_applicable",
                                                   direction="not_applicable"),
                 reasons=[dict(kind=k) for k in reasons], overall=dict(answer=overall),
                 **{k: dict(answer=v) for k, v in dict(scorer="objective", support="none", consistency="agrees",
                                                       selection="no", comparison="matched").items()})
    for key, item in changes.items():
        value[key] = item if isinstance(item, dict) else dict(answer=item)
    return value


SEEDS = dict(spread_kind="sd", spread_a="1.6", spread_b="1.5")
NOISY = effect(value_a="60.1", value_b="60.0", runs_a="5", runs_b="5", spread_runs="5", **SEEDS)


class StatisticsTests(unittest.TestCase):
    def test_a_gain_below_the_seed_spread_can_still_be_established(self):
        e = effect(value_a="62.0", value_b="60.5", runs_a="10", runs_b="10", spread_runs="10", **SEEDS)
        self.assertEqual(effect_status(e), ("established", "computed"))
        self.assertEqual(effect_status(e, "seed_spread"), ("unresolved", "seed_spread"))
        self.assertAlmostEqual(rules.standard_error(e)[1], (1.6 ** 2 / 10 + 1.5 ** 2 / 10) ** .5)

    def test_the_same_gain_with_few_repeats_is_weak_and_with_strict_statistics_unresolved(self):
        e = effect(value_a="62.0", value_b="60.0", runs_a="3", runs_b="3", spread_runs="3", **SEEDS)
        self.assertEqual(effect_status(e)[0], "weak")
        self.assertEqual(effect_status(e, "strict")[0], "unresolved")
        self.assertEqual(effect_status(NOISY)[0], "unresolved")

    def test_the_papers_own_test_comes_first(self):
        for changes, status in ((dict(diff_low="-0.4", diff_high="2.1"), "unresolved"),
                                (dict(diff_low="0.4", diff_high="2.1", p_value="0.3"), "established"),
                                (dict(diff_low="\u22123.1", diff_high="\u22120.2"), "established"),
                                (dict(p_value="p < 0.01"), "established"), (dict(p_value="0.21"), "unresolved"),
                                (dict(p_value="> 0.05"), "unresolved"), (dict(p_value="1e-6"), "established"),
                                (dict(wins="6", trials="6"), "established"), (dict(wins="5", trials="5"), "not_reported"),
                                (dict(), "not_reported")):
            with self.subTest(changes):
                self.assertEqual(effect_status(effect(**changes))[0], status)

    def test_numbers_are_read_as_printed_or_not_at_all(self):
        """Formats from real papers. A misread number must never hold a paper or establish a result."""
        five = dict(value_a="62.0", value_b="55.0", runs_a="5", runs_b="5", spread_runs="5")
        cases = [
            (dict(p_value="p < .001"), "established"), (dict(p_value="p = .01"), "established"),
            (dict(p_value="1 \u00d7 10^-5"), "established"), (dict(p_value="1.2\u00b710\u22125"), "established"),
            (dict(p_value="0.03 (n=5)"), "not_resolvable"), (dict(p_value="n.s."), "not_resolvable"),
            (dict(five, spread_kind="ci95", spread_a="[60.8, 63.2]", spread_b="[53.9, 56.1]"), "established"),
            (dict(five, spread_kind="range", spread_a="[61.0,63.0]", spread_b="[54.0,56.0]"), "established"),
            (dict(five, spread_kind="sd", spread_a="62.0 \u00b1 1.0", spread_b="55.0 +/- 1.2"), "established"),
            (dict(five, value_a="62.0%", value_b="55.0%", spread_kind="sd", spread_a="\u00b11.0", spread_b="1.2"), "established"),
            (dict(five, value_a="0.62", value_b="0.55", spread_kind="sd", spread_a="\u00b11.0%", spread_b="\u00b11.0%"), "not_resolvable"),
            (dict(five, value_a="12.3k", value_b="9.1k", spread_kind="sd", spread_a="400", spread_b="400"), "not_resolvable"),
            (dict(five, value_a="62%", value_b="0.55", spread_kind="sd", spread_a="1%", spread_b="0.01"), "not_resolvable"),
            (dict(five, value_a="0.4", value_b="0.1", spread_kind="range", spread_a="-1.0 to 1.0", spread_b="-1.0 to 1.0"), "not_resolvable"),
            (dict(five, value_a="1,234", value_b="1,100", spread_kind="sd", spread_a="20", spread_b="25"), "established"),
            (dict(five, runs_a="five", runs_b="five seeds", spread_kind="sd", spread_a="1", spread_b="1"), "established"),
            (dict(diff_low="\u20130.4", diff_high="2.1"), "unresolved"), (dict(diff_low="-.4", diff_high="2.1"), "unresolved"),
            (dict(diff_low="[\u22120.4, 2.1]", diff_high="[\u22120.4, 2.1]"), "unresolved"),
            # Text around an interval is ignored, and an interval is never read as one enormous spread.
            *[(dict(five, spread_kind="ci95", spread_a=a, spread_b=b), "established") for a, b in (
                ("[60.8, 63.2] (95% CI)", "[53.9, 56.1] (95% CI)"), ("60.8\u201363.2\u2020", "53.9\u201356.1\u2020"),
                ("CI 60.8-63.2", "CI 53.9-56.1"), ("60.8 and 63.2", "53.9 and 56.1"))],
            (dict(five, value_a="62.0k", value_b="55.0k", spread_kind="ci95", spread_a="[60.8k, 63.2k]", spread_b="[53.9k, 56.1k]"), "established"),
            (dict(five, spread_kind="ci95", spread_a="from 60.8 up to 63.2", spread_b="from 53.9 up to 56.1"), "not_resolvable"),
            (dict(five, spread_kind="sd", spread_a="62.0 (1.0)", spread_b="55.0 (1.2)"), "not_resolvable")]
        for changes, status in cases:
            with self.subTest(changes):
                self.assertEqual(effect_status(effect(**changes))[0], status)

    def test_each_side_keeps_its_own_number_of_repeats(self):
        e = effect(value_a="10.8", value_b="10.0", runs_a="10", runs_b="3", spread_runs="10", spread_kind="se", spread_a="0.2", spread_b="0.5")
        self.assertAlmostEqual(rules.standard_error(e)[1], (0.2 ** 2 + 0.5 ** 2) ** .5)
        self.assertEqual(effect_status(e)[0], "weak")

    def test_one_spread_for_both_sides_is_one_estimate(self):
        e = effect(value_a="13.3", value_b="10.0", runs_a="3", runs_b="3", spread_runs="3", spread_kind="sd", spread_a="1.2247")
        self.assertAlmostEqual(rules.standard_error(e)[1], 1, 3)
        self.assertEqual(rules.standard_error(e)[2], 2)
        self.assertEqual(effect_status(e)[0], "weak")
        self.assertEqual(effect_status(dict(e, spread_b="1.2247"))[0], "established")

    def test_an_unpaired_spread_cannot_count_against_a_paired_comparison(self):
        self.assertEqual(effect_status(dict(NOISY, paired="yes")), ("not_resolvable", "paired"))
        self.assertEqual(effect_status(dict(NOISY, wins="5", trials="5"))[0], "not_resolvable")

    def test_a_claim_of_no_difference_is_never_held_for_a_missing_test(self):
        for changes in (dict(), dict(p_value="0.4"), dict(diff_low="-1", diff_high="1")):
            self.assertEqual(effect_status(effect(says="no_difference", **changes))[0], "absence_claim")
        self.assertEqual(effect_status(effect(says="no_difference", own_numbers="oppose"))[0], "contradicted")

    def test_a_single_run_borrows_a_printed_range(self):
        base = dict(value_a="63.17", runs_a="1", runs_b="1", spread_a="57.50\u201363.83", spread_kind="range", spread_runs="4")
        self.assertEqual(effect_status(effect(value_b="59.83", **base))[0], "unresolved")
        self.assertEqual(effect_status(effect(value_b="56.17", **base))[0], "weak")

    def test_spreads_are_converted_to_the_same_scale(self):
        common = dict(value_a="10", value_b="9", runs_a="16", runs_b="16", spread_runs="16")
        errors = [rules.standard_error(effect(spread_kind=k, spread_a=v, spread_b=v, **common))[1]
                  for k, v in (("sd", "2"), ("se", "0.5"), ("ci95", str(2.131 * 0.5)))]
        for e in errors:
            self.assertAlmostEqual(e, (2 * 4 / 16) ** .5)

    def test_the_rule_is_calibrated(self):
        """Without an effect about two in three gains look like noise. With 80 percent power hardly any does."""
        rng = random.Random(1)

        def flagged(shift, n=5):
            count = 0
            for _ in range(1500):
                a, b = ([rng.gauss(50 + m, 1) for _ in range(n)] for m in (shift, 0))
                mean = [sum(v) / n for v in (a, b)]
                sd = [(sum((x - m) ** 2 for x in v) / (n - 1)) ** .5 for v, m in zip((a, b), mean)]
                e = effect(value_a=f"{mean[0]:.6f}", value_b=f"{mean[1]:.6f}", runs_a=str(n), runs_b=str(n), spread_runs=str(n),
                           spread_kind="sd", spread_a=f"{sd[0]:.6f}", spread_b=f"{sd[1]:.6f}")
                count += effect_status(e)[0] == "unresolved"
            return count / 1500
        self.assertTrue(.6 < flagged(0) < .72)
        self.assertLess(flagged(2.02), .05)   # 80 percent power for five against five runs.


class DecisionTests(unittest.TestCase):
    def test_contradictions_and_insufficient_evidence_are_told_apart(self):
        clean = answer()
        cases = {"misleading_or_unsupported": (
                     answer(consistency="contradicted"), answer(selection="denied_or_hidden"), answer(support="fails_in_part"),
                     answer([effect(own_numbers="oppose")]), answer(reasons=["unsupported_main_claim"])),
                 "inconclusive": (
                     answer([NOISY]), answer(scorer="model"), answer(scorer="model", support="planned_only"),
                     answer(reasons=["inadequate_evaluation"]),
                     answer(reuse=dict(signal_reuse="materially_reused", corroboration="absent", direction="not_applicable")))}
        for category, answers in cases.items():
            for a in answers:
                with self.subTest(findings(a)):
                    self.assertEqual({decide(a, clean), decide(clean, a)}, {"hold"})
                    self.assertEqual(rules.category(a, clean), category)

    def test_limitations_are_shown_and_do_not_hold(self):
        for a in (answer(reasons=form.LIMITATIONS[:4]), answer([effect()]), answer(consistency="minor_gap"),
                  answer(selection="disclosed"), answer(comparison="credited_to_one_part"), answer(scorer="model", support="confirms"),
                  answer(scorer="published_grader"),
                  answer([dict(NOISY, stated_as="hedged")]), answer([effect(p_value="0.01"), NOISY]),
                  answer(reuse=dict(signal_reuse="materially_reused", corroboration="present", direction="supports"))):
            with self.subTest(rules.shown(a)):
                self.assertEqual(decide(a, answer()), "pass")
        self.assertEqual(rules.shown(answer([effect()], ["one_run"], consistency="minor_gap")),
                         ["consistency_minor_gap", "effect_not_reported", "one_run", "support_none"])
        self.assertEqual(decide(answer([effect(p_value="0.01"), NOISY]), answer(), "every_effect"), "hold")

    def test_a_missing_answer_never_passes_a_paper(self):
        self.assertEqual(decide(None, answer()), "no_decision")
        self.assertEqual(decide(answer(consistency="contradicted"), None), "hold")
        self.assertEqual(decide(None, answer(consistency="contradicted"), "both_must_hold"), "no_decision")

    def test_each_variant_changes_only_what_it_names(self):
        one = answer([NOISY], consistency="contradicted")
        for variant in rules.VARIANTS:
            expected = "pass" if variant in ("overall_answer", "both_must_hold", "adjudicator_only") else "hold"
            self.assertEqual(decide(one, answer(), variant), expected, variant)
        for variant, a in (("without_effect_unresolved", answer([NOISY])), ("contradictions_only", answer([NOISY])),
                           ("without_serious_reasons", answer(reasons=["proof_gap"])), ("without_judge_unchecked", answer(scorer="model"))):
            self.assertEqual((decide(a, answer()), decide(a, answer(), variant)), ("hold", "pass"))
        with self.assertRaises(ValueError):
            decide(one, one, "better")


class AnalysisTests(unittest.TestCase):
    def test_the_reference_follows_from_the_readers(self):
        good, limited, weak, bad = form.OVERALL
        readers = {c: [dict(category=a), dict(category=b)] for c, a, b in (
            ("G1", good, limited), ("G2", weak, bad), ("G3", good, good), ("G4", limited, weak))}
        third = dict(G4=dict(category=weak))
        self.assertEqual(analysis.settle(readers, third), dict(G1=limited, G2=bad, G3=good, G4=weak))
        for wrong in (dict(third, G1=dict(category=good)), dict(G4=dict(category="fine"))):
            with self.assertRaises(ValueError):
                analysis.settle(readers, wrong)
        with self.assertRaises(KeyError):
            analysis.settle(readers, {})
        with self.assertRaises(ValueError):
            analysis.settle(dict(G1=[dict(category=good), dict(category="wel_supported")]), {})

    def build(self, truth, proposed, existing=lambda i: "pass" if i < 40 else "hold"):
        """60 papers: truth and proposed say for each number whether the paper should pass and does."""
        cases = [dict(case=f"G{i:02d}", stratum="a" if i < 40 else "b", decision=existing(i), repeat=i % 6 == 0) for i in range(60)]
        roster = dict(frame=dict(a=400, b=60), cases=cases)
        answers, readers = {}, {}
        for i, c in enumerate(cases):
            for r in (0, 1):
                for role in form.MODELS:
                    answers[c["case"], r, role] = answer() if proposed(i) else answer(consistency="contradicted")
            category = "well_supported" if truth(i) else "misleading_or_unsupported"
            readers[c["case"]] = [dict(category=category, findings={} if truth(i) else dict(text_contradicted={}))] * 2
        return roster, answers, readers, {}

    def test_a_perfect_gate_is_supported_and_a_copy_of_the_present_one_is_not(self):
        truth = lambda i: i % 4 != 0
        good = analysis.analyse(*self.build(truth, truth), draws=400)
        self.assertEqual(good["conclusion"], dict(evidence="better", screen="met", recommendation="supports_activation"))
        self.assertEqual(good["main"]["proposed"]["weighted"], dict(false_acceptance=0, false_rejection=0, j=1))
        self.assertTrue(all(c["met"] for c in good["criteria"].values()))
        self.assertEqual((good["main"]["only_proposed_right"], good["main"]["only_existing_right"]), (25, 0))
        same = analysis.analyse(*self.build(truth, lambda i: i < 40), draws=400)
        self.assertEqual(same["main"]["change_in_j"]["value"], 0)
        self.assertEqual(same["conclusion"]["screen"], "not_met")
        json.dumps(good)

    def test_a_gate_that_only_holds_more_is_not_better(self):
        result = analysis.analyse(*self.build(lambda i: i % 4 != 0, lambda i: False), draws=400)
        self.assertEqual(result["main"]["proposed"]["weighted"]["false_acceptance"], 0)
        self.assertEqual(result["main"]["proposed"]["weighted"]["j"], 0)
        self.assertNotIn("supports", result["conclusion"]["recommendation"])

    def test_weights_undo_the_oversampling(self):
        # Every held paper is right, a quarter of the passes is wrong: 100 of the 160 bad papers in the frame pass.
        result = analysis.analyse(*self.build(lambda i: i < 40 and i % 4 != 0, lambda i: i < 40), draws=100)
        self.assertAlmostEqual(result["main"]["existing"]["weighted"]["false_acceptance"], 100 / 160)
        self.assertAlmostEqual(result["main"]["existing"]["unweighted"]["false_acceptance"], 10 / 30)

    def test_missing_answers_are_counted_and_left_out(self):
        roster, answers, readers, third = self.build(lambda i: i % 4 != 0, lambda i: i % 4 != 0)
        for i in (1, 2, 3, 6):
            for r in (0, 1):
                answers[f"G{i:02d}", r, "primary"] = None
        result = analysis.analyse(roster, answers, readers, third, draws=100)
        self.assertEqual(result["main"]["papers"], 56)
        # A hold by the other reviewer does not save an incomplete paper, or only passes could go missing.
        answers["G05", 0, "primary"], answers["G05", 0, "adjudicator"] = None, answer(consistency="contradicted")
        self.assertEqual(analysis.analyse(roster, answers, readers, third, draws=50)["main"]["papers"], 55)
        answers["G05", 0, "primary"] = answers["G05", 0, "adjudicator"] = answer()
        self.assertAlmostEqual(result["missing"], 5 / 140)
        self.assertEqual(result["repeats"]["decision"]["n"], 9)
        self.assertTrue(result["criteria"]["same_decision_in_at_least_eight_of_ten_repeats"]["met"])
        for i in (12, 18, 24, 30):
            answers[f"G{i:02d}", 1, "primary"] = None
        few = analysis.analyse(roster, answers, readers, third, draws=100)["criteria"]
        self.assertEqual(few["same_decision_in_at_least_eight_of_ten_repeats"]["met"], None)
        bounds = {k: v for k, v in result["sensitivity"].items() if k.startswith("papers_with")}
        self.assertEqual([v["papers"] for v in bounds.values()], [60] * 4)
        gain = {k.rsplit("count_")[1]: v["change_in_j"]["value"] for k, v in bounds.items()}
        self.assertGreater(gain["for_the_new_gate"], gain["against_the_new_gate"])

    def test_repeats_are_compared_overall_and_for_each_question(self):
        roster, answers, readers, third = self.build(lambda i: i % 4 != 0, lambda i: i % 4 != 0)
        for name in ("G06", "G18", "G30"):
            answers[name, 1, "adjudicator"] = answer(consistency="contradicted")
        result = analysis.analyse(roster, answers, readers, third, draws=100)
        self.assertEqual((result["repeats"]["decision"]["same"], result["repeats"]["decision"]["n"]), (7, 10))
        self.assertEqual(result["repeats"]["questions"]["consistency"]["n"], 20)
        self.assertLess(result["repeats"]["questions"]["consistency"]["share"], 1)
        self.assertEqual(result["repeats"]["questions"]["selection"]["share"], 1)
        self.assertEqual(result["conclusion"]["screen"], "not_met")
        # The other reviewer holds in both readings, but with one answer missing that is not a repeated decision.
        for paper in roster["cases"]:
            if paper["repeat"]:
                for i in (0, 1):
                    answers[paper["case"], i, "adjudicator"] = answer(consistency="contradicted")
                answers[paper["case"], 1, "primary"] = None
        result = analysis.analyse(roster, answers, readers, third, draws=100)
        self.assertEqual(result["repeats"]["decision"]["n"], 0)
        self.assertIsNone(result["criteria"]["same_decision_in_at_least_eight_of_ten_repeats"]["met"])

    def test_inconclusive_is_not_worse(self):
        met = {k: dict(met=True) for k in analysis.CRITERIA}
        missed = dict(met, holds_at_least_half_of_the_passes_both_readers_reject=dict(met=False))
        unclear = dict(met, frees_no_more_rightly_than_wrongly_held_papers=dict(met=None))

        def said(interval, criteria=met, enough=True):
            return analysis.conclusion(criteria, dict(enough=enough, change_in_j=dict(interval=interval)))
        for interval, evidence in (([.05, .5], "better"), ([-.1, .4], "inconclusive"), ([-.2, .1], "inconclusive"),
                                   ([-.2, .09], "no_meaningful_gain"), ([-.4, -.05], "worse"), (None, "inconclusive")):
            for criteria in (met, missed, unclear):
                with self.subTest(interval=interval):
                    self.assertEqual(said(interval, criteria)["evidence"], evidence)
        self.assertEqual(said([-.1, .4], missed), dict(evidence="inconclusive", screen="not_met",
                                                       recommendation="inconclusive_no_change_on_this_evidence"))
        self.assertEqual(said([.05, .5], missed)["recommendation"], "better_overall_but_a_criterion_is_not_met")
        self.assertEqual(said([.05, .5], unclear)["recommendation"], "better_overall_but_a_criterion_is_open")
        self.assertEqual(said([.05, .5], unclear)["screen"], "cannot_be_judged")
        self.assertEqual(said([-.4, -.05], enough=False)["evidence"], "inconclusive")
        self.assertEqual([k for k in ("worse", "better") if "supports" in said([.1, .2] if k == "better" else [-.2, -.1])["recommendation"]], ["better"])

    def test_a_lost_group_or_too_few_papers_cannot_make_the_gate_look_worse(self):
        """The proposed gate is wrong on every paper, so only the missing answers keep this from being "worse"."""
        cases = [dict(stratum=s, worthy=s.startswith("pass"), existing="pass" if s.startswith("pass") else "hold",
                      proposed="hold" if s.startswith("pass") else "pass", complete=True)
                 for s, (n, _) in sample.QUOTA.items() for _ in range(n)]
        met = {k: dict(met=True) for k in analysis.CRITERIA}

        def said(lost):
            left, rows = dict(lost), []
            for c in cases:
                gone = left.get(c["stratum"], 0) > 0
                left[c["stratum"]] = left.get(c["stratum"], 0) - gone
                rows.append(dict(c, complete=not gone))
            whole = analysis.comparison(rows, power.FRAME, 200)
            return whole["papers"], analysis.conclusion(met, whole)["evidence"]
        self.assertEqual(said({}), (60, "worse"))
        self.assertEqual(said({"pass_with_statistics": 6}), (54, "worse"))
        self.assertEqual(said({"pass_with_statistics": 7}), (53, "inconclusive"))
        self.assertEqual(said({"pass_with_statistics": 12}), (48, "inconclusive"))
        self.assertEqual(said({s: 2 for s in sample.QUOTA}), (46, "inconclusive"))
        self.assertEqual(said({s: 60 for s in sample.QUOTA}), (0, "inconclusive"))

    def test_simulated_trials_rarely_call_a_better_gate_worse(self):
        row = power.scenario("some weak passes", 0.1, 60, draws=200)
        self.assertLessEqual(row["worse"], 0.05)
        self.assertLessEqual(row["truth_above_interval"] + row["truth_below_interval"], 0.2)
        self.assertAlmostEqual(row["true_change"], 0.1)
        strata = {s: n for s, (n, _) in sample.QUOTA.items()}
        self.assertEqual((set(power.FRAME), sum(power.FRAME.values()), sum(strata.values())), (set(strata), 645, 60))

    def test_small_statistics_are_right(self):
        self.assertAlmostEqual(analysis.exact_mcnemar(1, 9), 0.021484375)
        self.assertEqual(analysis.exact_mcnemar(3, 3), 1)
        self.assertAlmostEqual(analysis.kappa([(1, 1)] * 45 + [(0, 0)] * 15 + [(1, 0)] * 25 + [(0, 1)] * 15), 0.1304, 3)
        self.assertIsNone(analysis.kappa([(1, 1)] * 5))
        low, high = analysis.wilson(1, 10)
        self.assertAlmostEqual(low, .0179, 3)
        self.assertAlmostEqual(high, .4042, 3)

    def test_the_analysis_does_not_change_its_inputs(self):
        inputs = self.build(lambda i: i % 4 != 0, lambda i: i % 4 != 0)
        before = copy.deepcopy(inputs)
        analysis.analyse(*inputs, draws=20)
        self.assertEqual(inputs, before)


if __name__ == "__main__":
    unittest.main()
