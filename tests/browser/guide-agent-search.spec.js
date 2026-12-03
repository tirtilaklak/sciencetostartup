const { test, expect } = require('@playwright/test');

async function callSearch(page, query) {
  return page.evaluate(async query => {
    const context = document.modelContext;
    const tool = (await context.getTools()).find(tool => tool.name === 'search_guide');
    const result = await context.executeTool(tool, { query });
    return typeof result === 'string' ? JSON.parse(result) : result;
  }, query);
}

test.use({ launchOptions: { args: ['--enable-blink-features=WebMCP,WebMCPTesting'] } });

test.describe('WebMCP guide search', () => {
  test.skip(({ browserName }) => browserName !== 'chromium', 'Uses Chromium’s native WebMCP implementation.');

  test('searches the public guide without changing the reader’s page', async ({ page }) => {
    const indexRequests = [];
    page.on('request', request => {
      if (new URL(request.url()).pathname.startsWith('/presentation/search.')) indexRequests.push(request.url());
    });
    await page.goto('/');
    const before = page.url();
    const tools = await page.evaluate(async () => (await document.modelContext.getTools())
      .map(tool => ({ name: tool.name, readOnly: tool.annotations?.readOnlyHint })));
    expect(tools).toContainEqual({ name: 'search_guide', readOnly: true });
    await expect(callSearch(page, '  ')).rejects.toThrow();
    await expect(callSearch(page, 'a'.repeat(257))).rejects.toThrow();
    expect(indexRequests).toHaveLength(0);
    const alias = await callSearch(page, 'Outlier');
    expect(alias.results[0]).toMatchObject({
      title: 'Scale AI', type: 'Company', url: new URL('/company/scale_ai/', before).href,
      summary: expect.stringContaining('Outlier')
    });
    const broad = await callSearch(page, 'human feedback');
    expect(broad.total).toBeGreaterThan(7);
    expect(broad.results).toHaveLength(7);
    expect(await callSearch(page, 'zzqxxz-not-a-record')).toEqual({ total: 0, results: [] });
    const paper = await callSearch(page, 'arXiv:2603.04370');
    expect(paper.results[0].url).toBe(new URL('/research/papers/paper.arxiv.2603.04370/', before).href);
    expect(indexRequests).toHaveLength(1);
    await expect(page).toHaveURL(before);
    await expect(page.locator('#home-search')).toBeHidden();
    await page.getByRole('link', { name: 'Search the guide' }).click();
    await page.getByRole('combobox').fill('Outlier');
    await expect(page.getByRole('option').first()).toHaveAttribute('href', new URL(alias.results[0].url).pathname);
    await callSearch(page, 'Nexdata');
    await expect(page.getByRole('combobox')).toHaveValue('Outlier');
    await expect(page.getByRole('option').first()).toHaveAttribute('href', new URL(alias.results[0].url).pathname);
    expect(indexRequests).toHaveLength(1);
  });

  test('retries a failed index fetch on a native research page', async ({ page }) => {
    await page.goto('/research/');
    await page.route('**/presentation/search.*.json', route => route.abort(), { times: 1 });
    await expect(callSearch(page, 'Nexdata')).rejects.toThrow();
    const records = await callSearch(page, 'Nexdata');
    expect(records.results[0].url).toBe(new URL('/company/org.nexdata/', page.url()).href);
    await expect(page.locator('#home-search')).toBeHidden();
  });
});
