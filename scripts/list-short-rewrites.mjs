#!/usr/bin/env node
/* The rewrite queue for short versions (frontmatter explainLevels).

   Every lesson's short versions pass two gates (src/lib/short-gates.mjs, the same code the page uses at build):
   gate 1 hides a catalog-like text (it names a course or a lesson, or uses a catalog phrase); gate 2 offers the
   one-level-down version as "Simpler" only if its sentences are shorter than the lesson's and it brings in no
   bold term the lower rungs lack, else as "Short summary". This script lists every entry that was hidden or
   is a summary, in the order to rewrite them: Psychology, Introductory Psychology, the graduate courses
   (Signaling, Developmental Neuroscience, Sensory Systems), then every other course, the one with most
   rows first; within a course, lesson order. An entry leaves the queue once it passes.

   Run:  node scripts/list-short-rewrites.mjs                     print the queue
         node scripts/list-short-rewrites.mjs --write             also write production/short-versions-rewrite.json
         node scripts/list-short-rewrites.mjs --course psychology only one course
   Row:  slug  level  hide|summary  why
   No network, no model: it reads src/content/lessons/ and src/data/topic-graph.json. It names slugs and reasons only. */
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { loadGates } from './short-gates-site.mjs';
import { ROOT } from './topic-graph/lib.mjs';

const OUT = 'production/short-versions-rewrite.json';
const FIRST = { psychology: 0, 'introductory-psychology': 1, signaling: 2, 'developmental-neuroscience': 2, 'sensory-systems': 2 };
const args = process.argv.slice(2);
const only = args.includes('--course') ? args[args.indexOf('--course') + 1] : null;

const { site, gates, levelsOf } = await loadGates();
const rows = [];
let entries = 0;
for (const l of site.lessons.values()) {
  if (only && l.course !== only) continue;
  for (const [level, s] of gates.statuses(l.slug, levelsOf(l))) {
    entries++;
    if (s.status === 'hide' || s.status === 'summary') rows.push({ slug: l.slug, course: l.course, order: l.n ?? 0, level, status: s.status, why: s.why.join('; ') });
  }
}
const perCourse = {};
for (const r of rows) perCourse[r.course] = (perCourse[r.course] ?? 0) + 1;
const rankOf = (c) => FIRST[c] ?? 3;
rows.sort((a, b) => rankOf(a.course) - rankOf(b.course) || (rankOf(a.course) === 3 ? perCourse[b.course] - perCourse[a.course] : 0) || a.course.localeCompare(b.course) || a.order - b.order || a.level.localeCompare(b.level));

for (const r of rows) console.log(`${r.slug}  ${r.level}  ${r.status}  ${r.why}`);
const hidden = rows.filter((r) => r.status === 'hide').length;
console.log(`\n${rows.length} of ${entries} short versions are on the rewrite queue: ${hidden} hidden (catalog), ${rows.length - hidden} offered as "Short summary".`);
console.log(Object.entries(perCourse).sort((a, b) => rankOf(a[0]) - rankOf(b[0]) || b[1] - a[1]).map(([c, n]) => `${c} ${n}`).join(', '));

if (args.includes('--write')) {
  const out = {
    note: 'Short versions (frontmatter explainLevels) that the page hides (catalog) or offers as "Short summary". Rewrite the short version, then run: node scripts/list-short-rewrites.mjs --write. Rules: explain the idea at the lower level in that level\'s words; never name a course or a lesson; shorter sentences than the lesson; no term the lower rung lacks.',
    entries,
    perCourse,
    rows: rows.map(({ slug, level, status, why }) => ({ slug, level, status, why })),
  };
  writeFileSync(join(ROOT, OUT), JSON.stringify(out, null, 2) + '\n');
  console.log(`Wrote ${OUT}`);
}
