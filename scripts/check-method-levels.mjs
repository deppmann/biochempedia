#!/usr/bin/env node
/**
 * "What to know at your level" lines on method pages (src/data/methods.ts, `atLevel`).
 *
 * FAILS when, for a method that has `atLevel`:
 *   - a level is not one of grade-7, high-school, college, graduate, or is listed twice;
 *   - a level is not one whose lessons link the method (a draft lesson or a lesson in a hidden course does not count);
 *   - the levels are not in order, Grade 7 first and Graduate last;
 *   - `line` or `card` is missing, or has more than 25 / 14 words;
 *   - a line or card has a four-digit year, "et al", "unlike", "simply", "just" or "basically";
 *   - a line or card is not one sentence starting with a capital and ending in a period, has a dash (— or –),
 *     a doubled or edge space, an exam or test-prep name, or a British spelling from a short list;
 *   - a card has more words than its line, two levels share a line, or an entry has a key other than level/line/card.
 * Also FAILS on a method whose "Also called" list (`aka`) holds a name made only of words its own title has.
 * WARNS (never fails) on a long word, 8 letters or more, that is not in the method's film captions and
 * not in the text of that level's linked lessons. The warning matters when a film is remade: re-check the card then.
 *
 * Run: node scripts/check-method-levels.mjs   (also run by CI on every push)
 */
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { METHOD_LEVELS, levelOfStage, methodLevels } from '../src/lib/method-levels.mjs';

const ROOT = join(fileURLToPath(new URL('.', import.meta.url)), '..');
const { METHODS } = await import('../src/data/methods.ts');
const { COURSE_DEFINITIONS } = await import('../src/data/courses.ts').then((m) => ({ COURSE_DEFINITIONS: m.COURSES }));
const { stageOf } = await import('../src/data/stages.ts');

const MAX_LINE = 25;
const MAX_CARD = 14;
const BANNED = /\b(simply|just|basically|unlike|et al)\b/i;
const YEAR = /\b(1[5-9]\d\d|20\d\d)\b/;
const EXAM = /\b(MCAT|AP|SAT|ACT|GRE|USMLE|Kaplan|Princeton Review)\b/;
const BRITISH = /\b(\w+isations?|analys(e|ed|es|ing)|characteris\w*|organis(e|ed|es|ing|ation)|recognis\w*|normalis\w*|visualis\w*|randomis\w*|colour\w*|behaviour\w*|tumour\w*|leukaemia|haem\w*|oestrogen|foet\w*|sulphur|centre[sd]?|fibres?|grey|modelling|labelled|labelling|signalling|ageing|programme|anaemi\w*|oedema|favour\w*|odour\w*|neighbour\w*|defence|licence|catalogue|analogue)\b/i;
const KEYS = new Set(['level', 'line', 'card']);
const COMMON = new Set(['something', 'together', 'different', 'otherwise', 'whatever', 'everything', 'important', 'including', 'following', 'sometimes', 'possible', 'because', 'between', 'through', 'whether', 'although', 'example', 'results', 'instead']);

const words = (s) => s.trim().split(/\s+/).filter(Boolean);
const tokens = (s) => (s.toLowerCase().match(/[a-z][a-z-]*/g) ?? []).map((w) => w.replace(/^-+|-+$/g, ''));

// slug -> { level, text } for every live lesson
const courseLevel = new Map(COURSE_DEFINITIONS.map((c) => [c.slug, levelOfStage(stageOf(c))]));
const lessons = new Map();
const LDIR = join(ROOT, 'src/content/lessons');
for (const dir of readdirSync(LDIR)) {
  const f = join(LDIR, dir, 'lesson.mdx');
  if (!existsSync(f)) continue;
  const src = readFileSync(f, 'utf8');
  const fm = src.match(/^---\n([\s\S]*?)\n---/)?.[1] ?? '';
  const slug = fm.match(/^slug:\s*["']?([^"'\n]+)["']?/m)?.[1];
  const course = fm.match(/^course:\s*["']?([^"'\n]+)["']?/m)?.[1] ?? 'biochemistry';
  const draft = /^draft:\s*true/m.test(fm);
  if (!slug || draft || !courseLevel.has(course)) continue; // a hidden course is not in COURSES
  lessons.set(slug, { level: courseLevel.get(course), text: src });
}
const lessonLevel = (slug) => lessons.get(slug)?.level;

let bad = 0;
let warned = 0;
let withLines = 0;
const fail = (m, msg) => { bad++; console.error(`FAIL ${m.slug}: ${msg}`); };

for (const m of METHODS) {
  if (!m.atLevel) continue;
  withLines++;
  const live = methodLevels(m, lessonLevel);
  let last = -1;
  const seen = new Set();
  for (const x of m.atLevel) {
    const at = METHOD_LEVELS.indexOf(x.level);
    if (at < 0) { fail(m, `unknown level "${x.level}"`); continue; }
    if (seen.has(x.level)) fail(m, `level ${x.level} listed twice`);
    seen.add(x.level);
    if (at < last) fail(m, `levels out of order at ${x.level} (Grade 7 first, Graduate last)`);
    last = at;
    for (const k of Object.keys(x)) if (!KEYS.has(k)) fail(m, `${x.level}: unknown key "${k}"`);
    if (!live.includes(x.level)) fail(m, `${x.level} has no live lesson that links this method (levels met: ${live.join(', ') || 'none'})`);
    for (const key of ['line', 'card']) {
      const t = x[key];
      if (!t || !t.trim()) { fail(m, `${x.level}: missing ${key}`); continue; }
      const max = key === 'line' ? MAX_LINE : MAX_CARD;
      if (words(t).length > max) fail(m, `${x.level} ${key} has ${words(t).length} words (max ${max}): "${t}"`);
      if (YEAR.test(t)) fail(m, `${x.level} ${key} has a year: "${t}"`);
      const b = t.match(BANNED);
      if (b) fail(m, `${x.level} ${key} uses "${b[0]}": "${t}"`);
      if (!/^[A-Z0-9"']/.test(t) || !t.endsWith('.') || /[.!?]\s+[A-Z]/.test(t.slice(0, -1))) fail(m, `${x.level} ${key} is not one sentence (capital first, one period at the end): "${t}"`);
      if (/[—–]/.test(t)) fail(m, `${x.level} ${key} has a dash: "${t}"`);
      if (t !== t.trim() || /\s{2}/.test(t)) fail(m, `${x.level} ${key} has a doubled or edge space`);
      const ex = t.match(EXAM);
      if (ex) fail(m, `${x.level} ${key} names an exam or test-prep company ("${ex[0]}")`);
      const br = t.match(BRITISH);
      if (br) fail(m, `${x.level} ${key} has a British spelling ("${br[0]}"); use American spelling`);
    }
    if (x.line && x.card && words(x.card).length > words(x.line).length) fail(m, `${x.level} card is longer than its line`);
    if (m.atLevel.some((o) => o !== x && o.line === x.line)) fail(m, `${x.level} line repeats another level's line`);
    // Long words the film never says and that level's lessons never use.
    const capFile = m.film?.captions ? join(ROOT, 'public', m.film.captions) : null;
    const caps = capFile && existsSync(capFile)
      ? readFileSync(capFile, 'utf8').split('\n').filter((l) => !/-->|^WEBVTT|^\d+$/.test(l)).join(' ')
      : '';
    const known = new Set(tokens(caps));
    for (const s of m.lessons) if (lessons.get(s)?.level === x.level) for (const w of tokens(lessons.get(s).text)) known.add(w);
    for (const key of ['line', 'card']) {
      for (const w of tokens(x[key] ?? '')) {
        if (w.length < 8 || COMMON.has(w) || known.has(w) || known.has(w.replace(/s$/, '')) || known.has(`${w}s`)) continue;
        warned++;
        console.warn(`warn ${m.slug} ${x.level} ${key}: "${w}" is in neither the film nor that level's lessons`);
      }
    }
  }
}

/* "Also called" says another name, never the title again (one ending aside: "knock-in mouse" is "knock-in mice"). */
const nameWords = (t) => t.toLowerCase().split(/[\s,:/()]+/).filter((w) => w && !/^(and|the|of|by|in|with|for|a)$/.test(w))
  .map((w) => (w === 'mice' ? 'mouse' : w.replace(/ies$/, 'y').replace(/([^s])s$/, '$1')));
for (const m of METHODS) {
  const title = new Set(nameWords(m.name));
  for (const a of m.aka ?? []) if (nameWords(a).every((w) => title.has(w))) fail(m, `aka "${a}" only repeats the method's name; "Also called" is for other names`);
}

const anyLevel = METHODS.filter((m) => methodLevels(m, lessonLevel).length > 0).length;
console.log(`${withLines} of ${anyLevel} method(s) met at any level have atLevel lines; ${bad} failure(s), ${warned} warning(s)`);
process.exit(bad ? 1 : 0);
