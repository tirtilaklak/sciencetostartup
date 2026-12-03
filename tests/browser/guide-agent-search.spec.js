const { test, expect } = require('@playwright/test');

async function callTool(page, name, input = {}) {
  return page.evaluate(async ({ name, input }) => {
    const context = document.modelContext;
    const tool = (await context.getTools()).find(tool => tool.name === name);
    const result = await context.executeTool(tool, input);
    return typeof result === 'string' ? JSON.parse(result) : result;
  }, { name, input });
}
const callSearch = (page, query) => callTool(page, 'search_guide', { query });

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

  test('browses nested guide pages and reads the published Markdown', async ({ page }) => {
    await page.goto('/research/');
    const before = page.url();
    const tools = await page.evaluate(async () => (await document.modelContext.getTools()).map(tool => ({
      name: tool.name, readOnly: tool.annotations?.readOnlyHint, fields: Object.values(tool.inputSchema.properties)
        .every(field => field.description?.trim())
    })));
    for (const name of ['search_guide', 'browse_guide', 'read_guide_page']) {
      expect(tools).toContainEqual({ name, readOnly: true, fields: true });
    }
    const root = await callTool(page, 'browse_guide');
    expect(root.parent).toBeNull();
    const directory = root.children.find(child => new URL(child.url).pathname === '/companies/');
    expect(directory).toMatchObject({ title: 'Companies', hasChildren: true });
    const first = await callTool(page, 'browse_guide', { url: directory.url });
    const second = await callTool(page, 'browse_guide', { url: directory.url, offset: first.nextOffset });
    expect(first.children).toHaveLength(12);
    expect(first.total).toBeGreaterThan(12);
    expect(first.parent.url).toBe(root.page.url);
    expect(second.children.map(row => row.url)).not.toContain(first.children[0].url);
    expect(new URL(first.children[0].url).pathname).toMatch(/^\/company\//);
    const research = await callTool(page, 'browse_guide', { url: '/research/' });
    const papers = research.children.find(child => child.title === 'Papers');
    const paper = (await callTool(page, 'browse_guide', { url: papers.url })).children[0];
    const article = await callTool(page, 'read_guide_page', { url: paper.url });
    const response = await page.request.get(article.markdownUrl);
    expect(response.headers()['content-type']).toContain('text/markdown');
    expect(article.markdown).toBe((await response.text()).slice(0, article.markdown.length));
    expect(article.markdown).toContain(new URL(paper.url).pathname);
    expect(article.url).toBe(paper.url);

    const company = (await callSearch(page, 'Outlier')).results[0];
    const reading = await callTool(page, 'read_guide_page', { url: company.url });
    expect(reading.markdown).toContain('Scale AI');
    expect(reading.nextOffset).toBeGreaterThan(0);
    const more = await callTool(page, 'read_guide_page', { url: company.url, offset: reading.nextOffset });
    const source = await (await page.request.get(reading.markdownUrl)).text();
    expect(reading.markdown + more.markdown).toBe(source.slice(0, reading.markdown.length + more.markdown.length));
    const explorer = await callTool(page, 'read_guide_page', { url: '/explore/#compare' });
    expect(new URL(explorer.url).pathname).toBe('/explore/');
    expect(explorer.markdown.trim().length).toBeGreaterThan(100);
    await expect(page).toHaveURL(before);
    await expect(page.locator('#home-search')).toBeHidden();
  });

  test('reads frozen edition pages and rejects unpublished or external URLs', async ({ page }) => {
    await page.goto('/');
    const requests = [];
    page.on('request', request => requests.push(request.url()));
    for (const url of ['https://example.org/', '/manifest.json', '/missing-guide-page/', '/work/?q=test']) {
      await expect(callTool(page, 'read_guide_page', { url })).rejects.toThrow();
    }
    await expect(callTool(page, 'browse_guide', { url: '/', offset: -1 })).rejects.toThrow();
    expect(requests.some(url => new URL(url).hostname === 'example.org' || url.includes('missing-guide-page'))).toBe(false);
    const edition = await callTool(page, 'read_guide_page', { url: '/research/editions/2026-11-12/' });
    expect(new URL(edition.markdownUrl).pathname).toBe('/markdown/research/editions/2026-11-12.md');
    expect(edition.markdown).toContain('/research/editions/2026-11-12/');
    await page.route('**/method.md', route => route.fulfill({ contentType: 'text/html', body: '<title>Unavailable</title>' }), { times: 1 });
    await expect(callTool(page, 'read_guide_page', { url: '/method/' })).rejects.toThrow();
    const method = await callTool(page, 'read_guide_page', { url: '/method/' });
    expect(method.markdown.trim().length).toBeGreaterThan(100);
  });
});
