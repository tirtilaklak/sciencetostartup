/* Loaded only when guide Search is invoked; no application or archive download. */
(() => {
  'use strict';
  if (typeof window.openHomeSearch === 'function') return;
  const $ = id => document.getElementById(id), dialog = $('home-search'), input = $('home-search-input'), results = $('home-search-results'), message = $('home-search-message');
  const config = JSON.parse($('home-config').textContent), search = globalThis.S2SSearch;
  const pageSize = 7, historyField = 's2sHomeSearchReturn';
  let entries = null, ordered = null, pending = null, active = -1, shown = pageSize, generation = 0;
  let exactIdentifiers = false, workTitles = new Set(), returnState = null;
  const content = dialog.querySelector('.site-search-content');
  const fallback = dialog.querySelector('.site-search-fallback');
  const workRecovery = $('home-search-work-recovery') || fallback?.querySelector('a[href^="/work/"]');
  let more = $('home-search-more');
  if (!more) {
    more = document.createElement('button'); more.id = 'home-search-more'; more.className = 'site-search-more'; more.type = 'button'; more.hidden = true;
    results.after(more);
  }
  const escape = value => String(value).replace(/[&<>"']/g, character => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[character]));
  function say(value) {
    message.textContent = value;
    const status = $('home-search-status');
    if (status) status.textContent = value;
  }
  const options = () => [...results.querySelectorAll('[role=option]')];
  const fallbackLink = href => [...(fallback?.querySelectorAll('a[href]') || [])]
    .find(link => link.getAttribute('href') === href);
  // WebKit can drop focus to the document during a cold Back.
  const canRestoreFocus = () => document.activeElement === input || !dialog.contains(document.activeElement);
  const resultScroller = () => content && getComputedStyle(content).overflowY === 'auto' ? content : results;
  const scrollField = scroller => scroller === results ? 'resultsScroll' : 'contentScroll';
  function updateFallback() {
    if (!workRecovery) return;
    const raw = input.value;
    const hourly = search.hourlyWorkShortcut(raw);
    if (hourly) {
      workRecovery.href = hourly.href;
      workRecovery.textContent = hourly.name;
    } else if (search.normalize(raw) === 'paid work') {
      workRecovery.href = '/work/';
      workRecovery.textContent = 'Browse paid work';
    } else {
      workRecovery.href = search.workUrl(raw);
      workRecovery.textContent = raw.trim() ? 'Search paid work for this query' : 'Browse paid work';
    }
  }
  function clearResults() {
    results.replaceChildren(); results.hidden = true; more.hidden = true; active = -1;
    input.removeAttribute('aria-activedescendant'); input.setAttribute('aria-expanded', 'false');
  }
  async function load() {
    if (entries) return entries;
    if (pending) return pending;
    const controller = new AbortController(), deadline = setTimeout(() => controller.abort(), 15000);
    pending = fetch(config.search.href, { signal: controller.signal, cache: 'no-cache' }).then(async response => {
      if (!response.ok) throw new Error('Search unavailable');
      const bytes = await response.arrayBuffer();
      if (globalThis.crypto?.subtle) {
        const digest = [...new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))].map(byte => byte.toString(16).padStart(2, '0')).join('');
        if (digest !== config.search.sha256) throw new Error('Search integrity mismatch');
      }
      const data = JSON.parse(new TextDecoder().decode(bytes));
      for (const key of ['schemaVersion', 'buildId', 'editorialReleaseId', 'datasetVersion']) if (data[key] !== config[key]) throw new Error('Search release mismatch');
      const strings = value => Array.isArray(value) && value.every(item => typeof item === 'string');
      const optionalStrings = value => value === undefined || strings(value);
      const validRow = row => row && typeof row.name === 'string' && typeof row.summary === 'string'
        && typeof row.group === 'string' && strings(row.products) && typeof row.href === 'string'
        && /^\/(?!\/)[^\s\\]*$/u.test(row.href) && optionalStrings(row.aliases) && optionalStrings(row.identifiers);
      if (!Array.isArray(data.entries) || !data.entries.every(validRow) || !optionalStrings(data.workTitles)) throw new Error('Invalid search index');
      entries = data.entries.map(search.compile);
      ordered = [...entries].sort((a, b) => search.compare(a.row, b.row, a.name, b.name));
      exactIdentifiers = entries.some(entry => entry.identifiers.length);
      workTitles = new Set((data.workTitles || []).map(search.normalize));
      return entries;
    }).finally(() => { clearTimeout(deadline); pending = null; });
    return pending;
  }
  function setActive(index) {
    const rows = options();
    active = index;
    rows.forEach((node, position) => node.setAttribute('aria-selected', String(position === active)));
    if (active >= 0 && rows[active]) {
      const row = rows[active];
      input.setAttribute('aria-activedescendant', row.id);
      const scroller = resultScroller();
      const viewport = scroller.getBoundingClientRect(), bounds = row.getBoundingClientRect();
      if (bounds.top < viewport.top || bounds.height > viewport.height) scroller.scrollTop += bounds.top - viewport.top;
      else if (bounds.bottom > viewport.bottom) scroller.scrollTop += bounds.bottom - viewport.bottom;
    } else input.removeAttribute('aria-activedescendant');
  }
  function resultType(row) {
    if (row.href.startsWith('/company/')) return 'Company';
    if (row.group === 'paper') return row.recordKind === 'paper_version' ? 'Paper source version' : 'Paper';
    return {
      dataset: 'Dataset', benchmark: 'Benchmark', report: 'Research report', workflow: 'Workflow',
      daily: 'Daily scan', data: 'Research data', review: 'Review log', market: 'Market',
      directory: 'Company directory', compare: 'Comparison', work: 'Work directory',
      consulting: 'Consulting', site: 'This site',
    }[row.group] || 'Research';
  }
  function matchingEntries(raw, exact) {
    if (exact) return { matches: entries.filter(entry => entry.identifiers.includes(exact)), company: null };
    const { matches, company } = search.find(ordered, raw), words = search.normalize(raw).split(' ');
    // Pages about the publisher follow the guide's records unless the query is one of their names.
    // Their words match from the start, so "Appen" does not find "happens".
    const publisher = ({ entry, rank }) => rank && ['consulting', 'site'].includes(entry.row.group);
    const found = matches.filter(match => !publisher(match) || words.every(word => (' ' + match.entry.text).includes(' ' + word)));
    return { matches: [...found.filter(match => !publisher(match)), ...found.filter(publisher)].map(match => match.entry), company };
  }
  function recordResult(entry, raw, company) {
    const { row } = entry, typed = entry === company?.entry ? company.label : raw;
    const alias = row.href.startsWith('/company/') ? search.matchedAlias(entry, typed) : '';
    return { ...row, type: resultType(row), summary: alias ? 'Recorded alias: ' + alias + '. ' + row.summary : row.summary };
  }
  window.searchGuideRecords = async raw => {
    await load();
    const { matches, company } = search.normalize(raw) ? matchingEntries(raw, exactIdentifiers ? search.identifier(raw) : '') : { matches: [] };
    return {
      total: matches.length,
      results: matches.slice(0, pageSize).map(entry => {
        const { name, type, summary, href } = recordResult(entry, raw, company);
        return { title: name, type, summary, url: new URL(href, location.origin).href };
      })
    };
  };
  const publicOrigin = 'https://sciencetostartup.com';
  let navigationPromise, lastRead;

  function pagePath(value) {
    if (typeof value !== 'string' || !value || value.length > 2048
        || !(value.startsWith('/') || /^https?:\/\//i.test(value))) {
      throw new TypeError('Use a published guide URL or a root-relative path.');
    }
    const url = new URL(value, location.origin);
    if (![location.origin, publicOrigin].includes(url.origin) || url.username || url.password || url.search) {
      throw new TypeError('Use a guide page on this site without a query string.');
    }
    return url.pathname;
  }
  function validOffset(offset) {
    if (!Number.isSafeInteger(offset) || offset < 0) throw new RangeError('Use a nonnegative integer offset.');
  }
  async function fetchGuideText(path, accept) {
    const response = await fetch(path, {
      headers: { Accept: accept }, credentials: 'omit', mode: 'same-origin', redirect: 'error',
      signal: AbortSignal.timeout(15_000)
    });
    const type = response.headers.get('content-type')?.split(';')[0].trim().toLowerCase();
    if (!response.ok || !accept.split(', ').includes(type)) throw new Error('The requested guide document is unavailable.');
    return response.text();
  }
  function navigation() {
    if (navigationPromise) return navigationPromise;
    navigationPromise = fetchGuideText('/sitemap.xml', 'application/xml, text/xml').then(xml => {
      const namespace = 'http://www.sitemaps.org/schemas/sitemap/0.9';
      const doc = new DOMParser().parseFromString(xml, 'application/xml');
      if (doc.documentElement.localName !== 'urlset' || doc.documentElement.namespaceURI !== namespace) {
        throw new Error('The guide sitemap is unavailable.');
      }
      const pages = new Map();
      for (const node of doc.getElementsByTagNameNS(namespace, 'loc')) {
        const url = new URL(node.textContent.trim());
        if (url.origin === publicOrigin && !url.search && !url.hash && /^(?:\/[A-Za-z0-9_-][A-Za-z0-9_.-]*)*\/$/.test(url.pathname)) {
          pages.set(url.pathname, { parent: null, children: [] });
        }
      }
      if (!pages.has('/')) throw new Error('The guide sitemap is incomplete.');
      // Explore has a public Markdown overview. Its interactive HTML is deliberately noindex.
      pages.set('/explore/', { parent: null, children: [] });
      for (const [path, page] of pages) {
        if (path === '/') continue;
        let parent = path;
        do {
          parent = parent.slice(0, parent.lastIndexOf('/', parent.length - 2) + 1);
          if (parent === '/company/') parent = '/companies/';
        } while (!pages.has(parent));
        page.parent = parent;
        pages.get(parent).children.push(path);
      }
      return pages;
    }).catch(error => { navigationPromise = null; throw error; });
    return navigationPromise;
  }
  function publishedPage(pages, path) {
    const page = pages.get(path);
    if (!page) throw new RangeError('This URL is outside the published guide. Use browse_guide to find a page.');
    return page;
  }
  window.browseGuide = async (value, offset) => {
    validOffset(offset);
    const path = pagePath(value);
    const pages = await navigation(), page = publishedPage(pages, path);
    await load();
    const titles = new Map(entries.map(({ row }) => [row.href, row.name]));
    titles.set('/explore/', 'Market explorer');
    titles.set('/method/', 'Methods');
    function link(path) {
      const slug = path.split('/').filter(Boolean).pop();
      const fallback = path === '/' ? 'ScienceToStartup'
        : /^\d{4}-\d{2}-\d{2}$/.test(slug) ? slug : slug.replace(/[-_]/g, ' ');
      return { title: titles.get(path) || fallback, url: new URL(path, location.origin).href,
        hasChildren: Boolean(pages.get(path).children.length) };
    }
    if (offset > page.children.length) throw new RangeError('Offset exceeds the number of child pages.');
    const children = page.children.slice(offset, offset + 12).map(link);
    return { page: link(path), parent: page.parent && link(page.parent), total: page.children.length, children,
      nextOffset: offset + children.length < page.children.length ? offset + children.length : null };
  };
  window.readGuidePage = async (value, offset) => {
    validOffset(offset);
    const path = pagePath(value);
    publishedPage(await navigation(), path);
    let markdownPath = path === '/' ? '/index.md' : path.slice(0, -1) + '.md';
    if (path.startsWith('/research/editions/')) markdownPath = '/markdown' + markdownPath;
    if (!lastRead || lastRead.path !== path) {
      const pending = fetchGuideText(markdownPath, 'text/markdown').then(text => {
        const headerEnd = text.indexOf('\n---\n', 4);
        const expected = 'canonical: ' + JSON.stringify(publicOrigin + path);
        if (!text.startsWith('---\n') || headerEnd < 0 || !text.slice(0, headerEnd).split('\n').includes(expected)) {
          throw new Error('The Markdown document does not match the requested guide page.');
        }
        return text;
      });
      lastRead = { path, pending };
      pending.catch(() => { if (lastRead?.pending === pending) lastRead = null; });
    }
    const text = await lastRead.pending;
    if (offset > text.length) throw new RangeError('Offset exceeds the length of this page.');
    let end = Math.min(offset + 8000, text.length);
    // Keep a Unicode surrogate pair together when dividing a long page.
    if (end < text.length && /[\uD800-\uDBFF]/.test(text[end - 1])) end--;
    return { url: new URL(path, location.origin).href, markdownUrl: new URL(markdownPath, location.origin).href,
      markdown: text.slice(offset, end), offset, nextOffset: end < text.length ? end : null };
  };
  function option({ name, summary, href, type }, index) {
    return `<a id="home-result-${index}" class="site-search-option" role="option" aria-selected="false" tabindex="-1" data-result-type="${escape(type)}" href="${escape(href)}"><strong>${escape(name)}</strong><span>${escape(type + ' · ' + summary)}</span></a>`;
  }
  function render(paging = false) {
    const raw = input.value, key = search.normalize(raw), hourly = search.hourlyWorkShortcut(raw);
    const exact = exactIdentifiers ? search.identifier(raw) : '';
    const selected = paging ? results.querySelector('[aria-selected=true]')?.getAttribute('href') : null;
    const { matches, company } = exact || key ? matchingEntries(raw, exact) : { matches: entries.slice(0, pageSize) };
    const focused = document.activeElement;
    const focusedFallback = fallback?.contains(focused);
    const savedFallback = returnState?.focus === 'fallback' && canRestoreFocus()
      ? fallbackLink(returnState.resultHref) : null;
    if (fallback) fallback.hidden = !savedFallback && !focusedFallback && Boolean(exact || matches.length);
    if (workRecovery) workRecovery.hidden = workRecovery !== focused && workRecovery !== savedFallback;
    if (exact && !matches.length) {
      clearResults(); say('No matching research record for this identifier.'); return;
    }
    const visible = matches.slice(0, shown);
    const rendered = visible.map(entry => recordResult(entry, raw, company));
    const browseWork = key === 'paid work';
    if (!exact && !(browseWork && rendered.some(result => result.href === '/work/'))) {
      // Paid work matches a company's own name, so "Mercor pay" carries only "Mercor". A recorded role title stays whole.
      const named = workTitles.has(key) ? null : company;
      const query = named ? (named.entry.row.paidWork ? named.label : '') : browseWork ? '' : raw;
      const work = hourly ? { ...hourly, type: 'Work search' } : { name: query.trim() ? 'Find paid work matching “' + query.trim() + '”' : 'Browse paid work', summary: 'Public listings, expert networks and requirements', type: 'Work search', href: search.workUrl(query) };
      if (named?.work) rendered.splice(1, 0, work);
      else if (!named && (hourly || browseWork || search.isWorkQuery(raw, workTitles))) rendered.unshift(work);
      else rendered.push(work);
    }
    results.innerHTML = rendered.map(option).join('');
    results.hidden = false; input.setAttribute('aria-expanded', 'true');
    const index = selected ? options().findIndex(node => node.getAttribute('href') === selected) : -1;
    more.hidden = !key || visible.length >= matches.length;
    more.textContent = `Show ${Math.min(pageSize, matches.length - visible.length)} more`;
    if (exact) say(`Showing ${visible.length} of ${matches.length} matching research ${matches.length === 1 ? 'record' : 'records'}.`);
    else if (hourly) say('The first result opens Work with the Hourly filter selected.');
    else if (!key) say('Search research or companies and their products. Try a role or skill for paid work.');
    else if (company?.close) say(`No exact match for “${raw.trim()}”. Showing close matches.`);
    else if (matches.length) say(`Showing ${visible.length} of ${matches.length} matching guide records. Paid work uses its own listing filters.`);
    else say('No recorded guide matches. You can search paid work or browse all companies.');
    if (focusedFallback) focused.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'instant' });
    else if (!paging && content && resultScroller() === content) content.scrollTop = 0;
    setActive(index);
    if (paging && more.hidden) input.focus();
  }
  function restore(snapshot) {
    const rows = options();
    const index = rows.findIndex(node => node.getAttribute('href') === snapshot.resultHref);
    if (index >= 0) setActive(index);
    const browse = snapshot.focus === 'fallback' && !fallback?.hidden ? fallbackLink(snapshot.resultHref) : null;
    if (browse && !browse.hidden) browse.focus();
    else if (index >= 0 && snapshot.focus === 'result') rows[index].focus({ preventScroll: true });
    else input.focus({ preventScroll: true });
    const scroller = resultScroller(), scrollTop = snapshot[scrollField(scroller)];
    if (Number.isFinite(scrollTop)) scroller.scrollTop = scrollTop;
  }
  window.openHomeSearch = async snapshot => {
    const request = ++generation;
    if (!dialog.open) {
      dialog.showModal();
      input.focus();
    }
    $('home-search-open').setAttribute('aria-expanded', 'true');
    if (snapshot && typeof snapshot.query === 'string') {
      returnState = snapshot.resultHref ? snapshot : null;
      input.value = snapshot.query;
      shown = Number.isInteger(snapshot.shown) ? Math.max(pageSize, snapshot.shown) : pageSize;
    }
    updateFallback();
    try {
      if (!entries) {
        say('Loading the search index…');
        clearResults();
      }
      await load();
      if (request !== generation || !dialog.open) return;
      render();
    } catch {
      if (request !== generation || !dialog.open) return;
      clearResults();
      say('Search could not load. Retry or browse the native pages.');
      message.innerHTML = 'Search could not load. <button type="button" data-home-search-retry>Try again</button>';
      if (fallback) fallback.hidden = false;
      if (workRecovery) workRecovery.hidden = false;
    } finally {
      if (request === generation && dialog.open) {
        if (returnState && canRestoreFocus()) restore(returnState);
        returnState = null;
      }
    }
  };
  function activateLocalResult(event, link) {
    if (link.pathname !== location.pathname || link.search !== location.search) return false;
    const target = link.hash ? document.getElementById(link.hash.slice(1)) : document.getElementById('main');
    const focus = target?.querySelector('h1, h2, h3') || target;
    dialog.close('search-result');
    if (link.hash && link.hash !== location.hash) {
      // Keep native hash navigation so the destination can reveal filtered content.
      if (focus) addEventListener('hashchange', () => focusResult(focus), { once: true });
    } else {
      event.preventDefault();
      if (!link.hash && location.hash) history.pushState(history.state, '', link.href);
      target?.scrollIntoView({ block: 'start' });
      if (focus) focusResult(focus);
    }
    return true;
  }
  function focusResult(target) {
    if (target.tabIndex < 0 && !target.hasAttribute('tabindex')) target.tabIndex = -1;
    target.focus({ preventScroll: true });
  }
  dialog.addEventListener('click', event => {
    const link = event.target.closest('#home-search-results a[role=option], .site-search-fallback a[href]');
    if (!link || event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.altKey || event.shiftKey || link.origin !== location.origin) return;
    if (activateLocalResult(event, link)) return;
    const scroller = resultScroller();
    const wasFallback = fallback?.contains(link);
    try {
      history.replaceState({ ...history.state, [historyField]: {
        query: input.value, resultHref: link.getAttribute('href'), shown,
        [scrollField(scroller)]: scroller.scrollTop,
        focus: wasFallback ? 'fallback' : document.activeElement === link || event.pointerType === 'touch' ? 'result' : 'input',
        directoryQuery: dialog.dataset.directoryQuery
      } }, '');
    } catch {}
  });
  message.addEventListener('click', event => {
    if (!event.target.closest('[data-home-search-retry]')) return;
    input.focus();
    window.openHomeSearch();
  });
  dialog.addEventListener('close', () => {
    generation++; returnState = null;
    // An older cached shell may leave cleanup to this component.
    if (history.state?.[historyField]) {
      const remaining = { ...history.state }; delete remaining[historyField];
      try { history.replaceState(remaining, ''); } catch {}
    }
  });
  function edited(event) {
    if (event.isComposing) return;
    shown = pageSize; returnState = null; updateFallback();
    if (entries) render();
  }
  input.addEventListener('input', edited);
  input.addEventListener('compositionend', edited);
  const revealMore = () => more.scrollIntoView({ block: 'nearest' });
  more.addEventListener('focus', revealMore);
  more.addEventListener('click', () => {
    shown += pageSize;
    render(true);
    if (document.activeElement === more) revealMore();
  });
  input.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.keyCode === 229) return;
    if (event.key === 'Escape') { event.preventDefault(); dialog.close(); return; }
    if (event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
    const rows = options(); if (!rows.length) return;
    if (event.key === 'PageDown' || event.key === 'PageUp') {
      event.preventDefault();
      const direction = event.key === 'PageDown' ? 1 : -1;
      const scroller = resultScroller();
      scroller.scrollTop += direction * scroller.clientHeight * .75;
      return;
    }
    if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      const forward = event.key === 'ArrowDown';
      const next = active < 0 ? (forward ? 0 : rows.length - 1) : (active + (forward ? 1 : rows.length - 1)) % rows.length;
      setActive(next);
    }
    if (event.key === 'Enter') { event.preventDefault(); rows[Math.max(active, 0)].click(); }
  });
})();
