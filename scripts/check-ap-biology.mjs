#!/usr/bin/env node
/** AP course plumbing and production visibility guard. Run after astro build. */
import assert from 'node:assert/strict';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { stripTypeScriptTypes } from 'node:module';
import { COURSES, courseOf, unitsFor } from '../src/data/courses.ts';

const ap = courseOf('ap-biology');
const planned = ap.units.flatMap((u) => u.slugs);
assert.equal(ap.title, 'AP® Biology exam preparation');
assert.equal(ap.ladderStep, 3);
assert.deepEqual(ap.units.map((u) => u.name), [
  'Unit 1 Chemistry of Life', 'Unit 2 Cells', 'Unit 3 Cellular Energetics',
  'Unit 4 Cell Communication and Cell Cycle', 'Unit 5 Heredity',
  'Unit 6 Gene Expression and Regulation', 'Unit 7 Natural Selection', 'Unit 8 Ecology',
]);
assert.equal(planned.length, 41);
assert.equal(new Set(planned).size, 41);
assert(planned.every((s) => s.startsWith('ap-')));
// Every AP lesson on disk sits in its exam unit, so no lesson falls into a ninth "New" group.
const onDisk = readdirSync('src/content/lessons').filter((d) => {
  const f = `src/content/lessons/${d}/lesson.mdx`;
  return existsSync(f) && /^course:\s*["']?ap-biology["']?\s*$/m.test(readFileSync(f, 'utf8'));
});
const unplaced = onDisk.filter((s) => !planned.includes(s));
assert.deepEqual(unplaced, [], `AP lessons with no unit in src/data/courses.ts: ${unplaced.join(', ')}`);
assert.equal(ap.units[0].slugs[0], 'ap-experimental-design');
assert.equal(ap.units[1].slugs[0], 'ap-graphs-error-bars');
assert.equal(ap.units[3].slugs.at(-1), 'ap-free-response-writing');
assert.equal(ap.units[4].slugs[0], 'ap-meiosis-mendel');
assert.equal(ap.units[2].slugs.at(-1), 'ap-etc-chemiosmosis-fermentation');
assert.equal(ap.units[6].slugs.at(-1), 'ap-origins-of-life');
assert.equal(ap.units[7].slugs[2], 'ap-population-growth');

// Every reuse reference must resolve and keep its home course. The design's
// headings and Reuse rows name 21 readings, including the optional reviews.
const reuse = ap.units.flatMap((u) => u.reuseSlugs ?? []);
assert.equal(new Set(reuse).size, 21);
for (const slug of reuse) {
  const text = readFileSync(`src/content/lessons/${slug}/lesson.mdx`, 'utf8');
  assert(!/^course:\s*["']?ap-biology["']?\s*$/m.test(text), `${slug} was reassigned`);
}
// Missing planned lessons generate no entries. Conflicting pilot frontmatter
// orders cannot override the AP sequence or its running numbers.
const pilots = ['ap-population-growth', 'ap-origins-of-life', 'ap-chi-square', 'ap-etc-chemiosmosis-fermentation'];
const grouped = unitsFor(ap, pilots.map((slug, order) => ({ data: { slug, order } })));
assert.equal(grouped.length, 8);
assert.deepEqual(grouped.flatMap((u) => u.entries.map(({ l, n }) => [l.data.slug, n])), [
  ['ap-etc-chemiosmosis-fermentation', 1], ['ap-chi-square', 2],
  ['ap-origins-of-life', 3], ['ap-population-growth', 4],
]);

// Exercise the actual definitions under dev and a flag-flipped production
// configuration in memory, without touching the source or the running server.
const source = readFileSync('src/data/courses.ts', 'utf8');
async function definitions(text) {
  const js = stripTypeScriptTypes(text);
  return import(`data:text/javascript;base64,${Buffer.from(js).toString('base64')}`);
}
const dev = await definitions(source.replace('import.meta.env?.DEV', 'true'));
assert(dev.COURSES.some((c) => c.slug === ap.slug));
const released = await definitions(source.replace('hidden: true,', 'hidden: false,'));
// Neighbours within biology: the psychology ladder sits between biology courses in the same list.
const bio = released.COURSES.filter((c) => (c.subject ?? 'biology') === 'biology');
const position = bio.findIndex((c) => c.slug === ap.slug);
assert.equal(bio[position - 1].slug, 'high-school-biology');
assert.equal(bio[position + 1].slug, 'organismal-biology');
assert(position < bio.findIndex((c) => c.tier === 'core'));
assert.equal(COURSES.some((c) => c.slug === ap.slug), !ap.hidden);

assert(existsSync('dist/index.html'), 'Run astro build before this check');
if (ap.hidden) {
  assert(!existsSync('dist/courses/ap-biology'), 'Hidden AP course has a built route');
  for (const slug of pilots) {
    assert(!existsSync(`dist/lessons/${slug}`), `${slug} has a lesson or Skim route`);
    assert(!existsSync(`dist/lessons/${slug}.md`), `${slug} has a Markdown copy`);
    assert(!existsSync(`dist/quiz/${slug}.json`), `${slug} has a quiz endpoint`);
    assert(!existsSync(`dist/helper-data/${slug}.json`), `${slug} has a helper endpoint`);
  }
  // Generated reader/agent surfaces, including home, secondary lesson lists,
  // search records, catalogs, sitemap, llms.txt and llms-full.txt. Static AP
  // media can exist; it must not be advertised by any generated page or index.
  let checked = 0;
  function scan(dir) {
    for (const f of readdirSync(dir, { withFileTypes: true })) {
      const path = join(dir, f.name);
      if (f.isDirectory()) {
        if (!['_astro', 'explainers', 'pagefind', 'vendor'].includes(f.name)) scan(path);
      } else if (/\.(html|json|xml|txt|md)$/.test(f.name)) {
        const text = readFileSync(path, 'utf8');
        for (const slug of [ap.slug, ...planned]) assert(!text.includes(slug), `${slug} leaked in ${path}`);
        checked++;
      }
    }
  }
  scan('dist');
  console.log(`✓ check-ap-biology: 8 units, 41 planned lessons, 21 reuse links; hidden across ${checked} built surfaces. Dev and release flag checks passed.`);
} else {
  console.log('✓ check-ap-biology: course structure, dev visibility and release flag checks passed (course is released).');
}
