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

/* Enhance the native index and navigate to exact matches. */
(() => {
  'use strict';
  const search = globalThis.S2SSearch;
  const resultLinkSelector = '[data-index-row] a[href]:not([data-disclosure-return])';
  function installResultReturn(index, rowsById) {
    const navigation = window.navigation;
    if (!navigation) return;

    let clicked, departure;
    index.addEventListener('click', event => {
      clicked = null;
      const link = event.target.closest?.(resultLinkSelector);
      if (!link || !event.isTrusted || event.defaultPrevented || event.button !== 0 ||
          event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || link.hasAttribute('download') ||
          (link.target && link.target.toLowerCase() !== '_self') || link.origin !== location.origin) return;
      clicked = { link, event };
    });
    navigation.addEventListener('navigate', event => {
      const activation = clicked;
      clicked = null;
      departure = event.destination.sameDocument ? null : { event };
      const link = activation?.link;
      if (!departure || !event.isTrusted || event.navigationType !== 'push' ||
          !link || activation.event.defaultPrevented || event.sourceElement !== link ||
          event.destination.url !== link.href) return;
      departure.result = { page: location.href, href: link.href, row: link.closest('[data-index-row]').dataset.recordId };
    });
    addEventListener('pagehide', () => {
      const leaving = departure;
      departure = null;
      if (!leaving || leaving.event.defaultPrevented || leaving.event.signal.aborted ||
          leaving.event.navigationType === 'traverse') return;
      const { researchIndexReturn, ...state } = history.state || {};
      if (leaving.result?.page === location.href) state.researchIndexReturn = leaving.result;
      if (researchIndexReturn || state.researchIndexReturn) {
        try { history.replaceState(state, ''); } catch {}
      }
    });
    addEventListener('pageshow', event => {
      const { researchIndexReturn: saved, ...state } = history.state || {};
      if (!saved) return;
      const { from, entry } = navigation.activation || {};
      if (saved.page !== location.href || !from || !entry || from.index !== entry.index + 1 ||
          from.url !== saved.href || (saved.destinationKey && saved.destinationKey !== from.key)) {
        if (!saved.destinationKey) {
          try { history.replaceState(state, ''); } catch {}
        }
        return;
      }
      if (!saved.destinationKey) {
        // A subsequent Forward and Back must come from the same history entry.
        try { history.replaceState({ ...state, researchIndexReturn: { ...saved, destinationKey: from.key } }, ''); } catch {}
      }
      if (event.persisted || performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') return;
      const input = new AbortController();
      for (const type of ['keydown', 'pointerdown', 'touchstart', 'wheel', 'pagehide']) {
        addEventListener(type, event => { if (event.isTrusted) input.abort(); },
          { capture: true, passive: true, signal: input.signal });
      }
      requestAnimationFrame(() => {
        if (input.signal.aborted) return;
        input.abort();
        if (document.activeElement !== document.body || navigation.currentEntry?.key !== entry.key ||
            location.href !== saved.page) return;
        const row = rowsById.get(saved.row)?.node;
        const link = row && [...row.querySelectorAll(resultLinkSelector)].find(link => link.href === saved.href);
        if (!link?.getClientRects().length) return;
        link.focus({ preventScroll: true });
        const bounds = link.getBoundingClientRect();
        if (bounds.bottom <= 0 || bounds.top >= innerHeight) {
          link.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'instant' });
        }
      });
    });
  }

  document.querySelectorAll('[data-research-index]').forEach(index => {
    const form = index.querySelector('[data-index-controls]');
    const field = form.elements.q;
    const papers = index.dataset.indexKind === 'papers';
    const controls = Array.from(form.elements).filter(control => control.name);
    const rows = Array.from(index.querySelectorAll('[data-index-row]')).map(node => ({
      node, text: search?.normalize(node.dataset.search) ?? node.dataset.search,
      facets: JSON.parse(node.dataset.filters),
      identifiers: node.dataset.searchIdentifiers && search ? search.identifiers(JSON.parse(node.dataset.searchIdentifiers)) : [],
      id: node.dataset.recordId || node.querySelector('th .r-record-id')?.textContent
    }));
    const byId = new Map(rows.map(row => [row.id, row]));
    const versions = Array.from(index.querySelectorAll('[data-index-versions]')).map(node => ({
      node, parent: byId.get(node.dataset.parentRecord), details: node.querySelector('details'),
      summaryContext: node.querySelector('summary > span'),
      context: node.querySelector('[data-index-context]'), records: rows.filter(row => node.contains(row.node))
    }));
    const initialOpen = new Map(versions.map(group => [group.details, group.details.open]));
    const count = index.querySelector('[data-index-count]');
    const empty = index.querySelector('[data-index-empty]');
    const advanced = form.querySelector('[data-index-advanced]');
    const advancedCount = form.querySelector('[data-index-advanced-count]');
    const advancedControls = controls.filter(control => !['q', 'status'].includes(control.name));
    const exactLookup = papers && rows.some(row => row.identifiers.length);
    const work = index.querySelector('[data-index-work]');
    const workLink = work?.querySelector('a');
    const workTitles = new Set(JSON.parse(index.querySelector('[data-index-work-titles]')?.textContent || '[]')
      .map(title => search?.normalize(title)));
    let destination;
    let filtering = false;
    function advancedActive() { return advancedControls.filter(control => control.value).length; }
    function apply() {
      const query = field.value;
      const identifier = exactLookup && search.identifier(query);
      const words = (search?.normalize(query) ?? query.trim().toLowerCase()).split(/\s+/).filter(Boolean);
      const active = controls.some(control => control.value.trim());
      let matching = 0, works = 0, sourceVersions = 0;
      let exactWork, exactVersion;
      if (active && !filtering) versions.forEach(group => initialOpen.set(group.details, group.details.open));
      rows.forEach(row => {
        const match = (identifier ? row.identifiers.includes(identifier) : words.every(word => row.text.includes(word))) && controls.every(control =>
          control.name === 'q' || !control.value || (control.value === '__not_recorded__'
            ? !(row.facets[control.name] || []).length : (row.facets[control.name] || []).includes(control.value)));
        row.node.hidden = !match;
        if (match) {
          matching += 1;
          if ((row.facets.type || []).includes('paper_version')) {
            sourceVersions += 1;
            if (identifier) exactVersion ??= row.node.querySelector('th a');
          } else {
            works += 1;
            if (identifier) exactWork ??= row.node.querySelector('th a');
          }
        }
      });
      versions.forEach(group => {
        const hasMatch = group.records.some(row => !row.node.hidden);
        group.node.hidden = !hasMatch;
        const parentVisible = Boolean(group.parent && !group.parent.node.hidden);
        group.summaryContext?.classList.toggle('sr-only', parentVisible);
        if (group.context) group.context.hidden = !active || !hasMatch || !group.parent?.node.hidden;
        if (active && hasMatch) group.details.open = true;
        else if (!active && filtering) group.details.open = initialOpen.get(group.details);
      });
      destination = exactWork || exactVersion;
      if (workLink) {
        work.hidden = !search?.isWorkQuery(query, workTitles);
        if (!work.hidden) {
          workLink.href = search.workUrl(query);
          destination = workLink;
        }
      }
      filtering = active;
      count.textContent = papers
        ? (active ? `${matching} of ${rows.length} matching records · ${works} paper works · ${sourceVersions} source versions`
          : `${works} paper works · ${sourceVersions} source versions (${rows.length} records)`)
        : `${matching} of ${rows.length} records shown`;
      if (advancedCount) advancedCount.textContent = `${advancedActive()} active`;
      empty.hidden = matching !== 0;
    }
    function restore() {
      const params = new URL(window.location.href).searchParams;
      controls.forEach(control => { control.value = params.get(control.name) || ''; });
      if (advanced) advanced.open = advancedActive() > 0;
      apply();
    }
    function update(replace) {
      apply();
      const url = new URL(window.location.href);
      controls.forEach(control => {
        if (control.value.trim()) url.searchParams.set(control.name, control.value);
        else url.searchParams.delete(control.name);
      });
      if (url.href !== window.location.href) window.history[replace ? 'replaceState' : 'pushState'](null, '', url);
    }
    form.addEventListener('submit', event => {
      event.preventDefault();
      update(false);
      if (document.activeElement === field && destination) window.location.assign(destination.href);
    });
    form.addEventListener('input', event => { if (event.target.name === 'q') update(true); });
    // A traversal can blur live search before popstate restores the controls.
    // Its delayed change event must not push stale values back over Back.
    form.addEventListener('change', event => { if (event.target.name !== 'q') update(false); });
    form.addEventListener('reset', event => {
      event.preventDefault();
      controls.forEach(control => { control.value = ''; });
      if (advanced) advanced.open = false;
      update(false);
      field.focus();
    });
    window.addEventListener('popstate', restore);
    restore();
    form.hidden = false;
    installResultReturn(index, byId);
  });
})();
