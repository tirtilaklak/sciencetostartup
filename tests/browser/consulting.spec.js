const { test, expect } = require('@playwright/test');

test('the consulting inquiry prepares an email on the page', async ({ page }) => {
  await page.goto('/consulting/');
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
  await expect(page).toHaveURL(/\/consulting\/$/);
  expect(submissions).toEqual([]);
  await project.fill('Updated evaluation context.');
  await expect(openDraft).toBeHidden();
});

test.describe('without JavaScript', () => {
  test.use({ javaScriptEnabled: false });

  test('the consulting contact and scorecard stay readable', async ({ page }) => {
    await page.goto('/consulting/');
    await expect(page.getByRole('button', { name: 'Prepare email' })).toBeHidden();
    await expect(page.getByRole('link', { name: 'musa@sciencetostartup.com' }))
      .toHaveAttribute('href', /^mailto:musa@sciencetostartup\.com\?/);
    await expect(page.getByRole('table', { name: 'How two handwritten implementations scored' })
      .getByRole('row', { name: /Full acceptance/ })).toHaveText(/6\/13.*13\/13/);
  });
});
