"""Render the public AI benchmark observatory from a checked, dated snapshot."""
from datetime import date
from html import escape
import json
from pathlib import Path
import shutil

from benchmark_feed import validate
from reader_markdown import frontmatter
from static_pages import ORIGIN, Research, document

TITLE = "Research observatory"
SUMMARY = ("Explore AI benchmark papers, follow citations and find public results "
           "you can check against ScienceToStartup’s studies.")
URL = ORIGIN + "/observatory/"
FEATURE = "https://arxiv.org/abs/2612.35297"


def links(row):
    return " ".join(f'<a href="{escape(row[k])}">{text}</a>' for k, text in
                    (("url", "Study"), ("review", "Replay"), ("code", "Code"),
                     ("data", "Dataset"), ("doi", "DOI")) if row.get(k))


def write_observatory(root: Path, destination: Path, data):
    target = destination / "observatory"
    target.mkdir(exist_ok=True)
    source = root / "data/observatory/feed.json"
    feed = json.loads(source.read_text(encoding="utf-8"))
    validate(feed, json.loads((source.parent / "seeds.json").read_text(encoding="utf-8")))
    day = date.fromisoformat(feed["date"])
    studies, papers = feed["studies"], feed["papers"]
    if not papers or len(studies) != 8:
        raise ValueError("Missing benchmark evidence")
    for name in ("observatory.css", "observatory.js"):
        shutil.copyfile(root / "web" / name, target / name)
    # Separate the release snapshot from the network refresh. The former remains
    # readable by standard clients, even on a bad network or without JavaScript.
    (target / "feed.json").write_text(json.dumps(feed, ensure_ascii=False, separators=(",", ":")) + "\n")
    template = (root / "web/observatory.html").read_text()
    static_rows = "".join(
        f'<li><a href="{escape(p["doi"] or "https://openalex.org/" + p["id"])}">{escape(p["title"])}</a>'
        f' <time>{escape(p["date"])}</time></li>' for p in papers[:10])
    study_rows = "".join(
        f'<article data-study="{escape(s["id"])}"><div class="subject">{escape(s["topic"])}</div>'
        f'<h3>{escape(s["title"])}</h3><div class="study-links">{links(s)}</div>'
        '<div class="study-meta"></div></article>' for s in studies)
    body = (template.replace("{{DATE}}", day.strftime("%d %b %Y")).replace("{{COUNT}}", str(len(papers)))
            .replace("{{STUDIES}}", study_rows).replace("{{START}}", static_rows)
            .replace("{{FEATURE}}", FEATURE))
    structured = {"@context": "https://schema.org", "@type": "CollectionPage", "url": URL,
                  "name": TITLE, "description": SUMMARY, "dateModified": day.isoformat(),
                  "isPartOf": {"@type": "WebSite", "url": ORIGIN + "/", "name": "ScienceToStartup"}}
    html = document(Research(data), TITLE + " · ScienceToStartup", SUMMARY, URL, body, structured,
                    current="research", state="location", stylesheet="/observatory/observatory.css",
                    fonts=("instrument-serif-regular.woff2",), markdown_url="/observatory.md")
    (target / "index.html").write_text(html, encoding="utf-8")
    text = [frontmatter(TITLE, SUMMARY, URL, day.isoformat()), "# " + TITLE, "", SUMMARY, "",
            f"Website snapshot · {day.isoformat()} UTC · {len(papers)} works",
            f"[Download the snapshot and search queries]({URL}feed.json)", "",
            "## A question to check", "",
            f"[CloudOpsBench]({FEATURE}) reports an unsafe action in 18% of passing attempts. "
            "Would excluding those attempts change which agent leads?", "",
            "## ScienceToStartup studies", ""]
    text.extend(f'- [{s["title"]}]({s["url"]}) · [Dataset]({s["data"]})' for s in studies)
    text.extend(["", "## How to read the list", "", "The list samples recent title searches and works citing "
                 "the source papers. A citation can be a passing mention. Code and dataset links found in abstracts "
                 "need independent checks. The [OpenAlex API](https://help.openalex.org/api/) supplies the metadata.",
                 "", "## Recently published papers", ""])
    text.extend(f'- {p["date"]} · [{p["title"].replace("[", "(").replace("]", ")")}](https://openalex.org/{p["id"]})'
                for p in papers[:20])
    (destination / "observatory.md").write_text("\n".join(text) + "\n", encoding="utf-8")
