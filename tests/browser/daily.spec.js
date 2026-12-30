const { test, expect } = require('@playwright/test');
const { nativeTabKey } = require('./native-keyboard');
const AxeBuilder = require('@axe-core/playwright').default;
const { readFileSync, readdirSync } = require('node:fs');
const { createHash } = require('node:crypto');
const { execFileSync } = require('node:child_process');
const path = require('node:path');

const root = path.resolve(__dirname, '../..');
const artifact = path.resolve(process.env.QA_DIST || path.join(root, 'dist'));
const digest = bytes => createHash('sha256').update(bytes).digest('hex');
const manifestBytes = readFileSync(path.join(artifact, 'manifest.json'));
const manifest = JSON.parse(manifestBytes);
const sourceDirectory = path.join(root, 'data/daily-scan');
const sourceFiles = readdirSync(sourceDirectory).filter(name => /^\d{4}-\d{2}-\d{2}\.json$/.test(name)).sort();
const editions = sourceFiles.map(name => JSON.parse(readFileSync(path.join(sourceDirectory, name))));
if (!editions.length) throw new Error('Daily browser checks require actual committed source snapshots');
const latest = editions.at(-1);
const previous = editions.at(-2) || latest;
const oldest = editions[0];
// Sample at most three real dates inside fixed tests; adding a day adds no cases.
const sampled = [...new Map([latest, previous, oldest].map(edition => [edition.date, edition])).values()];
const contentRoutes = [{ route: '/daily/', edition: latest }, ...sampled.map(edition => ({
  route: `/daily/${edition.date}/`, edition,
}))];
const readingRoutes = [{ route: '/daily/', edition: latest }, ...sampled.filter(edition => edition !== latest)
  .map(edition => ({ route: `/daily/${edition.date}/`, edition }))];
const sourceCommit = execFileSync('git', ['rev-parse', 'HEAD'], { cwd: root, encoding: 'utf8' }).trim();
const sourceTree = execFileSync('git', ['rev-parse', 'HEAD^{tree}'], { cwd: root, encoding: 'utf8' }).trim();
const sourceHashes = Object.fromEntries(sampled.map(edition => [edition.date,
  digest(readFileSync(path.join(sourceDirectory, edition.date + '.json')))]));

async function verifiedResponse(request, route, filename) {
  const response = await request.get(route);
  expect(response.ok(), route).toBeTruthy();
  const bytes = await response.body();
  expect(manifest.sha256[filename], 'Frozen artifact must bind ' + filename).toMatch(/^[a-f0-9]{64}$/);
  expect(digest(bytes), 'Exact frozen response: ' + route).toBe(manifest.sha256[filename]);
  return bytes;
}

function isCloudflareRumAccessError(error) {
  const message = '/sciencetostartup.com/cdn-cgi/rum? due to access control checks.';
  if (error.message !== message || typeof error.stack !== 'string') return false;
  const [headline, ...frames] = error.stack.trimEnd().split('\n');
  const beaconFrame = /^    at [^(]+\(https:\/\/static\.cloudflareinsights\.com\/beacon\.min\.js\/v[a-f0-9]+:\d+:\d+\)$/;
  return headline === 'XMLHttpRequest cannot load https:/' + message &&
    frames.length > 0 && frames.every(frame => beaconFrame.test(frame));
}

test.beforeEach(async ({ page, request, browserName, baseURL }, info) => {
  const response = await request.get('/manifest.json');
  expect(response.ok()).toBeTruthy();
  const actual = await response.body();
  expect(digest(actual), 'Server must serve this checkout\'s complete frozen manifest').toBe(digest(manifestBytes));
  expect(JSON.parse(actual)).toEqual(manifest);
  await info.attach('daily-source-artifact-identity.json', {
    body: Buffer.from(JSON.stringify({ sourceCommit, sourceTree, sourceSnapshots: sourceHashes,
      buildId: manifest.build_id, editorialReleaseId: manifest.editorial_release_id,
      manifestSHA256: digest(manifestBytes), sampledDates: sampled.map(edition => edition.date) })),
    contentType: 'application/json',
  });
  info._dailyRuntimeErrors = [];
  info._dailyCloudflareRumErrors = [];
  page.on('pageerror', error => {
    if (browserName === 'webkit' && baseURL === 'https://sciencetostartup.com' && isCloudflareRumAccessError(error)) {
      info._dailyCloudflareRumErrors.push({ message: error.message, stack: error.stack });
    } else {
      info._dailyRuntimeErrors.push(error.stack || error.message);
    }
  });
});

test.afterEach(async ({ page }, info) => {
  if (info._dailyCloudflareRumErrors?.length) {
    await info.attach('daily-cloudflare-rum-errors.json', {
      body: Buffer.from(JSON.stringify(info._dailyCloudflareRumErrors)), contentType: 'application/json',
    });
  }
  if (info.status !== info.expectedStatus) {
    let evidence;
    try {
      evidence = await page.evaluate(() => ({ url: location.href, readyState: document.readyState,
        edition: document.querySelector('.daily-scan')?.dataset.edition || null,
        navigationType: performance.getEntriesByType('navigation')[0]?.type || null,
        readingState: history.state?.s2sDailyReading ?? null, unrelatedState: history.state?.dailyTest ?? null,
        scrollRestoration: history.scrollRestoration, scrollX, scrollY,
        openIDs: [...document.querySelectorAll('.scan-item')].filter(row => row.querySelector('details').open).map(row => row.id) }));
    } catch (error) { evidence = { url: page.url(), diagnosticError: error.message }; }
    await info.attach('daily-history-failure.json', { body: Buffer.from(JSON.stringify(evidence)), contentType: 'application/json' });
  }
  expect(info._dailyRuntimeErrors || [], 'Unexpected Daily runtime errors').toEqual([]);
});

async function assertContent(page, edition) {
  await expect(page.locator('.daily-scan')).toHaveAttribute('data-edition', edition.date);
  const actual = await page.locator('.scan-item').evaluateAll(rows => rows.map(row => {
    const text = element => {
      const copy = element.cloneNode(true);
      copy.querySelectorAll('[aria-hidden="true"]').forEach(node => node.remove());
      return copy.textContent.trim();
    };
    const field = label => [...row.querySelectorAll('dl > div')]
      .find(pair => pair.querySelector('dt').textContent === label).querySelector('dd').textContent;
    return { id: row.id, kind: row.dataset.kind, topics: row.dataset.topics.split('|'),
      publisher: row.querySelector('.scan-meta > span:nth-child(2)').textContent,
      publishedOn: row.querySelector('time').getAttribute('datetime'),
      title: text(row.querySelector('h2 a')), primaryURL: row.querySelector('h2 a').getAttribute('href'),
      explanation: row.querySelector('.scan-explanation').textContent,
      focus: field('Focus'), finding: field('Finding'), caveat: field('Limits'),
      readScope: field('Read scope'), dateBasis: field('Source date').split(' · ').slice(1).join(' · '),
      sources: [...row.querySelectorAll('.scan-sources a')].map(link => ({
        url: link.getAttribute('href'), label: text(link),
      })), permalink: row.querySelector('.scan-permalink').getAttribute('href') };
  }));
  expect(actual).toEqual(edition.items.map(item => ({
    id: item.id, kind: item.kind, topics: item.topics, publisher: item.publisher,
    publishedOn: item.published_on, title: item.title, primaryURL: item.sources[0].url,
    explanation: item.explanation.map(sentence => sentence.trim()).join(' '),
    focus: item.focus, finding: item.finding, caveat: item.caveat, readScope: item.read_scope,
    dateBasis: item.date_basis, sources: item.sources.map(({ url, label }) => ({ url, label })),
    permalink: `/daily/${edition.date}/#${item.id}`,
  })));
  await expect(page.locator('.scan-explanation:visible')).toHaveCount(edition.items.length);
}

async function assertSelections(page, items, total = latest.items.length) {
  await expect.poll(() => page.locator('.scan-item:visible').evaluateAll(rows => rows.map(row => row.id)))
    .toEqual(items.map(item => item.id));
  await expect(page.locator('#scan-count')).toHaveText(`${items.length} of ${total} selections`);
}

function distinctiveSearch(edition = latest) {
  const fold = text => text.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
  for (const item of edition.items) {
    for (const word of item.title.match(/[\p{L}\p{N}]{7,}/gu) || []) {
      const query = fold(word).slice(0, -1);
      if (edition.items.every(other => other === item || !fold(JSON.stringify(other)).includes(query))) {
        return { item, query };
      }
    }
  }
  throw new Error('Real Daily source must supply a distinctive title prefix for search coverage');
}

const archiveToggle = page => page.getByText('Snapshot archive and feeds', { exact: true });
const filterToggle = page => page.getByText('Search and filter', { exact: true });

async function openFilters(page) {
  const toggle = filterToggle(page);
  if (await toggle.isVisible() && !(await page.locator('.scan-filter-disclosure').evaluate(node => node.open))) {
    await toggle.click();
  }
  await expect(page.getByRole('searchbox', { name: 'Search', exact: true })).toBeVisible();
}

test('Daily latest and bounded archives match complete committed snapshots and frozen responses', async ({ page, request }) => {
  test.setTimeout(60_000);
  for (const { route, edition } of contentRoutes) {
    await verifiedResponse(request, route, route.slice(1) + 'index.html');
    const snapshotPath = `daily/${edition.date}/snapshot.json`;
    expect(digest(await verifiedResponse(request, '/' + snapshotPath, snapshotPath))).toBe(sourceHashes[edition.date]);
    await page.goto(route);
    await expect(page.locator('link[rel="canonical"]')).toHaveAttribute('href', 'https://sciencetostartup.com' + route);
    await expect(page).toHaveTitle(new RegExp(edition.date.slice(0, 4)));
    await expect(page.locator('link[rel="alternate"][type="application/rss+xml"]')).toHaveAttribute('href', '/daily/feed.xml');
    await expect(page.locator('link[rel="alternate"][type="application/feed+json"]')).toHaveAttribute('href', '/daily/feed.json');
    const feeds = page.getByRole('navigation', { name: 'Follow Daily scan' });
    const rss = feeds.getByRole('link', { name: 'RSS', exact: true });
    const archive = page.locator('.scan-archive-disclosure');
    await expect(archive).toHaveJSProperty('open', false);
    await expect(rss).toBeVisible();
    await expect(rss).toHaveAttribute('href', '/daily/feed.xml');
    await expect(page.locator('.scan-issue')).toHaveAttribute('datetime', edition.date);
    await archiveToggle(page).click();
    await expect(archive.getByRole('link', { name: 'JSON Feed', exact: true })).toHaveAttribute('href', '/daily/feed.json');
    await openFilters(page);
    await expect(page.locator('.scan-controls')).toBeVisible();
    await assertContent(page, edition);
    expect(await page.locator('#scan-date option').evaluateAll(options => options.map(option => option.value)))
      .toEqual(editions.map(entry => entry.date).reverse());
  }
});

test('Daily feeds bind immutable editions without invented publication times', async ({ page, request }) => {
  const expected = editions.slice(-30).reverse();
  const json = JSON.parse(await verifiedResponse(request, '/daily/feed.json', 'daily/feed.json'));
  expect(json.version).toBe('https://jsonfeed.org/version/1.1');
  expect(json.items.map(item => item.id)).toEqual(expected.map(edition => `https://sciencetostartup.com/daily/${edition.date}/`));
  for (const [index, item] of json.items.entries()) {
    expect(item.url).toBe(item.id);
    expect(item.date_published).toBeUndefined();
    expect(item.date_modified).toBeUndefined();
    expect(item.content_text).toContain(expected[index].items[0].title);
    expect(item.content_text).toContain(expected[index].items[0].caveat);
    expect(item.content_text).toContain(`/daily/${expected[index].date}/#${expected[index].items[0].id}`);
  }
  const rss = (await verifiedResponse(request, '/daily/feed.xml', 'daily/feed.xml')).toString('utf8');
  const parsed = await page.evaluate(xml => {
    const document = new DOMParser().parseFromString(xml, 'application/xml');
    return { error: Boolean(document.querySelector('parsererror')),
      ids: [...document.querySelectorAll('item guid')].map(node => node.textContent),
      timestamps: document.querySelectorAll('pubDate,lastBuildDate').length };
  }, rss);
  expect(parsed).toEqual({ error: false, ids: json.items.map(item => item.id), timestamps: 0 });
});

test('Daily topic and type controls select exactly the source-backed items and update URLs', async ({ page }) => {
  await page.goto('/daily/');
  await openFilters(page);
  const topics = await page.locator('#scan-topic option').evaluateAll(options => options.map(option => option.value).filter(Boolean));
  expect(topics).toEqual(['RLHF', 'Data', 'Evaluation', 'Companies']);
  for (const topic of topics) {
    await page.getByLabel('Topic', { exact: true }).selectOption(topic);
    await assertSelections(page, latest.items.filter(item => item.topics.includes(topic)));
    expect(new URL(page.url()).searchParams.get('topic')).toBe(topic);
  }
  await page.getByLabel('Topic', { exact: true }).selectOption('');
  const kinds = await page.locator('#scan-kind option').evaluateAll(options => options.map(option => option.value).filter(Boolean));
  expect(kinds).toEqual(['Paper', 'Dataset', 'Release', 'Company news']);
  for (const kind of kinds) {
    await page.getByLabel('Type', { exact: true }).selectOption(kind);
    await assertSelections(page, latest.items.filter(item => item.kind === kind));
    expect(new URL(page.url()).searchParams.get('type')).toBe(kind);
  }
});

test('Daily prefix search combines filters, restores URLs, and resets empty results accessibly', async ({ page }) => {
  const { item, query } = distinctiveSearch();
  const params = new URLSearchParams({ q: query, topic: item.topics[0], type: item.kind });
  await page.goto('/daily/?' + params);
  await assertSelections(page, [item]);
  await expect(page.getByLabel('Search', { exact: true })).toHaveValue(query);
  await expect(page.getByLabel('Topic', { exact: true })).toHaveValue(item.topics[0]);
  await expect(page.getByLabel('Type', { exact: true })).toHaveValue(item.kind);
  await page.reload();
  await assertSelections(page, [item]);
  await page.getByLabel('Search', { exact: true }).fill('daily-no-such-selection-987654321');
  await assertSelections(page, []);
  await expect(page.locator('#scan-empty')).toBeVisible();
  await page.locator('#scan-empty-reset').focus();
  await page.keyboard.press('Enter');
  await assertSelections(page, latest.items);
  await expect(page.getByLabel('Search', { exact: true })).toBeFocused();
  await expect(page.locator('#scan-empty')).toBeHidden();
  await expect(page.locator('#scan-reset')).toBeHidden();
  for (const key of ['q', 'topic', 'type']) expect(new URL(page.url()).searchParams.has(key)).toBe(false);
  await page.getByLabel('Search', { exact: true }).fill(query);
  await page.locator('#scan-reset').click();
  await assertSelections(page, latest.items);
});

test('Daily date navigation retains filters and restores the open issue on Back', async ({ page }) => {
  const { item, query } = distinctiveSearch();
  const params = new URLSearchParams({ q: query, topic: item.topics[0], type: item.kind, reader: 'keep' });
  await page.goto('/daily/?' + params);
  const navigation = page.getByRole('navigation', { name: 'Snapshots', exact: true });
  const date = page.getByLabel('Snapshot date');
  const go = navigation.getByRole('button', { name: 'Go', exact: true });
  const previousLink = navigation.getByRole('link', { name: /^Previous snapshot · / });
  const nextLink = navigation.getByRole('link', { name: /^Next snapshot · / });
  const datedURL = edition => new URL(`/daily/${edition.date}/?${params}`, page.url()).href;
  const latestURL = page.url();
  await expect(previousLink).toHaveAttribute('href', datedURL(previous));
  await previousLink.click();
  await expect(page).toHaveURL(datedURL(previous));
  await expect(date).toHaveValue(previous.date);
  await expect(page.getByLabel('Search', { exact: true })).toHaveValue(query);
  await expect(page.getByLabel('Topic', { exact: true })).toHaveValue(item.topics[0]);
  await expect(page.getByLabel('Type', { exact: true })).toHaveValue(item.kind);
  await nextLink.click();
  await expect(page).toHaveURL(datedURL(latest));
  const archiveSummary = archiveToggle(page);
  const openArticle = page.locator('.scan-item:not([hidden]) details').first();
  await openArticle.locator('summary').click();
  await archiveSummary.focus();
  await page.keyboard.press('Enter');
  const oldestLink = navigation.locator('.scan-archive a').last();
  await expect(oldestLink).toHaveAttribute('href', datedURL(oldest));
  await oldestLink.focus();
  const archiveScroll = await page.evaluate(() => scrollY);
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(datedURL(oldest));
  await page.goBack();
  await expect(page).toHaveURL(datedURL(latest));
  await expect(oldestLink).toBeFocused();
  await expect(openArticle).toHaveAttribute('open', '');
  await assertSelections(page, [item]);
  expect(await page.evaluate(wanted => Math.abs(scrollY - wanted), archiveScroll)).toBeLessThanOrEqual(2);
  await page.goForward();
  await expect(page).toHaveURL(datedURL(oldest));
  await page.goto(latestURL);
  const details = page.locator('.scan-item:not([hidden]) details').first();
  await details.locator('summary').click();
  if (!(await date.isVisible())) await archiveSummary.press('Enter');
  await date.selectOption(previous.date);
  await expect(page).toHaveURL(latestURL);
  await go.focus();
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(datedURL(previous));
  await page.goBack();
  await expect(page).toHaveURL(latestURL);
  await expect(date).toHaveValue(latest.date);
  await expect(go).toBeFocused();
  await expect(details).toHaveAttribute('open', '');
  await assertSelections(page, [item]);
  await page.goForward();
  await expect(page).toHaveURL(datedURL(previous));
});

test('Daily previous and next snapshot links regain focus on cold Back', async ({ page, browserName, isMobile }) => {
  test.skip(browserName !== 'chromium' && !(browserName === 'webkit' && isMobile),
    'Exercise cold returns in Chromium and phone WebKit');
  test.skip(latest === previous, 'Two published snapshots are required');
  const steps = [
    { from: '/daily/', to: `/daily/${previous.date}/`, name: /^Previous snapshot · /, width: 320, height: 640 },
    { from: `/daily/${previous.date}/`, to: `/daily/${latest.date}/`, name: /^Next snapshot · /, width: 390, height: 844 },
  ];
  for (const { from, to, name, width, height } of steps) {
    await page.setViewportSize({ width, height });
    await page.goto(from);
    const origin = page.url();
    const start = await page.evaluate(() => performance.timeOrigin);
    const link = page.getByRole('link', { name });
    await link.press('Enter');
    await expect(page).toHaveURL(to);
    await traversePermalinkHistory(page, 'goBack', origin);
    expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(start);
    await expect(link).toBeFocused();
  }
});

async function settledReading(link) {
  await expect(link).toBeInViewport();
  // Focus and fragment scrolling respect the site's smooth-scroll setting.
  return link.evaluate(element => new Promise((resolve, reject) => {
    const started = performance.now();
    let lastY = scrollY, lastTop = element.getBoundingClientRect().top, stable = 0;
    function sample() {
      const top = element.getBoundingClientRect().top;
      stable = Math.abs(scrollY - lastY) <= 0.25 && Math.abs(top - lastTop) <= 0.25 ? stable + 1 : 0;
      lastY = scrollY; lastTop = top;
      if (stable >= 4) resolve({ y: scrollY, top,
        open: [...document.querySelectorAll('.scan-item')].filter(row => row.querySelector('details').open).map(row => row.id) });
      else if (performance.now() - started > 3000) reject(new Error('Daily reading position did not settle'));
      else requestAnimationFrame(sample);
    }
    requestAnimationFrame(sample);
  }));
}

test('Daily restores the exact external article link on cold Back', async ({ page, isMobile, request }) => {
  test.setTimeout(60_000);
  await verifiedResponse(request, '/daily-scan.js', 'daily-scan.js');
  await page.setViewportSize(isMobile ? { width: 320, height: 640 } : { width: 1440, height: 900 });
  await page.addInitScript(() => {
    if (location.pathname === '/daily/') addEventListener('unload', () => {});
  });
  const item = latest.items[0];
  const destination = new URL(item.sources[0].url);
  await page.route(url => url.origin === destination.origin && url.pathname === destination.pathname &&
    url.search === destination.search, route => route.fulfill({ body: 'Original source', contentType: 'text/html' }));

  await page.goto('/daily/');
  const origin = page.url();
  const row = page.locator(`.scan-item[id="${item.id}"]`);
  const details = row.locator('details');
  await details.locator('summary').press('Enter');
  await page.evaluate(() => history.replaceState({ ...history.state, reader: 'keep' }, ''));
  // Both links have the same destination, but Back should return to the one used.
  for (const link of [row.locator('h2 a'), details.locator('.scan-sources a').first()]) {
    await expect(link).toHaveAttribute('href', item.sources[0].url);
    const started = await page.evaluate(() => performance.timeOrigin);
    await link.evaluate(anchor => anchor.scrollIntoView({ block: 'center', behavior: 'instant' }));
    const before = await settledReading(link);
    await link.press('Enter');
    await expect(page).toHaveURL(destination.href);
    await traversePermalinkHistory(page, 'goBack', origin);
    expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(started);
    await expect(link).toBeFocused();
    await expect(details).toHaveAttribute('open', '');
    const after = await settledReading(link);
    expect(Math.abs(after.top - before.top)).toBeLessThanOrEqual(2);
    expect(after.open).toEqual(before.open);
    expect(await page.evaluate(() => history.state.reader)).toBe('keep');
  }
});

test('Daily cold Back restores the feed link inside the open archive', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.addInitScript(() => {
    if (location.pathname === '/daily/') addEventListener('unload', () => {});
  });
  await page.goto('/daily/');
  const origin = page.url();
  const document = await page.evaluate(() => performance.timeOrigin);
  const archive = page.locator('.scan-archive-disclosure');
  const feed = archive.getByRole('link', { name: 'JSON Feed', exact: true });
  const feedURL = new URL('/daily/feed.json', origin).href;
  await expect(feed).toBeHidden();
  await archiveToggle(page).press('Enter');
  await expect(feed).toHaveAttribute('href', '/daily/feed.json');
  // The browser can download a feed based on its MIME type. Serve a document
  // at the exact link to exercise its same-tab history without that variance.
  await page.route(feedURL, route => route.fulfill({ body: 'Daily JSON Feed', contentType: 'text/html' }));
  await feed.press('Enter');
  await expect(page).toHaveURL(feedURL);
  await traversePermalinkHistory(page, 'goBack', origin);
  expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(document);
  await expect(archive).toHaveJSProperty('open', true);
  await expect(feed).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(archive.getByRole('link', { name: 'Research editions', exact: true })).toBeFocused();
});

test('Daily cold Back restores the open mobile menu and the chosen link', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.addInitScript(() => {
    if (location.pathname === '/daily/') addEventListener('unload', () => {});
  });
  await page.goto('/daily/');
  const origin = page.url();
  const document = await page.evaluate(() => performance.timeOrigin);
  const story = page.locator('.scan-item details').first();
  const menu = page.locator('.site-header > .site-menu');
  const research = menu.getByRole('link', { name: 'Research', exact: true });
  const destination = 'https://sciencetostartup.com/research/';
  if (new URL(destination).origin !== new URL(origin).origin) {
    await page.route(destination, route => route.fulfill({ body: 'Research', contentType: 'text/html' }));
  }

  await story.locator('summary').press('Enter');
  await menu.locator('summary').press('Enter');
  await expect(research).toHaveAttribute('href', destination);
  await research.press('Enter');
  await expect(page).toHaveURL(destination);
  await traversePermalinkHistory(page, 'goBack', origin);
  expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(document);
  await expect(menu).toHaveJSProperty('open', true);
  await expect(story).toHaveJSProperty('open', true);
  await expect(research).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(menu.getByRole('link', { name: 'Courses', exact: true })).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(menu.getByRole('link', { name: 'Consulting', exact: true })).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(menu.getByRole('link', { name: 'Companies', exact: true })).toBeFocused();
});

test('Daily deep links reveal filtered items and native disclosures support keyboard and history', async ({ page, browserName }) => {
  async function restoredReading(link, saved) {
    await expect.poll(() => page.locator('.scan-item').evaluateAll(rows => rows
      .filter(row => row.querySelector('details').open).map(row => row.id))).toEqual(saved.open);
    await expect(link).toBeInViewport();
    await expect.poll(async () => Math.abs(await page.evaluate(() => scrollY) - saved.y)).toBeLessThanOrEqual(2);
    await expect.poll(async () => Math.abs(await link.evaluate(element => element.getBoundingClientRect().top) - saved.top)).toBeLessThanOrEqual(2);
    const settled = await settledReading(link);
    expect(Math.abs(settled.y - saved.y)).toBeLessThanOrEqual(2);
    expect(Math.abs(settled.top - saved.top)).toBeLessThanOrEqual(2);
  }
  const first = latest.items[0];
  const last = latest.items.at(-1);
  await page.goto('/daily/?q=daily-no-such-selection-987654321#' + last.id);
  const target = page.locator('.scan-item[id=' + JSON.stringify(last.id) + ']');
  await expect(target).toBeInViewport();
  await expect(target.locator('details')).toHaveAttribute('open', '');
  await assertSelections(page, latest.items);
  expect(new URL(page.url()).searchParams.has('q')).toBe(false);
  await page.keyboard.press(nativeTabKey(browserName));
  await expect(target.locator('h2 a')).toBeFocused();
  const summary = target.locator('summary');
  await summary.focus();
  await page.keyboard.press('Enter');
  await expect(target.locator('details')).not.toHaveAttribute('open', '');
  await page.keyboard.press('Space');
  await expect(target.locator('details')).toHaveAttribute('open', '');
  await expect(target.locator('dd').filter({ hasText: last.caveat })).toBeVisible();
  const firstRow = page.locator('.scan-item[id=' + JSON.stringify(first.id) + ']');
  await firstRow.locator('summary').focus();
  await page.keyboard.press('Enter');
  await firstRow.locator('.scan-permalink').focus();
  await page.evaluate(() => history.replaceState({ ...history.state, dailyTest: { preserved: true } }, '', location.href));
  // This is where the reader leaves the original entry. Its URL still has
  // #last, but Back restores this reading position rather than a fresh visit.
  const returnReading = await settledReading(firstRow.locator('.scan-permalink'));
  expect(returnReading.open).toEqual([first.id, last.id]);
  const returnURL = page.url();
  await page.keyboard.press('Enter');
  const permanentFirst = page.locator('.scan-item[id=' + JSON.stringify(first.id) + ']');
  await expect(page).toHaveURL(url => url.pathname === `/daily/${latest.date}/` && url.hash === '#' + first.id);
  await expect(permanentFirst).toBeInViewport();
  await expect(permanentFirst.locator('details')).toHaveAttribute('open', '');
  expect(new URL(page.url()).hash).toBe('#' + first.id);
  const forwardReading = await settledReading(permanentFirst.locator('h2 a'));
  expect(forwardReading.open).toEqual([first.id]);
  const forwardURL = page.url();
  await page.goBack();
  await expect(page).toHaveURL(returnURL);
  expect(new URL(page.url()).hash).toBe('#' + last.id);
  await restoredReading(firstRow.locator('.scan-permalink'), returnReading);
  expect(await page.evaluate(() => history.state.dailyTest)).toEqual({ preserved: true });
  await assertSelections(page, latest.items);
  await page.goForward();
  await expect(page).toHaveURL(forwardURL);
  expect(new URL(page.url()).hash).toBe('#' + first.id);
  await restoredReading(permanentFirst.locator('h2 a'), forwardReading);
});

async function traversePermalinkHistory(page, direction, destination) {
  try { await page[direction]({ waitUntil: 'commit', timeout: 5_000 }); }
  // A cached return can change the URL without Playwright observing a commit.
  catch (error) { if (page.url() !== destination) throw error; }
  await expect(page).toHaveURL(destination);
}

async function phoneFragmentHighlight(page, scripting, browserName) {
  const audited = latest.items.find(item => item.id === 'dominobench');
  const { item, query } = audited ? { item: audited, query: audited.id } : distinctiveSearch();
  const row = page.locator(`.scan-item[id="${item.id}"]`);
  const details = row.locator('details');
  const permalink = row.locator('.scan-permalink');
  const headline = row.locator('h2 a');
  const markedRows = page.locator('.scan-item[data-fragment-target]');
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/daily/?q=' + encodeURIComponent(query));
  if (scripting) await assertSelections(page, [item]);
  const start = page.url();
  const destination = new URL(`/daily/${latest.date}/#${item.id}`, start).href;
  await row.locator('summary').press('Enter');
  await permalink.focus();
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(destination);

  async function reading() {
    await page.waitForLoadState('load');
    await page.evaluate(() => document.fonts.ready);
    await expect(row).toHaveCSS('background-color', 'rgb(234, 240, 229)');
    await expect(row).toHaveCSS('box-shadow', 'rgb(234, 240, 229) 8px 0px 0px 0px, rgb(234, 240, 229) -8px 0px 0px 0px');
    if (scripting) {
      await expect(details).toHaveAttribute('open', '');
    } else {
      await expect(markedRows).toHaveCount(0);
      await expect(page.locator('.scan-item:target')).toHaveAttribute('id', item.id);
      await expect(details).not.toHaveAttribute('open', '');
    }
    await expect(headline).toBeInViewport();
    const position = scripting ? await settledReading(headline) : await headline.evaluate(link => ({
      y: scrollY, top: link.getBoundingClientRect().top,
    }));
    return { ...position, ...await page.evaluate(() => ({ document: performance.timeOrigin,
      navigationType: performance.getEntriesByType('navigation')[0].type })) };
  }

  const arrival = await reading();
  await traversePermalinkHistory(page, 'goBack', start);
  await expect(markedRows).toHaveCount(0);
  await traversePermalinkHistory(page, 'goForward', destination);
  const forward = await reading();
  if (scripting) {
    await expect(markedRows).toHaveCount(1);
    await expect(markedRows).toHaveAttribute('id', item.id);
    expect(forward.open).toEqual(arrival.open);
  }
  expect(forward.navigationType).toBe('back_forward');
  expect(forward.document).not.toBe(arrival.document);
  expect(Math.abs(forward.y - arrival.y)).toBeLessThanOrEqual(2);
  expect(Math.abs(forward.top - arrival.top)).toBeLessThanOrEqual(2);
  await page.keyboard.press(nativeTabKey(browserName));
  await expect(headline).toBeFocused();
}

test('Daily phone WebKit keeps the story highlight on cold Forward', async ({ page, request, browserName, isMobile }) => {
  test.skip(browserName !== 'webkit' || !isMobile, 'Exercise the iPhone WebKit history return');
  await verifiedResponse(request, '/daily-scan.js', 'daily-scan.js');
  await verifiedResponse(request, '/daily-scan.css', 'daily-scan.css');
  await phoneFragmentHighlight(page, true, browserName);
});

test('Daily story highlight follows the visible fragment as filters and history change', async ({ page }) => {
  const [first, second] = latest.items;
  const rows = page.locator('.scan-item');
  const markedRows = page.locator('.scan-item[data-fragment-target]');
  const search = page.getByRole('searchbox', { name: 'Search', exact: true });
  const address = `/daily/${latest.date}/`;
  const query = 'daily-no-such-selection-987654321';
  const filteredAddress = address + '?q=' + query;
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto(address);

  async function expectHighlight(id) {
    await expect(markedRows).toHaveCount(id ? 1 : 0);
    if (id) await expect(markedRows).toHaveAttribute('id', id);
    await expect.poll(() => rows.filter({ visible: true }).evaluateAll(items => items
      .filter(row => getComputedStyle(row).backgroundColor === 'rgb(234, 240, 229)').map(row => row.id)))
      .toEqual(id ? [id] : []);
  }

  await expectHighlight();
  await rows.nth(0).locator('summary').press('Enter');
  await rows.nth(0).locator('.scan-permalink').press('Enter');
  await expect(page).toHaveURL(address + '#' + first.id);
  await expectHighlight(first.id);
  await rows.nth(0).locator('summary').press('Enter');
  await openFilters(page);
  const entries = await page.evaluate(() => history.length);
  await search.fill(query);
  await expect(page).toHaveURL(filteredAddress);
  await expect(search).toBeFocused();
  expect(await page.evaluate(() => history.length)).toBe(entries);
  await expect(rows.nth(0)).toBeHidden();
  await expectHighlight();
  await search.clear();
  await expect(page).toHaveURL(address);
  await expect(rows.nth(0)).toBeVisible();
  await expectHighlight();
  await expect(rows.nth(0).locator('details')).not.toHaveAttribute('open', '');

  await search.fill(query);
  await page.reload();
  await expect(page).toHaveURL(filteredAddress);
  await expect(search).toHaveValue(query);
  await assertSelections(page, []);
  await search.clear();

  await rows.nth(1).locator('summary').press('Enter');
  await rows.nth(1).locator('.scan-permalink').press('Enter');
  await expect(page).toHaveURL(address + '#' + second.id);
  await expectHighlight(second.id);
  const encoded = `#%${first.id.charCodeAt(0).toString(16)}${first.id.slice(1)}`;
  await page.goto(address + encoded);
  await expectHighlight(first.id);
  await page.goto(address + '#%');
  await expectHighlight();
  await traversePermalinkHistory(page, 'goBack', new URL(address + encoded, page.url()).href);
  await expectHighlight(first.id);
  await page.evaluate(() => { location.hash = ''; });
  await expectHighlight();
});

const datedKeyboardCases = [...new Set([latest, oldest])]
  .map(edition => ({ label: edition.date, route: `/daily/${edition.date}/`, edition }));
const filteredKeyboardCase = { label: 'filtered latest', route: '/daily/', edition: latest };

async function keyboardPermalinkHistory(page, { route, edition }, { recreated = false, tabBeforeForward = true } = {}) {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const search = page.getByLabel('Search', { exact: true });
  const topic = page.getByLabel('Topic', { exact: true });
  const kind = page.getByLabel('Type', { exact: true });
  const filtered = route === '/daily/';
  const { item, query } = filtered ? distinctiveSearch() : { item: edition.items[Math.floor((edition.items.length - 1) / 2)], query: '' };
  await page.goto(route);
  const archive = page.locator('.scan-archive-disclosure');
  await archive.locator('summary').press('Enter');
  await expect(archive).toHaveAttribute('open', '');
  if (filtered) {
    await openFilters(page);
    await topic.selectOption(item.topics[0]);
    await kind.selectOption(item.kind);
    await search.pressSequentially(query);
    await assertSelections(page, [item], edition.items.length);
  }

  const row = page.locator('.scan-item[id=' + JSON.stringify(item.id) + ']');
  await row.locator('summary').press('Enter');
  const permalink = row.locator('.scan-permalink');
  for (let i = 0; i < item.sources.length + 1; i++) await page.keyboard.press('Tab');
  await expect(permalink).toBeFocused();
  const nextItem = edition.items[edition.items.indexOf(item) + 1];
  const next = filtered || !nextItem ? page.locator('.scan-notes summary') :
    page.locator('.scan-item[id=' + JSON.stringify(nextItem.id) + '] h2 a');
  await page.keyboard.press('Tab');
  await expect(next).toBeFocused();
  await page.keyboard.press('Shift+Tab');
  await expect(permalink).toBeFocused();
  const startURL = page.url();
  const start = await settledReading(permalink);
  const startDocument = await page.evaluate(() => performance.timeOrigin);

  await page.keyboard.press('Enter');
  const targetURL = new URL(`/daily/${edition.date}/#${item.id}`, startURL).href;
  await expect(page).toHaveURL(targetURL);
  const details = row.locator('details');
  const headline = row.locator('h2 a');
  await expect(details).toHaveAttribute('open', '');
  const arrival = await settledReading(headline);
  const arrivalDocument = await page.evaluate(() => performance.timeOrigin);
  if (!filtered) expect(arrivalDocument).toBe(startDocument);
  await traversePermalinkHistory(page, 'goBack', startURL);
  await expect(permalink).toBeFocused();
  await assertSelections(page, filtered ? [item] : edition.items, edition.items.length);
  await expect(search).toHaveValue(query);
  await expect(topic).toHaveValue(filtered ? item.topics[0] : '');
  await expect(kind).toHaveValue(filtered ? item.kind : '');
  await expect(archive).toHaveAttribute('open', '');
  const back = await settledReading(permalink);
  expect(back.open).toEqual(start.open);
  expect(Math.abs(back.y - start.y)).toBeLessThanOrEqual(2);
  expect(Math.abs(back.top - start.top)).toBeLessThanOrEqual(2);
  if (tabBeforeForward) {
    await page.keyboard.press('Tab');
    await expect(next).toBeFocused();
  }
  await traversePermalinkHistory(page, 'goForward', targetURL);
  await expect(details).toHaveAttribute('open', '');
  const forward = await settledReading(headline);
  expect(forward.open).toEqual(arrival.open);
  expect(Math.abs(forward.y - arrival.y)).toBeLessThanOrEqual(2);
  expect(Math.abs(forward.top - arrival.top)).toBeLessThanOrEqual(2);
  if (!filtered) expect(await page.evaluate(() => performance.timeOrigin)).toBe(arrivalDocument);
  if (recreated) expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(arrivalDocument);
  await page.keyboard.press('Tab');
  await expect(headline).toBeFocused();
  return { row, details, startURL, targetURL };
}

for (const scenario of [filteredKeyboardCase, ...datedKeyboardCases]) {
  test(`Daily ${scenario.label} permalink Back and Forward restore the reading position`, async ({ page }) => {
    await keyboardPermalinkHistory(page, scenario);
  });
}

test('Daily dated permalink immediate Forward starts Tab at the target headline', async ({ page }) => {
  await keyboardPermalinkHistory(page, datedKeyboardCases[0], { tabBeforeForward: false });
});

for (const direction of ['back', 'forward']) {
  test(`Daily dated permalink ${direction} honors the first trusted Tab after hashchange`, async ({ page, request }) => {
    await verifiedResponse(request, '/daily-scan.js', 'daily-scan.js');
    const { route, edition } = datedKeyboardCases[0];
    const index = Math.floor((edition.items.length - 1) / 2);
    const row = page.locator('.scan-item').nth(index);
    const permalink = row.locator('.scan-permalink');
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto(route);
    const startURL = page.url();
    const documentStart = await page.evaluate(() => performance.timeOrigin);
    await row.locator('summary').press('Enter');
    await permalink.press('Enter');
    const targetURL = startURL + '#' + edition.items[index].id;
    await expect(page).toHaveURL(targetURL);
    await expect(row.locator('h2')).toBeFocused();
    if (direction === 'forward') {
      await traversePermalinkHistory(page, 'goBack', startURL);
      await expect(permalink).toBeFocused();
    }

    // Hold deferred animation work until after real keyboard input, so the
    // outcome does not depend on the machine's frame rate or input latency.
    const finish = await page.evaluateHandle(direction => {
      const scheduleFrame = window.requestAnimationFrame.bind(window);
      const heldFrames = [];
      window.requestAnimationFrame = callback => heldFrames.push(callback);
      return new Promise(resolve => {
        addEventListener('hashchange', () => {
          let trustedTab = false;
          addEventListener('keydown', event => { trustedTab = event.isTrusted && event.key === 'Tab'; }, { once: true });
          resolve(async () => {
            window.requestAnimationFrame = scheduleFrame;
            for (const frame of heldFrames) scheduleFrame(frame);
            await new Promise(resolve => scheduleFrame(() => scheduleFrame(resolve)));
            return trustedTab;
          });
        }, { once: true });
        history[direction]();
      });
    }, direction);
    await page.keyboard.press('Tab');
    const expected = (direction === 'back' ? page.locator('.scan-item').nth(index + 1) : row).locator('h2 a');
    const firstTab = await expected.evaluate(link => link === document.activeElement);
    const trustedTab = await finish.evaluate(resume => resume());
    await finish.dispose();
    const settledTab = await expected.evaluate(link => link === document.activeElement);
    expect({ trustedTab, firstTab, settledTab }).toEqual({ trustedTab: true, firstTab: true, settledTab: true });
    expect(page.url()).toBe(direction === 'back' ? startURL : targetURL);
    expect(await page.evaluate(() => performance.timeOrigin)).toBe(documentStart);
  });
}

const classicFirefox = test.extend({
  launchOptions: [async ({ launchOptions }, use) => {
    await use({ ...launchOptions, firefoxUserPrefs: { ...launchOptions.firefoxUserPrefs,
      'dom.navigation.webidl.enabled': false, 'browser.sessionhistory.max_total_viewers': 0,
    } });
  }, { scope: 'worker' }],
});

classicFirefox.describe('Daily classic Firefox history', () => {
  classicFirefox.skip(({ browserName }) => browserName !== 'firefox', 'Firefox can disable the Navigation API and history cache');

  classicFirefox('cold Forward reveals a fragment and honors a direct close', async ({ page }) => {
    const { row, details, startURL, targetURL } = await keyboardPermalinkHistory(page, filteredKeyboardCase, { recreated: true });
    expect(await page.evaluate(() => typeof globalThis.navigation)).toBe('undefined');
    await row.locator('summary').press('Enter');
    await expect(details).not.toHaveAttribute('open', '');
    const closedDocument = await page.evaluate(() => performance.timeOrigin);
    await traversePermalinkHistory(page, 'goBack', startURL);
    await expect(row.locator('.scan-permalink')).toBeFocused();
    await traversePermalinkHistory(page, 'goForward', targetURL);
    expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(closedDocument);
    expect((await settledReading(row.locator('h2 a'))).open).toEqual([]);

    const previousLink = page.locator('a.scan-day-step[rel="prev"]');
    const previousURL = new URL(await previousLink.getAttribute('href'), targetURL).href;
    await previousLink.press('Enter');
    await expect(page).toHaveURL(previousURL);
    await traversePermalinkHistory(page, 'goBack', targetURL);
    await expect(previousLink).toBeFocused();
    await expect(previousLink).toBeInViewport();
    expect((await settledReading(previousLink)).open).toEqual([]);
  });

  classicFirefox('cold Forward keeps a manually closed phone filter panel', async ({ page }) => {
    await compactFilterHistory(page, { recreated: true });
  });

  classicFirefox('cold Forward keeps native scroll after a previous Next-link return', async ({ page }) => {
    await compactFilterHistory(page, { recreated: true, revisit: true });
  });

  classicFirefox('cold Forward restores the open Search after clearing a closed phone filter', async ({ page, request }) => {
    await verifiedResponse(request, '/daily-scan.js', 'daily-scan.js');
    await clearedCompactFilterHistory(page);
  });
});

test('Daily shows the complete first headline on the first screen', async ({ page }) => {
  const first = latest.items[0];
  for (const [width, height] of [[320, 640], [390, 844], [1024, 600]]) {
    await test.step(`${width} × ${height}`, async () => {
      await page.setViewportSize({ width, height });
      await page.goto('/daily/');
      await expect(page.locator('#scan-count')).toHaveText(`${latest.items.length} of ${latest.items.length} selections`);
      await page.evaluate(() => document.fonts.ready);
      const headline = page.locator('.scan-item').first().getByRole('link', { name: first.title, exact: true });
      await expect(headline).toHaveAttribute('href', first.sources[0].url);
      const { lines, x, y, documentWidth } = await headline.evaluate(link => {
        const range = document.createRange();
        range.selectNodeContents(link.firstChild);
        return { lines: [...range.getClientRects()].map(({ top, bottom, left, right }) => ({ top, bottom, left, right })),
          x: scrollX, y: scrollY, documentWidth: document.documentElement.scrollWidth };
      });
      expect([x, y]).toEqual([0, 0]);
      expect(documentWidth).toBe(width);
      expect(lines.length).toBeGreaterThan(0);
      for (const line of lines) {
        expect(line.top, JSON.stringify(lines)).toBeGreaterThanOrEqual(0);
        expect(line.left, JSON.stringify(lines)).toBeGreaterThanOrEqual(0);
        expect(line.bottom, JSON.stringify(lines)).toBeLessThanOrEqual(height);
        expect(line.right, JSON.stringify(lines)).toBeLessThanOrEqual(width);
      }
      await expect(page.locator('.scan-issue')).toBeInViewport({ ratio: 1 });
      await expect(page.getByRole('link', { name: 'RSS', exact: true })).toBeInViewport({ ratio: 1 });
      await expect(archiveToggle(page)).toBeInViewport({ ratio: 1 });
      const compact = width <= 600;
      const fields = [page.getByRole('searchbox', { name: 'Search', exact: true }), page.getByLabel('Snapshot date')];
      for (const field of fields) {
        if (compact) await expect(field).toBeHidden();
        else await expect(field).toBeVisible();
      }
      if (compact) await expect(filterToggle(page)).toBeVisible();
      else await expect(filterToggle(page)).toBeHidden();
    });
  }
});

test('Daily phone filters leave focus in place and restore saved reading on Back', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  const { item, query } = distinctiveSearch();
  const filterSummary = filterToggle(page);
  const archiveSummary = archiveToggle(page);
  const date = page.getByLabel('Snapshot date');
  const go = page.getByRole('button', { name: 'Go', exact: true });
  const search = page.getByRole('searchbox', { name: 'Search', exact: true });
  const topic = page.getByLabel('Topic', { exact: true });
  const type = page.getByLabel('Type', { exact: true });
  const params = new URLSearchParams({ q: query, topic: item.topics[0], type: item.kind });

  await page.goto('/daily/');
  await filterSummary.press('Enter');
  await expect(filterSummary).toBeFocused();
  await search.fill(query);
  await assertSelections(page, [item]);
  await expect(search).toBeFocused();
  await topic.focus();
  await topic.selectOption(item.topics[0]);
  await expect(topic).toBeFocused();
  await type.focus();
  await type.selectOption(item.kind);
  await expect(type).toBeFocused();
  await assertSelections(page, [item]);
  await expect(page).toHaveURL('/daily/?' + params);

  await page.reload();
  await expect(page.locator('.scan-filter-disclosure')).toHaveJSProperty('open', true);
  await expect(search).toHaveValue(query);
  await expect(topic).toHaveValue(item.topics[0]);
  await expect(type).toHaveValue(item.kind);
  await assertSelections(page, [item]);
  expect(await page.evaluate(() => document.activeElement === document.body)).toBe(true);

  await filterSummary.press('Space');
  await expect(search).toBeHidden();
  await expect(filterSummary).toBeFocused();
  await archiveSummary.press('Enter');
  await expect(archiveSummary).toBeFocused();
  await expect(page.getByRole('link', { name: 'RSS', exact: true })).toHaveAttribute('href', '/daily/feed.xml');
  await expect(page.getByRole('link', { name: 'JSON Feed', exact: true })).toHaveAttribute('href', '/daily/feed.json');
  await date.selectOption(previous.date);
  await expect(page).toHaveURL('/daily/?' + params);
  await go.press('Enter');
  await expect(page).toHaveURL(`/daily/${previous.date}/?${params}`);
  await expect(search).toHaveValue(query);
  await expect(search).toBeVisible();
  expect(await page.evaluate(() => document.activeElement === document.body)).toBe(true);

  await page.goBack();
  await expect(page).toHaveURL('/daily/?' + params);
  await expect(go).toBeFocused();
  await expect(date).toHaveValue(latest.date);
  await expect(search).toBeHidden();
  await assertSelections(page, [item]);
  await page.goForward();
  await expect(page).toHaveURL(`/daily/${previous.date}/?${params}`);
  await expect(search).toBeVisible();
});

async function closeFilteredPhonePanel(page) {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const { item, query } = previous.date === '2026-11-17' ? {
    item: previous.items.find(entry => entry.id === 'openai-embedded-assessments'), query: 'openai',
  } : distinctiveSearch(previous);
  const summary = filterToggle(page);
  const search = page.locator('#scan-search');
  await page.goto('/daily/');
  const start = page.url();
  await page.locator('.scan-day-step[rel="prev"]').press('Enter');
  await expect(page).toHaveURL(`/daily/${previous.date}/`);
  await summary.press('Enter');
  await page.keyboard.press('Tab');
  await expect(search).toBeFocused();
  await page.keyboard.type(query);
  await assertSelections(page, [item], previous.items.length);
  await summary.press('Enter');
  await expect(summary).toBeFocused();
  await expect(search).toBeHidden();
  const address = page.url();
  expect(new URL(address).searchParams.get('q')).toBe(query);
  return { item, query, summary, search, start, address };
}

async function clearedCompactFilterHistory(page) {
  const { search, start } = await closeFilteredPhonePanel(page);
  const clear = page.getByRole('button', { name: 'Clear filters', exact: true });
  const address = new URL(`/daily/${previous.date}/`, start).href;
  await page.keyboard.press('Tab');
  await expect(clear).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(address);
  await expect(search).toBeFocused();
  await assertSelections(page, previous.items, previous.items.length);
  const departure = await page.evaluate(() => ({ document: performance.timeOrigin, scrollY }));

  await traversePermalinkHistory(page, 'goBack', start);
  await expect(search).toBeHidden();
  await assertSelections(page, latest.items);
  await traversePermalinkHistory(page, 'goForward', address);
  expect(await page.evaluate(() => typeof globalThis.navigation)).toBe('undefined');
  expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(departure.document);
  await expect(page.getByLabel('Snapshot date')).toHaveValue(previous.date);
  await assertSelections(page, previous.items, previous.items.length);
  await expect(search).toBeFocused();
  await expect(search).toHaveValue('');
  expect(Math.abs((await settledReading(search)).y - departure.scrollY)).toBeLessThanOrEqual(2);
  await page.keyboard.press('Tab');
  await expect(page.getByLabel('Topic', { exact: true })).toBeFocused();

  await traversePermalinkHistory(page, 'goBack', start);
  await page.goto(address);
  await expect(search).toBeHidden();
}

async function compactFilterHistory(page, { recreated = false, revisit = false } = {}) {
  const { item, query, summary, search, start, address } = await closeFilteredPhonePanel(page);
  const headline = page.locator('.scan-item[id=' + JSON.stringify(item.id) + '] h2 a');
  if (revisit) {
    const next = page.locator('.scan-day-step[rel="next"]');
    const nextAddress = new URL(await next.getAttribute('href'), address).href;
    await next.press('Enter');
    await expect(page).toHaveURL(nextAddress);
    await traversePermalinkHistory(page, 'goBack', address);
    await expect(search).toBeHidden();
    await summary.press('Enter');
    await expect(search).toBeVisible();
    await summary.press('Enter');
    await expect(search).toBeHidden();
  }
  const departure = await page.evaluate(() => {
    scrollTo({ top: 80, behavior: 'instant' });
    return { document: performance.timeOrigin, y: scrollY };
  });
  expect(departure.y).toBeGreaterThan(0);

  await traversePermalinkHistory(page, 'goBack', start);
  await assertSelections(page, latest.items, latest.items.length);
  await traversePermalinkHistory(page, 'goForward', address);
  if (recreated) {
    expect(await page.evaluate(() => typeof globalThis.navigation)).toBe('undefined');
    expect(await page.evaluate(() => performance.timeOrigin)).not.toBe(departure.document);
  }
  await assertSelections(page, [item], previous.items.length);
  await expect(search).toHaveValue(query);
  await expect(search).toBeHidden();
  await expect(summary).toBeFocused();
  await expect.poll(async () => Math.abs(await page.evaluate(() => scrollY) - departure.y)).toBeLessThanOrEqual(2);
  await page.keyboard.press('Tab');
  await expect(page.locator('#scan-reset')).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(headline).toBeFocused();

  await traversePermalinkHistory(page, 'goBack', start);
  await page.goto(address);
  await expect(search).toBeVisible();
  await assertSelections(page, [item], previous.items.length);
}

test('Daily phone filter disclosure follows its history entry and a fresh filtered URL opens it', async ({ page }) => {
  await compactFilterHistory(page);
});

test('Daily controls, explanations and disclosed sources fit narrow and wide screens', async ({ page }) => {
  test.setTimeout(60_000);
  for (const width of [320, 390, 600, 601, 701, 768, 1440]) {
    await page.setViewportSize({ width, height: 960 });
    await page.goto('/daily/');
    await openFilters(page);
    if (width <= 600) await archiveToggle(page).press('Enter');
    await expect(page.getByLabel('Snapshot date')).toBeVisible();
    await page.locator('.scan-item summary').first().click();
    await expect(page.locator('.scan-item .scan-explanation:visible')).toHaveCount(latest.items.length);
    const dimensions = await page.evaluate(() => ({ viewport: innerWidth,
      document: document.documentElement.scrollWidth, body: document.body.scrollWidth,
      boxes: [...document.querySelectorAll('.scan-date-form select,.scan-date-form button,.scan-controls input,.scan-controls select,.scan-item h2,.scan-item details[open] .scan-sources')]
        .map(element => { const box = element.getBoundingClientRect(); return { left: box.left, right: box.right }; }) }));
    expect(dimensions.document, String(width)).toBeLessThanOrEqual(width + 1);
    expect(dimensions.body, String(width)).toBeLessThanOrEqual(width + 1);
    for (const box of dimensions.boxes) {
      expect(box.left, String(width)).toBeGreaterThanOrEqual(-1);
      expect(box.right, String(width)).toBeLessThanOrEqual(width + 1);
    }
  }
});

test('Daily latest and bounded archive documents have no serious or critical accessibility violations', async ({ page }, info) => {
  for (const { route, edition } of readingRoutes) {
    await page.goto(route);
    const result = await new AxeBuilder({ page }).analyze();
    await info.attach('daily-axe-' + edition.date + '.json', { body: Buffer.from(JSON.stringify({
      route, fullDocument: true, ruleExclusions: [], nodeCount: await page.locator('*').count(),
      violations: result.violations,
    })), contentType: 'application/json' });
    expect(result.violations.filter(violation => ['serious', 'critical'].includes(violation.impact))).toEqual([]);
  }
});

test.describe('Daily without JavaScript', () => {
  test.use({ javaScriptEnabled: false });
  test('phone WebKit keeps the native story highlight on cold Forward', async ({ page, request, browserName, isMobile }) => {
    test.skip(browserName !== 'webkit' || !isMobile, 'Exercise the iPhone WebKit history return');
    await verifiedResponse(request, '/daily-scan.css', 'daily-scan.css');
    await phoneFragmentHighlight(page, false, browserName);
  });

  test('complete explanations, native sources, archive navigation and JSON remain readable', async ({ page, request }) => {
    await page.setViewportSize({ width: 320, height: 720 });
    for (const { route, edition } of readingRoutes) {
      await page.goto(route + '?q=daily-no-such-selection-987654321&topic=RLHF&type=Dataset');
      await expect(page.locator('.scan-controls')).toBeHidden();
      await expect(filterToggle(page)).toBeHidden();
      await expect(page.getByLabel('Snapshot date')).toBeHidden();
      await assertContent(page, edition);
      await expect(page.locator('#scan-count')).toHaveText(`${edition.items.length} selections`);
      const row = page.locator('.scan-item').last();
      await row.locator('summary').focus();
      await page.keyboard.press('Enter');
      await expect(row.locator('dd').filter({ hasText: edition.items.at(-1).read_scope })).toBeVisible();
      await row.locator('.scan-sources a').first().focus();
      await expect(row.locator('.scan-sources a').first()).toBeFocused();
      const download = page.getByRole('link', { name: 'Download this snapshot · JSON', exact: true });
      const snapshotPath = `daily/${edition.date}/snapshot.json`;
      await expect(download).toHaveAttribute('href', '/' + snapshotPath);
      expect(JSON.parse(await verifiedResponse(request, '/' + snapshotPath, snapshotPath))).toEqual(edition);
    }
    await page.goto('/daily/');
    const navigation = page.getByRole('navigation', { name: 'Snapshots', exact: true });
    await expect(navigation).toBeVisible();
    expect(await navigation.evaluate(node => Boolean(node.compareDocumentPosition(
      document.querySelector('.scan-item')) & Node.DOCUMENT_POSITION_FOLLOWING))).toBe(true);
    await navigation.getByRole('link', { name: /^Previous snapshot · / }).focus();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(url => url.pathname === `/daily/${previous.date}/`);
    await navigation.getByRole('link', { name: /^Next snapshot · / }).focus();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(url => url.pathname === `/daily/${latest.date}/`);
    const archive = navigation.locator(`.scan-archive a[href="/daily/${oldest.date}/"]`);
    await expect(archive).toBeVisible();
    await archive.focus();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(url => url.pathname === `/daily/${oldest.date}/`);
    await assertContent(page, oldest);
    await page.goBack();
    await expect(page).toHaveURL(url => url.pathname === `/daily/${latest.date}/`);
    await expect(archive).toBeVisible();
    const archiveSummary = archiveToggle(page);
    const feeds = navigation.getByRole('navigation', { name: 'Follow Daily scan' });
    const rss = feeds.getByRole('link', { name: 'RSS', exact: true });
    const json = navigation.locator('.scan-archive-disclosure').getByRole('link', { name: 'JSON Feed', exact: true });
    await expect(rss).toHaveAttribute('href', '/daily/feed.xml');
    await expect(json).toHaveAttribute('href', '/daily/feed.json');
    await archiveSummary.focus();
    await page.keyboard.press('Enter');
    await expect(archive).toBeHidden();
    await expect(rss).toBeVisible();
    await expect(json).toBeHidden();
    await page.keyboard.press('Enter');
    await expect(archive).toBeVisible();
    await rss.focus();
    await expect(rss).toBeFocused();
    await json.focus();
    await expect(json).toBeFocused();
    const missing = await request.get('/daily/2026-11-15/', { headers: { 'Cache-Control': 'no-cache' } });
    expect(missing.status()).toBe(404);
  });
});
