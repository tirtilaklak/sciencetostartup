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
