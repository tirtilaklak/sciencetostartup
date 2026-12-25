const { test, expect } = require('@playwright/test');

test('Explore exposes one sitewide footer as the view changes', async ({ page }) => {
  await page.goto('/explore/#work');
  const main = page.getByRole('main');
  const footer = page.getByRole('contentinfo');
  const nav = footer.getByRole('navigation', { name: 'Research and information', exact: true });
  const links = ['About', 'Historical company data', 'Research data', 'Corrections', 'Disclosures', 'LinkedIn (opens in a new tab)', 'RSS'];

  for (const view of ['work', 'compare', 'method', 'work']) {
    await page.evaluate(name => { location.hash = name; }, view);
    await expect(main.locator(`#${view}-view`)).toBeVisible();
    await expect(main).toHaveCount(1);
    await expect(footer).toHaveCount(1);
    await expect(nav.getByRole('link')).toHaveText(links);
  }

  await nav.getByRole('link', { name: 'Research data', exact: true }).press('Tab');
  await expect(nav.getByRole('link', { name: 'Corrections', exact: true })).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(/\/method\/#corrections$/);
  await expect(page.locator('#corrections')).toBeVisible();
});

const footers = [
  ['/', 'Footer'], ['/explore/#work', 'Research and information'],
  ...['/contact/', '/privacy/', '/method/', '/work/', '/daily/', '/research/', '/company/mercor/', '/404.html'].map(path => [path, 'Site map']),
];
for (const [path, name] of footers) {
  test(`the footer on ${path} links LinkedIn and the Daily scan feed on phones`, async ({ page, browserName }) => {
    const tab = browserName === 'webkit' && process.platform === 'darwin' ? 'Alt+Tab' : 'Tab';
    for (const width of [320, 390]) {
      await page.setViewportSize({ width, height: 844 });
      await page.goto(path);
      const nav = page.getByRole('contentinfo').getByRole('navigation', { name, exact: true });
      const linkedin = nav.getByRole('link', { name: path.startsWith('/explore/') ? 'LinkedIn (opens in a new tab)' : 'LinkedIn', exact: true });
      const rss = nav.getByRole('link', { name: 'RSS feed for the Daily scan', exact: true });
      await expect(linkedin).toHaveAttribute('href', 'https://www.linkedin.com/company/sciencetostartup');
      await expect(rss).toHaveAttribute('href', /^(https:\/\/sciencetostartup\.com)?\/daily\/feed\.xml$/);
      await expect(rss).toHaveText('RSS');
      if (path.startsWith('/explore/')) {
        await expect(linkedin).toHaveAttribute('target', '_blank');
        await expect(linkedin).toHaveAttribute('rel', 'noopener noreferrer');
      }
      for (const link of await nav.getByRole('link').all()) {
        const box = await link.boundingBox();
        expect(box.height).toBeGreaterThanOrEqual(44);
        expect(box.x).toBeGreaterThanOrEqual(0);
        expect(box.x + box.width).toBeLessThanOrEqual(width);
      }
      await linkedin.focus();
      await page.keyboard.press(tab);
      await expect(rss).toBeFocused();
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(width);
    }
  });
}
