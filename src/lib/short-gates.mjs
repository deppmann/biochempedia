/* The gates on a lesson's short versions (frontmatter explainLevels), 2026-12-14.

   Every lesson carries short explanations of itself at other levels. Two gates decide what the page
   does with each one; they replace the switched-off two-grade reading rule (RELABEL_NOT_SIMPLER),
   which a clarity audit showed measures word length, not simplicity.

   1. Catalog screen (hide). A short version that names a course or a lesson, or uses a catalog phrase
      ("this lesson", "Building on"), reads as a table of contents, not an explanation. It is not
      offered anywhere and goes on the rewrite queue (scripts/list-short-rewrites.mjs).
   2. Relative test (Simpler or Short summary). The short version one level down is offered as "Simpler"
      only if it reads at a grade a student at that rung can manage (a cap per level, and no more than
      3 grades above the lesson itself) and its term load is light (at most 1.6 syllables a word, and at
      most 3 bold terms of the lesson that the lower rungs lack per 100 words). Otherwise it is offered as
      "Short summary". The first version of this test compared sentence length, which a dense one-paragraph
      summary almost never wins; the thresholds here were fitted to scripts/fixtures/short-gate-checkset.json
      (50 short versions read by hand) and lean toward "Short summary" when unsure. Versions that go up (or
      the plainest one) are never called simpler: they pass gate 1 only.

   Pure: no Astro and no file reads, so the pages, the tests and the queue script share it. */
import { readingStats, fleschKincaidGrade } from './readability.ts';

/** Course titles of two or more words, matched exactly as written. */
export const COURSE_PHRASES = [
  'Brain and Behavior', 'Introductory Psychology', 'Minds Together', 'Biology Together', 'Life Science', 'Cell Biology',
  'Organismal Biology', 'Ecology and Evolution', 'Developmental Neuroscience', 'Sensory Systems', 'AP Biology', 'AP® Biology', 'AP Psychology',
  'Cell Signaling', 'Genetics and Molecular Biology',
];
/** Course titles of one word: a catalog sentence only when used as a course, not as a plain subject word. */
export const COURSE_WORDS = ['Biology', 'Psychology', 'Neuroscience', 'Genetics', 'Biochemistry', 'Physiology', 'Signaling'];
const W = `(?:${COURSE_WORDS.join('|')})`;
const AFTER_LEVEL = new RegExp(`\\b(?:high[- ]school|middle[- ]school|college|AP|grade 7|graduate)(?: level)? ${W}\\b`);
const BEFORE_VERB = new RegExp(`\\b${W} (?:course|adds|covers|traces|introduces|compares)\\b`);
/** "adds" as a course or level does ("college genetics adds", "the college lesson adds"); a receptor that adds a tag is just science. */
const ADDS = /\b(?:high school|middle school|college|grade 7|graduate|AP|upper-level|course|courses|lesson|lessons|Biology II)(?: [\w'\u2019-]+){0,3} adds\b/i;
/** Phrases a short version never needs: it explains the idea, it does not describe the course. */
const PHRASES = [
  [/\bBuilding on\b/, 'Building on'], [/\bthis lesson\b/i, 'this lesson'], [/\bthis course\b/i, 'this course'],
  [ADDS, 'adds'], [/\bgoes on to\b/i, 'goes on to'], [/\bthe next lesson\b/i, 'the next lesson'],
];
/** The recap form the High school Biology versions use, kept: it explains the idea in the lower level's words. */
const EXEMPT = /^\s*In Life Science you learned\b/;

const escapeRe = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const inText = (text, name) => new RegExp(`(?<![A-Za-z0-9])${escapeRe(name)}(?![A-Za-z0-9])`).test(text);

/** Gate 1. names: { lessons: string[] (titles), courses: string[] (titles) }. Returns { hide, why: string[] }. */
export function catalogScreen(text, names = {}) {
  if (EXEMPT.test(text)) return { hide: false, why: [] };
  const why = [];
  for (const t of names.lessons ?? []) if (t.split(/\s+/).length >= 3 && inText(text, t)) why.push(`lesson "${t}"`);
  const multi = new Set([...COURSE_PHRASES, ...(names.courses ?? []).filter((c) => c.split(/\s+/).length >= 2)]);
  for (const c of multi) if (inText(text, c)) why.push(`course "${c}"`);
  const frame = AFTER_LEVEL.exec(text) ?? BEFORE_VERB.exec(text);
  if (frame) why.push(`course frame "${frame[0]}"`);
  for (const [re, label] of PHRASES) if (re.test(text)) why.push(`phrase "${label}"`);
  return { hide: why.length > 0, why };
}

/** A term folded for matching: lower case, a trailing s dropped ("receptors" and "receptor" are one term). */
const fold = (s) => s.toLowerCase().replace(/\s+/g, ' ').trim().replace(/s$/, '');

/** Bold terms of a lesson body: **term**, folded. Placeholders and single letters are left out. */
export function boldTerms(body) {
  const out = new Set();
  for (const m of String(body ?? '').matchAll(/\*\*([^*\n]{2,60}?)\*\*/g)) {
    const t = fold(m[1].replace(/[`_]|<[^>]+>|\{[^}]*\}/g, '').replace(/[.,;:]+$/, ''));
    if (t.length >= 3 && /[a-z]/.test(t)) out.add(t);
  }
  return out;
}

/** Thresholds of gate 2, fitted to scripts/fixtures/short-gate-checkset.json. */
export const SIMPLER = {
  /** Highest reading grade a "Simpler" version may have, by the level it is written at. */
  gradeCap: { grade7: 10.5, highschool: 12, college: 13 },
  /** It may not read more than this many grades above the lesson it summarizes. */
  aboveLesson: 3,
  /** Syllables per word: a long-word load. */
  maxSylPerWord: 1.6,
  /** Bold terms the lower rungs lack, per 100 words: a term load. A short version may introduce a few, defining them. */
  maxNewTermsPer100: 3,
};

/**
 * Gate 2. Returns { simpler, shortGrade, lessonGrade, sylPerWord, newTerms: string[], newTermRate, cap, fails: string[] }.
 * Unmeasurable text (under 30 words) is not called Simpler: when unsure, "Short summary".
 */
export function relativeTest(shortText, lessonBody, { lessonTerms, lowerTerms, level } = {}) {
  const st = readingStats(shortText);
  const lessonGrade = fleschKincaidGrade(lessonBody, 100);
  const cap = SIMPLER.gradeCap[level] ?? SIMPLER.gradeCap.highschool;
  const folded = ` ${fold(String(shortText).replace(/[^A-Za-z0-9 ]+/g, ' '))} `;
  const seen = ` ${String(shortText).toLowerCase().replace(/[^a-z0-9]+/g, ' ')} `;
  const newTerms = [];
  for (const t of lessonTerms ?? []) {
    if (lowerTerms?.has(t)) continue;
    const plain = t.replace(/[^a-z0-9]+/g, ' ').trim();
    if (!plain) continue;
    if (seen.includes(` ${plain} `) || seen.includes(` ${plain}s `) || folded.includes(` ${plain} `)) newTerms.push(t);
  }
  const newTermRate = st ? (newTerms.length * 100) / st.words : undefined;
  const r = (n) => (n === undefined ? undefined : Math.round(n * 10) / 10);
  const fails = [];
  if (!st) fails.push('too short to measure');
  else {
    if (st.grade > cap) fails.push(`reading grade ${r(st.grade)} over the ${cap} cap`);
    if (lessonGrade !== undefined && st.grade > lessonGrade + SIMPLER.aboveLesson) fails.push(`reading grade ${r(st.grade)} vs lesson ${r(lessonGrade)}`);
    if (st.sylPerWord > SIMPLER.maxSylPerWord) fails.push(`${Math.round(st.sylPerWord * 100) / 100} syllables a word`);
    if (newTermRate > SIMPLER.maxNewTermsPer100) fails.push(`new terms ${r(newTermRate)} per 100 words: ${newTerms.join(', ')}`);
  }
  return { simpler: fails.length === 0, shortGrade: r(st?.grade), lessonGrade: r(lessonGrade), sylPerWord: r(st?.sylPerWord), newTerms, newTermRate: r(newTermRate), cap, fails };
}

/**
 * Both gates for one explainLevels entry.
 * @param {{ level: string, text: string }} entry
 * @param {{ names: object, isDown: boolean, lessonBody: string, lessonTerms: Set<string>, lowerTerms: Set<string> }} ctx
 * @returns {{ status: 'hide' | 'simpler' | 'summary' | 'shown', why: string[] }}
 *   'hide' (gate 1), 'simpler' / 'summary' (gate 2, the one-level-down entry only), 'shown' (any other entry).
 */
export function shortStatus(entry, ctx) {
  const c = catalogScreen(entry.text, ctx.names);
  if (c.hide) return { status: 'hide', why: c.why };
  if (!ctx.isDown) return { status: 'shown', why: [] };
  const t = relativeTest(entry.text, ctx.lessonBody, { ...ctx, level: entry.level });
  if (t.simpler) return { status: 'simpler', why: [] };
  return { status: 'summary', why: t.fails };
}

/** The level a lesson's "one level simpler" short version has (kept in step with QUICK_DOWN in hop-words.mjs). */
export const LANE_CAP = { grade7: 1, highschool: 2, college: 5 };

/**
 * The gates for every lesson at once.
 * @param {{ lessons: Map<string, { title: string, rank: number, subject?: string, body: string }>, courses: string[],
 *   ladderSlugs: (slug: string) => string[], downKey: (slug: string) => string | null | undefined }} site
 *   lessons: live lessons. courses: course titles. ladderSlugs: the lessons on the main idea's ladder (any
 *   level, itself included). downKey: the entry key that is this lesson's one-level-down short version.
 */
export function makeGates(site) {
  const names = { lessons: [...site.lessons.values()].map((l) => l.title).filter(Boolean), courses: site.courses };
  const terms = new Map();
  const termsOf = (slug) => { if (!terms.has(slug)) terms.set(slug, boldTerms(site.lessons.get(slug)?.body)); return terms.get(slug); };
  const lane = new Map();
  /** What a set of lessons teaches: the bold terms, and the running text a term may be used in without a bold. */
  const known = (slugs) => {
    const bold = new Set();
    const parts = [];
    for (const s of slugs) { for (const t of termsOf(s)) bold.add(t); parts.push(String(site.lessons.get(s)?.body ?? '')); }
    let text;
    return { has: (t) => { if (bold.has(t)) return true; text ??= ` ${parts.join(' ').toLowerCase().replace(/[^a-z0-9]+/g, ' ')} `; const p = t.replace(/[^a-z0-9]+/g, ' ').trim(); return p !== '' && (text.includes(` ${p} `) || text.includes(` ${p}s `)); } };
  };
  /** Every live lesson in the same subject at or below a level cap. */
  const laneTerms = (subject, cap) => {
    const k = `${subject}:${cap}`;
    if (!lane.has(k)) lane.set(k, known([...site.lessons].filter(([, l]) => (l.subject ?? 'biology') === subject && l.rank <= cap).map(([s]) => s)));
    return lane.get(k);
  };
  /** The terms the lower rungs of this lesson's ladder teach; with no lower rung, its lane at the short version's level. */
  const lowerTerms = (slug, key) => {
    const me = site.lessons.get(slug);
    const below = site.ladderSlugs(slug).filter((s) => s !== slug && site.lessons.has(s) && site.lessons.get(s).rank < me.rank);
    if (!below.length) return laneTerms(me.subject ?? 'biology', LANE_CAP[key] ?? Math.max(0, me.rank - 1));
    return known(below);
  };
  return {
    names,
    /** One status per explainLevels entry of a lesson: Map level -> { status, why }. */
    statuses(slug, explainLevels) {
      const me = site.lessons.get(slug);
      const out = new Map();
      if (!me) return out;
      const down = site.downKey(slug);
      for (const e of explainLevels ?? []) {
        const isDown = e.level === down;
        out.set(e.level, shortStatus(e, { names, isDown, lessonBody: me.body, lessonTerms: termsOf(slug), lowerTerms: isDown ? lowerTerms(slug, e.level) : undefined }));
      }
      return out;
    },
    /** The entries gate 1 does not hide. */
    shown(slug, explainLevels) {
      const st = this.statuses(slug, explainLevels);
      return (explainLevels ?? []).filter((e) => st.get(e.level)?.status !== 'hide');
    },
  };
}
