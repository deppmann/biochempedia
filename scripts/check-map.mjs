#!/usr/bin/env node
/**
 * The map guard (reads the built page; run after `npm run build`).
 *
 * /ideas/map/ (src/pages/ideas/map.astro) draws one ladder per subject with every live course on its level,
 * the lesson pairs where two subjects meet, and the ideas taught in more than one subject. This FAILS on:
 *   - a course on the ladders that is not live (hidden, or with no published lesson), or that sits on the
 *     wrong level or under the wrong subject;
 *   - a live course missing from the ladders, or shown there more than once;
 *   - a level or subject missing from the ladders (each level row has one cell per live subject);
 *   - any link on the page to a course, lesson or idea that does not exist;
 *   - visitor text with "node", "graph", "edge" or "Coming", a British spelling, or a test-prep company's name;
 *   - the map missing from the sitemap, llms.txt or catalog.json.
 * It also checks itself: a copy of the page with a made-up course, and one with a course shown twice, must fail.
 *
 * Run: node scripts/check-map.mjs [--file dist/ideas/map/index.html]   (CI, after the build)
 */
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { loadSite, ROOT } from './lesson-links/lib.mjs';

const arg = process.argv.indexOf('--file');
const FILE = arg > 0 ? process.argv[arg + 1] : join(ROOT, 'dist', 'ideas', 'map', 'index.html');
if (!existsSync(FILE)) { console.log(`FAIL  ${FILE} is missing: build the site first (npm run build)`); process.exit(1); }

const site = await loadSite();
const { subjectOf } = await import(join(ROOT, 'src/data/courses.ts'));
const { stageOf } = await import(join(ROOT, 'src/data/stages.ts'));
const graph = JSON.parse(readFileSync(join(ROOT, 'src', 'data', 'topic-graph.json'), 'utf8'));

const withLessons = new Set([...site.lessons.values()].map((l) => l.course));
const live = site.COURSES.filter((c) => withLessons.has(c.slug));
const liveSlugs = new Set(live.map((c) => c.slug));
const liveSubjects = [...new Set(live.map((c) => subjectOf(c)))];
const liveStages = [...new Set(live.map((c) => stageOf(c)))];
const BRITISH = /\b(behaviours?|colours?|neighbours?|flavours?|signalling|labelled|modelling|travelled|centres?|fibres?|favour\w*|organis(?:e|ed|es|ing|ation)\w*|analys(?:e|ed|ing)|programmes?|litres?|haem\w+|oestr\w+|grey)\b/gi;
const TEST_PREP = /\b(kaplan|princeton review|uworld|magoosh|examkrackers|altius|jack westin|khan academy|quizlet|chegg)\b/gi;
const attr = (tag, name) => tag.match(new RegExp(`\\b${name}="([^"]*)"`))?.[1];
const decode = (s) => s.replace(/&amp;/g, '&').replace(/&#39;|&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ');

/** Every problem with one copy of the page. */
function problems(html) {
  const out = [];
  const art = html.match(/<article[^>]*\bdata-map\b[^>]*>([\s\S]*?)<\/article>/)?.[1];
  if (!art) return ['the page has no <article data-map>'];

  // The ladders: one pill per live course, on its level and under its subject.
  const seen = new Map();
  for (const m of art.matchAll(/<a\b[^>]*\bdata-map-course="[^"]*"[^>]*>/g)) {
    const tag = m[0];
    const slug = attr(tag, 'data-map-course');
    seen.set(slug, (seen.get(slug) ?? 0) + 1);
    const c = live.find((x) => x.slug === slug);
    if (!c) { out.push(`the ladders show "${slug}", which is not a live course`); continue; }
    if (attr(tag, 'data-map-stage') !== stageOf(c)) out.push(`${slug} is on the ${attr(tag, 'data-map-stage')} level; it belongs on ${stageOf(c)}`);
    if (attr(tag, 'data-map-subject') !== subjectOf(c)) out.push(`${slug} is under ${attr(tag, 'data-map-subject')}; it belongs under ${subjectOf(c)}`);
    if (attr(tag, 'href') !== `/courses/${slug}/`) out.push(`${slug}'s pill links ${attr(tag, 'href')}, not its course page`);
  }
  for (const c of live) if (!seen.has(c.slug)) out.push(`live course ${c.slug} is missing from the ladders`);
  for (const [slug, n] of seen) if (n > 1) out.push(`${slug} is shown ${n} times on the ladders (once only)`);
  const cells = new Set([...art.matchAll(/\bdata-map-cell="([^"]+)"/g)].map((m) => m[1]));
  for (const st of liveStages) for (const s of liveSubjects) if (!cells.has(`${st}|${s}`)) out.push(`the ladders have no ${s} cell on the ${st} level`);

  // Every link on the page goes somewhere real.
  for (const m of art.matchAll(/\bhref="([^"]+)"/g)) {
    const href = decode(m[1]);
    let x;
    if ((x = href.match(/^\/courses\/([^/?#]+)\/$/))) { if (!liveSlugs.has(x[1])) out.push(`link to course ${x[1]}, which is not live`); }
    else if ((x = href.match(/^\/lessons\/([^/?#]+)\//))) { if (!site.lessons.has(x[1])) out.push(`link to lesson ${x[1]}, which is not live`); }
    else if ((x = href.match(/^\/ideas\/([^/?#]+)\/$/))) { if (x[1] !== 'map' && !graph.concepts[x[1]]) out.push(`link to idea ${x[1]}, which is not in the topic graph`); }
    else if ((x = href.match(/^\/([a-z-]+)\/$/)) && liveSubjects.includes(x[1])) { /* a subject's page */ }
  }
  for (const m of art.matchAll(/\bdata-map-link="([^"]+)"/g)) for (const s of m[1].split(' ')) if (!site.lessons.has(s)) out.push(`a pair where subjects meet names ${s}, which is not a live lesson`);

  // Visitor words: the text a reader sees (scripts, styles, tags and attributes removed).
  const text = decode(art.replace(/<script[\s\S]*?<\/script>/g, ' ').replace(/<style[\s\S]*?<\/style>/g, ' ').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
  // Lesson titles are the lessons' own words (fixed in the lesson, never here), so spelling is checked on the rest.
  const own = decode(art.replace(/<script[\s\S]*?<\/script>/g, ' ').replace(/<style[\s\S]*?<\/style>/g, ' ').replace(/<a\b[^>]*href="\/lessons\/[^"]*"[^>]*>[\s\S]*?<\/a>/g, ' ').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
  const words = text.match(/\b(nodes?|graphs?|edges?|Coming)\b/g);
  if (words) out.push(`site words in visitor text: ${[...new Set(words)].join(', ')}`);
  const brit = own.match(BRITISH);
  if (brit) out.push(`British spelling in visitor text: ${[...new Set(brit)].join(', ')}`);
  const prep = text.match(TEST_PREP);
  if (prep) out.push(`a test-prep company named: ${[...new Set(prep)].join(', ')}`);
  return out;
}

const html = readFileSync(FILE, 'utf8');
const fail = problems(html);

// The map is listed where subject pages are: the sitemap, llms.txt and catalog.json.
if (arg < 0) {
  const dist = join(ROOT, 'dist');
  const read = (f) => (existsSync(join(dist, f)) ? readFileSync(join(dist, f), 'utf8') : '');
  if (!/<loc>[^<]*\/ideas\/map\/<\/loc>/.test(read('sitemap.xml'))) fail.push('the sitemap does not list /ideas/map/');
  if (!read('llms.txt').includes('/ideas/map/')) fail.push('llms.txt does not mention /ideas/map/');
  try { if (!JSON.parse(read('catalog.json') || '{}').map?.endsWith('/ideas/map/')) fail.push('catalog.json has no "map" address'); } catch { fail.push('catalog.json is not valid JSON'); }
}

// The guard guards: a made-up course, and a real course shown twice, must both be caught.
const pill = html.match(/<a\b[^>]*\bdata-map-course="[^"]*"[^>]*>[\s\S]*?<\/a>/)?.[0];
if (!pill) fail.push('self-test: no course pill found to copy');
else {
  const fake = pill.replace(/data-map-course="[^"]*"/, 'data-map-course="no-such-course"');
  if (!problems(html.replace(pill, pill + fake)).some((p) => p.includes('no-such-course'))) fail.push('self-test: a made-up course on the ladders was not caught');
  if (!problems(html.replace(pill, pill + pill)).some((p) => p.includes('times on the ladders'))) fail.push('self-test: a course shown twice was not caught');
  if (!problems(html.replace(pill, '')).some((p) => p.includes('missing from the ladders'))) fail.push('self-test: a missing course was not caught');
}

const n = (html.match(/<a\b[^>]*\bdata-map-course="/g) ?? []).length;
for (const f of fail) console.log(`FAIL  ${f}`);
console.log(`check-map: ${n} course(s) on the ladders for ${live.length} live course(s) in ${liveSubjects.length} subject(s); ${fail.length} failure(s)`);
process.exit(fail.length ? 1 : 0);
