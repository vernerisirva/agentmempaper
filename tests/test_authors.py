"""The authors' own sentences: whole, unchanged, neighbouring, and with what qualifies them."""
import unittest

from paper_scout import authors as A


class SentenceTests(unittest.TestCase):
    def test_sentences_are_whole_and_unchanged(self):
        for text, found in (("We test Ada vs. Bert. It helps.", ["We test Ada vs. Bert.", "It helps."]),
                            ("Results of Smith et al. Differ here. Yes.", ["Results of Smith et al. Differ here.", "Yes."]),
                            ("It gains 3.5 points. (We used two seeds.) Fine.", ["It gains 3.5 points.", "(We used two seeds.)", "Fine."]),
                            ("Three parts (a first. A second) matter. End.", ["Three parts (a first. A second) matter.", "End."]),
                            ("One sentence without an end", ["One sentence without an end"]), ("", [])):
            with self.subTest(text):
                self.assertEqual(A.sentences(text), found)
        long = "Ten words stand here so that this one is long. " * 80
        self.assertTrue(all(s == "Ten words stand here so that this one is long." for s in A.sentences(long)))   # none is cut

    def test_the_authors_words_keep_their_signs(self):
        for source, shown in (("We find p < 0.05 and a gain > 10% on two tasks.",) * 2,
                              (r"It costs \$0.12 per run, against $3 and $5 before.", "It costs $0.12 per run, against $3 and $5 before."),
                              (r"With $x<y$ we <i>gain</i> 5\% on $N$ runs.", "With x<y we gain 5% on N runs."),
                              (r"Error falls by $12\%$ on $N \times L$ grids when x < 3.", "Error falls by 12% on N × L grids when x < 3."),
                              (r"The rate is $\frac{1}{2}\sqrt{T}$ for $\mathcal{O}(\log n)$.", "The rate is (1/2)√T for O(log n).")):
            self.assertEqual(A.readable(source), shown)

    def test_mathematics_keeps_its_meaning(self):
        for source, shown in ((r"$c(2^{(b+\log_2(1/\delta))/n}-1)$", "c(2^((b+log_2(1/δ))/n)-1)"), (r"$T^{2/3}$ and $10^{-3}$", "T^(2/3) and 10^-3"),
                              (r"$\widetilde{\mathcal{O}}(\sqrt{K V_T T})$", "Õ(√(K V_T T))"), (r"for $K \in \{2, 4\}$", "for K ∈ {2, 4}"),
                              (r"from 9.9$\to$4.2pp to $\leq$1.5%, a 2$\times$2 grid", "from 9.9→4.2pp to ≤1.5%, a 2×2 grid"),
                              (r"$p\geq\frac{a+b}{c}$", "p≥(a+b)/c"), ("10<sup>-3</sup> of x<sub>i+1</sub>", "10^-3 of x_(i+1)"),
                              (r"$\theta\in\mathbb{R}^d$ and $O(n\log n)$", "θ∈R^d and O(n log n)"), (r"{B}ayesian \textbf{big \emph{win}}", "Bayesian big win"),
                              (r"$\sqrt{\log(eT)}\,T^{2}m$ and $\sqrt {n+1}$", "√(log(eT)) T^2 m and √(n+1)"), (r"$1/\frac{a}{b}$", "1/(a/b)"),
                              (r"10\,000 runs at 2.8\,GMAC, a $2\times$3 grid", "10000 runs at 2.8 GMAC, a 2×3 grid")):
            with self.subTest(source):
                self.assertEqual(A.readable(source), shown)

    def test_a_sentence_with_unknown_marks_is_never_quoted(self):
        found = A.sentences(r"We gain 3 points. Our \method{A}{B} costs less. Data are public.")
        self.assertEqual(found[1], r"Our \method{A}{B} costs less.")   # its groups stay as they were
        self.assertEqual(A.quote(found, 1, 1), ("We gain 3 points.", ""))
        for pick in ((2, 2), (1, 2), (3, 3, 2)):
            with self.subTest(pick), self.assertRaises(ValueError):
                A.quote(found, *pick)

    def test_a_passage_brings_what_it_leans_on_and_what_takes_it_back(self):
        found = A.sentences("All runs share retries. Under this protocol, A reaches 80 points. However, B gains nothing. We release code. "
                            "C doubles speed. The gain disappears on long tasks. Data are public. On two sets it wins. "
                            "A small model trained this way wins. For C, however, it loses.")
        for pick, whole in (((2, 2), (1, 3)), ((5, 5), (5, 6)), ((4, 4), (4, 4)), ((3, 3), (1, 3)), ((7, 7), (7, 7)), ((8, 8), (7, 8)), ((9, 9), (7, 10))):
            with self.subTest(pick):
                self.assertEqual(A.run(found, *pick), whole)
        for wrong in ((0, 1), (3, 2), (1, 4), (10, 11)):
            with self.subTest(wrong), self.assertRaises(ValueError):
                A.run(found, *wrong)

    def test_only_neighbours_are_joined(self):
        text = "A reaches 80 points. We release code. B gains nothing. Data are public. C is slow."
        found = A.sentences(text)
        self.assertEqual(A.quote(found, 1, 1, 3), ("A reaches 80 points.", "B gains nothing."))
        self.assertEqual(A.quote(found, 1, 1, 2), ("A reaches 80 points. We release code.", ""))
        self.assertEqual(A.quote(found, 3, 4, 3), ("B gains nothing. Data are public.", ""))
        self.assertEqual(A.quote(found, 3, 3), ("B gains nothing.", ""))
        for first in range(1, 6):
            for limit in range(6):
                for part in A.quote(found, first, first, limit):
                    self.assertIn(part, text)   # always one unbroken piece of the abstract

    def test_the_fallback_is_the_authors_own_opening(self):
        text = "First we say this. Then we say that. " + "More words follow in the middle. " * 30
        self.assertEqual(A.opening(text, 40), "First we say this. Then we say that.")
        self.assertTrue(A.opening("word " * 900))
        self.assertEqual(A.opening("(c) 2026 A Person. Licensed under CC BY 4.0. We study one thing."), "We study one thing.")
        self.assertEqual(A.opening("Copyright law shapes training data. We ask how."), "Copyright law shapes training data. We ask how.")
        self.assertEqual(A.opening(r"We build \method{X}. It is small. It wins. Then \foo{} comes."), "It is small. It wins.")


if __name__ == "__main__":
    unittest.main()
