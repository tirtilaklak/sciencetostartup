"""Publish reader guides and link the main field-guide pages to their indexes."""

import json
from itertools import islice
from pathlib import Path
import re
from shutil import copyfile
from xml.etree import ElementTree as ET
from reader_markdown import ORIGIN, markdown_pages


DISCOVERY_FILES = (
    "index.md",
    "404.md",
    "llms.txt",
    "agents.md",
    "auth.md",
    "companies/llms.txt",
    "research/llms.txt",
    ".well-known/ard.json",
)

REPORT_PAGE = "research/state-of-ai-data-labs/index.html"
REPORT_MARKDOWN_LINK = '<link rel="alternate" href="/publication/report.md" type="text/markdown">\n'
ENTRY_PAGES = (
    "index.html",
    "companies/index.html",
    "work/index.html",
    "daily/index.html",
    "method/index.html",
    "research/index.html",
    "research/data/index.html",
    REPORT_PAGE,
)


def matching_report(html: str, markdown_path: Path) -> bool:
    """Compare the Book version with the release line in the frozen Markdown."""
    if not markdown_path.is_file():
        return False
    with markdown_path.open(encoding="utf-8") as report:
        release = next((line.removeprefix("Release: ").strip() for line in islice(report, 5)
                        if line.startswith("Release: ")), None)
    if not release:
        return False
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        data = json.loads(block)
        for node in data.get("@graph", [data]):
            if node.get("@type") == "Book" and node.get("version") == release:
                return True
    return False


def omit_unpublished_daily(destination: Path) -> None:
    daily_url = "https://sciencetostartup.com/daily/"
    for name in ("llms.txt", "index.md", "404.md", "agents.md", "auth.md"):
        target = destination / name
        guide = target.read_text(encoding="utf-8")
        # The instructions have a whole Daily task. The other indexes have one link per line.
        separator = "\n## " if name == "agents.md" else "\n"
        keep = [part for part in guide.split(separator) if daily_url not in part]
        target.write_text(separator.join(keep).rstrip() + "\n", encoding="utf-8")

    path = destination / ".well-known/ard.json"
    catalog = json.loads(path.read_bytes())
    catalog["entries"] = [entry for entry in catalog["entries"] if not entry["url"].startswith(daily_url)]
    path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_discovery_files(root: Path, destination: Path, *, studies=()) -> None:
    source = root / "web/discovery"
    for name in DISCOVERY_FILES:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(source / name, target)
    if studies:
        from research_studies import guide_file
        for name in ("llms.txt", "research/llms.txt", "agents.md"):
            target = destination / name
            target.write_text(guide_file(name, target.read_text(), studies))
    # write_daily_scan emits its index only when the build contains published snapshots.
    if not (destination / "daily/index.json").is_file():
        omit_unpublished_daily(destination)

    header_file = destination / "_headers"
    headers = header_file.read_bytes()
    discovery_headers = (source / "headers").read_bytes()
    if not headers.endswith(discovery_headers):
        header_file.write_bytes(headers.rstrip(b"\n") + b"\n" + discovery_headers)

    for name in ENTRY_PAGES:
        target = destination / name
        if not target.is_file():
            continue
        html = target.read_text(encoding="utf-8")
        if name.startswith("research/"):
            guide = "/research/llms.txt"
        elif name.startswith("companies/"):
            guide = "/companies/llms.txt"
        else:
            guide = "/llms.txt"
        links = (
            '<link rel="ard" href="/.well-known/ard.json" type="application/ard+json">\n'
            f'<link rel="describedby" href="{guide}" type="text/plain">\n'
        )
        if name == "index.html":
            links += '<link rel="alternate" type="text/markdown" href="/index.md">\n'
        head, closing_tag, body = html.partition("</head>")
        if not closing_tag:
            raise ValueError(f"Missing HTML head on discovery page {name}")
        for line in links.splitlines(keepends=True):
            head = head.replace(line, "")
        head = re.sub(r'<link rel="describedby" href="/(?:research/|companies/)?llms\.txt" type="text/plain">\n?', "", head)
        if name == REPORT_PAGE:
            head = head.replace(REPORT_MARKDOWN_LINK, "")
            if matching_report(head, destination / "publication/report.md"):
                links += REPORT_MARKDOWN_LINK
        if name == "index.html" and (destination / "contact/index.html").is_file():
            contacts = '<a href="/contact/">Contact</a><a href="/privacy/">Privacy</a>'
            footer, tag, rest = body.partition('<nav aria-label="Footer">')
            if tag and contacts not in rest:
                body = footer + tag + rest.replace("</nav>", contacts + "</nav>", 1)
        target.write_text(head + links + closing_tag + body, encoding="utf-8")
    markdown_pages(destination)
    write_data_catalog(destination)


def write_data_catalog(destination):
    """RFC 9727 section 3. Each documented anchor is a real public GET endpoint."""
    documentation = {"service-doc": [{"href": ORIGIN + "/auth.md", "type": "text/markdown"}]}
    links = [{"anchor": ORIGIN + "/" + name, **documentation} for name in
             ("current-companies.json", "work-routes.json", "daily/index.json", "daily/feed.xml",
              "research/atom.xml", "research/corrections/feed.xml") if (destination / name).is_file()]
    if links:
        (destination / ".well-known/api-catalog").write_text(json.dumps({"linkset": links}, indent=2) + "\n", encoding="utf-8")
    ard = json.loads((destination / ".well-known/ard.json").read_bytes())
    catalog = {"specVersion": "1.0", "entries": [
        {k: row[k] for k in ("identifier", "displayName", "type", "url")} for row in ard["entries"]
    ]}
    (destination / ".well-known/ai-catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")


def write_feed_map(destination: Path, origin: str) -> None:
    """List the published RSS feeds. The feed map is linked from the data guide."""
    feeds = [name for name in ("daily/feed.xml", "research/feed.xml", "research/corrections/feed.xml")
             if (destination / name).is_file()]
    if not feeds:
        return
    listing = ET.Element("urlset", {"xmlns": "http://www.sitemaps.org/schemas/sitemap/0.9",
                                    "xmlns:sf": "http://schema.org/schemas/schemafeed/0.1"})
    for name in feeds:
        entry = ET.SubElement(listing, "url")
        ET.SubElement(entry, "loc").text = f"{origin}/{name}"
        ET.SubElement(entry, "sf:contentType").text = "structuredData/rss"
    ET.ElementTree(listing).write(destination / "schemamap.xml", encoding="utf-8", xml_declaration=True)
