"""Render the public portion of each native page as a Markdown document."""

from dataclasses import dataclass, field
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import quote, urljoin, urlsplit
from xml.etree import ElementTree as ET


ORIGIN = "https://sciencetostartup.com"
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
OMIT = set("script style template svg form dialog button select textarea input".split())
BLOCK = set("main article section header footer aside div p address figure figcaption dl dd".split())


@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)

    def descendants(self, tag):
        for child in self.children:
            if isinstance(child, Node):
                if child.tag == tag:
                    yield child
                yield from child.descendants(tag)


class MainContent(HTMLParser):
    """Keep native reading order, excluding site controls and inactive app panes."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("document")
        self.stack = [self.root]
        self.canonical = ""
        self.description = ""
        self.in_main = False
        self.suppressed = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if not self.in_main:
            if tag == "link" and attrs.get("rel") == "canonical":
                self.canonical = attrs.get("href", "")
            if tag == "meta" and attrs.get("name") == "description":
                self.description = attrs.get("content", "")
            if tag != "main":
                return
            self.in_main = True
        if self.suppressed:
            if tag not in VOID:
                self.suppressed.append(tag)
            return
        classes = attrs.get("class", "").split()
        if (tag in OMIT or "hidden" in attrs or attrs.get("aria-hidden") == "true"
                or "crumbs" in classes or "r-nav" in classes):
            if tag not in VOID:
                self.suppressed.append(tag)
            return
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        if self.suppressed:
            if tag in self.suppressed:
                index = len(self.suppressed) - 1 - self.suppressed[::-1].index(tag)
                del self.suppressed[index:]
            return
        if not self.in_main:
            return
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break
        if tag == "main":
            self.in_main = False

    def handle_data(self, text):
        if self.in_main and not self.suppressed:
            self.stack[-1].children.append(text)


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def escaped(text, preserve_spacing=False):
    # In particular, a quoted title containing brackets must remain link text.
    if not preserve_spacing:
        text = re.sub(r"\s+", " ", text)
    return re.sub(r"([\\\[\]<>*\x60])", r"\\\1", text)


def text_of(node):
    if isinstance(node, str):
        return node
    return "".join(text_of(child) for child in node.children)


def link(text, href, canonical):
    target = urljoin(canonical, href)
    if not text or not href or urlsplit(target).scheme not in {"https", "http", "mailto"}:
        return text
    target = quote(target, safe="/:?=&%#@!$'+,;~_-")
    return "[" + text + "](" + target + ")"


def render(node, canonical):
    if isinstance(node, str):
        return escaped(node)
    tag = node.tag
    if tag == "img":
        return escaped(node.attrs.get("alt", ""))
    if tag == "br":
        return "\n"
    if canonical == ORIGIN + "/method/" and node.attrs.get("class") == "method-contact":
        # The publisher's email is deliberately confined to the existing corrections card.
        return ("\n\n" + link("Contact the publisher", "/method/#corrections", canonical) + " · "
                + link("Read accepted corrections", "/research/corrections/", canonical) + "\n\n")
    if canonical == ORIGIN + "/research/":
        if tag == "summary" and next(node.descendants("h2"), None):
            return "".join(render(child, canonical) for child in node.children)
        if "study-access" in node.attrs.get("class", "").split():
            sections = []
            for group in node.descendants("div"):
                title = next(group.descendants("h4"))
                links = ["- " + render(a, canonical) for a in group.descendants("a")]
                sections.append(render(title, canonical) + "\n".join(links))
            return "\n".join(sections) + "\n\n"
    if tag == "table":
        rows = []
        for row in node.descendants("tr"):
            cells = [clean(render(cell, canonical)).replace("|", r"\|") for cell in row.children
                     if isinstance(cell, Node) and cell.tag in {"th", "td"}]
            if cells:
                rows.append(cells)
        if not rows:
            return ""
        width = max(map(len, rows))
        first = next(node.descendants("tr"))
        if any(cell.tag == "th" for cell in first.children if isinstance(cell, Node)):
            headings = rows.pop(0)
        else:
            headings = [""] * width
        rows = [headings, ["---"] * width, *rows]
        return "\n\n" + "\n".join("| " + " | ".join(row + [""] * (width-len(row))) + " |" for row in rows) + "\n\n"
    if tag in {"ol", "ul"}:
        lines = []
        for item in node.children:
            if not isinstance(item, Node) or item.tag != "li":
                continue
            body = render(item, canonical).strip()
            if body:
                prefix = f"{len(lines) + 1}. " if tag == "ol" else "- "
                lines.append(prefix + body.replace("\n", "\n" + " " * len(prefix)))
        return "\n\n" + "\n".join(lines) + "\n\n"
    if tag in {"pre", "code"}:
        text = text_of(node).strip("\n")
        runs = re.findall(r"\x60+", text)
        delimiter = chr(96) * max(3 if tag == "pre" else 1, max(map(len, runs), default=0) + 1)
        if tag == "pre":
            return "\n\n" + delimiter + "\n" + text + "\n" + delimiter + "\n\n"
        return delimiter + text + delimiter
    if tag == "blockquote" and "r-evidence-excerpt" in node.attrs.get("class", "").split():
        # PDF figure axes and table cells use significant spacing in the quoted source.
        content = escaped(text_of(node), preserve_spacing=True)
    else:
        content = "".join(render(child, canonical) for child in node.children)
    if not content.strip():
        return ""
    if tag == "a":
        return link(clean(content), node.attrs.get("href", ""), canonical)
    if tag in {"strong", "b", "em", "i"}:
        marker = "**" if tag in {"strong", "b"} else "*"
        return marker + content.strip() + marker
    if re.fullmatch("h[1-6]", tag):
        return "\n\n" + "#" * int(tag[1]) + " " + clean(content) + "\n\n"
    if tag in {"dt", "summary"}:
        return "\n\n**" + clean(content) + "**\n\n"
    if tag == "blockquote":
        return "\n\n" + "\n".join("> " + line for line in content.strip().splitlines()) + "\n\n"
    if tag in BLOCK or tag == "nav":
        return "\n\n" + content.strip() + "\n\n"
    if tag == "span" and "r-source-locator" in node.attrs.get("class", "").split():
        return " " + content
    return content


def frontmatter(title, description, canonical, modified=None):
    fields = {"title": title, "description": description, "canonical": canonical, "url": canonical}
    if modified:
        fields["last-updated"] = modified
    # JSON double-quoted strings are valid YAML scalars, including colons and quotes.
    return "---\n" + "".join(f"{name}: {json.dumps(value, ensure_ascii=False)}\n" for name, value in fields.items()) + "---\n\n"


def companies_index(main, canonical):
    """A directory of the actual company cards. Detailed evidence lives in each linked profile."""
    h1 = next(main.descendants("h1"))
    parts = ["# " + clean(text_of(h1)), "Choose a company to read its figures, reporting dates and original sources."]
    for section in main.descendants("section"):
        if "directory-section" not in section.attrs.get("class", "").split():
            continue
        group = next(section.descendants("h2"))
        rows = []
        for card in section.descendants("li"):
            if "directory-company" not in card.attrs.get("class", "").split():
                continue
            heading = next(card.descendants("h3"))
            summary = next((p for p in card.descendants("p") if
                            set(p.attrs.get("class", "").split()) & {"directory-company-summary", "company-offering-preview"}), None)
            label = clean(render(next(heading.descendants("a")), canonical))
            rows.append("- " + label + (". " + clean(render(summary, canonical)) if summary else ""))
        parts.extend(["## " + clean(text_of(group)), "\n".join(rows)])
    return "\n\n".join(parts)


def markdown_pages(destination):
    """Use sitemap dates for the matching page, never the date of the build."""
    sitemap = destination / "sitemap.xml"
    if not sitemap.is_file():
        return
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    dates = {entry.findtext(ns + "loc"): entry.findtext(ns + "lastmod") for entry in ET.parse(sitemap).getroot()}
    if (destination / "explore/index.html").is_file():
        dates.setdefault(ORIGIN + "/explore/", None)
    for canonical, modified in dates.items():
        url = urlsplit(canonical)
        if url.scheme + "://" + url.netloc != ORIGIN or url.query or url.fragment or not url.path.endswith("/"):
            continue
        path = url.path.lstrip("/")
        html_path = destination / path / "index.html"
        if not html_path.is_file():
            continue
        html = html_path.read_text(encoding="utf-8")
        parser = MainContent()
        parser.feed(html)
        if parser.canonical != canonical:
            raise ValueError(f"Markdown canonical differs for {canonical}")
        main = parser.root
        if path == "explore/":
            main = next(main.descendants("noscript"), main)
        headings = list(main.descendants("h1"))
        if not headings:
            raise ValueError(f"Markdown page lacks a visible heading: {canonical}")
        title = clean(text_of(headings[0]))
        if path == "companies/":
            body = companies_index(parser.root, canonical)
        else:
            body = render(main, canonical)
            body = re.sub(r"[ \t]+$", "", body, flags=re.MULTILINE)
            body = re.sub(r"\n{3,}", "\n\n", body).strip()
            heading = render(headings[0], canonical).strip()
            if not body.startswith(heading):
                body = heading + "\n\n" + body.replace(heading, "", 1).strip()
            if path == "explore/":
                body += ("\n\nOpen the interactive guide to "
                         + link("compare companies", "#compare", canonical) + " or "
                         + link("read the revenue and growth dashboard", "#business-health", canonical) + ".")
        twin = "/" + path.rstrip("/") + ".md" if path else "/index.md"
        archive = path.startswith("research/editions/")
        output = destination / (("markdown" + twin) if archive else twin.lstrip("/"))
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(frontmatter(title, parser.description, canonical, modified) + body.rstrip() + "\n", encoding="utf-8")
        if not archive:
            alt = f'<link rel="alternate" type="text/markdown" href="{twin}">'
            head, close, rest = html.partition("</head>")
            marked = head.replace(alt + "\n", "") + alt + "\n" + close + rest
            if marked != html:
                html_path.write_text(marked, encoding="utf-8")
