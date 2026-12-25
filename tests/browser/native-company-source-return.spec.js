const { test, expect } = require('@playwright/test');

test.use({ viewport: { width: 390, height: 844 } });

for (const [company, sourceIndex] of [['org.dataforce', 1], ['org.nexdata', 0]]) {
  test(`Back restores the selected source on the ${company} profile`, async ({ page, request, hasTouch }) => {
    const profile = `/company/${company}/`;
    await page.addInitScript(profilePath => {
      if (location.pathname !== profilePath) return;
      addEventListener('unload', () => {});
      addEventListener('pageshow', event => { window.companySourcePageCached = event.persisted; });
    }, profile);

    await page.goto(profile);
    await expect(page.locator('script[src="/native-details.js"]')).toHaveCount(1);
    const sources = page.locator('#company-sources');
    await sources.getByText('Sources', { exact: true }).press('Enter');
    const links = sources.getByRole('link');
    const source = links.nth(sourceIndex);
    const href = await source.getAttribute('href');
    const destination = new URL(href);
    const sourceTitle = await source.innerText();
    const graph = await (await request.get('/research/exports/research-graph.json')).json();
    const recorded = graph.sources.find(item => item.url === href && item.title === sourceTitle);
    expect(recorded, 'The title and address belong to one recorded source').toBeTruthy();
    const details = (await source.locator('xpath=..').innerText()).replace(sourceTitle, '').trim();
    expect(details.startsWith(recorded.publisher + ' · ')).toBe(true);
    expect(details).toMatch(/ · (?:Published|Checked) \d{1,2} [A-Z][a-z]{2} \d{4}$/);
    // The title opens the publisher's own page. Answer for it here, so the test makes no outside request.
    await page.route(destination.href, route => route.fulfill({ contentType: 'text/html; charset=utf-8', body: `<h1>${sourceTitle}</h1>` }));
    const initialTop = await source.evaluate(link => {
      link.scrollIntoView({ block: 'center', behavior: 'instant' });
      link.focus({ preventScroll: true });
      return link.getBoundingClientRect().top;
    });

    if (hasTouch) await source.tap();
    else await source.press('Enter');
    await expect(page).toHaveURL(destination.href);
    await expect(page.getByRole('heading', { name: sourceTitle, exact: true })).toBeInViewport();

    await page.goBack({ waitUntil: 'commit' });
    await expect(page).toHaveURL(profile);
    await expect.poll(() => page.evaluate(() => window.companySourcePageCached)).toBe(false);
    await expect(sources).toHaveJSProperty('open', true);
    await expect(source).toBeFocused();
    await expect(source).toBeInViewport({ ratio: 1 });
    await expect.poll(() => source.evaluate((link, top) =>
      Math.abs(link.getBoundingClientRect().top - top), initialTop)).toBeLessThan(3);
    await page.keyboard.press('Tab');
    await expect(links.nth(sourceIndex + 1)).toBeFocused();
  });
}

for (const [profile, links] of [
  ['/company/org.dataforce/', '#company-sources a[href^="https://"]'],
  ['/company/mercor/', 'details:has(> summary[data-native-sources]) a.ext'],
]) {
  test(`Back holds an outside source in place on ${profile} when the browser scrolls late`, async ({ page, hasTouch }) => {
    await page.addInitScript(path => {
      if (location.pathname !== path) return;
      addEventListener('unload', () => {});
      // WebKit can move the page to the top just after the link is back in place.
      addEventListener('pageshow', () => {
        if (performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') return;
        requestAnimationFrame(() => setTimeout(() => {
          scrollTo({ top: 0, behavior: 'instant' });
          window.scrolledLate = true;
        }));
      });
    }, profile);

    await page.goto(profile);
    const source = page.locator(links).nth(1);
    const sources = source.locator('xpath=ancestor::details[1]');
    await sources.locator('summary').first().press('Enter');
    const href = await source.getAttribute('href');
    expect(new URL(href).origin).not.toBe(new URL(page.url()).origin);
    await page.route(href, route => route.fulfill({ contentType: 'text/html; charset=utf-8', body: '<h1>Source</h1>' }));
    const top = await source.evaluate(link => {
      link.scrollIntoView({ block: 'center', behavior: 'instant' });
      link.focus({ preventScroll: true });
      return link.getBoundingClientRect().top;
    });

    if (hasTouch) await source.tap();
    else await source.press('Enter');
    await expect(page.getByRole('heading', { name: 'Source', exact: true })).toBeVisible();
    await page.goBack({ waitUntil: 'commit' });
    await expect.poll(() => page.evaluate(() => window.scrolledLate)).toBe(true);
    await expect(sources).toHaveJSProperty('open', true);
    await expect(source).toBeFocused();
    await expect.poll(() => source.evaluate((link, before) =>
      Math.abs(link.getBoundingClientRect().top - before), top)).toBeLessThan(3);
  });
}

// Runs in the page. The reader moves it by 60 pixels in the frame after the link is back, and it has to stay there.
const watchNextMove = `window.watchNextMove = frame => window.nextMove ||= new Promise(resolve => frame(() => {
  const start = scrollY;
  scrollBy({ top: 60, behavior: 'instant' });
  const moved = scrollY;
  setTimeout(() => resolve({ by: moved - start, later: Math.abs(scrollY - moved) }), 300);
}));`;

async function openSecondSource(page) {
  const source = page.locator('details:has(> summary[data-native-sources]) a.ext').nth(1);
  const sources = source.locator('xpath=ancestor::details[1]');
  await sources.locator('summary').first().press('Enter');
  const href = await source.getAttribute('href');
  await page.route(href, route => route.fulfill({ contentType: 'text/html; charset=utf-8', body: '<h1>Source</h1>' }));
  await source.scrollIntoViewIfNeeded();
  await source.press('Enter');
  await expect(page.getByRole('heading', { name: 'Source', exact: true })).toBeVisible();
  return { source, sources };
}

// A browser can drop input until it has drawn the page.
async function repeatUntilPageNotices(page, input) {
  await expect(async () => {
    if (await page.evaluate(() => window.readerMoved)) return;
    await input();
    await expect.poll(() => page.evaluate(() => window.readerMoved), { timeout: 1000 }).toBe(true);
  }).toPass();
}

test('Back returns to an outside source although the reader scrolls as the page appears', async ({ page, hasTouch }) => {
  const profile = '/company/mercor/';
  await page.addInitScript(watchNextMove);
  await page.addInitScript(path => {
    if (location.pathname !== path) return;
    addEventListener('unload', () => {});
    addEventListener('pageshow', () => {
      if (performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') return;
      // Hold the first frame until the reader has scrolled or touched the page.
      const frame = requestAnimationFrame.bind(window);
      window.requestAnimationFrame = callback => frame(function wait(time) {
        if (!window.readerMoved) { frame(wait); return; }
        callback(time);
        window.watchNextMove(frame);
      });
      window.pageIsBack = true;
    });
    for (const type of ['wheel', 'touchstart']) {
      addEventListener(type, () => { window.readerMoved = true; }, { passive: true });
    }
  }, profile);

  await page.goto(profile);
  const { source, sources } = await openSecondSource(page);
  await page.goBack({ waitUntil: 'commit' });
  await expect.poll(() => page.evaluate(() => window.pageIsBack)).toBe(true);
  if (!hasTouch) await page.mouse.move(200, 400);
  await repeatUntilPageNotices(page, () => hasTouch ? page.touchscreen.tap(3, 400) : page.mouse.wheel(0, 10));
  await expect(sources).toHaveJSProperty('open', true);
  await expect(source).toBeInViewport();
  // A tap beside the text takes the focus away again.
  if (!hasTouch) await expect(source).toBeFocused();
  const move = await page.evaluate(() => window.nextMove);
  expect(move.by).toBeGreaterThan(50);
  expect(move.later).toBeLessThan(15);
});

test('Back leaves the page to a finger that came down before it finished loading', async ({ page, hasTouch }) => {
  test.skip(!hasTouch, 'Needs a touchscreen');
  const profile = '/company/mercor/';
  let finishLoading;
  const held = new Promise(resolve => { finishLoading = resolve; });
  await page.route('**/held.png', async route => { await held; await route.fulfill({ status: 404 }); });
  await page.addInitScript(watchNextMove);
  await page.addInitScript(path => {
    if (location.pathname !== path) return;
    addEventListener('unload', () => {});
    addEventListener('DOMContentLoaded', () => {
      if (performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') return;
      document.body.append(Object.assign(new Image(), { src: '/held.png' }));
      addEventListener('pageshow', () => requestAnimationFrame(() => window.watchNextMove(requestAnimationFrame.bind(window))));
      window.pageIsReadable = true;
    });
    addEventListener('touchstart', () => { window.readerMoved = true; }, { passive: true });
  }, profile);

  await page.goto(profile);
  const { source, sources } = await openSecondSource(page);
  await page.goBack({ waitUntil: 'commit' });
  await expect.poll(() => page.evaluate(() => window.pageIsReadable)).toBe(true);
  await repeatUntilPageNotices(page, () => page.touchscreen.tap(3, 400));
  expect(await page.evaluate(() => window.nextMove)).toBeUndefined();
  finishLoading();
  await expect(sources).toHaveJSProperty('open', true);
  await expect(source).toBeInViewport();
  const move = await page.evaluate(() => window.nextMove);
  expect(move.by).toBeGreaterThan(50);
  expect(move.later).toBeLessThan(15);
});
