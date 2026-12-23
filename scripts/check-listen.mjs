// check-listen: every polished lesson keeps its Kokoro voice.
//
// A rewrite changes paragraph text, and a clip is tied to its exact text (rehype-listen.mjs hashes
// it), so a level-up can silently leave a lesson with no matching clips: the Listen player then hides
// (it never falls back to the device voice). This check runs after `npm run build` (which writes
// .listen/<slug>.json) and FAILS for any published lesson in a POLISHED course whose current text
// has no clip at all in src/data/listen-manifest.json. Lessons with partial coverage are listed as
// warnings, except in lessons this change touched (scripts/touched-lessons.mjs), where every block must be
// voiced, folded answers included (2026-12-06: a text change carries its Listen clips in the same PR).
// Fix: node scripts/listen-render.mjs --only <slug> (renders, uploads, updates the manifest).
//
//   node scripts/check-listen.mjs            # fail on lessons with no clips
//   node scripts/check-listen.mjs --strict   # also fail below 90% coverage
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { POLISHED, waitingForLevelUp } from './listen-courses.mjs';
import { touchedLessons } from './touched-lessons.mjs';
import { CUES, SHARED } from '../src/lib/listen-answers.mjs';
import { hashOf } from '../src/lib/rehype-listen.mjs';
const { base, slugs: TOUCHED } = touchedLessons(['src/content/lessons']);
if (!base) console.warn('check-listen: NOTE no git base found (set TOUCHED_BASE); touched lessons are not held to full coverage this run.');
const WAITING = waitingForLevelUp();

const strict = process.argv.includes('--strict');
if (!existsSync('.listen')) { console.error('check-listen: no .listen/ folder. Run `npm run build` first.'); process.exit(1); }
const manifest = JSON.parse(readFileSync('src/data/listen-manifest.json', 'utf8'));
for (const text of Object.values(CUES)) if (!(manifest[SHARED] || []).includes(hashOf(text))) console.warn(`check-listen: the line "${text}" before folded answers is not recorded yet (the player leaves it out)`);
const none = [], partial = [], waiting = [], gaps = [];
let checked = 0;
for (const dir of readdirSync('src/content/lessons').sort()) {
  const f = join('src/content/lessons', dir, 'lesson.mdx');
  if (!existsSync(f)) continue;
  const fm = (/^---\n([\s\S]*?)\n---/.exec(readFileSync(f, 'utf8')) || [])[1] || '';
  const val = (k) => ((new RegExp(`^${k}:\\s*["']?([^"'\\n]+?)["']?\\s*$`, 'm').exec(fm)) || [])[1];
  if (val('draft') === 'true') continue;
  const course = val('course') || 'biochemistry';
  if (!POLISHED.has(course)) continue;
  const slug = val('slug') || dir;
  const lf = join('.listen', `${slug}.json`);
  if (!existsSync(lf)) continue;
  // Citation-free second recordings (variant "nocite") are optional: the player falls back to the full clip.
  const blocks = JSON.parse(readFileSync(lf, 'utf8')).filter((b) => !b.variant);
  if (!blocks.length) continue;
  checked++;
  const have = new Set(manifest[slug] || []);
  const hit = blocks.filter((b) => have.has(b.hash)).length;
  const pct = Math.round((100 * hit) / blocks.length);
  if (hit === 0 && WAITING.has(slug)) waiting.push(slug);
  else if (hit === 0) none.push(`${slug} (${course}): 0 of ${blocks.length} blocks voiced`);
  else if (TOUCHED.has(slug) && hit < blocks.length) gaps.push(`${slug} (${course}): ${blocks.length - hit} of ${blocks.length} blocks not voiced`);
  else if (pct < 90) partial.push(`${slug} (${course}): ${hit} of ${blocks.length} blocks voiced (${pct}%)`);
}
if (waiting.length) console.warn(`check-listen: ${waiting.length} lesson(s) wait for their level-up before they are voiced: ${waiting.join(', ')}`);
if (partial.length) console.warn(`check-listen: ${partial.length} polished lesson(s) partly voiced (edited paragraphs are skipped until re-rendered):\n  ${partial.join('\n  ')}`);
if (gaps.length) console.error(`check-listen: ${gaps.length} lesson(s) this change touched are missing clips for edited text:\n  ${gaps.join('\n  ')}\nRender them: node scripts/listen-render.mjs --only <slug>`);
if (none.length || gaps.length || (strict && partial.length)) {
  if (none.length) console.error(`check-listen: ${none.length} polished lesson(s) have NO Kokoro clips for their current text, so Listen is hidden:\n  ${none.join('\n  ')}\nRender them: node scripts/listen-render.mjs --only <slug>`);
  process.exit(1);
}
console.log(`check-listen: ${checked} polished lessons, all have Kokoro clips${partial.length ? ` (${partial.length} partial)` : ''}.`);
