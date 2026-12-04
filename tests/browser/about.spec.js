const { test, expect } = require('@playwright/test');

test.use({ javaScriptEnabled: false });

test('About links to all seven institutions and loads their logos without JavaScript', async ({ page }) => {
  const names = [
    'Sabancı Holding', 'Yıldız Holding', 'ENKA İnşaat ve Sanayi',
    'Asset Management One', 'Daiwa Asset Management', 'Amova Asset Management', 'Nissay Asset Management',
  ];

  await page.goto('/method/#about');
  await expect(page.getByRole('heading', { name: 'About', exact: true })).toBeInViewport();
  await page.getByRole('link', { name: 'Browse the directory' }).click();
  await expect(page).toHaveURL(/#investors$/);
  const directory = page.getByRole('region', { name: 'Companies and investors' });
  const cards = directory.getByRole('listitem');
  await expect(cards).toHaveCount(names.length);

  for (const [index, name] of names.entries()) {
    const card = cards.nth(index);
    const link = card.getByRole('link', { name, exact: true });
    await expect(link).toHaveAttribute('href', /^https:\/\//);
    await expect.poll(async () => card.locator('img').evaluate(logo => logo.complete && logo.naturalWidth > 0)).toBe(true);
  }

  await page.setViewportSize({ width: 320, height: 720 });
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBe(320);
  const firstLink = cards.first().getByRole('link', { name: names[0] });
  await firstLink.focus();
  await expect(firstLink).toBeFocused();
  await expect(firstLink).toBeInViewport();

  await page.setViewportSize({ width: 1440, height: 900 });
  const [main, intro] = await Promise.all([
    page.getByRole('main').boundingBox(),
    page.locator('.method-intro').boundingBox(),
  ]);
  expect(intro.width).toBe(main.width);
});
