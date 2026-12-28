"""Public crawler exports, contact-safe views and preserved canonical downloads."""
import contextlib
import hashlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

from consulting_contract import CONSULTING_HUB, CONSULTING_PAGES


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_public_snapshot import verify
from observatory import build

ORIGIN = "https://sciencetostartup.com"
# Independent test contract: do not use the production projection as its oracle.
CONTACT_EMAIL = re.compile(r"[A-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Z0-9](?:[A-Z0-9.-]*[A-Z0-9])?\.[A-Z]{2,}", re.I)


class HeadLinks(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.canonicals = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))


class PublicEntrypointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        cls.html = (cls.dist / "index.html").read_text()
        cls.app_html = (cls.dist / "explore/index.html").read_text()

    def test_summary_matches_its_full_preserved_archive_and_downloads(self):
        manifest = json.loads((self.dist / "manifest.json").read_text())
        summary_bytes = (self.dist / manifest["summary"]["href"].lstrip("/")).read_bytes()
        self.assertEqual(hashlib.sha256(summary_bytes).hexdigest(), manifest["summary"]["sha256"])
        summary = json.loads(summary_bytes)
        for element in ("research-data",):
            match = re.search(r'<script\b[^>]*\bid="' + element +
                              r'"[^>]*>(.*?)</script>', self.app_html, re.S)
            self.assertIsNotNone(match, element)
            self.assertEqual(json.loads(match.group(1)), summary["bootstrap"], element)
        archive_bytes = (self.dist / summary["archive"]["href"].lstrip("/")).read_bytes()
        self.assertEqual(hashlib.sha256(archive_bytes).hexdigest(), summary["archive"]["sha256"])
        archive = json.loads(archive_bytes)
        canonical_bytes = (ROOT / "data/canonical.json").read_bytes()
        canonical = json.loads(canonical_bytes)
        self.assertEqual(summary["privacyProjectionVersion"], "1.0.0")
        self.assertEqual(archive["privacyProjectionVersion"], "1.0.0")

        def assert_contact_safe_pair(original, presented, path="$", counts=None):
            # Pairwise traversal preserves types (including bool versus int),
            # keys, list length/order and every value except email substrings.
            self.assertIs(type(presented), type(original), path + ": JSON type changed")
            if isinstance(original, dict):
                self.assertTrue(original.keys() == presented.keys(), path + ": object keys changed")
                for index, key in enumerate(original):
                    self.assertTrue(CONTACT_EMAIL.search(key) is None, path + ": email in object key")
                    assert_contact_safe_pair(original[key], presented[key], f"{path}/key[{index}]", counts)
            elif isinstance(original, list):
                self.assertEqual(len(presented), len(original), path + ": list length changed")
                for index, (left, right) in enumerate(zip(original, presented)):
                    assert_contact_safe_pair(left, right, f"{path}/[{index}]", counts)
            elif isinstance(original, str):
                expected, removed = CONTACT_EMAIL.subn("[contact removed]", original)
                self.assertTrue(presented == expected, path + ": exact contact projection differs")
                self.assertTrue(CONTACT_EMAIL.search(presented) is None, path + ": email survived")
                counts["redactions"] += removed
            else:
                self.assertTrue(presented == original, path + ": scalar value changed")

        counts = {"redactions": 0}
        assert_contact_safe_pair(canonical, archive["data"], counts=counts)
        self.assertGreater(counts["redactions"], 0, "Exercise the retained canonical contact fixture")
        self.assertTrue(CONTACT_EMAIL.search(json.dumps(archive)) is None, "Current archive contains an email")
        self.assertEqual(summary["buildId"], manifest["build_id"])
        self.assertEqual(summary["datasetVersion"], "2.5.0")
        canonical_sha256 = hashlib.sha256(canonical_bytes).hexdigest()
        self.assertEqual(summary["exports"]["research"]["sha256"], canonical_sha256)
        self.assertEqual(manifest["sha256"]["research.json"], canonical_sha256)
        self.assertNotIn('id="research-data"', self.html, "The homepage must not load research")
        self.assertNotIn('id="outreach-data"', self.html,
                         "The alumni directory must not ship in the public page")
        self.assertNotIn("mailto:", self.html.split("<footer>")[0].split('id="method-view"')[0],
                         "No personal mailto links outside the About panel")
        self.assertEqual((self.dist / "research.json").read_bytes(),
                         canonical_bytes)
        self.assertLess(len(self.html.encode("utf-8")), 4 * 1024 * 1024,
                        "Entrypoint exceeds the observed 4 MiB web-fetch limit")

    def test_schema_map_lists_the_published_rss_feeds(self):
        from agent_discovery import write_feed_map
        root = ET.parse(self.dist / "schemamap.xml").getroot()
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9", "sf": "http://schema.org/schemas/schemafeed/0.1"}
        feeds = []
        for entry in root.findall("sm:url", ns):
            url = entry.findtext("sm:loc", namespaces=ns)
            self.assertEqual(entry.findtext("sf:contentType", namespaces=ns), "structuredData/rss")
            path = url.removeprefix(ORIGIN + "/")
            feeds.append(path)
            rss = ET.parse(self.dist / path).getroot()
            self.assertEqual((rss.tag, rss.get("version")), ("rss", "2.0"))
        self.assertEqual(feeds, ["daily/feed.xml", "research/feed.xml", "research/corrections/feed.xml"])
        self.assertIn(ORIGIN + "/schemamap.xml", (self.dist / "auth.md").read_text())
        with tempfile.TemporaryDirectory() as folder:
            write_feed_map(Path(folder), ORIGIN)
            self.assertFalse((Path(folder) / "schemamap.xml").exists())

    def test_real_crawler_files_identify_the_canonical_document(self):
        self.assertEqual(HeadLinks(self.html).canonicals, [ORIGIN + "/"])
        robots = (self.dist / "robots.txt").read_text()
        directives = [line.strip() for line in robots.splitlines() if line.strip()]
        self.assertEqual(directives,
                         ["User-agent: *", "Allow: /", "Sitemap: " + ORIGIN + "/sitemap.xml",
                          "Sitemap: " + ORIGIN + "/sitemap-studies.xml"])
        root = ET.parse(self.dist / "sitemap.xml").getroot()
        namespace = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        self.assertEqual(root.tag, namespace + "urlset")
        locs = [node.text for node in root.iter(namespace + "loc")]
        companies = json.loads((ROOT / "data/canonical.json").read_text())["companies"]
        self.assertEqual(locs[0], ORIGIN + "/", "The app document stays first")
        guide_pages = {ORIGIN + path for path in ("/", "/companies/", "/work/", "/method/", "/contact/", "/privacy/")}
        consulting_locs = {ORIGIN + path for path in CONSULTING_PAGES}
        self.assertEqual({loc for loc in locs if loc.startswith(ORIGIN + CONSULTING_HUB)}, consulting_locs)
        self.assertTrue(guide_pages.issubset(locs))
        self.assertEqual(len(locs), len(set(locs)), "Every canonical URL appears once")
        research_locs = [loc for loc in locs if "/research/" in loc or loc.endswith("/review/")]
        self.assertGreaterEqual(len(research_locs), 4, "Research hub, report framework, data and review routes are discoverable")
        company_locs = [loc for loc in locs if "/company/" in loc]
        self.assertGreaterEqual(len(company_locs), len(companies))
        daily_locs = [loc for loc in locs if loc.startswith(ORIGIN + "/daily/")]
        snapshot_days = {path.stem for path in (ROOT / "data/daily-scan").glob("????-??-??.json")}
        expected_daily = ({ORIGIN + "/daily/"} | {ORIGIN + "/daily/" + day + "/" for day in snapshot_days}) if snapshot_days else set()
        self.assertEqual(set(daily_locs), expected_daily, "Only the daily index and actual dated snapshots are discoverable")
        for loc in daily_locs:
            page = self.dist / loc.removeprefix(ORIGIN).lstrip("/") / "index.html"
            self.assertEqual(HeadLinks(page.read_text()).canonicals, [loc])
        self.assertEqual(set(locs), guide_pages | consulting_locs | set(company_locs) | set(research_locs) | set(daily_locs))
        for company in companies:
            self.assertIn(ORIGIN + "/company/" + company["id"] + "/", locs)
            self.assertTrue((self.dist / "company" / company["id"] / "index.html").is_file(), company["id"])
        from artifact_verification import verify_undated_research_metadata
        from research_report import build_context
        graph = build_context(ROOT)['graph']
        for entry in root:
            loc = entry.findtext(namespace + "loc")
            modified = entry.findtext(namespace + "lastmod")
            if modified is None:
                verify_undated_research_metadata(self.dist, loc, graph)
            else:
                self.assertRegex(modified, r'^\d{4}-\d{2}-\d{2}$', loc)
        manifest = json.loads((self.dist / "manifest.json").read_text())["sha256"]
        robots_raw = (self.dist / "robots.txt").read_bytes()
        self.assertEqual(robots_raw, (ROOT / "web/robots.txt").read_bytes())
        for name in ("robots.txt", "sitemap.xml", "sitemap-studies.xml", "favicon.ico", "404.html"):
            self.assertEqual(hashlib.sha256((self.dist / name).read_bytes()).hexdigest(), manifest[name])
        self.assertEqual((self.dist / "favicon.ico").read_bytes(), (ROOT / "web/favicon.ico").read_bytes())

    def test_studies_are_in_both_sitemaps(self):
        studies = json.loads((ROOT / "web/studies/topics.json").read_bytes())
        paths = [f"/research/{row['slug']}/" for row in studies]
        self.assertIn("/research/when-the-pass-count-holds/", paths)
        self.assertIn("/research/sre-incident-diagnosis/", paths)
        roots = tuple(ORIGIN + path for path in paths)
        urls = [root + suffix for root in roots for suffix in ("", "demo/")]
        self.assertIn("/research/recursive-self-improvement/", paths)
        urls.extend(root + "data/" for root, row in zip(roots, studies) if "external_dataset" not in row)
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        for name in ("sitemap.xml", "sitemap-studies.xml"):
            root = ET.parse(self.dist / name).getroot()
            self.assertEqual(root.tag, ns + "urlset")
            locs = [node.findtext(ns + "loc") for node in root]
            if name == "sitemap.xml":
                locs = [loc for loc in locs if loc.startswith(roots)]
            self.assertCountEqual(locs, urls, name)
        for url in urls:
            page = self.dist / url.removeprefix(ORIGIN + "/") / "index.html"
            self.assertEqual(HeadLinks(page.read_text()).canonicals, [url], url)


class DeployedDistTests(unittest.TestCase):
    """verify() checks the exact manifest bytes and all deployed payloads."""
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="verify-dist-")
        cls.build = Path(cls.temp.name) / "build"
        build(json.loads((ROOT / "data/canonical.json").read_text()), cls.build)

    @classmethod
    def tearDownClass(cls): cls.temp.cleanup()

    def deployed(self):
        dist = Path(self.temp.name) / self._testMethodName
        shutil.copytree(self.build, dist)
        return dist

    def rejected(self, dist):
        with self.assertRaises(SystemExit) as caught, contextlib.redirect_stdout(io.StringIO()):
            verify(self.build, dist)
        return str(caught.exception)

    def test_faithful_copy_passes(self):
        with contextlib.redirect_stdout(io.StringIO()) as output: verify(self.build, self.deployed())
        result = json.loads(output.getvalue())
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["deployed_files"], result["payloads"] + 1)

    def test_manifest_format_only_change_fails(self):
        dist = self.deployed()
        manifest = dist / "manifest.json"
        original = manifest.read_bytes()
        manifest.write_bytes(original + b"\n")
        self.assertEqual(json.loads(manifest.read_bytes()), json.loads(original))
        self.assertEqual(self.rejected(dist), "Rebuilt manifest differs from the checked-in public release.")

    def test_tampered_entrypoint_fails(self):
        dist = self.deployed()
        page = dist / "index.html"
        page.write_text(page.read_text().replace("</body>", '<script src="https://example.com/x.js"></script></body>'))
        self.assertEqual(self.rejected(dist), "Deployed file differs from the manifest: index.html")

    def test_extra_file_fails(self):
        dist = self.deployed()
        (dist / "company/mercor/stray.html").write_text("stray")
        self.assertIn("Extra: company/mercor/stray.html", self.rejected(dist))

    def test_missing_file_fails(self):
        dist = self.deployed()
        (dist / "company/mercor/index.html").unlink()
        self.assertIn("Missing: company/mercor/index.html", self.rejected(dist))


if __name__ == "__main__":
    unittest.main()
