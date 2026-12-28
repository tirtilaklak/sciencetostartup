import assert from 'node:assert/strict';
import test from 'node:test';
import { readFileSync } from 'node:fs';
import worker, { prefersMarkdown } from '../worker/representations.mjs';

const files = new Map([
  ['/', ['text/html', '<h1>Guide</h1>']],
  ['/index.md', ['text/markdown', '# Guide']],
  ['/companies/', ['text/html', '<h1>Companies</h1>']],
  ['/companies.md', ['application/octet-stream', '# Companies']],
  ['/research/papers/paper.acl.1/', ['text/html', '<h1>Paper</h1>']],
  ['/research/papers/paper.acl.1.md', ['text/markdown', '# Paper']],
  ['/research/editions/2026/', ['text/html', '<h1>Archived edition</h1>']],
  ['/markdown/research/editions/2026.md', ['text/plain', '# Archived edition']],
  ['/research/editions/2026/report.md', ['text/markdown', '# Original deposit']],
  ['/404.md', ['text/markdown', '# Page not found']],
  ['/publication/report', ['text/html', '<h1>Export</h1>']],
  ['/publication/report.md', ['text/markdown', '# Export']],
  ['/records.csv', ['text/csv', 'name\nCompany']],
]);
const study = '/research/when-the-pass-count-holds/';
const incident = '/research/sre-incident-diagnosis/';
const rsi = '/research/recursive-self-improvement/';
const pages = ['/research/', study, study + 'demo/', study + 'data/', incident, incident + 'demo/', rsi, rsi + 'demo/'];
const reader = page => page.slice(0, -1) + '.md';
for (const page of pages) {
  files.set(page, ['text/html', '<h1>' + page + '</h1>']);
  files.set(reader(page), ['text/plain', '# ' + page]);
}
const ASSETS = {
  async fetch(request) {
    const path = new URL(request.url).pathname;
    if (path === '/companies') return new Response(null, { status: 307, headers: { Location: '/companies/' } });
    if (!['HEAD', 'GET'].includes(request.method)) return new Response(null, { status: 405 });
    const [type, body] = files.get(path) || ['text/html', 'HTML error'];
    const status = files.has(path) ? 200 : 404;
    const headers = { 'Content-Type': type, 'Vary': 'Accept-Encoding', 'ETag': '"'+path+'"', 'X-Content-Type-Options': 'nosniff' };
    if (status === 404 && path.endsWith('.md')) headers['Content-Type'] = 'text/markdown; charset=utf-8';
    if (path === '/publication/report') {
      headers['X-Robots-Tag'] = 'noindex';
      headers.Link = '</research/>; rel="related"';
    }
    if (status === 200 && request.headers.get('If-None-Match') === headers.ETag) {
      delete headers['Content-Type'];
      return new Response(null, { status: 304, headers });
    }
    return new Response(request.method === 'HEAD' ? null : body, { status, headers });
  },
};
function get(path, accept, extra = {}, method = 'GET') {
  return worker.fetch(new Request('https://guide.example'+path, { method, headers: {Accept:accept, ...extra} }), { ASSETS });
}
test('both representations vary, retain security headers, and honor method and conditional reads', async () => {
  for (const [accept, body, type] of [['text/html','<h1>Guide</h1>','text/html'],['text/markdown','# Guide','text/markdown']]) {
    const r = await get('/',accept);
    assert.equal(await r.text(),body);
    assert.ok(r.headers.get('Content-Type').startsWith(type));
    assert.deepEqual(new Set(r.headers.get('Vary').toLowerCase().split(/,\s*/)),new Set(['accept-encoding','accept','user-agent']));
    assert.equal(r.headers.get('X-Content-Type-Options'),'nosniff');
    assert.equal((await get('/',accept,{'If-None-Match':r.headers.get('ETag')})).status,304);
    assert.equal(await (await get('/',accept,{},'HEAD')).text(),'');
  }
  assert.equal((await get('/','text/markdown',{'If-None-Match':'"/"'})).status,200);
});
test('negotiation respects preference, wildcard and explicit refusal', () => {
  for (const [value, ua, expected] of [
    ['text/markdown;q=0, */*','Claude-User',false],['*/*','standard client',false],
    ['text/html, */*','Claude-User',false],['*/*','Perplexity-User',true],
    ['text/markdown;q=0.5,text/html','',false],['text/markdown,text/html','',true],
    ['text/html,text/markdown','',false],['application/json','Claude-User',false],
  ]) assert.equal(prefersMarkdown(new Request('https://guide.example',{headers:{Accept:value,'User-Agent':ua}})),expected);
});
test('direct Markdown, nested documents, and archived originals', async () => {
  for (const [path, text] of [
    ['/companies/','# Companies'], ['/companies.md','# Companies'], ['/research/papers/paper.acl.1/','# Paper'],
    ['/research/editions/2026/','# Archived edition'], ['/research/editions/2026.md','# Archived edition'],
    ['/research/editions/2026/report.md','# Original deposit'],
  ]) {
    const r=await get(path,'text/markdown');assert.equal(r.status,200);assert.equal(await r.text(),text);
    assert.match(r.headers.get('Content-Type'),/^text\/markdown/);
  }
});
test('missing pages retain 404, and other assets, methods and canonical redirects keep their behavior',async()=>{
  for (const path of ['/missing-page','/missing.md']) {
    const r=await get(path,'text/markdown',{'If-None-Match':'"/404.md"'});
    assert.equal(r.status,404);assert.equal(await r.text(),'# Page not found');
    assert.equal(r.headers.get('X-Robots-Tag'),'noindex');
  }
  assert.equal(await (await get('/missing','text/html')).text(),'HTML error');
  assert.equal((await get('/companies','text/markdown')).headers.get('Location'),'/companies/');
  assert.equal(await (await get('/records.csv','text/markdown')).text(),'name\nCompany');
  const csv = await get('/records.csv', 'text/markdown', { 'If-None-Match': '"/records.csv"' }, 'HEAD');
  assert.equal(csv.status, 304);
  assert.equal((await get('/','text/markdown',{},'POST')).status,405);
});

test('conditional downloads and missing direct links keep the cache policy of their representation', async () => {
  const raw = await get('/records.csv', 'text/html', { 'If-None-Match': '"/records.csv"' });
  assert.equal(raw.status, 304);
  assert.equal(raw.headers.get('Vary'), 'Accept-Encoding');
  assert.equal(raw.headers.get('Cache-Control'), null);
  const conditionalPage = await get('/', 'text/html', { 'If-None-Match': '"/"' });
  assert.equal(conditionalPage.status, 304);
  assert.match(conditionalPage.headers.get('Vary'), /accept, user-agent/);
  for (const accept of ['text/html', 'text/markdown']) {
    const missing = await get('/missing.md', accept);
    assert.equal(missing.status, 404);
    assert.equal(missing.headers.get('Content-Type').split(';')[0], accept);
    assert.equal(await missing.text(), accept === 'text/html' ? 'HTML error' : '# Page not found');
    assert.equal(missing.headers.get('Cache-Control'), 'private, no-cache');
    assert.match(missing.headers.get('Vary'), /accept, user-agent/);
  }
});

test('negotiated exports preserve document policies and use the Markdown validator', async () => {
  const response = await get('/publication/report', 'text/markdown');
  assert.equal(await response.text(), '# Export');
  assert.equal(response.headers.get('X-Robots-Tag'), 'noindex');
  assert.equal(response.headers.get('Link'), '</research/>; rel="related"');
  assert.equal(response.headers.get('ETag'), '"/publication/report.md"');
});

test('published research aliases redirect once, preserve queries and stay on the preview host', async () => {
  const query = '?utm_source=chatgpt.com&term=two%20words&tag=a&tag=b';
  const aliases = pages.map(page => [page + 'index.html', page]);
  for (const page of pages.slice(1)) aliases.push([page.slice(0,-1), page]);
  for (const [alias, page] of aliases) {
    for (const method of ['GET', 'HEAD']) {
      const result = await get(alias + query, 'text/markdown', {}, method);
      assert.equal(result.status, page.startsWith(incident) ? 308 : 301, alias);
      assert.equal(result.headers.get('Location'), 'https://guide.example' + page + query);
      assert.equal(await result.text(), '');
      assert.equal((await get(page + query, 'text/markdown', {}, method)).status, 200);
    }
  }
  for (const other of ['/research/another-study', study + 'data/1.1.0', study + 'dataset', study + 'missing/index.html', incident + 'data']) {
    assert.equal((await get(other, 'text/html')).status, 404, other);
  }
  assert.equal((await get(study + 'data', 'text/html', {}, 'POST')).status, 405);
});

test('research reader links and validators refer to the selected representation', async () => {
  const origin = 'https://sciencetostartup.com';
  for (const page of pages) {
    const twin = reader(page);
    for (const [path, accept, expected] of [
      [page, 'text/html', page], [page, 'text/markdown', twin], [twin, 'text/html', twin],
    ]) {
      const url = path + '?utm_source=google';
      const target = '<' + origin + page + '>; rel="canonical"';
      const link = expected === twin ? target : target + ', <' + origin + twin + '>; rel="alternate"; type="text/markdown"';
      const result = await get(url, accept);
      assert.equal(result.status, 200);
      assert.equal(result.headers.get('Link'), link);
      assert.equal(result.headers.get('ETag'), '"' + expected + '"');
      assert.equal(result.headers.get('X-Content-Type-Options'), 'nosniff');
      assert.equal(await result.text(), files.get(expected)[1]);
      const head = await get(url, accept, {}, 'HEAD');
      assert.equal(head.headers.get('Link'), link);
      assert.equal(await head.text(), '');
      const conditional = await get(url, accept, {'If-None-Match': result.headers.get('ETag')});
      assert.equal(conditional.status, 304);
      assert.equal(conditional.headers.get('Link'), link);
      assert.equal(await conditional.text(), '');
    }
  }
  assert.equal((await get('/research/papers/paper.acl.1/', 'text/html')).headers.get('Link'), null);
});

test('release downloads retain MIME, attachment names, bytes and conditional behavior', async () => {
  const filesToCheck = [
    ['paper.pdf', 'application/pdf', 'inline; filename="When-the-Pass-Count-Holds.pdf"'],
    ['citation.bib', 'application/x-bibtex', 'attachment'],
    ['CITATION.cff', 'text/plain'],
    ['paper.md', 'text/markdown'],
    ['data/README.md', 'text/markdown'],
    ['data/dataset.jsonld', 'application/ld+json'],
    ['data/Long-Horizon-Coding-Dataset.zip', 'application/zip', 'attachment'],
    ['data/swe-ci-test-transitions-1.1.0.zip', 'application/zip', 'attachment'],
    ['data/swe-ci-test-transitions-1.1.0.zip.sha256', 'text/plain', 'attachment'],
    ['data/1.1.0/LICENSE', 'text/plain'],
    ['data/1.1.0/verify.py', 'text/plain', 'attachment'],
    ['data/1.1.0/results/runs.csv', 'text/csv', 'attachment'],
    ['data/results/summary.json', 'application/json'],
    ['data/results/witnesses.csv', 'text/csv', 'attachment'],
    ['data/runs.csv', 'text/csv', 'attachment'],
  ];
  const incidentFiles = [
    ['paper.pdf', 'application/pdf', 'inline; filename="What-a-Mitigation-Pass-Tells-Us-About-Diagnosis.pdf"', incident],
    ['paper.md', 'text/markdown', null, incident],
    ['paper.pdf', 'application/pdf', 'inline; filename="What-the-First-Attempt-Decides-in-RSIBench.pdf"', rsi],
    ['paper.md', 'text/markdown', null, rsi],
    ['citation.bib', 'application/x-bibtex', 'attachment', rsi],
    ['dataset.jsonld', 'application/ld+json', null, rsi],
    ['citation.bib', 'application/x-bibtex', 'attachment', incident],
    ['dataset.jsonld', 'application/ld+json', null, incident],
  ];
  for (const [name, type, mode, root = study] of [...filesToCheck, ...incidentFiles]) {
    const path = root + name;
    const payload = Uint8Array.of(0, 10, 13, 127, 128, 255);
    files.set(path, ['application/octet-stream', payload]);
    const disposition = mode === 'attachment' ? 'attachment; filename="' + name.split('/').pop() + '"' : mode || null;
    for (const method of ['GET', 'HEAD']) {
      const reply = await get(path + '?source=reader', 'text/markdown', {}, method);
      assert.equal(reply.status, 200);
      assert.equal(reply.headers.get('Content-Type').split(';')[0], type, name);
      assert.equal(reply.headers.get('Content-Disposition'), disposition, name);
      assert.equal(reply.headers.get('X-Content-Type-Options'), 'nosniff');
      assert.deepEqual(new Uint8Array(await reply.arrayBuffer()), method === 'HEAD' ? new Uint8Array() : payload);
      const conditional = await get(path, 'text/html', {'If-None-Match': reply.headers.get('ETag')}, method);
      assert.equal(conditional.status, 304);
      assert.equal(conditional.headers.get('Content-Disposition'), disposition);
      assert.equal(await conditional.text(), '');
    }
  }
  for (const unrelated of [study + 'data/unknown.zip', study + 'missing.pdf', '/records.csv']) {
    const r = await get(unrelated, 'text/html');
    assert.equal(r.headers.get('Content-Disposition'), null);
    assert.equal(r.status, unrelated === '/records.csv' ? 200 : 404);
  }
});

test('study CSV downloads use the site-wide cache rule, including nested and conditional requests', async () => {
  const rules = readFileSync(new URL('../web/_headers', import.meta.url), 'utf8');
  const csvCache = rules.match(/^\/\*\.csv\n  Cache-Control: (.+)$/m)?.[1];
  assert.equal(csvCache, 'public, max-age=3600');
  for (const name of ['data/runs.csv', 'data/results/witnesses.csv', 'data/1.1.0/supplement/raw_counts.csv', 'paper.pdf']) {
    const path = study + name;
    files.set(path, ['application/octet-stream', 'file']);
    const expected = name.endsWith('.csv') ? csvCache : 'public, max-age=0, must-revalidate';
    for (const method of ['GET', 'HEAD']) {
      const reply = await get(path + '?ref=study', 'text/html', {}, method);
      assert.equal(reply.status, 200);
      assert.equal(reply.headers.get('Cache-Control'), expected, name);
      const cached = await get(path, 'text/html', { 'If-None-Match': reply.headers.get('ETag') }, method);
      assert.equal(cached.status, 304);
      assert.equal(cached.headers.get('Cache-Control'), expected, name);
    }
  }
});

test('the asset manifest gives each research feed its published media type', () => {
  const rules = readFileSync(new URL('../web/_headers', import.meta.url), 'utf8').split('\n');
  for (const [name, mime] of [['feed','rss'], ['atom','atom']]) {
    const path = '/research/' + name + '.xml';
    assert.equal(rules.filter(line => line === path).length, 1);
    assert.equal(rules[rules.indexOf(path)+1].trim(), 'Content-Type: application/' + mime + '+xml; charset=utf-8');
  }
});

test('partial downloads retain their byte range and a missing page never advertises an existing one', async () => {
  const pdf = new Request('https://guide.example' + study + 'paper.pdf', { headers: { Range: 'bytes=2-4' } });
  const partial = await worker.fetch(pdf, { ASSETS: { fetch: async request => {
    assert.equal(request.headers.get('Range'), 'bytes=2-4');
    return new Response('PDF', { status: 206, headers: { 'Content-Range': 'bytes 2-4/128', 'Content-Length': '3' } });
  } } });
  assert.equal(partial.status, 206);
  assert.equal(partial.headers.get('Content-Type'), 'application/pdf');
  assert.equal(partial.headers.get('Content-Range'), 'bytes 2-4/128');
  assert.equal(partial.headers.get('Content-Length'), '3');
  assert.equal(await partial.text(), 'PDF');
  const missing = new Request('https://guide.example' + study, { headers: { Accept: 'text/markdown' } });
  const error = await worker.fetch(missing, { ASSETS: { fetch: async request =>
    new URL(request.url).pathname === '/404.md' ? ASSETS.fetch(request) :
      new Response(null, { status: 404, headers: { 'Content-Type': 'text/html' } }),
  } });
  assert.equal(error.status, 404);
  assert.equal(error.headers.get('Link'), null);
  assert.equal(error.headers.get('X-Robots-Tag'), 'noindex');
});
