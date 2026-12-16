#!/usr/bin/env node
/**
 * Cross-subject links guard (source-level; reads the built pages too when dist/ is there).
 *
 * src/data/cross-links.json lists, for a lesson, at most `cap` lessons in another subject lane (biology,
 * neuroscience, psychology: laneOf() in src/data/courses.ts) that teach the same idea ("same") or an idea
 * right next door ("near"). Each link names the section heading in both lessons that teaches the idea, so
 * every one can be read again by hand. This FAILS on:
 *   - a lesson that is not live (drafted, in a hidden course, renamed or removed), on either end;
 *   - a link to itself, two links to one lesson, or more links out of one lesson than the cap;
 *   - two lessons in the same lane (then they are steps on one ladder, which the hop sentence already
 *     shows), an ages 5-10 guide on either end, or two lessons more than two bands apart
 *     (ages 5-10, grade 7, high school, college, graduate);
 *   - a heading (`at` in this lesson, `there` in the other) that is not one of the lesson's section headings
 *     (fix the id in cross-links.json after a rewrite; never change the lesson for it);
 *   - an `idea` that is not in src/data/topic-graph.json;
 *   - a "same" link the other lesson does not list back with the headings swapped;
 *   - a "near" link without a plain-words `name`, or a "same" link with one; a name that is too long, ends in
 *     a full stop, uses site words ("node", "graph", "lane", "rung", "concept"), a product name, or a British
 *     spelling (the page is in American English).
 *
 * Run: node scripts/check-cross-links.mjs [--file other.json]   (also run by CI on every push, after the build)
 */
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { loadSite, ROOT, BRANDS } from './lesson-links/lib.mjs';
import { headingIds } from '../src/lib/topic-graph-core.mjs';

const fileArg = process.argv.indexOf('--file');
const FILE = fileArg > 0 ? process.argv[fileArg + 1] : join(ROOT, 'src', 'data', 'cross-links.json');
const GRAPH = join(ROOT, 'src', 'data', 'topic-graph.json');
if (!existsSync(FILE)) { console.log('check-cross-links: no src/data/cross-links.json, nothing to check'); process.exit(0); }

const fail = [];
let data;
try { data = JSON.parse(readFileSync(FILE, 'utf8')); } catch (e) { console.log(`FAIL  src/data/cross-links.json is not valid JSON: ${e.message}`); process.exit(1); }
if (data.version !== 1) fail.push(`version is ${data.version}, expected 1`);
if (!/^\d{4}-\d{2}-\d{2}$/.test(data.updated ?? '')) fail.push('header has no updated date');
if (typeof data.about !== 'string' || !data.about) fail.push('header has no about text');
const cap = data.cap;
if (!Number.isInteger(cap) || cap < 1 || cap > 3) fail.push(`cap is ${cap}; the plan allows at most 3 links out of a lesson`);

const site = await loadSite();
const { laneOf } = await import(join(ROOT, 'src/data/courses.ts'));
const graph = JSON.parse(readFileSync(GRAPH, 'utf8'));
const BAND = { 'ages-5-10': 0, 'grade-7': 1, 'high-school': 2, 'starting-college': 3, 'college-core': 3, 'college-further': 3, graduate: 4 };
const laneBy = new Map(site.COURSES.map((c) => [c.slug, laneOf(c)]));

// Section headings: from the lesson source, and also from the built page when there is one, so a link is
// checked against what readers get (the same rule check-topic-graph.mjs uses).
const dist = join(ROOT, 'dist', 'lessons');
const haveDist = existsSync(dist) && !process.argv.includes('--no-dist');
const heads = new Map();
const headsOf = (slug) => {
  if (!heads.has(slug)) {
    const l = site.lessons.get(slug);
    const src = new Set(headingIds(l.body).filter((h) => h.depth === 2).map((h) => h.id));
    let built = null;
    const f = join(dist, slug, 'index.html');
    if (haveDist && existsSync(f)) built = new Set([...readFileSync(f, 'utf8').matchAll(/<h2[^>]*\bid="([^"]+)"/g)].map((m) => m[1]));
    heads.set(slug, { src, built });
  }
  return heads.get(slug);
};
const headingProblem = (slug, id) => {
  const h = headsOf(slug);
  if (!h.src.has(id)) return `#${id} is not a section heading of ${slug}`;
  if (h.built && !h.built.has(id)) return `#${id} is a heading in the source of ${slug} but not on its built page`;
  return '';
};

const BRITISH = /\b(behaviours?|colours?|neighbours?|signalling|labelled|modelling|travelled|centres?|fibres?|favour\w*|organis(?:e|ed|es|ing|ation)\w*|analys(?:e|ed|ing)|programmes?|haem\w+|oestr\w+|grey)\b/gi;
const brit = (s) => s.match(BRITISH) ?? [];
const nameProblem = (name) => {
  if (typeof name !== 'string' || !name.trim()) return 'no name';
  if (name.length > 48) return `name is ${name.length} characters (limit 48)`;
  if (/[.!?]$/.test(name)) return 'name ends in a full stop';
  if (/\b(node|graph|lane|rung|concept)s?\b/i.test(name)) return 'name uses a site word (node, graph, lane, rung, concept)';
  if (BRANDS.test(name)) return 'name names a product or company';
  const b = brit(name); if (b.length) return `British spelling in name: ${b.join(', ')}`;
  return '';
};

const stats = { lessons: 0, same: 0, near: 0 };
const pairs = {};
const lessons = data.lessons && typeof data.lessons === 'object' ? data.lessons : {};
for (const [slug, links] of Object.entries(lessons)) {
  const me = site.lessons.get(slug);
  if (!me) { fail.push(`${slug}: not a live lesson (drafted, in a hidden course, renamed or removed)`); continue; }
  if (!Array.isArray(links) || !links.length) { fail.push(`${slug}: links must be a non-empty list (delete the entry instead)`); continue; }
  stats.lessons++;
  if (links.length > cap) fail.push(`${slug}: ${links.length} links out (cap ${cap})`);
  if (me.stage === 'ages-5-10') fail.push(`${slug}: an ages 5-10 guide carries no cross-subject links`);
  const seen = new Set();
  for (const x of links) {
    const where = `${slug} -> ${x?.to}`;
    if (!['same', 'near'].includes(x?.kind)) { fail.push(`${where}: kind "${x?.kind}" (same or near)`); continue; }
    stats[x.kind]++;
    const other = site.lessons.get(x.to);
    if (x.to === slug) { fail.push(`${where}: links to itself`); continue; }
    if (!other) { fail.push(`${where}: "${x.to}" is not a live lesson (drafted, in a hidden course, renamed or removed)`); continue; }
    if (seen.has(x.to)) fail.push(`${where}: listed twice`);
    seen.add(x.to);
    const la = laneBy.get(me.course), lb = laneBy.get(other.course);
    if (la === lb) fail.push(`${where}: both lessons are in the ${la} lane (${me.course}, ${other.course})`);
    if (other.stage === 'ages-5-10') fail.push(`${where}: an ages 5-10 guide is not a link target`);
    const gap = Math.abs(BAND[me.stage] - BAND[other.stage]);
    if (!(gap <= 2)) fail.push(`${where}: ${me.stage} to ${other.stage} is ${gap} bands apart (limit 2)`);
    for (const [s, id, k] of [[slug, x.at, 'at'], [x.to, x.there, 'there']]) {
      if (typeof id !== 'string' || !id) { fail.push(`${where}: no "${k}" heading`); continue; }
      const p = headingProblem(s, id); if (p) fail.push(`${where}: ${k}: ${p}`);
    }
    if (!graph.concepts?.[x.idea]) fail.push(`${where}: idea "${x.idea}" is not in topic-graph.json`);
    if (x.kind === 'same') {
      if (x.name != null) fail.push(`${where}: a "same" link carries no name (the line names the lesson, not the idea)`);
      const back = lessons[x.to]?.find((y) => y.to === slug);
      if (!back) fail.push(`${where}: "same" is not listed back on ${x.to}`);
      else if (back.kind !== 'same') fail.push(`${where}: "same" here but "${back.kind}" on ${x.to}`);
      else if (back.at !== x.there || back.there !== x.at) fail.push(`${where}: the headings do not match the link back (${back.at}/${back.there})`);
    } else {
      const p = nameProblem(x.name); if (p) fail.push(`${where}: ${p}: "${x.name}"`);
    }
    const key = [la, lb].sort().join(' / ');
    (pairs[key] ??= { same: 0, near: 0 })[x.kind]++;
  }
}

const pairText = Object.entries(pairs).sort().map(([k, v]) => `${k}: ${v.same} same, ${v.near} near`).join('; ');
if (fail.length) {
  for (const f of fail) console.log(`FAIL  ${f}`);
  console.log(`\ncheck-cross-links: ${fail.length} problem(s) in src/data/cross-links.json`);
  process.exit(1);
}
console.log(`check-cross-links: ok. ${stats.lessons} lessons with links; ${stats.same} same and ${stats.near} near links out (directed; "same" counts both sides); headings checked against ${haveDist ? 'the source and the built pages' : 'the source'}.\n  By lanes: ${pairText}`);
