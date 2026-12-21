/* "Where are you starting?" The stage bands shared by the homepage chooser and the
   /courses/ catalog. A band is a plain-language name for one or more existing course
   `tier` values (see courses.ts), so adding a course to a tier needs no change here.
   `ladderStep` splits the grades 7-12 tier into grade 7 and high school. */
import type { Course } from './courses';

export interface Stage {
  key: string;
  /** Short name used as the heading. */
  title: string;
  /** "Start here if..." line, in the reader's terms. */
  here: string;
  /** Longer note shown above the cards on /courses/. */
  note: string;
  /** Wording for one subject where the shared line would name another subject. */
  bySubject?: Record<string, { title?: string; here?: string; note?: string }>;
}

export const STAGES: Stage[] = [
  { key: 'ages-5-10', title: 'Ages 5–10, with a grown-up', here: 'You’re a parent or teacher with a young child. You run the activity together, away from the screen.', note: 'Hands-on activities a grown-up runs with children, away from the screen. Aligned to Virginia’s kindergarten to grade 4 science standards.' },
  { key: 'grade-7', title: 'Grade 7', here: 'You’re about 12, or you want a subject from its first school course.', note: 'Middle school courses that build the subject from observable evidence.', bySubject: { psychology: { title: 'Middle school' } } },
  { key: 'high-school', title: 'High school', here: 'You’re in high school, or you want the full high school course.', note: 'Full high school courses, with standards and evidence made explicit.' },
  { key: 'starting-college', title: 'Starting college', here: 'You’re starting a college science course, or coming back after years away.', note: 'First college courses that establish a subject before the core and upper-level courses.' },
  { key: 'college-core', title: 'College: the core', here: 'You know the basics and want what a degree in the subject covers.', note: 'The courses every degree in the subject requires. Each course also stands on its own.', bySubject: { biology: { here: 'You know the basics and want what a biology degree covers.', note: 'The three subjects every biology degree requires. Each course also stands on its own.' } } },
  { key: 'college-further', title: 'College: going further', here: 'You have the core and want one subject in depth.', note: 'One subject taken further, for students who have the core behind them.' },
  { key: 'graduate', title: 'Graduate school and beyond', here: 'You want to read the current research and see the open questions.', note: 'Courses that go all the way to current research.' },
];

/** The band a course belongs to, derived from its tier. */
export function stageOf(c: Pick<Course, 'tier' | 'ladderStep'>): string {
  switch (c.tier) {
    case 'families': return 'ages-5-10';
    case 'highschool': return c.ladderStep === 1 ? 'grade-7' : 'high-school';
    case 'foundation': return 'starting-college';
    case 'core': return 'college-core';
    case 'elective': return 'college-further';
    case 'advanced': return 'graduate';
  }
}

/** A level's lines for one subject: its own wording where it has one, else the shared wording. */
export function stageFor(s: Stage, subject?: string): Stage {
  const o = subject ? s.bySubject?.[subject] : undefined;
  return o ? { ...s, title: o.title ?? s.title, here: o.here ?? s.here, note: o.note ?? s.note } : s;
}

/** The words for a course's level, everywhere a course is labelled: "Grade 7", "Middle school",
 *  "High school", "High school, AP level", "Starting college", ... Psychology's grade 7 course
 *  (Brain and Behavior) reads "Middle school"; a course with a `levelNote` adds it after the band. */
export function courseLevelLabel(c: Pick<Course, 'tier' | 'ladderStep' | 'subject' | 'levelNote'>): string {
  const key = stageOf(c);
  const st = STAGES.find((s) => s.key === key)!;
  const base = stageFor(st, c.subject ?? 'biology').title;
  return c.levelNote ? `${base}, ${c.levelNote}` : base;
}

/** The short level note for a course card, where the band's name alone would mislead: "AP level" on
 *  Psychology, "Middle school" on Brain and Behavior (which sits in the Grade 7 band). */
export function courseCardNote(c: Pick<Course, 'tier' | 'ladderStep' | 'subject' | 'levelNote'>): string | undefined {
  if (c.levelNote) return c.levelNote;
  return c.subject === 'psychology' && stageOf(c) === 'grade-7' ? 'Middle school' : undefined;
}
