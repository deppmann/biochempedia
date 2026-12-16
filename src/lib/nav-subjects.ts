/* The subjects the header offers (2026-12-16). A subject is listed only when it has a visible course
   with at least one published lesson, which is exactly when its front page (/<subject>/) is built.
   Names and one-line descriptions come from src/data/subjects.ts; nothing is typed here. A subject that
   is not built yet ("coming") never appears. Read once per build and shared by every page. */
import { getCollection } from './content';
import { COURSES, subjectOf } from '../data/courses';
import { SUBJECTS, SUBJECT_LINES, subjectHref } from '../data/subjects';

export interface NavSubject { key: string; name: string; href: string; line: string }

let cached: Promise<NavSubject[]> | undefined;

export function navSubjects(): Promise<NavSubject[]> {
  cached ??= (async () => {
    const lessons = await getCollection('lessons', ({ data }) => import.meta.env.DEV || !data.draft);
    const withLessons = new Set(lessons.map((l) => l.data.course));
    const have = new Set(COURSES.filter((c) => withLessons.has(c.slug)).map((c) => subjectOf(c)));
    return SUBJECTS.filter((s) => have.has(s.key as never)).map((s) => ({
      key: s.key, name: s.name, href: subjectHref(s.key), line: SUBJECT_LINES[s.key] ?? '',
    }));
  })();
  return cached;
}
