(() => {
  const form = document.getElementById('consulting-inquiry');
  const contact = document.getElementById('consulting-inquiry-email');
  const draft = document.getElementById('consulting-draft');
  const message = document.getElementById('consulting-draft-body');
  const link = document.getElementById('consulting-draft-link');
  const project = document.getElementById('consulting-project');

  form.addEventListener('input', () => {
    project.setCustomValidity('');
    draft.hidden = true;
  });
  form.addEventListener('submit', event => {
    event.preventDefault();
    const fields = new FormData(form);
    const details = fields.get('project').trim();
    if (!details) {
      project.setCustomValidity('Enter a short description of the project.');
      project.reportValidity();
      return;
    }

    const organization = fields.get('organization').trim();
    const lines = [details, '', 'Reply to ' + fields.get('email').trim()];
    if (organization) lines.push('Organization ' + organization);

    message.value = lines.join('\n');
    const body = message.value.replace(/\r?\n/g, '\r\n');
    link.href = contact.href + '&body=' + encodeURIComponent(body.toWellFormed());
    draft.hidden = false;
    link.focus();
  });
  form.hidden = false;
})();
