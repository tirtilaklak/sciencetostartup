"""Render independently released working papers without altering frozen editions."""
from __future__ import annotations

import csv
from datetime import date, datetime, timezone
from email.utils import format_datetime
from hashlib import sha256
from html import escape
import io
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from static_pages import ORIGIN, format_date

ROOT = Path(__file__).resolve().parents[1] / 'web/studies'
INDEX_DESCRIPTION = 'Musa Emin Ozdem’s research on recursive self-improvement, incident diagnosis, long-horizon coding agents and the people who train and evaluate AI models.'
ATOM = '{http://www.w3.org/2005/Atom}'
ARCHIVE = 'data/Long-Horizon-Coding-Dataset.zip'
TABLES = ('runs.csv', 'witnesses.csv', 'leave_one_out.csv', 'summary.json')


def retain_search_catalog(destination):
    """Keep the immutable URL referenced by cached copies of the old guide."""
    expected = 'b5198ca94ddf3e23a008a7c461402ceb91727346e1013062c3d4823e60888c76'
    catalog = ROOT / 'legacy' / f'search.{expected[:16]}.json'
    data = catalog.read_bytes()
    target = destination / 'presentation' / catalog.name
    if sha256(data).hexdigest() != expected or (target.exists() and target.read_bytes() != data):
        raise ValueError('Legacy study catalog changed or collided with a generated asset')
    target.write_bytes(data)


def records():
    return validate(json.loads((ROOT / 'topics.json').read_bytes()))


def validate(rows):
    for field in ('id', 'slug', 'title_id'):
        values = [r[field] for r in rows]
        if len(values) != len(set(values)) or not all(re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', v) for v in values):
            raise ValueError(f'Invalid or duplicate study {field}')
    if {r['title_id'] for r in rows} & {r['id'] for r in rows}:
        raise ValueError('A heading ID duplicates a topic ID')
    for r in rows:
        date.fromisoformat(r['date'])
        fields = ['repository', 'replication', 'essay']
        if 'external_dataset' in r:
            fields.append('external_dataset')
        for field in fields:
            if not r[field].startswith('https://'):
                raise ValueError(f'Expected public study URL for {field}')
    return rows


def path(r):
    return '/research/' + r['slug'] + '/'


def links(r):
    url, repo = ORIGIN + path(r), r['repository']
    if 'external_dataset' in r:
        return [
            ('Read the study', [('Abstract', url), ('Research paper (PDF)', url + 'paper.pdf'),
                                ('Companion essay', r['essay']), ('Zenodo record', 'https://doi.org/' + r['doi']),
                                ('Summary in Markdown', url + 'paper.md'), ('BibTeX', url + 'citation.bib')]),
            ('Check the results', [('Interactive exercise', url + 'demo/'), ('Dataset', r['external_dataset']),
                                   ('Software ' + r['software']['version'], repo + '/tree/' + r['software']['commit']),
                                   ('GitHub repository', repo), ('Dataset metadata', url + 'dataset.jsonld')]),
        ]
    return [
        ('Read the study', [('Abstract', url), ('Research paper (PDF)', url + 'paper.pdf'),
                            ('Companion essay', r['essay']), ('Zenodo record', 'https://doi.org/' + r['doi'])]),
        ('Check the results', [('Interactive demo', url + 'demo/'), ('Dataset', url + 'data/'),
                               ('GitHub repository', repo), ('SWE-CI patches', repo + '/tree/main/benchmark/swe-ci')]),
    ]


def markup(r):
    url = ORIGIN + path(r)
    if 'external_dataset' in r:
        source = ROOT / r['slug']
        page = (source / 'index.html').read_text()
        article = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)[1])
        dataset = json.loads((source / 'dataset.jsonld').read_bytes())
        if (article['name'] != r['title'] or article['url'] != url or article['datePublished'] != r['date']
                or dataset['url'] != r['external_dataset'] or article['author']['name'] != r['author']['name']
                or dataset.get('citation') != article.get('sameAs')
                or article.get('version') != r['version'] or article.get('creativeWorkStatus') != 'Published'
                or article.get('identifier') != r['doi'] or article.get('sameAs') != 'https://doi.org/' + r['doi']
                or article.get('publisher', {}).get('name') != r['publisher']):
            raise ValueError('Study index disagrees with the published article or dataset')
        release = r['software']
        current = [m for m in article['mentions'] if m['@type'] == 'SoftwareSourceCode'
                   and m.get('identifier') == release['commit']]
        if (not re.fullmatch('[a-f0-9]{40}', release['commit']) or len(current) != 1
                or current[0]['version'] != release['version']
                or current[0]['url'] != r['repository'] + '/tree/' + release['commit']):
            raise ValueError('Study index disagrees with the current software release')
        article['subjectOf'] = {k: v for k, v in dataset.items() if k != '@context'}
        return article, dataset
    dataset = {'@context': 'https://schema.org', **r['dataset'], '@id': url + 'data/#dataset',
               'url': url + 'data/', 'identifier': url + 'data/', 'creator': r['author'],
               'citation': url, 'datePublished': r['date']}
    if not dataset['name'].strip() or not dataset['description'].strip():
        raise ValueError('Dataset requires both name and description')
    article = {'@context': 'https://schema.org', **r['article'], '@id': url + '#paper',
               'name': r['title'], 'headline': r['title'], 'description': r['description'],
               'url': url, 'datePublished': r['date'], 'author': r['author'],
               'identifier': 'https://doi.org/' + r['doi'], 'sameAs': 'https://doi.org/' + r['doi'],
               'encoding': {'@type': 'MediaObject', 'contentUrl': url + 'paper.pdf', 'encodingFormat': 'application/pdf'},
               'discussionUrl': r['replication'],
               'subjectOf': {k: v for k, v in dataset.items() if k != '@context'}}
    return article, dataset


def paper_version(row):
    """Display the publication version separately from the software and data versions."""
    return f" · Version {row['version']}" if 'version' in row else ''


def topic(r, expanded):
    groups = ''.join('<div><h4>' + escape(title) + '</h4>' +
                     ''.join(f'<a href="{escape(url)}">{escape(label)}</a>' for label, url in items) + '</div>'
                     for title, items in links(r))
    figure = (ROOT / r['slug'] / 'figure.html').read_text()
    return f'''<details class="study-topic" id="{r['id']}"{' open' if expanded else ''}>
<summary><h2>{escape(r['topic'])}</h2></summary>
<article class="study-lead" aria-labelledby="{r['title_id']}">
<div><p class="study-date">Working paper · <time datetime="{r['date']}">{format_date(r['date'])}</time>{escape(paper_version(r))} · {escape(r['author']['name'])}</p>
<h3 id="{r['title_id']}"><a href="{ORIGIN + path(r)}">{escape(r['title'])}</a></h3>
<p class="study-question">{escape(r['question'])}</p>
<p class="study-finding">{escape(r['finding'])}</p>
<div class="study-access" role="group" aria-label="Paper and supporting materials">{groups}</div></div>
<div>{figure}
<p class="study-invite">Can you reproduce the result? <a href="{escape(r['replication'])}">Share your command and what you found</a>. Leave private logs out. <a href="{escape(r['repository'])}/issues">Read the discussion on GitHub</a>.</p></div>
</article></details>'''


def topics(rows):
    return ''.join(topic(r, i == 0) for i, r in enumerate(validate(rows)))


def search_entry(r):
    keywords = r['keywords'] if 'external_dataset' in r else r['dataset']['keywords']
    return dict(title=r['title'], summary=r['finding'], url=path(r), kind='research',
                aliases=[r['topic'], r['author']['name'], *r.get('aliases', [])],
                identifiers=[r.get('doi', r['slug']), *r.get('previous_dois', [])],
                keywords=keywords + [r['topic'], r['author']['name']])


def guide(rows):
    sections = []
    for r in rows:
        groups = [f'#### {heading}\n\n' + '\n'.join(f'- [{name}]({url})' for name, url in group)
                  for heading, group in links(r)]
        stamp = date.fromisoformat(r['date']).strftime('%d %B %Y')
        sections.append('\n\n'.join(['## ' + r['topic'], '### ' + r['title'],
                                      f"Working paper by {r['author']['name']} · {stamp}{paper_version(r)}",
                                      r['question'], r['finding'], *groups,
                                      f"[Report a replication]({r['replication']}). Omit private logs. [Read the discussion]({r['repository']}/issues)."]))
    return '\n\n'.join(sections)


def guide_file(name, source, rows):
    if name == 'research/llms.txt':
        intro, *sections = re.split(r'(?m)(?=^## )', source)
        return intro.rstrip() + '\n\n' + guide(rows) + '\n\n' + ''.join(sections)
    return source.rstrip() + '\n\n' + guide(rows) + '\n'


def feed_items(rows, channel, atom):
    for r in rows:
        url = ORIGIN + path(r)
        timestamp = r['date'] + 'T00:00:00Z'
        updated = atom.find(ATOM + 'updated')
        updated.text = max(updated.text, timestamp)
        who = r['author']
        category = r['category']
        item = ET.SubElement(channel, 'item', {'xmlns:dc': 'http://purl.org/dc/elements/1.1/'})
        ET.SubElement(item, 'title').text = r['title']
        ET.SubElement(item, 'link').text = url
        ET.SubElement(item, 'guid', {'isPermaLink': 'true'}).text = url
        ET.SubElement(item, 'dc:creator').text = who['name']
        ET.SubElement(item, 'pubDate').text = format_datetime(datetime.fromisoformat(r['date']).replace(tzinfo=timezone.utc), usegmt=True)
        ET.SubElement(item, 'category').text = category
        ET.SubElement(item, 'description').text = f"Working paper by {who['name']}{paper_version(r)}. {r['finding']}"
        entry = ET.SubElement(atom, ATOM + 'entry')
        ET.SubElement(entry, ATOM + 'title').text = r['title']
        ET.SubElement(entry, ATOM + 'id').text = url
        author = ET.SubElement(entry, ATOM + 'author')
        ET.SubElement(author, ATOM + 'name').text = who['name']
        ET.SubElement(author, ATOM + 'uri').text = who['sameAs']
        ET.SubElement(entry, ATOM + 'published').text = timestamp
        ET.SubElement(entry, ATOM + 'updated').text = timestamp
        for target, media, title in [(url, 'text/html', None), (url + 'paper.pdf', 'application/pdf', None),
                                     (url + 'demo/', 'text/html', 'Interactive demo'),
                                     (r.get('external_dataset', url + 'data/'), 'text/html', 'Dataset')]:
            attrs = {'rel': 'related' if title else 'alternate', 'type': media}
            if title:
                attrs['title'] = title
            ET.SubElement(entry, ATOM + 'link', {**attrs, 'href': target})
        ET.SubElement(entry, ATOM + 'category', {'term': category.lower()})
        ET.SubElement(entry, ATOM + 'summary').text = 'Working paper' + paper_version(r) + '. ' + r['finding']


def review_rules(results):
    """Count candidate steps separately from deduplicated runs, including ties and increases."""
    def rows(name):
        return csv.DictReader(io.StringIO(results[name].decode()))
    losses = {(r['model'], r['task'], int(r['after'].split('_')[1])) for r in rows('witnesses.csv')}
    candidates = []
    for r in rows('runs.csv'):
        if r['zero'] != '1':
            continue
        counts = list(map(int, r['counts'].split()))
        has_tie = len(set(counts)) < len(counts)
        for step, (a, b) in enumerate(zip(counts, counts[1:]), 1):
            candidates.append(((r['model'], r['task'], step), a == b, has_tie, r['repository']))
    if not losses.issubset({row[0] for row in candidates}):
        raise ValueError('Witness outside the selected histories')
    def compare(skip):
        pool = [r for r in candidates if r[3] != skip]
        def count(pairs):
            found = losses.intersection(pairs)
            return [len(pairs), len(found), len({row[:2] for row in found})]
        return [count([key for key, flat, tie, _ in pool if rule(flat, tie)]) for rule in
                (lambda flat, tie: flat, lambda flat, tie: tie, lambda flat, tie: not flat, lambda flat, tie: True)]
    return [compare(None), compare('ebodshojaei__bake')]


def embedded(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')


def comparison(results):
    values = review_rules(results)
    rows = csv.DictReader(io.StringIO(results['runs.csv'].decode()))
    count = sum(r['zero'] == '1' and r['repository'] != 'ebodshojaei__bake' for r in rows)
    return ((ROOT / 'comparison.html').read_text().replace('{{counts}}', embedded(values))
            .replace('{{withoutbake}}', str(count)))


def render_study(destination, r):
    source = ROOT / r['slug']
    dest = destination / path(r).lstrip('/')
    article, dataset = markup(r)
    for name, digest in r['downloads'].items():
        data = (source / name).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f'Changed release file {name}')
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        (dest / name).write_bytes(data)
    if 'external_dataset' in r:
        if r.get('released_demo'):
            # A self-contained, already linked exercise ships byte for byte.
            demo = (dest / 'demo/index.html').read_text()
            if (demo.count('rel="canonical" href="' + ORIGIN + path(r) + 'demo/"') != 1
                    or '<a href="../">' not in demo or '<a href="/research/">' not in demo):
                raise ValueError('Released exercise must preserve canonical, paper and research links')
            return
        # Keep the released exercise script and its content security policy intact.
        demo = dest / 'demo/index.html'
        page = demo.read_text()
        url = ORIGIN + path(r)
        head = (f'<link rel="canonical" href="{url}demo/">\n'
                '<meta name="description" content="Practice three on-call decisions. Predict the next load and decide whether to resume the rollout.">\n'
                '<style>footer a{color:var(--teal);text-underline-offset:.2em}footer a:focus-visible{outline:3px solid #bf550e;outline-offset:4px}</style>\n')
        back = (f'<a href="{url}">Read the paper</a> · <a href="{ORIGIN}/research/">Research library</a>')
        if page.count('</head>') != 1 or page.count('<footer>') != 1:
            raise ValueError('Expected a single exercise head and footer')
        demo.write_text(page.replace('</head>', head + '</head>').replace('<footer>', '<footer>\n  <p>' + back + '</p>'))
        return
    results = {}
    with ZipFile(dest / ARCHIVE) as archive:
        for name in ['inputs.json', 'checksums.sha256', *('results/' + f for f in TABLES)]:
            data = archive.read(name)
            target = dest / 'data' / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            if name.startswith('results/'):
                results[target.name] = data
                (dest / 'data' / target.name).write_bytes(data)
    if 'supplement' in r:
        with ZipFile(dest / 'data' / r['supplement']) as release:
            for name in ['README.md', 'fields.md', 'inputs.json', 'checksums.sha256', 'supplement/raw_counts.csv',
                         'LICENSE', 'verify.py', *('results/' + f for f in TABLES)]:
                data = release.read(name)
                if name.startswith('results/') and data != results[Path(name).name]:
                    raise ValueError(f'Supplement changed original table {name}')
                target = dest / 'data/1.1.0' / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                if name == 'supplement/raw_counts.csv':
                    (dest / 'data/supplement').mkdir(exist_ok=True)
                    (dest / 'data' / name).write_bytes(data)
    if json.loads((dest / 'data/dataset.jsonld').read_bytes()) != dataset:
        raise ValueError('Study metadata disagrees with the published Dataset')
    args = dict(title=r['title'], author=r['author']['name'], orcid=r['author']['sameAs'],
                url=ORIGIN + path(r), repo=r['repository'], doi=r['doi'], essay=r['essay'], form=r['replication'],
                description=r['description'], subtitle=article['alternativeHeadline'], abstract=article['abstract'],
                stamp=r['date'].replace('-', '/'), date=date.fromisoformat(r['date']).strftime('%d %B %Y'))
    values = {k: escape(v, quote=False) for k,v in args.items()}
    values.update(styles=(ROOT / "comparison.css").read_text(), article=embedded(article), dataset=embedded(dataset), comparison=comparison(results),
                  supplement=(source / 'supplement.html').read_text() if 'supplement' in r else '')
    for prefix, template in [('', 'paper'), ('demo/', 'demo'), ('data/', 'data')]:
        html = re.sub(r'\{\{([a-z]+)\}\}', lambda m: values[m[1]], (source / (template + '.html')).read_text())
        (dest / prefix).mkdir(exist_ok=True)
        (dest / prefix / 'index.html').write_text(html)


def sitemap(rows):
    return [dict(path=path(row) + suffix, lastmod=row['date'])
            for row in rows for suffix in (('', 'demo/') if 'external_dataset' in row else ('', 'data/', 'demo/'))]
