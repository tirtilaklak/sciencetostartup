"""Offline tests for the live snapshot contract and simulated OpenAlex responses."""
from datetime import date
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import benchmark_feed as feed


def work(wid, doi=None, refs=()):
    return dict(id="https://openalex.org/" + wid, doi=doi, title="Example " + wid,
                publication_date="2026-01-01", type="preprint", cited_by_count=0,
                authorships=[], best_oa_location=None, abstract_inverted_index=None,
                referenced_works=["https://openalex.org/" + ref for ref in refs])


class FeedTests(unittest.TestCase):
    def setUp(self):
        self.seeds = json.loads(feed.SEEDS.read_text(encoding="utf-8"))
        self.day = date(2026, 12, 31)

    def request(self, url):
        where = parse_qs(urlsplit(url).query)["filter"][0]
        study = self.seeds["studies"][0]
        if where.startswith("doi:"):
            # OpenAlex groups the study edition under another DOI.
            rows = [dict(work("W111", "https://doi.org/10.1234/concept", study["sources"][:1]),
                         title=study["title"], locations=[{"doi": study["doi"]}])]
        elif where.startswith("openalex_id:"):
            rows = [dict(work(s["id"], s["doi"]), title=s["title"]) for s in self.seeds["sources"]]
        elif where.startswith("origin:"):
            rows = [dict(origin="https://openalex.org/W111", target="https://openalex.org/" + study["sources"][1],
                         link_type="https://openalex.org/link-types/review")]
        elif where.startswith("cites:W111,"):
            rows = [work("W222", refs=["W111"])]
        elif where.startswith("title.search:") and "coding agents" in where:
            rows = [work("W222", refs=["W111"])]
        else:
            rows = []
        return {"meta": {"count": len(rows)}, "results": rows}

    def test_snapshot_and_public_query_contract(self):
        data = json.loads(feed.FEED.read_text(encoding="utf-8"))
        feed.validate(data, self.seeds)
        self.assertEqual(len(data["studies"]), 8)
        sregym = next(s for s in data["sources"] if s["name"] == "SREGym")
        self.assertEqual(sregym["id"], "W7160843318")
        self.assertEqual(sregym["doi"], "https://doi.org/10.48550/arxiv.2605.07161")
        for query in data["queries"]:
            self.assertEqual(urlsplit(query["url"]).netloc, "api.openalex.org")
            self.assertNotIn("api_key", query["url"])
        self.assertLessEqual(len(data["papers"]), feed.MAX_PAPERS)

    def test_raw_search_and_citation_provenance_remain_separate(self):
        result = feed.build(self.seeds, self.day, self.request)
        self.assertEqual(result, feed.build(self.seeds, self.day, self.request))
        first, second = result["studies"][:2]
        self.assertEqual(first["reviewedSources"], first["sources"][1:])
        self.assertEqual(first["citedSources"], first["sources"][:1])
        self.assertEqual(first["citations"], 0)
        self.assertIsNone(second["citations"])
        self.assertIsNone(second["openalex"])
        self.assertEqual(len(result["papers"]), 1)
        self.assertEqual(result["papers"][0]["searches"], ["coding"])
        self.assertEqual(result["papers"][0]["cites"], ["W111"])

    def test_dedup_and_bound(self):
        doi = "https://doi.org/10.1234/Sample"
        one = dict(id="W1", kind="citation")
        two = dict(id="coding", kind="search")
        records = [(one, [work("W2", refs=["W1"]), work("W3", doi, ["W1"]), work("W5", refs=["W1"])]),
                   (two, [work("W4", doi.lower()), work("W6")])]
        with patch.object(feed, "MAX_PAPERS", 1):
            papers = feed.sample(records, {"W1", "W2"}, set())
        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0]["id"], "W4")
        self.assertEqual(papers[0]["cites"], ["W1"])
        self.assertEqual(papers[0]["searches"], ["coding"])
        with self.assertRaises(ValueError):
            feed.sample([(one, [work("W5")])], {"W1"}, set())

    def test_links_are_untrusted(self):
        for bad in ("https://github.com.evil.org/a/b", "https://github.com/a/..",
                    "https://github.com/x/y?token=x", "http://github.com/x/y",
                    "https://huggingface.co/a/b", "javascript:alert(1)"):
            self.assertEqual(feed.leads({bad: [0]}), {"code": None, "data": None})
        links = feed.leads({"https://github.com/author/rep.": [0],
                            "https://huggingface.co/datasets/author/name": [1]})
        self.assertEqual(links["code"], "https://github.com/author/rep")
        self.assertEqual(links["data"], "https://huggingface.co/datasets/author/name")
        bad = dict(work("W1", "javascript:alert(1)"), best_oa_location={"pdf_url": "https://arxiv.org@bad.io"})
        paper = feed.candidate(bad, set())
        self.assertIsNone(paper["pdf"])
        self.assertIsNone(paper["doi"])

    def test_dataset_signal_uses_recorded_doi_and_dead_links_are_removed(self):
        dataset = dict(work("W3", "https://doi.org/10.1234/dataset"), type="dataset")
        self.assertEqual(feed.candidate(dataset, set())["data"], dataset["doi"])
        with self.assertRaises(ValueError):
            feed.accessible("https://127.0.0.1/x/y")

        def request(url):
            payload = self.request(url)
            for row in payload["results"]:
                if row.get("id") == "https://openalex.org/W222":
                    row["abstract_inverted_index"] = {"https://github.com/person/repo": [0]}
            return payload

        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "feed.json"
            result = feed.refresh(path, self.seeds, self.day, request, probe=lambda url: False)
            self.assertIsNone(result["papers"][0]["code"])
            feed.validate(result, self.seeds)

    def test_previous_bytes_survive_failure(self):
        def fail(url):
            raise TimeoutError("unavailable")

        def mismatch(url):
            payload = self.request(url)
            if payload["results"]:
                payload["results"][0]["title"] = "Wrong title"
            return payload

        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "feed.json"
            feed.refresh(path, self.seeds, self.day, self.request)
            original = path.read_bytes()
            for request in (fail, mismatch, lambda url: {"meta": {"count": 1}, "results": []}):
                with self.assertRaises((TimeoutError, ValueError)):
                    feed.refresh(path, self.seeds, self.day, request)
                self.assertEqual(path.read_bytes(), original)
                self.assertEqual(list(path.parent.iterdir()), [path])

    def test_offline_check_rejects_edited_links_dates_and_counts(self):
        for key, bad in (("date", "2100-02-03"), ("pdf", "http://not-a-pdf"), ("citations", -1)):
            result = feed.build(self.seeds, self.day, self.request)
            result["papers"][0][key] = bad
            with self.assertRaises(ValueError):
                feed.validate(result, self.seeds)
        result = feed.build(self.seeds, self.day, self.request)
        result["queries"][0]["url"] += "&api_key=secret"
        with self.assertRaises(ValueError):
            feed.validate(result, self.seeds)


if __name__ == "__main__":
    unittest.main()
