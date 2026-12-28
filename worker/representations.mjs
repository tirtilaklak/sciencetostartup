// Serve document representations from the same immutable Workers asset collection.
const markdownReaders = /\b(?:Claude-User|Perplexity-User|ChatGPT-User)\b/i;
const htmlType = 'text/html; charset=utf-8';
const markdownType = 'text/markdown; charset=utf-8';

function acceptRanges(header) {
  return (header || '*/*').toLowerCase().split(',').map((part, index) => {
    const [type, ...parameters] = part.trim().split(';').map(value => value.trim());
    const weight = parameters.find(parameter => /^q\s*=/.test(parameter));
    const raw = weight?.slice(weight.indexOf('=') + 1).trim();
    const quality = raw === undefined ? 1 : /^(?:0(?:\.\d{0,3})?|1(?:\.0{0,3})?)$/.test(raw) ? Number(raw) : 0;
    return { type, quality, index };
  });
}

function preference(ranges, subtype) {
  for (const [specificity, type] of [[2, 'text/' + subtype], [1, 'text/*'], [0, '*/*']]) {
    const matching = ranges.filter(range => range.type === type);
    if (matching.length) {
      const best = matching.reduce((a, b) => a.quality >= b.quality ? a : b);
      return { ...best, specificity };
    }
  }
  return { quality: 0, specificity: -1 };
}

export function prefersMarkdown(request) {
  const ranges = acceptRanges(request.headers.get('Accept'));
  const md = preference(ranges, 'markdown');
  const html = preference(ranges, 'html');
  if (!md.quality) return false;
  if (md.quality !== html.quality) return md.quality > html.quality;
  if (md.specificity !== html.specificity) return md.specificity > html.specificity;
  if (md.specificity === 2) return md.index < html.index;
  return markdownReaders.test(request.headers.get('User-Agent') || '');
}

function markdownPath(pathname) {
  let path = pathname.replace(/\/index\.html$|\.html$|\/$/, '') || '/index';
  // Edition directories are frozen. Their reader copies live outside the archive.
  if (path.startsWith('/research/editions/')) path = '/markdown' + path;
  return path + '.md';
}

// Preserve published URLs from the original research handlers. Data and
// page content come from ASSETS, just like the rest of the guide.
const study = '/research/when-the-pass-count-holds/';
const incident = '/research/sre-incident-diagnosis/';
const rsi = '/research/recursive-self-improvement/';
const aliases = new Map();
const researchLinks = new Map();
for (const page of ['/research/', study, study + 'data/', study + 'demo/', incident, incident + 'demo/', rsi, rsi + 'demo/']) {
  if (page !== '/research/') aliases.set(page.slice(0, -1), page);
  aliases.set(page + 'index.html', page);
  const twin = markdownPath(page);
  const canonical = '<https://sciencetostartup.com' + page + '>; rel="canonical"';
  researchLinks.set(page, canonical + ', <https://sciencetostartup.com' + twin + '>; rel="alternate"; type="text/markdown"');
  researchLinks.set(twin, canonical);
}

const mediaTypes = new Map([
  ['pdf', 'application/pdf'], ['zip', 'application/zip'], ['bib', 'application/x-bibtex'],
  ['jsonld', 'application/ld+json'], ['json', 'application/json'], ['csv', 'text/csv; charset=utf-8'],
  ...['cff', 'LICENSE', 'py', 'sha256'].map(key => [key, 'text/plain; charset=utf-8']),
]);

function asDownload(path, response) {
  if ((!path.startsWith(study) && !path.startsWith(incident) && !path.startsWith(rsi)) || (!response.ok && response.status !== 304)) return response;
  const name = path.slice(path.lastIndexOf('/') + 1);
  const type = mediaTypes.get(name.split('.').pop());
  if (!type || !/^[a-zA-Z0-9_.-]+$/.test(name)) return response;
  const headers = new Headers(response.headers);
  headers.set('Content-Type', type);
  // Match the site-wide CSV rule in web/_headers, including versioned tables.
  headers.set('Cache-Control', name.endsWith('.csv') ? 'public, max-age=3600' : 'public, max-age=0, must-revalidate');
  if (path === study + 'paper.pdf') {
    headers.set('Content-Disposition', 'inline; filename="When-the-Pass-Count-Holds.pdf"');
  } else if (path === rsi + 'paper.pdf') {
    headers.set('Content-Disposition', 'inline; filename="What-the-First-Attempt-Decides-in-RSIBench.pdf"');
  } else if (path === incident + 'paper.pdf') {
    headers.set('Content-Disposition', 'inline; filename="What-a-Mitigation-Pass-Tells-Us-About-Diagnosis.pdf"');
  } else if (/\.(zip|csv|bib|py|sha256)$/.test(name)) {
    headers.set('Content-Disposition', 'attachment; filename="' + name + '"');
  }
  return new Response(response.body, { status: response.status, headers });
}

function immutableAssetRequest(request, pathname, { inspect = false, unconditional = inspect } = {}) {
  const url = new URL(request.url);
  url.pathname = pathname;
  const headers = new Headers(request.headers);
  if (unconditional) {
    for (const key of ['If-None-Match', 'If-Modified-Since', 'If-Match', 'If-Unmodified-Since', 'Range', 'If-Range']) headers.delete(key);
  }
  return new Request(url, { method: inspect ? 'HEAD' : request.method, headers, redirect: 'manual' });
}

function asDocument(response, { contentType, status = response.status, head = false, negotiated = true, documentHeaders, path } = {}) {
  const headers = new Headers(response.headers);
  if (contentType) headers.set('Content-Type', contentType);
  // Policies and discovery links attached to the document URL apply to its
  // representations. Length, type and validators belong to the selected asset.
  for (const name of ['Link', 'X-Robots-Tag']) {
    const value = documentHeaders?.get(name);
    if (value && value !== headers.get(name)) headers.append(name, value);
  }
  if (researchLinks.has(path) && ((status >= 200 && status < 300) || status === 304)) {
    headers.append('Link', researchLinks.get(path));
  }
  if (negotiated) {
    const vary = new Set((headers.get('Vary') || '').split(',').map(v => v.trim().toLowerCase()).filter(Boolean));
    if (!vary.has('*')) {
      vary.add('accept'); vary.add('user-agent');
      headers.set('Vary', [...vary].join(', '));
    }
    // A shared cache must never reuse one reader's representation for another.
    headers.set('Cache-Control', 'private, no-cache');
  }
  if (status === 404) {
    headers.set('X-Robots-Tag', 'noindex');
    headers.delete('ETag');
  }
  return new Response(head || [204, 205, 304].includes(status) ? null : response.body, { status, headers });
}

export default {
  async fetch(request, env) {
    if (!['GET', 'HEAD'].includes(request.method)) return env.ASSETS.fetch(request);
    const url = new URL(request.url);
    const path = url.pathname;
    if (aliases.has(path)) {
      url.pathname = aliases.get(path);
      // The SRE release already uses permanent, method-preserving redirects.
      return Response.redirect(url.href, url.pathname.startsWith(incident) ? 308 : 301);
    }
    if (path.endsWith('.md')) {
      let raw = await env.ASSETS.fetch(request);
      if (raw.status === 404 && path.startsWith('/research/editions/')) {
        raw = await env.ASSETS.fetch(immutableAssetRequest(request, '/markdown' + path));
      }
      if (raw.ok || raw.status === 304) return asDocument(raw, { path, contentType: markdownType, negotiated: false, head: request.method === 'HEAD' });
      if (raw.status !== 404) return raw;
      // Static asset header globs also match a missing .md path. Its fallback body is HTML.
      if (!prefersMarkdown(request)) return asDocument(raw, { contentType: htmlType, head: request.method === 'HEAD' });
      const error = await env.ASSETS.fetch(immutableAssetRequest(request, '/404.md', { unconditional: true }));
      return error.ok ? asDocument(error, { contentType: markdownType, status: 404, head: request.method === 'HEAD' }) : asDocument(raw, { contentType: htmlType, head: request.method === 'HEAD' });
    }
    const markdown = prefersMarkdown(request);
    const base = await env.ASSETS.fetch(markdown ? immutableAssetRequest(request, path, { inspect: true }) : request);
    if (base.status >= 300 && base.status < 400 && base.status !== 304) return base;
    // A conditional response may omit Content-Type. Inspect the original asset
    // in that case so data downloads retain the same cache policy as their 200.
    const metadata = base.status === 304 && !base.headers.has('Content-Type')
      ? await env.ASSETS.fetch(immutableAssetRequest(request, path, { inspect: true })) : base;
    const html = /^text\/html\b/i.test(metadata.headers.get('Content-Type') || '');
    if (base.status === 304) return html ? asDocument(base, { path }) : asDownload(path, base);
    if (!html || (!base.ok && base.status !== 404)) {
      return asDownload(path, markdown ? await env.ASSETS.fetch(request) : base);
    }
    if (markdown) {
      const missing = base.status === 404;
      const sibling = await env.ASSETS.fetch(immutableAssetRequest(request, missing ? '/404.md' : markdownPath(path), { unconditional: missing }));
      if (sibling.ok || (!missing && sibling.status === 304)) {
        return asDocument(sibling, { path: markdownPath(path), contentType: markdownType, status: missing ? 404 : sibling.status, head: request.method === 'HEAD', documentHeaders: base.headers });
      }
      return asDocument(await env.ASSETS.fetch(request), { path, head: request.method === 'HEAD' });
    }
    return asDocument(base, { path, head: request.method === 'HEAD' });
  }
};
