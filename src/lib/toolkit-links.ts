/* Which subjects' lessons send readers to each section of /math-toolkit/, read from the lessons when the site is
   built (heartbeat ideas, 2026-12-26 and 2026-12-31), and which lessons lean on percentages enough to offer that
   section. Nothing is typed by hand. */
import { getCollection } from './content';
import { courseOf, subjectOf, type CourseSubject } from '../data/courses';

const plain = (body: string) => body.replace(/\{\/\*[\s\S]*?\*\/\}/g, '').replace(/^import .*$/gm, '');

/** Percentages and rates in a lesson's text. */
export const rateCount = (body: string): number =>
  (plain(body).match(/\d\s?%|\bpercent(?:age)?\b|\bper (?:1,000|10,000|100,000)\b/g) ?? []).length;

/** A sociology lesson with at least this many offers "Percentages and rates": about 20 of them. */
export const RATES_MIN = 10;
export const offersRates = (l: { data: { course: string }; body?: string }): boolean =>
  subjectOf(courseOf(l.data.course)) === 'sociology' && rateCount(l.body ?? '') >= RATES_MIN;

/** Section anchor -> the subjects whose live lessons link to it, in the site's order. */
export async function toolkitSubjects(): Promise<Map<string, CourseSubject[]>> {
  const found = new Map<string, Set<CourseSubject>>();
  const add = (key: string, s: CourseSubject) => { if (!found.has(key)) found.set(key, new Set()); found.get(key)!.add(s); };
  for (const l of await getCollection('lessons', ({ data }) => !data.draft)) {
    const s = subjectOf(courseOf(l.data.course));
    const body = plain(l.body ?? '');
    for (const m of body.matchAll(/toolkit=\{\[([^\]]*)\]\}/g)) for (const k of m[1].matchAll(/["']([a-z-]+)["']/g)) add(k[1], s);
    for (const m of body.matchAll(/\/math-toolkit\/#([a-z-]+)/g)) add(m[1], s);
    // The generated practice on these lessons links to "Units and prefixes" (PhysicsPractice.astro).
    if (/<PhysicsPractice\b/.test(body)) add('units', s);
    if (offersRates(l)) add('percentages', s);
  }
  const order: CourseSubject[] = ['biology', 'psychology', 'sociology', 'physics'];
  return new Map([...found].map(([k, v]) => [k, order.filter((s) => v.has(s))]));
}
