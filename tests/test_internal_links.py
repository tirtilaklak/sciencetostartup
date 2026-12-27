"""Check every document link against the checked-in public artifact."""
from collections import defaultdict
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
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


# These exact destinations are served separately. Only anchors inside this topic
# on the research hub may point outside the static manifest. The title and
# abstract both link to the landing page. No aliases, fragments or extra files.
SRE_ID = "sre-incident-diagnosis"
SRE_ROOT = ORIGIN + "/research/" + SRE_ID + "/"
SRE_LINKS = tuple(SRE_ROOT + suffix for suffix in (
    "", "", "paper.pdf", "paper.md", "citation.bib", "demo/", "dataset.jsonld",
))


class Document(HTMLParser):
    def __init__(self, body, *, research_hub=False):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.research_hub = research_hub
        self.sre_links = []
        self.sre_depth = 0
        self.sre_topics = 0
        self.feed(body)
        self.close()

    def handle_starttag(self, tag, attrs):
        # Browsers keep the first duplicate attribute, unlike dict(attrs).
        if self.research_hub and (tag == "details" or self.sre_depth):
            attrs = list(reversed(attrs))
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        if self.research_hub and tag == "details":
            if attrs.get("id") == SRE_ID:
                self.sre_topics += 1
            if self.sre_depth or attrs.get("id") == SRE_ID:
                self.sre_depth += 1
        href = attrs.get(HTML_LINK_FIELDS.get(tag))
        if self.sre_depth == 1 and tag == "a" and href in SRE_LINKS:
            self.sre_links.append(href)
            return
        if href and href.strip():
            self.links.add(href.strip())

    def handle_endtag(self, tag):
        if tag == "details" and self.sre_depth:
            self.sre_depth -= 1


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
            hub = asset == "research/index.html"
            page = Document((dist / asset).read_text(encoding="utf-8"), research_hub=hub)
            if hub and (tuple(page.sre_links) != SRE_LINKS or page.sre_depth or page.sre_topics != 1):
                yield "missing or changed independent SRE links in research/index.html"
            documents[asset] = page.ids
            links = page.links
        elif asset.endswith(".xml"):
            links = xml_links((dist / asset).read_bytes())
        else:
            continue
        source = ORIGIN + document_path(asset)
        for href in links:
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
    def test_independent_sre_routes_have_no_static_shadow(self):
        dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        assets = set(json.loads((dist / "manifest.json").read_bytes())["sha256"])
        for href in set(SRE_LINKS):
            self.assertIsNone(served_asset(urlsplit(href).path, assets), href)
        markdown = (dist / "research.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)\s]+)\)", markdown)
        self.assertEqual(tuple(href for href in links if href.startswith(SRE_ROOT)), SRE_LINKS)

    def test_only_exact_sre_topic_anchors_are_independently_served(self):
        def card(links):
            return (f'<details id="{SRE_ID}">' +
                    ''.join(f'<a href="{link}">Study</a>' for link in links) + '</details>')

        html = card(SRE_LINKS)
        self.assertEqual(tuple(Document(html, research_hub=True).sre_links), SRE_LINKS)
        self.assertEqual(Document(html).links, set(SRE_LINKS))
        outside = f'<a href="{SRE_ROOT}">Elsewhere</a>'
        form = f'<details id="{SRE_ID}"><form action="{SRE_ROOT}"></form></details>'
        self.assertIn(SRE_ROOT, Document(html + outside, research_hub=True).links)
        self.assertIn(SRE_ROOT, Document(form, research_hub=True).links)
        duplicate = html.replace('<a href=', '<a href="/missing" href=', 1)
        self.assertIn("/missing", Document(duplicate, research_hub=True).links)
        for href in (SRE_ROOT.rstrip("/"), SRE_ROOT + "demo", SRE_ROOT + "unlisted.txt",
                     SRE_ROOT + "paper.pdf?copy=1", SRE_ROOT + "#top", SRE_ROOT + "%70aper.md",
                     SRE_ROOT.replace("https:", "http:"), SRE_ROOT.replace("://", "://www."),
                     SRE_ROOT.replace(ORIGIN, ""), SRE_ROOT.replace(".com", ".com:443")):
            with self.subTest(href=href):
                page = Document(card([href]), research_hub=True)
                self.assertFalse(page.sre_links)
                self.assertEqual(page.links, {href})

    def test_study_sitemap_cannot_refer_to_missing_pages(self):
        import tempfile
        root = ORIGIN + "/research/when-the-pass-count-holds/"
        with tempfile.TemporaryDirectory() as tmp:
            dist = Path(tmp)
            name = "sitemap-studies.xml"
            (dist / "manifest.json").write_text(json.dumps({"sha256": {name: ""}}))
            urls = [root, root + "demo/", root + "data/"]
            (dist / name).write_text("<urlset>" + "".join(f"<url><loc>{url}</loc></url>" for url in urls) + "</urlset>")
            self.assertCountEqual(list(unresolved_links(dist)), [
                f"missing document or download: {url.removeprefix(ORIGIN)} (linked from {name})" for url in urls
            ])

    def test_delivered_links_reach_existing_paths_and_static_fragments(self):
        dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        errors = list(unresolved_links(dist))
        self.assertFalse(errors, f"{len(errors)} unresolved links:\n" + "\n".join(errors[:30]))


if __name__ == "__main__":
    unittest.main()
