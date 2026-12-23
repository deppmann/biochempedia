#!/usr/bin/env node
/**
 * Subjects have a home and are found (2026-12-16). Run after `npm run build`.
 *
 * FAILS when:
 *  - a course in the catalog has no `subject`, or its subject has no row in src/data/subjects.ts;
 *  - a subject with a visible course has no page (dist/<key>/index.html), no <loc> in the sitemap,
 *    no line in llms.txt, or no entry in catalog.json (with its courses listed);
 *  - a subject key is also a top-level route folder in src/pages (a subject page would shadow it);
 *  - the header's Subjects menu (on the homepage, a course page and a lesson page) are not exactly the
 *    subjects that have a visible course, in the site's subject order, each pointing at its page;
 *  - the Menu does not carry the same subjects, or the bar or the Menu says "Coming";
 *  - a course page does not link its subject's page from the page body (the "Psychology ladder" label, or the subject name on a course with no ladder);
 *  - on a subject's own page, its bar link is not marked aria-current="page";
 *  - the homepage address /?subject=<key> is redirected by the worker for exactly the subjects with a page: dist/subjects.json lists
 *    those keys and no others, and worker/index.js reads it (a run of the worker itself is in test-host.mjs);
 *  - the per-subject table (src/data/subject-table.mjs, 2026-12-16) is incomplete: every subject with a page needs a row, and
 *    every row needs its line (American spelling), light and dark colours (a hex or a site token, at least 3:1 against the
 *    page), glyph, four depth names, hero ideas (each one on the built homepage's ladder), side hops rule, and, if
 *    given, a lead idea, gap lines and a "beyond" line whose courses exist; a new subject without a colour therefore fails;
 *  - a --subj-<key> colour is defined anywhere but the table's output (SubjectColours.astro, built into every page), or a
 *    subject's hex colour is typed anywhere in src/ or in the built CSS outside it;
 *  - a subject with a page is in no field, or in two (src/data/fields.mjs): past eight subjects the homepage map and the header
 *    menu show fields, so a subject in none would vanish from both.
 */
import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { SUBJECT_LOOKS } from '../src/data/subject-table.mjs';
import { FIELDS } from '../src/data/fields.mjs';

const fails = [];
const ok = (cond, msg) => { if (!cond) fails.push(msg); };
for (const f of ['dist/index.html', 'dist/sitemap.xml', 'dist/llms.txt', 'dist/catalog.json']) {
  if (!existsSync(f)) { console.error(`check-subjects: ${f} not found. Run "npm run build" first.`); process.exit(1); }
}
const read = (f) => readFile(f, 'utf8');
const catalog = JSON.parse(await read('dist/catalog.json'));
const sitemap = await read('dist/sitemap.xml');
const llms = await read('dist/llms.txt');
const table = await read('src/data/subjects.ts');
const tableKeys = [...table.matchAll(/^\s*\{\s*key:\s*'([a-z-]+)'/gm)].map((m) => m[1]);

// Subjects the catalog says have a visible course, in catalog order.
const used = [...new Set(catalog.courses.map((c) => c.subject))];
for (const c of catalog.courses) {
  ok(c.subject, `catalog.json: course ${c.slug} has no subject`);
  ok(tableKeys.includes(c.subject), `course ${c.slug} has subject "${c.subject}", which has no row in src/data/subjects.ts`);
}
const listed = (catalog.subjects ?? []).map((s) => s.key);
ok(JSON.stringify(listed.slice().sort()) === JSON.stringify(used.slice().sort()), `catalog.json subjects [${listed}] are not the subjects of its courses [${used}]`);
for (const key of used) { const n = FIELDS.filter((f) => f.subjects.includes(key)).length; ok(n === 1, `subject ${key} must be in exactly one field in src/data/fields.mjs (it is in ${n})`); }

const routeFolders = new Set((await readdir('src/pages', { withFileTypes: true })).map((e) => e.name.replace(/\.(astro|ts|js|md)$/, '').split('.')[0]).filter((n) => !n.startsWith('[')));
for (const key of used) {
  ok(existsSync(`dist/${key}/index.html`), `subject ${key}: dist/${key}/index.html is missing`);
  ok(new RegExp(`<loc>[^<]*/${key}/</loc>`).test(sitemap), `subject ${key}: not in sitemap.xml`);
  ok(new RegExp(`\\]\\(https?://[^)]*/${key}/\\)`).test(llms), `subject ${key}: no line linking its page in llms.txt`);
  const entry = (catalog.subjects ?? []).find((s) => s.key === key);
  ok(entry && entry.url?.endsWith(`/${key}/`) && entry.name && entry.line, `subject ${key}: catalog.json entry missing or incomplete`);
  const mine = catalog.courses.filter((c) => c.subject === key).map((c) => c.slug).sort();
  ok(entry && JSON.stringify([...entry.courses].sort()) === JSON.stringify(mine), `subject ${key}: catalog.json courses [${entry?.courses}] differ from [${mine}]`);
  ok(!routeFolders.has(key), `subject key "${key}" is also a top-level route in src/pages`);
}
// llms.txt names each course's subject.
ok(/Subject: [A-Z]/.test(llms), 'llms.txt: courses do not name their subject');

// The header, on three kinds of page.
const courseSlug = catalog.courses[0]?.slug;
const lessonSlug = catalog.courses[0]?.units[0]?.lessons[0]?.slug;
const pages = [['/', 'dist/index.html'], [`/courses/${courseSlug}/`, `dist/courses/${courseSlug}/index.html`], [`/lessons/${lessonSlug}/`, `dist/lessons/${lessonSlug}/index.html`]];
for (const key of used) pages.push([`/${key}/`, `dist/${key}/index.html`]);
for (const [url, file] of pages) {
  if (!existsSync(file)) { fails.push(`${url}: ${file} not built`); continue; }
  const html = await read(file);
  const header = html.match(/<header class="site-header"[\s\S]*?<\/header>/)?.[0] ?? '';
  ok(header, `${url}: no site header`);
  const group = header.match(/<div[^>]*data-nav-subjects[^>]*>([\s\S]*?)<\/div>/)?.[1] ?? '';
  const links = [...group.matchAll(/<a\s[^>]*href="([^"]+)"[^>]*>\s*<b[^>]*>([^<]+)<\/b>/g)].map((m) => ({ tag: m[0], href: m[1], name: m[2] }));
  ok(JSON.stringify(links.map((l) => l.href)) === JSON.stringify(used.map((k) => `/${k}/`)), `${url}: the bar's subject links ${JSON.stringify(links.map((l) => l.href))} are not the subjects with a visible course ${JSON.stringify(used.map((k) => `/${k}/`))}`);
  const here = url.replace(/\/$/, '').slice(1);
  for (const l of links) ok(/aria-current="page"/.test(l.tag) === (l.href === url), `${url}: aria-current on the "${l.name}" link is wrong`);
  const barBeforeCourses = header.indexOf('data-nav-subjects') < header.indexOf('href="/courses/"');
  ok(barBeforeCourses, `${url}: the subject links must come before Courses`);
  for (const k of used) ok(new RegExp(`<li[^>]*sitemenu-subject[^>]*>\\s*(?:<span[^>]*>[^<]*</span>\\s*)?<a href="/${k}/"`).test(header), `${url}: the Menu does not list subject ${k}`);
  ok(!/coming/i.test(header), `${url}: the header says "Coming"`);
  void here;
}
// Every built course page links its subject's page from the page body, not only from the header.
for (const c of catalog.courses) {
  const file = `dist/courses/${c.slug}/index.html`;
  if (!existsSync(file)) { fails.push(`course ${c.slug}: ${file} not built`); continue; }
  const main = (await read(file)).match(/<main[^>]*>([\s\S]*)<\/main>/)?.[1] ?? '';
  ok(new RegExp(`<a[^>]*href="/${c.subject}/"`).test(main), `course ${c.slug}: the page does not link its subject page /${c.subject}/`);
}
// The per-subject table: complete, spelled and coloured for every subject with a page, defined once.
{
  const TOKENS = { '--ddp-color-accent': { light: '#2a7b88', dark: '#4fb3c4' } }; // brand/tokens.css and src/styles/tokens.css
  const PAGE = { light: ['#f8f6f2', '#ffffff'], dark: ['#0f1522', '#1a2233'] };
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  const lum = (h) => { const [r, g, b] = rgb(h); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const BRITISH = /\b(behaviour\w*|colour\w*|favour\w*|organis\w+|centre\w*|programme\w*|neighbour\w*|analyse\w*|recognis\w+|licence)\b/i;
  const keys = Object.keys(SUBJECT_LOOKS);
  const isStr = (v) => typeof v === 'string' && v.trim().length > 0;
  for (const key of used) ok(keys.includes(key), `subject ${key} has a page but no row in src/data/subject-table.mjs (no colour, line or ideas: its pill would render empty)`);
  for (const key of keys) ok(tableKeys.includes(key), `subject-table.mjs has a row "${key}" with no subject in src/data/subjects.ts`);
  const home = await read('dist/index.html');
  const hex = [];
  for (const key of keys) {
    const L = SUBJECT_LOOKS[key];
    const bad = (what) => fails.push(`subject-table.mjs "${key}": ${what}`);
    if (!isStr(L.line)) bad('no line'); else if (BRITISH.test(L.line)) bad(`the line "${L.line}" has a British spelling (the site is American)`);
    for (const mode of ['light', 'dark']) {
      const v = L.colour?.[mode];
      if (!isStr(v)) { bad(`no ${mode} colour`); continue; }
      const tok = v.match(/^var\((--[a-z-]+)\)$/)?.[1];
      let h = null;
      if (/^#[0-9a-f]{6}$/i.test(v)) { h = v.toLowerCase(); hex.push(h); }
      else if (tok && TOKENS[tok]) h = TOKENS[tok][mode];
      else { bad(`${mode} colour "${v}" must be a 6-digit hex or a known site token`); continue; }
      for (const page of PAGE[mode]) ok(ratio(h, page) >= 3, `subject-table.mjs "${key}": ${mode} colour ${v} is ${ratio(h, page).toFixed(2)}:1 against ${page} (needs 3:1)`);
    }
    if (!(isStr(L.glyph) && /^<[a-z]/.test(L.glyph.trim()))) bad('no glyph (markup for a 56 x 56 box)');
    if (!(Array.isArray(L.depthNames) && L.depthNames.length === 4 && L.depthNames.every(isStr))) bad('depthNames must be four names');
    if (!(Array.isArray(L.heroIdeas) && L.heroIdeas.length >= 1 && L.heroIdeas.every(isStr))) bad('heroIdeas must list at least one idea');
    else for (const id of L.heroIdeas) {
      ok(existsSync(`dist/ideas/${id}/index.html`), `subject-table.mjs "${key}": hero idea "${id}" has no page /ideas/${id}/`);
      ok(home.includes(`data-hh-idea="${id}"`), `subject-table.mjs "${key}": hero idea "${id}" is not on the built homepage's ladder (it needs three levels in the idea graph)`);
    }
    if (L.leadIdea !== undefined) ok(isStr(L.leadIdea) && existsSync(`dist/ideas/${L.leadIdea}/index.html`), `subject-table.mjs "${key}": lead idea "${L.leadIdea}" has no page`);
    if (!['subject', 'all'].includes(L.sideHops)) bad('sideHops must be "subject" or "all"');
    for (const [stage, line] of Object.entries(L.gaps ?? {})) { if (!isStr(line) || BRITISH.test(line)) bad(`gap line for ${stage} is empty or British`); }
    if (L.beyond) {
      const b = L.beyond;
      if (![b.lead, b.text, b.after].every(isStr) || !Array.isArray(b.links) || !b.links.length) bad('"beyond" needs lead, text, after and links');
      else for (const l of b.links) ok(existsSync(`dist/courses/${l.slug}/index.html`) && isStr(l.name), `subject-table.mjs "${key}": "beyond" links course ${l.slug}, which has no page`);
    }
  }
  // Every subject with a page: its colour reaches the built pages through the table's output, once.
  for (const key of used) {
    const out = home.match(/<style[^>]*data-subject-colours[^>]*>([\s\S]*?)<\/style>/)?.[1] ?? '';
    ok(new RegExp(`--subj-${key}:\\s*\\S`).test(out), `subject ${key}: the table's colour output on the homepage has no --subj-${key}`);
  }
  // No other file defines a subject's colour or repeats its hex.
  const walk = async (dir) => (await Promise.all((await readdir(dir, { withFileTypes: true })).map(async (e) => {
    const f = join(dir, e.name);
    if (e.isDirectory()) return e.name === 'content' ? [] : walk(f);
    return /\.(astro|ts|css|mjs|js)$/.test(e.name) ? [f] : [];
  }))).flat();
  for (const f of await walk('src')) {
    if (f === 'src/data/subject-table.mjs') continue;
    const t = await read(f);
    for (const key of keys) ok(!new RegExp(`--subj-${key}\\s*:`).test(t), `${f}: defines --subj-${key}; subject colours are written only from the table (SubjectColours.astro)`);
    for (const h of hex) ok(!t.toLowerCase().includes(h), `${f}: repeats the subject colour ${h}; read it from the table (var(--subj-<key>))`);
  }
  // The same in the built CSS and in the head styles of the pages checked above (the table's own <style> removed).
  const css = (await readdir('dist/_astro')).filter((n) => n.endsWith('.css'));
  const built = await Promise.all(css.map(async (n) => [`dist/_astro/${n}`, await read(`dist/_astro/${n}`)]));
  for (const [url, file] of pages) if (existsSync(file)) built.push([file, (await read(file)).replace(/<style[^>]*data-subject-colours[^>]*>[\s\S]*?<\/style>/g, '')]);
  for (const [f, t] of built) {
    for (const key of keys) ok(!new RegExp(`--subj-${key}\\s*:`).test(t), `${f}: defines --subj-${key} outside the table's output`);
    for (const h of hex) ok(!t.toLowerCase().includes(h), `${f}: repeats the subject colour ${h} outside the table's output`);
  }
}
// The edge redirect for /?subject=<key> (worker/index.js) reads /subjects.json: exactly the subjects with a page.
{
  const f = 'dist/subjects.json';
  ok(existsSync(f), `${f} is missing (the worker redirects /?subject=<key> only for the subjects listed there)`);
  if (existsSync(f)) {
    const list = JSON.parse(await read(f)).subjects ?? [];
    ok(JSON.stringify(list) === JSON.stringify(used), `${f} lists [${list}], not the subjects with a page [${used}]`);
    for (const key of list) ok(existsSync(`dist/${key}/index.html`), `${f} lists ${key}, which has no page: its redirect would point at a 404`);
  }
  const w = await read('worker/index.js');
  ok(/searchParams\.get\('subject'\)/.test(w) && w.includes('/subjects.json') && /\/\$\{want\}\//.test(w), 'worker/index.js no longer redirects /?subject=<key>');
}
if (fails.length) { console.error(`check-subjects: ${fails.length} problem${fails.length === 1 ? '' : 's'}`); for (const f of fails) console.error('  - ' + f); process.exit(1); }
console.log(`check-subjects: ok (${used.join(', ')}; ${pages.length} pages and ${catalog.courses.length} course pages checked)`);
