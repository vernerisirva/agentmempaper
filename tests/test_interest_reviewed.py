"""Reviewed papers beside the day's new ones: what may appear, when it may return, and what it can never cost."""
from contextlib import closing, redirect_stderr, redirect_stdout
from datetime import timedelta
from hashlib import sha256
import io
import json
import os
import re
import sqlite3
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

import numpy as np

from paper_scout import interest, interest_budget, interest_history, interest_page as page, interest_reviewed as reviewed, interest_run as run
from paper_scout import preliminary_pilot
from paper_scout.provider_budget import USD
from paper_scout.runtime_snapshot import STATE_PATHS
from test_interest_run import FLAT, GOOD, TODAY, FakeGemini, FeedCase, listing, paper

NOTES = dict(origin="production", model="m", second="r", support="The evidence supports the main claims. [E07e56a52de0e65fa-B0002]",
             limitations="Only one seed was used. [E07e56a52de0e65fa-B0002, E07e56a52de0e65fa-B0014] A second sentence follows.",
             reviewed_at="2026-12-20T01:00:00+00:00", opportunity="A question?", findings="Everything is better.")
PASSED = dict(status="screened", review=NOTES | dict(agreement="agree", first_position="pass", second_position="pass", concerns=None))
DISPUTED = dict(status="inconclusive", review=NOTES | dict(agreement="disagree", first_position="pass", second_position="uncertain",
                                                          concerns="The baseline is much weaker than stated."))
FAILED = dict(status="inconclusive", review=NOTES | dict(agreement="agree", first_position="uncertain", second_position="uncertain",
                                                        concerns="Nothing was compared."))


class SectionCase(FeedCase):
    """A library of older papers, each with a score, and the public Radar row that a test gives it."""

    def setUp(self):
        super().setUp()
        # The real test for reserved papers, because it reads more fields than a stand-in would.
        self.enterContext(patch.object(preliminary_pilot, "exclusion_index", lambda root, claims: ({}, self.hidden, None)))
        self.enterContext(patch.object(reviewed, "HELD", self.root / "held.json"))
        self.rows_of_radar = {}
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS papers(canonical_key TEXT PRIMARY KEY, title TEXT, abstract TEXT, source TEXT,
                source_id TEXT, arxiv_id TEXT, doi TEXT, url TEXT, published_date TEXT, relevance_decision TEXT, first_seen_at TEXT)""")

    def radar(self, n, state, title=None):
        aid = f"2612.{n:05d}"
        self.rows_of_radar[n] = dict(title=title or f"Older study {n}", detail=f"papers/older-{n}.html",
                                     manuscript=f"https://arxiv.org/pdf/{aid}v1") | state
        path = self.root / reviewed.RADAR
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(dict(papers=list(self.rows_of_radar.values()))))

    def older(self, n, state=PASSED, *, topic=None, relevance=99, novelty=99, title=None, **item):
        """A paper of the library, not of the day's new ones."""
        aid, title = f"2612.{n:05d}", title or f"Older study {n}"
        self.radar(n, state, title)
        item = dict(topic=topic or interest.TOPICS[n % 18], second="none", terms_only=False, idea="reuse failed runs as replay data",
                    impact=50, relevance=relevance, novelty=novelty, transfer=99, connection=99, opportunity=99, credibility=99) | item
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO papers VALUES(?,?,?,'arxiv',?,?,NULL,?,?,'relevant','2026-11-21')",
                       ("key-" + aid, title, "We study one thing. It works in our tests. We used one seed.", aid, aid,
                        "https://arxiv.org/abs/" + aid, "2026-11-20"))
            db.execute("INSERT INTO interest_scores_v1 VALUES(?,?,'score','2026-12-20','r',?)",
                       ("arxiv:" + aid, interest.VERSION, json.dumps(item)))

    def a_list(self):
        run.record_listing(self.path, self.moment.date(), listing([paper(900 + self.moment.day, title=f"New {self.moment:%A} work 44",
                           day=self.moment.date() - timedelta(days=1))]), today=self.moment.date())
        self.score()

    def add(self, model=None, encode=None, stopped=None):
        self.section_model = model or FakeGemini(write=lambda c: GOOD | dict(
            first=1, last=2, limit=3, idea_quote="We study one thing", concern="It used one seed.", concern_quote="We used one seed"))
        self.owner = interest_budget.open_run(self.path)
        try:
            with redirect_stderr(io.StringIO()):
                return reviewed.add(self.root, self.owner, self.moment.date(), transport=self.section_model, reference=FLAT, pause=0, stopped=stopped,
                                    encode=encode or (lambda texts: np.eye(len(texts))))
        finally:
            interest_budget.InterestLedger(self.path, self.owner).close()

    def section(self):
        feed, = self.rows("SELECT feed FROM interest_feeds_v1 WHERE day=?", str(self.moment.date()))
        return json.loads(feed[0]).get("reviewed")

    def numbers(self):
        return [int(p["paper"][-5:]) for p in self.section()]

    def tomorrow(self):
        self.moment += timedelta(days=1)
        self.a_list()


class ChoiceTests(SectionCase):
    def test_the_new_papers_stay_as_they_are(self):
        self.intake(*(paper(n) for n in range(1, 15)))
        self.score()
        before = self.feed()
        for n in range(101, 105):
            self.older(n)
        result = self.add()
        self.assertEqual((result["chosen"], result["explained"], len(self.section())), (3, 3, 3))
        same = [{k: v for k, v in p.items() if k not in ("related", "assessment")} for p in self.feed()]
        self.assertEqual(same, before)
        self.assertEqual(sum(p["place"] == "pick" for p in same), 5)

    def test_only_papers_that_passed_or_are_disputed_appear(self):
        self.a_list()
        states = [FAILED, dict(status="queued", review=None), dict(status="unavailable", review=None), dict(status="revised", review=None),
                  dict(status="screened", review=None), dict(status="inconclusive", review=None),
                  dict(status="queued", review=NOTES | dict(second=None)), dict(status="screened", review=NOTES | dict(origin="pilot", second=None))]
        for n, state in enumerate(states, 101):
            self.older(n, state)
        self.older(120, DISPUTED)
        self.add()
        self.assertEqual(self.numbers(), [120])

    def test_the_best_fit_comes_first_and_a_weak_one_never(self):
        self.a_list()
        self.older(101, relevance=90, topic="Agentic memory")
        self.older(102, relevance=97, topic="World models")
        self.older(103, relevance=46, novelty=10)
        self.older(104, topic=interest.OUTSIDE)
        self.add()
        self.assertEqual(self.numbers(), [102, 101])

    def test_the_topics_that_the_owner_raised_count_as_raised_here_too(self):
        self.a_list()
        self.older(101, relevance=84, topic="World models")
        self.older(102, relevance=80, topic="Silent failure detection")
        self.older(103, relevance=80, topic="JEPA")
        self.add()
        self.assertEqual(self.numbers()[0], 102)
        with patch.object(interest, "RAISED", ()):
            self.tomorrow()
            for n, relevance, topic in ((111, 84, "World models"), (112, 80, "Silent failure detection")):
                self.older(n, relevance=relevance, topic=topic)
            self.add()
        self.assertLess(self.numbers().index(111), self.numbers().index(112))

    def test_one_disputed_paper_at_most_and_only_an_interesting_one(self):
        self.a_list()
        self.older(101, DISPUTED)
        self.older(102, DISPUTED, relevance=98)
        self.older(103, relevance=90)
        self.assertEqual(self.add()["disputed"], 1)
        self.assertEqual(self.numbers(), [101, 103])
        dull = dict(novelty=60, transfer=60, connection=60, opportunity=60)
        ranks = {k: interest.standing(FLAT[k], v) for k, v in interest.scales(dict(topic="Agentic memory", relevance=99, credibility=99, impact=9, idea="a b c d") | dull).items()}
        self.assertLess(max(ranks["novelty"], ranks["inspiration"]), reviewed.INTEREST)
        with patch.object(reviewed, "FLOOR", 0):
            self.tomorrow()
            for n, state in ((104, DISPUTED), (105, PASSED)):
                self.older(n, state, **dull)
            self.add()
        self.assertNotIn(104, self.numbers())
        self.assertIn(105, self.numbers())

    def test_a_disputed_paper_takes_the_last_place_only_when_it_fits_almost_as_well(self):
        def candidate(n, score, state="passed"):
            return dict(paper=f"arxiv:{n}", score=score, state=state, returned=None, item=dict(topic=str(n)))
        better = [candidate(1, 97), candidate(2, 96), candidate(3, 94), candidate(4, 93.5)]
        for score, chosen in ((94 - reviewed.CLOSE, 5), (94 - reviewed.CLOSE - .1, 3)):
            found = reviewed.choose([*better, candidate(5, score, "disputed")])
            self.assertEqual([p["paper"] for p in found], ["arxiv:1", "arxiv:2", f"arxiv:{chosen}"])
        found = reviewed.choose([candidate(1, 97, "disputed"), *better[1:], candidate(6, 93.9, "disputed")])
        self.assertEqual([p["state"] for p in found], ["disputed", "passed", "passed"])

    def test_each_paper_has_its_own_topic(self):
        self.a_list()
        for n in (101, 102, 103):
            self.older(n, topic="Agentic memory", relevance=99 - n % 100)
        self.older(104, topic="World models", relevance=85)
        self.add()
        self.assertEqual(self.numbers(), [101, 104])

    def test_a_paper_does_not_come_back_the_next_days(self):
        self.a_list()
        for n in range(101, 108):
            self.older(n, relevance=99 - n % 100)
        self.add()
        first = self.numbers()
        self.tomorrow()
        self.add()
        second = self.numbers()
        self.assertEqual((first, second), ([101, 102, 103], [104, 105, 106]))
        self.tomorrow()
        self.add()
        self.assertEqual(self.numbers(), [107])

    def test_it_returns_once_when_its_assessment_has_changed(self):
        self.a_list()
        self.older(101)
        self.add()
        self.radar(101, DISPUTED)
        self.tomorrow()
        self.add()
        row, = self.section()
        self.assertEqual((row["assessment"], row["returned"]), ("disputed", dict(day=str(TODAY), state="passed")))
        self.tomorrow()
        self.add()
        self.assertEqual(self.section(), [])

    def test_a_new_paper_returns_when_it_has_been_reviewed_since_with_the_numbers_it_had(self):
        self.a_list()
        self.add()
        with closing(sqlite3.connect(self.path)) as db, db:
            feed = json.loads(db.execute("SELECT feed FROM interest_feeds_v1").fetchone()[0])
            self.assertEqual(feed["papers"][0]["assessment"], "awaiting")
            feed["papers"][0].update(score=91.5, ranks=dict.fromkeys(interest.SCALES, 90))
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(feed),))
        self.radar(924, PASSED, title=feed["papers"][0]["title"])
        self.tomorrow()
        self.add()
        row, = self.section()
        self.assertEqual((row["score"], row["returned"]["state"]), (91.5, "awaiting"))

    def test_lists_from_before_the_change_are_dated_by_the_review(self):
        for reviewed_at, returns in (("2026-12-24T09:00:00+00:00", True), ("2026-12-24T01:00:00+00:00", False)):
            row = PASSED | dict(review=PASSED["review"] | dict(reviewed_at=reviewed_at))
            self.assertEqual(reviewed.then(dict(), row, "2026-12-24T05:50:00+00:00") == "awaiting", returns)

    def test_at_most_one_paper_returns_a_day(self):
        self.a_list()
        for n in (101, 102, 103):
            self.older(n, FAILED)
        with closing(sqlite3.connect(self.path)) as db, db:
            feed = json.loads(db.execute("SELECT feed FROM interest_feeds_v1").fetchone()[0])
            feed["reviewed"] = [feed["papers"][0] | dict(paper=f"arxiv:2612.{n:05d}", title=f"Older study {n}", score=95.0, assessment="failed")
                                for n in (101, 102, 103)]
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(feed),))
        for n in (101, 102, 103):
            self.radar(n, PASSED)
        self.older(104, relevance=85)
        self.tomorrow()
        self.assertEqual((self.add()["returned"], self.numbers()), (1, [101, 104]))

    def test_a_reviewed_paper_is_not_offered_as_a_new_one_later(self):
        self.intake(paper(44), paper(45))
        self.score()
        with closing(sqlite3.connect(self.path)) as db, db:
            feed = json.loads(db.execute("SELECT feed FROM interest_feeds_v1").fetchone()[0])
            feed["papers"], feed["reviewed"] = feed["papers"][:1], feed["papers"][1:]
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(feed),))
        self.moment += timedelta(days=1)
        with run.connect(self.path) as db:
            self.assertEqual(run.candidates(db, self.moment.date(), FLAT), {})

    def test_todays_new_papers_and_the_same_story_are_left_out(self):
        self.a_list()
        self.older(101)
        self.older(102, relevance=98)
        self.radar(924, PASSED, title=self.feed()[0]["title"])
        def encode(texts):   # 101 tells the story of today's new paper
            return np.array([[1.0, 0, 0] if "New" in t or "101" in t else [0, 1.0, 0] for t in texts])
        self.add(encode=encode)
        self.assertEqual(self.numbers(), [102])

    def test_one_paper_with_two_records_counts_once(self):
        self.a_list()
        self.older(101, topic="Agentic memory")
        self.older(102, FAILED)
        with closing(sqlite3.connect(self.path)) as db, db:   # the same page of the site, under a key without an arXiv number
            for n, topic in ((101, "World models"), (102, "JEPA")):
                db.execute("INSERT INTO papers SELECT 'other-'||canonical_key,title,abstract,source,source_id,NULL,doi,url,published_date,"
                           "relevance_decision,first_seen_at FROM papers WHERE canonical_key=?", (f"key-2612.{n:05d}",))
                db.execute("INSERT INTO interest_scores_v1 SELECT ?,version,step,day,reference,json_set(result,'$.topic',?) FROM interest_scores_v1 "
                           "WHERE paper=?", (f"other-key-2612.{n:05d}", topic, f"arxiv:2612.{n:05d}"))
        result = self.add(encode=lambda texts: np.array([[1.0, 0] if "101" in t else [.7, .714] if "102" in t else [0, 0] for t in texts]))
        self.assertEqual((result["eligible"], [p["paper"] for p in self.section()]), (1, ["arxiv:2612.00101"]))
        self.assertEqual([p["title"] for p in self.section()[0]["related"]], ["Older study 102"])

    def test_a_paper_of_todays_list_is_not_repeated_below_it(self):
        self.a_list()
        with closing(sqlite3.connect(self.path)) as db, db:
            item = json.loads(db.execute("SELECT result FROM interest_scores_v1 WHERE step='score'").fetchone()[0])
            item.update(topic="Agentic memory", **dict.fromkeys(("relevance", "novelty", "transfer", "connection", "opportunity", "credibility"), 99))
            db.execute("UPDATE interest_scores_v1 SET result=? WHERE step='score'", (json.dumps(item),))
        self.radar(924, PASSED, title=self.feed()[0]["title"])
        self.assertEqual((self.add()["eligible"], self.section()), (0, []))

    def test_a_second_run_of_the_day_keeps_the_section(self):
        self.a_list()
        for n in range(101, 104):
            self.older(n)
        self.add()
        first = self.section()
        self.older(100)   # It would now come first.
        self.score()
        self.assertEqual(self.section(), first)   # The new list alone does not remove it.
        self.assertEqual((self.add()["chosen"], self.section(), self.section_model.sent), (3, first, []))
        self.tomorrow()
        self.add()
        self.assertEqual(self.numbers(), [100])

    def test_a_second_run_drops_a_paper_that_was_reserved_since(self):
        self.a_list()
        self.older(101)
        self.older(102)
        self.add()
        self.hidden = {"arxiv:2612.00101"}
        self.add()
        self.assertEqual(self.numbers(), [102])

    def test_a_second_list_of_the_day_does_not_offer_a_reviewed_paper_as_new(self):
        self.a_list()
        feed = self.feed()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.row_factory = sqlite3.Row
            self.assertIn(feed[0]["paper"], run.candidates(db, TODAY, FLAT))
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(dict(papers=[], reviewed=feed)),))
            self.assertNotIn(feed[0]["paper"], run.candidates(db, TODAY, FLAT))

    def test_the_choice_is_kept_when_the_run_ends_while_a_text_is_written(self):
        self.a_list()
        self.older(101)
        class Killed(BaseException):
            pass
        with patch.object(reviewed, "explain", side_effect=Killed), self.assertRaises(Killed):
            self.add()
        self.assertEqual((self.numbers(), self.section()[0]["text"]), ([101], None))
        self.assertIsNotNone(self.section()[0]["abstract"])

    def test_a_finished_text_is_kept_when_the_run_ends_during_the_next_one(self):
        self.a_list()
        self.older(101)
        self.older(102)
        original, done = run.explain, []
        class Killed(BaseException):
            pass
        def explain(client, paper, today, *, keep):
            if done:
                raise Killed
            done.append(paper["paper"])
            return original(client, paper, today, keep=keep)
        with patch.object(reviewed, "explain", explain), patch.object(reviewed, "WORKERS", 1), self.assertRaises(Killed):
            self.add()
        self.assertEqual([(p["paper"], bool(p["text"])) for p in self.section()], [(p["paper"], p["paper"] in done) for p in self.section()])
        self.assertEqual(len(done), 1)

    def by_title(self, n, title, only=True):
        """Give a paper a record without an arXiv number. Its Radar row is found by the title."""
        self.radar(n, PASSED | dict(manuscript="https://openreview.net/forum?id=1"), title)
        old, new = f"2612.{n:05d}", "doi:10.1/x"
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT OR REPLACE INTO papers SELECT ?,?,abstract,source,source_id,NULL,?,url,published_date,relevance_decision,"
                       "first_seen_at FROM papers LIMIT 1", (new, title, new))
            db.execute("INSERT OR REPLACE INTO interest_scores_v1 SELECT ?,version,step,day,reference,result FROM interest_scores_v1 "
                       "WHERE paper=?", (new, "arxiv:" + old))
            if only:
                db.execute("DELETE FROM papers WHERE canonical_key=?", ("key-" + old,))

    def test_a_new_title_does_not_bring_a_paper_back(self):
        self.a_list()
        self.older(101)
        self.by_title(101, "A long title that names one study only")
        self.radar(101, PASSED | dict(manuscript="https://doi.org/10.1/x"))
        self.add()
        self.assertEqual([p["paper"] for p in self.section()], ["doi:10.1/x"])
        self.by_title(101, "Another long title that names the same study")
        self.radar(101, PASSED | dict(manuscript="https://doi.org/10.1/x"), "Another long title that names the same study")
        self.tomorrow()
        self.assertEqual((self.add()["eligible"], self.section()), (0, []))

    def test_a_title_that_two_papers_share_or_a_short_one_gives_no_result(self):
        self.a_list()
        self.older(101)
        self.by_title(101, "Agents")
        self.assertEqual(self.add()["eligible"], 0)
        self.by_title(101, "A long title that names two studies")
        self.radar(102, PASSED | dict(manuscript="https://openreview.net/forum?id=2"), "A long title that names two studies")
        self.assertEqual(self.add()["eligible"], 0)

    def test_a_blocked_paper_is_blocked_under_every_record(self):
        self.a_list()
        self.older(101, title="A long title that names one study only")
        self.older(102, title="A second title that names another study")
        near = lambda texts: np.array([[1.0, 0] if "second" in t else [.7, .714] if "one study" in t else [0, 0] for t in texts])
        self.by_title(101, "A long title that names one study only", only=False)
        self.radar(101, PASSED | dict(manuscript="https://doi.org/10.1/x"), "A long title that names one study only")
        # One page of the site for both records.
        self.rows_of_radar[901] = self.rows_of_radar[101] | dict(manuscript="https://arxiv.org/abs/2612.00101", title="Its arXiv title")
        self.radar(102, PASSED, "A second title that names another study")
        with patch.object(reviewed, "COUNT", 9):
            self.add(encode=near)
            self.assertEqual({p["paper"] for p in self.section()} & {"arxiv:2612.00101", "doi:10.1/x"}, {"arxiv:2612.00101"})
            with closing(sqlite3.connect(self.path)) as db, db:
                db.execute("UPDATE interest_feeds_v1 SET feed=json_remove(feed,'$.reviewed')")
            # The hold knows one key only.
            reviewed.HELD.write_text(json.dumps(dict(prefixes=[sha256(b"arxiv:2612.00101").hexdigest()[:3]])))
            self.add(encode=near)
            self.assertEqual([p["paper"] for p in self.section()], ["arxiv:2612.00102"])
            self.hidden = {"arxiv:2612.00101"}
            self.add(encode=near)
        self.assertEqual([p["paper"] for p in self.section()], ["arxiv:2612.00102"])
        self.assertEqual(self.section()[0]["related"], [])

    def test_reserved_and_held_papers_never_appear_and_the_file_names_nobody(self):
        self.a_list()
        self.older(101)
        self.older(102, relevance=98)
        self.older(103, relevance=97)
        self.hidden = {"arxiv:2612.00101"}
        reviewed.HELD.write_text(json.dumps(dict(prefixes=[sha256(b"arxiv:2612.00102").hexdigest()[:3]])))
        near = lambda texts: np.array([[1.0, 0], [.7, .7], [.7, .7], [.7, .7]])[:len(texts)]
        self.add(encode=near)
        self.assertEqual(self.numbers(), [103])
        self.assertNotIn("2612.00101", json.dumps(self.section()))
        data = json.loads((page.Path(page.__file__).parents[1] / "config/interest_held.json").read_text())
        self.assertTrue(all(len(p) == 3 for p in data["prefixes"]))
        self.assertNotRegex(json.dumps(data), r"\d{4}\.\d{4,5}")

    def test_related_papers_are_near_but_not_the_same_story(self):
        self.a_list()
        for n in range(101, 107):
            self.older(n, FAILED if n > 101 else PASSED)
        angle = {101: 1, 102: .99, 103: .7, 104: .75, 105: .65, 106: .3}
        def encode(texts):
            values = [next((v for n, v in angle.items() if str(n) in t), 0) for t in texts]
            return np.array([[v, (1 - v * v) ** .5] for v in values])
        self.add(encode=encode)
        row, = self.section()
        self.assertEqual([p["paper"][-3:] for p in row["related"]], ["104", "103", "105"])

    def test_without_the_encoder_the_section_still_appears(self):
        self.a_list()
        self.older(101)
        self.older(102, title="Older study 101", relevance=98)
        def broken(texts):
            raise OSError("no download")
        self.add(encode=broken)
        self.assertEqual((self.numbers(), self.section()[0]["related"]), ([101], []))


class CostTests(SectionCase):
    def test_choosing_sends_nothing_and_a_stored_explanation_is_not_bought_again(self):
        self.a_list()
        self.older(101)
        self.assertEqual(self.add()["explained"], 1)
        self.assertEqual([s for s, _ in self.section_model.sent], ["write", "check"])
        self.add()
        self.assertEqual((self.section_model.sent, self.section()[0]["text"]["about"]), ([], GOOD["about"]))

    def test_it_never_spends_more_than_its_share(self):
        self.a_list()
        for n in range(101, 104):
            self.older(n)
        spent = lambda: self.rows("SELECT COALESCE(SUM(debit),0) FROM operational_provider_calls WHERE owner=? AND reference LIKE 'interest-v1%'", self.owner)[0][0]
        with patch.object(reviewed, "SHARE", USD // 100):   # less than one check may cost
            result = self.add()
        self.assertLessEqual(spent(), USD // 100)
        self.assertEqual((result["chosen"], result["explained"], result["stopped"]), (3, 0, None))
        self.assertTrue(all(p["abstract"].startswith("We study one thing") for p in self.section()))
        self.assertLessEqual(reviewed.SHARE, interest_budget.MINIMUM)

    def test_the_check_keeps_to_the_share_as_well(self):
        self.a_list()
        self.older(101)
        with patch.object(reviewed, "SHARE", USD * 12 // 1000):   # enough to write a text and too little to check it
            result = self.add()
        self.assertEqual(([s for s, _ in self.section_model.sent], result["explained"], result["stopped"]), (["write"], 0, None))

    def test_a_list_that_needs_a_second_run_comes_first(self):
        self.a_list()
        self.older(101)
        with closing(sqlite3.connect(self.path)) as db, db:   # what a complete day reports
            db.execute("INSERT INTO interest_reports_v1 VALUES('x',?,?)",
                       (str(TODAY), json.dumps(dict(listed=1, stopped=None, unscored=0, listings=dict(complete=True)))))
        left = interest_history.SECOND_LIST + USD // 1000   # less than a request can cost, beyond what a second run needs
        with patch.object(interest_budget.InterestLedger, "remaining", lambda self: left), \
                patch.object(interest_budget.InterestLedger, "_left", lambda self, db: left):
            with patch.object(reviewed, "finished", return_value=False):
                self.assertEqual((self.add()["explained"], self.section_model.sent), (0, []))
            with patch.object(interest_history, "left_by_the_list", return_value=None):
                self.assertEqual((self.add()["explained"], self.section_model.sent), (0, []))
            self.assertEqual(self.add()["explained"], 1)

    def test_a_nearly_empty_share_is_no_provider_failure(self):
        self.a_list()
        self.older(101)
        with patch.object(interest_budget.InterestLedger, "remaining", lambda self: 0), \
                patch.object(interest_budget.InterestLedger, "_left", lambda self, db: 1):
            result = self.add()
        self.assertEqual((result["chosen"], result["explained"], result["stopped"]), (1, 0, None))

    def test_three_explanations_fit_into_the_share_after_googles_price_doubles(self):
        self.moment = self.moment.replace(year=2027, month=1, day=5)
        self.assertEqual(interest_budget.provider_budget.prices("google", interest_budget.MODEL, self.moment.date())[1], 7500)
        self.a_list()
        for n in range(101, 104):
            self.older(n)
        # As long as real answers are: the write step took about 60 tokens of thought and the check about 2,000.
        self.assertEqual(self.add()["explained"], 3)

    def test_a_refused_provider_costs_only_the_explanations(self):
        self.a_list()
        self.older(101)
        refuse = lambda c: HTTPError("u", 403, "no", {}, None)
        result = self.add(FakeGemini(write=refuse))
        self.assertEqual((result["chosen"], result["explained"], result["stopped"]), (1, 0, "provider_unavailable"))

    def command(self, **patches):
        """The two steps of the workflow, one after the other."""
        self.intake(paper(44))
        self.owner = interest_budget.open_run(self.path)
        model, original = FakeGemini(), run.score
        err = io.StringIO()
        report = lambda: json.loads(self.rows("SELECT report FROM interest_reports_v1 WHERE owner=?", self.owner)[0][0])
        with patch.dict(os.environ, PAPER_SCOUT_INTEREST_RUN=self.owner), redirect_stdout(io.StringIO()), redirect_stderr(err), \
                patch.object(run, "score", lambda root, owner, today: original(
                    root, owner, transport=model, today=today, similar=lambda papers: lambda a, b: 0.0, reference=FLAT, pause=0)), \
                patch.object(reviewed, "add", **patches) as add:
            run.main(["score", "--root", str(self.root)])
            before = report()
            run.main(["reviewed", "--root", str(self.root)])
        return before, report(), err.getvalue(), add

    def test_a_failure_here_leaves_the_list_and_the_report_of_the_day(self):
        before, report, warned, _ = self.command(side_effect=RuntimeError("private words"))
        self.assertEqual((report["listed"], report["stopped"], len(self.feed())), (1, None, 1))
        self.assertEqual(report, before)
        self.assertIn("no new reviewed papers today (RuntimeError)", warned)
        self.assertNotIn("private words", warned)

    def test_the_report_says_what_the_section_added(self):
        before, report, _, add = self.command(return_value=dict(chosen=2, explained=1, stopped="provider_unavailable"))
        self.assertEqual(report["reviewed"], dict(chosen=2, explained=1, stopped="provider_unavailable", usd=0))
        # The library's scoring reads the other fields. Only the list of new papers may set them.
        self.assertEqual({k: v for k, v in report.items() if k != "reviewed"}, before)
        self.assertIsNone(add.call_args.kwargs["stopped"])

    def test_nothing_is_asked_after_a_list_that_was_cut_short_or_took_long(self):
        self.a_list()
        self.older(101)
        for facts, reason in ((dict(stopped="provider_unavailable", seconds=9), "provider_unavailable"),
                              (dict(stopped=None, seconds=reviewed.LATE + 1), "time_is_up")):
            with closing(sqlite3.connect(self.path)) as db, db:
                db.execute("INSERT OR REPLACE INTO interest_reports_v1 VALUES('x',?,?)", (str(TODAY), json.dumps(facts)))
            with patch.object(reviewed, "add", return_value={}) as add:
                reviewed.run(self.root, "x", TODAY)
            self.assertEqual(add.call_args.kwargs["stopped"], reason)
            result = self.add(stopped=reason)
            self.assertEqual((result["chosen"], result["explained"], self.section_model.sent), (1, 0, []))

    def test_january_reviewed_section_keeps_abstracts_when_new_work_remains(self):
        self.a_list()
        self.older(101)
        with patch.object(reviewed, "RAISED_DAYS", (TODAY, TODAY - timedelta(days=1))), \
                patch.object(reviewed, "finished", return_value=False):
            _, _, _, add = self.command(return_value={})
        self.assertEqual(add.call_args.kwargs["stopped"], "todays_list_comes_first")
        interest_budget.InterestLedger(self.path, self.owner).close()
        result = self.add(stopped=add.call_args.kwargs["stopped"])
        self.assertEqual((result["chosen"], result["explained"], self.section_model.sent), (1, 0, []))

    def test_no_request_starts_after_its_time(self):
        self.a_list()
        self.older(101)
        with patch.object(reviewed, "TIME", -1):
            self.assertEqual((self.add()["stopped"], self.section_model.sent), ("time_is_up", []))

    def test_a_repeated_request_has_the_same_name(self):
        self.a_list()
        self.older(101)
        busy = iter([HTTPError("u", 503, "busy", {}, None)])
        good = FakeGemini(write=lambda c: next(busy, None) or GOOD | dict(
            first=1, last=2, limit=3, idea_quote="We study one thing", concern="It used one seed.", concern_quote="We used one seed"))
        self.assertEqual(self.add(good)["explained"], 1)
        self.assertEqual(self.rows("SELECT step,COUNT(*) FROM interest_calls_v1 WHERE owner=? GROUP BY 1 ORDER BY 1", self.owner),
                         [("reviewed_check", 1), ("reviewed_write", 2)])

    def test_every_run_of_a_day_counts_against_the_same_share(self):
        self.a_list()
        for n in range(101, 104):
            self.older(n)
        costs = lambda: self.rows("""SELECT SUM(c.debit) FROM interest_calls_v1 i JOIN operational_provider_calls c USING(reference)
                                     WHERE i.step LIKE 'reviewed%'""")[0][0]
        share, spent = USD // 20, []
        with patch.object(reviewed, "SHARE", share), patch.object(run, "_checked", return_value=None):
            while not spent or self.section_model.sent and len(spent) < 60:   # Without a verdict nothing is stored, so each run asks again.
                self.add()
                spent.append(costs())
        self.assertGreater(len(spent), 2)
        self.assertLess(len(spent), 60)
        self.assertLessEqual(max(spent), share)


class StateTests(unittest.TestCase):
    def test_missing_evidence_is_never_described_as_a_finding(self):
        nothing = dict(review=None)
        cases = [(PASSED, "passed", "both AI readers agreed", ["yes", "yes"]), (DISPUTED, "disputed", "disagreed", ["yes", "no"]),
                 (FAILED, "failed", "neither AI reader was convinced", ["no", "no"]),
                 (dict(status="inconclusive", review=dict(origin="production")), "failed", "first AI reader was not convinced", ["no", "none"]),
                 (dict(status="insufficient") | nothing, "failed", "insufficient", ["no"]),
                 (dict(status="inconclusive") | nothing, "unclear", "reasons are not public", ["open"]),
                 (dict(status="screened") | nothing, "passed", "older review", ["yes"]),
                 (dict(status="queued", review=dict(origin="production")), "awaiting", "the second has not", ["open", "none"]),
                 (dict(status="queued", review=dict(origin="pilot")), "awaiting", "preliminary note", ["none", "none"]),
                 (dict(status="screened", review=dict(origin="preliminary")), "awaiting", "preliminary note", ["none", "none"]),
                 (dict(status="revised") | nothing, "awaiting", "earlier version", ["none", "none"]),
                 (dict(status="unavailable") | nothing, "awaiting", "could not be completed", ["none", "none"]),
                 (dict(status="held") | nothing, "awaiting", "technical reason", ["none", "none"]),
                 (dict(status="historical") | nothing, "awaiting", "no longer used", ["none", "none"]),
                 (dict(status="something new") | nothing, "awaiting", "not read in full yet", ["none", "none"]),
                 ({}, "awaiting", "not read in full yet", ["none", "none"])]
        for row, state, words, readers in cases:
            found = reviewed.assessment(row)
            with self.subTest(row=row.get("status"), state=state):
                self.assertEqual((found["state"], found["name"], found["readers"]), (state, reviewed.NAMES[state], readers))
                self.assertIn(words, found["note"])
                if state in ("awaiting", "unclear"):
                    self.assertNotRegex(found["name"] + found["note"], r"(?i)did not pass|not convinced|insufficient|disputed|fail")


class ShownTests(SectionCase):
    def html(self):
        page.publish(self.root)
        return (self.root / "docs" / page.PAGE).read_text()

    def data(self):
        page.publish(self.root)
        return json.loads((self.root / "docs" / page.DATA).read_text())

    def test_floating_pdf_tracks_the_listed_revision_only_for_the_same_paper(self):
        url = "https://arxiv.org/abs/2612.11111v12"
        pdf = "https://arxiv.org/pdf/2612.11111"
        self.assertEqual(page._manuscript(url, pdf), pdf + "v12")
        for unchanged in (pdf + "v1", pdf + "0", "https://arxiv.org/pdf/2612.11112", None):
            self.assertEqual(page._manuscript(url, unchanged), unchanged)
        self.assertEqual(page._manuscript(url.split("v12")[0], pdf), pdf)
        self.assertIsNone(page._manuscript(url, "javascript:alert(1)"))

    def test_reviewed_section_does_not_claim_a_new_revision_was_read(self):
        self.a_list()
        self.older(101, DISPUTED)
        self.add()
        data = self.data()
        row, = data["lists"][0]["reviewed"]
        row["assessment"].update(reviewed.assessment({"status": "revised"}), voices=[], day=None)
        html = page.render(data, "")
        self.assertIn("A new revision may still await review", html)
        self.assertNotIn("Two AI readers have read each of these in full", html)
        self.assertIn("earlier version", html)

    def test_a_card_keeps_the_six_things_apart(self):
        self.a_list()
        self.older(101, DISPUTED)
        self.add()
        html = self.html()
        self.assertIn('<a href="#reviewed">Go to the one reviewed paper</a>', html)
        part = html[html.index('<section id="reviewed">'):html.index("All reviewed papers in the Research Radar")]
        for words in (f"Relevance to you</dt><dd><b>{round(self.section()[0]['score'])}</b> of 100", "What the authors report <span>quoted from the abstract", "<b>Disputed</b>",
                      "the two AI readers disagreed", "Why the two AI readers disagreed", "<b>First AI reader passed it.</b> The evidence supports",
                      "<b>Second AI reader was not convinced.</b> The baseline is much weaker than stated.", "Methodological limitations",
                      "<b>First AI reader of the full text:</b> Only one seed was used. A second", "Research idea to try <span>AI suggestion",
                      "<b>Second AI reader, who was not convinced:</b> The baseline",
                      'href="https://arxiv.org/pdf/2612.00101v1" aria-label="Manuscript: Older study 101">Manuscript',
                      'href="papers/older-101.html" aria-label="Full scientific assessment: Older study 101">Full scientific assessment', "read in full 20 December<"):
            self.assertIn(words, part)
        self.assertNotIn("-B0002", html)
        self.assertNotIn("Everything is better", html)   # a reader's own summary of the results is not shown
        self.assertIn('<details class="inner evidence"><summary>Author quotes, reviews and research ideas', part)
        self.assertNotIn("<details open", html)          # an assessment opens only when asked

    def test_a_reader_is_quoted_in_full_and_without_its_references(self):
        code = "E60c9ea251086c5ac-B0067"
        long = f"The first concern ({code}). " + "One more sentence follows here. " * 40 + f"The last concern [{code}, {code}] by {code}; {code}."
        self.a_list()
        self.older(101, dict(status="inconclusive", review=DISPUTED["review"] | dict(concerns=long)))
        self.add()
        row, = self.data()["lists"][0]["reviewed"]
        self.assertTrue(row["assessment"]["voices"][1]["text"].endswith("The last concern by."))
        self.assertLess(len(row["limitations"][-1]["text"]), 340)
        self.assertNotIn("-B0067", self.html())

    def test_one_reader_is_not_called_two(self):
        found = dict(state="failed", day=None, voices=[dict(who="First AI reader", verdict="was not convinced", text="Too few seeds.")])
        html = page._readers(dict(assessment=found))
        self.assertIn("Why the first AI reader was not convinced", html)
        self.assertNotRegex(html, "(?i)both|two")

    def test_the_headings_form_an_outline(self):
        self.a_list()
        self.older(101)
        self.add()
        self.tomorrow()
        self.add()
        levels = [int(x) for x in re.findall(r"<h(\d)", self.html())]
        self.assertEqual((levels[0], levels.count(1)), (1, 1))
        self.assertTrue(all(b <= a + 1 for a, b in zip(levels, levels[1:])), levels)

    def test_without_reviewed_papers_there_is_no_shortcut_and_no_section(self):
        self.a_list()
        for _ in range(2):   # a list from before the change, and one for which nothing was found
            html = self.html()
            self.assertNotIn('href="#reviewed"', html)
            self.assertNotIn('id="reviewed"', html)
            self.assertNotIn("reviewed papers worth your time", html)
            self.add()
        self.older(101)
        self.add()
        self.assertIn("newly scored ones, and reviewed papers worth your time.", self.html())

    def test_a_withdrawal_reaches_the_section_and_its_older_papers(self):
        self.a_list()
        self.older(101)
        self.add()
        self.assertIn(GOOD["about"], self.html())
        path = self.root / "withdrawn.json"
        path.write_text(json.dumps([dict(paper="x", title="x", withdrawn=str(TODAY), reason="It was wrong.",
                                         statements=[interest.fingerprint(GOOD["why"])])]))
        with patch.object(interest, "WITHDRAWN", path):
            row, = self.data()["lists"][0]["reviewed"]
            html = self.html()
            self.assertEqual((row["reported"], row["about"], row["relevance"]["idea"]), ([], None, None))
            self.assertIn("We study one thing.", row["abstract"])
            for key in interest.STATEMENTS:
                self.assertNotIn(GOOD[key], html)
            self.assertIn("withdrawn on 24 December 2026: It was wrong.", html)
            self.assertNotIn('class="inner evidence"', page._card(row, compact=True))
            with patch.object(page, "_current", lambda db, p: p), self.assertRaisesRegex(ValueError, "withdrawn"):
                page.publish(self.root)
            self.add()   # a later run does not bring it back either
            self.assertIsNone(self.section()[0]["text"])
            self.assertEqual(self.section_model.sent, [])

    def test_a_withdrawal_reaches_a_library_card_that_shows_only_other_words(self):
        self.a_list()
        self.older(101)
        self.add()
        with closing(sqlite3.connect(self.path)) as db, db:
            feed = json.loads(db.execute("SELECT feed FROM interest_feeds_v1").fetchone()[0])
            del feed["reviewed"][0]["text"]["idea"]
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(feed),))
        path = self.root / "withdrawn.json"
        path.write_text(json.dumps([dict(paper="x", title="x", withdrawn=str(TODAY), reason="It was wrong.",
                                         statements=[interest.fingerprint(GOOD["idea"])])]))
        with patch.object(interest, "WITHDRAWN", path):
            self.assertIsNone(self.data()["lists"][0]["reviewed"][0]["about"])

    def test_a_text_withdrawn_before_the_paper_was_chosen_is_named_as_withdrawn(self):
        self.a_list()
        self.older(101)
        self.add()
        with closing(sqlite3.connect(self.path)) as db, db:
            feed = json.loads(db.execute("SELECT feed FROM interest_feeds_v1").fetchone()[0])
            feed["reviewed"][0]["text"] = None
            db.execute("UPDATE interest_feeds_v1 SET feed=?", (json.dumps(feed),))
        path = self.root / "withdrawn.json"
        path.write_text(json.dumps([dict(paper="x", title="x", withdrawn=str(TODAY), reason="It was wrong.",
                                         statements=[interest.fingerprint(GOOD["idea"])])]))
        with patch.object(interest, "WITHDRAWN", path):
            self.assertEqual(self.data()["lists"][0]["reviewed"][0]["withdrawn"], dict(day=str(TODAY), reason="It was wrong."))
            self.assertNotIn(GOOD["idea"], self.html())

    def test_words_from_outside_are_never_markup(self):
        bad = "<img src=x onerror=alert(1)>"
        known = dict(state="disputed", name="Disputed", note=bad, readers=["yes", "no"], then=None, day=None, impression="top 1%", detail='p"><i>',
                     voices=[dict(who="First AI reader", verdict="passed it", text=bad), dict(who="Second AI reader", verdict="was not convinced", text=bad)])
        card = dict(paper="x", title=bad, url='https://x.org/"><i>', manuscript=None, published=bad, place="reviewed", topic=bad, second=bad, about=bad,
                    reported=[bad], abstract=None, withdrawn=None, earlier=False, field=bad, returned=None, assessment=known,
                    relevance=dict(score=1, fit="x", novelty="x", ideas="x", why=bad, idea=bad, terms_only=False),
                    limitations=[dict(source=page.ABSTRACT_NOTE, text=bad), dict(source="First AI reader of the full text", text=bad)],
                    related=[dict(title=bad, detail='q"><i>', state="Passed")])
        plain = card | dict(reported=[], abstract=bad, withdrawn=dict(day="2026-12-28", reason=bad))
        for one in (card, card | dict(place="pick"), card | dict(place="wildcard"), plain):
            html = page._card(one)
            self.assertNotIn("<img", html)
            self.assertNotIn("<i>", html)
            self.assertGreater(html.count("&lt;img"), 8)
        script = (page.Path(page.__file__).parent / "templates/today.html").read_text()
        self.assertNotRegex(script, "innerHTML|insertAdjacentHTML|document.write")

    def test_related_papers_are_linked_with_their_assessment_and_only_safe_addresses_are(self):
        self.a_list()
        self.older(101)
        self.older(102, FAILED)
        self.radar(101, PASSED | dict(manuscript="javascript:alert(1)//arxiv.org/pdf/2612.00101"))
        self.assertEqual(reviewed.radar(self.root)({"paper":"arxiv:2612.00101"}),{})
        self.radar(101,PASSED)
        self.add(encode=lambda texts: np.array([[1.0, 0] if "101" in t else [.7, .714] if "102" in t else [0, 0] for t in texts]))
        html = self.html()
        self.assertIn('Related papers (1)', html)
        self.assertIn('<a href="papers/older-102.html">Older study 102</a> <span class="note">Did not pass</span>', html)
        self.assertNotIn("javascript:", html)

    def test_a_section_counts_in_words(self):
        def cards(*states):
            return [dict(assessment=dict(state=s)) for s in states]
        for states, words in ((("passed",), "One has passed the full-text review."), (("passed",) * 3, "All three have passed the full-text review."),
                              (("passed", "awaiting", "passed", "disputed"), "Two have passed the full-text review, one is disputed and one awaits assessment.")):
            self.assertEqual(page._summary(cards(*states)), words)

    def test_earlier_lists_say_what_was_assessed_since(self):
        self.a_list()
        self.add()
        title = self.feed()[0]["title"]
        self.tomorrow()
        self.assertNotIn("assessed since", self.html())
        self.radar(924, dict(status="unavailable", review=None), title=title)
        self.assertNotIn("assessed since", self.html())   # a failed attempt is no assessment
        self.radar(924, DISPUTED, title=title)
        html = self.html()
        self.assertIn('<span class="note">one paper assessed since</span>', html)
        self.assertIn("New since this list", html)
        followed = self.data()["followed"]
        self.assertEqual(followed["arxiv:2612.00924"], dict(state="disputed", title=title, note="the two AI readers disagreed", detail="papers/older-924.html"))
        self.assertEqual(followed["arxiv:2612.00925"], dict(state="awaiting"))

    def test_a_returning_paper_says_so(self):
        self.a_list()
        self.older(101)
        self.add()
        self.radar(101, DISPUTED)
        self.tomorrow()
        self.add()
        self.assertIn("You saw this paper in the list of 24 December. Its assessment then: passed.", self.html())

    def test_a_title_cannot_end_the_block_that_the_browser_reads(self):
        self.a_list()
        self.older(101, title="Older </script><script>alert(1)</script> study")
        self.add()
        html = self.html()
        self.assertNotIn("<script>alert", html)
        block = html.split('id="followed">')[1].split("</script>")[0]
        self.assertEqual(json.loads(block)["arxiv:2612.00101"]["title"], "Older </script><script>alert(1)</script> study")

    def test_the_page_has_a_dark_form_and_every_colour_is_a_token(self):
        style = self.html_style()
        self.assertIn("color-scheme:light dark", style)
        light, dark = (style.split(":root{")[i].split("}")[0] for i in (1, 2))
        names = lambda block: {x.split(":")[0] for x in block.split(";") if x.startswith("--")}
        self.assertEqual(names(light), names(dark))
        self.assertNotRegex(style.split("}}", 1)[1], r"#[0-9a-f]{3,6}\b|:white\b|:black\b")

    def html_style(self):
        return (page.Path(page.__file__).parent / "templates/today.html").read_text().split("<style>")[1].split("</style>")[0]

    def test_the_two_schemes_are_readable(self):
        def light(colour):
            colour = colour if len(colour) == 7 else "#" + "".join(2 * c for c in colour[1:])
            parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            parts = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in parts]
            return .2126 * parts[0] + .7152 * parts[1] + .0722 * parts[2]
        for block in self.html_style().split(":root{")[1:3]:
            t = dict(x.split(":") for x in block.split("}")[0].split(";") if x.startswith("--"))
            pairs = [(a, b) for a in ("--ink", "--soft", "--green", "--amber", "--brick", "--ring") for b in ("--paper", "--card", "--mint")]
            for front, back in pairs + [("--amber", "--sand")]:
                high, low = sorted((light(t[front]), light(t[back])), reverse=True)
                self.assertGreaterEqual((high + .05) / (low + .05), 4.5, (front, back))


if __name__ == "__main__":
    unittest.main()
