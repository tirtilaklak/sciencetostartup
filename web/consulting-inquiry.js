(() => {
  const LIMIT = 5000;
  const LONG_LINK = 2000;  // some email apps cut off a longer mailto: link
  const form = document.getElementById('consulting-inquiry');
  const contact = document.getElementById('consulting-inquiry-email');
  const draft = document.getElementById('consulting-draft');
  const message = document.getElementById('consulting-draft-body');
  const link = document.getElementById('consulting-draft-link');
  const address = document.getElementById('consulting-draft-address');
  const status = document.getElementById('consulting-draft-status');
  const project = document.getElementById('consulting-project');
  const count = document.getElementById('consulting-count');
  const spoken = document.getElementById('consulting-count-spoken');
  const number = new Intl.NumberFormat('en-US');
  let pause;

  function showCount() {
    const extra = project.value.length - LIMIT;
    const remove = extra > 0 ? `Remove ${number.format(extra)} ${extra === 1 ? 'character' : 'characters'}.` : '';
    count.textContent = `${number.format(project.value.length)} of ${number.format(LIMIT)} characters${remove && '. ' + remove}`;
    project.setAttribute('aria-invalid', String(extra > 0));
    project.setCustomValidity(remove);
  }

  function copyOnClick(id, source, name) {
    document.getElementById(id).addEventListener('click', async () => {
      status.textContent = '';
      try {
        await navigator.clipboard.writeText(source.value ?? source.textContent);
        status.textContent = `${name} copied.`;
      } catch {
        if (source.select) {
          source.focus();
          source.select();
        } else {
          getSelection().selectAllChildren(source);
        }
        status.textContent = `Copying failed. The ${name.toLowerCase()} is selected, so you can copy it yourself.`;
      }
    });
  }

  form.addEventListener('input', event => {
    showCount();
    draft.hidden = true;
    if (event.target !== project) return;
    // Wait for a pause in typing, so a screen reader hears one count instead of one per key.
    clearTimeout(pause);
    pause = setTimeout(() => { spoken.textContent = count.textContent; }, 1000);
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
    document.getElementById('consulting-draft-long').hidden = link.href.length <= LONG_LINK;
    status.textContent = '';
    draft.hidden = false;
    link.focus();
  });
  copyOnClick('consulting-copy-message', message, 'Message');
  copyOnClick('consulting-copy-address', address, 'Email address');
  showCount();
  // Going back to the page can refill the message after this script has run.
  addEventListener('pageshow', showCount);
  form.hidden = false;
})();
