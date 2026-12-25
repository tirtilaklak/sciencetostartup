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

test('About introduces Musa Ozdem and links to Consulting and Contact', async ({ page }) => {
  await page.goto('/method/#about');
  const profile = page.getByRole('region', { name: 'Musa Ozdem', exact: true });
  const consulting = profile.getByRole('link', { name: 'Consulting services and fees', exact: true });
  const contact = profile.getByRole('link', { name: 'Contact', exact: true });
  await expect(profile.getByRole('heading', { level: 2, name: 'Musa Ozdem', exact: true })).toBeVisible();
  await expect(profile.getByText('I build and evaluate AI systems. My current focus is agent reliability.')).toBeVisible();
  await expect(profile.getByText('My favorite frameworks to approach novel situations:', { exact: true })).toBeVisible();
  await expect(profile.getByRole('listitem')).toHaveText([
    'Game theory', 'Bayesian reasoning', 'Capability approach', 'Exploration and exploitation',
    'Counterfactual analysis', 'Cause prioritization', 'Expected value',
  ]);
  await expect(consulting).toHaveAttribute('href', '/consulting/');
  await expect(contact).toHaveAttribute('href', '/contact/');

  for (const width of [320, 390, 768, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    const intro = await page.locator('.method-intro').boundingBox();
    const about = await profile.boundingBox();
    const directory = await page.getByRole('region', { name: 'Companies and investors' }).boundingBox();
    expect(about.y).toBeGreaterThanOrEqual(intro.y + intro.height);
    expect(about.y + about.height).toBeLessThanOrEqual(directory.y);
    for (const link of [consulting, contact]) {
      const box = await link.boundingBox();
      expect(box.height).toBeGreaterThanOrEqual(44);
      expect(box.x + box.width).toBeLessThanOrEqual(width);
    }
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(width);
  }

  await contact.click();
  await expect(page).toHaveURL(/\/contact\/$/);
});
