/* The subjects STEMhop is meant to cover (2026-11-15, the homepage's "Pick a subject").
   Subject numbers on the homepage are counted from visible lessons,
   never typed here. A coming subject is a name and a line, shown as "Coming" and never as a link,
   until it has a course. Psychology becomes live when all four course release flags are open. */

import { courseHidden } from './courses';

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
  { key: 'physics', name: 'Physics', live: false, note: 'Not built yet.' },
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
];

export const COMING_SUBJECTS = SUBJECTS.filter((s) => !s.live);

/* ---- Subject-aware browsing (2026-12-05, Chris: "subject buttons next to the pick your level part").
   The seven levels in stages.ts are the fixed spine of the site. A subject fills some of them; a level it
   has not built shows a gap line instead of disappearing, so the spine reads the same in every subject.
   The homepage switch, /courses/ filter and the /<subject>/ front pages all read from here. */

/** The front page of each subject. */
export const subjectHref = (key: string) => `/${key}/`;

/** A short line for a subject's front page and the homepage hero. */
export const SUBJECT_LINES: Record<string, string> = {
  biology: 'Cells, bodies, genes, ecosystems and the brain, from age 5 to current research.',
  psychology: 'Minds, brains and behaviour, from age 5 to introductory college psychology.',
  sociology: 'How groups and institutions shape everyday life, from high school to introductory college sociology.',
};

/** Shown on a level where a subject has no course yet. A level missing here gets a plain "Not built yet." */
export const SUBJECT_GAPS: Record<string, Record<string, string>> = {
  psychology: {
    'college-core': 'Not built for psychology yet.',
    'college-further': 'Not built for psychology yet. Neuroscience, under Biology, covers the brain side.',
    graduate: 'Not built for psychology yet. Sensory Systems, under Biology, is the nearest.',
  },
};
/** On a subject's front page, the levels above its last built one fold into this one line instead of a
   row of empty boxes each (heartbeat 2026-12-06). `links` are course slugs named in the line, in order. */
export const SUBJECT_BEYOND: Record<string, { lead: string; text: string; links: { slug: string; name: string }[]; after: string }> = {
  psychology: {
    lead: 'Beyond a first college course:',
    text: 'not built for psychology yet; try',
    links: [{ slug: 'neuroscience', name: 'Neuroscience' }, { slug: 'sensory-systems', name: 'Sensory Systems' }],
    after: 'in Biology.',
  },
};
export const gapLine = (subject: string, stage: string) => SUBJECT_GAPS[subject]?.[stage] ?? 'Not built yet.';

/** The keys of subjects with at least one course in `cards`, in SUBJECTS order. */
export function subjectsIn<T extends { c: { subject?: string } }>(cards: T[]): Subject[] {
  return SUBJECTS.filter((s) => cards.some((k) => (k.c.subject ?? 'biology') === s.key));
}
