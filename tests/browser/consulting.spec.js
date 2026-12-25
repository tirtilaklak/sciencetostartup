const { test, expect } = require('@playwright/test');
const { nativeTabKey } = require('./native-keyboard');

const hub = '/consulting/';
const rlhf = '/consulting/rlhf/';
const services = [
  ['/consulting/ai-development/', 'AI development'],
  ['/consulting/product-engineering/', 'Custom software and product engineering'],
  ['/consulting/systems-integration/', 'Enterprise systems integration'],
  ['/consulting/cloud-modernization/', 'Application modernization and cloud engineering'],
  ['/consulting/managed-services/', 'Managed services and continuous improvement'],
  ['/consulting/delivery-leadership/', 'Technology consulting and delivery leadership'],
  ['/consulting/ai-readiness/', 'AI strategy and readiness'],
];
const consultingEmail = /^mailto:musa@sciencetostartup\.com(?:\?|$)/;

function headingText(text) {
  return new RegExp(`^\\s*${text.split(' ').join('\\s+')}\\s*$`, 'i');
}

async function expectProjectContact(page) {
  const contact = page.locator('#project-inquiries');
  const email = contact.locator('a[href^="mailto:"]');
  await expect(email).toBeVisible();
  await expect(email).toHaveAttribute('href', consultingEmail);
  await expect(contact.getByText('You’ll get a reply within two business days.')).toBeVisible();
}

test('the RLHF inquiry prepares an email on the page', async ({ page }) => {
  await page.goto(rlhf);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('AI Evaluation & Technical Consulting');
  const form = page.getByRole('form', { name: 'Project inquiry draft' });
  const submit = form.getByRole('button', { name: 'Prepare email' });
  const email = form.getByLabel('Your email');
  const project = form.getByLabel('What are you evaluating?');
  const openDraft = page.getByRole('link', { name: 'Open email draft' });

  await submit.click();
  await expect(email).toBeFocused();
  await expect(openDraft).toBeHidden();

  await email.fill('first+quality@example.test');
  await project.fill('   ');
  await submit.click();
  await expect(project).toBeFocused();
  await expect(openDraft).toBeHidden();

  await form.getByLabel('Organization (optional)').fill('A & B');
  await project.fill('Can you compare two models?\nWe need error rates.');
  const submissions = [];
  page.on('request', request => {
    const address = new URL(request.url());
    if (request.isNavigationRequest() || request.method() === 'POST' || address.searchParams.has('email')) {
      submissions.push(request.url());
    }
  });
  await submit.click();

  await expect(openDraft).toBeFocused();
  const message = new URL(await openDraft.getAttribute('href'));
  expect(message.protocol).toBe('mailto:');
  expect(message.pathname).toBe('musa@sciencetostartup.com');
  expect(message.searchParams.get('subject')).toBe('ScienceToStartup project inquiry');
  expect(message.searchParams.get('body')).toBe(
    'Can you compare two models?\r\nWe need error rates.\r\n\r\nReply to first+quality@example.test\r\nOrganization A & B',
  );
  await expect(page.getByLabel('Your draft message')).toHaveValue(
    'Can you compare two models?\nWe need error rates.\n\nReply to first+quality@example.test\nOrganization A & B',
  );
  await expect(page).toHaveURL(new URL(rlhf, page.url()).href);
  expect(submissions).toEqual([]);
  await project.fill('Updated evaluation context.');
  await expect(openDraft).toBeHidden();
});

function inquiry(length) {
  const sentence = 'We match each invoice line to the receiving log and need the error rate for both models. ';
  return sentence.repeat(Math.ceil(length / sentence.length)).slice(0, length - 1) + '.';
}

// insertText edits the field as a person's paste does, so a length limit on the field would cut it.
async function paste(page, field, text) {
  await field.fill('');
  await field.focus();
  await page.keyboard.insertText(text);
}

async function openInquiry(page) {
  await page.goto(rlhf);
  const form = page.getByRole('form', { name: 'Project inquiry draft' });
  await form.getByLabel('Your email').fill('buyer@example.test');
  return {
    form,
    project: form.getByLabel('What are you evaluating?'),
    count: page.locator('#consulting-count'),
    prepare: form.getByRole('button', { name: 'Prepare email' }),
    draft: page.getByLabel('Your draft message'),
    openDraft: page.getByRole('link', { name: 'Open email draft' }),
    copyMessage: page.getByRole('button', { name: 'Copy message' }),
    copyAddress: page.getByRole('button', { name: 'Copy email address' }),
    status: page.locator('#consulting-draft').getByRole('status'),
  };
}

test('the RLHF inquiry keeps a 1,640-character message whole and sends nothing', async ({ page }) => {
  const { form, project, count, prepare, draft, openDraft } = await openInquiry(page);
  await expect(count).toHaveText('0 of 5,000 characters');
  await page.waitForLoadState('networkidle');
  const requests = [];
  page.on('request', request => requests.push(request.url()));

  const text = inquiry(1640);
  await paste(page, project, text);
  await expect(project).toHaveValue(text);
  await expect(count).toHaveText('1,640 of 5,000 characters');
  await expect(form.getByRole('status')).toHaveText('1,640 of 5,000 characters');
  await prepare.click();
  await expect(openDraft).toBeFocused();
  await expect(draft).toHaveValue(`${text}\n\nReply to buyer@example.test`);
  const href = await openDraft.getAttribute('href');
  expect(new URL(href).searchParams.get('body')).toBe(`${text}\r\n\r\nReply to buyer@example.test`);

  expect(requests).toEqual([]);
  expect(await page.evaluate(() => [localStorage.length, sessionStorage.length, document.cookie])).toEqual([0, 0, '']);
});

test('the RLHF inquiry takes 5,000 characters and asks for longer text to be shortened', async ({ page }) => {
  const { project, count, prepare, draft, openDraft } = await openInquiry(page);
  await paste(page, project, inquiry(5000));
  await expect(count).toHaveText('5,000 of 5,000 characters');
  await prepare.click();
  await expect(openDraft).toBeFocused();
  await expect(draft).toHaveValue(`${inquiry(5000)}\n\nReply to buyer@example.test`);

  for (const [length, message] of [
    [5001, '5,001 of 5,000 characters. Remove 1 character.'],
    [6250, '6,250 of 5,000 characters. Remove 1,250 characters.'],
  ]) {
    await paste(page, project, inquiry(length));
    await expect(count).toHaveText(message);
    await prepare.click();
    await expect(project).toBeFocused();
    await expect(project).toHaveAttribute('aria-invalid', 'true');
    expect(await project.evaluate(field => field.validationMessage)).toBe(message.split('. ')[1]);
    await expect(openDraft).toBeHidden();
    await expect(project).toHaveValue(inquiry(length));
  }

  await paste(page, project, inquiry(4999));
  await expect(count).toHaveText('4,999 of 5,000 characters');
  await prepare.click();
  await expect(openDraft).toBeFocused();
});

test('the RLHF character count matches the message after a return to the page', async ({ page }) => {
  const { project, count, prepare, openDraft } = await openInquiry(page);
  await project.fill(inquiry(5120));
  await page.goto(hub);
  await page.goBack();
  await expect(project).toHaveValue(inquiry(5120));
  await expect(count).toHaveText('5,120 of 5,000 characters. Remove 120 characters.');
  await prepare.click();
  await expect(project).toBeFocused();
  await expect(openDraft).toBeHidden();
});

test('screen readers hear the RLHF character count after a pause in typing', async ({ page }) => {
  await page.clock.install({ time: 0 });
  const { form, project, count } = await openInquiry(page);
  await page.clock.pauseAt(60_000);
  const spoken = form.getByRole('status');
  await expect(project).toHaveAccessibleDescription('Up to 5,000 characters.');
  await project.pressSequentially('Two');
  await expect(count).toHaveText('3 of 5,000 characters');
  await page.clock.runFor(900);
  await project.pressSequentially(' models');
  await page.clock.runFor(900);
  await expect(count).toHaveText('10 of 5,000 characters');
  await expect(spoken).toHaveText('');
  await page.clock.runFor(100);
  await expect(spoken).toHaveText('10 of 5,000 characters');
});

test('the RLHF draft points to copying when the email link is long', async ({ page }) => {
  const { project, prepare, openDraft } = await openInquiry(page);
  const help = page.locator('#consulting-draft-help');
  const noApp = 'If no email app opens, copy the message and paste it into a new email to musa@sciencetostartup.com.';
  const tooLong = 'Some email apps cut off a message this long, so use “Copy message” if the draft is missing text.';
  const href = async length => {
    await project.fill('a'.repeat(length));
    await prepare.click();
    await expect(openDraft).toBeVisible();
    return openDraft.getAttribute('href');
  };

  const spare = 2000 - (await href(1)).length + 1;
  await expect(help).toHaveText(noApp, { useInnerText: true });
  expect(await href(spare)).toHaveLength(2000);
  await expect(help).toHaveText(noApp, { useInnerText: true });
  await expect(openDraft).toHaveAccessibleDescription(noApp);
  expect(await href(spare + 1)).toHaveLength(2001);
  await expect(help).toHaveText(`${tooLong} ${noApp}`, { useInnerText: true });
  await expect(openDraft).toHaveAccessibleDescription(`${tooLong} ${noApp}`);
});

test('the RLHF draft fits a phone with text at twice its size', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  const { project, prepare, openDraft } = await openInquiry(page);
  await page.evaluate(() => { document.documentElement.style.fontSize = '200%'; });
  await project.fill('Check a grader.');
  await prepare.click();
  await expect(openDraft).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBeLessThanOrEqual(0);
});

test('the RLHF draft copies its message and address, and selects them when copying fails', async ({ page, browserName }) => {
  await page.addInitScript(() => {
    window.consultingClipboard = { denied: true, writes: [] };
    Object.defineProperty(navigator, 'clipboard', {
      configurable: true,
      value: {
        async writeText(text) {
          if (window.consultingClipboard.denied) throw new Error('Clipboard access denied');
          window.consultingClipboard.writes.push(text);
        },
      },
    });
  });
  const { project, prepare, draft, openDraft, copyMessage, copyAddress, status } = await openInquiry(page);
  await project.fill('Two models.\nOne invoice set.');
  await prepare.click();
  await expect(openDraft).toBeFocused();
  for (const button of [copyMessage, copyAddress]) {
    await page.keyboard.press(nativeTabKey(browserName));
    await expect(button).toBeFocused();
  }

  const message = 'Two models.\nOne invoice set.\n\nReply to buyer@example.test';
  await copyAddress.press('Enter');
  await expect(status).toHaveText('Copying failed. The email address is selected, so you can copy it yourself.');
  expect(await page.evaluate(() => getSelection().toString())).toBe('musa@sciencetostartup.com');
  await expect(copyAddress).toBeFocused();
  await copyMessage.press('Enter');
  await expect(status).toHaveText('Copying failed. The message is selected, so you can copy it yourself.');
  await expect(draft).toBeFocused();
  expect(await draft.evaluate(field => field.value.slice(field.selectionStart, field.selectionEnd))).toBe(message);

  await page.evaluate(() => { window.consultingClipboard.denied = false; });
  await copyMessage.press('Enter');
  await expect(status).toHaveText('Message copied.');
  await expect(copyMessage).toBeFocused();
  await copyAddress.press('Enter');
  await expect(status).toHaveText('Email address copied.');
  await expect(copyAddress).toBeFocused();
  expect(await page.evaluate(() => window.consultingClipboard.writes)).toEqual([message, 'musa@sciencetostartup.com']);

  await project.fill('Three models.');
  await prepare.click();
  await expect(status).toHaveText('');
});

const demonstrations = [
  ['ai-development', [
    ['Lost bag', 'Source · Sample airport guide, section 4'],
    ['Missing receipt', 'Staff review · No procedure in the sample guide'],
  ]],
  ['product-engineering', [
    ['Open requests', 'Repair lobby lights'],
    ['Completed', 'Install shelving'],
  ]],
  ['systems-integration', [
    ['First delivery', 'One invoice created'],
    ['Retry', 'Existing invoice found'],
    ['Missing ID', 'Held for review'],
  ]],
  ['cloud-modernization', [
    ['Pilot', '10% on the cloud service'],
    ['Switch over', '100% on the cloud service'],
    ['Roll back', '0% on the cloud service'],
  ]],
  ['managed-services', [
    ['Incident', 'The import stopped at a row with a blank customer ID.'],
    ['Follow-up', 'Replay the original file. Confirm valid rows load exactly once.'],
  ]],
  ['delivery-leadership', [
    ['Recommendation', /Start with read-only access/],
    ['Release check', /Ask the vendor to demonstrate a simultaneous edit/],
  ]],
];

for (const [slug, choices] of demonstrations) {
  test(`the ${slug} demo switches between examples`, async ({ page }) => {
    await page.goto(`${hub}${slug}/`);
    const demo = page.locator('[data-switch]');
    const selected = demo.getByRole('button', { pressed: true });
    await expect(selected).toHaveText(choices[0][0]);
    await expect(demo.getByText(choices[0][1], { exact: true })).toBeVisible();

    for (const [label, example] of choices.slice(1)) {
      const scene = demo.getByText(example, { exact: true });
      await expect(scene).toBeHidden();
      await demo.getByRole('button', { name: label, exact: true }).press('Enter');
      await expect(selected).toHaveText(label);
      await expect(scene).toBeVisible();
      await expect(demo.locator('[data-scene]:visible')).toHaveCount(1);
    }
  });
}

test('the readiness calculator updates with both sliders', async ({ page }) => {
  await page.goto(`${hub}ai-readiness/`);
  const cases = page.getByRole('slider', { name: /Cases per month/ });
  const minutes = page.getByRole('slider', { name: /Minutes saved per case/ });
  const estimate = page.locator('output[for="cases minutes"]');
  await expect(estimate).toHaveText('40 hours per month');

  await cases.press('ArrowRight');
  await expect(cases).toHaveValue('425');
  await expect(estimate).toHaveText('42.5 hours per month');

  await minutes.press('ArrowRight');
  await expect(minutes).toHaveValue('7');
  await expect(estimate).toHaveText('49.6 hours per month');
});

test('the project contact handles clipboard denial and confirms a successful retry', async ({ page }) => {
  await page.addInitScript(() => {
    window.consultingClipboardWrites = [];
    Object.defineProperty(navigator, 'clipboard', {
      configurable: true,
      value: {
        async writeText(text) {
          window.consultingClipboardWrites.push(text);
          if (window.consultingClipboardWrites.length === 1) throw new Error('Clipboard access denied');
        },
      },
    });
  });
  await page.goto(hub);
  const project = page.locator('#project-inquiries');
  const copy = project.getByRole('button', { name: 'Copy email' });
  const status = project.getByRole('status');

  await copy.click();
  await expect(status).toHaveText('Select and copy the email address.');
  await copy.click();
  await expect(status).toHaveText('Email address copied.');
  await expect(project.getByRole('button', { name: 'Email copied' })).toBeVisible();
  expect(await page.evaluate(() => window.consultingClipboardWrites))
    .toEqual(['musa@sciencetostartup.com', 'musa@sciencetostartup.com']);
});

test.describe('without JavaScript', () => {
  test.use({ javaScriptEnabled: false });

  test('the consulting hub links to every service and the project contact', async ({ page }) => {
    const response = await page.goto(hub);
    expect(response.status()).toBe(200);
    const main = page.getByRole('main');
    await expect(main.getByRole('heading', { level: 1 })).toHaveText(headingText('AI implementation and workflow automation'));
    const experience = main.getByRole('region', { name: 'Team experience' });
    await expect(experience).toBeVisible();
    await expect(experience).toHaveAttribute('id', 'team-experience');
    await expect(experience.locator('dt')).toHaveText([
      'Holland America Line / Carnival Corporation', 'Amazon', 'Amazon Web Services (AWS)',
      'Boeing Research & Technology', 'Snorkel AI', 'Mercor', 'CompTIA',
    ]);
    await expect(experience.locator('dd')).toHaveCount(7);
    await expect(experience.locator('dd')).toContainText([
      /five enterprise AI products.*35%.*estimated \$24 million annually/,
      /approximately \$45 million in additional annual revenue/,
      /12-person.*15\+ data sources.*1 million\+ real-time customer profiles.*500 customer buying groups/,
      /reliability by 25%.*aircraft downtime by 18%/,
      /three incorrect solutions/, /47 quality criteria.*original records/,
      /55-point technical review.*AgentOps\+.*nine proposed labs and simulations.*exam questions/,
    ]);
    await expect(experience.locator('a')).toHaveCount(0);
    for (const fragment of ['founder-experience', 'team-experience']) {
      await page.goto(`${hub}#${fragment}`);
      await expect(experience.getByRole('heading', { name: 'Team experience' })).toBeInViewport();
    }
    for (const route of [rlhf, ...services.map(([route]) => route)]) {
      await expect(main.locator(`a[href$="${route}"]`).first(), route).toBeVisible();
    }
    await expectProjectContact(page);
  });

  for (const [route, title] of services) {
    test(`${title} has related services and a contact at 320 pixels`, async ({ page }) => {
      await page.setViewportSize({ width: 320, height: 720 });
      const response = await page.goto(route);
      expect(response.status()).toBe(200);
      const main = page.getByRole('main');
      await expect(main.getByRole('heading', { level: 1 })).toHaveText(headingText(title));
      const related = [rlhf, ...services.map(([path]) => path)].filter(path => path !== route);
      const relatedLinks = main.locator(related.map(path => `a[href$="${path}"]`).join(', '));
      await expect(relatedLinks.first()).toBeVisible();
      await expect(main.getByRole('link', { name: 'View planning estimates' })).toHaveAttribute('href', '/consulting/#pricing');
      await expectProjectContact(page);
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      expect(overflow).toBeLessThanOrEqual(1);
    });
  }

  test('the RLHF contact, scorecard and return link stay readable', async ({ page }) => {
    await page.goto(rlhf);
    await expect(page.getByRole('main').locator(`a[href$="${hub}"]`)).toBeVisible();
    await expect(page.getByRole('button', { name: 'Prepare email' })).toBeHidden();
    await expect(page.getByRole('link', { name: 'musa@sciencetostartup.com' }))
      .toHaveAttribute('href', /^mailto:musa@sciencetostartup\.com\?/);
    await expect(page.getByRole('table', { name: 'How two handwritten implementations scored' })
      .getByRole('row', { name: /Full acceptance/ })).toHaveText(/6\/13.*13\/13/);
  });
});

test.describe('late headline fonts', () => {
  test.skip(({ browserName, isMobile }) => browserName !== 'chromium' || !isMobile, 'Mobile Chromium reports layout shifts');

  test('leave the consulting pages in place', async ({ page }) => {
    test.setTimeout(60_000);
    let release;
    let held;
    await page.addInitScript(() => {
      window.consultingShift = 0;
      new PerformanceObserver(list => {
        for (const entry of list.getEntries()) window.consultingShift += entry.value;
      }).observe({ type: 'layout-shift', buffered: true });
    });
    await page.route('**/*.woff2', async route => { await held; await route.continue(); });
    const settle = () => page.evaluate(async () => {
      for (let frame = 0; frame < 4; frame++) await new Promise(requestAnimationFrame);
    });
    const loaded = () => page.evaluate(() => document.fonts.check('400 40px "Instrument Serif"'));
    const lines = () => page.locator('main h1').evaluate(heading =>
      Math.round(heading.getBoundingClientRect().height / parseFloat(getComputedStyle(heading).lineHeight)));

    for (const width of [360, 390, 412]) {
      await page.setViewportSize({ width, height: 823 });
      for (const path of [hub, rlhf, ...services.map(([route]) => route)]) {
        held = new Promise(resolve => { release = resolve; });
        await page.goto(path, { waitUntil: 'domcontentloaded' });
        await settle();
        expect(await loaded()).toBe(false);
        const before = await lines();
        // Count only the movement that the fonts cause.
        await page.evaluate(() => { window.consultingShift = 0; });
        release();
        await expect.poll(loaded).toBe(true);
        await page.evaluate(() => document.fonts.ready);
        await settle();
        expect(await page.evaluate(() => window.consultingShift),
          `${path} at ${width} pixels, headline on ${before} then ${await lines()} lines`).toBeLessThanOrEqual(0.05);
      }
    }
  });
});

test('pricing links the fixed-fee acceptance review and preserves prototype conditions', async ({ page }) => {
  await page.goto(hub);
  await page.getByRole('link', { name: 'Pricing', exact: true }).click();
  const prices = page.locator('#pricing');
  await expect(prices).toBeInViewport();
  await expect(prices.getByRole('heading')).toHaveText('Fees and estimates');
  await expect(prices).toContainText('confirm the scope and fee with you before work starts');
  await expect(prices.locator('dd')).toHaveText([
    '$3,500', '$4,500', '$7,500', '$15,000–$25,000', '$35,000–$75,000', '$6,000–$12,000',
  ]);
  await expect(prices.locator('dt span')).toHaveText([
    '5 business days', '5 business days', 'Fixed fee · Up to 30 scenarios', '3–5 weeks', '6–10 weeks', 'Monthly',
  ]);
  await expect(prices).toContainText('The prototype covers one workflow.');
  await expect(prices).toContainText('approved examples and test access');
  await expect(prices).toContainText('We scope production deployment separately.');
  await prices.getByRole('link', { name: 'AI Acceptance Review' }).click();
  const review = page.getByRole('region', { name: 'AI Acceptance Review' });
  await expect(review).toBeInViewport();
  await expect(review).toContainText('Fixed fee · $7,500');
  await expect(review).toContainText('up to 30 scenarios for one workflow');
  await expect(review).toContainText('recommend whether to release your AI assistant');
  await expect(review).toContainText('additional retests require a separate agreement.');
  await expect(review).toContainText('authorized access to a test environment');
  await expect(review).toContainText('one retest of the failed cases after fixes');
  await review.getByRole('link', { name: 'Discuss an acceptance review' }).click();
  await expect(page.locator('#project-inquiries')).toBeInViewport();
  await expectProjectContact(page);
});
