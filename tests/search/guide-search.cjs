// The shipped guide search on a real index: node guide-search.cjs <home-search.js> <index.json> <work-selection.json>
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '../..');
const read = name => fs.readFileSync(path.join(root, name), 'utf8');
const [script, indexFile, workFile] = process.argv.slice(2);
const index = fs.readFileSync(indexFile), data = JSON.parse(index), listings = JSON.parse(fs.readFileSync(workFile));

// Only what home-search.js touches while it opens, loads the index and lists results.
function dialog() {
  class HTMLElement {}
  const nodes = {};
  const node = id => nodes[id] ||= Object.assign(new HTMLElement(), { id, value: '', textContent: '', innerHTML: '', dataset: {}, callbacks: {},
    setAttribute() {}, removeAttribute() {}, getAttribute: () => null, focus() {}, after() {}, contains: () => false, closest: () => null,
    querySelector: selector => id === 'home-search' ? node(selector) : null, querySelectorAll: () => [], showModal() { this.open = true; },
    replaceChildren() { this.innerHTML = ''; }, addEventListener(name, fn) { this.callbacks[name] = fn; } });
  const { schemaVersion, buildId, editorialReleaseId, datasetVersion } = data;
  node('home-config').textContent = JSON.stringify({ schemaVersion, buildId, editorialReleaseId, datasetVersion,
    search: { href: '/index.json', sha256: crypto.createHash('sha256').update(index).digest('hex') } });
  const context = { HTMLElement, URL, URLSearchParams, TextDecoder, AbortController, crypto: globalThis.crypto, setTimeout, clearTimeout, getComputedStyle: () => ({ overflowY: 'auto' }),
    document: { getElementById: node, createElement: () => node('created'), activeElement: null, addEventListener() {} },
    location: new URL('https://sciencetostartup.com/'), history: { state: {}, replaceState() {} }, addEventListener() {},
    fetch: async () => ({ ok: true, arrayBuffer: async () => new Uint8Array(index).buffer }) };
  context.window = context.globalThis = context;
  vm.runInNewContext(fs.readFileSync(script, 'utf8'), context);
  const plain = html => html.replace(/&amp;/g, '&').replace(/&#39;|&#x27;/g, "'").replace(/&quot;/g, '"');
  return { context, open: () => context.openHomeSearch(), type(query) {
    node('home-search-input').value = query;
    node('home-search-input').callbacks.input({ isComposing: false });
    const options = [...node('home-search-results').innerHTML.matchAll(/data-result-type="([^"]*)" href="([^"]*)"><strong>(.*?)<\/strong><span>(.*?)<\/span>/gs)];
    return { message: node('home-search-message').textContent, options: options.map(([, type, href, name, detail]) => ({ type, href: plain(href), name: plain(name), detail: plain(detail) })) };
  } };
}

(async () => {
  const guide = dialog(), search = guide.context.S2SSearch;
  await guide.open();
  const first = {
    '/consulting/': ['consulting', 'AI consulting', 'services', 'hire', 'AI Acceptance Review', 'pricing', 'fees'],
    '/consulting/managed-services/': ['managed services'],
    '/contact/': ['contact', 'email'],
    '/method/': ['about', 'Musa Ozdem', 'publisher', 'disclosures'],
    '/privacy/': ['privacy'],
    '/daily/': ['newsletter', 'RSS'],
    '/company/snorkel_ai/': ['snorkle', 'snorkel', 'Snorkel AI revenue'],
    '/company/mercor/': ['Merkor', 'mrcor', 'mercorr', 'mecror', 'Mercor pay', 'how much does Mercor pay', 'Mercor jobs', 'Mercor salary', 'is Mercor legit', 'What is Mercor’s revenue?', 'Merkor pay'],
    '/company/scale_ai/': ['ScaleAI', 'scale ai', 'scale', 'scael', 'Outlier pay'],
    '/company/handshake_ai/': ['Handshake', 'handshakeai'],
    '/company/labelbox/': ['labelbox', 'label box'],
    '/company/surge_ai/': ['Surge', 'DataAnnotation pay'],
    '/company/micro1/': ['Micro 1', 'micro1'],
    '/company/turing/': ['Turing'],
    '/company/invisible/': ['Invisble'],
  };
  for (const [href, queries] of Object.entries(first)) for (const query of queries) assert.equal(guide.type(query).options[0]?.href, href, query);

  // New groups have their own label; an unknown group would print "Research".
  const label = href => guide.type(data.entries.find(row => row.href === href).name).options[0].type;
  for (const row of data.entries.filter(row => row.href.startsWith('/consulting/'))) assert.equal(label(row.href), 'Consulting', row.href);
  for (const href of ['/method/', '/contact/', '/privacy/']) assert.equal(label(href), 'This site', href);

  // Pay and job questions offer Paid work second, with only the words it can match.
  const work = query => guide.type(query).options.findIndex(option => option.href.startsWith('/work/')) + ' ' + guide.type(query).options.find(option => option.href.startsWith('/work/')).href;
  for (const query of ['Mercor pay', 'how much does Mercor pay', 'Mercor jobs', 'Mercor salary', 'Mercor hourly rate', 'jobs at Mercor', 'Merkor pay']) assert.equal(work(query), '1 /work/?q=Mercor', query);
  assert.equal(work('Outlier pay'), '1 /work/?q=Outlier');
  assert.ok(guide.type('Turing work').options.length > 2, 'Other records match too');
  assert.equal(work('Turing work'), '1 /work/?q=Turing');
  assert.equal(work('Google jobs'), '1 /work/', 'A company without listings opens all of them');
  for (const [query, href] of [['jobs', '/work/?q=jobs'], ['RLHF jobs', '/work/?q=RLHF+jobs'], ['remote jobs', '/work/?q=remote+jobs'], ['data annotation jobs', '/work/?q=data+annotation+jobs']]) assert.equal(work(query), '0 ' + href, query);
  const role = data.workTitles.find(title => search.normalize(title) === 'apply to a.team');
  assert.equal(work(role), '0 /work/?q=Apply+to+A.Team', 'A recorded role title keeps Paid work first');
  const { S2SWork } = vm.runInNewContext(read('web/search-core.js') + read('web/work-core.js') + ';({ S2SWork })', { URL, URLSearchParams });
  const records = q => S2SWork.select(listings, S2SWork.normalizeCriteria({ q }), row => row.searchText);
  for (const row of data.entries.filter(row => row.paidWork)) for (const name of [row.name, ...row.aliases.map(alias => alias.replace(/\s*\([^()]*\)$/u, ''))]) {
    const { href } = guide.type(name + ' pay').options.find(option => option.href.startsWith('/work/'));
    const found = new Set(records(new URLSearchParams(href.split('?')[1]).get('q')));
    assert.ok(listings.filter(listing => listing.company_id === row.id).every(listing => found.has(listing)), name + ' pay');
  }
  assert.equal(records('Mercor pay').length, 0, 'The whole query matches no listing, so the link must drop "pay"');

  // Close names say so, and nothing found still says that.
  assert.equal(guide.type('snorkle').message, 'No exact match for “snorkle”. Showing close matches.');
  for (const query of ['ScaleAI', 'Mercor’s revenue']) assert.match(guide.type(query).message, /^Showing \d+ of \d+ matching guide records\./, query);
  assert.match(guide.type('Outlier pay').options[0].detail, /Recorded alias: Outlier \(contributor brand\)\./);
  assert.equal(guide.type('zzqxv-no-matching-guide-record').message, 'No recorded guide matches. You can search paid work or browse all companies.');

  const entries = data.entries.map(search.compile).sort((a, b) => search.compare(a.row, b.row));
  for (const word of ['data', 'scale', 'agent', 'model', 'paper', 'legal', 'remote', 'consulting', 'contact', 'price', 'terms', 'label', 'pay', 'work', 'pay scale',
    'scales', 'purge', 'trump', 'data annotation jobs', 'mrco', 'mercroo']) assert.equal(search.find(entries, word).company, null, word);
  // Four letters are too few for a slip, and two slips are too many.
  const spelled = (name, query) => search.find([search.compile({ name })], query).matches.length;
  assert.deepEqual([spelled('Hive', 'hove'), spelled('Appen', 'apen'), spelled('Appen', 'appin'), spelled('Mercor', 'mrecro')], [0, 0, 1, 0]);

  // The publisher's pages stay behind the guide's records for words that are not their names.
  const publisher = option => ['Consulting', 'This site'].includes(option.type);
  for (const query of ['integration', 'AI evaluation', 'development', 'cloud', 'training']) {
    const options = guide.type(query).options.filter(option => option.type !== 'Work search'), next = options.findIndex(publisher);
    assert.ok(options.length && next !== 0 && (next < 0 || options.slice(next).every(publisher)), query);
  }
  assert.ok(!guide.type('Appen').options.some(publisher), 'Appen does not match "happens"');
  // An unfinished title keeps its place ahead of a company with the same first words.
  const shelf = [{ name: 'Aya Data', href: '/company/aya/' }, { name: 'Aya Dataset: open instruction tuning', href: '/research/papers/aya/' }].map(search.compile);
  const lead = query => search.find(shelf, query).matches.map(match => match.entry.row.href.split('/')[1]).join(' ');
  assert.deepEqual([lead('aya data'), lead('aya data in'), lead('aya data jobs')], ['company research', 'research company', 'company']);

  // Every recorded name and alias keeps the first result it has by literal matching alone.
  const guideRows = entries.filter(entry => !['consulting', 'site'].includes(entry.row.group));
  const pages = new Set(entries.filter(entry => !guideRows.includes(entry)).flatMap(entry => [entry.name, ...entry.aliases.map(alias => alias.key)]));
  let names = 0;
  for (const query of new Set(guideRows.flatMap(entry => [entry.name, ...entry.aliases.map(alias => alias.key)]))) {
    if (pages.has(query) || search.identifier(query)) continue;
    let best = null, lowest = Infinity;
    for (const entry of guideRows) { const rank = search.rank(entry, query); if (rank >= 0 && rank < lowest) { best = entry; lowest = rank; } }
    const options = guide.type(query).options;
    assert.equal((options.find(option => option.type !== 'Work search')).href, best.row.href, query);
    names++;
  }

  // A tab opened before a release can hold a core without the newer matching.
  const tab = { URL, URLSearchParams, S2SSearch: Object.freeze({ rank() {} }) };
  vm.runInNewContext(read('web/search-core.js'), tab);
  assert.equal(typeof tab.S2SSearch.find, 'function');
  const kept = tab.S2SSearch;
  vm.runInNewContext(read('web/search-core.js'), tab);
  assert.equal(tab.S2SSearch, kept, 'The current core loads once');
  console.log(JSON.stringify({ rows: entries.length, namesWithTheSameFirstResult: names }));
})().catch(error => { console.error(error); process.exitCode = 1; });
