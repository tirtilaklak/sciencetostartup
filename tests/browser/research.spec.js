const { test, expect } = require('@playwright/test');
const { createHash } = require('node:crypto');
const AxeBuilder = require('@axe-core/playwright').default;
const { evidenceURL } = require('./research-ledger');
const { nativeTabKey } = require('./native-keyboard');

// Serializing the complete evidence DOM for each trace step exceeds the test
// timeout independently of page behavior. Retain screenshots, network and code.
test.use({ trace: { mode: 'retain-on-failure', snapshots: false, screenshots: true, sources: true } });

const reportPath = '/research/state-of-ai-data-labs/';
const datedReportPath = '/research/editions/2026-11-12/';
const chapterIds = ['executive-assessment', 'weekly-developments', 'market-structure',
  'technical-landscape', 'provider-dossiers', 'datasets-and-benchmarks',
  'human-expertise-and-operations', 'commercial-evidence', 'governance',
  'buyer-decision-guides', 'research-outlook', 'methods-and-appendices'];
const readingPages = chapterIds.map((id, index) => index ? reportPath + 'chapters/' + id + '/' : reportPath);
const publicPages = ['/', '/daily/', '/daily/2026-11-16/', '/research/', ...readingPages, '/research/data/', '/review/', '/consulting/', '/company/scale_ai/'];

async function openRecordCorrection(page, report) {
  await page.goto(report);
  const evidence = page.locator('.r-paragraph .r-paragraph-citations a').first();
  const path = await evidence.getAttribute('href');
  const fragment = decodeURIComponent(path.split('#')[1]);
  const id = fragment.slice('assertion-'.length);
  await evidence.press('Enter');
  const correction = page.locator('[id=' + JSON.stringify(fragment) + '] .r-record-correction');
  await correction.getByText('Request a correction', { exact: true }).press('Enter');
  const contact = correction.getByRole('link', { name: 'Continue to private email' });
  const contactURL = new URL(await contact.getAttribute('href'), page.url());
  const edition = contactURL.searchParams.get('edition');
  expect(edition).toMatch(/^research-/);
  expect(contactURL.pathname + contactURL.hash).toBe('/method/#corrections');
  expect(contactURL.searchParams.get('record')).toBe(path);
  expect(contactURL.searchParams.get('correction')).toBe(id);
  return { correction, contact, contactURL, edition, id, path };
}

test.beforeEach(async ({ page, request }, info) => {
  const response = await request.get('/manifest.json');
  expect(response.ok()).toBeTruthy();
  const manifest = await response.json();
  await info.attach('artifact-identity.json', {
    body: Buffer.from(JSON.stringify({ buildId: manifest.build_id, editorialReleaseId: manifest.editorial_release_id, datasetVersion: manifest.dataset_version })),
    contentType: 'application/json',
  });
  const runtimeErrors = [];
  page.on('pageerror', error => runtimeErrors.push(error.message));
  info._researchRuntimeErrors = runtimeErrors;
});

test.afterEach(async ({}, info) => {
  expect(info._researchRuntimeErrors || [], 'Unexpected browser runtime errors').toEqual([]);
});

for (const [name, start, disclosureSelector, destination, redirectedDestination = destination] of [
  ['Research chapter list', '/research/', '#chapters', reportPath + 'chapters/methods-and-appendices/'],
  ['Research coverage', '/research/', '#coverage', '/research/data/'],
  ['chapter contents', reportPath + 'chapters/weekly-developments/', '.r-chapter-index', '/research/data/'],
  ['current edition downloads', readingPages[3], '.r-editorial-edition', '/publication/report.html', '/publication/report'],
  ['paper source versions', '/research/papers/', '[data-parent-record="paper.arxiv.2603.04370"] .r-paper-versions',
    '/research/papers/paper.arxiv.2603.04370v1/#approved-findings'],
]) {
  test(`Back returns to the link inside ${name}`, async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 720 });
    await page.goto(start);
    const disclosure = page.locator(disclosureSelector);
    await disclosure.locator('summary').press('Enter');
    const link = disclosure.locator(`a[href=${JSON.stringify(destination)}]`);
    await expect(link).toBeVisible();
    await link.press('Enter');
    await expect(page).toHaveURL(url => [destination, redirectedDestination].includes(url.pathname + url.hash));

    await page.goBack({ waitUntil: 'commit' });
    await expect(page).toHaveURL(url => url.pathname + url.hash === start);
    await expect(disclosure).toHaveAttribute('open', '');
    await expect(link).toBeFocused();
    await expect(link).toBeInViewport();
  });
}

test('the SRE exercise supports a decision and links back to the study', async ({ page }) => {
  const paper = 'https://sciencetostartup.com/research/sre-incident-diagnosis/';
  await page.goto('/research/sre-incident-diagnosis/demo/');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Is it safe to resume?');
  await expect(page.getByRole('link', { name: 'Read the paper' })).toHaveAttribute('href', paper);
  await expect(page.getByRole('link', { name: 'Research library' })).toHaveAttribute('href', 'https://sciencetostartup.com/research/');
  await expect(page.getByText(/same order IDs/)).toBeVisible();
  await expect(page.getByText(/cannot isolate a price effect/)).toBeVisible();
  await expect(page.locator('a[href="https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new"]')).toBeVisible();
  await page.locator('[data-pick="60"]').click();
  await page.getByRole('button', { name: 'Save prediction' }).click();
  await page.locator('[data-move="hold"]').click();
  await page.locator('#next').click();
  await expect(page.locator('[data-case="1"]')).toHaveAttribute('aria-current', 'step');
});

test('recursive self-improvement exercise separates paired losses from full wins', async ({ page }) => {
  await page.goto('/research/recursive-self-improvement/demo/');
  const groups = page.locator('#tasks tr');
  await expect(groups).toHaveCount(4);
  const initial = await groups.allTextContents();
  const outcomes = [];
  for (const row of [3, 4]) {
    await page.locator('[data-row="' + row + '"]').press('Enter');
    for (const col of [0, 1, 2]) {
      await page.locator('[data-col="' + col + '"]').press('Space');
      outcomes.push(Number((await page.locator('#result').innerText()).match(/loses (\d) of/)[1]));
      expect(await groups.allTextContents()).toEqual(initial);
      await expect(page.locator('#tasks .chosen')).toHaveCount(8);
      await expect(page.locator('#tasks .miss')).toHaveCount(row === 3 && col > 0 ? 0 : 1);
    }
  }
  expect(outcomes).toEqual([4, 0, 0, 4, 4, 4]);
  await expect(page.locator('#range')).toContainText('0.257 to 0.898');
  await page.locator('#reset').press('Enter');
  await expect(page.locator('[data-row="3"]')).toHaveAttribute('aria-pressed', 'true');
  expect(await groups.allTextContents()).toEqual(initial);
});

test.describe('research without JavaScript', () => {
  test.use({ javaScriptEnabled: false });

  test('recursive self-improvement scorecard retains the comparisons and follow-up', async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 720 });
    await page.goto('/research/recursive-self-improvement/demo/');
    await expect(page.locator('#tasks tr')).toHaveCount(4);
    await expect(page.locator('#tasks tr').first().locator('td')).toHaveText(['Pass', 'Fail', 'Fail', 'Fail', 'Pass']);
    await expect(page.getByText(/Both stop under the official rule/)).toBeVisible();
    await expect(page.getByText(/finish A\. Its decision changes/)).toBeVisible();
    await expect(page.locator('#range')).toContainText('0.257 to 0.898');
    await expect(page.getByRole('link', { name: 'Working paper 1.1 on Zenodo' })).toHaveAttribute('href', 'https://doi.org/10.5281/zenodo.25708582');
    await expect(page.getByRole('button')).toHaveCount(0);
    await expect(page.locator('#rate')).toBeHidden();
  });

  test('hub chapter contents are near the report actions and have a native bookmark', async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 720 });
    await page.goto('/research/');
    const incident = page.locator('#sre-incident-diagnosis');
    const incidentURL = 'https://sciencetostartup.com/research/sre-incident-diagnosis/';
    await expect(incident.locator('summary')).toHaveText('SRE and Incident Diagnosis');
    await expect(incident.locator('summary')).toBeInViewport();
    await expect(incident).toHaveAttribute('open', '');
    await expect(incident.getByRole('link', { name: 'What a Mitigation Pass Tells Us About Diagnosis' })).toHaveAttribute('href', incidentURL);
    await expect(incident.getByRole('link', { name: 'Interactive exercise' })).toHaveAttribute('href', incidentURL + 'demo/');
    await expect(incident.getByRole('link', { name: 'Research paper (PDF)' })).toHaveAttribute('href', incidentURL + 'paper.pdf');
    await expect(incident.getByRole('link', { name: 'Companion essay' })).toHaveAttribute('href', 'https://musaeminozdem.com/writing/the-next-twenty-customers');
    await expect(incident.getByRole('link', { name: 'Software v0.3.0' })).toHaveAttribute('href', 'https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0');
    await expect(incident.locator('.study-date')).toContainText('Version 1.1');
    await expect(incident.getByRole('link', { name: 'Zenodo record' })).toHaveAttribute('href', 'https://doi.org/10.5281/zenodo.25703136');
    await incident.locator('summary').press('Enter');
    const study = page.locator('#long-horizon-coding');
    const studySummary = study.locator('summary');
    await expect(studySummary).toHaveText('Long Horizon Coding');
    await expect(studySummary).toBeInViewport();
    await studySummary.press('Enter');
    await expect(study).toHaveAttribute('open', '');
    const paper = 'https://sciencetostartup.com/research/when-the-pass-count-holds/';
    const repo = 'https://github.com/tirtilaklak/long-horizon-coding';
    const title = study.getByRole('link', { name: 'When the Pass Count Holds', exact: true });
    await expect(title).toHaveAttribute('href', paper);
    const materials = study.getByRole('group', { name: 'Paper and supporting materials' }).getByRole('link');
    const links = await materials.evaluateAll(links => links.map(link => ({
      label: link.textContent, url: link.href, box: link.getBoundingClientRect().toJSON(),
    })));
    expect(links.map(({ label, url }) => [label, url])).toEqual([
      ['Abstract', paper], ['Research paper (PDF)', paper + 'paper.pdf'],
      ['Companion essay', 'https://musaeminozdem.com/writing/which-test-failed'],
      ['Zenodo record', 'https://doi.org/10.5281/zenodo.25675714'],
      ['Interactive demo', paper + 'demo/'], ['Dataset', paper + 'data/'],
      ['GitHub repository', repo], ['SWE-CI patches', repo + '/tree/main/benchmark/swe-ci'],
    ]);
    for (const { label, box } of links) {
      expect(box.height, label).toBeGreaterThanOrEqual(44);
      expect(box.left, label).toBeGreaterThanOrEqual(0);
      expect(box.right, label).toBeLessThanOrEqual(320);
    }
    await expect(study.getByRole('link', { name: 'Share your command and what you found' }))
      .toHaveAttribute('href', repo + '/issues/new?template=replication.yml');

    await studySummary.press('Enter');
    await expect(title).toBeHidden();
    const chapters = page.locator('.r-editorial-actions + #chapters');
    const summary = chapters.locator('summary');
    await expect(summary).toBeInViewport();
    const summaryBox = await summary.boundingBox();
    const indexBox = await page.getByRole('heading', { name: 'Research index' }).boundingBox();
    expect(summaryBox.y + summaryBox.height).toBeLessThan(indexBox.y);

    await page.goto('about:blank');
    await page.goto('/research/#chapters');
    await expect(summary).toBeInViewport();
    await expect(chapters.getByRole('link').first()).toBeHidden();
    await summary.press('Enter');
    await expect(chapters.getByRole('list').getByRole('link')).toHaveCount(12);
    const methods = chapters.getByRole('link', {
      name: '12. Methods, coverage, bibliography and reproducible appendices', exact: true,
    });
    expect((await methods.boundingBox()).height).toBeGreaterThanOrEqual(44);
    await methods.press('Enter');
    await expect(page).toHaveURL(url => url.pathname === readingPages.at(-1));
  });

  test('correction evidence links have separate tap targets on narrow screens', async ({ page }) => {
    for (const width of [320, 390]) {
      await page.setViewportSize({ width, height: 720 });
      await page.goto('/research/corrections/');
      const evidence = page.locator('.r-correction-evidence').filter({ has: page.locator('li + li') }).first();
      await evidence.scrollIntoViewIfNeeded();
      const boxes = await evidence.getByRole('link').evaluateAll(links =>
        links.map(link => link.getBoundingClientRect().toJSON()));
      expect(boxes.length).toBeGreaterThan(1);
      for (const [index, box] of boxes.entries()) {
        expect(box.height).toBeGreaterThanOrEqual(44);
        expect(box.left).toBeGreaterThanOrEqual(0);
        expect(box.right).toBeLessThanOrEqual(width);
        if (index) expect(box.top - boxes[index - 1].bottom).toBeGreaterThanOrEqual(8);
      }
    }
  });

  test('hub opens all twelve complete native chapters without JavaScript', async ({ page }) => {
    await page.goto('/research/');
    await expect(page.getByRole('heading', { level: 1 })).toHaveText('Research');
    const sections = await page.locator('main [aria-labelledby="browse"], main .r-operating-status')
      .evaluateAll(nodes => nodes.map(node => node.getAttribute('aria-labelledby') || 'edition update'));
    expect(sections[0]).toBe('browse');
    const hubChapters = await page.locator('.r-chapter-list a').evaluateAll(links =>
      links.map(link => ({ href: link.getAttribute('href'), title: link.textContent })));
    await page.getByRole('link', { name: 'Read the report →', exact: true }).click();
    await expect(page).toHaveURL(new RegExp(reportPath + '$'));
    await expect(page.getByRole('heading', { level: 1 })).toHaveText('State of AI Data Labs and Human Feedback');
    await expect(page.locator('.r-report-body > .r-chapter:not(#cite)')).toHaveCount(1);
    const chapters = await page.locator('.r-toc ol a').evaluateAll(links => links.map(link => ({ href: link.getAttribute('href'), title: link.textContent })));
    expect(chapters).toHaveLength(12);
    expect(chapters.map(chapter => chapter.href)).toEqual(readingPages.map((path, index) => index ? path + '#' + chapterIds[index] : path));
    expect(hubChapters).toEqual(chapters.map((chapter, index) => ({ ...chapter, href: readingPages[index] })));
    for (const [index, chapter] of chapters.entries()) {
      await page.goto(chapter.href);
      const path = readingPages[index];
      await expect(page.locator('[id=' + JSON.stringify(chapterIds[index]) + ']')).toBeVisible();
      await expect(page.locator('link[rel="canonical"]')).toHaveAttribute('href', 'https://sciencetostartup.com' + path);
      expect(await page.locator('.r-report-body .r-paragraph p').count(), chapter.title).toBeGreaterThan(0);
      const contents = page.getByRole('navigation', { name: 'Report chapters' });
      if (index) {
        await expect(page.getByRole('navigation', { name: 'Reading shortcuts' })).toBeInViewport();
        const toggle = page.locator('details.r-chapter-index > summary');
        await expect(toggle).toBeVisible();
        await expect(contents).toBeHidden();
        await toggle.press('Enter');
        await expect(contents).toBeVisible();
      }
      await expect(contents.locator('[aria-current="page"]')).toHaveAttribute('href', path);
      if (index) await expect(page.locator('.r-reader-pagination [rel="prev"]')).toHaveAttribute('href', readingPages[index - 1]);
      if (index + 1 < chapters.length) await expect(page.locator('.r-reader-pagination [rel="next"]')).toHaveAttribute('href', readingPages[index + 1]);
    }
    await page.goto(reportPath + '#methods-and-appendices');
    await expect(page.locator('#methods-and-appendices')).toBeInViewport();
    await page.locator('.r-toc ol a').last().click();
    await expect(page).toHaveURL(new URL(readingPages.at(-1) + '#methods-and-appendices', page.url()).href);
    await expect(page.getByRole('heading', { level: 1 })).toContainText('Methods');
  });

  test('dated reading names the current report link and keeps chapter navigation in the edition', async ({ page, browserName }) => {
    test.setTimeout(45_000);
    await page.setViewportSize({ width: 320, height: 844 });
    const chapter = datedReportPath + 'chapters/technical-landscape/';
    for (const entry of [chapter, datedReportPath + 'data/']) {
      await page.goto(entry);
      if (entry === chapter) {
        const contents = page.getByRole('navigation', { name: 'Report chapters' });
        await expect(contents.getByRole('link', { name: '1. Executive assessment', exact: true }))
          .toHaveAttribute('href', datedReportPath);
      }
      const current = page.getByRole('navigation', { name: 'Research', exact: true })
        .getByRole('link', { name: 'Current report', exact: true });
      await expect(current).toHaveText('Current report');
      await expect(current).toHaveAttribute('href', reportPath);
      for (let step = 0; step < 24; step++) {
        await page.keyboard.press(nativeTabKey(browserName));
        if (await current.evaluate(link => link === document.activeElement)) break;
      }
      await expect(current).toBeFocused();
      await expect(current).toBeInViewport();
      await page.keyboard.press('Enter');
      await expect(page).toHaveURL(new URL(reportPath, page.url()).href);
      await page.goBack();
      await expect(page).toHaveURL(new URL(entry, page.url()).href);
    }
  });

  test('reverse keyboard focus reaches the visible final Technical citation from #cite', async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 844 });
    await page.emulateMedia({ reducedMotion: 'reduce' });
    for (const report of [reportPath, datedReportPath]) {
      const entry = report + 'chapters/technical-landscape/#cite';
      await page.goto(entry);
      await expect(page.locator('#cite:target')).toBeInViewport();
      const citation = page.locator('.r-reader-chapter-content .r-paragraph-citations a').last();
      for (let step = 0; step < 7; step++) {
        await page.keyboard.press('Shift+Tab');
        if (await citation.evaluate(link => link === document.activeElement)) break;
      }
      await expect(citation).toBeFocused();
      await expect(citation).toBeInViewport({ ratio: 0.95 });
      const href = await citation.getAttribute('href');
      await page.keyboard.press('Enter');
      await expect(page).toHaveURL(new URL(href, page.url()).href);
      await page.goBack();
      await expect(page).toHaveURL(new URL(entry, page.url()).href);
      await expect(citation).toBeInViewport({ ratio: 0.95 });
    }
  });

  test('report evidence opens the assertion and its source ledger entry', async ({ page }) => {
    await page.goto(reportPath);
    const evidence = page.locator('.r-paragraph .r-paragraph-citations a').first();
    const assertionHref = await evidence.getAttribute('href');
    expect(assertionHref).toMatch(/^\/research\/data\/assertions\/[0-9a-f]\/#assertion-/);
    expect(assertionHref).toBe(evidenceURL('assertion', decodeURIComponent(assertionHref.split('#')[1]).slice('assertion-'.length)));
    await evidence.click();
    const assertion = page.locator('[id=' + JSON.stringify(decodeURIComponent(assertionHref.split('#')[1])) + ']');
    await expect(assertion).toBeVisible();
    const sourceLink = assertion.locator('a[href*="#source-"]').first();
    const sourceHref = await sourceLink.getAttribute('href');
    await sourceLink.click();
    expect(sourceHref).toMatch(/^\/research\/data\/sources\/[0-9a-f]\/#source-/);
    expect(sourceHref).toBe(evidenceURL('source', decodeURIComponent(sourceHref.split('#')[1]).slice('source-'.length)));
    const source = page.locator('[id=' + JSON.stringify(decodeURIComponent(sourceHref.split('#')[1])) + ']');
    await expect(source).toBeVisible();
    await expect(source.locator('h3 a')).toHaveAttribute('href', /^https:\/\//);
    for (const label of ['Publisher', 'Published', 'Captured', 'Version', 'Locator']) {
      await expect(source.locator('dt').filter({ hasText: new RegExp('^' + label + '$') })).toBeVisible();
    }
    await expect(source).toContainText('Assertion-specific review is recorded separately');
  });

  test('current and dated records keep usable private drafts and direct public links without scripts', async ({ page }) => {
    for (const report of [reportPath, datedReportPath]) {
      const { correction, contact, contactURL, edition, id, path } = await openRecordCorrection(page, report);
      const permalink = 'https://sciencetostartup.com' + path;
      const issue = new URL(await correction.getByRole('link', { name: 'Start a public GitHub correction' }).getAttribute('href'));
      expect(issue.hostname).toBe('github.com');
      expect(issue.searchParams.get('template')).toBe('correction.yml');
      expect(issue.searchParams.get('target')).toBe([edition, id, permalink].join(' · '));
      await correction.getByText('Copy the email draft', { exact: true }).press('Enter');
      const subject = correction.getByRole('textbox', { name: 'Subject' });
      const message = correction.getByRole('textbox', { name: 'Message' });
      await expect(subject).toHaveValue('ScienceToStartup correction · ' + id);
      await expect(subject).toHaveAttribute('readonly', '');
      await expect(message).toHaveAttribute('readonly', '');
      expect((await message.inputValue()).split('\n').slice(0, 3)).toEqual([
        'Edition: ' + edition, 'Stable record ID: ' + id, 'Record URL: ' + permalink,
      ]);
      await expect(correction.locator('a[href^="mailto:"]')).toHaveCount(0);
      await contact.press('Enter');
      await expect(page).toHaveURL(contactURL.href);
      const approvedContact = page.locator('#corrections');
      await expect(approvedContact.getByRole('link', { name: 'Email a correction' })).toHaveAttribute('href', /^mailto:/);
      await expect(approvedContact).toContainText('Email address');
    }
  });

  test('data page exposes working graph exports and citation downloads', async ({ page, request }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    for (const [name, fragment] of [['Assertion records', 'assertions'], ['Source records', 'sources']]) {
      await page.goto('/research/data/');
      const jump = page.getByRole('navigation', { name: 'On this page' }).getByRole('link', { name, exact: true });
      await expect(jump).toBeInViewport();
      await jump.press('Enter');
      await expect(page.locator(`#${fragment}:target`)).toBeInViewport();
    }
    await page.goto('/research/data/');
    const firstFiles = await page.locator('[aria-labelledby="downloads"] .r-downloads a')
      .evaluateAll(links => links.slice(0, 3).map(link => link.getAttribute('href')));
    expect(firstFiles).toEqual([
      '/publication/clean-dataset.json',
      '/publication/clean-dataset.csv',
      '/publication/clean-dataset.sqlite',
    ]);
    const exports = [
      '/research/exports/research-graph.json',
      '/research/exports/research-graph.sqlite',
      '/research/exports/research-exports-manifest.json',
    ];
    for (const href of exports) {
      const link = page.locator('a[href=' + JSON.stringify(href) + ']');
      await expect(link).toBeVisible();
      const response = await request.get(await link.getAttribute('href'));
      expect(response.ok(), href).toBeTruthy();
      const body = await response.body();
      expect(body.length, href).toBeGreaterThan(100);
      if (href.endsWith('.sqlite')) expect(body.subarray(0, 16).toString()).toBe('SQLite format 3\u0000');
      else expect(() => JSON.parse(body.toString()), href).not.toThrow();
    }
    const statusResponse = await request.get('/publication/package-status.json');
    expect(statusResponse.ok()).toBeTruthy();
    const status = await statusResponse.json();
    const published = status.archive === 'published';
    const metadataResponse = await request.get('/publication/current-metadata.json');
    expect(metadataResponse.ok()).toBeTruthy();
    const metadata = await metadataResponse.json();
    expect(metadata.version).toBe(status.release_id);
    let doi;
    if (published) {
      const receipt = status.archive_receipt;
      expect(receipt).toMatchObject({ status: 'published', verified: true, anonymous_verified: true,
        api_origin: 'https://zenodo.org', environment: 'production', release_id: status.release_id,
        artifact_sha256: status.archive_sha256 });
      expect(Number.isSafeInteger(receipt.record_id) && receipt.record_id > 0).toBe(true);
      doi = '10.5281/zenodo.' + receipt.record_id;
      expect(receipt.doi).toBe(doi);
      expect(receipt.reserved_doi).toBe(doi);
      expect(receipt.deposition_id).toBe(receipt.record_id);
      expect(receipt.concept_doi).toMatch(/^10\.5281\/zenodo\.[1-9][0-9]*$/);
      expect(receipt.concept_doi).not.toBe(doi);
      expect(receipt.record_url).toBe('https://zenodo.org/records/' + receipt.record_id);
      expect(metadata).toMatchObject({ status: 'published', doi, url: receipt.record_url });
      if (status.release_id === 'research-2026-11-12.1') {
        expect(doi).toBe('10.5281/zenodo.24249277');
        const download = page.locator('.r-downloads li').filter({
          has: page.getByRole('link', { name: 'Read the archived executive brief' }),
        });
        await expect(download.getByRole('link', { name: 'Read the archived executive brief' }))
          .toHaveAttribute('href', '/publication/executive-brief.html');
        await expect(download).toContainText('Prepared before DOI registration.');
        await download.getByRole('link', { name: 'Cite the registered edition' }).click();
        await expect(page.locator('#citation:target').getByRole('link', { name: 'Registered version DOI ' + doi }))
          .toHaveAttribute('href', 'https://doi.org/' + doi);
      }
    } else {
      expect(metadata.doi).toBeUndefined();
    }
    const manifestResponse = await request.get('/publication/MANIFEST.json');
    expect(manifestResponse.ok()).toBeTruthy();
    const manifestBody = await manifestResponse.body();
    expect(createHash('sha256').update(manifestBody).digest('hex')).toBe(status.manifest_sha256);
    const frozenManifest = JSON.parse(manifestBody.toString());
    const formats = [
      ['BibTeX', 'citation.bib', /@\w+\s*\{/, text => text.match(/^\s*doi\s*=\s*[{\"]([^}\"]+)[}\"]/mi)?.[1]],
      ['RIS', 'citation.ris', /^TY\s+-/m, text => text.match(/^DO\s+-\s*(\S+)/m)?.[1]],
      ['CSL JSON', 'citation.csl.json', /"title"\s*:/, text => JSON.parse(text).DOI],
      ['CITATION.cff', 'CITATION.cff', /["']?cff-version["']?\s*:/, text => JSON.parse(text).doi],
    ];
    for (const [name, filename, format, registeredDOI] of formats) {
      const href = '/publication/' + (published ? 'current-' : '') + filename;
      await expect(page.locator('#citation').getByRole('link', { name, exact: true })).toHaveAttribute('href', href);
      const response = await request.get(href);
      expect(response.ok(), name).toBeTruthy();
      const content = await response.text();
      expect(content, name).toMatch(format);
      expect(content, name).toContain('State of AI Data Labs and Human Feedback');
      expect(registeredDOI(content), name + ' registered DOI').toBe(doi);
      // Frozen preparation citations retain their original bytes and reserved
      // DOI note; they never acquire a registered DOI field after publication.
      const frozenResponse = await request.get('/publication/' + filename);
      expect(frozenResponse.ok(), name + ' frozen file').toBeTruthy();
      const frozen = await frozenResponse.body();
      expect(frozen.length).toBe(frozenManifest.files[filename].bytes);
      expect(createHash('sha256').update(frozen).digest('hex')).toBe(frozenManifest.files[filename].sha256);
      expect(registeredDOI(frozen.toString()), name + ' frozen registered DOI').toBeUndefined();
    }
    await expect(page.locator('#sources')).toBeVisible();
    const sourceParts = page.locator('section[aria-labelledby="sources"] .r-ledger-parts a');
    await expect(sourceParts).toHaveCount(16);
    await sourceParts.first().click();
    expect(await page.locator('.r-source').count()).toBeGreaterThan(0);
  });
});

test('a fresh Method tab prepares the original edition and record in private email', async ({ page }) => {
  const fresh = await page.context().newPage();
  for (const report of [reportPath, datedReportPath]) {
    const { contactURL, edition, id, path } = await openRecordCorrection(page, report);
    await fresh.goto(contactURL.href);
    const record = fresh.locator('#correction-record a');
    await expect(record).toBeVisible();
    await expect(record).toHaveText(id);
    await expect(record).toHaveAttribute('href', path);
    const email = fresh.locator('#correction-email');
    const draft = new URL(await email.getAttribute('href'));
    expect(draft.protocol).toBe('mailto:');
    expect(draft.searchParams.get('subject')).toBe('ScienceToStartup correction · ' + id);
    expect(draft.searchParams.get('body').split('\r\n').slice(0, 3)).toEqual([
      'Edition: ' + edition, 'Stable record ID: ' + id, 'Record URL: https://sciencetostartup.com' + path,
    ]);
    await fresh.reload();
    await expect(email).toHaveAttribute('href', draft.href);

    contactURL.searchParams.set('record', 'https://example.invalid/research/');
    await fresh.goto(contactURL.href);
    await expect(record).toBeHidden();
    const generic = new URL(await email.getAttribute('href'));
    expect(generic.pathname).toBe(draft.pathname);
    expect(generic.searchParams.get('subject')).toBe('ScienceToStartup correction');
  }
});

test('Back restores private correction links on current assertion and source records', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.goto(reportPath);
  let evidence = page.locator('.r-paragraph .r-paragraph-citations a').first();
  for (const kind of ['assertion', 'source']) {
    const recordURL = new URL(await evidence.getAttribute('href'), page.url());
    const fragment = decodeURIComponent(recordURL.hash.slice(1));
    expect(fragment).toMatch(new RegExp('^' + kind + '-'));
    await evidence.press('Enter');
    await expect(page).toHaveURL(recordURL.href);

    const record = page.locator('[id=' + JSON.stringify(fragment) + ']');
    const correction = record.locator('.r-record-correction');
    await correction.locator('summary').first().press('Enter');
    const contact = correction.getByRole('link', { name: 'Continue to private email' });
    const contactURL = new URL(await contact.getAttribute('href'), page.url());
    await contact.press('Enter');
    await expect(page).toHaveURL(contactURL.href);
    const methodRecord = page.locator('#correction-record a');
    await expect(methodRecord).toHaveText(fragment.slice(kind.length + 1));
    await expect(methodRecord).toHaveAttribute('href', recordURL.pathname + recordURL.hash);

    await page.goBack({ waitUntil: 'commit' });
    await expect(page).toHaveURL(recordURL.href);
    await expect(correction).toHaveAttribute('open', '');
    await expect(contact).toBeFocused();
    await expect(contact).toBeInViewport();
    evidence = record.locator('.r-evidence-links a[href*="#source-"]').first();
  }
});

for (const [type, id] of [['papers', 'paper.arxiv.2603.04370v1'], ['datasets', 'dataset.hh_rlhf']]) {
  test(`Back restores the private correction link for ${id}`, async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 720 });
    const record = `/research/${type}/${id}/`;
    await page.goto(record);
    const correction = page.locator('.r-record-correction');
    await correction.getByText('Request a correction', { exact: true }).press('Enter');
    const contact = correction.getByRole('link', { name: 'Continue to private email' });
    await contact.press('Enter');
    await expect(page.locator('#correction-record a')).toHaveText(id);
    await expect(page.locator('#correction-record a')).toHaveAttribute('href', record);

    await page.goBack({ waitUntil: 'commit' });
    await expect(page).toHaveURL(url => url.pathname === record);
    await expect(correction).toHaveAttribute('open', '');
    await expect(contact).toBeFocused();
    await expect(contact).toBeInViewport({ ratio: 1 });
  });
}

test('home search finds human feedback research and opens its native report', async ({ page }) => {
  await page.goto('/');
  await page.locator('#home-search-open').click();
  await expect(page.locator('#home-search-results')).toBeVisible();
  await page.locator('#home-search-input').fill('human feedback');
  const result = page.locator('#home-search-results a[href=' + JSON.stringify(reportPath) + ']');
  await expect(result).toContainText('State of AI Data Labs and Human Feedback');
  await result.click();
  await expect(page).toHaveURL(new RegExp(reportPath + '$'));
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('State of AI Data Labs and Human Feedback');
});

test('home search preserves the native static company destination', async ({ page }) => {
  await page.goto('/');
  await page.locator('#home-search-open').click();
  await expect(page.locator('#home-search-results')).toBeVisible();
  await page.locator('#home-search-input').fill('Scale AI');
  const company = page.locator('#home-search-results a[href="/company/scale_ai/"]');
  await expect(company).toContainText('Scale AI');
  await company.click();
  await expect(page).toHaveURL(/\/company\/scale_ai\/$/);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Scale AI');
});

test('global search offers a native research link and respects opening it in a new tab', async ({ page, context }) => {
  await page.goto('/explore/#companies');
  await expect(page.locator('html')).toHaveAttribute('data-view-state', 'ready');
  await page.locator('#site-search-open').click();
  await page.locator('#site-search-input').fill('human feedback');
  const result = page.locator('#site-search-results a[href=' + JSON.stringify(reportPath) + ']');
  await expect(result).toHaveAttribute('role', 'option');
  await expect(result).toContainText('State of AI Data Labs and Human Feedback');
  const opened = context.waitForEvent('page');
  await result.click({ modifiers: ['ControlOrMeta'] });
  const tab = await opened;
  await tab.waitForLoadState();
  await expect(tab).toHaveURL(new RegExp(reportPath + '$'));
  await expect(tab.getByRole('heading', { level: 1 })).toHaveText('State of AI Data Labs and Human Feedback');
  await expect(page).toHaveURL(/\/explore\/#companies$/);
  await expect(page.locator('#site-search')).toBeVisible();
  await tab.close();
  await result.click();
  await expect(page).toHaveURL(new RegExp(reportPath + '$'));
});

for (const surface of ['home', 'site']) {
  test(surface + ' search opens a complete chapter with native new-tab, Enter and history behavior', async ({ page, context }) => {
    const start = surface === 'home' ? '/' : '/explore/#companies';
    const chapter = readingPages[3];
    await page.goto(start);
    if (surface === 'site') await expect(page.locator('html')).toHaveAttribute('data-view-state', 'ready');
    await page.locator('#' + surface + '-search-open').click();
    await page.locator('#' + surface + '-search-input').fill('technical landscape');
    const result = page.locator('#' + surface + '-search-results a[href=' + JSON.stringify(chapter) + ']');
    await expect(result).toContainText('Technical landscape');
    const opened = context.waitForEvent('page');
    await result.click({ modifiers: ['ControlOrMeta'] });
    const tab = await opened;
    await tab.waitForLoadState();
    expect(new URL(tab.url()).pathname).toBe(chapter);
    await expect(tab.getByRole('heading', { level: 1 })).toContainText('Technical landscape');
    await tab.close();
    expect(new URL(page.url()).pathname + new URL(page.url()).hash).toBe(start);
    await result.focus();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(new RegExp(chapter + '$'));
    await expect(page.getByRole('heading', { level: 1 })).toContainText('Technical landscape');
    expect(await page.locator('.r-report-body .r-paragraph').count()).toBeGreaterThan(0);
    await page.goBack();
    expect(new URL(page.url()).pathname + new URL(page.url()).hash).toBe(start);
  });
}

test('public pages retain keyboard skip navigation into the main content', async ({ page, browserName }) => {
  const nextLink = nativeTabKey(browserName);
  for (const path of publicPages) {
    await page.goto(path);
    await page.keyboard.press(nextLink);
    // Inspect the focused native skip link itself; a page-wide role query walks
    // the complete evidence ledger before it can assert this one header link.
    const skip = page.locator('body > a.skip[href="#main"]');
    await expect(skip, path).toHaveRole('link');
    await expect(skip, path).toHaveAccessibleName('Skip to content');
    await expect(skip, path).toBeFocused();
    await expect(skip, path).toBeInViewport();
    await page.keyboard.press('Enter');
    await expect(page, path).toHaveURL(/#main$/);
    await page.keyboard.press(nextLink);
    expect(await page.evaluate(() => Boolean(document.activeElement.closest('main'))), path + ' skip must move subsequent keyboard focus into main').toBe(true);
  }
});

test('home search supports arrow selection and restores keyboard focus when closed', async ({ page }) => {
  await page.goto('/');
  const opener = page.locator('#home-search-open');
  await opener.focus();
  await page.keyboard.press('Enter');
  const input = page.locator('#home-search-input');
  await expect(input).toBeFocused();
  await expect(page.locator('#home-search-results')).toBeVisible();
  await input.fill('human feedback');
  await input.press('ArrowDown');
  const selected = page.locator('#home-search-results [aria-selected="true"]');
  await expect(selected).toHaveCount(1);
  await expect(input).toHaveAttribute('aria-activedescendant', await selected.getAttribute('id'));
  await page.keyboard.press('Escape');
  await expect(page.locator('#home-search')).not.toBeVisible();
  await expect(opener).toBeFocused();
});

test('at 320 pixels the public header, navigation and page fit without horizontal overflow', async ({ page }) => {
  test.setTimeout(60_000);
  await page.setViewportSize({ width: 320, height: 720 });
  for (const path of publicPages) {
    await page.goto(path);
    const header = page.locator('body > header.site-header');
    await expect(header).toBeVisible();
    const menu = header.locator('details > summary');
    await expect(menu).toBeVisible();
    await menu.press('Enter');
    const nav = header.getByRole('navigation', { name: 'Main', exact: true });
    for (const name of ['Daily scan', 'Research', 'Consulting', 'Companies', 'Paid work', 'About']) {
      const link = nav.getByRole('link', { name, exact: true });
      await expect(link, path).toBeVisible();
      const box = await link.boundingBox();
      expect(box.x, path + ' ' + name).toBeGreaterThanOrEqual(0);
      expect(box.x + box.width, path + ' ' + name).toBeLessThanOrEqual(320.5);
      expect(box.height, path + ' ' + name).toBeGreaterThanOrEqual(43.5);
    }
    const dimensions = await page.evaluate(() => ({ viewport: innerWidth, document: document.documentElement.scrollWidth, body: document.body.scrollWidth }));
    expect(dimensions.document, path).toBeLessThanOrEqual(dimensions.viewport + 1);
    expect(dimensions.body, path).toBeLessThanOrEqual(dimensions.viewport + 1);
  }
  // Advanced app flows stay available by hash; the primary site nav opens the native pages.
  for (const [name, target, heading] of [
    ['Daily scan', '/daily/', 'Daily scan'],
    ['Consulting', '/consulting/', /AI\s+implementation\s+and\s+workflow\s+automation/i],
    ['Companies', '/companies/', 'AI data companies'],
    ['Paid work', '/work/', 'Paid work in AI training'],
    ['About', '/method/#about', 'About'],
  ]) {
    await page.goto('/explore/#companies');
    await expect(page.locator('html')).toHaveAttribute('data-view-state', 'ready');
    const menu = page.locator('.topbar .site-menu');
    await menu.locator('summary').press('Enter');
    const link = menu.getByRole('navigation', { name: 'Main', exact: true }).getByRole('link', { name, exact: true });
    await expect(link).toHaveAttribute('href', target);
    await link.click();
    await expect(page).toHaveURL(new URL(target, page.url()).href);
    await expect(page.getByRole('heading', { level: 1 })).toHaveText(heading);
  }
});

for (const path of publicPages) {
  test('no serious or critical accessibility violations on ' + path, async ({ page }, info) => {
    const started = Date.now();
    await page.goto(path);
    const nodes = await page.locator('*').count();
    const analyzing = Date.now();
    const result = await new AxeBuilder({ page }).analyze();
    await info.attach('axe-scan-metrics.json', { body: Buffer.from(JSON.stringify({ path, nodes,
      navigationMs: analyzing - started, analysisMs: Date.now() - analyzing,
      testBudgetMs: 30_000,
      fullPage: true, ruleExclusions: [] })), contentType: 'application/json' });
    expect(result.violations.filter(violation => ['serious', 'critical'].includes(violation.impact))).toEqual([]);
  });
}

// The complete ledger spans these bounded static documents. Audit every node
// and default Axe rule on every part, retaining the original severity gate.
for (const kind of ['assertions', 'sources']) {
  for (const bucket of '0123456789abcdef') {
    const path = '/research/data/' + kind + '/' + bucket + '/';
    test('ledger part ' + path + ' has no serious or critical accessibility violations', async ({ page }, info) => {
      await page.goto(path);
      const nodes = await page.locator('*').count();
      const started = Date.now();
      const result = await new AxeBuilder({ page }).analyze();
      await info.attach('axe-scan-metrics.json', { body: Buffer.from(JSON.stringify({ path, nodes,
        analysisMs: Date.now() - started, testBudgetMs: 30_000, fullPage: true, ruleExclusions: [],
        resultRules: Object.fromEntries(['violations', 'incomplete', 'passes', 'inapplicable'].map(kind =>
          [kind, result[kind].map(rule => rule.id)])) })), contentType: 'application/json' });
      expect(result.violations.filter(violation => ['serious', 'critical'].includes(violation.impact))).toEqual([]);
    });
  }
}
