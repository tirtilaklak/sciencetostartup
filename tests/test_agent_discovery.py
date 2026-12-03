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

from test_internal_links import Document, served_asset

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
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
                self.assertEqual(
                    (self.dist / name).read_bytes(),
                    (ROOT / "web/discovery" / name).read_bytes(),
                )

    def test_entry_pages_advertise_their_reader_guide_and_catalog(self):
        for section in ("", "companies/", "work/", "daily/", "method/", "research/", "research/data/",
                        "research/state-of-ai-data-labs/"):
            with self.subTest(section=section):
                page = HeadLinks((self.dist / section / "index.html").read_text(encoding="utf-8"))
                guide = "/research/llms.txt" if section.startswith("research/") else "/llms.txt"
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
        self.assertEqual(markdown, ["/publication/report.md"])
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
            for name in ("index.md", "404.md", "llms.txt", "agents.md"):
                guide = (output / name).read_text(encoding="utf-8")
                self.assertNotIn("/daily/", guide, name)
                self.assertNotIn("## Find a dated update", guide, name)
                self.assertIn("https://sciencetostartup.com/", guide, name)
            entries = json.loads((output / ".well-known/ard.json").read_bytes())["entries"]
            urls = {entry["url"] for entry in entries}
            self.assertNotIn("https://sciencetostartup.com/daily/index.json", urls)
            self.assertIn("https://sciencetostartup.com/work-routes.json", urls)

    def test_reader_indexes_and_instructions_link_to_real_destinations(self):
        for name in ("llms.txt", "research/llms.txt", "agents.md"):
            guide = (self.dist / name).read_text(encoding="utf-8")
            self.assertTrue(guide.startswith("# "), name)
            links = re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", guide)
            self.assertTrue(links, name)
            for url in links:
                with self.subTest(name=name, url=url):
                    self.check_destination(url)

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
