"""The public reading list. Relevance, reliability and limitations must never merge."""
from datetime import timedelta
import json
import unittest

from paper_scout import interest_page as page, interest_run as run
from test_interest_run import FakeGemini, FeedCase, GOOD, TODAY, paper


class PageTests(FeedCase):
    def radar(self, *rows):
        path = self.root / "docs/data/radar.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(dict(papers=rows)))

    def review(self, n, status, **review):
        return dict(title=f"Replay study number {n} for agents", detail=f"papers/study-{n}.html", status=status,
                    manuscript=f"https://arxiv.org/pdf/2612.{n:05d}v1", review=review or None)

    def data(self):
        self.assertTrue(page.publish(self.root)["published"])
        return json.loads((self.root / "docs" / page.DATA).read_text())

    def html(self):
        return (self.root / "docs" / page.PAGE).read_text()

    def test_without_a_list_nothing_is_published(self):
        self.intake(paper(1))
        self.assertEqual(page.publish(self.root), dict(published=False))
        self.assertFalse((self.root / "docs" / page.PAGE).exists())

    def test_a_negative_review_is_shown_and_does_not_hide_or_move_a_paper(self):
        self.intake(paper(44), paper(30))
        self.score()
        self.radar()
        before = [p["title"] for p in self.data()["lists"][0]["papers"]]
        self.radar(self.review(44, "inconclusive", second="reader", agreement="disagree", concerns="The baseline is much weaker than stated.",
                               limitations="Only one seed was used."))
        papers = self.data()["lists"][0]["papers"]
        self.assertEqual([p["title"] for p in papers], before)
        row = next(p for p in papers if " 44 " in p["title"])
        self.assertIn("The two AI readers disagreed", row["reliability"]["full_text"])
        self.assertEqual([x["source"] for x in row["limitations"]],
                         ["Abstract", "Second full-text reader", "First full-text reader"])
        self.assertIn("The baseline is much weaker", self.html())

    def test_an_unread_paper_says_so(self):
        self.intake(paper(44))
        self.score()
        row, = self.data()["lists"][0]["papers"]
        self.assertEqual((row["reliability"]["full_text"], row["reliability"]["read"]), (page.UNREAD, False))
        for label in ("Reading relevance", "Scientific reliability", "Methodological limitations"):
            self.assertIn(label, self.html())

    def test_radar_states_without_a_result_are_not_presented_as_one(self):
        self.intake(paper(44))
        self.score()
        for status, words in (("queued", page.UNREAD), ("discovered", page.UNREAD), ("details", "No current full-text"),
                              ("unavailable", "could not be completed"), ("revised", "An earlier version")):
            self.radar(self.review(44, status))
            shown = self.data()["lists"][0]["papers"][0]["reliability"]
            self.assertFalse(shown["read"], status)
            self.assertIn(words, shown["full_text"])

    def test_each_kind_of_review_is_described_as_what_it_is(self):
        for status, review, words, read in (
                ("screened", dict(second="r", agreement="agree"), "Both AI readers agreed", True),
                ("inconclusive", dict(second="r", agreement="agree"), "Neither AI reader could confirm", True),
                ("inconclusive", dict(model="m"), "inconclusive.", True),
                ("queued", dict(origin="production"), "The second review is still open", True),
                ("queued", dict(origin="pilot"), "has not started", False),
                ("queued", dict(origin="preliminary"), "has not started", False)):
            text, known = page.reading(dict(status=status, review=review))
            self.assertIn(words, text)
            self.assertEqual(known, read)

    def test_a_shared_title_does_not_borrow_another_papers_review(self):
        self.intake(paper(44))
        self.score()
        other = self.review(44, "screened", second="reader", agreement="agree", limitations="Another paper's limits.")
        self.radar(other | dict(manuscript="https://arxiv.org/pdf/2505.11111v1"))
        self.assertEqual(self.data()["lists"][0]["papers"][0]["reliability"]["full_text"], page.UNREAD)
        self.radar(other | dict(manuscript="https://openreview.net/forum?id=x"))
        self.assertTrue(self.data()["lists"][0]["papers"][0]["reliability"]["read"])

    def test_a_review_without_public_notes_is_still_linked(self):
        self.intake(paper(44))
        self.score()
        self.radar(self.review(44, "screened"))
        self.data()
        self.assertIn('<a href="papers/study-44.html">See the review</a>', self.html())

    def test_a_rejected_explanation_shows_the_authors_words_and_says_so(self):
        self.intake(paper(1))
        self.score(FakeGemini(check=lambda c: dict(papers=[])))
        row, = self.data()["lists"][0]["papers"]
        self.assertIsNone(row["summary"])
        self.assertIn("We introduce a replay buffer", self.html())
        self.assertIn("No generated summary has passed", self.html())
        self.assertNotIn(GOOD["why"], self.html())

    def test_missing_listings_and_unscored_papers_are_admitted(self):
        self.intake(paper(1))
        self.score()
        self.data()
        self.assertEqual(self.html().count('class="warning"'), 1)   # only the hidden notice for an outdated page
        self.assertIn(f'id="stale" data-day="{TODAY}" hidden', self.html())
        run.record_listing(self.path, TODAY - timedelta(days=1), run_listing([paper(2)], complete=False), today=TODAY)
        self.score(FakeGemini(score=lambda c: "{"))
        data = self.data()
        self.assertEqual((data["missing_days"], data["unscored"]), ([str(TODAY - timedelta(days=1))], 1))
        self.assertIn("This list is incomplete", self.html())

    def test_text_from_papers_and_models_is_escaped(self):
        self.intake(paper(1, title="Replay <script>alert(1)</script> study 1"))
        self.score()
        self.data()
        self.assertNotIn("<script>alert", self.html())

    def test_a_missing_statement_is_said_and_not_filled_in(self):
        self.intake(paper(1))
        def check(content):
            answer = FakeGemini.check(None, content)
            if "CONCERN: " in content:
                answer["papers"][3].update(verdict="contradicted", problem="The abstract does report it.")
            return answer
        self.score(FakeGemini(check=check))
        row = self.data()["lists"][0]["papers"][0]
        self.assertEqual((row["summary"], row["limitations"]), (GOOD["what"], []))
        self.assertIn("No limitation has been confirmed yet", self.html())

    def test_control_characters_do_not_reach_the_page(self):
        self.intake(paper(1, title="Replay \x00study\x0c 1"))
        self.score()
        self.data()
        self.assertNotRegex(self.html(), r"[\x00-\x08\x0b\x0c\x0e-\x1f]")

    def test_no_private_field_is_published(self):
        self.intake(*(paper(n) for n in range(12)))
        self.score()
        text = json.dumps(self.data())
        for word in ("reference", "owner", "usage", "attempts", "response"):
            self.assertNotIn(f'"{word}"', text)


def run_listing(papers, complete):
    from test_interest_run import listing
    return listing(papers, complete=complete)


if __name__ == "__main__":
    unittest.main()
