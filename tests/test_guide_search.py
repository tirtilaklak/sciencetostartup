"""Guide search: the publisher's pages, close company names, everyday words and the field's padding."""
from html import unescape
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from daily_scan import load_daily_context
from frontend_packaging import optional_script_source
from presentation import GUIDE_SEARCH_ALIASES, build_presentation, publisher_search_rows, work_native_selection
import static_pages as sp


def read(name):
    return json.loads((ROOT / 'data' / name).read_text())


def published(href):
    return json.loads((ROOT / 'dist' / href.lstrip('/')).read_text())


class GuideSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Write the real index. The published research rows save the slow research graph."""
        cls.data = read('canonical.json')
        cls.release = read('editorial-release.json')
        cls.work = read('work-routes.json')
        # dist keeps two earlier generations, so follow the manifest to the current one.
        summary = published(published('/manifest.json')['summary']['href'])
        research = published(summary['fullSearch']['href'])['researchSearchEntries']
        sidecars = dict(EDITORIAL=read('editorial.json'), PROFILE_CONTENT=read('profile-content.json'), COMPANY_EVENTS=read('company-events.json'),
                        WORK_ROUTES=cls.work, SOURCE_UPDATES=read('source-updates.json'), BUSINESS_HEALTH=read('business-health.json'),
                        RESEARCH_SEARCH=[row for row in research if row['kind'] not in ('daily', 'market')])
        temporary = tempfile.TemporaryDirectory(prefix='guide-search-')
        cls.addClassCleanup(temporary.cleanup)
        cls.destination = Path(temporary.name)
        cls.summary, _ = build_presentation(cls.data, cls.destination, ROOT, sidecars, cls.release, daily_context=load_daily_context(ROOT))
        cls.rows = {row['href']: row for row in cls.asset('homeSearch')['entries']}

    @classmethod
    def asset(cls, family):
        return json.loads((cls.destination / cls.summary[family]['href'].lstrip('/')).read_text())

    def test_publisher_rows_repeat_the_pages_own_titles_and_descriptions(self):
        research = sp.Research(self.data, publication_as_of=self.release['publication_as_of'])
        pages = {f'/{name}/': sp.render_consulting(research, ROOT, name) for name in sp.CONSULTING_PAGES}
        pages['/method/'] = sp.render_method(research, {}, research.as_of)
        pages.update({f'/{name}/': page for name, page in sp.reader_information(research, research.as_of).items()})
        self.assertEqual(len(pages), 12)
        self.assertEqual({href for href, row in self.rows.items() if row['group'] in ('consulting', 'site')}, set(pages))
        for href, page in pages.items():
            title = unescape(re.search(r'<title>(.*?)</title>', page)[1])
            description = unescape(re.search(r'<meta name="description" content="(.*?)">', page)[1])
            self.assertIn(title, (self.rows[href]['name'], self.rows[href]['name'] + sp.SUFFIX), href)
            self.assertEqual(self.rows[href]['summary'], description, href)

    def test_extra_words_name_real_pages(self):
        for href, words in GUIDE_SEARCH_ALIASES.items():
            self.assertLessEqual(set(words), set(self.rows[href]['aliases']), href)
        # The Daily scan answers to "RSS" because its page links the feed.
        self.assertIn('RSS', self.rows['/daily/']['aliases'])
        self.assertIn('type="application/rss+xml"', (ROOT / 'dist/daily/index.html').read_text())

    def test_explore_lists_the_same_publisher_pages_apart_from_its_research_entries(self):
        explore = self.asset('fullSearch')
        self.assertEqual({row['url']: (row['title'], row['summary'], row['aliases']) for row in explore['sitePages']},
                         {href: (row['name'], row['summary'], row['aliases']) for href, row in self.rows.items()
                          if row['group'] in ('consulting', 'site') and href != '/method/'})
        self.assertEqual(len(explore['sitePages']), 11)
        entries = explore['researchSearchEntries']
        self.assertFalse(any('Newsletter' in row.get('aliases', []) for row in entries))
        self.assertFalse(any(row['url'].startswith(('/consulting/', '/contact/', '/privacy/', '/method/')) for row in entries))

    def test_a_dataset_without_research_lists_no_unpublished_page(self):
        research = sp.Research(self.data, publication_as_of=self.release['publication_as_of'])
        hrefs = {row['href'] for row in publisher_search_rows(research, reader_pages=False)}
        self.assertEqual(hrefs, {f'/{name}/' for name in (*sp.CONSULTING_PAGES, 'method')})

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_queries_on_the_real_index(self):
        script, selection = self.destination / 'home-search.js', self.destination / 'work-selection.json'
        script.write_text(optional_script_source(ROOT, 'home-search.js'))
        selection.write_text(json.dumps(work_native_selection(self.work, {row['id']: row for row in self.data['companies']})))
        index = self.destination / self.summary['homeSearch']['href'].lstrip('/')
        result = subprocess.run([shutil.which('node'), str(ROOT / 'tests/search/guide-search.cjs'), str(script), str(index), str(selection)],
                                text=True, capture_output=True, cwd=ROOT, timeout=120)
        self.assertEqual(result.returncode, 0, result.stderr)
        print(result.stdout.strip())

    def test_inner_pages_keep_the_text_clear_of_the_search_icon(self):
        def left_padding(css, selector):
            rule = re.search(r'(?m)^' + re.escape(selector) + r'\{([^}]*)\}', css)
            self.assertIsNotNone(rule, selector)
            values = re.search(r'padding(?:-left)?:([^;]+)', rule[1])[1].split()
            return values[-1] if len(values) == 4 else values[0] if len(values) == 1 else values[1]
        home = left_padding((ROOT / 'web/field-guide.css').read_text(), '.site-search-input')
        layout = (ROOT / 'web/page-layout.css').read_text()
        self.assertEqual(home, '42px')
        self.assertEqual(left_padding(layout, '.static-page .site-search-input'), home)
        # The general rule for inputs is the one that would cover the first letters.
        self.assertLess(layout.index('.static-page input,.static-page select{'), layout.index('.static-page .site-search-input{'))


if __name__ == '__main__':
    unittest.main()
