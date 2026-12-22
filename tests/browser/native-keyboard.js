// Safari on macOS includes links in native keyboard traversal with Option-Tab.
// Keep the exact focus assertions; choose the platform's physical shortcut.
function nativeTabKey(browserName, { reverse = false } = {}) {
  const modifier = browserName === 'webkit' && process.platform === 'darwin' ? 'Alt+' : '';
  return modifier + (reverse ? 'Shift+Tab' : 'Tab');
}

module.exports = { nativeTabKey };
