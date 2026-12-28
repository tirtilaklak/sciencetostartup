"""Check the shipped study without calling its renderer or an edge override."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import unittest
from urllib.parse import urljoin
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://sciencetostartup.com"
PATH = "/research/when-the-pass-count-holds/"
TITLE = "When the Pass Count Holds"
TOPIC = "Long Horizon Coding"
DOI = "10.5281/zenodo.25675714"
REPO = "https://github.com/tirtilaklak/long-horizon-coding"
SRE = "/research/sre-incident-diagnosis/"
SRE_ESSAY = "https://musaeminozdem.com/writing/the-next-twenty-customers"
SRE_DOI = "10.5281/zenodo.25703136"
SRE_PRIOR = "10.5281/zenodo.25697234"
SRE_TITLE = "What a Mitigation Pass Tells Us About Diagnosis"
SRE_DATA = "https://huggingface.co/datasets/muse26/sregym-mitigation-bounds"
CHECKER = "swe-ci-test-transitions-1.1.0.zip"
DATASET = "Long-Horizon-Coding-Dataset.zip"


class Links(HTMLParser):
    """On the hub, a related link outside the topic must not satisfy the test."""

    def __init__(self, dist, path, topic=None):
        super().__init__()
        self.url = ORIGIN + path
        self.topic = topic
        self.depth = self.topics = 0
        self.capture = None
        self.label, self.titles = [], []
        self.hrefs = set()
        self.feed((dist / path.lstrip("/") / "index.html").read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "details" and self.topic:
            match = attrs.get("id") == self.topic
            self.topics += int(match)
            if match or self.depth:
                self.depth += 1
        if self.topic and not self.depth:
            return
        if tag == "summary":
            self.capture = self.label
        if tag == "a" and attrs.get("href"):
            href = urljoin(self.url, attrs["href"])
            self.hrefs.add(href)
            if self.topic and href == ORIGIN + PATH:
                self.capture = []
                self.titles.append(self.capture)

    def handle_data(self, text):
        if self.capture is not None:
            self.capture.append(text)

    def handle_endtag(self, tag):
        if tag in ("summary", "a"):
            self.capture = None
        if tag == "details" and self.depth:
            self.depth -= 1


class StudySnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dist = Path(os.environ.get("QA_DIST", ROOT / "dist"))
        cls.manifest = json.loads((cls.dist / "manifest.json").read_bytes())

    def test_topic_and_paper_link_to_the_published_materials(self):
        hub = Links(self.dist, "/research/", "long-horizon-coding")
        self.assertEqual(hub.topics, 1)
        self.assertEqual(" ".join("".join(hub.label).split()), TOPIC)
        self.assertIn(TITLE, [" ".join("".join(text).split()) for text in hub.titles])
        direct = {ORIGIN + PATH + suffix for suffix in ("paper.pdf", "data/", "demo/")}
        direct.update({REPO, REPO + "/tree/main/benchmark/swe-ci", REPO + "/issues/new?template=replication.yml",
                       "https://musaeminozdem.com/writing/which-test-failed", "https://doi.org/" + DOI})
        self.assertFalse(direct - hub.hrefs)
        self.assertFalse(direct - Links(self.dist, PATH).hrefs)
        files = {ORIGIN + PATH + "data/" + name for name in (CHECKER, CHECKER + ".sha256", DATASET)}
        self.assertFalse(files - Links(self.dist, PATH + "data/").hrefs)

    def asset(self, ref):
        name = ref["href"].lstrip("/")
        raw = (self.dist / name).read_bytes()
        self.assertEqual(len(raw), ref["bytes"], name)
        self.assertEqual(sha256(raw).hexdigest(), ref["sha256"], name)
        self.assertEqual(self.manifest["sha256"][name], ref["sha256"], name)
        return json.loads(raw)

    def test_recursive_self_improvement_paper_and_scorecard(self):
        path = "/research/recursive-self-improvement/"
        doi = "10.5281/zenodo.25708582"
        dest = self.dist / path.lstrip("/")
        links = Links(self.dist, "/research/", "recursive-self-improvement")
        for target in ("", "demo/", "paper.pdf", "citation.bib", "dataset.jsonld"):
            self.assertIn(ORIGIN + path + target, links.hrefs)
        self.assertIn("https://doi.org/" + doi, links.hrefs)
        self.assertIn("https://musaeminozdem.com/writing/the-first-column", links.hrefs)
        self.assertEqual(sha256((dest / "paper.pdf").read_bytes()).hexdigest(),
                         "9512bf30fed662ca1aa5e2729a1001eb46099df4f98971ec63ca4212a3951ce3")
        self.assertIn(doi, (dest / "citation.bib").read_text())
        html = (dest / "index.html").read_text()
        self.assertIn('name="citation_doi" content="' + doi + '"', html)
        self.assertIn('name="citation_lastpage" content="11"', html)
        self.assertIn("17 of 18", html)
        self.assertIn("15 common tasks", html)
        self.assertIn("three paired losses", html)
        self.assertIn("which proposals could reopen", html)
        self.assertIn("template=decision.yml", html)
        demo = (dest / "demo/index.html").read_text()
        self.assertEqual(demo.count('rel="canonical"'), 1)
        self.assertIn("Assumed chance", demo)
        source = (ROOT / "web/studies/recursive-self-improvement/demo/index.html").read_text()
        self.assertEqual(source.split("<body>", 1)[1], demo.split("<body>", 1)[1])
        self.assertIn('rel="alternate" type="text/markdown" href="' + path + 'demo.md"', demo)
        self.assertIn("<script data-native-handoff>", demo)
        reader = (dest / "demo.md").read_text()
        table = [
            "| Tasks | I · 1 | I · 2 | I · 3 | A | B |",
            "| --- | --- | --- | --- | --- | --- |",
            "| 1–4 | Pass | Fail | Fail | Fail | Pass |",
            "| 5 | Pass | Pass | Fail | Pass | Pass |",
            "| 6–9 | Pass | Pass | Pass | Pass | Fail |",
            "| 10–15 | Pass | Pass | Pass | Pass | Pass |",
        ]
        self.assertEqual([line for line in reader.splitlines() if line.startswith("|")], table)
        self.assertIn("\n\n" + "\n".join(table) + "\n\n", reader)
        self.assertIn("Both stop under the official rule.", reader)
        self.assertIn("finish A", reader)
        self.assertEqual(reader.count("0.257 to 0.898"), 1)
        self.assertIn("probability 80%", reader)
        self.assertIn("](https://doi.org/" + doi + ")", reader)
        for feed in ["atom.xml", "feed.xml"]:
            self.assertIn(ORIGIN + path, (self.dist / "research" / feed).read_text())
        dataset = json.loads((dest / "dataset.jsonld").read_bytes())
        self.assertEqual(dataset["citation"], "https://doi.org/" + doi)
        self.assertEqual(len(dataset["distribution"]), 5)
        self.assertTrue(all("/resolve/b281bd9bd1c6438199a8569d80795796575454a5/" in row["contentUrl"]
                            for row in dataset["distribution"]))

    def test_sre_paper_and_exercise_are_reachable_without_a_separate_handler(self):
        url = ORIGIN + SRE
        hub = Links(self.dist, "/research/", "sre-incident-diagnosis")
        self.assertEqual(hub.topics, 1)
        self.assertEqual("".join(hub.label), "SRE and Incident Diagnosis")
        for link in (url, url + "paper.pdf", url + "demo/", SRE_DATA, SRE_ESSAY, "https://doi.org/" + SRE_DOI):
            self.assertIn(link, hub.hrefs)
        landing = Links(self.dist, SRE)
        for link in (ORIGIN + "/research/", url + "paper.pdf", url + "demo/", SRE_DATA):
            self.assertIn(link, landing.hrefs)
        self.assertIn(url, Links(self.dist, SRE + "demo/").hrefs)
        for name in ["llms.txt", "research/llms.txt", "agents.md", "research.md"]:
            text = (self.dist / name).read_text()
            self.assertIn(SRE_TITLE, text, name)
            self.assertIn(url + "demo/", text, name)
            self.assertIn(SRE_DATA, text, name)
            self.assertIn("https://doi.org/" + SRE_DOI, text, name)
            self.assertIn("Version 1.1", text, name)
            self.assertNotIn(SRE_PRIOR, text, name)
            self.assertIn(SRE_ESSAY, text, name)
            self.assertNotIn(url + "data/", text, name)
        feed = ET.parse(self.dist / "research/feed.xml")
        self.assertEqual([item.findtext("guid") for item in feed.findall(".//item")].count(url), 1)
        atom = ET.parse(self.dist / "research/atom.xml")
        entry, = [item for item in atom.findall("{*}entry") if item.findtext("{*}id") == url]
        story, = [item for item in feed.findall(".//item") if item.findtext("guid") == url]
        self.assertIn("Version 1.1", entry.findtext("{*}summary"))
        self.assertIn("Version 1.1", story.findtext("description"))
        self.assertCountEqual([link.get("href") for link in entry.findall("{*}link")],
                              [url, url + "paper.pdf", url + "demo/", SRE_DATA])

    def test_sre_status_and_abstract_agree_across_representations(self):
        root = self.dist / SRE.lstrip("/")
        html = (root / "index.html").read_text()
        summary = (root / "paper.md").read_text()
        citation = (root / "citation.bib").read_text()
        twin = (self.dist / "research/sre-incident-diagnosis.md").read_text()
        doi_url = "https://doi.org/" + SRE_DOI
        for text in (html, summary, citation, twin):
            self.assertIn("Working paper", text)
            self.assertIn(doi_url, text)
            self.assertNotIn("Author verification", text)
        for text in (html, summary, twin):
            self.assertIn("Zenodo", text)
            self.assertIn("Version 1.1", text)
            self.assertIn("https://doi.org/" + SRE_PRIOR, text)
            self.assertNotIn("The paper remains at version 1.0", text)
            self.assertNotIn("for review", text)
            self.assertIn("manuscript/v1.1/", text)
            for detail in ("53.66", "55.71", "2.04", "3/18", "3/25", "8/23", "2/22"):
                self.assertIn(detail, text)
            self.assertIn("has not been peer reviewed", text)
            self.assertRegex(text, r"[Pp]age 12 [^.]*AI")
        self.assertIn('name="citation_doi" content="' + SRE_DOI + '"', html)
        self.assertIn(doi_url, Links(self.dist, SRE).hrefs)
        self.assertIn("institution = {ScienceToStartup}", citation)
        self.assertIn("publisher = {ScienceToStartup}", citation)
        self.assertIn('name="citation_publisher" content="ScienceToStartup"', html)
        self.assertIn("https://github.com/SREGym/SREGym/pull/999", summary)
        self.assertIn("https://github.com/SREGym/SREGym/pull/1107", summary)
        for text in (summary, twin, html):
            self.assertIn("same order IDs", text)
            self.assertIn("27db2a0", text)
            self.assertIn("c838fc8", text)
        self.assertIn("version = {1.1}", citation)
        self.assertIn("doi = {" + SRE_DOI + "}", citation)
        self.assertIn("url = {" + doi_url + "}", citation)
        article = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1])
        self.assertEqual((article["name"], article["version"], article["creativeWorkStatus"]), (SRE_TITLE, "1.1", "Published"))
        self.assertEqual((article["identifier"], article["sameAs"]), (SRE_DOI, doi_url))
        self.assertEqual(article["publisher"]["name"], "ScienceToStartup")
        self.assertEqual(article["abstract"], re.search(r'<p class="abstract">(.*?)</p>', html, re.S)[1])
        self.assertIn(article["abstract"], summary)
        self.assertEqual(article["numberOfPages"], 12)
        self.assertIn("https://doi.org/" + SRE_PRIOR, article["isBasedOn"])
        self.assertIn("Musa Emin Ozdem reviewed version 1.0, its analysis and supporting materials, and the revised paper.", summary)
        self.assertIn("No independent human replication is claimed.", summary)
        self.assertNotIn("The author has yet to review", summary)
        hub = (self.dist / "research/index.html").read_text()
        section = hub.split('id="sre-incident-diagnosis"')[1].split("</details>")[0]
        self.assertIn('class="study-date">Working paper ·', section)
        self.assertIn("Summary in Markdown", section)
        self.assertIn("Version 1.1", section)
        structured = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', hub, re.S)[1])
        item, = [r for r in structured["hasPart"] if r["url"] == ORIGIN + SRE]
        for key in ("name", "author", "identifier", "sameAs", "version", "creativeWorkStatus", "abstract", "publisher", "numberOfPages"):
            self.assertEqual(item[key], article[key], key)

    def test_sre_software_history_is_separate_from_current_tools(self):
        root = self.dist / SRE.lstrip("/")
        repo = "https://github.com/tirtilaklak/sre-incident-diagnosis"
        current = "06e3b0d9ce57fed551535dd7cdca1867de5f24d0"
        original = "27db2a068aac2396a0875d8192720ce07300222a"
        release, historic = (repo + "/tree/" + sha for sha in (current, original))
        self.assertIn(release, Links(self.dist, "/research/", "sre-incident-diagnosis").hrefs)
        for guide in ("agents.md", "llms.txt", "research/llms.txt", "research.md"):
            self.assertIn("[Software v0.3.0](" + release + ")", (self.dist / guide).read_text())
        page = (root / "index.html").read_text()
        summary = (root / "paper.md").read_text()
        twin = (self.dist / "research/sre-incident-diagnosis.md").read_text()
        for text in (page, summary, twin):
            self.assertIn(historic, text)
            self.assertNotIn(historic + "/", text)
            self.assertIn(release + "/benchmark/", text)
            self.assertIn(release + "/later/", text)
            self.assertIn(repo + "/blob/" + current + "/VERSIONS.md", text)
            self.assertNotIn(repo + "/tree/main/", text)
        self.assertIn("39/48", summary)
        self.assertIn("24/264", summary)
        self.assertIn("first and last mutations", summary)
        self.assertIn("mark it unverified", summary)
        for html in (page, (self.dist / "research/index.html").read_text()):
            data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1])
            if "hasPart" in data:
                data, = [r for r in data["hasPart"] if r["url"] == ORIGIN + SRE]
            self.assertEqual((data["identifier"], data["version"]), (SRE_DOI, "1.1"))
            self.assertCountEqual([(r["version"], r["identifier"], r["url"]) for r in data["mentions"]
                                   if r["@type"] == "SoftwareSourceCode"],
                                  [("v0.3.0", current, release), ("v0.1.0", original, historic)])

    def test_sre_sitemaps_and_replay_context(self):
        declared = (self.dist / "robots.txt").read_text()
        for name in ("sitemap.xml", "sitemap-studies.xml"):
            self.assertIn(f"Sitemap: {ORIGIN}/{name}", declared)
            locations = [node.text for node in ET.parse(self.dist / name).findall(".//{*}loc")]
            for path in (SRE, SRE + "demo/", PATH, PATH + "demo/"):
                self.assertEqual(locations.count(ORIGIN + path), 1, (name, path))
        invite = "https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new"
        for name in ("demo/index.html", "demo.md"):
            text = (self.dist / SRE.lstrip("/") / name).read_text()
            self.assertIn("same order IDs", text)
            self.assertIn("isolate a price effect", text)
            self.assertIn(invite, text)


    def test_sre_downloads_match_the_published_paper_and_original_simulation(self):
        root = self.dist / SRE.lstrip("/")
        for name, digest in {
            # The build adds shared navigation and a link to the Markdown version.
            "index.html": "2aa27eca2ca4ff976a9118bca253cba5cdc62135036c515a1f37ef7d88dae8c9",
            "paper.pdf": "12776bcd0746ced01cb0d233b5606e291208af426a40d5268a9df4018d46829b",
            "paper.md": "2d6b037de446c055d335748c4939b0f020e39f84a9d8d422441ee10df2fa98ab",
            "citation.bib": "20ca0a0d21fdef4f9cb821de392cf91c4c52c74250f281fe3b4c3f1572f60bb9",
            "dataset.jsonld": "d5bd81ece3eb62d691f40df523215b2674e8022e80bb94adf42211a51ddb104b",
        }.items():
            self.assertEqual(sha256((root / name).read_bytes()).hexdigest(), digest, name)
            self.assertEqual(self.manifest["sha256"][SRE.lstrip("/") + name], digest, name)
        dataset = json.loads((root / "dataset.jsonld").read_bytes())
        self.assertEqual(dataset["url"], SRE_DATA)
        self.assertEqual(dataset["citation"], "https://doi.org/" + SRE_DOI)
        revision = "b4819aaa4f265fe7adae1ce151dd5370d1620639"
        self.assertEqual(dataset["version"], revision)
        self.assertCountEqual([record["contentUrl"] for record in dataset["distribution"]],
                              [SRE_DATA + "/resolve/" + revision + "/" + name for name in
                               ("all_pairs.csv", "image_split.csv", "sensitivity.csv")])
        source = (ROOT / "web/studies/sre-incident-diagnosis/demo/index.html").read_bytes()
        self.assertEqual(sha256(source).hexdigest(), "32bd07d09d17af84d620bfd19934fd74094dca6ea58a634df0c9ddf0a7c5a005")
        delivered = (root / "demo/index.html").read_bytes()
        for pattern in [b'<script>.*?</script>', b'<meta http-equiv="Content-Security-Policy"[^>]*>']:
            original, = re.findall(pattern, source, re.S)
            self.assertEqual(re.findall(pattern, delivered, re.S), [original])

    def test_active_catalogs_include_the_study_and_keep_existing_records(self):
        # Older generations are retained. Follow the active pointers used by readers.
        summary = self.asset(self.manifest["summary"])
        self.assertEqual(summary["buildId"], self.manifest["build_id"])
        home = self.asset(summary["homeSearch"])
        explore = self.asset(summary["fullSearch"])
        page = (self.dist / "index.html").read_text()
        config = json.loads(re.search(r'<script\b[^>]*\bid="home-config"[^>]*>(.*?)</script>', page, re.S)[1])
        shell = (self.dist / "guide-search-shell.js").read_text()
        guide = json.JSONDecoder().raw_decode(re.split(r"\bconst shell\s*=\s*", shell, 1)[1])[0]["config"]
        for source in (config, guide):
            self.assertEqual(source["search"], summary["homeSearch"])

        # Explore reads the bootstrap in its own active JavaScript bundle.
        app = (self.dist / "explore/index.html").read_text()
        bundle, = set(re.findall(r'"/(js/data\.[a-f0-9]+\.js)"', app))
        script = (self.dist / bundle).read_text()
        active = json.JSONDecoder().raw_decode(script.removeprefix("window.SUMMARY_INDEX="))[0]
        self.assertEqual(active["fullSearch"], summary["fullSearch"])
        for source in (config, guide, home, explore, active):
            for key in ("schemaVersion", "datasetVersion", "buildId", "editorialReleaseId"):
                self.assertEqual(source[key], summary[key], key)

        for rows, url, name, group in ((home["entries"], "href", "name", "group"),
                                       (explore["researchSearchEntries"], "url", "title", "kind")):
            with self.subTest(catalog="home and guide" if name == "name" else "Explore"):
                matches = [r for r in rows if r[url] == PATH or DOI in r.get("identifiers", [])]
                self.assertEqual(len(matches), 1, PATH)
                paper = matches[0]
                self.assertEqual((paper[url], paper[name], paper[group]), (PATH, TITLE, "research"))
                self.assertIn(DOI, paper["identifiers"])
                self.assertIn(TOPIC, paper["aliases"])
                self.assertIn("Musa Emin Ozdem", paper["aliases"])
                incident, = [row for row in rows if row[url] == SRE or SRE_DOI in row.get("identifiers", [])]
                self.assertIn(SRE_DOI, incident["identifiers"])
                self.assertEqual((incident[name], incident[group]), (SRE_TITLE, "research"))
                self.assertIn("SRE and Incident Diagnosis", incident["aliases"])
                slug = "/research/recursive-self-improvement/"
                rsi, = [row for row in rows if row[url] == slug or "10.5281/zenodo.25708582" in row.get("identifiers", [])]
                self.assertEqual(rsi["identifiers"], ["10.5281/zenodo.25708582", "10.5281/zenodo.25705642"])
                self.assertEqual(rsi[name], "What the First Attempt Decides in RSIBench")
                for term in ("RSIBench", "Musa Emin Ozdem", "paired loss", "alternative incumbent column"):
                    self.assertIn(term, rsi["aliases"])

        # Include new records while allowing Daily to roll older editions out of search.
        indexed = Counter(row["href"] for row in home["entries"])
        home_only = {"/companies/", "/work/", "/method/", "/explore/#compare"}
        shared = Counter("/company/" + key + "/" for key in explore["companySearch"])
        shared.update(row["url"] for row in explore["researchSearchEntries"] + explore["sitePages"])

        # Catch omissions shared by both indexes. A retired page can leave the sitemap.
        legacy = "presentation/search.b5198ca94ddf3e23.json"
        self.assertTrue(legacy in self.manifest["sha256"], legacy)
        old = (self.dist / legacy).read_bytes()
        self.assertEqual(sha256(old).hexdigest(), "b5198ca94ddf3e23a008a7c461402ceb91727346e1013062c3d4823e60888c76")
        sitemap = ET.parse(self.dist / "sitemap.xml")
        locations = sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        canonical = {node.text.removeprefix(ORIGIN) for node in locations}
        carried = {row["href"] for row in json.loads(old)["entries"] if row["href"] in canonical}
        carried.add("/explore/#business-health")
        self.assertFalse({url: shared[url] for url in carried - home_only if shared[url] != 1})
        self.assertFalse({url: indexed[url] for url in set(shared) | home_only if indexed[url] != 1})

    def test_downloads_match_the_archived_release(self):
        # The paper and both public ZIPs have already been cited by these URLs.
        frozen = {
            "paper.pdf": "4d4d4c54ad57931b3d2fe8ae291852162993c105c96e3582459ec7f6f40136ee",
            "data/" + DATASET: "10b8afe4dc6f8b6588b153f750be42b62a6cab2d0cc9c663b283c2d01bed9dac",
            "data/" + CHECKER: "05f05bdadf82946e0146f1474cc59707ae36f03a194533b721c25020bcaea53e",
        }
        topics = json.loads((ROOT / "web/studies/topics.json").read_bytes())
        downloads = next(r["downloads"] for r in topics if r["id"] == "long-horizon-coding")
        self.assertLessEqual(frozen.items(), downloads.items())
        for name, digest in downloads.items():
            asset = PATH.lstrip("/") + name
            self.assertTrue((self.dist / asset).is_file(), asset)
            self.assertEqual(sha256((self.dist / asset).read_bytes()).hexdigest(), digest, name)
            self.assertEqual(self.manifest["sha256"][asset], digest, name)
        data = self.dist / PATH.lstrip("/") / "data"
        self.assertEqual((data / (CHECKER + ".sha256")).read_text().split(), [frozen["data/" + CHECKER], CHECKER])
        with ZipFile(data / DATASET) as original, ZipFile(data / CHECKER) as checker:
            for name in original.namelist():
                if name == "verify.py":  # The original verifier is distributed only inside the ZIP.
                    continue
                self.assertEqual((data / name).read_bytes(), original.read(name), name)
                if name.startswith("results/"):
                    self.assertEqual((data / Path(name).name).read_bytes(), original.read(name), name)
                    self.assertEqual(checker.read(name), original.read(name), name)
            for name in checker.namelist():
                self.assertEqual((data / "1.1.0" / name).read_bytes(), checker.read(name), name)
            raw = "supplement/raw_counts.csv"
            self.assertEqual((data / raw).read_bytes(), checker.read(raw), raw)


if __name__ == "__main__":
    unittest.main()
