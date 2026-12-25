const { expect, test } = require('@playwright/test');

const opener = page => page.locator('.site-header .site-search-open');
const input = page => page.locator('#home-search-input');
const options = page => page.locator('#home-search-results [role=option]');

async function searchFor(page, query) {
  await page.goto('/companies/');
  await opener(page).click();
  await input(page).fill(query);
  await expect(options(page).first()).toBeVisible();
}

for (const path of ['/', '/companies/', '/work/', '/company/mercor/', '/research/papers/', '/consulting/', '/method/']) {
  test(`the search icon on ${path} stays clear of the typed text`, async ({ page }) => {
    await page.goto(path);
    await opener(page).click();
    await input(page).fill('scale');
    for (const width of [375, 1440]) {
      await page.setViewportSize({ width, height: 800 });
      const { text, icon } = await input(page).evaluate(field => {
        const { borderLeftWidth, paddingLeft } = getComputedStyle(field);
        return { text: field.getBoundingClientRect().left + parseFloat(borderLeftWidth) + parseFloat(paddingLeft),
          icon: field.parentElement.querySelector(':scope > .ui-icon').getBoundingClientRect().right };
      });
      expect(text, `${width}px`).toBeGreaterThan(icon);
    }
  });
}

test('a question about pay opens the company or its paid work', async ({ page }) => {
  await searchFor(page, 'Mercor pay');
  await expect(options(page).first()).toHaveAttribute('href', '/company/mercor/');
  await expect(options(page).nth(1)).toHaveAttribute('href', '/work/?q=Mercor');
  await input(page).press('ArrowDown');
  await expect(options(page).first()).toHaveAttribute('aria-selected', 'true');
  await input(page).press('Enter');
  await expect(page).toHaveURL(/\/company\/mercor\/$/);

  await searchFor(page, 'how much does Mercor pay');
  await options(page).filter({ hasText: 'Find paid work matching “Mercor”' }).click();
  await expect(page).toHaveURL(/\/work\/\?q=Mercor$/);
  await expect(page.locator('[data-work-route]:visible').first()).toBeVisible();
});

test('the publisher’s pages open from Search', async ({ page }) => {
  await searchFor(page, 'Musa Ozdem');
  for (const [query, path, type] of [['Musa Ozdem', '/method/', 'This site'], ['contact', '/contact/', 'This site'], ['consulting', '/consulting/', 'Consulting']]) {
    await input(page).fill(query);
    await expect(options(page).first()).toHaveAttribute('href', path);
    await expect(options(page).first()).toHaveAttribute('data-result-type', type);
  }
  await options(page).first().click();
  await expect(page).toHaveURL(/\/consulting\/$/);
});

test('a misspelled or spaced name finds the company on Companies and Paid work', async ({ page }) => {
  const cards = page.locator('.directory-company:visible'), count = page.locator('#company-count');
  await page.goto('/companies/?q=snorkle');
  await expect(cards).toHaveCount(1);
  await expect(cards).toHaveAttribute('data-company', 'snorkel_ai');
  await expect(count).toHaveText('1 company with a similar name');
  await page.locator('#company-query').fill('ScaleAI');
  await expect(cards).toHaveCount(1);
  await expect(cards).toHaveAttribute('data-company', 'scale_ai');
  await expect(count).toHaveText('1 company');
  await page.locator('#company-query').fill('zzqxv');
  await expect(count).toHaveText('0 companies');

  const listings = page.locator('[data-work-route]:visible'), records = page.locator('[data-work-count]');
  for (const [query, id, name] of [['snorkle', 'snorkel_ai', 'Snorkel AI'], ['Mercor pay', 'mercor', 'Mercor']]) {
    await page.goto('/work/?' + new URLSearchParams({ q: query }));
    await expect(records).toHaveText(new RegExp(`^\\d+ records? from ${name}$`));
    const profiles = await listings.locator('.work-heading h3 a').evaluateAll(links => links.map(link => link.getAttribute('href')));
    expect(profiles.length).toBeGreaterThan(0);
    for (const href of profiles) expect(href).toContain(`/company/${id}/`);
    await expect(page.locator('[data-work-filters] input[name=q]')).toHaveValue(query);
    await expect(page.locator('[data-work-explore]')).toHaveAttribute('href', '/explore/#work?' + new URLSearchParams({ q: name }));
  }
  await page.locator('[data-work-filters] input[name=q]').fill('Mercor');
  await expect(records).toHaveText(/^\d+ matching records?$/);
  // "at scale" is in a listing that this filter hides. It does not name Scale AI, which has contract work.
  await page.goto('/work/?q=at+scale');
  await expect(records).toHaveText(/^[1-9]\d* matching records?$/);
  await page.goto('/work/?q=at+scale&type=contract');
  await expect(records).toHaveText('0 matching records');
  await page.goto('/work/?q=Scale+pay&type=contract');
  await expect(records).toHaveText(/^[1-9]\d* records? from Scale AI$/);
});
