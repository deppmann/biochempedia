/**
 * film-dates — record the day each film's captions and poster were first added to git, for the
 * VideoObject uploadDate that Google Search Console asks for (2026-12-07).
 *
 *   node scripts/film-dates.mjs        (needs a full clone, not a shallow one)
 *
 * Writes src/data/film-dates.json: { "/explainers/<lesson>/<film>.vtt": "YYYY-MM-DD", ... }.
 */
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';

const shallow = execFileSync('git', ['rev-parse', '--is-shallow-repository'], { encoding: 'utf8' }).trim();
if (shallow === 'true') throw new Error('film-dates: shallow clone; run on a full clone');

const out = execFileSync('git', [
  'log', '--diff-filter=A', '--format=@%cs', '--name-only', 'HEAD', '--',
  'public/explainers/*.vtt', 'public/explainers/*.jpg',
], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });

// git log runs newest first, so the last date seen for a path is the day it was first added.
const dates = {};
let day = '';
for (const line of out.split('\n')) {
  if (line.startsWith('@')) day = line.slice(1);
  else if (line.startsWith('public/')) dates[line.slice('public'.length)] = day;
}
const sorted = Object.fromEntries(Object.keys(dates).sort().map((k) => [k, dates[k]]));
writeFileSync('src/data/film-dates.json', JSON.stringify(sorted, null, 1) + '\n');
console.log(`film-dates: ${Object.keys(sorted).length} files`);
