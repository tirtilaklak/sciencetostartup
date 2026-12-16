(() => {
  const copy = document.querySelector('[data-copy]');
  const mail = document.querySelector('.project .mail');
  if (copy && mail && navigator.clipboard?.writeText) {
    copy.hidden = false;
    copy.addEventListener('click', async () => {
      const status = copy.parentElement.querySelector('[role="status"]');
      try {
        await navigator.clipboard.writeText(mail.textContent);
        status.classList.add('sr-only');
        status.textContent = 'Email address copied.';
        copy.textContent = 'Email copied';
      } catch {
        status.classList.remove('sr-only');
        status.textContent = 'Select and copy the email address.';
      }
    });
  }
})();

// Keep every example readable until the controls are ready.
document.querySelectorAll('[data-switch]').forEach(example => {
  const controls = example.querySelector('.choices');
  const buttons = Array.from(controls.querySelectorAll('button'));
  const scenes = Array.from(example.querySelectorAll('[data-scene]'));
  function show(index) {
    scenes.forEach((scene, i) => {
      scene.hidden = i !== index;
      buttons[i].setAttribute('aria-pressed', String(i === index));
    });
    example.dataset.view = index;
  }
  buttons.forEach((button, i) => button.addEventListener('click', () => show(i)));
  show(0);
  controls.hidden = false;
});

const calculator = document.querySelector('.calculator');
if (calculator) {
  const cases = calculator.querySelector('#cases');
  const minutes = calculator.querySelector('#minutes');
  const format = new Intl.NumberFormat('en-US', { maximumFractionDigits: 1 });
  function updateEstimate() {
    const hours = cases.valueAsNumber * minutes.valueAsNumber / 60;
    calculator.querySelector('#cases-count').value = format.format(cases.valueAsNumber);
    calculator.querySelector('#minutes-count').value = minutes.value;
    calculator.querySelector('.total').value = format.format(hours) +
      (hours === 1 ? ' hour' : ' hours') + ' per month';
  }
  for (const slider of [cases, minutes]) {
    slider.addEventListener('input', updateEstimate);
    slider.disabled = false;
  }
}
