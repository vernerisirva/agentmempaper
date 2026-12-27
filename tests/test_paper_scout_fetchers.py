from datetime import date
import json
import unittest
from unittest.mock import patch

from paper_scout.fetchers.arxiv import ArxivFetcher, parse_arxiv_feed
from paper_scout.fetchers.openalex import OpenAlexFetcher, parse_openalex_works
from paper_scout.fetchers.semantic_scholar import SemanticScholarFetcher, parse_semantic_scholar_results


class FakeHttp:
    def __init__(self, payload):
        self.payload = payload
        self.calls = []

    def get_text(self, url, params=None, headers=None):
        self.calls.append((url, params or {}, headers or {}))
        return self.payload


class RoutingHttp:
    def __init__(self, semantic_payload, arxiv_payload):
        self.semantic_payload = semantic_payload
        self.arxiv_payload = arxiv_payload
        self.calls = []

    def get_text(self, url, params=None, headers=None):
        self.calls.append((url, params or {}, headers or {}))
        if "export.arxiv.org" in url:
            return self.arxiv_payload
        return self.semantic_payload


class PaperScoutFetchersTest(unittest.TestCase):
    def setUp(self):
        # The daily run executes these tests. Fixture papers must not age out of a search window.
        for source in ("arxiv", "openalex", "semantic_scholar"):
            today = self.enterContext(patch(f"paper_scout.fetchers.{source}.date", wraps=date))
            today.today.return_value = date(2026, 12, 1)

    def test_parses_arxiv_feed(self):
        xml = """<?xml version="1.0" encoding="UTF-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <id>http://arxiv.org/abs/2601.12345v2</id>
            <updated>2026-01-03T00:00:00Z</updated>
            <published>2026-01-01T00:00:00Z</published>
            <title>Long-Term Memory for LLM Agents</title>
            <summary>Persistent memory for language agents.</summary>
            <author><name>Ada Lovelace</name></author>
            <link href="http://arxiv.org/abs/2601.12345v2" rel="alternate" />
            <arxiv:doi xmlns:arxiv="http://arxiv.org/schemas/atom">10.48550/arXiv.2601.12345</arxiv:doi>
          </entry>
        </feed>"""

        papers = parse_arxiv_feed(xml)

        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0].arxiv_id, "2601.12345")
        self.assertEqual(papers[0].doi, "10.48550/arXiv.2601.12345")

    def test_arxiv_search_with_diagnostics_reports_raw_record_count(self):
        xml = """<?xml version="1.0" encoding="UTF-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <id>http://arxiv.org/abs/2606.12345v1</id>
            <published>2026-06-25T00:00:00Z</published>
            <updated>2026-06-25T00:00:00Z</updated>
            <title>Agent Memory Benchmark</title>
            <summary>Agent memory benchmark.</summary>
          </entry>
        </feed>"""

        result = ArxivFetcher(http=FakeHttp(xml)).search_with_diagnostics("agent memory", days=365, max_results=5)

        self.assertEqual(result.raw_count, 1)
        self.assertEqual(len(result.candidates), 1)
        self.assertEqual(result.candidates[0].source, "arxiv")

    def test_parses_semantic_scholar_results(self):
        payload = {
            "data": [
                {
                    "paperId": "S2",
                    "title": "Agent Memory Benchmark",
                    "abstract": "A benchmark.",
                    "url": "https://www.semanticscholar.org/paper/S2",
                    "year": 2026,
                    "publicationDate": "2026-01-02",
                    "authors": [{"name": "Ada Lovelace"}],
                    "externalIds": {"DOI": "10.1/example", "ArXiv": "2601.12345"},
                }
            ]
        }

        papers = parse_semantic_scholar_results(json.dumps(payload))

        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0].semantic_scholar_id, "S2")
        self.assertEqual(papers[0].arxiv_id, "2601.12345")
        self.assertEqual(papers[0].publication_date_precision, "day")
        self.assertEqual(papers[0].publication_date_source, "semantic_scholar")

    def test_semantic_scholar_year_only_preserves_precision_and_parses_arxiv_id(self):
        payload = {
            "data": [
                {
                    "paperId": "S2-YEAR",
                    "title": "ProcMEM: Learning Reusable Procedural Memory from Experience via Non-Parametric PPO for LLM Agents",
                    "abstract": "Procedural memory for LLM agents.",
                    "url": "https://arxiv.org/abs/2602.01869",
                    "year": 2026,
                    "authors": [{"name": "Ada Lovelace"}],
                    "externalIds": {"DOI": "10.48550/arXiv.2602.01869"},
                }
            ]
        }

        papers = parse_semantic_scholar_results(json.dumps(payload))

        self.assertEqual(papers[0].arxiv_id, "2602.01869")
        self.assertEqual(papers[0].published_date, "2026")
        self.assertEqual(papers[0].publication_year, "2026")
        self.assertEqual(papers[0].publication_date_precision, "year")
        self.assertEqual(papers[0].publication_date_source, "semantic_scholar")

    def test_semantic_scholar_year_only_enriches_exact_arxiv_date(self):
        semantic_payload = json.dumps(
            {
                "data": [
                    {
                        "paperId": "S2-PROCMEM",
                        "title": "ProcMEM: Learning Reusable Procedural Memory from Experience via Non-Parametric PPO for LLM Agents",
                        "abstract": "Procedural memory for LLM agents.",
                        "url": "https://www.semanticscholar.org/paper/S2-PROCMEM",
                        "year": 2026,
                        "authors": [{"name": "Ada Lovelace"}],
                        "externalIds": {"DOI": "10.48550/arXiv.2602.01869"},
                    }
                ]
            }
        )
        arxiv_payload = """<?xml version="1.0" encoding="UTF-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <id>http://arxiv.org/abs/2602.01869v1</id>
            <published>2026-02-02T00:00:00Z</published>
            <updated>2026-02-02T00:00:00Z</updated>
            <title>ProcMEM: Learning Reusable Procedural Memory from Experience via Non-Parametric PPO for LLM Agents</title>
            <summary>Procedural memory for LLM agents.</summary>
          </entry>
        </feed>"""

        result = SemanticScholarFetcher(http=RoutingHttp(semantic_payload, arxiv_payload)).search_with_diagnostics(
            "procedural memory LLM agent",
            days=365,
            max_results=5,
        )

        self.assertEqual(len(result.candidates), 1)
        paper = result.candidates[0]
        self.assertEqual(paper.arxiv_id, "2602.01869")
        self.assertEqual(paper.published_date, "2026-02-02")
        self.assertEqual(paper.publication_year, "2026")
        self.assertEqual(paper.publication_date_precision, "day")
        self.assertEqual(paper.publication_date_source, "arxiv")
        self.assertIn("arxiv", paper.raw.get("enriched_sources", []))

    def test_semantic_scholar_search_with_diagnostics_reports_raw_record_count(self):
        payload = {
            "data": [
                {
                    "paperId": "S2",
                    "title": "Agent Memory Benchmark",
                    "abstract": "A benchmark for agent memory.",
                    "url": "https://www.semanticscholar.org/paper/S2",
                    "publicationDate": "2026-06-25",
                    "authors": [{"name": "Ada Lovelace"}],
                }
            ]
        }

        result = SemanticScholarFetcher(http=FakeHttp(json.dumps(payload))).search_with_diagnostics("agent memory", days=365, max_results=5)

        self.assertEqual(result.raw_count, 1)
        self.assertEqual(len(result.candidates), 1)
        self.assertEqual(result.candidates[0].source, "semantic_scholar")

    def test_parses_openalex_works(self):
        payload = {
            "results": [
                {
                    "id": "https://openalex.org/W123",
                    "doi": "https://doi.org/10.1/example",
                    "title": "Agentic Memory Systems",
                    "publication_date": "2026-01-03",
                    "updated_date": "2026-01-04T00:00:00.000000",
                    "authorships": [
                        {"author": {"display_name": "Ada Lovelace"}},
                    ],
                    "abstract_inverted_index": {
                        "Persistent": [0],
                        "memory": [1],
                        "agents": [2],
                    },
                    "primary_location": {"landing_page_url": "https://example.test/openalex"},
                }
            ]
        }

        papers = parse_openalex_works(json.dumps(payload))

        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0].openalex_id, "W123")
        self.assertEqual(papers[0].doi, "10.1/example")
        self.assertEqual(papers[0].abstract, "Persistent memory agents")

    def test_openalex_search_with_diagnostics_reports_raw_record_count(self):
        payload = {
            "results": [
                {
                    "id": "https://openalex.org/W123",
                    "title": "Agentic Memory Systems",
                    "publication_date": "2026-06-25",
                    "authorships": [],
                    "primary_location": {"landing_page_url": "https://example.test/openalex"},
                }
            ]
        }

        result = OpenAlexFetcher(http=FakeHttp(json.dumps(payload))).search_with_diagnostics("agent memory", days=30, max_results=5)

        self.assertEqual(result.raw_count, 1)
        self.assertEqual(len(result.candidates), 1)
        self.assertEqual(result.candidates[0].source, "openalex")


if __name__ == "__main__":
    unittest.main()
