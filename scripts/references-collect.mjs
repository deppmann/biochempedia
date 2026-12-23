#!/usr/bin/env node
/**
 * Which studies does a lesson name, and which of them have no full reference yet?
 *
 * Reads the lesson's text, figure captions, scientist cards and interactives, and the captions of its films,
 * and lists every study named ("Crowley et al., 2014", "Hodgkin and Huxley (1952)", "In 1952, Alfred Hershey
 * and Martha Chase"), and every link to an outside source, with the sentence and the place. A study counts as
 * covered when src/data/references/<lesson>.json holds a full reference for it.
 *
 * Run: node scripts/references-collect.mjs <lesson> [<lesson> ...] [--missing] [--json]
 *      node scripts/references-collect.mjs --all --tsv FILE     every live lesson, one row per study
 */
import { writeFileSync } from 'node:fs';
import { loadSite, collect } from './references/lib.mjs';

const args = process.argv.slice(2);
const flag = (f) => args.includes(f);
const tsvFile = flag('--tsv') ? args[args.indexOf('--tsv') + 1] : '';
const names = args.filter((a, i) => !a.startsWith('--') && args[i - 1] !== '--tsv');
if (!names.length && !flag('--all')) { console.log('usage: references-collect.mjs <lesson> ... [--missing] [--json]  |  --all [--tsv FILE]'); process.exit(2); }

const { lessons } = await loadSite();
for (const n of names) if (!lessons.has(n)) { console.log(`no live lesson "${n}"`); process.exit(1); }
const found = (flag('--all') ? [...lessons.values()] : names.map((n) => lessons.get(n))).map(collect);

const one = (s) => String(s).replace(/\s+/g, ' ').trim();
if (tsvFile) {
  const rows = [['lesson', 'course', 'kind', 'study', 'sentence', 'where', 'has full reference']];
  for (const l of found) {
    for (const s of l.studies) rows.push([l.slug, l.course, s.year ? 'study' : 'study, no year given', s.name, s.sentence, s.where.join(', '), s.reference ? 'yes' : 'no']);
    for (const u of l.unnamed) rows.push([l.slug, l.course, 'film, study not named', '', u.sentence, u.where, u.reference ? 'yes' : 'no']);
    for (const k of l.links) rows.push([l.slug, l.course, 'link', k.url, k.sentence, 'text', k.reference ? 'yes' : 'no']);
  }
  writeFileSync(tsvFile, `${rows.map((r) => r.map(one).join('\t')).join('\n')}\n`);
}
if (flag('--json')) console.log(JSON.stringify(found, null, 1));
else if (!flag('--all')) {
  for (const l of found) {
    console.log(`\n${l.slug}`);
    for (const s of l.studies) if (!flag('--missing') || !s.reference) console.log(`  ${s.reference ? 'ok     ' : 'MISSING'}  ${s.name}  [${s.where.join(', ')}]\n           ${one(s.sentence).slice(0, 220)}`);
    for (const u of l.unnamed) if (!flag('--missing') || !u.reference) console.log(`  ${u.reference ? 'ok     ' : 'MISSING'}  a study the film does not name  [${u.where}]\n           ${one(u.sentence).slice(0, 220)}`);
    for (const k of l.links) if (!flag('--missing') || !k.reference) console.log(`  ${k.reference ? 'ok     ' : 'link   '}  ${k.url}`);
  }
}
const all = found.flatMap((l) => l.studies);
const dated = all.filter((s) => s.year);
console.log(`\n${found.length} lessons: ${dated.length} studies named with a year, ${all.length - dated.length} named without one, ${found.reduce((n, l) => n + l.links.length, 0)} links to outside sources; ${all.filter((s) => s.reference).length} studies have a full reference. ${all.filter((s) => s.where.some((w) => w.startsWith('film:'))).length} are named in a film. ${found.reduce((n, l) => n + l.unnamed.length, 0)} films use a study without naming one.`);
