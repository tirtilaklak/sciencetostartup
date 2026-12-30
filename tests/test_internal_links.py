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
            page = Document((dist / asset).read_text(encoding="utf-8"))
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
