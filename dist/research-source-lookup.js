/* Shared by the optional search components at build time; no extra request. */
(() => {
  'use strict';
  // A tab opened before a release can hold an earlier core without find.
  if (globalThis.S2SSearch?.find) return;
  // Match both recorded TeX titles and the Greek spelling displayed in the UI.
  const mathTitle = value => String(value ?? '').replace(/\$\\tau(\^2)?\$/gu, (_, squared) => squared ? 'τ²' : 'τ').replace(/\\tau(\^2)?(?![\p{L}\p{N}_])/gu, (_, squared) => squared ? 'τ²' : 'τ');
  const normalize = value => mathTitle(value).normalize('NFKD').replace(/\p{M}+/gu, '').toLowerCase().replace(/\s+/gu, ' ').trim();
  const aliasName = value => String(value).replace(/\s*\([^()]*\)\s*$/u, '').trim();
  const values = value => Array.isArray(value) ? value.flatMap(values) : value == null ? [] : [String(value)];
  const arxiv = /^(?:\d{4}\.\d{4,5}|[a-z][a-z.-]*\/\d{7})(?:v[1-9]\d*)?$/u;
  const doi = /^10\.\d{4,9}\/\S+$/u;
  const record = /^paper\.[a-z0-9_-]+(?:\.[a-z0-9_-]+)+$/u;
  function identifier(value) {
    let text = String(value ?? '').trim().toLowerCase();
    let type = '';
    if (/^https?:\/\//u.test(text) || text.startsWith('/research/papers/')) {
      let url, path;
      try {
        url = new URL(text, 'https://sciencetostartup.com');
        path = decodeURIComponent(url.pathname).toLowerCase();
      } catch { return ''; }
      if (url.username || url.password || url.port) return '';
      if (['arxiv.org', 'www.arxiv.org', 'export.arxiv.org'].includes(url.hostname)) {
        const match = path.match(/^\/(abs|pdf|html)\/(.+?)\/?$/u);
        if (!match) return '';
        type = 'arxiv';
        text = match[1] === 'pdf' ? match[2].replace(/\.pdf$/u, '') : match[2];
      } else if (['doi.org', 'dx.doi.org'].includes(url.hostname)) {
        type = 'doi'; text = path.slice(1);
      } else if (url.hostname === 'sciencetostartup.com') {
        type = 'record'; text = path.match(/^\/research\/papers\/([^/]+)\/?$/u)?.[1] || '';
      } else return '';
    } else {
      const prefix = text.match(/^(arxiv|doi):\s*/u);
      if (prefix) { type = prefix[1]; text = text.slice(prefix[0].length); }
    }
    if ((!type || type === 'arxiv') && arxiv.test(text)) return 'arxiv:' + text;
    if ((!type || type === 'doi') && doi.test(text)) return 'doi:' + text;
    if ((!type || type === 'record') && record.test(text)) return 'record:' + text;
    return '';
  }
  const identifiers = value => [...new Set(values(value).map(identifier).filter(Boolean))];
  const leadingWork = /^(?:jobs?|careers?|hiring|vacancies|openings)(?:\s+(?:for|in))?(?=\s|$)/iu;
  const trailingWork = /(?:^|\s)(?:jobs?|careers?|vacancies|openings)\s*$/iu;
  const researchTerms = /\b(?:papers?|datasets?|benchmarks?|literature|arxiv|doi)\b/iu;
  function explicitWork(value) {
    const text = String(value ?? '').trim();
    return !researchTerms.test(text) && (leadingWork.test(text) || trailingWork.test(text));
  }
  function isWorkQuery(value, titles) {
    return !identifier(value) && (explicitWork(value) || Boolean(titles?.has(normalize(value))));
  }
  function workTerms(value) {
    const text = String(value ?? '');
    return explicitWork(text) ? text.trim().replace(leadingWork, '').replace(trailingWork, '').trim() : text;
  }
  const workUrl = value => '/work/' + (String(value ?? '').trim() ? '?' + new URLSearchParams({ q: value }) : '');
  const hourlyWork = Object.freeze({
    name: 'See roles with published hourly pay',
    summary: 'Includes past listings',
    href: '/work/?pay=hourly'
  });
  const hourlyWorkShortcut = value => {
    const key = normalize(value);
    return key === 'hourly' || key === 'hourly pay' ? hourlyWork : null;
  };
  // Words people type beside a company's name. Work words also ask for its paid listings.
  const workWords = ('pay pays paid paying payment payments payout payouts wage wages salary salaries compensation rate rates hourly hour hours '
    + 'earn earnings job jobs work working worker workers hire hired hiring career careers role roles opening openings vacancy vacancies '
    + 'apply applying application interview interviews contractor contractors freelance remote gig gigs').split(' ');
  const plainWords = ('a about alternatives an and any app are at be can ceo company competitors contact cost customers did do does email for founded '
    + 'founder founders from funding get good has have headquarters how i in is it its join legit legitimate location login long me '
    + 'money much my news of on or owner owns people price pricing product products profile real reddit revenue review reviews safe '
    + 'scam should sign signup start that the their they to trusted trustworthy up valuation was we website what when where which who '
    + 'why will with worth would you your').split(' ');
  // The words after a company's distinctive name: "Snorkel AI, Inc." is also typed "Snorkel".
  const nameEnding = /(?:[\s,]+(?:ai|inc|labs?|pbc|data|tech|technolog(?:y|ies)|systems|solutions|services|institute|digital|global|cloud|support)\.?)+$/u;
  const squeeze = value => value.replace(/[^\p{L}\p{N}]+/gu, '');
  const words = value => value.split(' ').map(squeeze).filter(Boolean);
  function companyNames({ href, name }, aliases) {
    // Company directory and Paid work rows are all companies and carry no address.
    if (href && !href.startsWith('/company/')) return [];
    const names = new Map(), recorded = [[normalize(name), name, true], ...aliases.map(alias => [alias.key, aliasName(alias.raw), false])];
    // "Ooak" is an alias of Ooak Data as well as its short form, so recorded names come first.
    for (const short of [false, true]) for (const [key, label, own] of recorded) for (const part of [key, ...key.split(/\s+\/\s+/u)]) {
      const text = words(short ? part.replace(nameEnding, '') : part).join(' ');
      if (text && !names.has(text)) names.set(text, { text, letters: squeeze(text), label, own, short });
    }
    return [...names.values()];
  }
  function compile(row) {
    const aliases = values(row.aliases).map(raw => ({ raw, key: normalize(aliasName(raw)) }));
    const name = normalize(row.name);
    const text = normalize([row.name, ...aliases.map(item => item.raw), ...values(row.summary), ...values(row.group), ...values(row.products), ...values(row.keywords), ...values(row.text)].join(' '));
    let names;
    // Only a typed query needs these, so a page that loads without one skips the work.
    return { row, name, aliases, text, identifiers: identifiers(row.identifiers), get names() { return names ??= companyNames(row, aliases); } };
  }
  const rank = (entry, query) => rankKey(entry, normalize(query));
  function rankKey(entry, key) {
    if (!key) return 0;
    if (entry.name === key || entry.aliases.some(alias => alias.key === key)) return 0;
    if (entry.name.startsWith(key)) return 1;
    if (entry.aliases.some(alias => alias.key.startsWith(key))) return 2;
    const parts = key.split(' ');
    if (parts.every(word => entry.name.includes(word))) return 3;
    return parts.every(word => entry.text.includes(word)) ? 4 : -1;
  }
  // One wrong, missing, extra or swapped letter.
  function oneSlip(a, b, swapOnly) {
    if (Math.abs(a.length - b.length) > 1) return false;
    let start = 0;
    while (start < a.length && a[start] === b[start]) start++;
    const left = a.slice(start), right = b.slice(start);
    return left[0] === right[1] && left[1] === right[0] && left.slice(2) === right.slice(2)
      || !swapOnly && (left.slice(1) === right.slice(1) || left.slice(1) === right || left === right.slice(1));
  }
  // The first of the best literal matches.
  function leader(entries, key) {
    let best = null, lowest = Infinity;
    for (const entry of entries) {
      const value = rankKey(entry, key);
      if (value >= 0 && value < lowest) { best = entry; lowest = value; }
    }
    return best;
  }
  /* Companies a query names when every other word is an everyday one, ranked between the literal ranks:
     2.5 the recorded name or alias, 3.5 the same beside short filler, the name without its ending or with other spacing,
     4.5 an alias with other spacing, 5 one slip.
     `loose` allows the slip, a trailing "AI" and a last word that is still being typed. */
  function named(entries, key, loose) {
    const typed = words(key.replace(/['’]s(?=\s|$)/gu, ''));
    const known = (list, word, index) => list.includes(word) || loose && index === typed.length - 1 && list.some(item => item.startsWith(word));
    const kinds = typed.map((word, index) => known(workWords, word, index) ? 'work' : known(plainWords, word, index) || loose && word === 'ai' ? 'plain' : '');
    const first = kinds.indexOf(''), last = kinds.lastIndexOf(''), found = [], companies = entries.filter(entry => entry.names.length);
    for (let start = first; start >= 0; start--) for (let end = last + 1; end <= Math.min(typed.length, start + 8); end++) {
      const text = typed.slice(start, end).join(' '), letters = squeeze(text);
      const others = typed.map((word, index) => ({ word, work: kinds[index] === 'work' })).filter((_, index) => index < start || index >= end);
      const work = others.some(other => other.work);
      // A short word may be the start of a longer one: "aya data in" can become "instruction".
      const asks = work || others.some(({ word }) => word.length > 3);
      for (const entry of companies) for (const name of entry.names) {
        if (name.short && kinds[start - 1] === 'work') continue; // "pay scale" is not Scale AI
        const exact = others.length && !name.short && name.text === text;
        const spaced = letters.length > 4 && name.letters === letters;
        // "scales" and "purge" are words, so "Scale" and "Surge" without their "AI" accept only swapped letters.
        const close = loose && Math.min(letters.length, name.letters.length) > 4 && oneSlip(name.letters, letters, name.short && name.letters.length === 5);
        const rank = exact ? (asks ? 2.5 : 3.5) : spaced ? (name.own ? 3.5 : 4.5) : close ? 5 : 0;
        // Ordinary words that match other records first are not a company: "data annotation jobs" is not DataAnnotation.
        if (rank && (exact || !others.length || [entry, null].includes(leader(entries, text)))) {
          found.push({ entry, rank, label: name.label, close: rank === 5, work });
        }
      }
    }
    const best = Math.min(...found.map(item => item.rank));
    return found.filter(item => item === found.find(other => other.entry === item.entry && other.rank === best));
  }
  /* The matches for guide search and the company directory, best first. A close spelling never outranks a literal
     match: it answers only when nothing else does. `company` is the company the query names in other words. */
  function find(entries, query) {
    const key = normalize(query), ranks = new Map();
    for (const entry of entries) {
      const value = rankKey(entry, key);
      if (value >= 0) ranks.set(entry, value);
    }
    const names = !key || [...ranks.values()].includes(0) ? []
      : named(entries, key, !ranks.size).filter(({ entry }) => !(ranks.get(entry) <= 2));
    for (const { entry, rank } of names) ranks.set(entry, Math.min(rank, ranks.get(entry) ?? rank));
    const matches = entries.filter(entry => ranks.has(entry)).map(entry => ({ entry, rank: ranks.get(entry) })).sort((a, b) => a.rank - b.rank);
    return { matches, company: names.find(({ entry }) => entry === matches[0].entry) || null };
  }
  // A compiled entry can pass the name it has already normalized.
  function compare(a, b, left = normalize(a.name), right = normalize(b.name)) {
    // Equally relevant navigation hubs precede individual source versions.
    const priority = row => /^\/company\//u.test(row.href || '') ? 0 : ['report', 'research', 'data', 'review', 'daily'].includes(row.group) || /^\/daily\//u.test(row.href || '') ? 1 : 2;
    // Plain string order for addresses too: the first localeCompare call loads language data for about 20 ms.
    const order = (x, y) => x < y ? -1 : x > y ? 1 : 0, address = row => String(row.href || row.id || '');
    return priority(a) - priority(b) || order(left, right) || order(address(a), address(b));
  }
  function matchedAlias(entry, query) {
    const key = normalize(query);
    if (!key || entry.name.includes(key)) return '';
    return entry.aliases.find(alias => alias.key === key || alias.key.startsWith(key))?.raw || '';
  }
  globalThis.S2SSearch = Object.freeze({ normalize, identifier, identifiers, isWorkQuery, workTerms, workUrl, hourlyWorkShortcut, compile, rank, find, compare, matchedAlias });
})();

/* Search the current Research catalog and leave record navigation to the browser. */
(() => {
  'use strict';
  const form = document.querySelector('[data-source-lookup]');
  const search = globalThis.S2SSearch;
  if (!form || !search) return;

  const input = form.elements.source;
  const button = form.querySelector('button');
  const panel = form.closest('section');
  const status = panel.querySelector('[data-source-status]');
  const results = panel.querySelector('[data-source-results]');
  const limit = 24;
  const sourceHref = /^\/research\/data\/sources\/[0-9a-f]\/#source-(?:[A-Za-z0-9._-]|%[A-F0-9]{2})+$/u;
  let index;
  let searchSequence = 0;

  async function readIndex() {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 10000);
    try {
      const response = await fetch(form.dataset.sourceLookup, { signal: controller.signal });
      if (!response.ok) throw new Error('Source index is unavailable');
      const payload = await response.json();
      if (payload.version !== 1 || !Array.isArray(payload.sources)) throw new Error('Unknown source index');
      return payload.sources.map(source => {
        if (typeof source.title !== 'string' || typeof source.publisher !== 'string'
            || typeof source.href !== 'string' || !sourceHref.test(source.href)
            || ('captured' in source && typeof source.captured !== 'string')
            || ('locator' in source && typeof source.locator !== 'string')) {
          throw new Error('Invalid source index record');
        }
        return { ...source, titleKey: search.normalize(source.title), publisherKey: search.normalize(source.publisher) };
      });
    } finally {
      clearTimeout(timeout);
    }
  }

  function rank({ titleKey, publisherKey }, query, words) {
    if (titleKey === query) return 0;
    if (publisherKey === query) return 1;
    if (titleKey.startsWith(query)) return 2;
    if (publisherKey.startsWith(query)) return 3;
    if (words.every(word => titleKey.includes(word))) return 4;
    return words.every(word => titleKey.includes(word) || publisherKey.includes(word)) ? 5 : -1;
  }

  function resultItem(source, position) {
    const item = document.createElement('li');
    const link = document.createElement('a');
    const detail = document.createElement('span');
    detail.id = `catalog-source-result-detail-${position}`;
    detail.className = 'r-meta';
    detail.textContent = source.publisher + (source.captured ? ` · Captured ${source.captured}` : '');
    if (source.locator) detail.append(document.createElement('br'), source.locator);
    link.href = source.href;
    link.textContent = source.title;
    link.setAttribute('aria-describedby', detail.id);
    item.append(link, detail);
    return item;
  }

  async function lookup(value) {
    const sequence = ++searchSequence;
    const query = search.normalize(value);
    button.textContent = 'Find sources';
    results.hidden = true;
    results.replaceChildren();
    if (!query) {
      status.textContent = 'Enter a source title or publisher.';
      return;
    }

    try {
      if (!index) {
        status.textContent = 'Loading source records…';
        index = readIndex().catch(error => {
          index = undefined;
          throw error;
        });
      }
      const sources = await index;
      if (sequence !== searchSequence) return;

      const words = query.split(' ');
      const matches = sources.map(source => ({ source, rank: rank(source, query, words) }))
        .filter(match => match.rank >= 0).sort((a, b) => a.rank - b.rank);
      results.append(...matches.slice(0, limit).map(({ source }, position) => resultItem(source, position)));
      results.hidden = !matches.length;
      if (!matches.length) {
        status.textContent = `No source records match “${value}”.`;
      } else if (matches.length > limit) {
        status.textContent = `Showing ${limit} of ${matches.length} sources for “${value}”. Use a longer title or publisher name to narrow the results.`;
      } else {
        const label = matches.length === 1 ? 'source matches' : 'sources match';
        status.textContent = `${matches.length} ${label} “${value}”.`;
      }
    } catch {
      if (sequence !== searchSequence) return;
      status.textContent = 'Source lookup couldn’t load. Try again or browse the source ledger below.';
      button.textContent = 'Try again';
    }
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    const value = input.value.trim();
    const url = new URL(location.href);
    if (value) {
      url.searchParams.set(input.name, value);
      url.hash = panel.id;
    } else {
      url.searchParams.delete(input.name);
    }
    if (url.href !== location.href) history.replaceState(history.state, '', url);
    lookup(value);
  });

  const savedQuery = new URL(location.href).searchParams.get(input.name);
  let query, initialLookup;
  form.hidden = false;
  if (savedQuery?.trim()) {
    query = savedQuery.slice(0, input.maxLength).trim();
    input.value = query;
    initialLookup = lookup(query);
  }

  const browserHistory = window.navigation;
  if (!browserHistory) return;

  let resultClick, departure;
  results.addEventListener('click', event => { resultClick = event; });
  browserHistory.addEventListener('navigate', event => {
    const click = resultClick;
    resultClick = departure = undefined;
    if (!click?.isTrusted || click.defaultPrevented || click.button !== 0 ||
        click.ctrlKey || click.metaKey || click.shiftKey || click.altKey) return;
    const link = event.sourceElement;
    if (!event.isTrusted || event.navigationType !== 'push' || event.destination.sameDocument ||
        !(link instanceof HTMLAnchorElement) || click.target.closest?.('a[href]') !== link ||
        event.destination.url !== link.href) return;
    const href = link.getAttribute('href');
    if (!sourceHref.test(href)) return;
    departure = { event, opener: { page: location.href, href, top: link.getBoundingClientRect().top } };
  });
  addEventListener('pagehide', () => {
    const visit = departure;
    departure = undefined;
    if (!visit || visit.event.defaultPrevented || visit.event.signal.aborted) return;
    try { history.replaceState({ ...history.state, sourceLookupReturn: visit.opener }, ''); } catch {}
  });

  function nextRecord(opener) {
    if (opener?.page !== location.href || !sourceHref.test(opener.href)) return;
    const entry = browserHistory.currentEntry;
    if (!entry) return;
    const record = browserHistory.entries()[entry.index + 1];
    if (record?.url === new URL(opener.href, location.origin).href &&
        (opener.recordKey === undefined || record.key === opener.recordKey)) return record;
  }

  addEventListener('pageshow', () => {
    const opener = history.state?.sourceLookupReturn;
    if (!opener) return;
    // A push has no destination key until it commits. Bind it even after a cached Back,
    // so Forward can revisit this record but another entry at the same address cannot replay it.
    const record = nextRecord(opener);
    if (record && opener.recordKey === record.key) return;
    const state = { ...history.state };
    if (record) state.sourceLookupReturn = { ...opener, recordKey: record.key };
    else delete state.sourceLookupReturn;
    try { history.replaceState(state, ''); } catch {}
  });

  const opener = history.state?.sourceLookupReturn;
  const record = nextRecord(opener);
  const activation = browserHistory.activation;
  if (!initialLookup || !record || !Number.isFinite(opener.top) ||
      performance.getEntriesByType('navigation')[0]?.type !== 'back_forward' || activation?.navigationType !== 'traverse' ||
      activation.from?.key !== record.key) return;

  const interaction = new AbortController();
  const { signal } = interaction;
  const initialSequence = searchSequence;
  for (const type of ['keydown', 'pointerdown', 'touchstart', 'wheel', 'focusin', 'input']) {
    addEventListener(type, event => { if (event.isTrusted) interaction.abort(); }, { capture: true, passive: true, signal });
  }
  addEventListener('pagehide', () => interaction.abort(), { once: true, signal });
  addEventListener('pageshow', async event => {
    try {
      if (event.persisted) return;
      await initialLookup;
      const link = Array.from(results.querySelectorAll('a[href]')).find(result => result.getAttribute('href') === opener.href);
      if (signal.aborted || !link) return;
      await document.fonts.ready;
      // Both the results and the browser's own history scroll need to settle.
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      if (signal.aborted || initialSequence !== searchSequence || location.href !== opener.page || input.value !== query ||
          (document.activeElement !== document.body && document.activeElement !== link)) return;
      const { top, height } = link.getBoundingClientRect();
      const offset = Math.max(0, Math.min(opener.top, innerHeight - height));
      scrollBy({ top: top - offset, behavior: 'instant' });
      link.focus({ preventScroll: true });
    } finally {
      interaction.abort();
    }
  }, { once: true, signal });
})();
