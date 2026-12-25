"""What a reader meets on the live report pages. Dated editions keep their published pages."""
from collections import Counter
import copy
from datetime import date, datetime, timezone
from html import escape
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import research_operating_status as operating
import research_pages as rp
from research_report import build_context
from test_research_pages import ReaderTree

BRIEF = '/publication/executive-brief.html'
# The pages follow this invented observation, whatever the source file says today.
STATUS = operating.OperatingStatus(
    state='unscheduled', observed_on=datetime(2026, 12, 1, 9, tzinfo=timezone.utc), current_release_id='SYNTHETIC',
    current_edition_date=date(2026, 11, 12), next_edition_date=None, reason_codes=('research_review',),
    missed_edition_dates=(date(2026, 11, 16), date(2026, 11, 23), date(2026, 11, 30)))
LONG_CHAPTERS = ('technical-landscape', 'datasets-and-benchmarks', 'methods-and-appendices')
EDITION = '/research/editions/2026-11-12/'


def text(node):
    return ReaderTree.text(node)


def nodes(node):
    return [child for child in node['children'] if isinstance(child, dict)]


def reading_order(content):
    """A chapter's headings, notes and paragraphs, taken out of their sections."""
    return [block for child in nodes(content) for block in (nodes(child) if child['tag'] == 'section' else [child])]


def descendants(node, tag):
    return [found for child in nodes(node) for found in ([child] if child['tag'] == tag else []) + descendants(child, tag)]


def attribute(tree, name, value):
    found, = (node for node in tree.elements if node['attrs'].get(name) == value)
    return found


class LiveReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.context = {**build_context(ROOT), operating.CONTEXT_KEY: STATUS, 'publication_assets': [BRIEF[1:]]}
        cls.sections = {section['id']: section for section in cls.context['report']['sections']}
        cls.pages = {sid: cls.render(cls.context, sid) for sid in cls.sections}
        cls.trees = {sid: ReaderTree(page) for sid, page in cls.pages.items()}

    @staticmethod
    def render(context, sid, edition=False):
        section = next(row for row in context['report']['sections'] if row['id'] == sid)
        base = EDITION if edition else rp.REPORT_PATH
        if sid == 'executive-assessment':
            return rp._report(context, edition=edition, base=base)
        return rp._reader_chapter(context, section, base, edition=edition)

    # Findings first

    def test_named_findings_open_the_report_with_their_buyer_implication(self):
        page, tree = self.pages['executive-assessment'], self.trees['executive-assessment']
        findings, withheld = rp.executive_findings(self.context)
        self.assertTrue(findings)
        self.assertFalse(withheld)
        anchors = [rp.finding_anchor(finding) for finding in findings]
        landmarks = ['contents', 'findings', *anchors, 'next-edition', 'executive-assessment', 'first-paragraph', 'cite']
        self.assertEqual([node['attrs']['id'] for node in tree.elements if node['attrs'].get('id') in landmarks], landmarks)
        for finding, anchor in zip(findings, anchors):
            heading, sentence, lead, details = nodes(attribute(tree, 'id', anchor))
            self.assertEqual((heading['tag'], text(heading)), ('h3', finding['id'].replace('-', ' ').capitalize()))
            self.assertEqual((sentence['tag'], text(sentence)), ('p', rp.field_text(finding['text'])))
            self.assertEqual([text(node) for node in nodes(lead)],
                             ['Buyer implication', rp.field_text(finding['buyer_implication'])])
            self.assertEqual(details['tag'], 'details')
            self.assertNotIn('open', details['attrs'])
            summary, fields, evidence = nodes(details)
            self.assertEqual(text(summary), 'Analytical judgment Confidence, limits, and evidence')
            expected = [(label, rp.field_text(finding[key])) for key, label in rp.JUDGMENT_FIELDS
                        if key != 'buyer_implication' and rp.field_text(finding.get(key))]
            self.assertEqual([text(node) for node in nodes(fields)], [value for row in expected for value in row])
            self.assertEqual(Counter(ReaderTree.links(evidence)),
                             Counter(rp._evidence_url('assertion', cid) for cid in finding['claim_ids']))
            # Back from a cited record reopens the disclosure that holds the link.
            self.assertTrue(all('data-disclosure-return' in link['attrs'] for link in nodes(evidence)))
            for key in ('text', *(key for key, _ in rp.JUDGMENT_FIELDS)):
                self.assertEqual(page.count(escape(rp.field_text(finding[key]))), 1, (anchor, key))

    def test_opening_method_paragraphs_follow_the_analysis_on_the_live_page_only(self):
        recorded = [paragraph['text'] for paragraph in self.sections['executive-assessment']['paragraphs']]
        kinds = [paragraph['kind'] for paragraph in self.sections['executive-assessment']['paragraphs']]
        method = next(index for index, kind in enumerate(kinds) if kind != 'method')

        def prose(tree):
            return [text(next(node for node in nodes(paragraph) if node['tag'] == 'p')) for paragraph in tree.with_class('r-paragraph')]

        tree = self.trees['executive-assessment']
        self.assertEqual(prose(tree), recorded[method:] + recorded[:method])
        # The saved fragment still opens the paragraph it always opened, under a label that describes it.
        self.assertIn(recorded[0], text(attribute(tree, 'id', 'first-paragraph')))
        shortcuts, = tree.with_class('r-bulk-shortcuts')
        self.assertEqual([(link['attrs']['href'], text(link)) for link in nodes(shortcuts)],
                         [('#first-paragraph', 'About this report'), ('#contents', f'Browse {len(self.sections)} chapters')])
        self.assertIn('>First paragraph</a>', self.pages['market-structure'])
        edition = ReaderTree(self.render(self.context, 'executive-assessment', edition=True))
        self.assertEqual(prose(edition), recorded)

    def test_executive_brief_is_linked_beside_the_findings_and_the_main_action(self):
        def archived(sha256, **changes):
            archive = {**self.context['report']['archive'], 'artifact_sha256': sha256}
            return {**self.context, 'report': {**self.context['report'], 'archive': archive}, **changes}

        # Only the first archived edition was prepared before its DOI was registered.
        for sha256, wording in ((rp.EDITION_MIRROR_ARCHIVE_SHA256, 'Read the archived executive brief. Prepared before DOI registration.'),
                                ('0' * 64, 'Read the executive brief')):
            findings, = ReaderTree(rp._report(archived(sha256))).with_class('r-report-findings')
            self.assertEqual([node['tag'] for node in nodes(findings)[:3]], ['h2', 'p', 'article'])
            actions, = ReaderTree(rp._hub(archived(sha256))).with_class('r-editorial-actions')
            self.assertEqual(ReaderTree.links(actions), [rp.REPORT_PATH, '/research/data/', BRIEF])
            for place in (nodes(findings)[1], nodes(actions)[2]):
                self.assertEqual((text(place), ReaderTree.links(place)), (wording, [BRIEF]))
        missing = archived(rp.EDITION_MIRROR_ARCHIVE_SHA256, publication_assets=[])
        self.assertNotIn('executive-brief', rp._hub(missing) + rp._report(missing))

    # Headings in the long chapters

    def test_long_chapters_name_every_section_paper_and_family_once(self):
        for sid in LONG_CHAPTERS:
            with self.subTest(chapter=sid):
                tree = self.trees[sid]
                headings = tree.with_class('r-bulk-target')
                titles = [text(node) for node in headings]
                self.assertTrue(all(node['tag'] == 'h2' for node in headings))
                self.assertGreater(len(titles), 30)
                self.assertEqual(len(titles), len(set(titles)))
                self.assertTrue(all(title.strip() and len(title) <= 80 for title in titles))
                # Each heading opens its own section and shares it only with the text below it.
                self.assertEqual([[node for node in nodes(group) if node['tag'] == 'h2'] for group in tree.with_class('r-bulk-section')],
                                 [[node] for node in headings])
                self.assertTrue(all(nodes(group)[0]['tag'] == 'h2' and len(nodes(group)) > 1 for group in tree.with_class('r-bulk-section')))
                ids = [node['attrs']['id'] for node in tree.elements if 'id' in node['attrs']]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertFalse([value for value in ids if re.search(r'\s', value)])
                contents, = tree.with_class('r-bulk-contents')
                self.assertEqual(text(nodes(contents)[0]), 'Section contents')
                self.assertNotIn('open', contents['attrs'])
                listed = Counter(ReaderTree.links(contents))
                self.assertEqual(set(listed.values()), {1})
                targets = [node['attrs']['id'] for node in headings] + [
                    node['attrs']['id'] for node in tree.with_class('r-paragraph')
                    if node['attrs'].get('id', '').startswith('bibliography-')]
                self.assertEqual({'#' + target for target in targets}, set(listed))
                for fold in descendants(contents, 'details'):
                    self.assertNotIn('open', fold['attrs'])
                    name, rows = nodes(fold)
                    self.assertRegex(text(name), rf'\S {len(ReaderTree.links(rows))}$')
                shortcuts, = tree.with_class('r-bulk-shortcuts')
                self.assertIn('#section-contents', ReaderTree.links(shortcuts))
                self.assertNotIn('r-bulk-target', self.render(self.context, sid, edition=True))

    def test_each_heading_stands_directly_above_the_text_it_names(self):
        topics, families, entries = Counter(), Counter(), 0
        for sid in LONG_CHAPTERS:
            content, = self.trees[sid].with_class('r-reader-chapter-content')
            folds = {}
            contents, = self.trees[sid].with_class('r-bulk-contents')
            for fold in descendants(contents, 'details'):
                name, rows = nodes(fold)
                folds.update({href: re.sub(r' \d+$', '', text(name)) for href in ReaderTree.links(rows)})
            previous, heading = None, None
            for node in reading_order(content):
                classes = node['attrs'].get('class', '').split()
                if 'r-bulk-target' in classes:
                    heading = node
                elif 'r-paragraph' in classes:
                    prose = text(next(child for child in nodes(node) if child['tag'] == 'p'))
                    if heading is None:
                        # Only unlabelled paragraphs, which introduce the whole chapter, come before the first heading.
                        self.assertNotIn(' — ', prose[:60])
                        self.assertNotEqual(sid, 'methods-and-appendices')
                    elif heading is previous:
                        title = text(heading)
                        opening = rp._display_title(prose).split('. ')[0]
                        self.assertIn(re.sub(r'(?:…|, part \d+)$', '', title), opening)
                        href = '#' + heading['attrs']['id']
                        if atlas := re.match(r'Reviewed-work atlas — ([^:]+): ', prose):
                            topics[atlas[1]] += 1
                            self.assertIn(folds[href], (atlas[1], 'Other topics'))
                        elif family := re.match(r'(Dataset|Benchmark)-family atlas — ', prose):
                            families[family[1]] += 1
                            self.assertEqual(folds[href], family[1] + ' families')
                        else:
                            self.assertEqual(folds[href], 'General sections')
                    if re.match(r'[A-Z][a-z]+-[a-z]+ bibliography — ', prose):
                        entries += 1
                        self.assertIn(' bibliography', folds['#' + node['attrs']['id']])
                if 'r-dated-note' not in classes:
                    previous = node
        prose = [paragraph['text'] for sid in LONG_CHAPTERS for paragraph in self.sections[sid]['paragraphs']]
        self.assertEqual(sum(topics.values()), len({value for value in prose if value.startswith('Reviewed-work atlas — ')}))
        self.assertEqual(families, Counter(kind for kind, _ in {
            re.match(r'(Dataset|Benchmark)-family atlas — (.+?): [a-z]', value).groups() for value in prose if '-family atlas — ' in value[:30]}))
        self.assertEqual(entries, sum(' bibliography — ' in value[:40] for value in prose))

    # Named sources

    @staticmethod
    def spoken(link):
        """What a screen reader says: the visible text, then the name that the stylesheet adds."""
        return ' '.join(filter(None, (text(link), link['attrs'].get('data-cited'))))

    def test_every_evidence_link_names_its_source_and_keeps_its_destination(self):
        claims = {row['id']: row for row in self.context['graph']['assertions']}
        sources = {row['id']: row for row in self.context['graph']['sources']}
        findings, _ = rp.executive_findings(self.context)
        total = 0
        for sid, section in self.sections.items():
            recorded = [paragraph['claim_ids'] for paragraph in section['paragraphs'] if paragraph.get('claim_ids')]
            if sid == 'executive-assessment':
                recorded = [finding['claim_ids'] for finding in findings] + recorded
            printed = self.trees[sid].with_class('r-paragraph-citations')
            self.assertEqual(len(printed), len(recorded))
            for block, cited in zip(printed, recorded):
                links = nodes(block)
                total += len(links)
                self.assertEqual(Counter(link['attrs']['href'] for link in links),
                                 Counter(rp._evidence_url('assertion', cid) for cid in cited))
                shown = [text(link) for link in links]
                spoken = [self.spoken(link) for link in links]
                self.assertEqual(len(set(shown)), len(links), shown)
                numbers = [re.search(r'\[(\d+)\]$', value) for value in shown]
                if any(numbers):
                    self.assertEqual([int(number[1]) for number in numbers], list(range(1, len(links) + 1)))
                for link, full in zip(links, spoken):
                    self.assertRegex(full, r'[^\W\d]{2}')
                    self.assertNotRegex(full, r'(?i)undated|\bNone\b| authors?-funder|primary-document')
                    self.assertRegex(full, r' \((?:checked )?\d{1,2} [A-Z][a-z]{2} \d{4}\)')
                    cid = next(cid for cid in cited if rp._evidence_url('assertion', cid) == link['attrs']['href'])
                    self.assertNotIn(cid, full)
                    day = re.search(r'\((\d{1,2} [A-Z][a-z]{2} \d{4})\)', full)
                    dates = {rp._date(sources[pin['source_id']]['published_on']) for pin in claims[cid]['evidence']
                             if sources[pin['source_id']].get('published_on')}
                    if day:
                        self.assertIn(day[1], dates)
                    checked = re.search(r'\(checked (\d{1,2} [A-Z][a-z]{2} \d{4})\)', full)
                    if checked:
                        self.assertIn(checked[1], {rp._date(sources[pin['source_id']]['captured_on']) for pin in claims[cid]['evidence']
                                                   if not sources[pin['source_id']].get('published_on')})
        self.assertEqual(total, sum(len(row['claim_ids']) for section in self.sections.values() for row in section['paragraphs']
                                    if row.get('claim_ids')) + sum(len(finding['claim_ids']) for finding in findings))
        edition = ReaderTree(self.render(self.context, 'weekly-developments', edition=True)).with_class('r-paragraph-citations')
        self.assertEqual([text(link) for block in edition for link in nodes(block)],
                         [cid for paragraph in self.sections['weekly-developments']['paragraphs'] for cid in paragraph.get('claim_ids', [])])

    def test_source_names_use_the_publisher_title_and_date(self):
        sha = 'a' * 40
        rows = (
            ({'publisher': 'Mercor', 'title': 'APEX results', 'published_on': '2026-09-08'}, 'Mercor: APEX results (8 Sep 2026)'),
            ({'publisher': 'Mercor', 'title': 'APEX results', 'published_on': '2026-09-08', 'captured_on': '2026-11-09T10:00:00Z'},
             'Mercor: APEX results (8 Sep 2026)'),
            # Without a publication date, the day we checked the page.
            ({'publisher': 'Prolific', 'title': 'Prolific Pricing | Prolific', 'captured_on': '2026-11-09T10:00:00Z'},
             'Prolific Pricing | Prolific (checked 9 Nov 2026)'),
            ({'publisher': 'Prolific', 'title': 'Prolific Pricing | Prolific'}, 'Prolific Pricing | Prolific'),
            ({'publisher': 'Mercor and named primary-document authors', 'title': 'The Index'}, 'Mercor: The Index'),
            ({'publisher': 'METR and primary-document authors', 'title': 'Long Tasks'}, 'METR: Long Tasks'),
            ({'publisher': 'bioRxiv / author-funder', 'title': 'GeneBench-Pro'}, 'bioRxiv: GeneBench-Pro'),
            ({'publisher': 'Ada Li and coauthors; Atlas creators', 'title': 'The LICENSE'}, 'Ada Li and coauthors: The LICENSE'),
            ({'publisher': 'Ada Li and Bo Chen; Workshop Proceedings', 'title': 'The Paper'}, 'Ada Li and Bo Chen; Workshop Proceedings: The Paper'),
            ({'publisher': 'Snorkel AI, Inc.', 'title': 'Join our Expert Community | Snorkel AI'}, 'Join our Expert Community | Snorkel AI'),
            ({'publisher': 'Meta', 'title': 'MetaMath: a dataset'}, 'Meta: MetaMath: a dataset'),
            ({'publisher': 'arXiv (Cornell University)', 'title': r'$\tau$-bench — results table'}, 'arXiv: τ-bench'),
            ({'publisher': 'Example (company)', 'title': f'Manual at immutable {sha}'}, 'Example: Manual'),
            ({'publisher': 'Example creator source', 'title': 'Atlas primary dataset_card context: row counts'}, 'Example: Atlas dataset card'),
            ({'publisher': 'Example', 'title': 'atlas-paper-v2', 'url': 'https://example.org/atlas'}, 'Atlas House: The Atlas (1 Feb 2026)'),
            ({'publisher': 'Example', 'title': 'atlas-paper-v2', 'url': f'https://www.example.org/{sha}/README.md'}, 'example.org/README.md'),
            ({'publisher': 'Example', 'title': 'word ' * 40}, 'Example: ' + ' '.join(['word'] * 19) + '…'),
            # A page recorded under a key alone goes by its name in the report, or by what the file is.
            ({'publisher': 'Elorian', 'title': 'elorian-sciencevision', 'url': 'https://elorian.ai/blog/sciencevision'}, 'Elorian: ScienceVision post'),
            ({'publisher': 'Scale AI', 'title': 'scale-hss-card', 'url': f'https://huggingface.co/datasets/ScaleAI/HSS/resolve/{sha}/README.md'},
             'Scale AI: HSS dataset card'),
            ({'publisher': 'Quesma', 'title': 'quesma-repo', 'url': 'https://api.github.com/repos/QuesmaOrg/CompileBench/readme'}, 'Quesma: CompileBench README'),
            ({'publisher': 'Quesma', 'title': 'quesma-terms', 'url': 'https://api.github.com/repos/QuesmaOrg/CompileBench/contents/LICENSE'}, 'Quesma: CompileBench LICENSE'),
            ({'publisher': 'Harvey', 'title': 'harvey-doc', 'url': 'https://github.com/harveyai/labs/blob/main/docs/eval.md'}, 'Harvey: labs docs/eval.md'),
            ({'publisher': 'Atlas authors', 'title': 'atlas-paper-v1', 'url': 'https://arxiv.org/pdf/2504.02605v1'}, 'Atlas authors: arXiv paper 2504.02605v1'),
            ({'publisher': 'Nexdata (catalog publisher; creator not established)', 'title': 'product2145-page',
              'url': 'https://www.nexdata.ai/datasets/embodied-ai/2145'}, 'Nexdata: product 2145'),
            # The stored record runs these words together.
            ({'publisher': 'Ada Li; International Journal of Translation22(1), Jan–Jun2010', 'title': 'Corpus Annotation'},
             'Ada Li; International Journal of Translation 22(1), Jan–Jun 2010: Corpus Annotation'),
            ({'title': 'Untracked page'}, 'Untracked page'),
        )
        titled = {'https://example.org/atlas': {'publisher': 'Atlas House', 'title': 'The Atlas', 'published_on': '2026-02-01'}}
        for source, expected in rows:
            with self.subTest(title=source['title']):
                self.assertEqual(rp._source_name(source, titled), expected)

    def test_repeated_sources_are_named_once_and_numbered(self):
        names = {'a.1': ('u1', 'Mercor: APEX', 0), 'a.2': ('u1', 'Mercor: APEX', 1), 'b.1': ('u2', 'Prolific Pricing', 0)}
        url = {cid: rp._evidence_url('assertion', cid) for cid in ('a.1', 'a.2', 'b.1', 'gone')}
        self.assertEqual(rp._citations(['a.1', 'b.1', 'a.2'], names),
                         f'<a href="{url["a.1"]}">Mercor: APEX [1]</a> '
                         f'<a href="{url["a.2"]}" data-cited="Mercor: APEX and 1 more source">[2]</a> · '
                         f'<a href="{url["b.1"]}">Prolific Pricing [3]</a>')
        self.assertEqual(rp._citations(['a.1', 'b.1'], names),
                         f'<a href="{url["a.1"]}">Mercor: APEX</a> · <a href="{url["b.1"]}">Prolific Pricing</a>')
        self.assertEqual(rp._citations(['gone'], names), f'<a href="{url["gone"]}">gone</a>')
        # One script file holds several of a site's pages, so each page keeps its own name.
        script = {'a.1': ('https://example.org/app.js', 'Security page', 0), 'a.2': ('https://example.org/app.js', 'Careers page', 0)}
        self.assertEqual(rp._citations(['a.1', 'a.2'], script),
                         f'<a href="{url["a.1"]}">Security page</a> · <a href="{url["a.2"]}">Careers page</a>')
        # A page checked on two days is still one source, and each link keeps its own day.
        names = {'a.1': ('u1', 'APEX (checked 9 Nov 2026)', 0), 'a.2': ('u1', 'APEX (checked 12 Nov 2026)', 0)}
        self.assertEqual(rp._citations(['a.1', 'a.2'], names),
                         f'<a href="{url["a.1"]}">APEX (checked 9 Nov 2026) [1]</a> '
                         f'<a href="{url["a.2"]}" data-cited="APEX (checked 12 Nov 2026)">[2]</a>')
        self.assertIn('.r-paragraph-citations a[data-cited]::after{content:" " attr(data-cited);', (ROOT / 'web/research.css').read_text())

    # Publication status and the next edition

    def test_status_sentences_written_before_publication_carry_a_dated_note(self):
        release = rp.publication_metadata(self.context)
        day = date.fromisoformat(release['published_on'])
        note = (f'This edition was published on {day.day} {day:%B} {day.year} (DOI {release["doi"]}). '
                'The paragraph below was written before publication.')
        unset = ' The next edition date isn’t set.'
        noted = {}
        for sid, section in self.sections.items():
            content = next(node for node in self.trees[sid].with_class('r-chapter') if node['attrs'].get('id') != 'cite')
            blocks = reading_order(content)
            recorded = [paragraph['text'] for paragraph in section['paragraphs']]
            for node, following in zip(blocks, blocks[1:]):
                if 'r-dated-note' not in node['attrs'].get('class', '').split():
                    continue
                self.assertIn('r-paragraph', following['attrs']['class'].split())
                prose = text(next(child for child in nodes(following) if child['tag'] == 'p'))
                noted[sid, recorded.index(prose)] = text(node)
                promise = 'Monday 09:00' in prose
                self.assertEqual(text(node), note + (unset if promise else ''))
                self.assertEqual(ReaderTree.links(node), ['https://doi.org/' + release['doi']]
                                 + ([rp.REPORT_PATH + '#next-edition'] if promise else []))
                time, = descendants(node, 'time')
                self.assertEqual(time['attrs']['datetime'], release['published_on'])
            self.assertEqual(self.pages[sid].count('r-dated-note'), sum(key[0] == sid for key in noted))
            self.assertNotIn('r-dated-note', self.render(self.context, sid, edition=True))
        if self.context['report']['release_id'] == 'research-2026-11-12.1':
            self.assertEqual({key: value.endswith(unset) for key, value in noted.items()}, {
                ('weekly-developments', 0): True, ('executive-assessment', 0): False,
                ('methods-and-appendices', 12): True, ('methods-and-appendices', 14): False,
                ('methods-and-appendices', 19): False})

    def test_dated_note_reads_the_release_record(self):
        paragraph = {'kind': 'method', 'text': 'Edition status: archive not_published, DOI null. Later editions target Monday 09:00.'}
        context = {'report': copy.deepcopy(self.context['report']), 'gate': self.context['gate'], 'identity': self.context['identity'],
                   'graph': {**self.context['graph'], 'sources': [], 'assertions': []}}
        context['report']['archive']['published_on'] = '2026-11-20'
        note = rp._published_note(context, paragraph)
        self.assertIn('published on <time datetime="2026-11-20">20 November 2026</time>', note)
        # No status notice means no claim about the next edition.
        self.assertNotIn('next edition', note)
        self.assertIn('The next edition date isn’t set', rp._published_note({**context, operating.CONTEXT_KEY: STATUS}, paragraph))
        self.assertEqual(rp._published_note(context, {**paragraph, 'text': 'Archive published.'}), '')
        context['report'].update(status='prelaunch', archive={'status': 'not_published', 'doi': None})
        self.assertEqual(rp._published_note(context, paragraph), '')

    def test_edition_notice_is_open_on_each_current_page_and_reachable_from_the_promise(self):
        pages = {'report': self.pages['executive-assessment'], 'hub': rp._hub(self.context), 'data': rp._data(self.context)}
        notice = operating.operating_status_notice(self.context)
        self.assertTrue(notice.startswith('<section class="r-callout r-operating-status" id="next-edition"'))
        for name, page in pages.items():
            with self.subTest(page=name):
                self.assertEqual(page.count(notice), 1)
                tree = ReaderTree(page)
                self.assertFalse([fold for fold in tree.elements if fold['tag'] == 'details'
                                  and any(node['attrs'].get('id') == 'next-edition' for node in descendants(fold, 'section'))])
        hub = ReaderTree(pages['hub'])
        # Both openings link the notice, which comes after the findings or the research index.
        for tree in (hub, ReaderTree(pages['report'])):
            kicker = tree.with_class('r-kicker')[0]
            self.assertTrue(text(kicker).endswith(' · Next edition date not set'))
            self.assertEqual(ReaderTree.links(kicker), ['#next-edition'])
        ids = [node['attrs']['id'] for node in hub.elements if node['attrs'].get('id') in ('browse', 'next-edition', 'coverage')]
        self.assertEqual(ids, ['browse', 'next-edition', 'coverage'])
        silent = {key: value for key, value in self.context.items() if key != operating.CONTEXT_KEY}
        for page in (rp._hub(silent), rp._report(silent), self.render(silent, 'weekly-developments')):
            self.assertNotIn('next-edition', page)
            self.assertNotRegex(page, r'(?i)next edition date')


if __name__ == '__main__':
    unittest.main()
