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

test('Back returns to an outside source although the reader scrolls as the page appears', async ({ page, hasTouch }) => {
  const profile = '/company/mercor/';
  await page.addInitScript(path => {
    if (location.pathname !== path) return;
    addEventListener('unload', () => {});
    addEventListener('pageshow', () => {
      if (performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') return;
      // Hold the first frame until the reader has scrolled or touched the page.
      const frame = requestAnimationFrame.bind(window);
      window.requestAnimationFrame = callback => frame(function wait(time) {
        if (window.readerMoved) callback(time); else frame(wait);
      });
      window.pageIsBack = true;
    });
    for (const type of ['wheel', 'touchstart']) {
      addEventListener(type, () => { window.readerMoved = true; }, { passive: true });
    }
  }, profile);

  await page.goto(profile);
  const source = page.locator('details:has(> summary[data-native-sources]) a.ext').nth(1);
  const sources = source.locator('xpath=ancestor::details[1]');
  await sources.locator('summary').first().press('Enter');
  const href = await source.getAttribute('href');
  await page.route(href, route => route.fulfill({ contentType: 'text/html; charset=utf-8', body: '<h1>Source</h1>' }));
  await source.scrollIntoViewIfNeeded();
  await source.press('Enter');
  await expect(page.getByRole('heading', { name: 'Source', exact: true })).toBeVisible();

  await page.goBack({ waitUntil: 'commit' });
  await expect.poll(() => page.evaluate(() => window.pageIsBack)).toBe(true);
  if (hasTouch) await page.touchscreen.tap(3, 400);
  else { await page.mouse.move(200, 400); await page.mouse.wheel(0, 10); }
  await expect(sources).toHaveJSProperty('open', true);
  await expect(source).toBeInViewport();
  // A tap beside the text takes the focus away again.
  if (!hasTouch) await expect(source).toBeFocused();
  // After that the page stays where the reader moves it.
  const [before, moved] = await page.evaluate(() => {
    const start = scrollY;
    scrollBy({ top: -60, behavior: 'instant' });
    return [start, scrollY];
  });
  expect(before - moved).toBeGreaterThan(50);
  await page.waitForTimeout(300);
  expect(Math.abs(await page.evaluate(() => scrollY) - moved)).toBeLessThan(15);
});
