"""Integration fixtures for the independent study section of the research hub."""
import copy
import inspect
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import research_studies as studies
import research_pages as rp


def edited_hub(context, editions, before, after):
    # Change the generator's surrounding markup BEFORE rendering the study.
    source = inspect.getsource(rp._hub)
    if before:
        assert source.count(before) == 1
        source = source.replace(before, after)
    scope = vars(rp).copy()
    exec(compile(source, '<research-hub-fixture>', 'exec'), scope)
    return scope['_hub'](context, editions)


def make_fixtures(context, editions):
    source = studies.records()[0]
    fake = copy.deepcopy(source)
    fake.update(id='fixture-topic', title_id='fixture-heading', slug='fixture-paper', title='Fixture only', topic='An independent fixture')
    rows = [source, fake]
    related = f'<a href="{studies.ORIGIN + studies.path(source)}">Related paper</a>'
    variants = [
        ('baseline', '', ''),
        ('heading', 'Research</h1>', 'Research library</h1>'),
        ('aria', '<div class="r-editorial-front">', '<div class="r-editorial-front" aria-label="Featured">'),
        ('related', ' + archive_links)', f" + '{related}' + archive_links)"),
    ]
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        for row in rows:
            root = folder / row['slug']
            root.mkdir()
            (root / 'figure.html').write_text((studies.ROOT / source['slug'] / 'figure.html').read_text()
                                              if row is source else '<figure>Fixture only</figure>')
        with patch.object(studies, 'ROOT', folder):
            fixtures = {}
            for label, before, after in variants:
                html = edited_hub({**context, 'studies': rows}, editions, before, after)
                assert all(html.count(f'id="{row["id"]}"') == 1 for row in rows)
                assert html.count('<details class="study-topic"') == 2
                assert html.count('<summary><h2>') >= 2
                assert html.count('id="fixture-topic" open') == 0
                assert (not after or (related if label == 'related' else after) in html)
                fixtures[label] = html
    return fixtures


class ResearchStudies(unittest.TestCase):
    def test_hub_edits_do_not_erase_topics(self):
        from contextlib import ExitStack
        # The surrounding frozen chapter list is immaterial to these rendering changes.
        context = {'report': {'sections': [], 'title': 'Frozen title'}, 'graph': {'as_of': '2026-11-12'}}
        funcs = ['_publication_label', '_next_edition_link', '_brief_link', '_browse',
                 'operating_status_notice', '_status', '_meta', '_progress', '_counts']
        with ExitStack() as stack:
            for name in funcs:
                stack.enter_context(patch.object(rp, name, return_value=''))
            self.assertEqual(len(make_fixtures(context, ())), 4)

    def test_separately_served_studies_stay_on_the_index(self):
        local = studies.records()
        linked = studies.linked_records()
        rows = studies.index_rows({'studies': local, 'linked_studies': linked})
        self.assertEqual(len(rows), len(local) + len(linked))
        self.assertEqual([r['date'] for r in rows], sorted((r['date'] for r in rows), reverse=True))
        self.assertIn('sre-incident-diagnosis', {r['id'] for r in linked})
        self.assertFalse({r['slug'] for r in local} & {r['slug'] for r in linked})
        for row in linked:
            self.assertEqual(row['article']['url'], studies.ORIGIN + studies.path(row))
            self.assertIn(row['article']['url'], studies.topic(row, False))
        with self.assertRaises(ValueError):
            studies.index_rows({'studies': local, 'linked_studies': linked + local})

    def test_repeated_key_rejected(self):
        rows = studies.records()
        with self.assertRaises(ValueError):
            studies.topics(rows + rows)

    def test_metadata_and_search(self):
        for row in studies.records():
            article, data = studies.markup(row)
            nested = article['subjectOf']
            self.assertEqual(nested, {k: v for k, v in data.items() if k != '@context'})
            search = studies.search_entry(row)
            for term in [row['title'], row['topic'], row['author']['name']]:
                self.assertIn(term, json.dumps(search))

    def test_public_controls_and_rule_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            row = studies.records()[0]
            studies.render_study(Path(tmp), row)
            root = Path(tmp) / studies.path(row).strip('/')
            with ZipFile(root / studies.ARCHIVE) as z:
                for name in ['inputs.json', 'checksums.sha256', *('results/' + n for n in studies.TABLES)]:
                    self.assertEqual((root / 'data' / name).read_bytes(), z.read(name))
                tables = {n: z.read('results/' + n) for n in studies.TABLES}
                self.assertEqual(studies.review_rules(tables), [
                    [[297, 53, 14], [539, 86, 30], [839, 92, 71], [1136, 145, 75]],
                    [[258, 14, 11], [494, 43, 27], [833, 88, 69], [1091, 102, 72]]
                ])


if __name__ == '__main__':
    unittest.main()
