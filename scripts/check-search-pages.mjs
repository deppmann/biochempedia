/**
 * check-search-pages — what search engines and AI assistants read, in the built site (2027-01-01).
 * Run after a build. Fails when: two film pages share a <title>; the share panel's instructions are back
 * in the page text; the STEMhop organization record is
 * missing; a video sitemap entry lacks a part Google requires or names a page /sitemap.xml does not; a
 * sitemap date is in the future; the IndexNow key file is missing; or IndexNow would send the wrong pages.
 */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { pathsFor, readKey } from './indexnow.mjs';

const read = (p) => readFileSync(`dist/${p}`, 'utf8');
const pageOf = (url) => `${new URL(url).pathname.slice(1)}index.html`;
const problems = [];
const ok = (cond, text) => { if (!cond) problems.push(text); };

const sitemap = read('sitemap.xml');
const entries = [...sitemap.matchAll(/<url><loc>([^<]+)<\/loc>(?:<lastmod>([^<]+)<\/lastmod>)?<\/url>/g)];
const listed = new Set(entries.map((e) => e[1]));
const tomorrow = new Date(Date.now() + 864e5).toISOString().slice(0, 10);
for (const [, loc, day] of entries) if (day) ok(/^\d{4}-\d\d-\d\d$/.test(day) && day <= tomorrow, `${loc}: odd date ${day}`);
const dated = entries.filter((e) => e[2]).length;
ok(dated / entries.length > 0.9, `only ${dated} of ${entries.length} sitemap pages have a date; run scripts/page-dates.mjs`);

const videos = read('video-sitemap.xml').split('<url>').slice(1);
ok(videos.length > 600, `video sitemap has ${videos.length} films`);
const titles = new Map();
for (const v of videos) {
  const loc = /<loc>([^<]+)/.exec(v)?.[1] ?? '';
  for (const tag of ['thumbnail_loc', 'title', 'description', 'content_loc', 'duration', 'publication_date']) ok(new RegExp(`<video:${tag}>[^<]+<`).test(v), `${loc}: no video:${tag}`);
  ok(listed.has(loc), `${loc}: in the video sitemap and not in sitemap.xml`);
  const html = read(pageOf(loc));
  const title = /<title>([^<]+)/.exec(html)?.[1];
  ok(!titles.has(title), `${loc} and ${titles.get(title)} share the title "${title}"`);
  titles.set(title, loc);
}

for (const [, loc] of entries.filter((e) => e[1].includes('/lessons/'))) {
  const html = read(pageOf(loc));
  ok(!/>\s*Point a phone camera/.test(html), `${loc}: the share panel's instructions are in the page text`);
}
const home = read('index.html');
ok(/"@type":"Organization"[^<]*"name":"STEMhop"[^<]*youtube\.com\/@stemhopscience/.test(home), 'home: no STEMhop organization record');
ok(/^Sitemap: .*\/video-sitemap\.xml$/m.test(read('robots.txt')), 'robots.txt does not name the video sitemap');
ok(read(`${readKey()}.txt`) === readKey(), 'the IndexNow key file is not in the build');

assert.deepEqual(pathsFor([
  'src/content/lessons/osmosis/lesson.mdx', 'public/explainers/myelination/explainer.vtt', 'public/explainers/method-voltage-clamp/poster.jpg',
  'src/pages/about.astro', 'src/pages/calendar/index.astro', 'src/pages/lessons/[...slug].astro', 'src/lib/meta.ts', 'README.md',
], { courseOf: () => 'biology', graphs: { before: { a: 1, b: 1 }, after: { a: 1, b: 2, c: 1 } } }), [
  '/about/', '/calendar/', '/courses/biology/', '/ideas/b/', '/ideas/c/', '/lessons/myelination/', '/lessons/osmosis/', '/methods/voltage-clamp/', '/watch/myelination/',
]);

if (problems.length) {
  console.error(`check-search-pages: ${problems.length} problems`);
  for (const p of problems.slice(0, 40)) console.error(`  ${p}`);
  process.exit(1);
}
console.log(`check-search-pages: ${entries.length} pages (${dated} dated), ${videos.length} films, all in order`);
