const { test, expect } = require('@playwright/test');
const AxeBuilder = require('@axe-core/playwright').default;
const { readFileSync } = require('node:fs');
const feed = require('../../data/observatory/feed.json');
const route = '/observatory/';

test('Observatory fits narrow screens and keeps its reading order', async ({page}, info) => {
  await page.goto(route);
  await expect(page.locator('#obs-total')).toContainText(feed.papers.length + ' works');
  if (info.project.name === 'chromium') {
    for (const width of [1440,900,390,320]) {
      await page.setViewportSize({width, height:width > 768 ? 960 : 844});
      await page.evaluate(() => document.fonts.ready);
      if (process.env.OBS_QA)
        await page.screenshot({path:process.env.OBS_QA + '/observatory-' + width + '.png'});
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
    }
  }
  const results = await new AxeBuilder({page}).include('#observatory')
    .withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
  expect(results.violations.map(v => [v.id,v.nodes.map(n=>n.target)])).toEqual([]);
});

test('Track a citation, inspect a title match, and share a filtered view', async ({page}) => {
  await page.goto(route);
  const q = page.locator('#obs-q');
  const first = page.locator('#obs-list summary').first();
  const paper = feed.papers.find(p => p.cites.length && p.doi);
  await q.fill(paper.doi);
  await expect(page.locator('#obs-total')).toHaveText('1 of ' + feed.papers.length + ' works');
  await first.press('Enter');
  await expect(page.locator('#obs-list details[open] .obs-detail')).toContainText('Cites ');
  await expect(page.locator('#obs-list a', {hasText:'DOI'})).toHaveAttribute('href',paper.doi);
  await page.reload();
  await expect(q).toHaveValue(paper.doi);
  await expect(first).toContainText(paper.title);
  const other = feed.papers.find(p => !p.cites.length);
  await q.fill(other.id);
  await expect(first.locator('.obs-match')).toHaveText(feed.queries.find(q => q.id === other.searches[0]).label);
  await page.locator('#obs-signal').selectOption('citation');
  await expect(page.locator('#obs-save')).toBeDisabled();
  await page.locator('#obs-reset').click();
  await expect(q).toBeFocused();
  await expect(page.locator('#obs-list summary')).toHaveCount(12);
  await page.locator('#obs-more').click();
  await expect(page.locator('#obs-list summary')).toHaveCount(24);
  await expect(page.locator('#obs-list summary').nth(12)).toBeFocused();
  await page.locator('#obs-signal').selectOption('material');
  const filtered = feed.papers.filter(p => p.code || p.data);
  await expect(page.locator('#obs-total')).toHaveText(filtered.length + ' of ' + feed.papers.length + ' works');
  await page.locator('#obs-sort').selectOption('cites');
  const most = filtered.reduce((a,b) => a.citations >= b.citations ? a : b);
  await expect(first).toContainText(most.title);
  await page.locator('#obs-age').selectOption('30');
  const recent = filtered.filter(p => (Date.parse(feed.date)-Date.parse(p.date)) < 30 * 86400000);
  await expect(page.locator('#obs-total')).toHaveText(recent.length + ' of ' + feed.papers.length + ' works');
});

test('Study pages, citation status and query provenance are distinct', async ({page}) => {
  await page.goto(route + '#studies');
  await expect(page.locator('#obs-app')).toBeHidden();
  await expect(page.locator('[data-study]')).toHaveCount(8);
  await expect(page.locator('[data-study] a', {hasText:'OpenAlex'})).toHaveCount(feed.studies.filter(s=>s.openalex).length);
  const jump = page.locator('[data-study] a[href^="?area="]').first();
  const path = await jump.getAttribute('href');
  await jump.click();
  await expect(page.locator('#obs-area')).toHaveValue(new URL(path,'https://sciencetostartup.com').searchParams.get('area'));
  await expect(page.locator('#obs-list summary').first()).toBeVisible();
  await page.locator('.obs-tabs [href="#methods"]').click();
  await page.locator('#obs-sources summary').click();
  await expect(page.locator('#obs-sources a')).toHaveCount(feed.queries.length);
  await page.goBack();
  await expect(page.locator('#obs-app')).toBeVisible();
});

test('Only validated imports change the list and CSV export protects spreadsheet users', async ({page}, info) => {
  await page.goto(route);
  await page.locator('.obs-tabs [href="#methods"]').click();
  await page.locator('#obs-refresh summary').click();
  const upload = data => page.locator('#obs-file').setInputFiles({
    name:'data.json', mimeType:'application/json', buffer:Buffer.from(JSON.stringify(data))
  });
  const paper = {...feed.papers[0],title:'=2+2 <b>data</b>'};
  await upload({...feed,papers:[{...paper,code:'javascript:void(0)'}]});
  await expect(page.locator('#obs-file-status')).toContainText('Choose a valid');
  await upload({...feed,papers:[paper]});
  await expect(page.locator('#obs-file-status')).toContainText('Loaded 1');
  await page.locator('.obs-tabs [href="#papers"]').click();
  await expect(page.locator('.paper-name')).toHaveText(paper.title);
  if (info.project.name === 'chromium') {
    const [file] = await Promise.all([page.waitForEvent('download'),page.locator('#obs-save').click()]);
    const csv = readFileSync(await file.path(),'utf8');
    expect(csv).toContain('"\'=2+2 <b>data</b>"');
    expect(csv.trim().split('\r\n')).toHaveLength(2);
  }
});

test('The static reading list survives a failed request', async ({page}) => {
  await page.route('**/observatory/feed.json', r => r.fulfill({status:503}));
  await page.goto(route);
  await expect(page.locator('#obs-notice')).toContainText('could not load');
  await expect(page.locator('#starter li')).toHaveCount(10);
  await expect(page.locator('[data-study]').first()).toBeVisible();
});
