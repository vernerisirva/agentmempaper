"""Score arithmetic and the explanation checks that need no model."""
from datetime import date
from hashlib import sha256
import json
import unittest

from paper_scout import interest as I
from paper_scout.provider_budget import USD, bound

ABSTRACT = ("We propose a memory index for agents. It answers 87.5% of queries, against 71% for BM25, on three datasets. "
            "We prove a lower bound for tree search. Gains are associated with longer contexts. "
            "Our method is limited to English text.")
TITLE = "A Memory Index for Agents"
GOOD = dict(finding="We propose a memory index for agents. It answers 87.5% of queries, against 71% for BM25, on three datasets.",
            limit="Our method is limited to English text.", about="An index that helps agents find stored memories, tested against keyword search.",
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

    def test_three_topics_move_from_the_high_band_to_the_very_high_band(self):
        self.assertEqual(I.RAISED, ("Agent evaluation", "Silent failure detection", "Epistemic calibration"))
        for topic in I.RAISED:
            values = [I.raised(item(topic=topic, relevance=v)) for v in range(101)]
            self.assertEqual([values[v] for v in (0, 44, 45, 55, 65, 75, 85, 100)], [0, 44, 45, 62, 80, 90, 100, 100])
            self.assertEqual(values, sorted(values))
            self.assertEqual(len(set(values[:86])), 86)   # Two papers of a topic never become equal below the top.
            self.assertTrue(I.outside(item(topic=topic, relevance=44)))
            self.assertFalse(I.outside(item(topic=topic, relevance=45)))
        for topic in set(I.TOPICS) - set(I.RAISED):
            self.assertEqual([I.raised(item(topic=topic, relevance=v)) for v in range(101)], list(range(101)))
        self.assertEqual(I.raised(item(topic="World models", second="Agent evaluation", relevance=70)), 70)   # The first topic decides.

    def test_only_relevance_moves_and_the_reference_stays_as_the_prompt_gave_it(self):
        plain, up = item(topic="World models", relevance=70), item(topic="Agent evaluation", relevance=70)
        self.assertEqual(I.scales(up), I.scales(plain) | dict(relevance=85))
        self.assertEqual(I.make_reference([up]), I.make_reference([plain]))

    def test_the_scoring_prompt_is_the_one_behind_the_stored_scores(self):
        """A changed prompt or topic list makes old and new scores two different things.

        It then needs a new VERSION, a reference file made with it, and a decision on the stored scores.
        """
        self.assertEqual((I.VERSION, sha256("\n".join([I.SCORE, *I.TOPICS]).encode()).hexdigest()[:16]), ("interest-v1", "48b7eeb5e7a97fa3"))
        self.assertEqual(sha256(I.COMPARE.encode()).hexdigest()[:16], "a9071b3b1ef6f92f")   # The side-by-side pass.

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
                            (I.check_request(paper, GOOD)[0], 1)):
            self.assertLess(bound("google", body, date(2027, 1, 5))[0], USD // 5)

    def test_malformed_repeated_and_out_of_range_entries_are_dropped(self):
        rows = [item(), item(n=2, relevance=101), item(n=3, topic="Cooking"), item(n=4), item(n=4), item(n=9),
                item(n=5, novelty=True), item(n=6) | dict(extra=1), "text", item(n=7)]
        self.assertEqual(set(I.parse_list("score", json.dumps(dict(papers=rows)), 8)), {1, 7})


class ExplanationTests(unittest.TestCase):
    def problems(self, **changes):
        return I.mechanical(GOOD | changes, TITLE, ABSTRACT)

    def answer(self, **changes):
        text = {k: v for k, v in GOOD.items() if k not in ("finding", "limit")}
        return I.parse_text(json.dumps(dict(first=2, last=2, limit=5) | text | changes), ABSTRACT)

    def test_a_faithful_text_passes(self):
        self.assertEqual(self.problems(), [])

    def test_the_result_is_copied_from_the_abstract_and_never_written(self):
        self.assertEqual(self.answer(), GOOD)   # "It answers" brings the sentence that says what "it" is.
        self.assertFalse({"finding", "what"} & I.SCHEMAS["write"]["properties"].keys())
        for wrong in (dict(first=0), dict(first=3, last=2), dict(last=9), dict(first=1, last=5), dict(limit=7), dict(first="2"),
                      dict(first=True), dict(finding="It answers 99% of queries.")):
            with self.subTest(wrong), self.assertRaises(ValueError):
                self.answer(**wrong)

    def test_generated_statements_may_not_tell_a_result(self):
        for key, value in (("about", "An index that answers 87.5% of queries."), ("why", "It shows that keyword search is weak."),
                           ("idea", "Use it, because it outperforms BM25."), ("about", "It significantly helps agents."),
                           ("concern", "It fails on 12% of queries."), ("concern", "It reveals that long contexts hurt.")):
            with self.subTest(value):
                self.assertIn(key + " ", " ".join(I.results(key, value)))
                self.assertTrue(self.problems(**{key: value}))
        for key, value in (("about", "A test of whether Opus 5 and Qwen2.5-7B can improve an 8B model at pass@4."),
                           ("why", "If the finding holds, you could drop keyword search."), ("concern", "Only 3 datasets and one 1.5B model were used."),
                           ("idea", "Try to find which memories an agent needs.")):
            with self.subTest(value):
                self.assertEqual(I.results(key, value), [])

    def test_strong_words_guide_the_check_and_do_not_reject_a_fair_paraphrase(self):
        text = GOOD | dict(about="An index that guarantees correct answers.", why="We prove a bound you can use.")
        self.assertEqual(I.strong_words(text, TITLE, ABSTRACT), ['ABOUT says "guarantee"'])
        self.assertNotIn("guarantee", " ".join(I.mechanical(text, TITLE, ABSTRACT)))
        body, _ = I.check_request(dict(title=TITLE, abstract=ABSTRACT), text)
        self.assertIn('ABOUT says "guarantee"', body["messages"][1]["content"])

    def test_invented_numbers_and_quotes_are_found_without_a_model(self):
        for change, fragment in ((dict(concern="Only 95 queries were used."), "95"),
                                 (dict(idea_quote="It answers 95% of queries"), "idea starts from a quote"),
                                 (dict(concern=""), "empty"), (dict(why="word " * 40), "longer"),
                                 (dict(idea="See https://example.org"), "link"),
                                 (dict(concern_quote=""), "concern starts from a quote")):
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
        self.assertEqual(self.problems(why="It could raise relative horizon-adjusted exploration (RHAE)."),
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
            self.assertEqual(I._foreign("It uses " + shown, I._numbers(source)), set(), shown)
        self.assertEqual(self.problems(concern="Only 3 datasets were used."), [])
        self.assertIn("20", " ".join(self.problems(concern="Only 20 datasets were used.")))   # not covered by its first digit
        self.assertEqual(I.mechanical(GOOD | dict(idea_quote="87.5% of queries — against"), TITLE,
                                      ABSTRACT.replace("87.5% of queries, against", "$87.5\\%$ of queries --- against")), [])

    def test_the_check_sees_each_statement_the_quotation_and_the_whole_source(self):
        paper = dict(title=TITLE, abstract=ABSTRACT)
        text = GOOD | dict(about="An index for agents. It is compared with keyword search.")
        body, parts = I.check_request(paper, text)
        self.assertEqual(parts, ["about", "about", "why", "idea", "concern", "quoted"])
        system, content = (m["content"] for m in body["messages"])
        self.assertEqual(system, I.CHECK)
        for piece in ("6 statements:\n[1] ABOUT: An index for agents.\n[2] ABOUT: It is compared with keyword search.\n[3] WHY: ",
                      f'Quoted on the card: "{GOOD["finding"]}"', f'as a limit: "{GOOD["limit"]}"', "ABSTRACT: " + I.one_line(ABSTRACT),
                      "[6] QUOTED: " + I.QUOTED):
            self.assertIn(piece, content)
        self.assertNotIn("as a limit", I.check_request(paper, GOOD | dict(limit=""))[0]["messages"][1]["content"])
        rows = [dict(n=i, risk="", evidence="", verdict="outcome" if i == 2 else "supported", problem="") for i in range(1, 7)]
        self.assertEqual(I.verdict_problems(json.dumps(dict(papers=rows)), parts), ["about: outcome"])
        self.assertEqual(I.refused(json.dumps(dict(papers=rows)), text), ["It is compared with keyword search."])
        self.assertEqual((body["reasoning_effort"], I.check_request(paper, GOOD, quick=True)[0]["reasoning_effort"]), ("medium", "low"))

    def test_rejected_words_are_recognised_wherever_they_stand(self):
        words = ["Replay improves success by 12% everywhere."]
        for text, found in ((dict(about="Agents learn. Replay improves success by 12% everywhere."), {"about"}),
                            (dict(concern="Replay improves success by 12% everywhere. It was small."), {"concern"}),
                            (dict(why="replay  improves success by 12% everywhere"), {"why"}),
                            (dict(about="Replay improves success by 12% everywhere. 40 tasks were used."), {"about"}),
                            (dict(about="Replay improves success by 12% in one test."), set())):
            with self.subTest(text):
                self.assertEqual(I.repeated(text, words), found)
        for text in ("It compares replay vs. plain search on long tasks.", "It uses contrastive learning.", "It is by Li et al. Results differ.",
                     'It is called "memory."', "(It uses two seeds.)"):
            with self.subTest(text):   # short sentences and abbreviations too
                self.assertIn(("about", text), I.spoken(dict(about=f"Studies agents. {text}")))
                self.assertEqual(I.repeated(dict(about=f"Studies agents. {text} We like it."), [text]), {"about"})

    def test_a_rejected_quotation_does_not_return_with_less_around_it(self):
        before = [dict(check="c", problems=["quoted: Only simulated."], text=dict(finding="A wins. B loses.", limit="C is slow."))]
        for text, bad in ((dict(finding="A wins.", limit=""), True), (dict(finding="B loses.", limit="C is slow."), True),
                          (dict(finding="A wins. B loses. We used two seeds.", limit=""), False), (dict(finding="D wins.", limit="C is slow."), False)):
            with self.subTest(text):
                self.assertEqual(I.misquoted(text, before), bad)

    def test_a_quote_may_copy_the_cleaned_text(self):
        source = r"The bound is $\widetilde{O}(\log n)$ for all $n$ agents."
        self.assertEqual(I.mechanical(GOOD | dict(idea_quote="bound is Õ(log n) for all n agents", concern_quote="bound is Õ(log n)"), TITLE, source), [])

    def test_a_missing_report_needs_no_quote(self):
        self.assertEqual(self.problems(concern="The abstract does not say how much memory the index uses.",
                                       concern_quote=""), [])

    def test_every_statement_needs_its_own_approval(self):
        rows = [dict(n=i, risk="", evidence="", verdict="supported", problem="") for i in (1, 2, 3)]
        four = ["about", "why", "idea", "concern"]
        text = json.dumps(dict(papers=rows))
        self.assertEqual(I.verdict_problems(text, four[:3]), [])
        self.assertEqual(I.verdict_problems(text, four), ["concern was not checked"])
        rows[1] |= dict(verdict="contradicted", problem="It used BM25.")
        self.assertEqual(I.verdict_problems(json.dumps(dict(papers=rows)), four[:3]), ["why: It used BM25."])

    def test_an_older_summary_gives_way_to_the_sentences_it_was_made_from(self):
        old = dict(condition="Only English.", what="The index answers nearly all queries.", what_quote="87.5% of queries, against $71$% for",
                   why="You could use it.", idea="It outperforms BM25, so try it.", concern="Only 3 datasets were used.")
        self.assertEqual(I.shown(old, ABSTRACT), dict(finding=GOOD["finding"], earlier=True, why="You could use it.", concern="Only 3 datasets were used."))
        # No check read these sentences alone, so the two before them come along.
        last = I.shown(old | dict(what_quote="limited to English text"), ABSTRACT)["finding"]
        self.assertTrue(last.startswith("We prove a lower bound") and last.endswith("English text."))
        lean = "We build Tether. It is small. It keeps facts. It has rules. It wins twice. It ends here."
        self.assertEqual(I.shown(old | dict(what_quote="It wins twice"), lean)["finding"], "We build Tether. It is small. It keeps facts. It has rules. It wins twice.")
        self.assertIsNone(I.shown(old | dict(what_quote="It answers 99% of everything"), ABSTRACT))
        self.assertIsNone(I.shown(old | dict(what_quote=""), ABSTRACT))
        self.assertIsNone(I.shown(None, ABSTRACT))
        self.assertEqual(I.shown(GOOD, ABSTRACT), {k: v for k, v in GOOD.items() if not k.endswith("_quote")})


if __name__ == "__main__":
    unittest.main()
