"""Crawlable static pages, the figure rules and wording they share with the app, and the generated sitemap, built into a scratch directory."""
import html
import gzip
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from http.client import HTTPConnection
from html.parser import HTMLParser
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit

from consulting_contract import CONSULTING_HUB, CONSULTING_PAGES, CONSULTING_RLHF

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from observatory import PRESENTATION_JS, build
from preview_server import Server, preview_handler
import static_pages as sp

ORIGIN = "https://sciencetostartup.com"
NAMESPACE = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
PAGE_LIMIT = 120_000
REVENUE_KINDS = ("revenue", "annualized_revenue_run_rate", "arr")
ICONS = [("icon", "/assets/favicon.svg"), ("icon", "/assets/favicon-48.png"), ("apple-touch-icon", "/assets/apple-touch-icon.png")]
# eligibleMetrics in web/app.js decides which figure the app compares; the static pages must agree with it.
APP_RULE = "m.preferred_for_comparison!==false&&claims[m.claim_id].status==='supported'&&(!m.observation_status||m.observation_status==='reported')"

# Runs the app's own modules in Node with a minimal DOM stub and prints the choices the static pages must repeat.
APP_RULES = r"""
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const [root,modules]=process.argv.slice(1),read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const nodes={},node=id=>nodes[id]??={id,textContent:'',innerHTML:'',value:'',hidden:false,dataset:{},addEventListener(){},setAttribute(){},removeAttribute(){},showModal(){},close(){},scrollIntoView(){},focus(){},insertAdjacentHTML(){}};
node('research-data').textContent=read('data/canonical.json');
const profiles=json('data/profile-content.json'),overlay=path.join(root,'data/profile-afterquery.json');
if(fs.existsSync(overlay))profiles.entries=profiles.entries.filter(e=>e.company_id!=='afterquery').concat(JSON.parse(fs.readFileSync(overlay,'utf8')));
const window={scrollY:0,scrollTo(){},addEventListener(){},EDITORIAL:json('data/editorial.json'),LOGOS:json('data/logo-provenance.json'),WORK_ROUTES:json('data/work-routes.json'),PROFILE_CONTENT:profiles,RESEARCH_ALIASES:json('docs/research-id-crosswalk.json'),SOURCE_UPDATES:json('data/source-updates.json')};
const document={getElementById:node,querySelectorAll:()=>[],querySelector:()=>null,createElement:()=>node('created'),addEventListener(){}};
const context=vm.createContext({document,window,location:{hash:'#market',search:''},history:{replaceState(){}},Intl,Set,Map,Date,JSON,URL,queueMicrotask,setTimeout:()=>{},console});
vm.runInContext(read('web/icons.js'),context);context.iconHTML=window.iconHTML;
vm.runInContext(JSON.parse(modules).map(read).join('\n'),context);
process.stdout.write(vm.runInContext(`JSON.stringify((()=>{
 const kinds=[...new Set(DATA.metrics.map(m=>m.kind))],r={headlines:{},eligible:{},metrics:{},financial:FINANCIAL_HEADLINES,groups:GROUP_LABELS,slugs:{}};
 for(const c of DATA.companies){r.headlines[c.id]=preferredFinancial(c.id)?.id||null;r.eligible[c.id]=Object.fromEntries(kinds.map(k=>[k,eligibleMetrics(c.id,k).map(m=>m.id)]));}
 for(const m of DATA.metrics)r.metrics[m.id]={rank:dateRank(m.as_of),period:financialPeriod(m),compact:typeof m.value==='number'?compact(Math.abs(m.value)):null,scope:scopeText(m.segment_scope,m.company_id),currentPeriod:metricCurrentPeriod(m),basis:metricCurrentBasis(m,''),label:metricPresentationLabel(m,'')};
 for(const name of Object.keys(MODEL_GROUPS))r.slugs[name]=groupSlug(name);
 r.work=Object.fromEntries(window.WORK_ROUTES.routes.map(w=>{const d=w4Destination(w);return[w.id,{bucket:w4Bucket(w),status:w4Status(w),place:w4Location(w),pay:w4Pay(w),kind:w4OpportunityKind(w),engagement:w4Engagement(w),destination:{url:d.url,label:d.label},terms:w4TermsReviewDate(w),freshness:w4FreshnessLabel(w)}]}));
 r.ids=DATA.metrics.map(m=>m.id).sort((a,b)=>a.localeCompare(b));r.names=DATA.companies.map(c=>c.name).concat(window.WORK_ROUTES.routes.map(w=>w.role)).sort((a,b)=>a.localeCompare(b));
 return r;})())`,context));
"""
# publicText in web/app.js, run on strings read from stdin; the static pages must print the same words.
APP_WORDING = r"""
const fs=require('fs'),vm=require('vm'),app=fs.readFileSync(process.argv[1],'utf8'),DATA=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const start=app.indexOf('const PUBLIC_COPY_EDITS='),body=app.indexOf('function publicTextCompute('),end=app.indexOf('\n}\n',body);
if(start<0||body<0||end<0)throw new Error('web/app.js changed: publicText not found');
const context={DATA};vm.createContext(context);vm.runInContext(app.slice(start,end+3)+';this.publicText=publicText;',context);
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(context.publicText)));
"""


class PageFacts(HTMLParser):
    """Canonical links, h1 headings, title, script tags, meta tags, links and anchors of a static page."""
    def __init__(self, text):
        super().__init__()
        self.canonicals, self.headings, self.scripts, self.title = [], [], [], ""
        self.meta, self.links, self.anchors, self.ids, self.navs = {}, [], [], set(), []
        self._capture, self._buffer, self._anchor = None, [], None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"): self.ids.add(attrs["id"])
        if tag == "link":
            self.links.append(attrs)
            if attrs.get("rel") == "canonical": self.canonicals.append(attrs.get("href"))
        if tag == "meta" and (attrs.get("name") or attrs.get("property")): self.meta[attrs.get("name") or attrs.get("property")] = attrs.get("content")
        if tag == "script": self.scripts.append(attrs)
        if tag == "nav": self.navs.append(attrs.get("aria-label"))
        if tag == "a": self._anchor = dict(attrs, text=""); self.anchors.append(self._anchor)
        if tag in ("h1", "title"): self._capture, self._buffer = tag, []

    def handle_data(self, data):
        if self._capture: self._buffer.append(data)
        if self._anchor is not None: self._anchor["text"] += data

    def handle_endtag(self, tag):
        if tag == "a": self._anchor = None
        if tag != self._capture: return
        text = "".join(self._buffer)
        if tag == "h1": self.headings.append(text)
        else: self.title = text
        self._capture = None


def structured_data(text):
    return json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S).group(1))


def ld_nodes(text):
    """Every top-level JSON-LD node on a page, from every ld+json block, with lists and @graph flattened."""
    nodes = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        payload = json.loads(block)
        for item in payload if isinstance(payload, list) else [payload]:
            nodes.extend(item["@graph"] if "@graph" in item else [item])
    return nodes


def visible_crumbs(text):
    """The visible breadcrumb trail as (name, url) pairs; the current page has no link, so its url is the canonical one."""
    trail = re.search(r'<nav class="crumbs[^"]*" aria-label="Breadcrumb"><ol>(.*?)</ol></nav>', text).group(1)
    canonical = PageFacts(text).canonicals[0]
    return [(html.unescape(name), html.unescape(url) if url else canonical) for url, name in re.findall(r'<li(?: [^>]*)?>(?:<a href="([^"]+)">|<span aria-current="page">)(.*?)</(?:a|span)></li>', trail)]


def plain(fragment):
    return " ".join(re.sub(r"<[^>]+>", " ", fragment).replace("&amp;", "&").replace("&#x27;", "'").split())


def png_size(data):
    return struct.unpack(">II", data[16:24])


class ConfidenceGradeWordingTests(unittest.TestCase):
    def test_native_and_explore_define_grade_a(self):
        data = json.loads((ROOT / "data/canonical.json").read_text())
        native = sp.render_method(sp.Research(data), {}, data["meta"]["as_of"])
        explore = (ROOT / "web/index.html").read_text()
        definition = "Public filing, independent evidence or buyer confirmation."
        for surface, page, count in (("native", native, 1), ("Explore", explore, 2)):
            with self.subTest(surface=surface):
                self.assertEqual(re.findall(r"<dt>A</dt><dd>([^<]+)</dd>", page), [definition] * count)
                self.assertIn("A public filing can come from the company itself.", page)


class StaticPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/canonical.json").read_text())
        cls.temp = tempfile.TemporaryDirectory(prefix="static-pages-")
        cls.dist = Path(cls.temp.name)
        build(cls.data, cls.dist)
        cls.companies = {c["id"]: c for c in cls.data["companies"]}
        cls.pages = {cid: (cls.dist / "company" / cid / "index.html").read_text() for cid in cls.companies}
        say = sp.public_wording(cls.data, sp.load_copy_edits())
        cls.say = staticmethod(say)
        cls.research = sp.Research(cls.data, sp.read_js_object(ROOT / "web/app.js", "FINANCIAL_HEADLINES"), json.loads((ROOT / "data/source-updates.json").read_text()), say=say)
        cls.metrics = {m["id"]: m for m in cls.data["metrics"]}
        observations = json.loads((ROOT / "data/business-health.json").read_text())["observations"]
        cls.reviewed_estimates = {row["id"] for row in observations
                                  if row["evidence_type"] == "estimate" and row["metric_ids"] == [row["id"]]}
        cls.reviewed_comparatives = {row["id"] for row in observations
                                    if row.get("primary_source_id") and row.get("accounting_basis") == "latest_discontinued_operations_comparative"}
        cls.reviewed_profile_growth = {row["profile_metric_id"]: row for row in observations if row.get("profile_metric_id")}
        cls.routes = json.loads((ROOT / "data/work-routes.json").read_text())["routes"]
        cls.events = json.loads((ROOT / "data/company-events.json").read_text())
        cls.editorial = {e["company_id"]: e for e in json.loads((ROOT / "data/editorial.json").read_text())["entries"]}
        current_path = ROOT / "data/current-companies.json"
        cls.current_companies = json.loads(current_path.read_text()) if current_path.exists() else {"entries": []}
        # The directory also lists the 36 research profiles outside both sets.
        cls.directory_count = len(cls.companies) + len(cls.current_companies["entries"]) + 36
        profiles = json.loads((ROOT / "data/profile-content.json").read_text())["entries"]
        overlay = ROOT / "data/profile-afterquery.json"
        if overlay.exists(): profiles = [e for e in profiles if e["company_id"] != "afterquery"] + [json.loads(overlay.read_text())]
        cls.contexts = {mid: context for e in profiles for mid, context in (e.get("metric_context") or {}).items()}

    @classmethod
    def tearDownClass(cls): cls.temp.cleanup()

    def public_files(self):
        # These checks pin the historical 39-company field-guide semantics.
        # Additive research routes have their own renderer and acceptance suite.
        return [self.dist / "company" / cid / "index.html" for cid in sorted(self.companies)] + [self.dist / name for name in ("companies/index.html", "work/index.html", "method/index.html", "404.html", "sitemap.xml")]

    def html_files(self):
        return [path for path in self.public_files() if path.suffix == ".html"]

    def indexable_files(self):
        return [path for path in self.html_files() if path.name != "404.html"]

    def figures(self, cid):
        """(metric id, html) for each Key figures row, each Not confirmed item and each Other reported figures item."""
        section = self.pages[cid].split('<h2 id="figures">', 1)[1].split('<h2 id="facts"', 1)[0]
        rows = re.findall(r'<tr\b[^>]*\bdata-metric="([^"]+)"[^>]*>(.*?)</tr>', section, re.S)
        lists = {}
        for key in ("unconfirmed", "other-figures"):
            _, exists, body = section.partition(f'<h3 id="{key}">')
            items = body.split("</ul>\n", 1)[0] if exists else ""
            lists[key] = re.findall(r'<li data-metric="([^"]+)">(.*?)</li>(?=<li data-metric=|$)', items, re.S)
        return rows, lists["unconfirmed"], lists["other-figures"]

    def footer(self, path):
        return re.search(r'<footer class="site-footer">.*?</footer>', path.read_text(), re.S).group(0)

    # Pages, links and metadata

    def test_every_company_gets_a_crawlable_page(self):
        self.assertEqual(len(self.companies), 39)
        from research_report import build_context
        from research_pages import _new_company, _path_token
        context = build_context(ROOT)
        additive = {_path_token(e['id']) for e in context['graph']['entities'] if _new_company(context, e)}
        current = {entry["entity_id"] for entry in self.current_companies["entries"]}
        expected = set(self.companies) | additive | current
        self.assertEqual({p.name for p in (self.dist / "company").iterdir() if p.is_dir()}, expected)
        self.assertEqual({p.stem for p in (self.dist / "company").glob("*.md")}, expected)
        for cid in expected: self.assertTrue((self.dist / "company" / cid / "index.html").is_file(), cid)

    def test_pages_declare_canonical_url_title_and_heading(self):
        for cid, text in self.pages.items():
            facts = PageFacts(text)
            name = self.companies[cid]["name"]
            self.assertEqual(facts.canonicals, [f"{ORIGIN}/company/{cid}/"], cid)
            self.assertEqual(facts.headings, [name], cid)
            self.assertTrue(facts.title.startswith(name + ":") or facts.title == name + sp.SUFFIX, (cid, facts.title))
            self.assertLessEqual(len(facts.title), sp.TITLE_LIMIT, (cid, facts.title))
            # Topics go before the brand does: every name short enough to carry " · ScienceToStartup" keeps it.
            if len(name + sp.SUFFIX) <= sp.TITLE_LIMIT: self.assertTrue(facts.title.endswith(sp.SUFFIX), (cid, facts.title))
            self.assertIn(f'href="{ORIGIN}/explore/#company/{cid}"', text, cid)
            self.assertLessEqual(len(facts.meta["description"]), sp.DESCRIPTION_LIMIT, cid)

    def test_pages_stay_lean_without_app_script_or_dataset(self):
        for cid, text in self.pages.items():
            page_bytes = text.encode()
            # AfterQuery's 45 compact cards include eligibility text and separate checks.
            self.assertLess(len(page_bytes), 160_000 if cid == "afterquery" else PAGE_LIMIT, cid)
            if cid == "afterquery":
                self.assertLess(len(gzip.compress(page_bytes)), 23_000, cid)
            self.assertEqual(PageFacts(text).scripts, [{"data-native-handoff": None}, {"type": "application/ld+json"},
                                                        {"src": "/native-details.js", "defer": None},
                                                        {"src": "/guide-search-shell.js", "defer": None}], cid)
            self.assertNotIn('id="research-data"', text, cid)
            structured = structured_data(text)
            self.assertEqual(structured["mainEntity"]["name"], self.companies[cid]["name"], cid)
            self.assertEqual(structured["isPartOf"]["url"], ORIGIN + "/", cid)
            self.assertEqual(structured["about"], {"@id": structured["mainEntity"]["@id"]}, cid)
            # The structured breadcrumb is the visible trail, business group included (coordinator E6).
            items = structured["breadcrumb"]["itemListElement"]
            self.assertEqual([(item["name"], item["item"]) for item in items], visible_crumbs(text), cid)
            self.assertEqual([item["position"] for item in items], list(range(1, len(items) + 1)), cid)
            self.assertEqual([item["item"] for item in items][:2] + [items[-1]["item"]], [ORIGIN + "/", ORIGIN + "/companies/", f"{ORIGIN}/company/{cid}/"], cid)
            self.assertEqual(len(items), 4, cid)
            self.assertEqual(structured["publisher"]["name"], "Musa Ozdem", cid)
        for name in ("work", "method"):
            self.assertLess(len((self.dist / name / "index.html").read_bytes()), 300_000 if name == "work" else PAGE_LIMIT, name)
        self.assertLess(len(gzip.compress((self.dist / "work/index.html").read_bytes())), 45_000,
                        "All recorded work stays available without JavaScript within a compact transfer budget")
        for path in self.indexable_files():
            text = path.read_text()
            page = next(node for node in ld_nodes(text) if "breadcrumb" in node)
            trail = [(i["name"], i["item"]) for i in page["breadcrumb"]["itemListElement"]]
            if path.relative_to(self.dist).as_posix() == "method/index.html":
                self.assertNotIn('<nav class="crumbs"', text)
                self.assertEqual(trail, [("Overview", ORIGIN + "/"), ("About", ORIGIN + "/method/")])
            else:
                self.assertEqual(trail, visible_crumbs(text), str(path.relative_to(self.dist)))

    def test_legal_names_leave_out_research_notes(self):
        """schema.org legalName and the Legal entity row carry the registered name, not the notes after ';' (coordinator E7)."""
        notes = 0
        for cid, text in self.pages.items():
            stored = self.companies[cid].get("legal_entity_name") or ""
            organization = structured_data(text)["mainEntity"]
            if not stored:
                self.assertNotIn("legalName", organization, cid)
                continue
            expected = sp.clean(stored.split(";", 1)[0])
            notes += ";" in stored
            self.assertEqual(organization["legalName"], expected, cid)
            self.assertNotIn(";", organization["legalName"], cid)
            row = re.search(r"<dt>Legal entity</dt><dd>(.*?)</dd>", text)
            if row: self.assertEqual(html.unescape(row.group(1)), expected, cid)
        self.assertGreaterEqual(notes, 2)
        self.assertEqual(structured_data(self.pages["scale_ai"])["mainEntity"]["legalName"], "Scale AI, Inc.")

    def test_sitemap_lists_every_page_with_lastmod(self):
        root = ET.parse(self.dist / "sitemap.xml").getroot()
        self.assertEqual(root.tag, NAMESPACE + "urlset")
        urls = root.findall(NAMESPACE + "url")
        locs = [u.find(NAMESPACE + "loc").text for u in urls]
        legacy = {ORIGIN + p for p in ('/', '/companies/', '/work/', '/method/')} | {f"{ORIGIN}/company/{cid}/" for cid in self.companies}
        self.assertTrue(legacy <= set(locs))
        self.assertEqual(len(locs), len(set(locs)))
        self.assertIn(ORIGIN + '/research/', locs)
        consulting_locs = {ORIGIN + path for path in CONSULTING_PAGES}
        self.assertEqual({loc for loc in locs if loc.startswith(ORIGIN + CONSULTING_HUB)}, consulting_locs)
        reviewed = self.events["reviewed_on"]
        profiles = json.loads((self.dist / "profile-content.json").read_text())["entries"]
        health = json.loads((ROOT / "data/business-health.json").read_text())
        selected_financial = [sp.selected_business_observation(health, cid) or {} for cid in self.companies]
        editorial_day = json.loads((ROOT / "data/editorial-release.json").read_text())["as_of"]
        home_modified = max(sp.SITE_REVISED, self.data["meta"]["as_of"], editorial_day)
        newest = max(home_modified, reviewed,
                     self.current_companies.get("reviewed_on") or "",
                     *(e.get("reviewed_on") or "" for e in self.editorial.values()),
                     *(d for r in self.routes for d in sp.route_dates(r) if d),
                     *((e.get("current_facts") or {}).get("reviewed_on") or "" for e in profiles),
                     *(e.get("evidence_checked_on") or "" for e in selected_financial),
                     health.get("dashboard_curated_on") or "")
        from research_report import build_context
        context = build_context(ROOT)
        from daily_scan import load_editions
        newest = max(newest, context['report']['updated_on'], context['graph']['as_of'][:10], *(row['date'] for row in load_editions(ROOT)))
        about_review = json.loads((ROOT / "data/about-institutions.json").read_text())["reviewed_on"]
        from datetime import datetime, timezone
        from zoneinfo import ZoneInfo
        from research_operating_status import with_operating_status
        operating = with_operating_status(context, now=datetime.now(timezone.utc)).get('operating_status')
        notice_locs = {ORIGIN + path for path in (
            '/research/', '/research/state-of-ai-data-labs/', '/research/data/')} if operating else set()
        observed_day = operating.observed_on.astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat() if operating else None
        lastmods = {}
        for url in urls:
            loc = url.find(NAMESPACE + "loc").text
            lastmod = url.findtext(NAMESPACE + "lastmod")
            latest_change = newest
            if loc == ORIGIN + '/research/':
                from research_pages import RESEARCH_INDEX_REVISED
                self.assertGreaterEqual(lastmod, RESEARCH_INDEX_REVISED)
                latest_change = max(newest, RESEARCH_INDEX_REVISED)
            if lastmod is None:
                from artifact_verification import verify_undated_research_metadata
                verify_undated_research_metadata(self.dist, loc, context['graph'])
                continue
            lastmods[loc] = lastmod
            self.assertRegex(lastmod, r"^\d{4}-\d{2}-\d{2}$")
            if loc in legacy:
                self.assertGreaterEqual(lastmod, self.data["meta"]["as_of"], loc)
            if loc in notice_locs:
                self.assertGreaterEqual(lastmod, observed_day, loc)
                self.assertLessEqual(lastmod, max(latest_change, observed_day), loc)
                page = self.dist / loc.removeprefix(ORIGIN).lstrip('/') / 'index.html'
                self.assertIn(f'"dateModified":"{lastmod}"', page.read_text(), loc)
            elif loc in consulting_locs:
                expected = sp.CONSULTING_HUB_REVISED if loc == ORIGIN + '/consulting/' else sp.CONSULTING_REVISED
                self.assertEqual(lastmod, expected, loc)
                page = self.dist / urlsplit(loc).path.lstrip('/') / 'index.html'
                html = page.read_text()
                self.assertIn(f'"dateModified":"{lastmod}"', html, loc)
                if loc == ORIGIN + '/consulting/':
                    self.assertEqual(html.count('id="team-experience"'), 1)
                    self.assertEqual(html.count('id="founder-experience"'), 1)
                    self.assertIn('>Team experience</h2>', html)
                    self.assertNotIn('>Founder experience</h2>', html)
            elif loc in (ORIGIN + '/method/', ORIGIN + '/contact/'):
                self.assertEqual(lastmod, max(sp.SITE_REVISED, self.data['meta']['as_of'], about_review))
            elif loc == ORIGIN + '/privacy/':
                self.assertEqual(lastmod, sp.PRIVACY_REVISED)
                self.assertIn(f'"dateModified":"{lastmod}"', (self.dist / 'privacy/index.html').read_text())
            else:
                self.assertLessEqual(lastmod, latest_change, loc)
        self.assertEqual(lastmods[ORIGIN + "/"], home_modified)
        self.assertIn(f'last-updated: "{home_modified}"', (self.dist / "index.md").read_text().splitlines())
        # Events reviewed after the dataset change the pages that show them, and dateModified agrees with lastmod.
        for cid in {e["company_id"] for e in self.events["events"]} | {r for e in self.events["events"] for r in e["related_company_ids"]}:
            self.assertGreaterEqual(lastmods[f"{ORIGIN}/company/{cid}/"], reviewed, cid)
        for path in self.indexable_files():
            canonical = PageFacts(path.read_text()).canonicals[0]
            self.assertIn(f'"dateModified":"{lastmods[canonical]}"', path.read_text(), canonical)

    def test_consulting_pages_use_their_own_urls_and_expected_assets(self):
        for route in CONSULTING_PAGES:
            with self.subTest(route=route):
                page = self.dist / route.lstrip('/') / 'index.html'
                facts = PageFacts(page.read_text())
                self.assertEqual(facts.canonicals, [ORIGIN + route])
                self.assertEqual(len(facts.headings), 1)
                self.assertTrue(facts.headings[0].strip())
                markdown = self.dist / (route.strip('/') + '.md')
                self.assertIn(f'canonical: "{ORIGIN}{route}"', markdown.read_text())
                for document in (page.read_text(), markdown.read_text()):
                    self.assertEqual(document.count('You’ll get a reply within two business days.'), 1)
                if route == CONSULTING_HUB:
                    for document in (page.read_text(), markdown.read_text()):
                        self.assertIn('AI Acceptance Review', document)
                        self.assertIn('$7,500', document)
                        self.assertIn('up to 30 scenarios for one workflow', document)
                        self.assertIn('one retest of the failed cases after fixes', document)
                    self.assertEqual(page.read_text().count('id="ai-acceptance-review"'), 1)

                legacy = route == CONSULTING_RLHF
                css = '/consulting.css' if legacy else '/consulting-services.css'
                js = '/consulting-inquiry.js' if legacy else '/consulting-services.js'
                self.assertIn(css, [link.get('href') for link in facts.links if link.get('rel') == 'stylesheet'])
                self.assertIn(js, [script.get('src') for script in facts.scripts])
                self.assertTrue((self.dist / css.lstrip('/')).is_file())
                self.assertTrue((self.dist / js.lstrip('/')).is_file())
                fonts = ['/assets/fonts/instrument-serif-regular.woff2']
                if not legacy: fonts.append('/assets/fonts/instrument-serif-italic.woff2')
                preloads = [link for link in facts.links if link.get('rel') == 'preload']
                self.assertEqual([link['href'] for link in preloads], fonts)
                for link in preloads:
                    self.assertEqual((link['as'], link['type']), ('font', 'font/woff2'))
                    self.assertIn('crossorigin', link)
                    self.assertTrue((self.dist / link['href'].lstrip('/')).is_file())

    def test_consulting_pages_share_their_own_picture(self):
        alt = 'ScienceToStartup consulting: AI implementation and workflow automation.'
        for route in CONSULTING_PAGES:
            with self.subTest(route=route):
                meta = PageFacts((self.dist / route.strip('/') / 'index.html').read_text()).meta
                self.assertEqual(meta['og:image'], ORIGIN + '/assets/share/consulting-1200x630.png')
                self.assertEqual((meta['og:image:type'], meta['og:image:width'], meta['og:image:height']), ('image/png', '1200', '630'))
                self.assertEqual(meta['twitter:card'], 'summary_large_image')
                self.assertEqual((meta['og:image:alt'], meta['twitter:image:alt']), (alt, alt))

    def test_consulting_fallback_faces_are_scaled_to_the_headline_font(self):
        """A fallback face takes the ascent (990) and descent (310) of Instrument Serif's 1,000-unit em, so its lines are as tall."""
        faces = {}
        for name in ('consulting.css', 'consulting-services.css'):
            css = (ROOT / 'web' / name).read_text()
            self.assertIn('--print-display: "Instrument Serif", "Instrument Georgia", "Instrument Noto", "Instrument Times", Georgia, serif;', css)
            faces[name] = {}
            for block in re.findall(r'@font-face \{(.*?)\}', css, re.S):
                rules = dict(re.findall(r'([a-z-]+): ([^;]+);', block))
                if 'local(' not in rules['src']: continue
                face = (rules['font-family'].strip('"'), rules.get('font-style', 'normal'))
                scale, ascent, descent = (float(rules[key].rstrip('%')) for key in ('size-adjust', 'ascent-override', 'descent-override'))
                self.assertAlmostEqual(scale * ascent / 100, 99, delta=.05, msg=(name, face))
                self.assertAlmostEqual(scale * descent / 100, 31, delta=.05, msg=(name, face))
                self.assertEqual(rules['line-gap-override'], '0%', (name, face))
                faces[name][face] = (rules['src'], scale)
        families = ('Instrument Georgia', 'Instrument Noto', 'Instrument Times')
        single_headlines = {('Instrument Georgia Wide', 'italic'), ('Instrument Times Narrow', 'italic'), ('Instrument Times Readiness', 'normal'), ('Instrument Times Readiness', 'italic')}
        self.assertEqual(set(faces['consulting-services.css']), {(family, style) for family in families for style in ('normal', 'italic')} | single_headlines)
        self.assertEqual(faces['consulting.css'], {face: value for face, value in faces['consulting-services.css'].items() if face[1] == 'normal' and face not in single_headlines})
        sources = ' '.join(source for source, _ in faces['consulting-services.css'].values())
        for font in ('Georgia', 'Georgia Italic', 'Noto Serif', 'Noto Serif Italic', 'Times New Roman', 'Times New Roman Italic', 'Liberation Serif', 'Liberation Serif Italic'):
            self.assertIn(f'local("{font}")', sources)

    def test_rlhf_page_keeps_the_original_downloads(self):
        page = self.dist / CONSULTING_RLHF.lstrip('/') / 'index.html'
        links = {urlsplit(anchor.get('href', '')).path for anchor in PageFacts(page.read_text()).anchors}
        for name in ('capability-statement.pdf', 'invoice-agent-evaluation-report.pdf',
                     'invoice-agent-evaluation-source.zip', 'consulting-proposal-and-vendor-templates.zip'):
            with self.subTest(download=name):
                href = CONSULTING_HUB + name
                self.assertIn(href, links)
                self.assertEqual((self.dist / href.lstrip('/')).read_bytes(),
                                 (ROOT / 'web/consulting-downloads' / name).read_bytes())

    def test_index_page_groups_every_company_and_links_the_app(self):
        text = (self.dist / "companies/index.html").read_text()
        facts = PageFacts(text)
        self.assertEqual(facts.canonicals, [ORIGIN + "/companies/"])
        for cid in self.companies: self.assertIn(f'href="{ORIGIN}/company/{cid}/"', text, cid)
        compare_links = [a["href"] for a in facts.anchors if "directory-compare" in a.get("class", "").split()]
        expected_comparisons = [f"/explore/#compare/{cid}" for cid in self.companies]
        self.assertCountEqual(compare_links, ["/explore/#compare", *expected_comparisons])
        labels = sp.read_js_object(ROOT / "web/editorial.js", "GROUP_LABELS")
        for group in {e["primary_offering"] for e in self.editorial.values()}:
            slug = re.sub(r"[^a-z0-9]+", "-", group.lower()).strip("-")
            self.assertIn(slug, facts.ids, group)
            self.assertIn(f'<h2 id="{slug}" tabindex="-1">{labels.get(group, group).replace("&", "&amp;")}</h2>', text)
            self.assertIn(f'<section class="directory-section" data-group="{slug}">', text)
        nonprofits = sum(1 for e in self.editorial.values() if e["primary_offering"] == "Nonprofit research")
        cards = re.findall(r'<li class="directory-company" data-company="([^"]+)"', text)
        self.assertCountEqual(cards, [page.parent.name for page in (self.dist / "company").glob("*/index.html")])
        self.assertEqual(len(cards), self.directory_count)
        self.assertIn(f"{sp.count_word(nonprofits)} of the {len(cards)} companies are nonprofit research groups.", text)
        self.assertIn(f'aria-live="polite">{len(cards)} companies</p>', text)
        self.assertIn(f'<strong data-count="companies">{len(cards)}</strong>', (self.dist / "index.html").read_text())
        self.assertIn(f"profiles of all {len(cards)} companies", (self.dist / "404.html").read_text())

    def test_index_states_coverage_limits(self):
        text = (self.dist / "companies/index.html").read_text()
        self.assertIn("The guide covers selected companies.", text)
        method = (self.dist / "method/index.html").read_text()
        method_coverage = re.search(r'<details class="method-detail" id="coverage-notes">.*?</details>', method, re.S).group(0)
        compiled = sp.format_date(self.data["meta"]["as_of"])
        self.assertIn(f'Historical company dataset v{self.data["dataset_version"]} · research compiled {compiled}', method_coverage)
        self.assertIn(f'This dataset covers {len(self.companies)} company profiles and {len(self.data["sources"])} source records.', method_coverage)
        self.assertIn(f'Browse the <a href="{ORIGIN}/companies/" data-disclosure-return>current company directory</a> for newer profiles.', method_coverage)
        count = len(self.current_companies["entries"])
        supplemental = '<a href="/current-companies.json">Supplemental records for ' + str(count) + ' added companies (JSON)</a>'
        self.assertEqual(text.count('href="/current-companies.json"'), 1)
        coverage = re.search(r'<details class="directory-scope">.*?</details>', text, re.S).group(0)
        self.assertIn(supplemental, coverage)
        self.assertIn(f'Choose up to three of {len(self.companies)} historical profiles in Compare.', coverage)
        for addition in self.current_companies["entries"]:
            slug = addition["entity_id"]
            card = text.split(f'<li class="directory-company" data-company="{slug}"', 1)[1].split('</section></li>', 1)[0]
            self.assertIn(f'href="{ORIGIN}/company/{slug}/"', card)
            for source in addition["sources"]:
                self.assertIn(f'href="{html.escape(source["url"], quote=True)}"', card)
        missing = re.search(r"Firms not yet listed in this directory include ([^<]+)", text).group(1)
        self.assertEqual(missing, "Uber AI Solutions.")
        listed = {part for name in re.findall(r' data-search-name="([^"]+)"', text) for part in html.unescape(name).casefold().split(" / ")}
        self.assertFalse(listed & {name.casefold() for name in sp.NOT_YET_PROFILED})
        footer = self.footer(self.dist / "companies/index.html")
        self.assertIn("Company names and logos belong to their owners and identify them here.", footer)
        self.assertIn('<summary>Credits</summary>', footer)

    def test_company_pages_link_breadcrumbs_group_and_every_peer(self):
        labels = sp.read_js_object(ROOT / "web/editorial.js", "GROUP_LABELS")
        for cid, text in self.pages.items():
            group = self.editorial[cid]["primary_offering"]
            slug = re.sub(r"[^a-z0-9]+", "-", group.lower()).strip("-")
            crumbs = re.search(r'<nav class="crumbs[^"]*" aria-label="Breadcrumb">(.*?)</nav>', text).group(1)
            self.assertIn(f'href="{ORIGIN}/companies/#{slug}">{labels.get(group, group).replace("&", "&amp;")}</a>', crumbs, cid)
            peers = [p for p, e in self.editorial.items() if e["primary_offering"] == group and p != cid]
            related = text.split('<h2 id="related">', 1)[1].split("</ul>", 1)[0]
            self.assertEqual(sorted(re.findall(r'/company/([^/]+)/"', related)), sorted(peers), cid)

    def test_header_footer_and_icons_are_shared_by_every_page(self):
        expected_nav = [f"{ORIGIN}{route}" for route in (
            "/daily/", "/research/", "/courses/", "/consulting/", "/companies/", "/work/", "/method/#about",
        )]
        for path in self.html_files():
            text, label = path.read_text(), str(path.relative_to(self.dist))
            facts = PageFacts(text)
            nav = re.search(r'<nav class="site-nav" aria-label="Main">(.*?)</nav>', text).group(1)
            self.assertEqual(re.findall(r'href="([^"]+)"', nav), expected_nav, label)
            self.assertIn("Site map", facts.navs, label)
            icons = [l for l in facts.links if "icon" in str(l.get("rel"))]
            self.assertEqual([(l.get("rel"), l.get("href")) for l in icons], ICONS, label)
            self.assertEqual(icons[0].get("type"), "image/svg+xml", label)
            self.assertIn(f'href="{ORIGIN}/method/#corrections"', text, label)
            # Publisher navigation follows the house style; exact third-party
            # source titles and scientific qualifications retain their wording.
            for chrome in re.findall(r'<(?:header|footer)\b.*?</(?:header|footer)>', text, re.S):
                self.assertNotIn("—", chrome, label)
            for anchor in facts.anchors:
                href = anchor.get("href", "")
                if href.startswith("http") and not href.startswith(ORIGIN): self.assertEqual(anchor.get("class"), "ext", (label, href))
                if href.startswith(ORIGIN): self.assertNotEqual(anchor.get("class"), "ext", (label, href))
        self.assertIn('aria-current="page">Companies<', (self.dist / "companies/index.html").read_text())
        self.assertIn('aria-current="true">Companies<', self.pages["mercor"])
        self.assertIn('aria-current="page">Paid work<', (self.dist / "work/index.html").read_text())
        for route in CONSULTING_PAGES:
            with self.subTest(route=route):
                current = 'page' if route == CONSULTING_HUB else 'location'
                text = (self.dist / route.lstrip('/') / 'index.html').read_text()
                self.assertIn(f'href="{ORIGIN}{CONSULTING_HUB}" aria-current="{current}">Consulting<', text)

    def test_footer_links_are_big_enough_to_tap_on_phones(self):
        """Coordinator C5: footer links were 16 px tall on phones; at 700 px and below each one is at least 44 px."""
        phone = re.search(r"@media\(max-width:700px\)\{(.*?)\}\}", sp.STYLE).group(1)
        self.assertIn(".site-footer li a{display:inline-flex;align-items:center;min-height:44px", phone)

    def test_header_main_and_footer_share_one_column(self):
        inset = re.search(r"\.site-header\{[^}]*padding:0 ([^;}]+)", sp.STYLE).group(1)
        self.assertIn(f"main,.site-footer{{margin:0 {inset}}}", sp.STYLE)
        self.assertIn("max(var(--gutter),calc((100% - var(--content))/2))", inset)

    def test_footer_names_publisher_disclosure_and_corrections(self):
        about = re.search(r'<article[^>]*\bid="about"[^>]*>.*?</article>', (ROOT / "web/index.html").read_text(), re.S).group(0)
        disclosure = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<strong>Disclosure\.</strong>\s*(.*?)</p>", about, re.S).group(1))).replace("’", "'")
        # Complete disclosures remain on About; every footer links directly there.
        self.assertEqual(sp.DISCLOSURE, " ".join(disclosure.replace(sp.WORK_DISCLOSURE, "").split()))
        # The owner's one-line disclosure, word for word, in both About texts (the app's About panel and /method/).
        method_about = re.search(r'<details[^>]*\bid="disclosures"[^>]*>.*?</details>', (self.dist / "method/index.html").read_text(), re.S).group(0)
        for label, text in (("web/index.html#about", about), ("method/index.html#about", method_about)):
            self.assertIn(sp.WORK_DISCLOSURE, " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).replace("’", "'").split()), label)
            self.assertEqual(text.count("A.Team"), 1, label)
        for path in self.html_files():
            footer = self.footer(path)
            text = html.unescape(re.sub(r"<[^>]+>", "", footer))
            self.assertIn(sp.PUBLISHER_NAME, text, path)
            self.assertIn(f'<a href="{ORIGIN}/method/#disclosures">Disclosures</a>', footer, path)
            self.assertIn(f'<a href="{ORIGIN}/method/#corrections">Corrections</a>', footer, path)
            self.assertIn('<a class="ext" href="https://www.linkedin.com/company/sciencetostartup">LinkedIn</a>', footer, path)
            self.assertIn(f'<a href="{ORIGIN}/daily/feed.xml" aria-label="RSS feed for the Daily scan">RSS</a>', footer, path)
        self.assertIn(sp.DISCLOSURE, html.unescape(re.sub(r"<[^>]+>", "", method_about)))

    def test_head_tags_make_every_page_share_ready(self):
        for path in self.indexable_files() + [self.dist / "404.html"]:
            facts, label = PageFacts(path.read_text()), str(path.relative_to(self.dist))
            meta = facts.meta
            self.assertLessEqual(len(facts.title), sp.TITLE_LIMIT, label)
            self.assertLess(len(facts.title), 60, label)
            self.assertLessEqual(len(meta["description"]), sp.DESCRIPTION_LIMIT, label)
            self.assertTrue(meta["description"].endswith("."), label)
            self.assertNotIn("…", meta["description"], label)
        for path in self.indexable_files() + [self.dist / "index.html"]:
            meta, label = PageFacts(path.read_text()).meta, str(path.relative_to(self.dist))
            self.assertEqual(meta["og:image"], sp.SHARE_IMAGE, label)
            self.assertEqual((meta["og:image:width"], meta["og:image:height"]), ("1200", "630"), label)
            self.assertEqual(meta["twitter:card"], "summary_large_image", label)
            self.assertTrue(meta["og:image:alt"] and meta["twitter:image:alt"] == meta["og:image:alt"], label)
        for path in self.indexable_files():
            facts, label = PageFacts(path.read_text()), str(path.relative_to(self.dist))
            meta = facts.meta
            self.assertEqual((meta["og:title"], meta["twitter:title"]), (facts.title, facts.title), label)
            self.assertEqual((meta["og:description"], meta["twitter:description"]), (meta["description"], meta["description"]), label)
            self.assertEqual(meta["og:image:alt"], sp.SHARE_ALT, label)

    def test_share_image_and_icons_are_the_right_files(self):
        for url in (sp.SHARE_IMAGE, sp.CONSULTING_SHARE_IMAGE):
            image = (self.dist / url.replace(ORIGIN + "/", "")).read_bytes()
            self.assertEqual(image[:8], b"\x89PNG\r\n\x1a\n", url)
            self.assertEqual(png_size(image), (1200, 630), url)
            self.assertLess(len(image), 100_000, url)
        self.assertFalse((self.dist / "assets/og").exists(), "the older share card with a typed company count is gone")
        self.assertFalse((self.dist / "assets/icon-192.png").exists())
        self.assertTrue((self.dist / "assets/favicon.svg").read_text().lstrip().startswith("<svg"))
        self.assertEqual(png_size((self.dist / "assets/favicon-48.png").read_bytes()), (48, 48))
        touch = (self.dist / "assets/apple-touch-icon.png").read_bytes()
        self.assertEqual(png_size(touch), (180, 180))
        self.assertIn(touch[25], (0, 2), "the Apple touch icon is opaque")
        ico = (self.dist / "favicon.ico").read_bytes()
        reserved, kind, count = struct.unpack("<HHH", ico[:6])
        self.assertEqual((reserved, kind), (0, 1))
        sizes = []
        for index in range(count):
            width, height, _, _, _, _, size, offset = struct.unpack("<BBBBHHII", ico[6 + 16 * index: 22 + 16 * index])
            self.assertEqual(ico[offset:offset + 8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(png_size(ico[offset:]), (width or 256, height or 256))
            sizes.append(width)
        self.assertEqual(sorted(sizes), [16, 32, 48])

    def test_home_head_names_the_site_and_publisher(self):
        text = (self.dist / "index.html").read_text()
        head = text.split("</head>", 1)[0]
        self.assertEqual(PageFacts(head).canonicals, [ORIGIN + "/"])
        self.assertNotIn("data:image/svg+xml", head.split("<style>", 1)[0])
        nodes = ld_nodes(head)
        website = next(node for node in nodes if node.get("@type") == "WebSite")
        self.assertEqual((website["@type"], website["@id"], website["url"], website["name"]), ("WebSite", ORIGIN + "/#website", ORIGIN + "/", "ScienceToStartup"))
        self.assertIn(f"{self.directory_count} AI data companies", website["description"])
        # One publisher, the Person, defined once on the page; every other node names it by @id.
        people = [node for node in nodes if node.get("@type") == "Person"] + [value for node in nodes for value in node.values() if isinstance(value, dict) and value.get("@type") == "Person"]
        self.assertEqual([(p["@id"], p["name"]) for p in people], [(sp.PUBLISHER["@id"], sp.PUBLISHER_NAME)])
        self.assertEqual(people[0], sp.PUBLISHER)
        published_identity = json.loads((self.dist / "public-identity.json").read_bytes())
        self.assertEqual(sp.publisher_node(published_identity), people[0])
        # One dataset identity (APPLY-BRIEF): the home page's Dataset node, which /method/ describes under the same @id and name.
        datasets = [node for node in nodes if node.get("@type") == "Dataset"]
        self.assertEqual([d["@id"] for d in datasets], [sp.DATASET_ID])
        self.assertEqual((datasets[0]["name"], datasets[0]["license"]), (sp.DATASET_NAME, sp.DATA_LICENSE))
        for node in nodes:
            for key in ("publisher", "creator"):
                if key in node: self.assertEqual(node[key]["@id"], sp.PUBLISHER["@id"], (node.get("@type"), key))
        self.assertNotIn("dated source", json.dumps(nodes), "each figure links to its source; not every source is dated")

    def test_only_publisher_correction_contact_appears_on_native_pages(self):
        for path in self.public_files():
            text = path.read_text()
            if path.relative_to(self.dist).as_posix() == "method/index.html":
                pattern = r'<aside\b[^>]*\bid="corrections"[^>]*>.*?</aside>'
                contact = re.search(pattern, text, re.S).group(0)
                self.assertEqual(set(EMAIL.findall(contact)), {"musa@sciencetostartup.com"})
                self.assertNotIn("hidden", contact.split(">", 1)[0])
                hrefs = [anchor.get("href") for anchor in PageFacts(contact).anchors]
                mail, = (urlsplit(href) for href in hrefs if href.startswith("mailto:"))
                self.assertEqual(mail.path, sp.CORRECTION_EMAIL)
                self.assertIn("Record ID or page link", parse_qs(mail.query)["body"][0])
                self.assertIn(f"{ORIGIN}/research/corrections/", hrefs)
                self.assertIn(f'{sp.PUBLIC_IDENTITY["repository"]["url"]}/issues/new?template=correction.yml', hrefs)
                text = re.sub(pattern, "", text, flags=re.S)
            self.assertIsNone(EMAIL.search(text), str(path.relative_to(self.dist)))

    def test_manifest_covers_the_static_pages(self):
        manifest = json.loads((self.dist / "manifest.json").read_text())["sha256"]
        for name in ("sitemap.xml", "companies/index.html", "company/mercor/index.html", "work/index.html", "method/index.html", "404.html", "favicon.ico", "assets/favicon.svg", "assets/favicon-48.png", "assets/apple-touch-icon.png", "assets/share/sciencetostartup-1200x630.png", "assets/share/consulting-1200x630.png"): self.assertIn(name, manifest)
        company_pages = {path.relative_to(self.dist).as_posix()
                         for path in (self.dist / "company").rglob("index.html")}
        self.assertIn("company/afterquery/work-sources/index.html", company_pages)
        self.assertEqual({name for name in manifest if name.startswith("company/") and name.endswith("/index.html")},
                         company_pages)

    def test_afterquery_native_source_index_preserves_the_original_citations(self):
        prefix = "company/afterquery/"
        index_route = "/" + prefix + "work-sources/"
        profile = self.pages["afterquery"]
        self.assertIn(index_route, {link.get("href") for link in PageFacts(profile).anchors})
        index = (self.dist / index_route.lstrip("/") / "index.html").read_text()
        self.assertEqual(PageFacts(index).canonicals, [ORIGIN + index_route])
        expected = {source["id"]: source["url"] for source in self.data["sources"]
                    if source.get("company_id") == "afterquery" and sp.is_web_url(source.get("url"))}
        rows = []
        for page in (profile, index):
            entries = re.findall(r'<li\b[^>]*\bdata-native-source="([^"]+)"><a\b[^>]*\bhref="([^"]+)"', page)
            self.assertTrue(entries)
            rows.extend((html.unescape(sid), html.unescape(url)) for sid, url in entries)
        self.assertEqual(len(rows), len(expected))
        self.assertEqual(dict(rows), expected)

    def test_static_pages_are_reproducible(self):
        with tempfile.TemporaryDirectory(prefix="static-pages-again-") as temp:
            again = Path(temp)
            build(self.data, again)
            for path in self.public_files():
                relative = path.relative_to(self.dist)
                self.assertEqual(path.read_bytes(), (again / relative).read_bytes(), str(relative))

    def test_mobile_tables_keep_their_headers_for_screen_readers(self):
        self.assertNotIn("thead{display:none}", sp.STYLE)
        self.assertIn("td[data-label]::before", sp.STYLE)
        for path in self.html_files():
            for cell in re.findall(r"<td\b[^>]*>", path.read_text()): self.assertIn("data-label=", cell, str(path.relative_to(self.dist)))

    def test_visits_are_counted_only_by_cloudflare(self):
        """Cloudflare Web Analytics counts visits at the edge. Both About disclosures say so explicitly,
        and no built file carries the GoatCounter seam it replaced."""
        about = re.search(r'<article[^>]*\bid="about"[^>]*>.*?</article>', (ROOT / "web/index.html").read_text(), re.S).group(0)
        method_about = re.search(r'<details\b[^>]*\bid="disclosures"[^>]*>.*?</details>', (self.dist / "method/index.html").read_text(), re.S).group(0)
        self.assertEqual(sp.VISITS_NOTE, "Visits are counted by Cloudflare Web Analytics, which sets no cookies.")
        for label, text in (("web/index.html#about", about), ("method/index.html#disclosures", method_about)):
            personal = re.search(r"<p><strong>Personal data and removal\.</strong>(.*?)</p>", text, re.S).group(1)
            self.assertEqual(plain(personal).count(sp.VISITS_NOTE), 1, label)
            self.assertNotIn("hidden", personal, label)
        seam = ("goatcounter", "gc.zgo.at", "sts-analytics", "analytics_url", "analytics_endpoint", "analytics-note", "lab-inquiry", "lab-cta", "trackpageview")
        for path in sorted(p for p in self.dist.rglob("*") if p.is_file() and p.suffix in ("", ".html", ".js", ".css", ".json", ".csv", ".xml", ".txt")):
            text = path.read_text().lower()
            for name in seam: self.assertNotIn(name, text, str(path.relative_to(self.dist)))

    def test_both_hosts_send_the_same_headers(self):
        """web/_headers (Cloudflare) and vercel.json carry one policy: Cloudflare Web Analytics allowed, hashed scripts cached for a year, SQLite typed."""
        expected = (ROOT / "web/_headers").read_bytes() + (ROOT / "web/discovery/headers").read_bytes()
        lines = expected.decode().splitlines()
        rules, path, removals = {}, None, []
        for index, line in enumerate(lines):
            if line and not line.startswith(" "): path = line.strip(); rules[path] = {}
            elif line.strip().startswith("! "):
                removals.append((path, line.strip(), lines[index+1].split(": ", 1)[0].strip()))
            elif line.strip(): key, value = line.strip().split(": ", 1); rules[path][key] = value
        self.assertEqual(removals, [("/observatory/", "! Content-Security-Policy", "Content-Security-Policy")])
        vercel = {rule["source"]: {h["key"]: h["value"] for h in rule["headers"]} for rule in json.loads((ROOT / "vercel.json").read_text())["headers"]}
        self.assertEqual(vercel["/(.*)"], rules["/*"])
        policy = rules["/*"]["Content-Security-Policy"]
        feed = "https://raw.githubusercontent.com/tirtilaklak/sciencetostartup/observatory-data/feed.json"
        self.assertEqual(expected.count(b"raw.githubusercontent.com"), 1)
        self.assertEqual((ROOT / "vercel.json").read_text().count("raw.githubusercontent.com"), 1)
        self.assertEqual(rules["/observatory/"], {"Content-Security-Policy": policy.replace(
            "https://cloudflareinsights.com;", "https://cloudflareinsights.com " + feed + ";")})
        self.assertEqual(vercel["/observatory/"], rules["/observatory/"])
        self.assertNotIn("raw.githubusercontent.com", policy)
        directives = {name: values for name, *values in (part.split() for part in policy.split(";"))}
        self.assertIn("https://static.cloudflareinsights.com", directives["script-src"])
        self.assertIn("https://cloudflareinsights.com", directives["connect-src"])
        for host in ("gc.zgo.at", "goatcounter"): self.assertNotIn(host, policy.lower())
        self.assertEqual(rules["/js/*"]["Cache-Control"], "public, max-age=31536000, immutable")
        self.assertEqual(vercel["/js/(.*)"]["Cache-Control"], "public, max-age=31536000, immutable")
        self.assertEqual(rules["/*.sqlite"]["Content-Type"], "application/vnd.sqlite3")
        self.assertEqual(vercel["/(.*)\\.sqlite"]["Content-Type"], "application/vnd.sqlite3")
        for path in ("/", "/index.md", "/404.md", "/agents.md", "/llms.txt", "/research/llms.txt", "/publication/report.md", "/.well-known/ard.json"):
            self.assertEqual(vercel[path], rules[path], path)
        self.assertEqual((self.dist / "_headers").read_bytes(), expected)

    def test_markdown_guide_and_recovery_resources_resolve_in_the_artifact(self):
        for name in ('index.md', '404.md'):
            content = (self.dist / name).read_text(encoding='utf-8')
            if name == '404.md':
                self.assertEqual(content, (ROOT / 'web/discovery' / name).read_text(encoding='utf-8'))
            else:
                self.assertIn('# The business of AI training data', content)
            links = re.findall(r'\[[^\]]+\]\(([^)]+)\)', content)
            self.assertTrue(links, name)
            for href in links:
                with self.subTest(resource=name, href=href):
                    url = urlsplit(href)
                    if name == 'index.md' and href == ORIGIN + '/courses/':
                        self.assertIn('href="/courses/"', (self.dist / 'index.html').read_text())
                        continue
                    if not href.startswith(ORIGIN + '/'):
                        self.assertEqual(url.scheme, 'https')
                        self.assertIn(href, (self.dist / 'index.html').read_text())
                        continue
                    target = self.dist / url.path.lstrip('/')
                    if target.is_dir():
                        target /= 'index.html'
                    self.assertTrue(target.is_file())
                    if url.fragment:
                        self.assertIn(f'id="{url.fragment}"', target.read_text(encoding='utf-8'))

    def test_static_http_markdown_discovery_and_missing_page_status(self):
        with Server(('127.0.0.1', 0), preview_handler(self.dist)) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            self.addCleanup(thread.join)
            try:
                for path, status, media, file in (
                    ('/', 200, 'text/html', 'index.html'),
                    ('/index.md', 200, 'text/markdown', 'index.md'),
                    ('/deep/missing.md', 404, 'text/html', '404.html'),
                    ('/404.md', 200, 'text/markdown', '404.md'),
                    ('/publication/report.md', 200, 'text/markdown', 'publication/report.md'),
                ):
                    for method in ('GET', 'HEAD'):
                        with self.subTest(path=path, method=method):
                            conn = HTTPConnection(*server.server_address, timeout=3)
                            try:
                                conn.request(method, path, headers={'Accept': 'text/markdown', 'Accept-Encoding': 'gzip'})
                                response = conn.getresponse()
                                content = response.read()
                                self.assertEqual(response.status, status)
                                self.assertEqual(response.headers.get_content_type(), media)
                                self.assertEqual(response.headers['Content-Encoding'], 'gzip')
                                self.assertEqual(response.headers['Vary'], 'Accept-Encoding')
                                if method == 'HEAD':
                                    self.assertEqual(content, b'')
                                else:
                                    self.assertEqual(gzip.decompress(content), (self.dist / file).read_bytes())
                                if path == '/':
                                    self.assertIn('</index.md>; rel="alternate"; type="text/markdown"', response.headers['Link'])
                                if path == '/404.md':
                                    self.assertEqual(response.headers['X-Robots-Tag'], 'noindex')
                            finally:
                                conn.close()
            finally:
                server.shutdown()
        for name, target in (('index.html', '/index.md'), ('404.html', '/404.md')):
            facts = PageFacts((self.dist / name).read_text())
            self.assertTrue(any(link.get('rel') == 'alternate' and link.get('href') == target
                                and link.get('type') == 'text/markdown' for link in facts.links), name)

    # Figures follow the app's rules (red-team RED-1, RED-2, RED-3, RED-10, RED-11, RED-13 and IA-11)

    def test_static_rules_match_the_app_code_in_node(self):
        node = shutil.which("node")
        if not node: self.skipTest("Node is not installed")
        self.assertIn(APP_RULE, (ROOT / "web/app.js").read_text(), "eligibleMetrics changed in web/app.js; update Research.eligible and static_pages.exclusion")
        modules = ["web/search-core.js", "web/app.js", "web/editorial.js", "web/work-core.js", "web/work-v3.js"] + ["web/" + name for name in PRESENTATION_JS]
        result = subprocess.run([node, "-e", APP_RULES, str(ROOT), json.dumps(modules)], capture_output=True, text=True, timeout=120)
        self.assertEqual(result.returncode, 0, result.stderr[-2000:])
        app = json.loads(result.stdout)
        self.assertEqual(sp.read_js_object(ROOT / "web/app.js", "FINANCIAL_HEADLINES"), app["financial"])
        self.assertEqual(sp.read_js_object(ROOT / "web/editorial.js", "GROUP_LABELS"), app["groups"])
        for name, slug in app["slugs"].items(): self.assertEqual(sp.group_slug(name), slug, name)
        self.assertEqual(sorted(self.metrics, key=sp.locale_key), app["ids"])
        self.assertEqual(sorted([c["name"] for c in self.data["companies"]] + [r["role"] for r in self.routes], key=sp.locale_key), app["names"])
        for cid in self.companies:
            headline = self.research.headline(cid)
            self.assertEqual(headline["id"] if headline else None, app["headlines"][cid], cid)
            for kind, ids in app["eligible"][cid].items(): self.assertEqual([m["id"] for m in self.research.ranked(cid, kind)], ids, (cid, kind))
        for mid, expected in app["metrics"].items():
            metric = self.metrics[mid]
            self.assertEqual(sp.date_rank(metric["as_of"]), expected["rank"], mid)
            self.assertEqual(sp.financial_period(metric), expected["period"], mid)
            self.assertEqual(self.research.scope_text(metric["segment_scope"], metric["company_id"]), expected["scope"], mid)
            if expected["compact"] is not None: self.assertEqual(sp.number_text(metric["value"]), expected["compact"], mid)
            for field, key in (("display_basis", "basis"), ("display_label", "label")): self.assertEqual(self.research.correction(metric, field), expected[key], (mid, field))
            if expected["currentPeriod"]: self.assertEqual(self.research.correction(metric, "display_period"), expected["currentPeriod"], mid)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_printed_text_matches_the_app_wording(self):
        """Research fields go through the Python port of publicText; sidecar copy must already be in final form."""
        research = sorted({row[field] for table, fields in sp.REWORDED_FIELDS.items() for row in self.data[table] for field in fields if isinstance(row.get(field), str)})
        load = lambda name: json.loads((ROOT / "data" / name).read_text())
        editorial, profiles, work = load("editorial.json")["entries"], load("profile-content.json")["entries"], load("work-routes.json")["routes"]
        sidecar = {c["name"] for c in self.data["companies"]}
        sidecar |= {e.get(field) for e in editorial for field in ("summary", "primary_offering", "precise_category")}
        sidecar |= {p.get(field) for entry in profiles for p in entry.get("products", []) for field in ("name", "description")}
        sidecar |= {r.get(field) for r in work for field in ("role", "pay_label")}
        sidecar |= {e[field] for e in self.events["events"] for field in ("title", "detail", "status")} | {s["publisher"] for e in self.events["events"] for s in e["sources"]}
        sidecar = sorted(text for text in sidecar if isinstance(text, str) and text)
        strings = research + sidecar
        shown = json.loads(subprocess.run(["node", "-e", APP_WORDING, str(ROOT / "web/app.js"), str(ROOT / "data/canonical.json")], input=json.dumps(strings), check=True, capture_output=True, text=True).stdout)
        self.assertGreater(len(sp.load_copy_edits()), 100)
        for text, app in zip(research, shown): self.assertEqual(self.say(text), app, text)
        for text, app in zip(sidecar, shown[len(research):]): self.assertEqual(text, app, "the app rewords this sidecar text; reword it at the source or pass it through public_wording")

    def test_key_figures_hold_only_eligible_figures_led_by_the_app_headline(self):
        for cid in self.companies:
            rows, pending, others = self.figures(cid)
            shown = [self.metrics[mid] for mid, _ in rows]
            for metric in shown:
                claim = self.research.claims[metric["claim_id"]]
                self.assertEqual(claim["status"], "supported", metric["id"])
                self.assertIn(metric.get("observation_status"), (None, "", "reported"), metric["id"])
                self.assertIsNot(metric.get("preferred_for_comparison"), False, metric["id"])
            headline = self.research.headline(cid)
            if headline: self.assertEqual(shown[0]["id"], headline["id"], cid)
            for kind in REVENUE_KINDS:
                same = [m for m in shown if m["kind"] == kind]
                self.assertTrue(all(m["id"] in self.reviewed_comparatives for m in same[1:]), (cid, kind))
                if headline and same and kind == headline["kind"]: self.assertEqual(same[0]["id"], headline["id"], cid)
            for mid, item in pending:
                self.assertNotIn(mid, [m["id"] for m in shown], cid)
                self.assertRegex(plain(item), r"In reported talks|Unverified|Conflicting reports", mid)
            for mid, item in others:
                self.assertNotIn(mid, [m["id"] for m in shown] + [m for m, _ in pending], cid)
                self.assertRegex(plain(item), r"\. (?:Forecast|Target|Older or partial figure)\.", mid)
            # Forecasts and targets never count as key figures (RED-10): they appear only in the list of other reported figures.
            listed = {mid for mid, _ in others}
            for mid in re.findall(r'data-metric="([^"]+)"', self.pages[cid]):
                if self.metrics[mid].get("observation_status") in ("forecast", "target"): self.assertIn(mid, listed, mid)

    def test_excluded_figures_are_listed_with_their_status(self):
        """Nothing reported silently disappears: a newer figure the app excludes is listed with its status in words."""
        eligible = lambda m: m.get("preferred_for_comparison") is not False and self.research.claims[m["claim_id"]]["status"] == "supported" and (not m.get("observation_status") or m["observation_status"] == "reported")
        found, shown = set(), 0
        for cid in self.companies:
            rows, pending, others = self.figures(cid)
            shown += len(rows)
            for mid, item in pending + others:
                self.assertFalse(eligible(self.metrics[mid]), (cid, mid))
                value, status = re.match(r"[^:]+: (.*?)(?: Historical)? · .*?\. ((?:In reported talks|Unverified|Conflicting reports|Forecast|Target|Older or partial figure))\.", plain(item)).groups()
                found.add((cid, value, status))
        self.assertGreater(shown, 100)
        self.assertLessEqual({("scale_ai", "$200M", "Unverified"), ("invisible", "more than $2B", "Unverified"), ("afterquery", "$3.2B", "In reported talks"), ("micro1", "$1B", "Target"), ("labelbox", "$189M", "Older or partial figure"), ("prolific", "$500M", "Forecast")}, found)
        self.assertNotIn("Not preferred", "".join(self.pages.values()))
        self.assertNotIn("DeepSWE pass@1, base", self.pages["afterquery"])

    def test_each_row_states_scope_date_grade_and_status(self):
        for cid in self.companies:
            for mid, row in self.figures(cid)[0]:
                metric, text = self.metrics[mid], plain(row)
                claim = self.research.claims[metric["claim_id"]]
                growth = self.reviewed_profile_growth.get(mid)
                scope = growth["scope_detail"] if growth else sp.figure_scope(self.research, metric, self.contexts.get(mid))
                self.assertIn(scope, text, mid)
                self.assertEqual("Historical" in text, bool(self.research.historical_year(metric)), mid)
                is_estimate = mid in self.reviewed_estimates or metric.get("reported_vs_estimated") == "estimated"
                self.assertEqual(bool(re.search(r'<span class="tag">(?:Third-party estimate|Estimate)</span>', row)), is_estimate, mid)
                self.assertIn(f'data-label="Grade">{claim["confidence"]}<', row, mid)
                if metric.get("gross_vs_net") == "gross": self.assertIn("gross", text, mid)
                if metric["kind"] in REVENUE_KINDS and metric.get("gross_vs_net") == "unspecified": self.assertIn("gross or net not stated", text, mid)
                extra = len(claim.get("source_ids", [])) - 1
                if extra > 0: self.assertIn(f"{extra} more source", text, mid)
                # The source line says when we read the page, in the app's words (B6: the lede promises a checked or recorded date).
                source, _ = sp.latest_source(self.research, metric)
                if source:
                    source = self.research.company_source(source)
                    prefix = {"checked": "Checked ", "summary_only": "Summary only, page not reviewed · recorded ",
                              "unverified": "Not checked again · recorded "}[source["retrieval_status"]]
                    self.assertIn(prefix + sp.format_date(source["accessed_on"]), text, mid)
                self.assertNotRegex(text, r"\b[a-z]+_[a-z_]+\b", mid)
                self.assertNotRegex(text, r"[$£€]-|\d{4}-\d{2}(?:-\d{2})?", mid)

    def test_rows_name_their_scope_and_revenue_period(self):
        taskus = dict(self.figures("taskus")[0])
        self.assertIn("AI Services service line", plain(taskus["taskus.metric.expansion-2"]))
        self.assertIn("FY2025", plain(taskus["taskus.metric.expansion-2"]))
        self.assertIn("Revenue growth year over year AI Services service line", plain(taskus["taskus.metric.expansion-11"]))
        prolific = dict(self.figures("prolific")[0])
        self.assertIn("One week; exact week-end unspecified", plain(prolific["prolific.metric.audit-1"]))

    def test_scale_leads_with_reported_revenue_not_the_unverified_run_rate(self):
        rows, pending, _ = self.figures("scale_ai")
        self.assertNotIn("$200M", "".join(plain(row) for _, row in rows))
        self.assertRegex(plain(rows[0][1]), r"^Revenue .*\$870M")
        self.assertIn(("scale_ai.claim.growth_metrics-3.metric-0"), dict(pending))
        self.assertIn("Annualized pace: $200M", plain(dict(pending)["scale_ai.claim.growth_metrics-3.metric-0"]))

    def test_red_team_regressions_stay_fixed(self):
        mercor_rows, mercor_pending, _ = self.figures("mercor")
        self.assertEqual(mercor_rows[0][0], "mercor.metric.oct14-major-financial-2")
        self.assertIn("gross (Sacra estimate)", plain(mercor_rows[0][1]))
        self.assertIn("mercor.metric.major-valuation_alternatives", [mid for mid, _ in mercor_pending])
        self.assertNotIn("$20B", "".join(plain(row) for _, row in mercor_rows))
        self.assertEqual(self.figures("turing")[0][0][0], "turing.metric.major-growth_metrics-1")
        toloka = [mid for mid, _ in self.figures("toloka")[0]]
        self.assertIn("toloka.metric.major-growth_metrics-1", toloka)
        self.assertNotIn("toloka.metric.major-growth_metrics-0", toloka)
        taskus = dict(self.figures("taskus")[0])
        self.assertIn("AI Services", plain(taskus["taskus.metric.expansion-2"]))
        appen = dict(self.figures("appen")[0])
        self.assertIn("$119.92M", plain(appen["appen.metric.major-financial_metrics-6"]))
        self.assertIn("appen.metric.major-growth_metrics-5", appen)
        for cid, mid in (("prolific", "prolific.metric.audit-2"), ("labelbox", "labelbox.metric.major-financial_metrics-1"), ("scale_ai", "scale_ai.claim.growth_metrics-3.metric-0"), ("invisible", "invisible.metric.major-valuation"), ("afterquery", "afterquery.metric.round2-financial-3")):
            self.assertNotIn(mid, dict(self.figures(cid)[0]), cid)
        self.assertIn("April 2026 · reported", plain(dict(self.figures("handshake_ai")[0])["handshake_ai.metric.major-growth_metrics-0"]))
        self.assertIn("Historical", plain(dict(self.figures("a-team")[0])["a-team.claim.growth_metrics-2.metric-0"]))
        self.assertIn("12 years", plain(dict(self.figures("a-team")[0])["a-team.metric.oct14-2-experience"]))

    def test_value_and_date_formatting(self):
        cases = {119920000: "119.92M", 2000000000: "2B", 483600000: "483.6M", 63200: "63,200", 0.686: "0.69", 300000: "300K", 1250000000: "1.25B", 12.0: "12"}
        for value, expected in cases.items(): self.assertEqual(sp.number_text(value), expected, value)
        self.assertEqual(sp.value_text({"value": -40100000, "unit": "currency", "currency": "USD", "qualifier": "exact"}), "−$40.1M")
        self.assertEqual(sp.value_text({"value": 175000000, "unit": "currency", "currency": "USD", "qualifier": "greater_than"}), "more than $175M")
        self.assertEqual(sp.value_text({"value": 15000000, "unit": "currency", "currency": "AUD", "qualifier": "exact"}), "AUD 15M")
        self.assertEqual(sp.value_text({"value": 18.0, "unit": "other", "qualifier": "exact", "basis": "Missions; original value: 18 months"}), "18 months")
        self.assertEqual(sp.value_text({"value": 25.5, "unit": "other", "qualifier": "exact", "basis": "original value: 25.5% ±3.6"}), "25.5%")
        periods = {"FY ended 2025-12-31": "FY2025", "2026-06": "Jun 2026", "as of 2026-06-30": "30 Jun 2026", "2026-H1": "H1 2026", "2026 H1": "H1 2026", "2025-Q1": "Q1 2025", "undated": "Date not stated", "2025-end (reported)": "End of 2025 (reported)", "pricing date before 2025-03-06; exact date undisclosed": "Pricing date before 6 Mar 2025; exact date undisclosed"}
        for raw, expected in periods.items(): self.assertEqual(sp.period_text(raw), expected, raw)

    def test_app_constants_are_read_strictly(self):
        with tempfile.TemporaryDirectory() as temp:
            script = Path(temp) / "x.js"
            script.write_text("const A={a:'1', 'b c':\"2\",\n  d:'x & y',\n};\nconst B={a:value};\nconst C={};\n")
            self.assertEqual(sp.read_js_object(script, "A"), {"a": "1", "b c": "2", "d": "x & y"})
            for name in ("B", "C", "D"):
                with self.assertRaises(ValueError): sp.read_js_object(script, name)
            script.write_text("const A={a:'1'};\nconst A={a:'2'};\n")
            with self.assertRaises(ValueError): sp.read_js_object(script, "A")

    def test_company_descriptions_are_whole_sentences(self):
        for cid, text in self.pages.items():
            description, name = PageFacts(text).meta["description"], self.companies[cid]["name"]
            self.assertTrue(description.startswith(name + " ") or description.startswith(name + ":"), (cid, description))
            self.assertTrue(description.endswith("."), (cid, description))
            self.assertNotIn("…", description, cid)
            lede = html.unescape(re.search(r'<p class="lede">(.*?)</p>', text).group(1))
            first = sp.sentences(lede)[0]
            self.assertIn(first[1:], description, cid)

    # Risks and disputes, link checks

    def test_risk_statements_read_as_public_sentences(self):
        for cid, sentence, instruction in (
            ("laude", "The $100M philanthropy pledge, Institute grants, Laude Ventures capital and benchmark grant support are not comparable", "Do not compare the $100M"),
            ("pareto", "pareto.ai is unrelated to Pareto Securities", "Do not confuse pareto.ai"),
            ("micro1", "Latest financing was reported without company confirmation, and the participating labs are not named.", "fabricated"),
            ("a-team", "Its full 11,000-builder network is not a count of AI-data contributors, and unnamed RL delivery cases are not named-customer validation.", "or interpret unnamed RL"),
            ("scale_ai", "Meta’s 49% stake raised customer-independence concerns", "Meta ownership triggered"),
        ):
            self.assertIn(html.escape(sentence), self.pages[cid], cid)
            self.assertNotIn(html.escape(instruction), self.pages[cid], cid)
        changed = 0
        for claim in self.data["claims"]:
            if claim.get("subject") != "risks" or claim.get("status") != "supported": continue
            self.assertIn(f'<tr data-risk="{claim["id"]}"><th scope="row">{html.escape(sp.clean(self.say(claim["statement"])))}</th>', self.pages[claim["company_id"]], claim["id"])
            changed += self.say(claim["statement"]) != claim["statement"]
        self.assertGreater(changed, 10)

    def test_risk_section_lists_dated_events_then_risks_newest_first(self):
        for cid, text in self.pages.items():
            dated = sp.company_events(self.events, cid)
            risks = sp.risk_claims(self.research, cid)
            if not dated and not risks:
                self.assertNotIn('id="risks"', text, cid)
                continue
            section = text.split('<h2 id="risks"', 1)[1].split('<h2 id="work"', 1)[0]
            self.assertEqual(re.findall(r'<tr data-event="([^"]+)">', section), [e["id"] for e in dated], cid)
            self.assertEqual(re.findall(r'<tr data-risk="([^"]+)">', section), [c["id"] for c in risks], cid)
            self.assertEqual([e["date"] for e in dated], sorted((e["date"] for e in dated), reverse=True), cid)
            self.assertEqual(sp.EVENTS_NOTE in section, bool(dated), cid)
            self.assertIn(f'href="{ORIGIN}/explore/#company/{cid}/risks"', section, cid)
        mercor = self.pages["mercor"].split("<h3>Risks named in the evidence</h3>", 1)[1].split("</table>", 1)[0]
        self.assertIn('<td class="date" data-label="As of">Jun 2026</td>', mercor)
        self.assertIn('<td class="date" data-label="Date">Source date not stated</td>', mercor)
        self.assertIn("Statuses were checked on 23 Oct 2026.", self.pages["mercor"])
        self.assertIn("@media(min-width:701px){table.events td:last-child a{white-space:nowrap}}", sp.STYLE)

    def test_dead_evidence_links_carry_the_link_check(self):
        self.assertIn('href="https://jobs.ashbyhq.com/elorian-ai-inc/69acef27-d755-4b22-8257-94759edb0efb">', self.pages["elorian"])
        self.assertIn("(page unavailable when checked 23 Oct 2026)", self.pages["elorian"])
        self.assertIn("(page unavailable when checked 23 Oct 2026)", self.pages["labelbox"])
        self.assertNotIn("when checked", self.pages["mercor"])

    # Paid work, method and 404 pages

    def test_work_page_lists_every_listing_once_in_worker_groups(self):
        text = (self.dist / "work/index.html").read_text()
        listed = re.findall(r'<li class="work-listing"[^>]* data-work-route="([^"]+)"', text)
        self.assertEqual(sorted(listed), sorted(r["id"] for r in self.routes))
        order = [key for key, _, _ in sp.WORK_DISPLAY_BUCKETS if any(sp.work_display_bucket(r) == key for r in self.routes)]
        self.assertEqual(re.findall(r'<h2 id="([a-z]+)"', text), order)
        self.assertIn('<option value="outside">Non-training jobs</option>', text)
        self.assertIn('<option value="closed">Past &amp; reference</option>', text)
        self.assertIn(f'href="{sp.SCAM_GUIDE}"', text)
        self.assertIn("Never pay to get work.", text)
        self.assertNotIn("JobPosting", text)
        self.assertNotRegex(plain(text), r"\((?:listed|program|intake unverified|careers|no route)\)|\b(?:intake_unverified|no_route|pay_conflict)\b")
        self.assertEqual(structured_data(text)["@type"], "CollectionPage")

    def test_work_groups_match_the_app(self):
        app = "".join((ROOT / "web" / script).read_text() for script in ("work-core.js", "work-v4.js", "work-v3.js"))
        for _, label, note in sp.WORK_DISPLAY_BUCKETS:
            self.assertIn(label, app, "static work group label drifted from the app")
            self.assertIn(note, (self.dist / "work/index.html").read_text(), "static work group explanation must remain visible")
        archive = re.search(r"const WORK_ROUTE_ARCHIVE=new Set\(\[([^\]]*)\]\)", app).group(1)
        self.assertEqual(set(re.findall(r"'([a-z_]+)'", archive)), set(sp.WORK_ARCHIVE))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_every_listing_gets_the_apps_group_status_place_and_pay(self):
        """w4Bucket, w4Status, w4Location and w4Pay in web/work-v4.js, run in Node: the static pages print the same words (B5, B7)."""
        modules = ["web/search-core.js", "web/app.js", "web/editorial.js", "web/work-core.js", "web/work-v3.js"] + ["web/" + name for name in PRESENTATION_JS]
        result = subprocess.run(["node", "-e", APP_RULES, str(ROOT), json.dumps(modules)], capture_output=True, text=True, timeout=120)
        self.assertEqual(result.returncode, 0, result.stderr[-2000:])
        app = json.loads(result.stdout)["work"]
        self.assertEqual(sorted(app), sorted(r["id"] for r in self.routes))
        for route in self.routes:
            destination, label = sp.work_destination(route, self.research)
            static = {"bucket": sp.work_bucket(route), "status": sp.work_status(route), "place": sp.work_location(route), "pay": sp.work_pay(route), "kind": sp.work_kind(route), "engagement": sp.work_engagement(route), "destination": {"url": destination, "label": label}, "terms": sp.work_terms_review_date(route), "freshness": sp.work_freshness(route)}
            self.assertEqual(static, app[route["id"]], route["id"])
        statuses = {r["id"]: sp.work_status(r) for r in self.routes}
        for route in self.routes:
            if route["status"] == "no_route": self.assertEqual(statuses[route["id"]], "No confirmed paid listing", route["id"])
        # An Employment listing paid by the hour or by a one-time award is contract and task work (B7).
        for route in self.routes:
            if route.get("group") == "Employment" and route.get("pay_basis") in ("hour", "one_time") and sp.work_bucket(route) not in ("boards", "closed", "outside"):
                self.assertEqual(sp.work_bucket(route), "contract", route["id"])
        self.assertEqual({sp.work_bucket(r) for r in self.routes if r["id"] in ("afterquery.work.technical-content-writer-contract", "afterquery.work.research-scholar")}, {"contract"})

    def test_listing_counts_come_from_the_data(self):
        """Paid work listings are the contract and jobs groups; company counts follow the brief's wording (B1, B3)."""
        paid = [r for r in self.routes if sp.work_primary(r)]
        named = sum(sp.work_display_bucket(r) == "named" for r in self.routes)
        programs = sum(sp.work_display_bucket(r) == "programs" for r in self.routes)
        paid_companies = len({r["company_id"] for r in paid})
        work = (self.dist / "work/index.html").read_text()
        facts = PageFacts(work)
        self.assertEqual(facts.title, f"Paid AI training work: {len(paid)} sourced routes{sp.SUFFIX}")
        self.assertTrue(facts.meta["description"].startswith(f"{named} named listings and {programs} expert networks and programs at {paid_companies} AI data companies,"), facts.meta["description"])
        advice = plain(re.search(r'<details class="work-page-advice">.*?</details>', work, re.S).group(0))
        self.assertIn("Check the employer’s page for current openings and pay.", advice)
        self.assertIn("The employer sets eligibility.", advice)
        self.assertIn(f'{named} named listings <span>·</span> {programs} networks and programs <span>·</span> {paid_companies} companies', work)
        self.assertIn(f'data-work-count aria-live="polite" aria-atomic="true">{len(self.routes)} records, including career pages and past listings</p>', work)
        self.assertIn(f"See {len(paid)} paid work routes</a>", (self.dist / "companies/index.html").read_text())
        checked = max(d for r in self.routes for d in (r.get("availability_checked_on"), (r.get("last_route_check") or {}).get("date")) if d)
        self.assertIn(f"The most recent individual link check was on {sp.format_date(checked)}. See each card for available dates.", advice)
        for path in self.html_files():
            self.assertNotRegex(plain(path.read_text()), r"\bopen (?:paid work )?listings?\b", str(path.relative_to(self.dist)))

    def test_company_pages_list_their_listings_in_worker_groups(self):
        labels = [label for _, label, _ in sp.WORK_DISPLAY_BUCKETS]
        closed_label = dict((key, label) for key, label, _ in sp.WORK_DISPLAY_BUCKETS)["closed"]
        for cid, text in self.pages.items():
            own = [r for r in self.routes if r["company_id"] == cid]
            section = text.split('<h2 id="work"', 1)[1].split("<h2", 1)[0]
            self.assertEqual(sorted(re.findall(r'data-work-route="([^"]+)"', section)), sorted(r["id"] for r in own), cid)
            headings = re.findall(r"<h3>(.*?)</h3>", section)
            self.assertEqual(headings, sorted(headings, key=labels.index), cid)
            if own: self.assertIn("Never pay to get work.", section, cid)
            closed = section.split(f"<h3>{closed_label}</h3>", 1)[1] if f"<h3>{closed_label}</h3>" in section else ""
            closed_summary = re.sub(r'<details class="work-terms">.*?</details>', '', closed, flags=re.S)
            self.assertNotIn("Pay: ", closed_summary, cid)
            if any(sp.work_display_bucket(route) == "closed" and sp.work_pay(route) != "Pay not listed" for route in own):
                self.assertIn("Historical pay", closed_summary, cid)
            # Field names are not repeated: "Pay not listed", never "Pay: Pay not listed" (coordinator E5).
            self.assertNotRegex(section, r"Pay: Pay|Where: Location not listed", cid)
            if not own: continue
            # Availability stays explicit; the disclosure summary carries the count.
            paid = sum(1 for r in own if sp.work_primary(r))
            lead = plain(re.search(r"<p>(.*?)</p>", section).group(1))
            name = self.companies[cid]["name"]
            if paid: self.assertEqual(lead, "Pay and availability may have changed. Check the current terms on the company’s website.", cid)
            else: self.assertEqual(lead, "No confirmed paid listing. Career pages and past records appear below.", cid)
        self.assertIn("No confirmed paid listing.", self.pages["quesma"])
        unlisted = {r["company_id"] for r in self.routes if sp.work_primary(r) and sp.work_pay(r) == "Pay not listed"}
        self.assertTrue(unlisted)
        for cid in unlisted: self.assertIn("Pay not listed. Where:", self.pages[cid], cid)

    def test_native_work_keeps_pay_qualifications_quotes_and_action_context(self):
        def cards(text):
            return {re.search(r'data-work-route="([^"]+)"', card).group(1): card
                    for card in re.split(r'(?=<li\b[^>]*\bdata-work-route=)', text)[1:]}

        work_cards = cards((self.dist / "work/index.html").read_text())
        company_cards = {cid: cards(page) for cid, page in self.pages.items()}
        self.assertEqual(set(work_cards), {route["id"] for route in self.routes})
        self.assertEqual(sum(len(rows) for rows in company_cards.values()), len(self.routes))
        scholar = "afterquery.work.research-scholar"
        for route in self.routes:
            rid, cid = route["id"], route["company_id"]
            employer, role = self.companies[cid]["name"], sp.clean(route["role"])
            for surface, card in (("work", work_cards[rid]), ("company", company_cards[cid][rid])):
                with self.subTest(route=rid, surface=surface):
                    terms = re.search(r'<details class="work-terms">(.*?)</details>', card, re.S)
                    self.assertIsNotNone(terms)
                    action_start = re.search(r'<p class="work-(?:listing-)?action">', card)
                    if surface == "company" and action_start:
                        self.assertLessEqual(terms.end(), action_start.start())
                    preview = card[:min(terms.start(), action_start.start()) if action_start else terms.start()]
                    expanded_eligibility = re.search(r'<ul aria-label="Additional requirements">(.*?)</ul>', terms.group(1), re.S)
                    eligibility = [html.unescape(plain(preview)), html.unescape(plain(expanded_eligibility.group(1))) if expanded_eligibility else ""]
                    for requirement in sp.work_requirements(route):
                        self.assertTrue(any(requirement in region for region in eligibility), requirement)
                        self.assertFalse(all(requirement in region for region in eligibility), requirement)
                    if expanded_eligibility:
                        self.assertIn("More requirements, terms & sources", plain(terms.group(1)))
                        self.assertIn(f'href="/work/#{rid}"', preview)
                    if rid == "afterquery.work.software-engineering-intern":
                        self.assertIn("Able to take a gap semester off and join our team in person in San Francisco", eligibility[0])
                        if surface == "company": self.assertIn("Any background in AI research", eligibility[1])
                    if rid == "afterquery.work.world-models":
                        self.assertIn("PhD or ABD", eligibility[0])
                        self.assertIn("first-author peer-reviewed publication", eligibility[0])
                    quote = route.get("source_quote")
                    if quote: self.assertIn(f'<blockquote>{html.escape(quote)}</blockquote>', terms.group(1))
                    actions = sp.work_actions(route, self.research)
                    anchors = PageFacts(card).anchors
                    for url, action in actions:
                        self.assertTrue(any(a.get("href") == url and a["text"] == action and
                                            a.get("aria-label") == f"{action} for {role}, {sp.clean(employer)}"
                                            for a in anchors), action)
                    if surface == "company" and rid == "afterquery.work.ai-ml-research-intern":
                        self.assertEqual(sum(a.get("href") == actions[0][0] for a in anchors), 1)
                        evidence = plain(terms.group(1))
                        self.assertIn("Official role description Recorded 22 Nov 2026", evidence)
                        self.assertIn("Listing checked 28 Oct 2026 · Earlier source for application destination, pay, location", evidence)
                        self.assertIn("Recorded 22 Nov 2026 · Terms fields reviewed: location, requirements, commitment", evidence)
                        self.assertIn("Recorded 19 Dec 2026 · Terms fields reviewed: application destination, pay", evidence)
                        self.assertNotIn("Recorded 19 Dec 2026 · Terms fields reviewed: application destination, pay, location", evidence)
                        detail = sp.work_terms_html(self.research, route, employer)
                        self.assertIn('data-field-source="afterquery.work.ai-ml-research-intern.review-2026-10-28"', detail)
                    if rid == scholar:
                        self.assertIn("$1,000–$10,000 one-time award", preview)
                        self.assertIn(route["pay_terms"]["note"], preview)

    def test_native_toloka_growth_shows_the_calculation_and_source_history(self):
        rid = "toloka.metric.major-growth_metrics-1"
        page = self.pages["toloka"]
        row = dict(self.figures("toloka")[0])[rid]
        text = plain(row)
        for phrase in ("about 135.1% Calculated", "$26.1M in FY2024 and $11.1M in FY2023",
                       "Toloka discontinued operations", "Grade A applies to the Form 20-F filing",
                       "Recheck unavailable 22 Nov 2026 (HTTP 403)"):
            self.assertIn(phrase, text)
        self.assertIn('data-label="Grade">A<', row)
        self.assertEqual(re.findall(r'data-source-id="([^"]+)"', row), [
            "refresh.source.nebius-fy2025-sec-note-3", "toloka.source.audit-tol_2025", "toloka.source.audit-tol_2024"])
        self.assertIn("Note 3 SEC EDGAR · Published 30 Apr 2026 · Checked 22 Nov 2026", text)
        self.assertNotIn("138%", text)
        self.assertIn("reported 138% growth on a segment basis using $26.4M in FY2024", page)
        self.assertIn("toloka.metric.major-growth_metrics-0", self.metrics)

    def test_native_snorkel_check_is_bound_to_the_selected_source_record(self):
        section = self.pages["snorkel_ai"].split('id="financial-record"', 1)[1].split('id="figures"', 1)[0]
        self.assertIn('data-financial-observation="snorkel_ai.metric.major-growth_metrics-0"', section)
        self.assertIn('data-source-id="snorkel_ai.source.audit-s5"', section)
        self.assertIn("more than $375M", section)
        self.assertIn("Reported 22 Sep 2026", section)
        self.assertIn("Source content checked 22 Nov 2026.", section)
        self.assertNotIn("28 Oct 2026", section)

    def test_native_mercor_estimate_preserves_metric_and_sacra_citation(self):
        rid = "mercor.metric.major-growth_metrics-1"
        rows = re.findall(rf'<tr\b[^>]*\bdata-metric="{re.escape(rid)}"[^>]*>(.*?)</tr>', self.pages["mercor"], re.S)
        self.assertEqual(len(rows), 1)
        row = rows[0]
        for text in ("Estimated H1 gross revenue", "$614M", "Third-party estimate", "H1 2026",
                     '<td data-label="Grade">C</td>', 'href="https://sacra.com/c/mercor/"'):
            self.assertIn(text, row)

    def test_method_page_describes_the_dataset_and_its_license(self):
        """The owner chose CC BY 4.0 with ScienceToStartup as licensor (25 Oct 2026), so this test now requires the license
        it used to forbid. /method/ describes the home page's Dataset node: same @id and name, one Person as publisher."""
        text = (self.dist / "method/index.html").read_text()
        facts = PageFacts(text)
        for anchor in ("about", "figures", "grades", "labels", "coverage", "downloads"): self.assertIn(anchor, facts.ids)
        self.assertLess(text.index('id="figures"'), text.index('id="downloads"'))
        self.assertLess(text.index('id="grades"'), text.index('id="downloads"'))
        self.assertLess(text.index('id="downloads"'), text.index('id="corrections"'))
        nodes = ld_nodes(text)
        self.assertEqual([node["@type"] for node in nodes], ["AboutPage", "Dataset"])
        page, dataset = nodes
        self.assertEqual((dataset["@id"], dataset["name"], dataset["license"]), (sp.DATASET_ID, sp.DATASET_NAME, "https://creativecommons.org/licenses/by/4.0/"))
        self.assertEqual((dataset["publisher"], dataset["creator"]), ({"@id": sp.PUBLISHER["@id"]}, {"@id": sp.PUBLISHER["@id"]}))
        self.assertEqual(page["publisher"], sp.PUBLISHER)
        home = [node for node in ld_nodes((self.dist / "index.html").read_text().split("</head>", 1)[0]) if node.get("@type") == "Dataset"]
        self.assertEqual([(node["@id"], node["name"], node["license"]) for node in home], [(dataset["@id"], dataset["name"], dataset["license"])], "one dataset identity")
        downloads = text.split('<h2 id="downloads">', 1)[1].split("<h2", 1)[0]
        license_paragraphs = [p for p in re.findall(r"<p>(.*?)</p>", downloads) if "license" in p]
        self.assertEqual(len(license_paragraphs), 1, "one short license paragraph")
        self.assertIn('<a class="ext" rel="license" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0 license</a>', license_paragraphs[0])
        self.assertTrue(plain(license_paragraphs[0]).startswith("ScienceToStartup licenses this data under the CC BY 4.0 license"))
        self.assertIn("Company names and logos belong to their owners.", license_paragraphs[0])
        self.assertIn("The research data files keep every claim that later research replaced.", downloads)
        self.assertNotIn("every original record", text)
        self.assertIn("Profiles do not show personal contact details.", text)
        rated = {a["company_id"] for a in self.data["assessments"]}
        unrated = [c for c in self.data["companies"] if c["id"] not in rated]
        self.assertTrue(unrated and all(c["entity_type"] == "adjacent_research" for c in unrated))
        coverage = text.split('id="coverage-notes"', 1)[1].split('</details>', 1)[0]
        self.assertIn(f'Historical company dataset v{self.data["dataset_version"]}', coverage)
        self.assertIn(f'This dataset covers {len(self.data["companies"])} company profiles and {len(self.data["sources"])} source records.', coverage)
        self.assertIn(f"{len(rated)} companies have a delivery evidence level", coverage)
        self.assertIn(f'<a href="{ORIGIN}/companies/" data-disclosure-return>current company directory</a>', coverage)
        self.assertIn(f"The {sp.count_word(len(unrated)).lower()} nonprofit research groups get no level.", text)
        self.assertNotIn("delivery evidence rating", text)
        self.assertTrue(50 <= len(dataset["description"]) <= 5000)
        self.assertEqual(dataset["version"], self.data["dataset_version"])
        for download in dataset["distribution"]:
            name = download["contentUrl"].replace(ORIGIN + "/", "")
            self.assertTrue((self.dist / name).is_file(), name)
            self.assertIn(f'href="{download["contentUrl"]}"', text)
        self.assertNotIn(f"{ORIGIN}/business-health.json", [d["contentUrl"] for d in dataset["distribution"]])
        self.assertIn(f'<a href="{ORIGIN}/business-health.json" download>', downloads)
        self.assertIn("Current supporting data", downloads)
        self.assertIn("Musa Ozdem", text)
        self.assertIn(str(sum(1 for c in self.data["claims"] if c["status"] in ("unverified", "contested"))), text)

    def test_not_found_page_is_noindex_and_points_home(self):
        text = (self.dist / "404.html").read_text()
        facts = PageFacts(text)
        self.assertEqual(facts.meta.get("robots"), "noindex")
        self.assertEqual(facts.canonicals, [])
        self.assertEqual(facts.headings, ["We could not find that page."])
        for path in ("/", "/companies/", "/work/", "/method/", "/method/#about"): self.assertIn(f'href="{ORIGIN}{path}"', text)
        self.assertIn(f'href="{ORIGIN}/daily/">Daily scan and archive', text)
        self.assertIn('href="/?search=#browse-guide"', text)
        self.assertEqual([(l.get("rel"), l.get("href")) for l in facts.links if "icon" in str(l.get("rel"))], ICONS)
        self.assertIn("--bg:#f8f8f4;--ink:#18231f", sp.STYLE, "the edition palette")
        self.assertFalse((ROOT / "web/404.html").exists(), "404.html is generated by scripts/static_pages.py")

    def test_research_text_cannot_break_out_of_static_pages(self):
        sys.path.insert(0, str(ROOT / "tests"))
        from fixtures import fixture
        data = fixture()
        data["companies"][0]["description"] = '</script><script>window.PWNED=1</script>'
        with tempfile.TemporaryDirectory() as temp:
            build(data, Path(temp))
            for path in Path(temp).rglob("*.html"):
                if path.name != "index.html" or path.parent != Path(temp): self.assertNotIn("<script>window.PWNED", path.read_text(), str(path))


if __name__ == "__main__":
    unittest.main()
