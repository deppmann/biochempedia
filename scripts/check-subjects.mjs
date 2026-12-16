#!/usr/bin/env node
/**
 * Subjects have a home and are found (2026-12-16). Run after `npm run build`.
 *
 * FAILS when:
 *  - a course in the catalog has no `subject`, or its subject has no row in src/data/subjects.ts;
 *  - a subject with a visible course has no page (dist/<key>/index.html), no <loc> in the sitemap,
 *    no line in llms.txt, or no entry in catalog.json (with its courses listed);
 *  - a subject key is also a top-level route folder in src/pages (a subject page would shadow it);
 *  - the header's subject links (on the homepage, a course page and a lesson page) are not exactly the
 *    subjects that have a visible course, in the site's subject order, each pointing at its page;
 *  - the Menu does not carry the same subjects, or the bar or the Menu says "Coming";
 *  - a course page does not link its subject's page from the page body (the "Psychology ladder" label, or the subject name on a course with no ladder);
 *  - on a subject's own page, its bar link is not marked aria-current="page";
 *  - the homepage address /?subject=<key> is redirected by the worker for exactly the subjects with a page: dist/subjects.json lists
 *    those keys and no others, and worker/index.js reads it (a run of the worker itself is in test-host.mjs);
 *  - there are more than three subjects (the bar has room for three; a fourth needs the "Subjects" menu
 *    designed first, so this fails loudly rather than letting the bar wrap or overflow).
 */
import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';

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
ok(used.length <= 3, `${used.length} subjects have a visible course; the bar has room for three. Design the "Subjects" menu (SITE_FLOW_PLAN A) before adding a fourth.`);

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
  const links = [...group.matchAll(/<a\s[^>]*href="([^"]+)"[^>]*>([^<]+)<\/a>/g)].map((m) => ({ tag: m[0], href: m[1], name: m[2] }));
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
