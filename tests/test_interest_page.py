"""The public reading list. Relevance, reliability and limitations must never merge."""
from contextlib import closing
from datetime import timedelta
from html import unescape
import json
from pathlib import Path
import re
import sqlite3
import unittest
from unittest.mock import patch

from paper_scout import interest, interest_page as page, interest_run as run
from test_interest_run import ABSTRACT, FINDING, FakeGemini, FeedCase, GOOD, TODAY, paper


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
        self.assertEqual((row["assessment"]["state"], row["assessment"]["note"]), ("disputed", "the two AI readers disagreed"))
        self.assertEqual([x["source"] for x in row["limitations"]], ["AI note on the abstract", "First AI reader of the full text", "Second AI reader, who was not convinced"])
        self.assertEqual(page._limits(row).count("<p><b>"), 3)   # A new paper shows every note, a reviewed one folds the first.
        self.assertEqual(page._limits(row | dict(place="reviewed")).count("<p><b>"), 2)
        self.assertIn("The baseline is much weaker", self.html())

    def test_an_unread_paper_says_so(self):
        self.intake(paper(44))
        self.score()
        row, = self.data()["lists"][0]["papers"]
        self.assertEqual((row["assessment"]["state"], row["assessment"]["note"], row["assessment"]["detail"]),
                         ("awaiting", "not read in full yet", None))
        for label in ("What it is about <span>AI description", "What the authors report <span>quoted from the abstract",
                      "Why it might matter to you <span>AI", "Research idea to try <span>AI", "Methodological limitations",
                      "Scientific assessment", "Relevance to you", "That is missing evidence, not a finding against the paper."):
            self.assertIn(label, self.html())

    def test_current_card_keeps_the_caveats_before_the_fold_and_links_after_it(self):
        self.intake(paper(44))
        self.score()
        self.radar(self.review(44, "inconclusive", second="reader", agreement="disagree",
                               concerns="The baseline is weak.", limitations="One seed only."))
        row, = self.data()["lists"][0]["papers"]
        for place in ("pick", "reviewed"):
            card = row | dict(place=place)
            html = page._card(card, compact=True)
            head, rest = html.split('<details class="inner evidence"><summary>')
            body, links = rest.rsplit("</details>", 1)
            for block in (page._facts(card), page._limits(card), GOOD["about"], "The baseline is weak."):
                self.assertIn(block, head)
            for block in (page._reported(card), page._personal(card), page._readers(card)):
                self.assertIn(block, body)
            self.assertIn(GOOD["concern"], body if place == "reviewed" else head)
            self.assertIn("Full scientific assessment", links)
            self.assertNotIn('class="inner evidence"', page._card(card))
        self.assertIn('class="inner evidence"', self.html())

    def test_radar_states_without_a_result_are_not_presented_as_one(self):
        self.intake(paper(44))
        self.score()
        for status, words in (("queued", "not read in full yet"), ("discovered", "not read in full yet"), ("details", "no current full-text"),
                              ("unavailable", "could not be completed"), ("revised", "an earlier version")):
            self.radar(self.review(44, status))
            shown = self.data()["lists"][0]["papers"][0]["assessment"]
            self.assertEqual((shown["state"], shown["voices"], shown["detail"]), ("awaiting", [], None), status)
            self.assertIn(words, shown["note"])
            self.assertIn("missing evidence", self.html())
        self.radar(self.review(44, "inconclusive", second="r", agreement="agree"))   # A finding is not called missing evidence.
        self.data()
        self.assertIn("Did not pass", self.html())
        self.assertNotIn("No full assessment of this version", self.html())

    def test_pending_revision_is_distinct_from_the_listed_pdf(self):
        self.intake(paper(44))
        self.score()
        self.radar(self.review(44, "revised"))
        row, = self.data()["lists"][0]["papers"]
        row.update(url="https://arxiv.org/abs/2612.30546v1", manuscript="https://arxiv.org/pdf/2612.30546v1")
        self.assertIn("current revision in Research Radar awaits assessment", page._limits(row))
        self.assertNotIn("No full assessment of this version", page._limits(row))
        self.assertIn("Manuscript (listed v1)", page._links(row))
        row.update(manuscript="https://arxiv.org/pdf/2612.30546v2")
        self.assertNotIn("listed v1", page._links(row))

    def test_a_shared_title_does_not_borrow_another_papers_review(self):
        self.intake(paper(44))
        self.score()
        other = self.review(44, "screened", second="reader", agreement="agree", limitations="Another paper's limits.")
        self.radar(other | dict(manuscript="https://arxiv.org/pdf/2505.11111v1"))
        self.assertEqual(self.data()["lists"][0]["papers"][0]["assessment"]["state"], "awaiting")
        self.radar(other | dict(manuscript="https://openreview.net/forum?id=x"))
        self.assertEqual(self.data()["lists"][0]["papers"][0]["assessment"]["state"], "awaiting")

    def test_a_review_without_public_notes_is_still_linked(self):
        self.intake(paper(44))
        self.score()
        self.radar(self.review(44, "screened"))
        self.data()
        self.assertIn('<a href="papers/study-44.html">Full scientific assessment</a>', re.sub(' aria-label="[^"]*"', "", self.html()))

    def test_a_rejected_explanation_shows_the_authors_words_and_says_so(self):
        self.intake(paper(1))
        self.score(FakeGemini(check=lambda c: dict(papers=[])))
        row, = self.data()["lists"][0]["papers"]
        self.assertEqual((row["reported"], row["about"]), ([], None))
        self.assertIn("How the authors begin", self.html())
        self.assertIn("We introduce a replay buffer", self.html())
        self.assertIn("none has passed the check against the abstract", self.html())
        self.assertNotIn('class="inner evidence"', self.html())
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
        self.assertEqual((row["reported"], row["limitations"]), ([FINDING], []))
        self.assertIn("No limitation is recorded yet", self.html())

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


    def withdraw(self, *statements, **changes):
        """Withdraw statements from now on, as an entry in the committed list does."""
        path = self.root / "withdrawn.json"
        path.write_text(json.dumps([dict(paper="x", title="x", withdrawn=str(TODAY), reason="It named the wrong experiment.",
                                         statements=[interest.fingerprint(s) for s in statements]) | changes]))
        self.enterContext(patch.object(interest, "WITHDRAWN", path))

    def two_days(self):
        self.intake(paper(1))
        self.score()
        self.moment += timedelta(days=1)
        run.record_listing(self.path, self.moment.date(), run_listing([paper(2, title="A later study of something else")], True),
                           today=self.moment.date())
        other = GOOD | dict(about="Another study about agents.", why="You could read it.", idea="Try it.", concern="It used few tasks.")
        self.score(FakeGemini(write=lambda c: other))
        return self.rows("SELECT * FROM interest_feeds_v1"), self.rows("SELECT * FROM interest_texts_v1")

    def test_a_withdrawn_explanation_leaves_every_list_and_stays_in_the_private_record(self):
        before = self.two_days()
        lists = self.data()["lists"]
        self.assertEqual((len(lists), lists[1]["papers"][0]["reported"]), (2, [FINDING]))
        self.withdraw(GOOD["why"])   # One wrong statement withdraws the whole explanation.
        for _ in range(2):           # and it stays away each time the site is built
            row, = self.data()["lists"][1]["papers"]
            shown = self.html() + json.dumps(row)
            for key in interest.STATEMENTS:
                self.assertNotIn(GOOD[key], shown)
            self.assertTrue(row["abstract"].startswith("We introduce a replay buffer"))
            self.assertIn("We introduce a replay buffer", self.html())
            self.assertIn("The generated explanation was withdrawn on 24 December 2026: It named the wrong experiment.", self.html())
            self.assertIn("Another study about agents.", self.html())
        self.assertEqual((self.rows("SELECT * FROM interest_feeds_v1"), self.rows("SELECT * FROM interest_texts_v1")), before)

    #: As explanations were stored before 28 December 2026, with a generated summary of the result.
    OLD = dict(condition="It holds for simulated tasks only.", what="Replay makes agents better at everything.",
               what_quote="improves success by 12% over a baseline", why="You could use the buffer.", idea="Because it outperforms, use it.",
               idea_quote="x", concern="Only two benchmarks were used.", concern_quote="On two benchmarks")

    def older(self, **changes):
        """A list and an explanation from before the change, and nothing of what a run would store today."""
        self.intake(paper(1))
        self.score()
        old = self.OLD | changes
        feed = self.feed()
        feed[0]["text"] = {k: old[k] for k in ("condition", "what", "why", "idea", "concern")}
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE interest_texts_v1 SET text=?", (json.dumps(old),))
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(dict(papers=feed)),))
        return self.rows("SELECT * FROM interest_feeds_v1"), self.rows("SELECT * FROM interest_texts_v1")

    def test_an_older_list_shows_the_authors_sentences_and_not_its_summary(self):
        before = self.older()
        source = FINDING.removesuffix(" We test only simulated tasks.")   # nobody had chosen the limiting sentence then
        row, = self.data()["lists"][0]["papers"]
        self.assertEqual((row["reported"], row["about"], row["relevance"]["why"], row["relevance"]["idea"]),
                         ([source], None, self.OLD["why"], None))
        for gone in ("what", "condition", "idea"):
            self.assertNotIn(self.OLD[gone], json.dumps(row) + self.html())
        self.assertIn("written before 28 December 2026", self.html())
        self.assertNotIn('class="inner evidence"', self.html())
        self.score()   # a run that makes the day's list again shows the same
        again, = self.data()["lists"][0]["papers"]
        self.assertEqual((again["reported"], again["earlier"]), ([source], True))
        self.assertEqual(self.rows("SELECT * FROM interest_texts_v1"), before[1])

    def test_an_older_withdrawal_still_works_when_its_words_are_no_longer_shown(self):
        self.older()
        self.withdraw(self.OLD["what"])
        for again in (False, True):
            if again:
                self.score()
            row, = self.data()["lists"][0]["papers"]
            self.assertEqual((row["reported"], row["relevance"]["why"], row["limitations"]), ([], None, []))
            self.assertTrue(row["abstract"].startswith("We introduce a replay buffer"))

    def test_a_withdrawal_reaches_a_list_that_kept_only_other_words(self):
        # A run after the change lists an older text without its summary. The summary is withdrawn later.
        self.older()
        self.score()
        self.assertNotIn("what", self.feed()[0]["text"])
        self.assertEqual(self.data()["lists"][0]["papers"][0]["relevance"]["why"], self.OLD["why"])
        self.withdraw(self.OLD["what"])
        self.assertIsNone(self.data()["lists"][0]["papers"][0]["relevance"]["why"])

    def test_an_older_summary_without_its_source_shows_the_authors_opening(self):
        self.older(what_quote="words that are not there at all")
        row, = self.data()["lists"][0]["papers"]
        self.assertEqual((row["reported"], row["relevance"]["why"]), ([], None))
        self.assertTrue(row["abstract"].startswith("We introduce a replay buffer"))

    def test_every_reported_result_is_one_unbroken_piece_of_the_abstract(self):
        self.intake(*(paper(n) for n in range(12)))
        self.score()
        rows = self.data()["lists"][0]["papers"]
        self.assertTrue(rows)
        for row in rows:
            for part in row["reported"]:
                self.assertIn(part, ABSTRACT)
                self.assertIn(f"<blockquote>{part}</blockquote>", self.html())

    def test_a_withdrawn_explanation_is_not_put_on_a_new_list(self):
        self.intake(paper(1))
        self.withdraw("  " + GOOD["about"].upper().replace(" ", "\n"))
        self.score()
        feed, = self.feed()
        self.assertIsNone(feed["text"])
        self.assertTrue(feed["abstract"].startswith("We introduce a replay buffer"))
        self.assertEqual(self.data()["lists"][0]["papers"][0]["reported"], [])

    def test_publication_stops_rather_than_show_a_withdrawn_statement(self):
        self.two_days()
        self.data()
        before = self.html(), (self.root / "docs" / page.DATA).read_text()
        self.withdraw(GOOD["idea"])
        with patch.object(page, "_current", lambda db, p: p), self.assertRaisesRegex(ValueError, "withdrawn"):
            page.publish(self.root)
        for broken in (dict(reason=" "), dict(statements=[]), dict(statements=[GOOD["about"]]), dict(withdrawn="yesterday")):
            self.withdraw(GOOD["idea"], **broken)
            with self.subTest(broken), self.assertRaises(ValueError):
                page.publish(self.root)
        (self.root / "withdrawn.json").unlink()
        with self.assertRaises(FileNotFoundError):
            page.publish(self.root)
        self.assertEqual((self.html(), (self.root / "docs" / page.DATA).read_text()), before)


class PublicSiteTests(unittest.TestCase):
    """The files committed to this repository, as visitors get them."""
    ROOT = Path(__file__).resolve().parents[1]
    KNOWN = {"900e80c4089b9d17d01f95e89aba26a0fd10feab43d5763c10d0f713f67fe822",
             "7452731248b2876f786634ec383a3854589309450eb613731d50b23a5a9259f8",
             "d2503f0c1fe5bb5395669ae9daa4f2e8401d870d0afc30a998a81b82e5c02946",
             "5b202b2e8ffa884418768f08f9b1553e3137a4e7ff48d4a43a6b21208db40a42",
             "88c12fb7065b3f07c80e93ce57394e646769ff64412c7b9a0b5723692a28e74e",
             "66002f88d7a50ca53ce556e6c92f1010181ea4edc99fa8dbd65ab26026dffb09",
             "d115142fce38779779af1f3f0bff692b1d7388b348e1c59f3dcf047c492d6a45",
             "e423df2808bb4b421b8ad3969d786f7edc77907be4466369e768bb60e292098d",
             "462e437e622204d2389feee83402bc578faaed00d68c01bcfafed2037bc2c58a",
             "91a386b70ec1d86d17eec147d717da857605c090296df2924edb2068ad1bfa4d",
             "c07b1ac96b8d2b128298db6733d37581c7096bc44ad6bc9f52576abcc1ad6722",
             "79d470f85b28ed0bf92ce86c8a5b187a2bc37ce2078cc307b00488cf31d41864",
             "c77117c9643f9b8fc2dbe463dafeeaedbf0ef5cabe44587732479f72b812efec",
             "6d664430cf86f99ac78cef5fad5a20845265820eee6ae578ed9c60a8b129d7b2",
             "10b5ef5a9a2ad0e1cf6c10a191668f834f11af2f61d75a7da51fa940569e5d39",
             "b4b945229e45645f3d70a9a0c054879695b155f751ba43d6b60da176811e7b4b",
             "68e73cedf6fb0e86e027d6ca00ec4c40b5816dd79b87be423887a55d18d22374",
             "55834d759f5a92f9b11cc9085a4dbe73bcbf11b48bbf2b4d07c243bb7fe09886",
             "834649b914bc0a5d3bb4f6460ccfca86d6bd6794efcb42b5e47327b24af107ee"}

    @staticmethod
    def marks(html):
        """Fingerprints of every paragraph and quotation a reader sees, without its label."""
        texts = re.findall(r"<(?:p|blockquote)\b[^>]*>(.*?)</(?:p|blockquote)>", html, re.S)
        return {interest.fingerprint(unescape(re.sub(r"<b>.*?</b>|<[^>]+>", "", text))) for text in texts}

    def test_no_withdrawn_explanation_is_in_the_published_files(self):
        withdrawn = interest.withdrawals()
        self.assertLessEqual(self.KNOWN, withdrawn.keys())   # A withdrawal is never undone by accident.
        data = json.loads((self.ROOT / "docs" / page.DATA).read_text())
        self.assertFalse(withdrawn.keys() & map(interest.fingerprint, page._strings(data)))
        self.assertFalse(withdrawn.keys() & self.marks((self.ROOT / "docs" / page.PAGE).read_text()))

    def test_the_search_recognises_each_statement_on_a_card(self):
        row = dict(paper="arxiv:1", title="T", url=None, published="2026-12-20", place="pick", topic="JEPA", second="none",
                   terms_only=False, score=90, ranks=dict(relevance=90, novelty=90, inspiration=90, credibility=90),
                   text={k: f"{k} & a “quoted” claim < 5%." for k in interest.CARD})
        found = self.marks(page._card(page.describe(row, lambda p: {}, "2026-12-20T06:00:00+00:00")))
        for text in row["text"].values():
            self.assertIn(interest.fingerprint(text), found)


def run_listing(papers, complete):
    from test_interest_run import listing
    return listing(papers, complete=complete)


if __name__ == "__main__":
    unittest.main()
