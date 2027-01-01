import json
import re
import sqlite3
import tempfile
import unittest
from datetime import UTC, date, datetime
from pathlib import Path
from urllib.parse import parse_qs

from paper_scout.citations import (BROADER, Budget, Exhausted, citation_board, collect_citations, config,
                                   earlier_version, group_versions, original_date, routes)
from paper_scout.citations_site import write_citation_pages
from paper_scout.feed import navigation
from paper_scout.http import HttpRequestError
from paper_scout.models import ClassificationResult
from paper_scout.state import PaperStore


def work(n, title, published, total, *, arxiv=None, doi=None, counts=None, author="Ada Lovelace",
         subfield="Artificial Intelligence", field="17", kind="preprint", abstract="An agent that remembers."):
    return {"id": f"https://openalex.org/W{n}", "title": title, "publication_date": published,
            "publication_year": int(published[:4]), "type": kind, "cited_by_count": total,
            "doi": f"https://doi.org/{doi}" if doi else None,
            "ids": {"openalex": f"https://openalex.org/W{n}", **({"arxiv": f"https://arxiv.org/abs/{arxiv}"} if arxiv else {})},
            "counts_by_year": [{"year": y, "cited_by_count": c} for y, c in (counts or {}).items()],
            "abstract_inverted_index": {w: [i] for i, w in enumerate(abstract.split())} if abstract else None,
            "authorships": [{"author": {"display_name": author}}],
            "primary_topic": {"field": {"id": f"https://openalex.org/fields/{field}"}, "subfield": {"display_name": subfield}}}


class Screen:
    """Deterministic stand-in for the topic classifier: the title names the decision."""

    def classify(self, paper):
        if "vision" in paper.title.lower():
            return ClassificationResult(85, "relevant", "", ["Foundational advances"], classifier="research")
        if "maybe" in paper.title.lower():
            return ClassificationResult(65, "maybe", "", ["LLM training and reasoning"], classifier="research")
        if "unrelated" in paper.title.lower() or "broad" in paper.title.lower():
            return ClassificationResult(10, "irrelevant", "", [], classifier="research")
        return ClassificationResult(95, "relevant", "", ["Agentic memory"], classifier="research")

    def broad_ai(self, paper):
        return "broad" in paper.title.lower()


class Http:
    """Answers OpenAlex list requests from a fixed set of works and records what was asked."""

    def __init__(self, works, cost=0.0001, fail=False):
        self.works, self.cost, self.fail, self.calls = works, cost, fail, []

    def get_text(self, url, params=None, headers=None):
        self.calls.append(dict(params))
        if self.fail:
            raise HttpRequestError("rate_limited", url, "429")
        flt = params["filter"]
        if flt.startswith("openalex:"):
            ids = set(flt.removeprefix("openalex:").split("|"))
            results = [w for w in self.works if w["id"].rsplit("/", 1)[-1] in ids]
        else:
            year = next((p.split(":")[1] for p in flt.split(",") if p.startswith("publication_year:")), None)
            results = [w for w in self.works if year is None or str(w["publication_year"]) == year]
        cost = self.cost * (10 if "search" in flt else 1)
        return json.dumps({"meta": {"cost_usd": cost}, "results": results})


def collect(path, works, when, **kwargs):
    cfg = kwargs.pop("cfg", dict(config(), max_cost_usd=1.0))
    return collect_citations(path, observed=when, screen=Screen(), http=kwargs.pop("http", Http(works)), cfg=cfg, **kwargs)


class CitationIdentityTests(unittest.TestCase):
    def test_arxiv_month_dates_a_later_conference_version(self):
        self.assertEqual(original_date("2026-04-20", "2507.19457"), "2025-07")
        self.assertEqual(original_date("2026-04-26", "2606.19348"), "2026-04-26")
        self.assertEqual(original_date("2026-02-01", None), "2026-02-01")

    def test_earlier_citing_years_reveal_an_earlier_manuscript(self):
        cfg = config()
        self.assertTrue(earlier_version({2025: 175, 2026: 3000}, 2026, 3175, cfg))
        self.assertFalse(earlier_version({2025: 9, 2026: 1971}, 2026, 1980, cfg))

    def test_versions_merge_without_adding_counts(self):
        pool = {}
        for w, total, arxiv, doi in (("W1", 98000, None, "10.18653/v1/n19-1423"), ("W2", 67000, "1810.04805", None)):
            pool[w] = dict(work_id=w, title="BERT: Pre-training of Deep Bidirectional Transformers", first_author="Jacob Devlin",
                           arxiv=arxiv, doi=doi, total=total)
        pool["W3"] = dict(work_id="W3", title="BERT: Pre-training of Deep Bidirectional Transformers", first_author="Someone Else",
                          arxiv=None, doi=None, total=5)
        groups = sorted(group_versions(pool), key=len)
        self.assertEqual([len(g) for g in groups], [1, 2])


class CitationCollectionTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "state.sqlite3"
        self.works = [
            work(1, "Memory agents of 2026", "2026-03-01", 500, arxiv="2603.00001", counts={2026: 498}),
            work(2, "Reflective prompt evolution", "2026-04-20", 900, arxiv="2507.19457", counts={2025: 60, 2026: 840}),
            work(3, "A system card first released earlier", "2026-01-01", 3175, counts={2025: 175, 2026: 3000}),
            work(4, "Long short-term memory classics", "2017-06-12", 130000, arxiv="1706.03762", counts={2025: 20000, 2026: 21000}),
            work(5, "Long short-term memory classics", "2018-01-01", 1000, author="Ada Lovelace", counts={2026: 100}),
            work(6, "Vision transformer backbones", "2020-10-22", 70000, subfield="Computer Vision and Pattern Recognition"),
            work(7, "Unrelated protein folding", "2021-07-15", 50000),
            work(8, "Broad survey of hallucination", "2022-02-01", 12000, counts={2026: 6000}),
            work(9, "Maybe a reasoning paper", "2026-05-01", 40, counts={2026: 40}),
            work(10, "Biology memory agents", "2026-05-01", 400, field="13"),
        ]
        self.monday = datetime(2026, 12, 13, 6, tzinfo=UTC)

    def tearDown(self):
        self.dir.cleanup()

    def board(self, when, entries=()):
        with sqlite3.connect(self.path) as db:
            return citation_board(db, list(entries), when)

    def test_rankings_scope_dates_and_versions(self):
        report = collect(self.path, self.works, self.monday)
        self.assertEqual(report["status"], "ok")
        board = self.board(self.monday)
        current = [p["title"] for p in board["views"]["2026"]["papers"]]
        # Conference versions of earlier preprints and earlier releases do not qualify.
        self.assertEqual(current, ["Memory agents of 2026", "Maybe a reasoning paper"])
        self.assertEqual(board["views"]["2026"]["excluded_earlier_versions"], 1)
        self.assertIn("Reflective prompt evolution", [p["title"] for p in board["views"]["2025"]["papers"]])
        classics = {p["title"]: p for p in board["views"]["classics"]["papers"]}
        self.assertNotIn("Vision transformer backbones", classics)
        self.assertNotIn("Unrelated protein folding", classics)
        lstm = classics["Long short-term memory classics"]
        self.assertEqual(lstm["total"], 130000)
        self.assertEqual(len(lstm["versions"]), 1)
        self.assertEqual(classics["Broad survey of hallucination"]["categories"], [BROADER])
        self.assertEqual(board["views"]["cited-this-year"]["papers"][0]["this_year"], 21000)
        self.assertEqual(board["views"]["2017"]["kind"], "retrospective")
        # No growth is invented from a single reading.
        self.assertTrue(all(p["growth"] is None for v in board["views"].values() for p in v["papers"]))

    def test_conflicting_title_does_not_link_or_reattribute_the_observation(self):
        title = "Socratic guiding questions in synthetic arithmetic data: matched LoRA runs (revision v2)"
        record = work(3210904070, title, "2021-10-27", 13402,
                      doi="10.48550/arXiv.2110.14168", counts={2026: 7801})
        collect(self.path, [record, *self.works], self.monday)
        board = self.board(self.monday, [dict(attention_keys=["arxiv:2110.14168"], status="Queued",
                                            status_key="queued", detail="papers/other.html")])
        with tempfile.TemporaryDirectory() as root:
            write_citation_pages(Path(root), board, navigation(""))
            data = json.loads((Path(root) / "data/citations.json").read_text())
            for key in ("2021", "classics", "cited-this-year"):
                rows = data["views"][key]["papers"]
                row, = [r for r in rows if r["work_id"] == "W3210904070"]
                self.assertEqual((row["total"], row["this_year"]), (13402, 7801))
                self.assertEqual(row["status_key"], "identity_conflict")
                self.assertIsNone(row["manuscript"])
                self.assertIsNone(row["detail"])
                html = (Path(root) / f"most-cited-{key}.html").read_text()
                self.assertNotIn(title, html)
                self.assertNotIn("arxiv.org/abs/2110.14168", html)
                self.assertNotIn("papers/other.html", html)
                self.assertIn("OpenAlex title conflicts", html)
                self.assertIn("openalex.org/works/W3210904070", html)
        with sqlite3.connect(self.path) as db:
            self.assertEqual(db.execute("SELECT title FROM citation_works WHERE work_id='W3210904070'").fetchone(),
                             (title,))

    def test_corrected_source_title_restores_normal_display(self):
        title = "Training Verifiers to Solve Math Word Problems"
        record = work(3210904070, title, "2021-10-27", 13402, doi="10.48550/arXiv.2110.14168")
        collect(self.path, [record], self.monday)
        row, = self.board(self.monday)["views"]["2021"]["papers"]
        self.assertEqual((row["title"], row["manuscript"]), (title, "https://arxiv.org/abs/2110.14168"))

    def test_growth_needs_a_previous_weekly_reading(self):
        collect(self.path, self.works, self.monday)
        later = [dict(w, cited_by_count=w["cited_by_count"] + 25) for w in self.works]
        collect(self.path, later, datetime(2026, 12, 16, 6, tzinfo=UTC))
        mid = {p["title"]: p for p in self.board(datetime(2026, 12, 16, 7, tzinfo=UTC))["views"]["2026"]["papers"]}
        self.assertIsNone(mid["Memory agents of 2026"]["growth"])
        collect(self.path, later, datetime(2026, 12, 20, 6, tzinfo=UTC))
        week = {p["title"]: p for p in self.board(datetime(2026, 12, 20, 7, tzinfo=UTC))["views"]["2026"]["papers"]}
        self.assertEqual(week["Memory agents of 2026"]["growth"], 25)
        self.assertEqual(week["Memory agents of 2026"]["growth_since"], "2026-12-13")

    def test_new_year_preserves_the_completed_ranking(self):
        collect(self.path, self.works, datetime(2026, 12, 27, 6, tzinfo=UTC))
        # Between New Year and the first collection the observed ranking is already shown.
        board = self.board(datetime(2027, 1, 1, 9, tzinfo=UTC))
        self.assertEqual(board["current_year"], 2027)
        self.assertEqual(board["views"]["2026"]["kind"], "frozen")
        with tempfile.TemporaryDirectory() as root:
            write_citation_pages(Path(root), board, navigation(""))
            for name in ("most-cited.html", "most-cited-cited-this-year.html"):
                self.assertIn('no paper qualifies yet. <a href="most-cited-2026.html">See the ranking for 2026.</a>',
                              (Path(root) / name).read_text())
        newer = [dict(w, cited_by_count=w["cited_by_count"] * 2) for w in self.works]
        report = collect(self.path, newer, datetime(2027, 1, 3, 6, tzinfo=UTC))
        self.assertEqual(report["frozen_years"], [2026])
        view = self.board(datetime(2027, 1, 3, 9, tzinfo=UTC))["views"]["2026"]
        top = view["papers"][0]
        self.assertEqual((top["title"], top["year_end_total"], top["total"]), ("Memory agents of 2026", 500, 1000))
        self.assertEqual(view["snapshot_on"], "2026-12-27")
        # A rerun never rewrites a preserved year.
        self.assertEqual(collect(self.path, newer, datetime(2027, 1, 10, 6, tzinfo=UTC))["frozen_years"], [])

    def test_only_current_year_papers_the_library_lacks_join_the_queue(self):
        store = PaperStore(self.path)
        report = collect(self.path, self.works, self.monday, store=store)
        self.assertEqual(len(report["admitted"]), 1)
        with sqlite3.connect(self.path) as db:
            titles = [r[0] for r in db.execute("SELECT title FROM papers")]
            self.assertEqual(titles, ["Memory agents of 2026"])
            # Citation counts stay out of the popularity tables that order the feed and queue.
            tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if "popularity" in tables:
                self.assertEqual(db.execute("SELECT count(*) FROM popularity").fetchone()[0], 0)
        self.assertEqual(collect(self.path, self.works, datetime(2026, 12, 20, 6, tzinfo=UTC), store=store)["admitted"], [])

    def test_bounded_requests_and_cost(self):
        http = Http(self.works, cost=0.0003)
        report = collect(self.path, self.works, self.monday, http=http, cfg=config())
        self.assertEqual(report["status"], "partial")
        # Only the first request of a kind can cost more than expected; later ones are priced from it.
        self.assertLessEqual(report["cost_usd"], config()["max_cost_usd"] + 0.003)
        # The current year is collected before any historical route.
        self.assertTrue(all("publication_year:2026" in c["filter"] for c in http.calls[:9]))
        self.assertTrue(report["routes_deferred"])
        with self.assertRaises(Exhausted):
            budget = Budget(dict(max_requests=0, max_cost_usd=1))
            budget.check("list")

    def test_provider_outage_keeps_earlier_readings(self):
        collect(self.path, self.works, self.monday)
        report = collect(self.path, self.works, datetime(2026, 12, 20, 6, tzinfo=UTC), http=Http(self.works, fail=True))
        self.assertEqual(report["status"], "failed")
        board = self.board(datetime(2026, 12, 20, 7, tzinfo=UTC))
        self.assertEqual(board["views"]["2026"]["papers"][0]["observed_on"], "2026-12-13")

    def test_historical_routes_refresh_on_a_schedule(self):
        now = self.monday
        current, due = routes(2026, config(), {}, now)
        self.assertEqual(len(current), 1 + len(config()["queries"]))
        fresh = {r[0]: now for r in due}
        self.assertEqual(routes(2026, config(), fresh, now)[1], [])

    def test_pages_are_shareable_and_disclose_coverage(self):
        collect(self.path, self.works, self.monday)
        entries = [dict(attention_keys=["arxiv:2603.00001"], status="Queued for assessment", status_key="queued",
                        detail="papers/x.html", topics=["Agentic memory"])]
        board = self.board(self.monday, entries)
        with tempfile.TemporaryDirectory() as root:
            write_citation_pages(Path(root), board, navigation(""))
            names = sorted(p.name for p in Path(root).glob("most-cited*.html"))
            self.assertIn("most-cited.html", names)
            self.assertIn("most-cited-classics.html", names)
            self.assertIn("most-cited-2017.html", names)
            html = (Path(root) / "most-cited.html").read_text()
            self.assertIn('href="most-cited.html">Most cited</a>', html)
            self.assertIn("Queued for assessment", html)
            self.assertIn("URLSearchParams", html)
            self.assertIn("OpenAlex only", html)
            self.assertIn("never added", html)
            data = json.loads((Path(root) / "data/citations.json").read_text())
            self.assertEqual(data["source"], "OpenAlex")

    def test_a_failed_run_and_an_empty_state_still_build_complete_pages(self):
        collect(self.path, self.works, self.monday)

        class Broken(Screen):
            def classify(self, paper):
                raise RuntimeError("encoder unavailable")
        fresh = [dict(w, id=w["id"] + "0") for w in self.works]
        with self.assertRaises(RuntimeError):
            collect_citations(self.path, observed=datetime(2026, 12, 20, 6, tzinfo=UTC), screen=Broken(),
                              http=Http(fresh), cfg=dict(config(), max_cost_usd=1.0))
        for board in (self.board(datetime(2026, 12, 20, 7, tzinfo=UTC)), citation_board(None, [], self.monday)):
            with tempfile.TemporaryDirectory() as root:
                write_citation_pages(Path(root), board, navigation(""))
                for page in Path(root).glob("most-cited*.html"):
                    for target in re.findall(r'href="(most-cited[^"?]*)"', page.read_text()):
                        self.assertTrue((Path(root) / target).is_file(), target)

    def test_a_falling_count_is_shown_with_its_sign(self):
        collect(self.path, self.works, self.monday)
        lower = [dict(w, cited_by_count=w["cited_by_count"] - 3) for w in self.works]
        collect(self.path, lower, datetime(2026, 12, 20, 6, tzinfo=UTC))
        board = self.board(datetime(2026, 12, 20, 7, tzinfo=UTC))
        with tempfile.TemporaryDirectory() as root:
            write_citation_pages(Path(root), board, navigation(""))
            html = (Path(root) / "most-cited.html").read_text()
        self.assertIn("-3 since the weekly reading", html)
        self.assertNotIn("+-3", html)
        self.assertIn('data-growth="-3"', html)

    def test_frozen_years_keep_each_categorys_top_papers(self):
        many = [work(100 + i, f"Memory agents number {i}", "2026-03-01", 1000 - i, arxiv=f"2603.{i:05d}") for i in range(60)]
        many.append(work(400, "Maybe reasoning at the bottom", "2026-03-01", 5, arxiv="2603.99999"))
        collect(self.path, many, datetime(2026, 12, 27, 6, tzinfo=UTC))
        collect(self.path, many, datetime(2027, 1, 3, 6, tzinfo=UTC))
        view = self.board(datetime(2027, 1, 3, 9, tzinfo=UTC))["views"]["2026"]
        self.assertEqual(view["kind"], "frozen")
        self.assertIn("Maybe reasoning at the bottom", [p["title"] for p in view["papers"]])


if __name__ == "__main__":
    unittest.main()
