/* The subjects STEMhop is meant to cover (2026-11-15, the homepage's "Pick a subject").
   Subject numbers on the homepage are counted from visible lessons,
   never typed here. A coming subject is a name and a line, shown as "Coming" and never as a link,
   until it has a course. Psychology becomes live when all four course release flags are open.
   Each live subject's colours, glyph, line, ideas and gaps are one row in subject-table.mjs (2026-12-16). */

import { courseHidden } from './courses';
import { SUBJECT_LOOKS } from './subject-table.mjs';

export interface Subject {
  key: string;
  name: string;
  live: boolean;
  /** For a coming subject: what to use until it exists. Plain text; `link` is added after it. */
  note?: string;
  link?: { before: string; text: string; href: string; after: string };
}

export const SUBJECTS: Subject[] = [
  { key: 'biology', name: 'Biology', live: true },
  { key: 'chemistry', name: 'Chemistry', live: false, note: 'Not built yet. Until then, Biochemistry is under Biology.' },
  {
    key: 'mathematics',
    name: 'Mathematics and statistics',
    live: false,
    note: 'Not built yet.',
    link: { before: 'The ', text: 'math toolkit', href: '/math-toolkit/', after: ' covers the math inside the biology lessons.' },
  },
  {
    key: 'psychology',
    name: 'Psychology',
    live: !['minds-together', 'brain-and-behavior', 'psychology', 'introductory-psychology'].some(courseHidden),
    note: 'Four courses are in development, from ages 5–10 through introductory college psychology.',
  },
  {
    key: 'sociology',
    name: 'Sociology',
    live: !['sociology', 'introductory-sociology'].some(courseHidden),
    note: 'High school and introductory college sociology are in development.',
  },
  { key: 'physics', name: 'Physics', live: !['high-school-physics', 'college-physics-1', 'college-physics-2'].every(courseHidden) },
];

export const COMING_SUBJECTS = SUBJECTS.filter((s) => !s.live);

/* ---- Subject-aware browsing (2026-12-05, Chris: "subject buttons next to the pick your level part").
   The seven levels in stages.ts are the fixed spine of the site. A subject fills some of them; a level it
   has not built shows a gap line instead of disappearing, so the spine reads the same in every subject.
   The homepage switch, /courses/ filter and the /<subject>/ front pages all read from here. */

/** The front page of each subject. */
export const subjectHref = (key: string) => `/${key}/`;

/** Everything a subject says or draws once (its line, colours, glyph, ideas, gaps): one row in subject-table.mjs.
   A key with no row gets biology's, so a page never breaks; scripts/check-subjects.mjs fails the build
   instead, so a new subject cannot ship without its own. */
export interface SubjectBeyond { lead: string; text: string; links: { slug: string; name: string }[]; after: string }
export interface SubjectLook {
  line: string;
  colour: { light: string; dark: string };
  glyph: string;
  depthNames: [string, string, string, string];
  heroIdeas: string[];
  leadIdea?: string;
  sideHops: 'subject' | 'all';
  gaps?: Record<string, string>;
  beyond?: SubjectBeyond;
}
const looks: Record<string, SubjectLook> = SUBJECT_LOOKS;
export const lookOf = (key: string): SubjectLook => looks[key] ?? looks[Object.keys(looks)[0]];
/** The subject keys that have a row in the table, in site order. */
export const LOOK_KEYS = Object.keys(looks);

/** Shown on a level where a subject has no course yet. A level missing from the subject's `gaps` gets a plain "Not built yet." */
export const gapLine = (subject: string, stage: string) => looks[subject]?.gaps?.[stage] ?? 'Not built yet.';

/** The keys of subjects with at least one course in `cards`, in SUBJECTS order. */
export function subjectsIn<T extends { c: { subject?: string } }>(cards: T[]): Subject[] {
  return SUBJECTS.filter((s) => cards.some((k) => (k.c.subject ?? 'biology') === s.key));
}
