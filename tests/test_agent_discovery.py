"""Check the public reader indexes and ARD entries against the delivered files."""

import json
import os
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from test_internal_links import Document, served_asset

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import research_studies as studies
from agent_discovery import DISCOVERY_FILES, REPORT_PAGE, write_discovery_files


class HeadLinks(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.feed(html.partition("</head>")[0])

    def handle_starttag(self, tag, attrs):
        if tag == "link":
            self.links.append(dict(attrs))


class AgentDiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        cls.assets = json.loads((cls.dist / "manifest.json").read_bytes())["sha256"]

    def check_destination(self, url):
        parts = urlsplit(url)
        self.assertEqual((parts.scheme, parts.netloc), ("https", "sciencetostartup.com"), url)
        name = served_asset(parts.path, self.assets)
        self.assertIsNotNone(name, url)
        if parts.fragment:
            page = Document((self.dist / name).read_text(encoding="utf-8"))
            self.assertIn(parts.fragment, page.ids, url)

    def test_discovery_files_reach_the_public_snapshot(self):
        for name in DISCOVERY_FILES:
            with self.subTest(name=name):
                self.assertIn(name, self.assets)
                if name == "index.md":
                    self.assertIn("# The business of AI training data", (self.dist / name).read_text())
                    continue
                expected = (ROOT / "web/discovery" / name).read_bytes()
                if name in {"llms.txt", "research/llms.txt", "agents.md"}:
                    expected = studies.guide_file(name, expected.decode(), studies.records()).encode()
                self.assertEqual((self.dist / name).read_bytes(), expected)

    def test_entry_pages_advertise_their_reader_guide_and_catalog(self):
        for section in ("", "companies/", "work/", "daily/", "method/", "research/", "research/data/",
                        "research/state-of-ai-data-labs/"):
            with self.subTest(section=section):
                page = HeadLinks((self.dist / section / "index.html").read_text(encoding="utf-8"))
                guide = "/research/llms.txt" if section.startswith("research/") else "/llms.txt"
                if section == "companies/":
                    guide = "/companies/llms.txt"
                for rel, href, mime in (("ard", "/.well-known/ard.json", "application/ard+json"),
                                        ("describedby", guide, "text/plain")):
                    matches = [link for link in page.links if link.get("rel") == rel]
                    self.assertEqual([(link.get("href"), link.get("type")) for link in matches],
                                     [(href, mime)])
                    self.assertIn(href.lstrip("/"), self.assets)

    def test_current_report_advertises_its_matching_frozen_markdown(self):
        page = HeadLinks((self.dist / REPORT_PAGE).read_text(encoding="utf-8"))
        markdown = [link.get("href") for link in page.links
                    if link.get("rel") == "alternate" and link.get("type") == "text/markdown"]
        self.assertCountEqual(markdown, ["/publication/report.md", "/research/state-of-ai-data-labs.md"])
        self.assertIn("publication/report.md", self.assets)

    def test_missing_pages_and_other_edition_markdown_are_not_advertised_in_html(self):
        with TemporaryDirectory() as directory:
            output = Path(directory)
            page = output / REPORT_PAGE
            page.parent.mkdir(parents=True)
            page.write_text('<html><head><script type="application/ld+json">'
                            '{"@type":"Book","version":"edition-b"}'
                            '</script></head><body></body></html>', encoding="utf-8")
            (output / "publication").mkdir()
            (output / "publication/report.md").write_text("# Report\n\nRelease: edition-a\n", encoding="utf-8")
            (output / "_headers").write_text("/*\n  X-Frame-Options: DENY\n", encoding="utf-8")
            write_discovery_files(ROOT, output)
            self.assertFalse((output / "daily/index.html").exists())
            self.assertNotIn("/publication/report.md", page.read_text(encoding="utf-8"))

    def test_discovery_response_headers_reach_the_artifact(self):
        fragment = (ROOT / "web/discovery/headers").read_bytes()
        self.assertEqual((self.dist / "_headers").read_bytes().count(fragment), 1)

    def test_empty_daily_build_omits_links_and_keeps_other_resources(self):
        with TemporaryDirectory() as directory:
            output = Path(directory)
            (output / "_headers").write_text("/*\n  X-Frame-Options: DENY\n", encoding="utf-8")
            write_discovery_files(ROOT, output)
            for name in ("index.md", "404.md", "llms.txt", "agents.md", "auth.md"):
                guide = (output / name).read_text(encoding="utf-8")
                self.assertNotIn("/daily/", guide, name)
                self.assertNotIn("## Find a dated update", guide, name)
                self.assertIn("https://sciencetostartup.com/", guide, name)
            entries = json.loads((output / ".well-known/ard.json").read_bytes())["entries"]
            urls = {entry["url"] for entry in entries}
            self.assertNotIn("https://sciencetostartup.com/daily/index.json", urls)
            self.assertIn("https://sciencetostartup.com/work-routes.json", urls)

    def test_reader_indexes_and_instructions_link_to_real_destinations(self):
        for name in ("llms.txt", "research/llms.txt", "companies/llms.txt", "agents.md", "auth.md"):
            guide = (self.dist / name).read_text(encoding="utf-8")
            self.assertTrue(guide.startswith("---\n" if name.endswith(".md") else "# "), name)
            links = re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", guide)
            self.assertTrue(links, name)
            for url in links:
                with self.subTest(name=name, url=url):
                    if url == "https://github.com/tirtilaklak/sciencetostartup":
                        self.assertTrue((ROOT / "AGENTS.md").is_file())
                    elif name in {"llms.txt", "research/llms.txt", "agents.md"} and urlsplit(url).netloc != "sciencetostartup.com":
                        approved = set()
                        for row in studies.records():
                            repo = row["repository"]
                            approved.update([repo, repo + "/issues", row["replication"],
                                             row["essay"], "https://doi.org/" + row["doi"]])
                            if row["id"] == "recursive-self-improvement":
                                approved.add("https://huggingface.co/datasets/muse26/rsibench-first-attempt")
                                approved.add(repo + "/tree/48562483a08a23dd65ee87c350b2477d744b45a2")
                            elif row["id"] == "sre-incident-diagnosis":
                                approved.add("https://huggingface.co/datasets/muse26/sregym-mitigation-bounds")
                                approved.add(repo + "/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0")
                            else:
                                approved.add(repo + "/tree/main/benchmark/swe-ci")
                        self.assertIn(url, approved)
                    else:
                        self.check_destination(url)

    def test_canonical_pages_have_faithful_markdown_and_archives_keep_their_payloads(self):
        for node in ET.parse(self.dist / "sitemap.xml").getroot():
            canonical = node.findtext("{*}loc")
            path = urlsplit(canonical).path
            twin = path.rstrip("/") + ".md" if path != "/" else "/index.md"
            archive = path.startswith("/research/editions/")
            filename = ("/markdown" + twin if archive else twin).lstrip("/")
            with self.subTest(path=path):
                self.assertIn(filename, self.assets)
                doc = (self.dist / filename).read_text()
                meta, body = doc.removeprefix("---\n").split("\n---\n", 1)
                self.assertIn("canonical: " + json.dumps(canonical), meta)
                self.assertTrue(body.strip().startswith("# "))
                head = HeadLinks((self.dist / path.lstrip("/") / "index.html").read_text())
                alternates = [x.get("href") for x in head.links if x.get("type") == "text/markdown"]
                if archive:
                    self.assertNotIn(twin, alternates)
                    self.assertNotIn(twin.lstrip("/"), self.assets)
                else:
                    self.assertIn(twin, alternates)
        directory = (self.dist / "companies.md").read_text()
        directory_html = (self.dist / "companies/index.html").read_text()
        self.assertLess(len(directory), 100_000)
        for company in re.findall(r'<li class="directory-company" data-company="([^"]+)"', directory_html):
            self.assertIn("/company/" + company + "/", directory)
        paper = (self.dist / "research/papers/paper.arxiv.2212.10560.md").read_text()
        self.assertIn("SELF-INSTRUCT", paper)
        self.assertIn("https://arxiv.org/", paper)
        self.assertIn("Approved findings", paper)
        flan = (self.dist / "research/datasets/dataset.flan-collection.md").read_text()
        self.assertIn("100   200   400   800 1600", flan)
        self.assertNotIn("mailto:", (self.dist / "method.md").read_text())

    def test_contact_and_privacy_pages_and_data_catalog(self):
        address = "[musa@sciencetostartup.com](mailto:musa@sciencetostartup.com?subject=ScienceToStartup%20"
        for slug, routes in (("contact", (address + "project%20inquiry)", address + "correction)", "https://sciencetostartup.com/consulting/")),
                             ("privacy", ("https://sciencetostartup.com/method/#corrections",))):
            doc = (self.dist / (slug + ".md")).read_text()
            self.assertGreater(len(doc.split("---\n")[-1]), 500)
            for route in routes:
                self.assertIn(route, doc)
        catalog = json.loads((self.dist / ".well-known/api-catalog").read_bytes())["linkset"]
        self.assertTrue(catalog)
        for item in catalog:
            self.check_destination(item["anchor"])
            self.check_destination(item["service-doc"][0]["href"])
        ard = json.loads((self.dist / ".well-known/ard.json").read_bytes())["entries"]
        ai = json.loads((self.dist / ".well-known/ai-catalog.json").read_bytes())
        self.assertEqual(ai["specVersion"], "1.0")
        self.assertEqual([r["url"] for r in ard], [r["url"] for r in ai["entries"]])
        self.assertTrue(all(r["trustManifest"]["identity"] == "https://sciencetostartup.com/#publisher" for r in ard))

    def test_catalog_entries_describe_reachable_resources(self):
        # ARD v0.91 section 4. This catalog describes resources by URL.
        entries = json.loads((self.dist / ".well-known/ard.json").read_bytes())["entries"]
        self.assertTrue(entries)
        identifiers = [entry["identifier"] for entry in entries]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        for entry in entries:
            with self.subTest(identifier=entry["identifier"]):
                self.assertRegex(entry["identifier"], r"^urn:air:sciencetostartup\.com:[a-z0-9-]+$")
                self.assertTrue(entry["displayName"].strip())
                self.assertRegex(entry["type"], r"^[\w.+-]+/[\w.+-]+$")
                self.assertNotIn("data", entry)
                self.assertGreaterEqual(len(entry["representativeQueries"]), 2)
                self.assertLessEqual(len(entry["representativeQueries"]), 5)
                self.check_destination(entry["url"])


if __name__ == "__main__":
    unittest.main()
