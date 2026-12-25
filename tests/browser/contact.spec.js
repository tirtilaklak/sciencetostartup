const { test, expect, firefox } = require('@playwright/test');
const { nativeTabKey } = require('./native-keyboard');

const address = 'musa@sciencetostartup.com';

test('Contact leads with the project address and Consulting', async ({ page, browserName }) => {
  for (const width of [320, 390, 768, 1440]) {
    await page.setViewportSize({ width, height: 720 });
    await page.goto('/contact/');
    const main = page.getByRole('main');
    const project = main.getByRole('link', { name: address, exact: true }).first();
    await expect(project).toBeInViewport({ ratio: 1 });
    await expect(project).toHaveAttribute('href', `mailto:${address}?subject=ScienceToStartup%20project%20inquiry`);
    expect((await project.boundingBox()).height).toBeGreaterThanOrEqual(44);
    await expect(main.getByText('Email Musa Ozdem with questions about a project, or see Consulting for services and fees.', { exact: true })).toBeInViewport({ ratio: 1 });
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(width);

    const order = [
      project,
      main.getByRole('link', { name: 'Consulting', exact: true }),
      main.getByRole('link', { name: 'public issue forms', exact: true }),
      main.getByRole('link', { name: address, exact: true }).nth(1),
      main.getByRole('link', { name: 'research correction log', exact: true }),
      main.getByRole('link', { name: 'review page', exact: true }),
    ];
    await project.focus();
    for (const link of order.slice(1)) {
      await page.keyboard.press(nativeTabKey(browserName));
      await expect(link).toBeFocused();
    }
    await expect(order[3]).toHaveAttribute('href', `mailto:${address}?subject=ScienceToStartup%20correction`);
  }

  await page.getByRole('main').getByRole('link', { name: 'Consulting', exact: true }).click();
  await expect(page).toHaveURL(/\/consulting\/$/);
});

test('the Contact address wraps with enlarged Firefox text', async ({ browserName, baseURL }) => {
  test.skip(browserName !== 'firefox', 'Uses Firefox minimum font sizes');
  const browser = await firefox.launch({ firefoxUserPrefs: {
    'font.minimum-size.x-western': 32,
    'font.minimum-size.x-unicode': 32,
  } });
  try {
    const page = await browser.newPage({ baseURL, viewport: { width: 320, height: 720 } });
    await page.goto('/contact/');
    for (const link of await page.getByRole('main').getByRole('link', { name: address, exact: true }).all()) {
      const box = await link.boundingBox();
      expect(box.x).toBeGreaterThanOrEqual(0);
      expect(box.x + box.width).toBeLessThanOrEqual(320);
    }
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(320);
  } finally {
    await browser.close();
  }
});
