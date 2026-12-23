#!/usr/bin/env node
/**
 * Fill in full references from the record, never from memory.
 *
 * Give it DOIs, PubMed ids (pmid:12345), PubMed Central ids (PMC12345) or web addresses, and it returns the
 * bibliographic fields from Crossref, PubMed, or the page's own citation tags. With --find it searches PubMed
 * and Crossref for a study known only by its author, year and topic, and prints the candidates with their
 * abstracts: a person (or a checker) then confirms the paper against the lesson's sentence before its DOI goes
 * in. Whatever cannot be resolved is printed as UNRESOLVED, with the reason. It never guesses.
 *
 * Run: node scripts/references-fetch.mjs 10.1371/journal.pone.0112199 pmid:12345 https://... [--abstract]
 *      node scripts/references-fetch.mjs --find "Crowley 2014 circadian adolescence melatonin" [--n 4]
 *      node scripts/references-fetch.mjs --input FILE [--out FILE]   one id per line
 *
 * Answers are cached in .references-cache/ (not in git). At most one request a second.
 */
import { mkdirSync, existsSync, readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const ROOT = process.cwd();
const CACHE = join(ROOT, '.references-cache');
mkdirSync(CACHE, { recursive: true });
const UA = 'Mozilla/5.0 (compatible; reference-check/1.0)';
const GAP = 1100;
let last = 0;

/** One polite request, from the cache when we have it. Returns { status, url, type, body }. */
export async function get(url, { accept = '*/*' } = {}) {
  const file = join(CACHE, `${createHash('sha256').update(url).digest('hex').slice(0, 24)}.json`);
  if (existsSync(file)) return JSON.parse(readFileSync(file, 'utf8'));
  let res;
  for (let tries = 0; tries < 3; tries++) {
    const wait = last + GAP - Date.now();
    if (wait > 0) await new Promise((r) => setTimeout(r, wait));
    last = Date.now();
    try {
      const r = await fetch(url, { headers: { 'User-Agent': UA, Accept: accept }, redirect: 'follow', signal: AbortSignal.timeout(30000) });
      const type = r.headers.get('content-type') ?? '';
      res = { status: r.status, url: r.url, type, body: /text|json|xml|html/.test(type) ? (await r.text()).slice(0, 1500000) : '' };
    } catch (e) { res = { status: 0, url, type: '', body: '', error: String(e.cause?.code ?? e.name) }; }
    if (res.status !== 429 && res.status !== 503 && res.status !== 0) break;
    last = Date.now() + 4000 * (tries + 1);
  }
  if (res.status && res.status !== 429 && res.status < 500) writeFileSync(file, JSON.stringify(res));
  return res;
}

const ENT = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', ndash: '–', mdash: '—', rsquo: '’', lsquo: '‘', rdquo: '”', ldquo: '“' };
export const clean = (s) => String(s ?? '').replace(/‐/g, '-').replace(/<[^>]+>/g, '').replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16))).replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(+d)).replace(/&(\w+);/g, (m, n) => ENT[n] ?? m).replace(/\s+/g, ' ').trim();
const initials = (given) => clean(given).split(/[\s.]+/).filter(Boolean).map((p) => p.split('-').map((x) => x[0]?.toUpperCase() ?? '').join('-')).join('');
const tidyTitle = (t) => clean(t).replace(/^\[(.*)\]\.?$/, '$1').replace(/(?<!\.)\.$/, '');
/* Old records shout: "WATSON JD", "THE CHROMOSOMES IN HEREDITY". Names get their capitals back. A title is put in
   sentence case and marked `check: "title case"`, because only a reader knows that "COLI" follows "Escherichia". */
const quietName = (n) => n.replace(/^[\p{Lu}'’-]{3,}(?=\s|$)/u, (w) => w.toLowerCase().replace(/(^|[-'’])\p{Ll}/gu, (x) => x.toUpperCase()));
const loud = (t) => t.length > 12 && t === t.toUpperCase();
const quietTitle = (t) => (loud(t) ? t.toLowerCase().replace(/^\P{L}*\p{L}/u, (x) => x.toUpperCase()).replace(/\b(dna|rna|atp|udp|iii|ii|iv)\b/g, (x) => x.toUpperCase()) : t);
/* PubMed writes "The Journal of biological chemistry" and "1629-35". */
const titleCase = (t) => t.replace(/(?<=\s)(?!(?:and|of|the|in|for|on|et|de)\b)\p{Ll}/gu, (x) => x.toUpperCase());
const fullPages = (p) => p.replace(/^(\d+)-(\d+)$/, (m, a, b) => (b.length < a.length ? `${a}-${a.slice(0, a.length - b.length)}${b}` : m));
const drop = (o) => Object.fromEntries(Object.entries(o).filter(([, v]) => v !== '' && v != null && !(Array.isArray(v) && !v.length)));

export async function crossref(doi) {
  const r = await get(`https://api.crossref.org/works/${encodeURIComponent(doi)}`);
  if (r.status !== 200) return null;
  const c = fromCrossref(JSON.parse(r.body).message);
  return { ...c, ...(c.authors && { authors: c.authors.map(quietName) }), ...(c.title && loud(c.title) && { title: quietTitle(c.title), check: 'title case' }) };
}
export function fromCrossref(m) {
  const y = (k) => m[k]?.['date-parts']?.[0]?.[0];
  return drop({
    authors: (m.author ?? m.editor ?? []).map((a) => (a.family ? `${clean(a.family)} ${initials(a.given ?? '')}`.trim() : clean(a.name))),
    year: y('published-print') ?? y('issued'), title: tidyTitle(m.title?.[0]) + (m.subtitle?.[0] && !m.title[0].includes(m.subtitle[0]) ? `: ${tidyTitle(m.subtitle[0])}` : ''),
    container: clean(m['container-title']?.[0]), publisher: /book|report|monograph/.test(m.type) ? clean(m.publisher) : '',
    volume: m.volume, issue: m.issue, pages: (m.page ?? m['article-number'])?.replace(/^([\w.]+)-\1$/, '$1'), doi: m.DOI.toLowerCase(), url: `https://doi.org/${m.DOI.toLowerCase()}`,
    kind: /book|monograph/.test(m.type) ? 'book' : /report/.test(m.type) ? 'report' : /dataset/.test(m.type) ? 'dataset' : 'study', from: 'crossref', abstract: clean(m.abstract),
  });
}
const tag = (x, t) => clean(new RegExp(`<${t}\\b[^>]*>([\\s\\S]*?)</${t}>`).exec(x)?.[1]);
export async function pubmed(ids) {
  if (!ids.length) return [];
  const r = await get(`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=${ids.join(',')}`);
  if (r.status !== 200) return [];
  return parsePubmed(r.body);
}
/** PubMed's XML to references. */
export function parsePubmed(xml) {
  return [...xml.matchAll(/<PubmedArticle>[\s\S]*?<\/PubmedArticle>/g)].map(([full]) => {
    const x = full.replace(/<ReferenceList>[\s\S]*?<\/ReferenceList>/g, '');
    const doi = clean(/<ArticleId IdType="doi">([^<]+)/.exec(x)?.[1] ?? /<ELocationID EIdType="doi"[^>]*>([^<]+)/.exec(x)?.[1]).toLowerCase();
    const pmid = tag(x, 'PMID');
    return drop({
      authors: [...x.matchAll(/<Author\b[^>]*>([\s\S]*?)<\/Author>/g)].map(([, a]) => (tag(a, 'LastName') ? `${tag(a, 'LastName')} ${tag(a, 'Initials')}`.trim() : tag(a, 'CollectiveName'))).filter(Boolean).map(quietName),
      year: +(/<PubDate>[\s\S]*?(\d{4})/.exec(x)?.[1] ?? 0) || '', title: quietTitle(tidyTitle(tag(x, 'ArticleTitle'))), container: titleCase(tag(x, 'Title').replace(/\s*[:(=].*$/, '')), volume: tag(x, 'Volume'), issue: tag(x, 'Issue'), pages: fullPages(tag(x, 'MedlinePgn')),
      doi, url: doi ? `https://doi.org/${doi}` : `https://pubmed.ncbi.nlm.nih.gov/${pmid}/`, pmid, kind: 'study', from: 'pubmed',
      abstract: [...x.matchAll(/<AbstractText\b[^>]*>([\s\S]*?)<\/AbstractText>/g)].map((m) => clean(m[1])).join(' '),
    });
  });
}
const attr = (t, a) => clean(new RegExp(`\\b${a}\\s*=\\s*(?:"([^"]*)"|'([^']*)')`, 'i').exec(t)?.slice(1).find((v) => v != null));
/** The page's own bibliographic tags: citation_*, Dublin Core, then og:title and <title>. */
export async function page(url) {
  const r = await get(url, { accept: 'text/html,application/xhtml+xml,*/*' });
  if (r.status !== 200) return { error: r.error ?? `HTTP ${r.status}`, status: r.status };
  const metas = [...r.body.matchAll(/<meta\b[^>]*>/gi)].map(([t]) => [(attr(t, 'name') || attr(t, 'property')).toLowerCase(), attr(t, 'content')]);
  const m = (...ks) => { for (const k of ks) { const h = metas.find(([n, v]) => n === k && v); if (h) return h[1]; } return ''; };
  const doi = m('citation_doi', 'dc.identifier', 'dc.identifier.doi').replace(/^(?:doi:|https?:\/\/(?:dx\.)?doi\.org\/)/i, '');
  const date = m('citation_publication_date', 'citation_date', 'dc.date', 'dc.date.issued', 'article:published_time', 'citation_year');
  return drop({
    authors: metas.filter(([n]) => n === 'citation_author').map(([, v]) => v), year: +(/\b(1[5-9]\d\d|20\d\d)\b/.exec(date)?.[1] ?? 0) || '',
    title: tidyTitle(m('citation_title', 'dc.title', 'og:title') || /<title[^>]*>([\s\S]*?)<\/title>/i.exec(r.body)?.[1]), container: m('citation_journal_title'), publisher: m('citation_publisher', 'dc.publisher', 'og:site_name'),
    volume: m('citation_volume'), issue: m('citation_issue'), pages: [m('citation_firstpage'), m('citation_lastpage')].filter(Boolean).join('-'), doi: /^10\./.test(doi) ? doi.toLowerCase() : '',
    url: r.url, kind: 'web', from: 'page', status: r.status, type: r.type,
    abstract: clean(m('citation_abstract', 'description', 'og:description')),
  });
}

/** Crossref's fields (one style of journal name and page range) with PubMed's id and abstract, when both know the paper. */
async function best(p) {
  const c = p?.doi ? await crossref(p.doi) : null;
  if (!c?.title || !c.authors) return p;
  const better = c.check && !loud(p.title);
  return { ...c, ...(better && { title: p.title, check: undefined }), pmid: p.pmid, abstract: p.abstract || c.abstract };
}

/** Any id to a reference, or { unresolved: reason }. */
export async function resolve(id) {
  id = id.trim();
  const doi = (/^10\.\d{4,9}\/\S+$/.exec(id) ?? /10\.\d{4,9}\/[^\s"'<>]+/.exec(decodeURIComponent(id)))?.[0]?.replace(/[).,;]+$/, '').replace(/\/(?:full|abstract|pdf|epdf|meta)$/, '');
  if (doi) {
    const c = await crossref(doi);
    if (c?.title) return c;
    const r = await get(`https://doi.org/${doi}`);
    return { unresolved: r.status === 404 ? 'the DOI does not exist' : 'the DOI is not in Crossref' };
  }
  const pm = /(?:pmid:?\s*|pubmed\.ncbi\.nlm\.nih\.gov\/|ncbi\.nlm\.nih\.gov\/pubmed\/)(\d+)/i.exec(id)?.[1];
  if (pm) return (await best((await pubmed([pm]))[0])) ?? { unresolved: 'no such PubMed record' };
  const pmc = /PMC(\d+)/i.exec(id)?.[1];
  if (pmc) {
    const r = await get(`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pmc&retmode=json&id=${pmc}`);
    const ids = r.status === 200 ? JSON.parse(r.body).result?.[pmc]?.articleids ?? [] : [];
    const pmid = ids.find((a) => a.idtype === 'pmid')?.value; const d = ids.find((a) => a.idtype === 'doi')?.value;
    if (pmid && pmid !== '0') { const p = await best((await pubmed([pmid]))[0]); if (p) return p; }
    if (d) { const c = await crossref(d); if (c) return c; }
    return { unresolved: 'no such PubMed Central record' };
  }
  if (/^https?:/.test(id)) {
    const p = await page(id);
    if (p.error) return { unresolved: `the page did not open (${p.error})` };
    if (p.doi) { const c = await crossref(p.doi); if (c?.title) return c; }
    return p.title ? p : { unresolved: 'the page gives no title' };
  }
  return { unresolved: 'not a DOI, PubMed id or web address' };
}

/** Candidates for "Surname 2014 topic words": PubMed first (author, year, words), then Crossref. */
export async function find(query, n = 4) {
  const year = /\b(1[5-9]\d\d|20\d\d)\b/.exec(query)?.[1];
  const [author, ...words] = query.replace(/\b(1[5-9]\d\d|20\d\d)\b/, ' ').trim().split(/\s+/);
  const term = [`${author}[Author]`, year && `${year}[dp]`, ...words].filter(Boolean).join(' AND ');
  const s = await get(`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=${n}&sort=relevance&term=${encodeURIComponent(term)}`);
  const hits = s.status === 200 ? await pubmed(JSON.parse(s.body).esearchresult?.idlist ?? []) : [];
  if (hits.length) return hits;
  const span = year ? `&filter=from-pub-date:${year},until-pub-date:${year}` : '';
  const c = await get(`https://api.crossref.org/works?rows=${n}&query.author=${encodeURIComponent(author)}&query.bibliographic=${encodeURIComponent(words.join(' '))}${span}`);
  return c.status === 200 ? JSON.parse(c.body).message.items.map(fromCrossref) : [];
}

if (process.argv[1]?.endsWith('references-fetch.mjs')) {
  const args = process.argv.slice(2);
  const opt = (f) => (args.includes(f) ? args[args.indexOf(f) + 1] : '');
  const show = (r) => { const { abstract, ...rest } = r; return args.includes('--abstract') || opt('--find') ? { ...rest, abstract: (abstract ?? '').slice(0, 900) } : rest; };
  if (opt('--find')) {
    const hits = await find(opt('--find'), +opt('--n') || 4);
    console.log(hits.length ? JSON.stringify(hits.map(show), null, 1) : `UNRESOLVED  ${opt('--find')}: no candidate in PubMed or Crossref`);
  } else {
    const used = new Set(['--input', '--out', '--n'].flatMap((f) => (opt(f) ? [opt(f)] : [])));
    const ids = opt('--input') ? readFileSync(opt('--input'), 'utf8').split('\n').map((l) => l.trim()).filter(Boolean) : args.filter((a) => !a.startsWith('--') && !used.has(a));
    if (!ids.length) { console.log('usage: references-fetch.mjs <DOI|pmid:N|PMCN|URL> ... [--abstract]  |  --find "Surname 2014 topic"  |  --input FILE [--out FILE]'); process.exit(2); }
    const out = [];
    for (const id of ids) { const r = await resolve(id); out.push({ asked: id, ...show(r) }); if (r.unresolved) console.error(`UNRESOLVED  ${id}: ${r.unresolved}`); }
    if (opt('--out')) writeFileSync(opt('--out'), `${JSON.stringify(out, null, 1)}\n`); else console.log(JSON.stringify(out, null, 1));
  }
}
