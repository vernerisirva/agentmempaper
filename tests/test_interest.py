"""Score arithmetic and the explanation checks that need no model."""
from datetime import date
import json
import unittest

from paper_scout import interest as I
from paper_scout.provider_budget import USD, bound

ABSTRACT = ("We propose a memory index for agents. It answers 87.5% of queries, against 71% for BM25, on three datasets. "
            "We prove a lower bound for tree search. Gains are associated with longer contexts. "
            "Our method is limited to English text.")
TITLE = "A Memory Index for Agents"
GOOD = dict(condition="Only English text was tested.", what="A memory index answers 87.5% of queries on 3 datasets, against 71% for BM25.",
            what_quote="It answers 87.5% of queries, against 71% for BM25",
            why="You could use it as a stronger baseline for your own memory work.",
            idea="Test whether the index still helps when facts are replaced.", idea_quote="a memory index for agents",
            concern="It was tested on English text only.", concern_quote="limited to English text")


def item(**changes):
    return dict(n=1, topic=I.VERY_HIGH[0], second="none", terms_only=False, idea="reuse the index as a baseline",
                relevance=80, novelty=70, transfer=60, connection=40, opportunity=80, credibility=60, impact=50) | changes


class ScoreTests(unittest.TestCase):
    def test_owner_weights(self):
        self.assertEqual(I.WEIGHTS, dict(relevance=35, novelty=25, inspiration=20, credibility=15, community=5))
        self.assertEqual(I.total(dict.fromkeys(I.SCALES, 100), votes=100), 100)
        self.assertEqual(I.total(dict.fromkeys(I.SCALES, 0)), 2.5)

    def test_votes_only_help_and_missing_votes_are_neutral(self):
        self.assertEqual(I.community(0), 50)
        self.assertLess(I.community(3), I.community(30))
        self.assertEqual(I.community(10**6), 100)

    def test_inspiration_uses_the_best_two_and_needs_a_specific_idea(self):
        self.assertEqual(I.inspiration(item()), 70)
        self.assertEqual(I.inspiration(item(idea="")), 40)
        self.assertEqual(I.inspiration(item(idea="Could improve agents")), 40)
        off_topic = item(topic=I.OUTSIDE, relevance=5)
        self.assertEqual(I.inspiration(off_topic), 70)

    def test_doubt_lowers_a_score_and_never_removes_a_paper(self):
        ranks = dict.fromkeys(I.SCALES, 80)
        self.assertEqual(I.total(ranks) - I.total(ranks | dict(credibility=0)), 12)
        self.assertEqual(I.total(ranks) - I.total(ranks, terms_only=True), I.TERMS_PENALTY)

    def test_standing_against_a_fixed_reference(self):
        counts = I.make_reference([item(relevance=v) for v in (10, 20, 20, 30)])["relevance"]
        self.assertEqual([I.standing(counts, v) for v in (0, 10, 20, 30, 100)], [0, 12.5, 50, 87.5, 100])

    def test_the_second_pass_reorders_within_the_same_spread(self):
        first = {p: dict.fromkeys(I.SCALES, v) for p, v in (("a", 60), ("b", 80), ("c", 100))}
        second = {p: item(relevance=v) for p, v in (("a", 90), ("b", 50), ("c", 10))}
        result = I.blend(first, second)
        self.assertEqual([result[p]["relevance"] for p in "abc"], [80, 80, 80])
        self.assertEqual([result[p]["impact"] for p in "abc"], [60, 80, 100])
        self.assertEqual(I.blend(first, {}), first)

    def test_wildcard_needs_a_named_consequence_and_support(self):
        good = dict(field="Biology and medicine", affected_field="Professional practice",
                    affected="hospital laboratories would stop counting cells by hand", reach=80, support=70)
        self.assertEqual(I.wildcard_value(good), 76)
        for change in (dict(affected=""), dict(affected="many fields"), dict(affected_field="Biology and medicine"), dict(affected_field="Nobody"),
                       dict(reach=64), dict(support=59)):
            self.assertIsNone(I.wildcard_value(good | change))


class RequestTests(unittest.TestCase):
    def test_every_request_fits_the_ledger_rules(self):
        paper = dict(title="T" * 200, abstract="x" * 9000)
        for body, count in ((I.payload("score", I.listing([paper] * 24)), 1), (I.payload("compare", I.listing([paper] * 12)), 1),
                            (I.payload("wildcard", I.listing([paper] * 20)), 1), (I.write_request(paper), 1),
                            (I.check_request(paper, GOOD)[0], 1), (I.origin_request(paper, GOOD)[0], 1)):
            self.assertLess(bound("google", body, date(2027, 1, 5))[0], USD // 5)

    def test_malformed_repeated_and_out_of_range_entries_are_dropped(self):
        rows = [item(), item(n=2, relevance=101), item(n=3, topic="Cooking"), item(n=4), item(n=4), item(n=9),
                item(n=5, novelty=True), item(n=6) | dict(extra=1), "text", item(n=7)]
        self.assertEqual(set(I.parse_list("score", json.dumps(dict(papers=rows)), 8)), {1, 7})


class ExplanationTests(unittest.TestCase):
    def problems(self, **changes):
        return I.mechanical(GOOD | changes, TITLE, ABSTRACT)

    def test_a_faithful_text_passes(self):
        self.assertEqual(self.problems(), [])

    def test_strong_words_guide_the_check_and_do_not_reject_a_fair_paraphrase(self):
        text = GOOD | dict(what="The index guarantees correct answers.", why="We prove a bound you can use.")
        self.assertEqual(I.strong_words(text, TITLE, ABSTRACT), ['WHAT says "guarantee"'])
        self.assertNotIn("guarantee", " ".join(I.mechanical(text, TITLE, ABSTRACT)))
        body, _ = I.check_request(dict(title=TITLE, abstract=ABSTRACT), text)
        self.assertIn('WHAT says "guarantee"', body["messages"][1]["content"])

    def test_invented_numbers_and_quotes_are_found_without_a_model(self):
        for change, fragment in ((dict(what="It answers 95% of queries."), "95"),
                                 (dict(what_quote="It answers 95% of queries"), "what_quote"),
                                 (dict(concern=""), "empty"), (dict(why="word " * 40), "longer"),
                                 (dict(idea="See https://example.org"), "link"),
                                 (dict(concern_quote=""), "concern_quote")):
            with self.subTest(change):
                self.assertIn(fragment, " ".join(self.problems(**change)))

    def test_an_abbreviation_keeps_the_meaning_the_abstract_gives_it(self):
        source = "RHAE rises to 80.1. We use a mixture-of-experts (MoE) model and the retrieval score (RS)."
        for text, wrong in (("It raised relative horizon-adjusted exploration (RHAE) to 80.1.", True),
                            ("It raised RHAE (relative horizon-adjusted exploration) to 80.1.", True),
                            ("It raised RHAE to 80.1.", False), ("RHAE (six agents) rose to 80.1.", False),
                            ("A mixture of experts (MoE) helps.", False), ("Two MoEs (mixtures of experts) help.", False), ("Retrieval scores (RSs) rise.", False),
                            ("Two MoEs (methods of evaluation) help.", True),
                            ("Its relative human-normalised action efficiency (RHAE) rose.", True),
                            ("The relative horizon-adjusted exploration score (RHAE) rose.", True),
                            ("RHAE (relative human-normalized action efficiency) rose.", True),
                            ("It raised the score of six agents (RHAE).", False),
                            ("Tested on three model families (RHAE rose).", False), ("Our metric (RHAE) rises.", False)):
            with self.subTest(text):
                self.assertEqual(bool(I.spelled_out(text, source)), wrong)
        text = dict.fromkeys(I.STATEMENTS, "It raised RHAE.") | dict(why="It raised relative horizon-adjusted exploration (RHAE).")
        self.assertEqual(I.mechanical(text, TITLE, source, quotes=False),
                         ["why explains RHAE as relative horizon adjusted exploration, which the abstract does not"])

    def test_a_quote_survives_latex_and_line_numbers_but_not_a_changed_word_or_number(self):
        source = "We find $N^* \\propto C^{0.70}$ here. Growth is invari-009 ant from012 7.0% to 95.3%."
        for quote, same in (("We find N* proportional to C^0.70", True), ("Growth is invariant from 7.0% to 95.3%", True),
                            ("Growth is invariant from 7.0% to 96.3%", False), ("Growth is not invariant from 7.0%", False),
                            ("to 95.3%", False)):
            self.assertEqual(I.quoted(quote, source), same, quote)

    def test_number_words_and_typography_are_the_same_number_or_quote(self):
        for shown, source in (("90,000 rollouts", "90k rollouts"), ("90k rollouts", "90,000 rollouts"),
                              ("7% of cases", "7.0% of cases"), ("100% of loops", "stops all loops")):
            text = dict.fromkeys(I.STATEMENTS, "It uses " + shown)
            self.assertEqual(I.mechanical(text, TITLE, source, quotes=False), [], shown)
        self.assertEqual(self.problems(what="It answers 87.5% of queries on three datasets."), [])
        self.assertEqual(I.mechanical(GOOD | dict(what_quote="87.5% of queries — against"), TITLE,
                                      ABSTRACT.replace("87.5% of queries, against", "$87.5\\%$ of queries --- against")), [])

    def test_numbered_findings_of_one_sentence_are_separate_results(self):
        source = ("Across two models, we find: (1) shorter notes lose facts; (2) default prompts break after three updates; "
                  "and (3) across four policies in simulated worlds, size matters more than policy. Code is public.")
        for text, one in (("across four policies in simulated worlds, size matters more than policy", True),
                          ("shorter notes lose facts", True), ("default prompts break ... after three updates", True),
                          (source[:source.index(" Code")], True),   # a copy without gaps joins nothing itself
                          ("prompts break after three updates; and (3) across four policies", True),
                          ("shorter notes lose facts ... size matters more than policy", False)):
            with self.subTest(text):
                self.assertEqual(I.passage(text, source), one)
        for quote in ("size matters more than policy", "three updates; and (3) across four policies"):
            self.assertEqual(I.behind(dict(what_quote=quote), source), source[:source.index(" Code")])

    def test_the_check_sees_each_sentence_of_the_finding_the_condition_and_the_whole_source(self):
        paper = dict(title=TITLE, abstract="If all answers differ, the bound holds for three models. " + ABSTRACT)
        text = GOOD | dict(what="The bound holds. It was tested on three models.", what_quote="the bound holds for three models")
        body, parts = I.check_request(paper, text)
        self.assertEqual(parts, ["what", "what", "condition", "why", "idea", "concern", "overall"])
        content = body["messages"][1]["content"]
        for piece in ("7 statements:\n[1] WHAT: The bound holds.\n[2] WHAT: It was tested on three models.\n[3] CONDITION: Only English",
                      'part of the abstract: "If all answers differ, the bound holds for three models."'):
            self.assertIn(piece, content)
        rows = [dict(n=i, risk="", evidence="", verdict="overstated" if i == 2 else "supported", problem="") for i in range(1, 8)]
        self.assertEqual(I.verdict_problems(json.dumps(dict(papers=rows)), parts), ["what: overstated"])
        # Nothing is said about a source that cannot be found.
        self.assertNotIn("part of the abstract", I.check_request(paper, text | dict(what_quote=""))[0]["messages"][1]["content"])

    def test_rejected_words_are_recognised_wherever_they_stand(self):
        words = ["Replay improves success by 12% everywhere."]
        for text, found in ((dict(what="Agents learn. Replay improves success by 12% everywhere."), {"what"}),
                            (dict(concern="Replay improves success by 12% everywhere. It was small."), {"concern"}),
                            (dict(condition="replay  improves success by 12% everywhere"), {"condition"}),
                            (dict(what="Replay improves success by 12% everywhere. 40 tasks were used."), {"what"}),
                            (dict(what="Replay improves success by 12% in one test."), set())):
            with self.subTest(text):
                self.assertEqual(I.repeated(text, words), found)
        # The end of a sentence that was cut at an abbreviation does not reject its repair.
        self.assertEqual(I.repeated(dict(what="Replay helps in one test vs. GPT agents."), ["GPT agents."]), set())

    def test_a_paper_can_have_no_condition(self):
        for said, kept in (("none", ""), ("None.", ""), ("None stated.", ""), ("N/A", ""), ("None of the models was large.", "None of the models was large."), ("Only English text was tested.", "Only English text was tested.")):
            text = I.parse_text(json.dumps(GOOD | dict(condition=said)))
            self.assertEqual(text["condition"], kept)
            self.assertEqual(I.mechanical(text, TITLE, ABSTRACT), [])
        self.assertEqual(I.check_request(dict(title=TITLE, abstract=ABSTRACT), GOOD | dict(condition=""))[1],
                         ["what", "why", "idea", "concern", "overall"])

    def test_a_missing_report_needs_no_quote(self):
        self.assertEqual(self.problems(concern="The abstract does not say how much memory the index uses.",
                                       concern_quote=""), [])

    def test_every_statement_needs_its_own_approval(self):
        rows = [dict(n=i, risk="", evidence="", verdict="supported", problem="") for i in (1, 2, 3)]
        four = ["what", "why", "idea", "concern"]
        text = json.dumps(dict(papers=rows))
        self.assertEqual(I.verdict_problems(text, ["what", "why", "idea"]), [])
        self.assertEqual(I.verdict_problems(text, four), ["concern was not checked"])
        rows[1] |= dict(verdict="contradicted", problem="It used BM25.")
        self.assertEqual(I.verdict_problems(json.dumps(dict(papers=rows)), ["what", "why", "idea"]), ["why: It used BM25."])

    def test_every_finding_needs_its_own_passage_and_the_right_source(self):
        source = ("Title of it. Swapping whole thoughts moves the answer in 61.0% of cases. On GPT-2, however, swapping $k$ "
                  "directions moves only the readout, and speed rises $3.8\\times$. Two larger models were not edited at all.")
        parts, whole = ["what", "concern"], "Swapping whole thoughts moves the answer in 61.0% of cases"
        def found(*items):
            base = dict(statement="WHAT", finding="", credited="", passage=whole, source="", verdict="same", problem="")
            return I.origin_problems(json.dumps(dict(papers=[base | i for i in items])), parts, source)
        for fine in ({}, dict(finding="moves 61% of answers"), dict(passage=f'"…{whole}…"'),
                     dict(finding="Qwen3-4B moves 61% at pass@4, unlike an 8B model"),
                     dict(finding="3.8x faster", passage="and speed rises 3.8x"),
                     dict(finding="3.8x faster", passage="swapping k directions moves only the readout, and speed rises 3.8x"),
                     dict(passage="On GPT-2, however … moves only the readout, and speed rises"),
                     dict(passage="moves the answer in 61.0% of cases. On GPT-2, however, swapping $k$ directions"),
                     dict(finding="2 models untested", passage="Two larger models were not edited")):
            with self.subTest(fine):
                self.assertEqual(found(fine), [])
        for item, fragment in ((dict(verdict="other", problem="Directions did this."), "what: Directions did this."),
                               (dict(verdict="wider"), "what: it credits"), (dict(verdict="absent"), "what: it credits"),
                               (dict(passage="", finding="answers move"), "what: no passage"),
                               (dict(passage="moves the answer"), "what: no passage"),
                               # Words of two sentences, joined into a result that nobody reported.
                               (dict(passage="Swapping whole thoughts … moves only the readout"), "what: no passage"),
                               (dict(passage=whole.replace("61.0", "3.8")), "what: no passage"),
                               (dict(passage=" ".join([source] * 3)), "what: no passage"),
                               (dict(finding="moves 38% of answers"), "what: 38 is not")):
            with self.subTest(item):
                self.assertIn(fragment, " ".join(found(item)))
        self.assertEqual(found({}, dict(statement="CONCERN", verdict="other", problem="Not edited.")), ["concern: Not edited."])
        self.assertEqual(found(dict(statement="CONCERN")), ["what: the source of its finding was not named"])
        for broken in (dict(statement="IDEA"), dict(statement=1), dict(verdict="fine"), dict(extra=1)):
            with self.subTest(broken), self.assertRaises(ValueError):
                found(broken)

    def test_the_source_check_reads_the_whole_abstract_and_only_the_statements_shown(self):
        paper = dict(title=TITLE, abstract=ABSTRACT)
        body, parts = I.origin_request(paper, {"what": "A.", "idea": "B."})
        system, content = (m["content"] for m in body["messages"])
        self.assertEqual((parts, system), (["what", "idea"], I.ORIGIN))
        for piece in (TITLE, I.one_line(ABSTRACT), "2 statements:\n[1] WHAT: A.\n[2] IDEA: B."):
            self.assertIn(piece, content)
        self.assertEqual(body["reasoning_effort"], "medium")
        self.assertEqual(I.origin_request(paper, GOOD, quick=True)[0]["reasoning_effort"], "low")

    def test_a_round_number_is_not_covered_by_its_first_digit(self):
        self.assertIn("20", " ".join(I.mechanical(GOOD | dict(why="It improves success by 20%."), TITLE, "We use 2 sets. " + ABSTRACT)))

    def test_the_authors_words_keep_their_signs(self):
        for source, shown in (("We find p < 0.05 and a gain > 10% on two tasks.",) * 2,
                              (r"It costs \$0.12 per run, against $3 and $5 before.", "It costs $0.12 per run, against $3 and $5 before."),
                              (r"With $x<y$ we <i>gain</i> 5\% on $N$ runs.", "With x<y we gain 5% on N runs.")):
            self.assertEqual(I.opening(source), shown)

    def test_the_fallback_is_the_authors_own_opening(self):
        text = I.opening(ABSTRACT, 90)
        self.assertTrue(ABSTRACT.startswith(text))
        self.assertTrue(text.endswith("."))
        self.assertLess(len(I.opening("word " * 900)), 760)
        self.assertEqual(I.opening("Error falls by $12\\%$ on $N \\times L$ grids when x < 3."), "Error falls by 12% on N × L grids when x < 3.")


if __name__ == "__main__":
    unittest.main()
