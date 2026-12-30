"""Current directory additions preserve entity scope and frozen research bytes."""
import copy
import hashlib
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import tempfile
from types import SimpleNamespace
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import current_companies as cc
import static_pages as sp


def example():
    return {"schema_version": "1.0.0", "reviewed_on": "2026-11-16", "entries": [{
        "entity_id": "org.example", "name": "Example", "website": "https://example.org/", "group": "Managed AI & data services",
        "wikipedia": {"title": "Example", "article_url": "https://en.wikipedia.org/wiki/Example",
            "revision_url": "https://en.wikipedia.org/w/index.php?title=Example&oldid=123",
            "history_url": "https://en.wikipedia.org/w/index.php?title=Example&action=history",
            "page_id": 1, "revision_id": 123, "revision_timestamp": "2026-11-15T12:00:00Z", "observed_on": "2026-11-16",
            "response_sha256": "a" * 64, "content_kind": "mediawiki_revision_wikitext",
            "description": "Example is a company providing data services.", "license_url": cc.LICENSE, "change_note": cc.CHANGE_NOTE},
        "offerings": [{"label": "Data annotation", "source_indexes": [0]}],
        "sources": [{"url": "https://example.org/services", "title": "Official services", "published_on": None,
            "observed_on": "2026-11-16", "response_sha256": "b" * 64, "locator": "Data annotation section", "content_kind": "raw_http_body"},
            {"url": "https://example.org/about", "title": "Official identity", "published_on": None,
            "observed_on": "2026-11-16", "response_sha256": "c" * 64, "locator": "Company name and website", "content_kind": "raw_http_body"}]
    }]}


def context():
    return {"graph": {"entities": [{"id": "org.example", "name": "Example", "kind": "supplier", "status": "approved", "identifiers": {"website": "https://www.example.org/"}}],
        "assertions": [{"id": "claim.example", "subject_id": "org.example", "status": "approved"}]}}


def current_identity(scope="current_only"):
    return {"scope": scope, "name": "Example", "aliases": ["Example Incorporated"],
            "website": "https://example.org/", "source_indexes": [1]}


def website_update_example():
    registry, graph = example(), context()
    previous = "https://legacy.example.org/"
    graph["graph"]["entities"][0]["identifiers"]["website"] = previous
    entry = registry["entries"][0]
    entry["sources"][1]["url"] = previous + "new-official-website"
    entry["current_identity"] = {"scope": "website_update", "name": "Example", "aliases": [],
        "website": entry["website"], "previous_website": previous, "source_indexes": [0, 1]}
    return registry, graph


def parent_example():
    """DataForce is the one entry whose Wikipedia article describes its parent."""
    value, graph = example(), context()
    e, entity = value["entries"][0], graph["graph"]["entities"][0]
    e.update(entity_id="org.dataforce", name="TransPerfect / DataForce", parent_company={"name": "TransPerfect", "source_indexes": [0]})
    entity.update(id="org.dataforce", name="DataForce by TransPerfect")
    graph["graph"]["assertions"][0]["subject_id"] = "org.dataforce"
    e["wikipedia"].update(article_scope="parent_company", title="TransPerfect", article_url="https://en.wikipedia.org/wiki/TransPerfect", revision_url="https://en.wikipedia.org/w/index.php?title=TransPerfect&oldid=123", history_url="https://en.wikipedia.org/w/index.php?title=TransPerfect&action=history")
    return value, graph


def current_facts():
    return {"reviewed_on": "2026-11-18",
        "rows": [{"label": "Acquisition completed", "value": "Research & Data · reported 17 Nov 2026", "source_indexes": [0]}],
        "sources": [{"url": "https://example.org/acquisition", "title": "Acquisition announcement", "published_on": "2026-11-17",
            "observed_on": "2026-11-18", "response_sha256": "d" * 64, "locator": "Completed transaction and dateline", "content_kind": "raw_http_body"}]}


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.cards, self.current, self.text, self.meta, self.scripts = [], [], [], [], {}, []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a": self.links.append(attrs.get("href"))
        if "directory-company" in attrs.get("class", "").split(): self.cards.append(attrs)
        if "data-current-company" in attrs: self.current.append(attrs["data-current-company"])
        if tag == "meta": self.meta[attrs.get("name") or attrs.get("property")] = attrs.get("content")
        if tag == "script": self.scripts.append(attrs)

    def handle_data(self, text):
        self.text.append(text)


class CurrentCompanyValidationTests(unittest.TestCase):
    def reject(self, change, message):
        value = example()
        change(value["entries"][0])
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, message):
            cc.validate_current_companies(value, {"companies": []}, context())

    def test_validation_preserves_input_objects(self):
        value, data, graph = example(), {"companies": [{"id": "frozen"}]}, context()
        originals = copy.deepcopy((value, data, graph))
        self.assertIs(cc.validate_current_companies(value, data, graph), value)
        self.assertEqual((value, data, graph), originals)

    def test_entity_cannot_replace_core_or_unapproved_research(self):
        value = example()
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "canonical companies"):
            cc.validate_current_companies(value, {"companies": [{"id": "org.example"}]}, context())
        for change in (lambda e: e.update(entity_id="org.missing"), lambda e: e.update(name="Different Company"), lambda e: e.update(website="https://unrelated.org/")):
            self.reject(change, "existing approved|reviewed entity")
        for field, value in (("status", "candidate"), ("kind", "paper"), ("legacy_id", "example")):
            graph = context()
            graph["graph"]["entities"][0][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "existing approved"):
                cc.validate_current_companies(example(), {"companies": []}, graph)
        graph = context()
        graph["graph"]["assertions"][0]["status"] = "candidate"
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "existing approved"):
            cc.validate_current_companies(example(), {"companies": []}, graph)

    def test_wikipedia_provenance_requires_matching_pinned_article(self):
        changes = [
            ("title", "Other", "Wikipedia title"),
            ("article_url", "https://en.wikipedia.org/wiki/Other", "article URL"),
            ("article_url", "https://en.wikipedia.org.evil.example/wiki/Example", "en.wikipedia.org"),
            ("revision_url", "https://en.wikipedia.org/wiki/Example", "must pin"),
            ("revision_url", "https://en.wikipedia.org/w/index.php?title=Example&oldid=124", "must pin"),
            ("revision_url", "https://en.wikipedia.org/w/index.php?title=Other&oldid=123", "must pin"),
            ("history_url", "https://en.wikipedia.org/w/index.php?title=Other&action=history", "history URL"),
            ("page_id", True, "positive integer"),
            ("response_sha256", "a" * 63, "SHA-256"),
            ("content_kind", "search_snippet", "revision content"),
            ("license_url", "https://creativecommons.org/licenses/by/4.0/", "license"),
            ("change_note", "Excerpt unchanged.", "modification attribution"),
            ("description", "An incomplete sentence", "complete Wikipedia sentences"),
            ("description", "<script>bad</script>.", "plain text"),
        ]
        for field, value, error in changes:
            with self.subTest(field=field, value=value):
                self.reject(lambda e: e["wikipedia"].update({field: value}), error)

    def test_dates_and_sources_cannot_fabricate_review_scope(self):
        self.reject(lambda e: e["wikipedia"].update(observed_on="2026-11-17"), "after review")
        self.reject(lambda e: e["wikipedia"].update(revision_timestamp="2026-11-17T12:00:00Z"), "after observation")
        self.reject(lambda e: e["wikipedia"].update(revision_timestamp="2026-02-30T12:00:00Z"), "invalid Wikipedia")
        self.reject(lambda e: e["sources"][0].update(published_on="2026-11-17"), "after observation")
        self.reject(lambda e: e["sources"][0].update(response_sha256="madeup"), "SHA-256")
        for indexes in ([], [2], [True], [0, 0]):
            self.reject(lambda e: e["offerings"][0].update(source_indexes=indexes), "source index")
        self.reject(lambda e: e.update(sources=[]), "sources must be non-empty")

    def test_duplicates_fail_before_directory_or_search_can_double_count(self):
        value = example()
        value["entries"].append(copy.deepcopy(value["entries"][0]))
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "duplicate entity"):
            cc.validate_current_companies(value, {"companies": []}, context())

    def test_current_facts_require_validated_identity_and_independent_source_receipts(self):
        registry = example()
        registry["reviewed_on"] = "2026-11-19"
        registry["entries"][0]["current_facts"] = current_facts()
        original = copy.deepcopy(registry)
        self.assertIs(cc.validate_current_companies(registry, {"companies": []}, context()), registry)
        self.assertEqual(registry, original)
        registry["entries"][0]["entity_id"] = "org.unreviewed"
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "existing approved"):
            cc.validate_current_companies(registry, {"companies": []}, context())
        changes = [
            (lambda f: f.update(reviewed_on="2026-11-20"), "after the registry review"),
            (lambda f: f["sources"][0].update(observed_on="2026-11-19"), "after the review"),
            (lambda f: f["sources"][0].update(published_on="2026-11-19"), "after observation"),
            (lambda f: f["sources"][0].update(response_sha256="unbound"), "SHA-256"),
            (lambda f: f["sources"][0].update(locator=""), "non-empty"),
            (lambda f: f["sources"][0].update(content_kind="search_snippet"), "content_kind"),
            (lambda f: f["sources"][0].update(private_note="private"), "unsupported source fields"),
            (lambda f: f["rows"][0].update(source_indexes=[1]), "invalid reference"),
            (lambda f: f["rows"][0].update(source_indexes=[True]), "invalid reference"),
            (lambda f: f["rows"][0].update(source_indexes=[0, 0]), "repeats a reference"),
        ]
        for change, error in changes:
            with self.subTest(error=error):
                value = copy.deepcopy(original)
                change(value["entries"][0]["current_facts"])
                with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, error):
                    cc.validate_current_companies(value, {"companies": []}, context())

    def test_parent_article_requires_explicit_narrow_binding(self):
        self.reject(lambda e: e["wikipedia"].update(article_scope="parent_company"), "DataForce")
        value, graph = parent_example()
        cc.validate_current_companies(value, {"companies": []}, graph)
        rendered = Page(cc.current_company_html(value["entries"][0], value["reviewed_on"]))
        self.assertIn("Parent company: TransPerfect", " ".join(rendered.text))
        self.assertIn("DataForce by TransPerfect", rendered.text)

    def test_source_outside_the_company_site_needs_a_mapped_publisher(self):
        entry = example()["entries"][0]
        for url, name in (("https://example.org/a", "Example"), ("https://docs.example.org/a", "Example"),
                          ("https://www.sec.gov/Archives/edgar/data/1/a.htm", "U.S. Securities and Exchange Commission"),
                          ("https://raw.githubusercontent.com/huggingface/lighteval/main/LICENSE", "Hugging Face")):
            with self.subTest(url=url):
                self.assertEqual(cc.source_publisher(entry, {"url": url}), name)
        # Unknown hosts, lookalikes and other folders on a shared file host have no name.
        for url in ("https://unknown.example/a", "https://notexample.org/a", "https://example.org.evil.example/a",
                    "https://sec.gov.evil.example/a", "https://data.sec.gov/a",
                    "https://raw.githubusercontent.com/other/repository/LICENSE", "https://s201.q4cdn.com/1/files/report.pdf",
                    "https://d1f19qmytqk9eo.cloudfront.net/edgar0105/2026/01/29/1/report.htm"):
            with self.subTest(url=url):
                self.reject(lambda e: e["sources"].append({**e["sources"][0], "url": url}), "needs a publisher name")
                with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "needs a publisher name"):
                    cc.current_company_html({**entry, "sources": [{**entry["sources"][0], "url": url}]}, "2026-11-16")


class CurrentCompanyRenderingTests(unittest.TestCase):
    def test_sources_print_title_publisher_and_one_date_without_review_notes(self):
        entry = example()["entries"][0]
        entry["sources"][0].update(published_on="2026-11-14", locator="example/text.txt:L20-L31, physical PDF page 7 (printed 5): services. Raw HTTP returned 403; SHA identifies the excerpt.")
        for compact in (True, False):
            markup = cc.current_company_html(entry, "2026-11-16", compact=compact, native_sources=not compact)
            sources = markup.split('<details class="company-current-facts company-current-source-receipts">', 1)[1]
            self.assertIn('Official sources</summary><ol>'
                          '<li><a class="ext" href="https://example.org/services" rel="noopener noreferrer" target="_blank">Official services</a><p>Example · Published 14 Nov 2026 · PDF page 7</p></li>'
                          '<li><a class="ext" href="https://example.org/about" rel="noopener noreferrer" target="_blank">Official identity</a><p>Example · Checked 16 Nov 2026</p></li></ol>', sources)
            self.assertNotRegex(markup, r"SHA|[0-9a-f]{64}|text\.txt|L20|Raw|HTTP |403|Observed|receipts</summary>|Company name and website")
            self.assertEqual('id="sources" data-native-sources' in markup, not compact)
            # The licence needs the attribution and its revision link.
            for part in (entry["wikipedia"]["revision_url"].replace("&", "&amp;"), "Revision 123", "Wikipedia contributors", "CC BY-SA 4.0", cc.CHANGE_NOTE):
                self.assertIn(part, markup)
        self.assertIn("<p>Wikipedia revision of 15 Nov 2026 · Checked 16 Nov 2026</p>", markup)
        self.assertIn('<a href="/current-companies.json">Supplemental company records (JSON)</a>', markup)

    def test_parent_article_profile_is_described_by_its_own_highlighted_finding(self):
        registry, _ = parent_example()
        entry, canonical, shared = registry["entries"][0], sp.ORIGIN + "/company/org.dataforce/", "Approved public research evidence and its qualifications."
        finding = "DataForce reports annotating prompts for a customer’s “guardrail” & safety dataset."
        for highlight, expected in (('<div class="company-review-highlight"><p class="company-review-finding">' + escape(finding)
                                     + '<span class="company-review-context">Original source</span></p></div>', finding), ("", shared)):
            page = sp.document(SimpleNamespace(as_of=None, data={}), "DataForce", shared, canonical,
                               '<article><header>' + highlight + '</header><div class="company-record"></div></article>',
                               sp.page_node("WebPage", "DataForce", shared, canonical, "2026-10-28", []))
            with self.subTest(expected=expected), tempfile.TemporaryDirectory() as folder:
                target = Path(folder) / "company/org.dataforce/index.html"
                target.parent.mkdir(parents=True)
                target.write_text(page)
                cc.write_current_company_supplements(folder, registry)
                text = target.read_text()
            self.assertEqual([Page(text).meta[key] for key in ("description", "og:description", "twitter:description")], [expected] * 3)
            node = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])
            self.assertEqual(node["description"], expected)
            self.assertNotIn(entry["wikipedia"]["description"], [*Page(text).meta.values(), node["description"]])
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "unexpected markup"):
            cc.highlighted_finding('<div class="company-review-highlight"><p>Moved</p></div>')

    def test_current_fact_cards_and_profiles_keep_receipt_dates_separate(self):
        registry = example()
        registry["reviewed_on"] = "2026-11-19"
        entry = registry["entries"][0]
        entry["current_identity"] = current_identity()
        entry["current_facts"] = current_facts()
        entry["wikipedia"].update(observed_on="2026-11-12", revision_timestamp="2026-11-11T12:00:00Z")
        entry["sources"][1]["observed_on"] = "2026-11-13"
        cc.validate_current_companies(registry, {"companies": []}, {"graph": {"entities": [], "assertions": []}})
        before = copy.deepcopy(entry)
        self.assertEqual(cc.current_review_date(entry), "2026-11-18")
        self.assertEqual(cc.offering_source_dates(entry), ["2026-11-16"])
        research = SimpleNamespace(as_of="2026-10-28", data={"dataset_version": "2.5.0"})
        card = sp.render_index(research, [], {}, {}, 0, registry["reviewed_on"], current_entries=[entry], current_reviewed_on=registry["reviewed_on"])
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(cc.write_current_company_supplements(folder, registry), [{"path": cc.company_path(entry), "lastmod": "2026-11-18"}])
            profile = (Path(folder) / cc.company_path(entry).strip('/') / 'index.html').read_text()
        for markup in (card, profile):
            page = Page(markup)
            self.assertIn("Updates checked 18 Nov 2026", " ".join(page.text))
            self.assertIn("Research & Data · reported 17 Nov 2026", " ".join(page.text))
            self.assertIn("Research &amp; Data", markup)
            self.assertIn("https://example.org/acquisition", page.links)
            self.assertIn("Offering sources checked 16 Nov 2026", markup)
            self.assertNotIn("Offering sources checked 18 Nov", markup)
            self.assertNotIn("Updates checked 19 Nov", markup)
            self.assertEqual(markup.count('class="company-current-facts company-current-update-facts"'), 1)
            self.assertEqual(markup.count('class="company-current-facts company-current-source-receipts"'), 1)
        self.assertIn('"dateModified":"2026-11-18"', profile)
        self.assertIn("Wikipedia revision of 11 Nov 2026 · Checked 12 Nov 2026", profile)
        self.assertEqual(entry, before)

    def test_directory_cards_and_provenance_are_available_without_javascript(self):
        registry = example()
        registry["reviewed_on"] = "2026-11-17"
        registry["entries"][0]["sources"][0]["observed_on"] = "2026-11-15"
        research = SimpleNamespace(as_of="2026-10-28", data={"dataset_version": "2.5.0"})
        text = sp.render_index(research, [], {}, {}, 0, registry["reviewed_on"], current_entries=registry["entries"], current_reviewed_on=registry["reviewed_on"])
        page, entry = Page(text), registry["entries"][0]
        self.assertEqual([card["data-company"] for card in page.cards], ["org.example"])
        self.assertIn("Data annotation", page.cards[0]["data-search"])
        directory_text = " ".join(page.text)
        self.assertRegex(directory_text, r"1 compan(?:y|ies)")
        self.assertIn("Choose up to three of 0 historical profiles in Compare.", directory_text)
        self.assertIn("Wikipedia context and official sources for their offerings", directory_text)
        self.assertEqual(page.links.count("/current-companies.json"), 1)
        self.assertIn(sp.ORIGIN + cc.company_path(entry), page.links)
        for url in [entry["wikipedia"][key] for key in ("article_url", "revision_url", "history_url", "license_url")] + [source["url"] for source in entry["sources"]]:
            self.assertIn(url, page.links)
        self.assertIn(entry["wikipedia"]["description"], page.text)
        self.assertIn(cc.CHANGE_NOTE, " ".join(page.text))
        self.assertIn("Current directory addition · Offering sources checked 15 Nov 2026", " ".join(page.text))
        self.assertNotIn("checked 17 Nov 2026", " ".join(page.text))
        self.assertIn('<details class="company-current-facts company-current-source-receipts">', text)
        self.assertIn('<details class="company-current-context">', text)
        context_html = text.split('<details class="company-current-context">', 1)[1]
        self.assertIn(entry["wikipedia"]["description"], context_html)
        self.assertIn(cc.CHANGE_NOTE, context_html)
        self.assertNotIn(entry["wikipedia"]["description"], " ".join(Page(text.split('<details class="company-current-context">', 1)[0]).text))
        node = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S).group(1))
        self.assertEqual(node["mainEntity"]["numberOfItems"], 1)
        self.assertEqual(node["mainEntity"]["itemListElement"][0]["url"], sp.ORIGIN + cc.company_path(entry))

    def test_offering_dates_exclude_identity_and_wikipedia_and_registry_review(self):
        registry = example()
        registry["reviewed_on"] = "2026-11-18"
        entry = registry["entries"][0]
        entry["wikipedia"].update(observed_on="2026-11-12", revision_timestamp="2026-11-11T12:00:00Z")
        entry["sources"][1]["observed_on"] = "2026-11-13"
        entry["sources"].append({**entry["sources"][0], "url": "https://example.org/evaluation", "title": "Evaluation services", "observed_on": "2026-11-17"})
        entry["offerings"].append({"label": "Model evaluation", "source_indexes": [2]})
        cc.validate_current_companies(registry, {"companies": []}, context())
        original = copy.deepcopy(entry)
        self.assertEqual(cc.current_review_date(entry), "2026-11-12")
        self.assertEqual(cc.offering_source_dates(entry), ["2026-11-16", "2026-11-17"])
        rendered = cc.current_company_html(entry, registry["reviewed_on"], compact=True)
        self.assertIn("Offering sources checked 16 Nov 2026 to 17 Nov 2026", rendered)
        self.assertNotIn("checked 12 Nov", rendered)
        self.assertNotIn("checked 13 Nov", rendered)
        self.assertEqual(rendered, cc.current_company_html(entry, "2026-11-19", compact=True))
        self.assertEqual(entry, original)

    def test_profile_updates_current_metadata_and_preserves_archived_bytes(self):
        registry, research = example(), SimpleNamespace(as_of="2026-10-28", data={"dataset_version": "2.5.0"})
        registry["reviewed_on"] = "2026-11-17"
        entry = registry["entries"][0]
        canonical = sp.ORIGIN + cc.company_path(entry)
        historic = '<details id="approved-findings"><summary>Findings</summary><p>Original approved finding and qualification.</p></details>'
        original = sp.document(research, "Example", "Original description.", canonical, '<article class="company-dossier"><header></header><div class="company-record">' + historic + '</div></article>', sp.page_node("WebPage", "Example", "Original description.", canonical, "2026-10-28", []))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            target = root / cc.company_path(entry).strip('/') / "index.html"
            target.parent.mkdir(parents=True)
            target.write_text(original)
            archive = root / 'research/editions/2026-11-12/index.html'
            archive.parent.mkdir(parents=True)
            archive.write_bytes(original.encode())
            frozen = hashlib.sha256(archive.read_bytes()).hexdigest()
            self.assertEqual(cc.write_current_company_supplements(root, registry), [{"path": cc.company_path(entry), "lastmod": "2026-11-16"}])
            text = target.read_text()
            page = Page(text)
            self.assertEqual(page.current, [entry["entity_id"]])
            self.assertIn(historic, text)
            self.assertIn(entry["wikipedia"]["description"], page.text)
            for key in ("description", "og:description", "twitter:description"):
                self.assertEqual(page.meta[key], entry["wikipedia"]["description"])
            self.assertIn('"dateModified":"2026-11-16"', text)
            self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(), frozen)
            self.assertEqual(page.scripts, [{"type": "application/ld+json"}, {"src": "/native-details.js", "defer": None},
                                            {"src": "/guide-search-shell.js", "defer": None}])
            with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "already written"):
                cc.write_current_company_supplements(root, registry)
            # A later fact review also applies to an existing research profile.
            registry["reviewed_on"] = "2026-11-19"
            entry["current_facts"] = current_facts()
            cc.validate_current_companies(registry, {"companies": []}, context())
            target.write_text(original)
            self.assertEqual(cc.write_current_company_supplements(root, registry), [{"path": cc.company_path(entry), "lastmod": "2026-11-18"}])
            updated = target.read_text()
            self.assertIn('"dateModified":"2026-11-18"', updated)
            self.assertIn("Updates checked 18 Nov 2026", updated)
            self.assertIn("Offering sources checked 16 Nov 2026", updated)
            self.assertIn(historic, updated)
            self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(), frozen)

    def test_search_uses_one_stable_profile_result_and_preserves_non_wikipedia_copy(self):
        registry = example()
        existing = [{"url": "/research/", "title": "Research", "summary": "Frozen"}, {"url": "/company/org.example/", "title": "Example", "summary": "Old"}]
        original = copy.deepcopy(existing)
        result = cc.search_entries(existing, registry["entries"])
        self.assertEqual(existing, original)
        self.assertEqual(len(result), len(existing))
        self.assertEqual(sum(row["url"] == "/company/org.example/" for row in result), 1)
        self.assertEqual(result[1]["summary"], existing[1]["summary"])
        self.assertEqual(result[1]["kind"], "company")
        self.assertNotIn(registry["entries"][0]["wikipedia"]["description"], json.dumps(result))
        self.assertIn("Data annotation", result[1]["keywords"])
        self.assertEqual(result[0], existing[0])
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "existing research search result"):
            cc.search_entries(existing[:1], registry["entries"])


class ResearchProfileDirectoryTests(unittest.TestCase):
    profiles = [
        {"id": "org.library_one", "name": "Library One / First", "aliases": ["One & Co."], "approved": 1, "finding": "Describes a “trial” on sample data & a review."},
        {"id": "org.library_two", "name": "Library Two", "aliases": [], "approved": 5, "finding": ""},
    ]

    def directory(self, profiles):
        entry = example()["entries"][0]
        return sp.render_index(SimpleNamespace(as_of="2026-10-28", data={"dataset_version": "2.5.0"}), [], {}, {}, 0, "2026-11-17",
                               current_entries=[entry], current_reviewed_on="2026-11-17", research_profiles=profiles)

    def test_research_profiles_follow_the_business_groups_under_their_own_heading(self):
        text = self.directory(self.profiles)
        page = Page(text)
        self.assertEqual([card["data-company"] for card in page.cards], ["org.example", "org.library_one", "org.library_two"])
        self.assertEqual(page.cards[1]["data-search-name"], "Library One / First")
        self.assertEqual(json.loads(page.cards[1]["data-search-aliases"]), ["One & Co."])
        self.assertEqual(page.cards[1]["data-search"], "Library One / First Describes a “trial” on sample data & a review. One & Co.")
        section = text.split('<section class="directory-section" data-group="research-library">', 1)[1].split("</section>", 1)[0]
        self.assertTrue(section.startswith('<div class="directory-section-heading"><h2 id="research-library" tabindex="-1">Companies with research findings only</h2><span>2 companies</span></div>'
                                           '<p class="directory-section-note">These profiles list approved research findings. They have no company description.</p>'))
        self.assertIn('<p class="directory-company-summary">Describes a “trial” on sample data &amp; a review.</p><div class="directory-company-evidence"><p class="company-research-snapshot">1 approved finding</p></div></li>', section)
        # A profile without a finding in words shows its name and count only.
        self.assertTrue(section.endswith('</a></h3></div><div class="directory-company-evidence"><p class="company-research-snapshot">5 approved findings</p></div></li></ul>'))
        self.assertEqual(section.count("directory-company-summary"), 1)
        self.assertNotIn("Compare", section)
        for row in self.profiles:
            self.assertIn(f'{sp.ORIGIN}/company/{row["id"]}/', page.links)
        self.assertIn('<option value="research-library">Companies with research findings only</option></select>', text)
        self.assertIn('<li><a href="#research-library">Companies with research findings only <span>2</span></a></li></ul></nav>', text)

    def test_directory_counts_include_research_profiles(self):
        text = self.directory(self.profiles)
        self.assertIn('id="company-count" role="status" aria-live="polite">3 companies</p>', text)
        self.assertIn("<title>AI data companies: 3 sourced profiles · ScienceToStartup</title>", text)
        self.assertEqual(Page(text).meta["description"], "Profiles of 3 AI data companies, 1 of them grouped by what they sell. Each figure links to its source and shows when we checked or recorded it.")
        self.assertIn("<p>1 business groups", text)
        items = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])["mainEntity"]
        self.assertEqual(items["numberOfItems"], 3)
        self.assertEqual([(row["position"], row["name"]) for row in items["itemListElement"]], [(1, "Example"), (2, "Library One / First"), (3, "Library Two")])
        self.assertIn("Firms not yet listed in this directory include Uber AI Solutions.", text)
        listed = self.directory([{**self.profiles[0], "name": "Uber AI Solutions / Example brand"}])
        self.assertNotIn("Firms not yet listed", listed)

    def test_directory_without_research_context_keeps_its_groups_and_wording(self):
        text = self.directory(None)
        self.assertNotIn("research-library", text)
        self.assertEqual(Page(text).meta["description"], "Profiles of 1 AI data companies, grouped by what they sell. Each figure links to its source and shows when we checked or recorded it.")


class CurrentOnlyCompanyTests(unittest.TestCase):
    def test_current_website_update_preserves_the_reviewed_research_identity(self):
        registry, graph = website_update_example()
        before = copy.deepcopy((registry, graph))
        cc.validate_current_companies(registry, {"companies": []}, graph)
        self.assertEqual((registry, graph), before)
        self.assertEqual(graph["graph"]["entities"][0]["identifiers"]["website"], "https://legacy.example.org/")
        self.assertEqual(registry["entries"][0]["website"], "https://example.org/")

    def test_current_website_update_requires_both_domains_and_the_same_approved_identity(self):
        for case in ("missing_previous", "wrong_previous", "unchanged_host", "missing_new_source",
                     "missing_previous_source", "unrelated_name", "unrelated_alias", "unapproved", "no_recorded_site"):
            with self.subTest(case=case):
                registry, graph = website_update_example()
                entry, entity = registry["entries"][0], graph["graph"]["entities"][0]
                identity = entry["current_identity"]
                if case == "missing_previous": del identity["previous_website"]
                elif case == "wrong_previous": identity["previous_website"] = "https://other.example.org/"
                elif case == "unchanged_host": entity["identifiers"]["website"] = identity["previous_website"] = entry["website"]
                elif case == "missing_new_source": identity["source_indexes"] = [1]
                elif case == "missing_previous_source": identity["source_indexes"] = [0]
                elif case == "unrelated_name": identity["name"] = "Unrelated"
                elif case == "unrelated_alias": identity["aliases"] = ["Unrelated"]
                elif case == "unapproved": entity["status"] = "candidate"
                elif case == "no_recorded_site": entity["identifiers"] = {}
                with self.assertRaises(cc.CurrentCompaniesValidationError):
                    cc.validate_current_companies(registry, {"companies": []}, graph)

    def test_source_bound_current_identity_does_not_add_research_entities(self):
        registry, graph = example(), {"graph": {"entities": [], "assertions": []}}
        registry["entries"][0]["current_identity"] = current_identity()
        originals = copy.deepcopy((registry, graph))
        cc.validate_current_companies(registry, {"companies": []}, graph)
        self.assertEqual((registry, graph), originals)

    def test_current_identity_cannot_bypass_approved_entities_or_known_domains(self):
        registry = example()
        registry["entries"][0]["current_identity"] = current_identity("website_supplement")
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "cannot override"):
            cc.validate_current_companies(registry, {"companies": []}, context())
        graph = context()
        graph["graph"]["entities"][0].update(status="candidate", identifiers={})
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "existing approved"):
            cc.validate_current_companies(registry, {"companies": []}, graph)

    def test_current_identity_rejects_unsupported_scope_unbound_source_and_duplicates(self):
        registry, graph = example(), {"graph": {"entities": [], "assertions": []}}
        entry = registry["entries"][0]
        entry["current_identity"] = current_identity()
        entry["current_identity"]["scope"] = "approved_research"
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "explicit current identity scope"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        entry["current_identity"] = current_identity()
        entry["current_identity"]["source_indexes"] = [2]
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "source index"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        entry["current_identity"] = current_identity()
        entry["sources"][1]["url"] = "https://unrelated.org/about"
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "official identity source"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        entry["sources"][1]["url"] = "https://example.org/about"
        graph["graph"]["entities"] = [{"id": "org.other", "name": "Example", "kind": "supplier"}]
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "duplicates an existing organization"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        entry["name"] = entry["current_identity"]["name"] = "Example / New Brand"
        entry["current_identity"]["aliases"] = []
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "duplicates an existing organization"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        graph["graph"]["entities"] = []
        entry["name"] = entry["current_identity"]["name"] = "Example"
        entry["current_identity"]["aliases"] = ["New Brand"]
        duplicate = copy.deepcopy(entry)
        duplicate["entity_id"] = "org.duplicate"
        duplicate["wikipedia"].update(page_id=2)
        duplicate["name"] = duplicate["current_identity"]["name"] = "New Brand"
        duplicate["current_identity"]["aliases"] = ["Example"]
        registry["entries"].append(duplicate)
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "duplicates an existing organization"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        entry["current_identity"].update(name="Primary Brand", aliases=["Example"])
        duplicate["name"] = "Primary Brand"
        duplicate["current_identity"].update(name="Primary Brand", aliases=[])
        duplicate["wikipedia"].update(title="Primary Brand", article_url="https://en.wikipedia.org/wiki/Primary_Brand",
            revision_url="https://en.wikipedia.org/w/index.php?title=Primary_Brand&oldid=123",
            history_url="https://en.wikipedia.org/w/index.php?title=Primary_Brand&action=history")
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "duplicates an existing organization"):
            cc.validate_current_companies(registry, {"companies": []}, graph)

    def test_website_supplement_fills_only_the_missing_approved_organization_binding(self):
        registry, graph = example(), context()
        graph["graph"]["entities"][0]["identifiers"] = {}
        registry["entries"][0]["current_identity"] = current_identity("website_supplement")
        registry["entries"][0]["current_identity"]["aliases"] = []
        cc.validate_current_companies(registry, {"companies": []}, graph)
        registry["entries"][0]["current_identity"]["aliases"] = ["Unrelated"]
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "unrelated aliases"):
            cc.validate_current_companies(registry, {"companies": []}, graph)
        registry["entries"][0]["current_identity"]["aliases"] = []
        registry["entries"][0]["current_identity"]["name"] = "Unrelated"
        with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "supplement must match"):
            cc.validate_current_companies(registry, {"companies": []}, graph)

    def test_current_only_search_has_one_native_result_and_no_unattributed_wikipedia_copy(self):
        registry = example()
        entry = registry["entries"][0]
        entry["current_identity"] = current_identity()
        existing = [{"url": "/research/", "title": "Research", "summary": "Frozen"}]
        result = cc.search_entries(existing, registry["entries"])
        self.assertEqual(len(result), 2)
        self.assertEqual(result[-1]["url"], cc.company_path(entry))
        self.assertEqual(result[-1]["summary"], "Data annotation")
        self.assertNotIn(entry["wikipedia"]["description"], json.dumps(result))
        repeated = cc.search_entries(result, registry["entries"])
        self.assertEqual(sum(row["url"] == cc.company_path(entry) for row in repeated), 1)
        self.assertEqual(repeated[-1]["summary"], "Data annotation")

    def test_current_only_profile_is_attributed_and_cannot_overwrite_an_existing_page(self):
        registry = example()
        registry["reviewed_on"] = "2026-11-17"
        entry = registry["entries"][0]
        entry["current_identity"] = current_identity()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertEqual(cc.write_current_company_supplements(root, registry), [{"path": cc.company_path(entry), "lastmod": "2026-11-16"}])
            target = root / cc.company_path(entry).strip('/') / 'index.html'
            text = target.read_text()
            page = Page(text)
            self.assertEqual(page.current, [entry["entity_id"]])
            self.assertIn('Current company profile', text)
            self.assertIn(entry["wikipedia"]["description"], page.text)
            self.assertIn(entry["wikipedia"]["license_url"], page.links)
            node = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])
            self.assertEqual(node["@type"], "WebPage")
            self.assertEqual(node["mainEntity"], {"@type": "Organization", "name": "Example", "url": entry["website"]})
            self.assertEqual(node["name"], "Example · Managed AI & data services · ScienceToStartup")
            self.assertEqual(node["description"], entry["wikipedia"]["description"])
            self.assertIn('"dateModified":"2026-11-16"', text)
            self.assertIn("Current directory addition · Offering sources checked 16 Nov 2026", " ".join(page.text))
            self.assertNotIn('Research compiled', text)
            with self.assertRaisesRegex(cc.CurrentCompaniesValidationError, "overwrite an existing page"):
                cc.write_current_company_supplements(root, registry)


class ActualCurrentCompanySourceTests(unittest.TestCase):
    entries = json.loads((ROOT / "data/current-companies.json").read_text())["entries"]

    def test_reused_terms_url_does_not_apply_a_historical_schedule_to_a_later_version(self):
        old = {"url": "https://deploy.com/terms-of-use", "locator": "Schedule A, Schedule of Services"}
        new = {"url": old["url"], "locator": "December 14, 2026 revision, introduction and AI service definitions"}
        self.assertEqual(cc.source_place(old), "Schedule A, Schedule of Services")
        self.assertEqual(cc.source_place(new), "")

    def test_current_only_metadata_keeps_complete_wikipedia_sentences_and_visible_offering_conditions(self):
        entries = [e for e in self.entries if e.get("current_identity", {}).get("scope") == "current_only"]
        self.assertTrue(entries)
        with tempfile.TemporaryDirectory() as folder:
            cc.write_current_company_supplements(folder, {"entries": entries})
            for entry in entries:
                with self.subTest(company=entry["entity_id"]):
                    text = (Path(folder) / cc.company_path(entry).strip("/") / "index.html").read_text()
                    title = unescape(re.search(r"<title>(.*?)</title>", text)[1])
                    self.assertIn(entry["name"] + " · " + entry["group"], title)
                    self.assertLessEqual(len(title), sp.TITLE_LIMIT)
                    meta = Page(text).meta
                    node = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])
                    self.assertEqual(node["@type"], "WebPage")
                    self.assertEqual(node["url"], sp.ORIGIN + cc.company_path(entry))
                    self.assertEqual({node["name"], meta["og:title"], meta["twitter:title"]}, {title})
                    description = node["description"]
                    self.assertEqual(description, entry["wikipedia"]["description"])
                    self.assertLessEqual(len(description), 1800)
                    visible = " ".join(Page(text).text)
                    self.assertIn(entry["offerings"][0]["label"], visible)
                    for key in ("description", "og:description", "twitter:description"):
                        self.assertEqual(meta[key], description)

    def test_publisher_table_covers_the_registry_without_unused_rows(self):
        outside, used = {}, set()
        for entry in self.entries:
            for source in entry["sources"]:
                name, host, site = cc.source_publisher(entry, source), cc._host(source["url"]), cc._host(entry["website"])
                if host == site or host.endswith("." + site):
                    self.assertEqual(name, entry["name"])
                    continue
                used.update(row for row in cc.SOURCE_PUBLISHERS if (host + urlsplit(source["url"]).path).startswith(row))
                outside.setdefault(entry["entity_id"], []).append(name)
        self.assertEqual(used, set(cc.SOURCE_PUBLISHERS))
        self.assertEqual(outside, {
            "org.hive": ["Deploy / Hive"] * 2, "org.v7": ["V7 / Darwin"], "org.upwork": ["Lifted, an Upwork Company"] * 4,
            "org.concentrix": ["U.S. Securities and Exchange Commission"], "org.cognizant": ["U.S. Securities and Exchange Commission"],
            "org.zensar_technologies": ["National Stock Exchange of India"], "org.tech_mahindra": ["Tech Mahindra"],
            "org.wns": ["Capgemini", "Government of Jersey"], "org.iqvia": ["IQVIA"], "org.sopra_steria": ["Amazon Web Services"] * 2,
            "org.luxoft": ["DXC Technology"], "org.amazon": ["Amazon Web Services", "Amazon Web Services", "U.S. Securities and Exchange Commission"],
            "org.mphasis": ["Amazon Web Services"], "org.fujitsu": ["Fujitsu"], "org.hitachi": ["Hitachi"] * 2,
            "org.databricks": ["U.S. Securities and Exchange Commission"], "org.google": ["Google"] * 4, "org.tencent": ["Tencent Cloud"] * 2,
            "org.servicenow": ["ServiceNow"], "org.hugging_face": ["Hugging Face", "NVIDIA"],
            "org.guidepoint": ["UK Cabinet Office / Find a Tender"], "org.dynatrace": ["Arize AI"],
            "org.clickhouse": ["House of Representatives of the Netherlands", "Langfuse", "Langfuse"],
            "org.splunk": ["Cisco", "Cisco"], "org.atos": ["Atos"], "org.telus_digital": ["TELUS Digital"],
            "org.nagarro": ["Persistent Systems"],
            "org.nice": ["NiCE Cognigy"] * 2,
            "org.soundhound_ai": ["LivePerson (SoundHound AI)"] * 4 + ["U.S. Securities and Exchange Commission", "LivePerson (SoundHound AI)"],
        })

    def test_places_come_from_the_recorded_locators(self):
        places = {(entry["entity_id"], index): cc.source_place(source) for entry in self.entries
                  for index, source in enumerate(entry["sources"]) if cc.source_place(source)}
        self.assertEqual(places, {
            ("org.hive", 0): "Schedule A, Schedule of Services", ("org.teleperformance", 4): "PDF page 325", ("org.tech_mahindra", 4): "PDF page 451",
            ("org.hcltech", 5): "PDF page 2", ("org.capgemini", 1): "PDF page 3", ("org.capgemini", 3): "PDF page 1", ("org.iqvia", 3): "PDF page 1",
            ("org.sopra_steria", 4): "PDF page 1", ("org.accenture", 2): "Note 12, Segment Reporting; Item 2, Overview", ("org.persistent_systems", 2): "PDF page 12",
            ("org.nvidia", 2): "Sections 14.1 and 15", ("org.amazon", 3): "Part I, Item 1, Business", ("org.coforge", 3): "PDF page 7", ("org.ibm", 2): "PDF page 8",
            ("org.hitachi", 0): "PDF page 1", ("org.oracle", 1): "PDF page 2", ("org.tencent", 3): "General information note",
            ("org.servicenow", 1): "Cover page and Business section", ("org.palantir", 2): "PDF page 1", ("org.palantir", 3): "Cover page and Business section",
            ("org.clickhouse", 2): "PDF page 121", ("org.ltm", 0): "PDF page 1",
            ("org.nice", 5): "PDF page 27",
        })
        locators = {}
        for entry in self.entries:
            for source in entry["sources"]:
                locators.setdefault(source["url"], []).append(source["locator"])
        phrases = {"Sections 14.1 and 15": ("section 14.1", "section 15"), "Cover page and Business section": ("cover text", "Business text")}
        for url, part in cc.SOURCE_PARTS.items():
            self.assertTrue(any(all(phrase in locator for phrase in phrases.get(part, (part,)))
                                for locator in locators[url]), (url, part))

    def test_no_company_prints_review_notes(self):
        notes = r"SHA|[0-9a-f]{40}|text\.txt|\bL ?[0-9]{1,5}\b|\blines? ?[0-9]|\btext [0-9]|HTTP [0-9]{3}|web-tool|[Rr]etained|[Rr]aw (?:HTTP|HTML|request|response|page|filing)|Observed|receipts?</"
        for entry in self.entries:
            for compact in (True, False):
                with self.subTest(company=entry["entity_id"], compact=compact):
                    self.assertNotRegex(cc.current_company_html(entry, None, compact=compact, native_sources=True), notes)


class ActualCurrentCompanyRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "data/current-companies.json"
        if not path.exists():
            raise unittest.SkipTest("No optional current company registry is selected")
        from research_report import build_context
        cls.context = build_context(ROOT)
        cls.data = json.loads((ROOT / "data/canonical.json").read_text())
        cls.registry = json.loads(path.read_text())

    def test_actual_registry_is_valid_and_preserves_frozen_inputs(self):
        before = copy.deepcopy((self.registry, self.context["graph"], self.data))
        cc.validate_current_companies(self.registry, self.data, self.context)
        self.assertEqual((self.registry, self.context["graph"], self.data), before)
        self.assertEqual(len(self.data["companies"]), 39)
        self.assertEqual(self.data["dataset_version"], "2.5.0")

    def test_actual_current_cards_keep_every_source_license_and_exact_sentence(self):
        research = sp.Research(self.data, {})
        editorial = {e["company_id"]: e for e in json.loads((ROOT / 'data/editorial.json').read_text())["entries"]}
        text = sp.render_index(research, self.data["companies"], editorial, sp.read_js_object(ROOT / "web/editorial.js", "GROUP_LABELS"), 0, self.registry["reviewed_on"], current_entries=self.registry["entries"], current_reviewed_on=self.registry["reviewed_on"],
                               research_profiles=cc.research_profiles(self.context, self.registry))
        page = Page(text)
        self.assertEqual(len(page.cards), 39 + len(self.registry["entries"]) + 35)
        self.assertEqual(set(page.current), {e["entity_id"] for e in self.registry["entries"]})
        for entry in self.registry["entries"]:
            self.assertIn(entry["wikipedia"]["description"], page.text)
            self.assertIn(entry["wikipedia"]["change_note"], " ".join(page.text))
            for source in entry["sources"]:
                self.assertIn(source["url"], page.links)
                self.assertIn(source["title"], page.text)
                day = "Published " + sp.format_date(source["published_on"]) if source["published_on"] else "Checked " + sp.format_date(source["observed_on"])
                place = cc.source_place(source)
                self.assertIn(f'{cc.source_publisher(entry, source)} · {day}' + (f' · {place}' if place else ''), page.text)
            for key in ("article_url", "revision_url", "history_url", "license_url"):
                self.assertIn(entry["wikipedia"][key], page.links)

    def test_directory_lists_every_other_research_profile_with_its_own_finding(self):
        import research_pages
        rows = cc.research_profiles(self.context, self.registry)
        added = {entry["entity_id"] for entry in self.registry["entries"]}
        published = {entity["id"]: entity for entity in self.context["graph"]["entities"] if research_pages._new_company(self.context, entity)}
        self.assertEqual({row["id"] for row in rows}, published.keys() - added)
        self.assertEqual(len(rows), 35)
        self.assertEqual([row["name"] for row in rows], sorted((row["name"] for row in rows), key=sp.locale_key))
        unhighlighted = []
        for row in rows:
            with self.subTest(company=row["id"]):
                profile = research_pages._detail(self.context, published[row["id"]])
                self.assertIn(f'<p class="company-research-snapshot">{row["approved"]} approved findings · ', profile)
                highlighted = cc.highlighted_finding(profile)
                if highlighted:
                    self.assertEqual(row["finding"], highlighted)
                else:
                    unhighlighted.append(row["name"])
                    self.assertIn(sp.escape(row["finding"][1:]), re.sub(r"<[^>]+>", "", profile))
                    self.assertIn(row["finding"][1:60], research_pages._record_description(self.context, published[row["id"]]))
                self.assertNotIn("description", published[row["id"]])
                self.assertFalse([alias for alias in row["aliases"] if "(" in alias or alias == row["name"]])
        self.assertEqual(unhighlighted,
                         ["Clickworker", "DataPure", "Datatang", "FutureBeeAI", "Globose Technology Solutions", "HabileData", "Nexdata", "SunTec.AI", "TagX", "Trupp Global"])
        # A profile enters and leaves the list with its record; no second list needs an edit.
        without_one = {**self.context, "graph": {**self.context["graph"], "entities": [row for row in self.context["graph"]["entities"] if row["id"] != "org.superannotate"]}}
        self.assertEqual({row["id"] for row in rows} - {row["id"] for row in cc.research_profiles(without_one, self.registry)}, {"org.superannotate"})

    def test_dataforce_profile_has_its_own_finding_for_a_description(self):
        import research_pages
        entity = next(row for row in self.context["graph"]["entities"] if row["id"] == "org.dataforce")
        page = research_pages._detail(self.context, entity)
        self.assertEqual(sp.truncate(cc.highlighted_finding(page)),
                         "DataForce reports generating scenarios and annotating safe/unsafe prompts for IBM’s Granite Guardian 3.0 dataset work.")


if __name__ == "__main__":
    unittest.main()
