"""Check every document link against the checked-in public artifact."""
from collections import defaultdict
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import unittest
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://sciencetostartup.com"
HOSTS = {"sciencetostartup.com", "www.sciencetostartup.com"}

# The app resolves these route families after loading; browser QA exercises their destinations.
EXPLORE_ROUTES = {
    "about", "business-health", "companies", "company", "compare", "corrections",
    "coverage", "downloads", "labels", "market", "method", "venture", "work",
}
HTML_LINK_FIELDS = {"a": "href", "area": "href", "link": "href", "form": "action"}
XML_LINK_TAGS = {"comments", "enclosure", "link", "loc"}
# These three pages have a separate origin handler and no static file here.
# Recognize only their canonical URLs in the dedicated study sitemap.
STUDY_URLS = {
    ORIGIN + "/research/when-the-pass-count-holds/" + suffix
    for suffix in ("", "data/", "demo/")
}
OBSERVATORY = "observatory/index.html"
OBSERVATORY_STUDIES = {
    "when-the-pass-count-holds", "sre-incident-diagnosis", "recursive-self-improvement",
    "scientific-discovery", "computer-use", "multimodal-agents",
    "economically-valuable-knowledge-work", "multi-agent-calibration",
}


class Document(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.feed(body)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        href = attrs.get(HTML_LINK_FIELDS.get(tag))
        if href and href.strip():
            self.links.add(href.strip())


class ObservatoryDocument(Document):
    """Recognize the independently hosted study and replay only on their own card."""
    def __init__(self, body):
        self.cards = []
        self.card = self.anchor = None
        self.heading = False
        super().__init__(body)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "article" and "data-study" in attributes:
            self.card = {"id": attributes["data-study"], "title": "", "links": []}
            self.cards.append(self.card)
        if self.card is not None and tag == "h3":
            self.heading = True
        if self.card is not None and tag == "a":
            href = attributes.get("href")
            self.anchor = ["", href]
            self.card["links"].append(self.anchor)
            slug = self.card["id"]
            if slug in OBSERVATORY_STUDIES:
                root = f"{ORIGIN}/research/{slug}/"
                if href in (root, root + "demo/"):
                    attrs = [(k, v) for k, v in attrs if k != "href"]
        super().handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self.card is not None and self.heading:
            self.card["title"] += data
        if self.anchor is not None:
            self.anchor[0] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self.anchor = None
        elif tag == "h3":
            self.heading = False
        elif tag == "article":
            self.card = None


def xml_links(body):
    for link in ElementTree.fromstring(body).iter():
        if link.tag.rsplit("}", 1)[-1] in XML_LINK_TAGS:
            href = link.get("href") or link.get("url") or link.text
            if href and href.strip():
                yield href.strip()


def document_path(asset):
    if asset == "index.html" or asset.endswith("/index.html"):
        return "/" + asset.removesuffix("index.html")
    return "/" + asset


def served_asset(path, assets):
    name = unquote(path or "/").lstrip("/")
    directory_index = (name.rstrip("/") + "/" if name else "") + "index.html"
    # Cloudflare's auto-trailing-slash routing also resolves a sibling .html.
    return next((asset for asset in (name, directory_index, name.rstrip("/") + ".html")
                 if asset in assets), None)


def unresolved_links(dist):
    payload = json.loads((dist / "manifest.json").read_text(encoding="utf-8"))
    assets = set(payload["sha256"]) | {"manifest.json"}
    documents = {}
    destinations = defaultdict(set)
    for asset in sorted(assets):
        if asset.endswith(".html"):
            parser = ObservatoryDocument if asset == OBSERVATORY else Document
            page = parser((dist / asset).read_text(encoding="utf-8"))
            documents[asset] = page.ids
            links = page.links
        elif asset.endswith(".xml"):
            links = xml_links((dist / asset).read_bytes())
        else:
            continue
        source = ORIGIN + document_path(asset)
        for href in links:
            # The course library is served by a separate Worker on this host.
            if asset.endswith(".html") and href in ("/courses/", ORIGIN + "/courses/"):
                continue
            if asset == "sitemap-studies.xml" and href in STUDY_URLS:
                continue
            target = urlsplit(urljoin(source, href))
            if target.scheme in {"http", "https"} and target.hostname in HOSTS:
                destinations[(target.path, target.fragment)].add(asset)

    for (path, fragment), sources in sorted(destinations.items()):
        name = served_asset(path, assets)
        fragment = unquote(fragment).partition(":~:")[0]
        if name is None:
            reason = "missing document or download"
        elif not fragment or fragment == "top" or name not in documents or fragment in documents[name]:
            continue
        elif name == "explore/index.html" and fragment.partition("?")[0].partition("/")[0] in EXPLORE_ROUTES:
            # This is a recognized client route, not a static HTML ID.
            continue
        else:
            reason = "missing fragment"
        address = path + ("#" + fragment if fragment else "")
        yield f"{reason}: {address} (linked from {', '.join(sorted(sources)[:3])})"


class InternalLinksTests(unittest.TestCase):
    def test_observatory_cards_match_the_independent_research_index(self):
        dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        index = json.loads((ROOT / "web/research-search.json").read_text(encoding="utf-8"))
        studies = json.loads((dist / "observatory/feed.json").read_text(encoding="utf-8"))["studies"]
        cards = ObservatoryDocument((dist / OBSERVATORY).read_text(encoding="utf-8")).cards
        self.assertCountEqual([s["id"] for s in studies], OBSERVATORY_STUDIES)
        self.assertCountEqual([c["id"] for c in cards], OBSERVATORY_STUDIES)
        for study in studies:
            slug = study["id"]
            with self.subTest(study=slug):
                path = f"/research/{slug}/"
                matches = [entry for entry in index if entry["href"] == path]
                self.assertEqual(len(matches), 1)
                entry = matches[0]
                self.assertEqual((entry["group"], entry["id"]), ("research", path))
                root = ORIGIN + path
                doi = "https://doi.org/" + entry["identifiers"][0]
                self.assertEqual((study["url"], study["review"], study["doi"], study["title"]),
                                 (root, root + "demo/", doi, entry["name"]))
                card = next(c for c in cards if c["id"] == slug)
                self.assertEqual(card["title"], entry["name"])
                self.assertCountEqual(card["links"], [
                    ["Study", root], ["Replay", root + "demo/"], ["DOI", doi],
                    ["Code", study["code"]], ["Dataset", study["data"]],
                ])

    def test_observatory_study_routes_are_scoped_to_their_card(self):
        root = ORIGIN + "/research/computer-use/"
        def card(href, slug="computer-use"):
            return f'<article data-study="{slug}"><a href="{href}">Study</a></article>'
        for href in (root, root + "demo/"):
            self.assertEqual(ObservatoryDocument(card(href)).links, set())
            self.assertEqual(Document(card(href)).links, {href})
            self.assertEqual(ObservatoryDocument(card(href, "scientific-discovery")).links, {href})
            self.assertEqual(ObservatoryDocument(f'<a href="{href}">Study</a>').links, {href})
        for href in (root + "demo", root + "data/", root + "typo/", root + "#unknown",
                     root + "?x=1", root.replace("https:", "http:"), root.removeprefix(ORIGIN)):
            self.assertEqual(ObservatoryDocument(card(href)).links, {href})
        unknown = ORIGIN + "/research/unknown/"
        self.assertEqual(ObservatoryDocument(card(unknown, "unknown")).links, {unknown})

    def test_only_the_exact_separately_served_course_library_is_allowed(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            dist = Path(tmp)
            (dist / "manifest.json").write_text(json.dumps({"sha256": {"index.html": "", "sitemap.xml": ""}}))
            (dist / "sitemap.xml").write_text("<urlset/>")
            for href in ("/courses/", ORIGIN + "/courses/", "/courses", "/courses/typo/", "/courses/#missing",
                         "/courses/?x=1", "http://sciencetostartup.com/courses/"):
                with self.subTest(href=href):
                    (dist / "index.html").write_text(f'<a href="{href}">Courses</a>')
                    self.assertEqual(len(list(unresolved_links(dist))), int(href not in ("/courses/", ORIGIN + "/courses/")))
            (dist / "index.html").write_text("")
            (dist / "sitemap.xml").write_text(f"<urlset><url><loc>{ORIGIN}/courses/</loc></url></urlset>")
            self.assertEqual(len(list(unresolved_links(dist))), 1)

    def test_only_canonical_study_sitemap_entries_are_separately_hosted(self):
        import tempfile
        root = ORIGIN + "/research/when-the-pass-count-holds/"
        with tempfile.TemporaryDirectory() as tmp:
            dist = Path(tmp)
            (dist / "manifest.json").write_text(json.dumps({"sha256": {"sitemap-studies.xml": "", "sitemap.xml": ""}}))
            def listing(name, urls):
                (dist / name).write_text("<urlset>" + "".join(f"<url><loc>{url}</loc></url>" for url in urls) + "</urlset>")
            listing("sitemap.xml", [])
            listing("sitemap-studies.xml", [root, root + "demo/", root + "data/"])
            self.assertEqual(list(unresolved_links(dist)), [])
            for url in (root + "data", root + "typo/", root + "#unknown", root + "?x=1", root.replace("https:", "http:")):
                with self.subTest(url=url):
                    listing("sitemap-studies.xml", [url])
                    self.assertEqual(len(list(unresolved_links(dist))), 1)
            listing("sitemap-studies.xml", [root])
            listing("sitemap.xml", [root])
            self.assertEqual(len(list(unresolved_links(dist))), 1)

    def test_delivered_links_reach_existing_paths_and_static_fragments(self):
        dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        errors = list(unresolved_links(dist))
        self.assertFalse(errors, f"{len(errors)} unresolved links:\n" + "\n".join(errors[:30]))


if __name__ == "__main__":
    unittest.main()
