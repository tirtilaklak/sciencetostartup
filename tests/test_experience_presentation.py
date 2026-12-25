"""Presentation boundaries: current discovery, historical identity and source dates."""
import hashlib
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import home
import static_pages as sp


def structured_nodes(text):
    nodes = []
    for raw in re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', text, re.S):
        value = json.loads(raw)
        nodes.extend(value if isinstance(value, list) else value.get("@graph", [value]))
    return nodes


class Downloads(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.urls = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and "download" in attrs:
            self.urls.append(attrs.get("href"))


class ExperiencePresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.canonical = json.loads((ROOT / "data/canonical.json").read_text())
        cls.current = json.loads((ROOT / "data/current-companies.json").read_text())

    def test_home_current_count_does_not_change_historical_dataset_identity(self):
        template = (ROOT / "web/landing.html").read_text().replace("{{COMPANY_COUNT}}", str(len(self.canonical["companies"]))).replace("{{DATASET_VERSION}}", self.canonical["dataset_version"])
        sidecars = {"EDITORIAL": {"entries": []}, "WORK_ROUTES": {"routes": []}}
        summary = {"schemaVersion": "test", "buildId": "test", "editorialReleaseId": "test", "datasetVersion": "2.5.0", "homeSearch": {"href": "/test-index.json"}}
        # A profile that is both a current addition and a research profile counts once.
        library = [{"id": "org.library_one"}, {"id": "org.library_two"}, {"id": self.current["entries"][0]["entity_id"]}]
        html = home.render_home(template, self.canonical, sidecars, {}, summary, current_companies=self.current, research_profiles=library)
        count = len(self.canonical["companies"]) + len(self.current["entries"]) + 2
        self.assertIn(f'data-count="companies">{count}</strong>', html)
        website = next(node for node in structured_nodes(html) if node.get("@type") == "WebSite")
        dataset = next(node for node in structured_nodes(html) if node.get("@type") == "Dataset")
        self.assertIn(str(count) + " AI data companies", website["description"])
        self.assertIn("39 AI data companies", dataset["description"])
        self.assertEqual(dataset["version"], "2.5.0")
        self.assertEqual(dataset["@id"], sp.DATASET_ID)
        self.assertEqual(dataset["license"], sp.DATA_LICENSE)
        self.assertNotIn("work-routes.json", json.dumps(dataset["distribution"]))
        self.assertNotIn("{{DIRECTORY_COUNT}}", html)
        legacy = home.render_home(template, self.canonical, sidecars, {}, summary)
        self.assertIn('data-count="companies">39</strong>', legacy)

    def test_404_current_count_is_independent_of_historical_research(self):
        research = sp.Research(self.canonical)
        count = len(self.canonical["companies"]) + len(self.current["entries"])
        self.assertIn(f"profiles of all {count} companies", sp.render_not_found(research, count))
        self.assertIn("profiles of all 39 companies", sp.render_not_found(research))

    def test_work_inventory_explains_primary_listing_and_full_record_counts(self):
        work = json.loads((ROOT / "data/work-routes.json").read_text())
        names = {company["id"]: company["name"] for company in self.canonical["companies"]}
        html = sp.render_work(sp.Research(self.canonical), work["routes"], names, "2026-11-18")
        scope = json.loads((ROOT / "data/editorial-release.json").read_text())["counts"]
        self.assertIn(f'{scope["named_listings"]} named listings', html)
        self.assertIn(f'{scope["networks_programs"]} networks and programs', html)
        self.assertIn(f'{scope["providers"]} companies', html)
        self.assertIn(f'{scope["records"]} records, including career pages and past listings', html)
        self.assertIn('data-work-group="boards"', html)
        self.assertIn('data-work-group="closed"', html)
        self.assertNotIn(f'{scope["work_routes"]} current', html)

    def test_mutable_supporting_downloads_keep_links_without_frozen_membership(self):
        core = ["research.json", "observatory.sqlite", "companies.csv", "claims.csv", "classifications.csv"]
        supporting = ["work-routes.json", "source-updates.json", "profile-content.json", "editorial.json", "business-health.json", "unrelated.csv"]
        html = sp.render_method(sp.Research(self.canonical), {name: "1 KiB" for name in core + supporting}, "2026-11-18")
        dataset = next(node for node in structured_nodes(html) if node.get("@type") == "Dataset")
        self.assertEqual(dataset["version"], "2.5.0")
        self.assertEqual(dataset["dateModified"], "2026-10-15")
        self.assertEqual(dataset["license"], sp.DATA_LICENSE)
        self.assertEqual({item["contentUrl"] for item in dataset["distribution"]}, {sp.ORIGIN + "/" + name for name in core})
        self.assertTrue({sp.ORIGIN + "/" + name for name in core + supporting} <= set(Downloads(html).urls))
        self.assertIn("Current supporting data", html)
        self.assertIn("non-superseded claims", dataset["description"])
        for filename in ("web/landing.html", "web/index.html"):
            dataset = next(node for node in structured_nodes((ROOT / filename).read_text()) if node.get("@type") == "Dataset")
            self.assertNotIn("work-routes.json", json.dumps(dataset["distribution"]))
            self.assertIn("Historical public-source research", dataset["description"])

    def test_footer_never_pairs_graph_cutoff_with_canonical_compilation(self):
        canonical = sp.site_footer(sp.Research(self.canonical))
        self.assertIn("Historical company dataset v2.5.0 · Snapshot 15 Oct 2026", canonical)
        context = SimpleNamespace(as_of="2026-11-12", data={"dataset_version": "2.5.0"})
        self.assertNotIn("12 Nov", sp.site_footer(context))
        context.research_release_context = {"release_id": "research-fixture.1", "evidence_as_of": "2026-11-12T17:50:15.040816Z"}
        footer = sp.site_footer(context)
        self.assertIn("Research release research-fixture.1 · Evidence as of 2026-11-12T17:50:15.040816Z", footer)
        self.assertIn("Historical company dataset v2.5.0", footer)
        self.assertNotIn("Research compiled", footer)
        self.assertNotIn("Snapshot", footer)
        empty = sp.site_footer(SimpleNamespace(as_of="2026-11-18", data={}))
        self.assertNotIn('class="site-footer-meta"', empty)
        self.assertNotIn("2026-11-18", empty)

    def test_every_live_footer_links_linkedin_and_the_daily_feed(self):
        """Readers can follow the guide from any page. The published editions keep the footer they were released with."""
        linkedin = next(row["url"] for row in sp.PUBLIC_IDENTITY["external_profiles"] if row["service"] == "LinkedIn")
        rss = 'aria-label="RSS feed for the Daily scan">RSS</a></nav>'
        research = sp.Research(self.canonical)
        original = [sp.ORIGIN + path for path in (
            "/method/#about", "/method/#downloads", "/research/data/", "/method/#corrections", "/method/#disclosures")]

        def site_map(path):
            page = sp.document(research, "Title", "Description.", sp.ORIGIN + path, "<h1>Title</h1>")
            return re.search(r'<nav aria-label="Site map">.*?</nav>', page).group(0)

        for path in ("/contact/", "/company/mercor/", "/research/", "/research/papers/", "/daily/2026-11-12/"):
            with self.subTest(path=path):
                nav = site_map(path)
                self.assertEqual(re.findall(r'href="([^"]+)"', nav), [*original, linkedin, sp.ORIGIN + "/daily/feed.xml"])
                self.assertIn(f'<a class="ext" href="{linkedin}">LinkedIn</a>', nav)
                self.assertTrue(nav.endswith(rss), nav)
        self.assertIn(site_map("/contact/"), sp.render_not_found(research))

        edition = "/research/editions/2026-11-12/"
        released = re.search(r'<nav aria-label="Site map">.*?</nav>', (ROOT / "dist" / edition.strip("/") / "index.html").read_text()).group(0)
        # An edition points Research data at its own copy; everything else is the shared footer.
        self.assertEqual(site_map(edition), released.replace(edition + "data/", "/research/data/"))
        self.assertEqual(re.findall(r'href="([^"]+)"', site_map(edition)), original)

        # The home page and the app keep their own footer markup.
        shared = ["/method/#about", "/method/#downloads", "/method/#corrections", "/method/#disclosures"]
        for filename, label, expected in (
                ("web/landing.html", "Footer", [*shared, "/contact/", "/privacy/"]),
                ("web/index.html", "Research and information", [*shared[:2], "/research/data/", *shared[2:]])):
            with self.subTest(template=filename):
                nav = re.search(rf'<nav\b[^>]*\baria-label="{label}">.*?</nav>', (ROOT / filename).read_text()).group(0)
                self.assertEqual(re.findall(r'href="([^"]+)"', nav), [*expected, linkedin, "/daily/feed.xml"])
                self.assertTrue(nav.endswith(rss), nav)

    def test_about_prints_the_publisher_profile_word_for_word(self):
        page = sp.render_method(sp.Research(self.canonical), {}, "2026-12-25")
        profile = re.search(r'<section class="method-profile".*?</section>', page, re.S).group(0)
        self.assertLess(page.index('<h1 id="about">'), page.index(profile))
        self.assertLess(page.index(profile), page.index('id="investors"'))
        self.assertIn('<h2 id="musa-ozdem">Musa Ozdem</h2>', profile)
        self.assertEqual([unescape(text) for text in re.findall(r"<p>(.*?)</p>", profile)], [
            "I build and evaluate AI systems. My current focus is agent reliability. My recent work includes coding-agent tasks, reproducible evaluation environments, and verifiers. I am interested in long-horizon reasoning, error recovery, and separating model failures from problems in the environment or grader.",
            "I am also part of an AI Neolab: an independent effort to bring mathematical and engineering talent to the design of better training and evaluation environments.",
            "My favorite frameworks to approach novel situations:",
        ])
        self.assertEqual(re.findall(r"<li>(.*?)</li>", profile), [
            "Game theory", "Bayesian reasoning", "Capability approach", "Exploration and exploitation",
            "Counterfactual analysis", "Cause prioritization", "Expected value"])
        self.assertEqual(re.findall(r'<a href="([^"]+)">([^<]+)</a>', profile),
                         [("/consulting/", "Consulting services and fees"), ("/contact/", "Contact")])

    def test_contact_leads_with_the_project_address_and_keeps_the_correction_routes(self):
        page = sp.reader_information(sp.Research(self.canonical), "2026-12-25")["contact"]
        main = re.search(r'<main id="main">\n(.*?)</main>', page, re.S).group(1)
        opening, _, corrections = main.partition("<h2>Send evidence or a correction</h2>")
        mail = r'<a\b[^>]* href="mailto:musa@sciencetostartup\.com\?subject=ScienceToStartup%20{}">musa@sciencetostartup\.com</a>'
        self.assertRegex(opening, "^<h1>Contact ScienceToStartup</h1><p>" + mail.format("project%20inquiry") + "</p>")
        self.assertTrue(opening.endswith('<p>Email Musa Ozdem with questions about a project, or see <a href="/consulting/">Consulting</a> for services and fees.</p>'), opening)
        self.assertRegex(corrections, "For a personal correction or removal request, email " + mail.format("correction") + r"\.</p>")
        for text in ("<p>Musa Ozdem publishes this guide. To correct a figure, send the link to the page,",
                     '<a href="https://github.com/tirtilaklak/sciencetostartup/issues/new/choose">public issue forms</a>',
                     "<p>We review correction requests within seven days.", "100 N Howard St PMB 10894", "100 N Howard St Ste R"):
            self.assertIn(text, corrections)
        # Seven days covers corrections only. The consulting pages give the reply time for projects.
        self.assertNotRegex(opening, r"\bdays?\b|\bhours?\b")
        description = re.search(r'<meta name="description" content="([^"]*)"', page).group(1)
        self.assertEqual(description, "Email Musa Ozdem about a project, or send a source-backed correction, a review, or a request about a public record.")

    def test_privacy_keeps_the_date_of_its_own_text(self):
        pages = sp.reader_information(sp.Research(self.canonical), "2026-12-25")
        self.assertIn('"dateModified":"2026-12-25"', pages["contact"])
        self.assertIn('"dateModified":"2026-12-04"', pages["privacy"])

    def test_directory_heading_preserves_full_names_and_recorded_aliases(self):
        company = {**self.canonical["companies"][0], "name": "A deliberately long complete company name", "aliases": ["Recorded contributor brand"]}
        html = sp.render_index(sp.Research(self.canonical), [company], {}, {}, 0, "2026-11-18")
        self.assertIn('<h3><a href="' + sp.ORIGIN + '/company/' + company["id"] + '/">' + company["name"], html)
        self.assertIn("Recorded contributor brand", html)
        self.assertIn('data-search-name="' + company["name"] + '"', html)
        self.assertNotIn(" →", html)

    def test_canonical_bytes_still_match_the_retained_identity(self):
        self.assertEqual(hashlib.sha256((ROOT / "data/canonical.json").read_bytes()).hexdigest(), "948e69229fa24a4a1e6b5eed6d9c11570568a3c05bf9512e442d19611061a061")


if __name__ == "__main__":
    unittest.main()
