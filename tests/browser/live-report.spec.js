const { test, expect } = require('@playwright/test');

// DOM snapshots of a complete chapter are large. Keep screenshots, network and code.
test.use({ viewport: { width: 390, height: 844 },
  trace: { mode: 'retain-on-failure', snapshots: false, screenshots: true, sources: true } });

const reportPath = '/research/state-of-ai-data-labs/';

test('the first finding starts on the first phone screen and Back returns to its evidence', async ({ page }) => {
  await page.goto(reportPath);
  const finding = page.locator('.r-finding').first();
  expect((await finding.boundingBox()).y).toBeLessThan(844);
  const judgment = finding.locator('details');
  const evidence = judgment.locator('.r-paragraph-citations a').first();
  await expect(evidence).toBeHidden();
  await judgment.locator('summary').press('Enter');
  const record = new URL(await evidence.getAttribute('href'), page.url()).href;
  await evidence.press('Enter');
  await expect(page).toHaveURL(record);
  await page.goBack();
  await expect(judgment).toHaveAttribute('open', '');
  await expect(evidence).toBeInViewport();
});

test('a numbered citation keeps the full name of its source for screen readers', async ({ page }) => {
  await page.goto(reportPath + 'chapters/governance/');
  const numbered = page.locator('.r-paragraph-citations a[data-cited]').first();
  const source = await numbered.getAttribute('data-cited');
  await expect(numbered).toHaveText(/^\[\d+\]$/);
  await expect(numbered).toHaveAccessibleName(`${await numbered.textContent()} ${source}`);
});

for (const chapter of ['technical-landscape', 'datasets-and-benchmarks', 'methods-and-appendices']) {
  test(`the ${chapter} contents open the entry a reader picks`, async ({ page }) => {
    await page.goto(reportPath + 'chapters/' + chapter + '/');
    await page.getByRole('link', { name: 'Section contents', exact: true }).press('Enter');
    const group = page.getByRole('navigation', { name: 'Sections in this chapter' }).locator('details').last();
    await group.locator('summary').press('Enter');
    const entry = group.getByRole('link').last();
    const name = await entry.textContent();
    await entry.press('Enter');
    const target = page.locator(':target');
    await expect(target).toContainText(name);
    await expect(target).toBeInViewport();
    expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(1);
  });
}

for (const origin of ['contents entry', 'heading link']) {
  test(`Back and Forward keep a reader's place at a ${origin} of the technical chapter`, async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto(reportPath + 'chapters/technical-landscape/');
    let link = page.locator('.r-bulk-target > a').nth(120);
    if (origin === 'contents entry') {
      await page.getByText('Section contents', { exact: true }).last().click();
      const group = page.getByRole('navigation', { name: 'Sections in this chapter' }).locator('details').nth(7);
      await group.locator('summary').click();
      link = group.getByRole('link').first();
    }
    const target = await link.getAttribute('href');
    const heading = page.locator(`[id="${target.slice(1)}"]`);
    // Paragraphs that load above the link move it until they are all there.
    await expect(async () => {
      await link.scrollIntoViewIfNeeded();
      const top = () => link.evaluate(element => element.getBoundingClientRect().top);
      const before = await top();
      await page.waitForTimeout(100);
      expect(await top()).toBe(before);
    }).toPass();
    await link.click();
    await expect(heading).toBeInViewport();
    expect(new URL(page.url()).hash).toBe(target);
    await page.goBack();
    await expect(link).toBeFocused();
    await expect(link).toBeInViewport();
    await page.goForward();
    await expect(heading).toBeFocused();
    await expect(heading).toBeInViewport();
  });
}

test('a jump down the technical chapter moves only headings while deferred paragraphs load', async ({ page, browserName }) => {
  test.skip(browserName !== 'chromium', 'Only Chromium reports layout shifts');
  await page.goto(reportPath + 'chapters/technical-landscape/');
  const moved = await page.evaluate(async () => {
    const shifts = [];
    new PerformanceObserver(list => shifts.push(...list.getEntries())).observe({ type: 'layout-shift' });
    for (let part = 1; part < 12; part++) {
      scrollTo(0, document.documentElement.scrollHeight * part / 12);
      await new Promise(resolve => setTimeout(resolve, 150));
    }
    return shifts.flatMap(shift => shift.sources.map(({ node }) => node && `${node.nodeName} ${node.className}`));
  });
  expect(moved.filter(name => !/^H2 r-bulk-target/.test(name))).toEqual([]);
});

test('WebKit keeps the section boxes of the technical chapter', async ({ page, browserName }) => {
  // Without them, going Back from a passage took WebKit about a second.
  await page.goto(reportPath + 'chapters/technical-landscape/');
  await expect(page.locator('.r-bulk-section').first()).toHaveCSS('display', browserName === 'webkit' ? 'block' : 'contents');
});
