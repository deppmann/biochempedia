/**
 * page-dates — the day each page's own content last changed, read from git, for <lastmod> in
 * /sitemap.xml and /video-sitemap.xml (2027-01-01).
 *
 *   node scripts/page-dates.mjs        (needs a full clone, not a shallow one)
 *
 * Writes src/data/page-dates.json: { lessons: {slug: day}, films: {captions path: day}, ideas: {id: day}, pages: {"/about/": day} }.
 * Run it, with scripts/film-dates.mjs, in a pull request that adds or changes lessons or films. A date
 * that has not been refreshed is only older than the truth; a page with no date gets no <lastmod>.
 *
 * Search engines stop trusting a site's dates when they move without the page changing, so commits
 * that touched hundreds of files without changing what they teach are left out (MECHANICAL).
 */
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';

const MECHANICAL = new Set([
  '59bcf96f3', // simulation credit names STEMhop (318 lessons)
  'fbbd9ecb2', // American spelling (292)
  '5e098b9d0', // American spelling, college courses (84)
  '0e0b4adf1', // the AP Psychology course's name in pointers (61)
  'c05c05782', // American spelling, Neuroscience (27)
  '62befd670', // generic wording for textbook sources (29)
  '831e8cbec', // lessons moved within their courses (45)
]);

const git = (...args) => execFileSync('git', args, { encoding: 'utf8', maxBuffer: 256 * 1024 * 1024 });
if (git('rev-parse', '--is-shallow-repository').trim() === 'true') throw new Error('page-dates: shallow clone; run on a full clone');

/** Newest day each file under these paths changed, mechanical commits aside. */
function lastChanged(...paths) {
  const days = new Map();
  let day = '';
  for (const line of git('log', '--no-merges', '--format=@%H %cs', '--name-only', 'HEAD', '--', ...paths).split('\n')) {
    if (line.startsWith('@')) {
      const [hash, when] = line.slice(1).split(' ');
      day = MECHANICAL.has(hash.slice(0, 9)) ? '' : when;
    } else if (line && day && day > (days.get(line) ?? '')) days.set(line, day);
  }
  return days;
}
const here = new Set(git('ls-files').split('\n'));
const sorted = (entries) => Object.fromEntries([...entries].sort(([a], [b]) => (a < b ? -1 : 1)));

const lessons = [];
for (const [file, day] of lastChanged('src/content/lessons')) {
  const slug = /^src\/content\/lessons\/([^/]+)\/lesson\.mdx$/.exec(file)?.[1];
  if (slug && here.has(file)) lessons.push([slug, day]);
}
const films = [...lastChanged('public/explainers/*.vtt')].filter(([f]) => here.has(f)).map(([f, day]) => [f.slice('public'.length), day]);
const pages = [];
for (const [file, day] of lastChanged('src/pages/*.astro')) {
  if (!here.has(file) || file.includes('[')) continue;
  pages.push([file.replace(/^src\/pages/, '').replace(/(?:\/index)?\.astro$/, '') + '/', day]);
}

// An idea page is drawn from its record in the hop graph: the day that record last changed.
const GRAPH = 'src/data/topic-graph.json';
const ideas = new Map();
const before = new Map();
for (const line of git('log', '--reverse', '--first-parent', '--format=%H %cs', 'HEAD', '--', GRAPH).trim().split('\n')) {
  const [hash, day] = line.split(' ');
  const { concepts } = JSON.parse(git('show', `${hash}:${GRAPH}`));
  for (const [id, record] of Object.entries(concepts)) {
    const now = JSON.stringify(record);
    if (before.get(id) !== now) ideas.set(id, day);
    before.set(id, now);
  }
}

writeFileSync('src/data/page-dates.json', JSON.stringify({ lessons: sorted(lessons), films: sorted(films), ideas: sorted(ideas), pages: sorted(pages) }, null, 1) + '\n');
console.log(`page-dates: ${lessons.length} lessons, ${films.length} films, ${ideas.size} ideas, ${pages.length} pages`);
