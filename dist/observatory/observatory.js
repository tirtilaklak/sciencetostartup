/* Search, filtering and export run locally. External metadata is always text. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const el = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text != null) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const link = (title, url) => {
    const node = el('a', title);
    node.href = url;
    return node;
  };
  const oa = id => 'https://openalex.org/' + id;
  const fmt = new Intl.DateTimeFormat('en-GB', {day:'numeric', month:'short', year:'numeric', timeZone:'UTC'});
  const pretty = date => fmt.format(new Date(date));
  const day = 86400000;
  const count = (n, label) => n + ' ' + label + (n === 1 ? '' : 's');
  const notice = message => {
    $('obs-notice').hidden = !message;
    $('obs-notice').textContent = message;
  };

  // On a failed snapshot load the plain HTML sections remain accessible by anchor.
  const tabs = [...document.querySelectorAll('.obs-tabs a')];
  function tab() {
    const active = tabs.find(a => a.hash === location.hash) || tabs[0];
    for (const a of tabs) {
      if (a === active) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
      $(a.hash.slice(1)).hidden = a !== active;
    }
  }
  const controls = ['q','area','signal','age','sort'];
  const fields = Object.fromEntries(controls.map(key => [key, $('obs-' + key)]));
  function remember() {
    const url = new URL(location.href);
    for (const [key,input] of Object.entries(fields)) {
      if (!input.value || (key === 'sort' && input.value === 'date')) url.searchParams.delete(key);
      else url.searchParams.set(key, input.value);
    }
    history.replaceState(null, '', url);
  }
  function restore() {
    const params = new URLSearchParams(location.search);
    for (const [key,input] of Object.entries(fields)) {
      const value = params.get(key) || '';
      input.value = !input.options || [...input.options].some(o => o.value === value) ? value : input.options[0].value;
    }
  }

  const chunk = 12;
  let limit = chunk, matches = [], entries = [], feed;
  function record({p, why, label}) {
    const row = el('details');
    row.dataset.work = p.id;
    const head = el('summary');
    const side = el('span');
    side.append(el('span', label, 'obs-match'), el('time', pretty(p.date)));
    const title = el('span');
    const authors = p.authors.join(', ') + (p.authorCount > p.authors.length ? ' et al.' : '');
    title.append(el('span', p.title, 'paper-name'), el('span', authors || p.type, 'obs-authors'));
    const meta = el('span', null, 'meta');
    const files = [p.pdf && 'PDF', p.code && 'GitHub', p.data && 'Data'].filter(Boolean);
    meta.append(el('b', files.join(' · ') || 'Record only'), count(p.citations, 'citation'));
    head.append(side, title, meta);
    const panel = el('div', null, 'obs-detail');
    panel.append(el('p', why.join(' ')));
    const links = el('div', null, 'obs-facts');
    for (const [label,url] of [['OpenAlex',oa(p.id)],['DOI',p.doi],['Read PDF',p.pdf],
                                ['GitHub',p.code],['Dataset',p.data]]) {
      if (url) links.append(link(label,url));
    }
    for (const id of p.cites) {
      const source = feed.sources.find(s => s.id === id);
      links.append(link(source ? source.name : 'Cited study', oa(id)));
    }
    panel.append(links);
    if (p.code || p.data) panel.append(el('small', 'Check the linked files and license before reuse.'));
    row.append(head, panel);
    return row;
  }
  function draw() {
    const {q,area,signal,age,sort} = fields;
    let terms = q.value.toLowerCase().trim().split(/\s+/);
    const until = Date.parse(feed.date);
    const ok = ({p,areas,search}) => {
      if (area.value && !areas.some(s => s.id === area.value)) return false;
      if (age.value && until - Date.parse(p.date) >= Number(age.value) * day) return false;
      if (signal.value === 'material' && !p.code && !p.data) return false;
      if (signal.value === 'citation' && !p.cites.length) return false;
      if (['code','data','pdf'].includes(signal.value) && !p[signal.value]) return false;
      return terms.every(word => search.includes(word));
    };
    const score = p => sort.value === 'cites' ? p.citations :
      sort.value === 'material' ? Number(Boolean(p.data)) + Number(Boolean(p.code)) : 0;
    matches = entries.filter(ok).sort((a,b) => score(b.p) - score(a.p) || b.p.date.localeCompare(a.p.date));
    $('obs-total').textContent = matches.length + ' of ' + entries.length + ' works';
    $('obs-reset').hidden = !(q.value || area.value || signal.value || age.value || sort.value !== 'date');
    $('obs-save').disabled = !matches.length;
    $('obs-list').replaceChildren(...matches.slice(0,limit).map(record));
    if (!matches.length) $('obs-list').append(el('p', 'No matches. Try a shorter search or clear the filters.'));
    $('obs-more').hidden = matches.length <= limit;
  }
  function download() {
    const rows = [['Snapshot UTC','Work','Type','Publication date','Authors shown','Citation count','OpenAlex','DOI','PDF','GitHub lead','Dataset lead','Why included']];
    for (const {p,why} of matches) rows.push([feed.date,p.title,p.type,p.date,p.authors.join(' | '),p.citations,
      oa(p.id),p.doi,p.pdf,p.code,p.data,why.join(' ')]);
    function cell(v) {
      let value = String(v ?? '');
      if (/^\s*[=+@-]/.test(value)) value = "'" + value;
      return '"' + value.replaceAll('"','""') + '"';
    }
    const csv = rows.map(row => row.map(cell).join(',')).join('\r\n') + '\r\n';
    const url = URL.createObjectURL(new Blob(['\uFEFF',csv], {type:'text/csv;charset=utf-8'}));
    const a = link('CSV',url);
    a.download = 'sciencetostartup-' + feed.date + '.csv';
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
  }
  function check(data, baseline) {
    const must = v => { if (!v) throw new Error('Incomplete observatory data'); };
    const validDay = s => typeof s === 'string' && /^\d{4}-\d\d-\d\d$/.test(s) &&
      Number.isFinite(Date.parse(s)) && new Date(s).toISOString().slice(0,10) === s;
    const integer = n => Number.isSafeInteger(n) && n >= 0;
    const text = value => typeof value === 'string' && value.trim().length > 0;
    const safe = (value, hosts) => {
      if (value === null) return;
      must(text(value));
      const u = new URL(value);
      must(u.protocol === 'https:' && !u.username && !u.password && !u.port && hosts.includes(u.hostname));
    };
    const wid = id => text(id) && /^W[0-9]+$/.test(id);
    must(validDay(data.date) && data.date <= new Date(Date.now()).toISOString().slice(0,10));
    must(['studies','papers','sources','queries'].every(k => Array.isArray(data[k])));
    must(data.studies.length === 8 && data.papers.length > 0 && data.papers.length <= 320);
    must(data.sources.length && data.sources.every(s => wid(s.id) && text(s.name) && integer(s.citations)));
    if (baseline) {
      // Keep the reviewed study identities and benchmark mapping fixed across refreshes.
      const same = (a,b,keys) => a.length === b.length && a.every((row,i) =>
        keys.every(k => JSON.stringify(row[k]) === JSON.stringify(b[i][k])));
      must(data.date >= baseline.date);
      must(same(data.sources,baseline.sources,['id','name','title','doi']));
      must(same(data.studies,baseline.studies,
        ['id','title','topic','benchmark','sources','searchKeys','doi','date','url','data','code','review']));
      must(data.studies.every((s,i) => !baseline.studies[i].openalex || s.openalex === baseline.studies[i].openalex));
    }
    must(data.queries.length && data.queries.length <= 64);
    for (const q of data.queries) {
      must(text(q.id) && text(q.url) && text(q.label) && integer(q.total) && integer(q.returned));
      must(['lookup','citation','review','search'].includes(q.kind) && integer(q.limit) && q.limit <= 100 &&
        q.returned === Math.min(q.limit,q.total));
      safe(q.url, ['api.openalex.org']);
      const url = new URL(q.url);
      must(url.pathname === (q.kind === 'review' ? '/links' : '/works') && url.searchParams.has('filter'));
    }
    for (const s of data.studies) {
      must(s.benchmark && s.sources.length && Array.isArray(s.searchKeys));
      must(s.openalex === null ? s.citations === null : wid(s.openalex) && integer(s.citations));
      must(Array.isArray(s.reviewedSources) && Array.isArray(s.citedSources));
      must([...document.querySelectorAll('[data-study]')].some(node => node.dataset.study === s.id));
    }
    must(new Set(data.studies.map(s => s.id)).size === 8);
    const targets = new Set([...data.sources.map(s => s.id), ...data.studies.map(s => s.openalex).filter(Boolean)]);
    const searches = new Set(data.queries.filter(q => q.kind === 'search').map(q => q.id));
    const queryIds = new Set(data.queries.map(q => q.id));
    must(queryIds.size === data.queries.length && queryIds.has('studies') && queryIds.has('sources'));
    must([...targets].every(k => queryIds.has(k)) && searches.size === 6);
    for (const study of data.studies) {
      must(study.searchKeys.every(k => searches.has(k)) && study.sources.every(k => targets.has(k)));
      must([...study.reviewedSources,...study.citedSources].every(k => study.sources.includes(k)));
      if (study.openalex) must(queryIds.has('review-' + study.openalex));
    }
    const ids = new Set(targets);
    const dois = new Set([...data.studies,...data.sources].map(s => s.doi.toLowerCase()));
    for (const p of data.papers) {
      must(wid(p.id) && !ids.has(p.id) && typeof p.title === 'string' && p.title.length > 0);
      ids.add(p.id);
      must(validDay(p.date) && p.date <= data.date && integer(p.citations) && text(p.type));
      must(Array.isArray(p.authors) && Array.isArray(p.cites) && Array.isArray(p.searches));
      must(p.cites.every(id => targets.has(id)) && p.searches.every(id => searches.has(id)));
      must((p.cites.length || p.searches.length) && p.authors.every(a => typeof a === 'string'));
      must(integer(p.authorCount) && p.authorCount >= p.authors.length && p.authors.length <= 3);
      safe(p.pdf,['arxiv.org','zenodo.org','openreview.net','aclanthology.org']);
      safe(p.code,['github.com']);
      safe(p.data,['huggingface.co','doi.org']);
      safe(p.doi,['doi.org']);
      if (p.doi) {
        must(/^https:\/\/doi\.org\/10\.\d{4,9}\/[a-zA-Z0-9./_():;-]+$/.test(p.doi) && !dois.has(p.doi.toLowerCase()));
        dois.add(p.doi.toLowerCase());
      }
      if (p.code) must(/^https:\/\/github\.com\/[\w-]+\/[\w-][\w.-]*$/.test(p.code));
      if (p.data) must((p.type === 'dataset' && p.data === p.doi) ||
        /^https:\/\/huggingface\.co\/datasets\/[\w-]+\/[\w-][\w.-]*$/.test(p.data));
    }
    return data;
  }

  function display(data,label,url) {
    const opened = new Set([...$('obs-list').querySelectorAll('details[open]')].map(r => r.dataset.work));
    const active = document.activeElement.closest('#obs-list details')?.dataset.work;
    const source = new Map(data.sources.map(s => [s.id,s.name]));
    for (const s of data.studies) if (s.openalex) source.set(s.openalex, s.title);
    const queries = new Map(data.queries.map(q => [q.id,q.label]));
    const rows = data.papers.map(p => {
      const areas = data.studies.filter(s => s.sources.some(id => p.cites.includes(id)) || p.cites.includes(s.openalex)
        || s.searchKeys.some(k => p.searches.includes(k)));
      if (!areas.length) throw new Error('Missing research area');
      const why = [...p.cites.map(k => 'Cites ' + source.get(k) + '.'),
                   ...p.searches.map(k => 'Matched the “' + queries.get(k) + '” title search.')];
      const search = [p.title,p.doi,p.id,...p.authors,...why,...areas.flatMap(s => [s.benchmark,s.topic])].join(' ').toLowerCase();
      const label = p.cites.length ? source.get(p.cites[0]) : queries.get(p.searches[0]);
      return {p,areas,why,search,label};
    });
    feed = data;
    entries = rows;
    $('obs-date').textContent = 'OpenAlex · ' + label + ' · ' + pretty(data.date) + ' UTC';
    const json = $('obs-json');
    if (json.href.startsWith('blob:')) URL.revokeObjectURL(json.href);
    json.href = url || URL.createObjectURL(new Blob([JSON.stringify(data)], {type:'application/json'}));
    json.download = 'observatory-' + data.date + '.json';
    const metrics = [['works',rows.length],['PDF links',rows.filter(r => r.p.pdf).length],
      ['code or data links',rows.filter(r => r.p.code || r.p.data).length]];
    $('metrics').replaceChildren(...metrics.map(([label,n]) => {
      const span = el('span'); span.append(el('strong',String(n)), ' ' + label); return span;
    }));
    fields.area.length = 1;
    for (const s of data.studies) {
      const num = rows.filter(row => row.areas.includes(s)).length;
      fields.area.add(new Option(s.topic + ' · ' + num,s.id));
      const card = [...document.querySelectorAll('[data-study]')].find(node => node.dataset.study === s.id);
      const line = card.querySelector('.study-meta');
      line.replaceChildren();
      if (s.openalex) {
        line.append(link('OpenAlex',oa(s.openalex)), ' · ' + count(s.citations,'citation'));
        if (s.citedSources.length) line.append(' · Cites ' + s.citedSources.map(k => source.get(k)).join(', '));
        if (!s.reviewedSources.length) line.append(' · No review link to a tracked source yet');
        if (s.reviewedSources.length) line.append(' · Reviews ' + s.reviewedSources.map(k => source.get(k)).join(', '));
      } else line.append('No OpenAlex match for this DOI');
      if (num) {
        const row = el('div');
        const explore = link('Explore related works (' + num + ')','?area=' + encodeURIComponent(s.id) + '#papers');
        explore.addEventListener('click', event => {
          if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
          event.preventDefault();
          history.pushState(null, '', explore.href);
          limit = chunk;
          restore(); draw(); tab();
          fields.q.focus();
        });
        row.append(explore);
        line.append(row);
      }
    }
    const list = $('obs-sources').querySelector('ul');
    list.replaceChildren();
    for (const q of data.queries) {
      const item = el('li');
      item.append(link(q.label,q.url),' · ' + q.returned + ' of ' + q.total + ' returned');
      list.append(item);
    }
    $('obs-sources').hidden = false;
    $('obs-refresh').hidden = false;
    restore();
    draw();
    for (const row of $('obs-list').querySelectorAll('details')) {
      row.open = opened.has(row.dataset.work);
      if (active === row.dataset.work) row.querySelector('summary').focus({preventScroll:true});
    }
    $('obs-app').hidden = false;
    $('starter').hidden = true;
    tab();
    notice(Date.now() - Date.parse(data.date) >= 3 * day ? 'This snapshot is more than two days old. Check the query links for newer records.' : '');
  }
  async function load(url,baseline) {
    const response = await fetch(url, {credentials:'omit',referrerPolicy:'no-referrer',redirect:'error',signal:AbortSignal.timeout(5000)});
    if (!response.ok) throw new Error('Snapshot unavailable');
    const reader = response.body.getReader();
    const decoder = new TextDecoder('utf-8',{fatal:true});
    let bytes = 0, raw = '';
    while (true) {
      const {done,value} = await reader.read();
      if (done) break;
      bytes += value.byteLength;
      if (bytes > 2000000) {
        reader.cancel();
        throw new Error('Oversized snapshot');
      }
      raw += decoder.decode(value,{stream:true});
    }
    raw += decoder.decode();
    return check(JSON.parse(raw),baseline);
  }
  function setup() {
    addEventListener('hashchange',tab);
    addEventListener('popstate',() => { restore(); draw(); tab(); });
    for (const a of tabs) a.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (location.hash !== a.hash) history.pushState(null, '', a.hash);
      tab();
    });
    for (const field of Object.values(fields)) field.addEventListener(field === fields.q ? 'input' : 'change',
      () => { limit = chunk; remember(); draw(); });
    $('obs-save').onclick = download;
    $('obs-file').onchange = async event => {
      const input = event.currentTarget, file = input.files[0];
      if (!file) return;
      const status = $('obs-file-status');
      try {
        if (file.size > 2000000) throw new Error();
        const data = check(JSON.parse(await file.text()),feed);
        display(data,'Local file');
        status.textContent = 'Loaded ' + data.papers.length + ' works from ' + pretty(data.date) + ' UTC.';
        notice('Viewing a local file. Reload to check the daily feed again.');
      } catch {
        status.textContent = 'Choose a valid observatory JSON file dated ' + pretty(feed.date) + ' or later.';
      } finally {
        input.value = '';
      }
    };
    $('obs-reset').onclick = () => {
      for (const field of Object.values(fields)) field.value = field === fields.sort ? 'date' : '';
      limit = chunk; remember(); draw(); fields.q.focus();
    };
    $('obs-more').onclick = () => {
      const start = limit;
      limit += chunk;
      for (const row of matches.slice(start,limit)) $('obs-list').append(record(row));
      $('obs-more').hidden = matches.length <= limit;
      $('obs-list').children[start].querySelector('summary').focus({preventScroll:true});
    };
  }
  const snapshot = '/observatory/feed.json';
  const daily = 'https://raw.githubusercontent.com/tirtilaklak/sciencetostartup/observatory-data/feed.json';
  async function start() {
    const baseline = await load(snapshot);
    display(baseline,'Site snapshot',snapshot);
    setup();
    try {
      const update = await load(daily,baseline);
      // Never replace a file the reader opened while the daily check was pending.
      if (feed === baseline) display(update,'Daily feed');
    } catch {
      if (feed === baseline) notice('The daily update was unavailable or did not pass checks. Showing the site snapshot from ' +
        pretty(baseline.date) + ' UTC.');
    }
  }
  start().catch(() => notice('The interactive list could not load. The links below still work.'));
})();
