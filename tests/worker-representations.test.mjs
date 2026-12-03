import assert from 'node:assert/strict';
import test from 'node:test';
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
