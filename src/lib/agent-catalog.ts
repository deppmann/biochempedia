/* The site's catalog in a form AI agents can read: courses, units and lessons, with a one-line
   summary and two links per lesson (the page, and its plain Markdown copy, /lessons/<slug>.md,
   written after the build by scripts/agent-markdown.mjs). Feeds /catalog.json and /llms.txt. */
import { getCollection } from './content';
import { COURSES, unitsFor, courseHref, subjectOf } from '../data/courses';
import { SUBJECTS, SUBJECT_LINES, subjectHref } from '../data/subjects';
import { courseLevelLabel } from '../data/stages';
import { wholeMinutes } from './reading-time';
import REWRITTEN from '../data/recently-rewritten.json';
import LINKS from '../data/lesson-links.json';
import { SITE_ORIGIN } from './site-host.mjs';

export const SITE = SITE_ORIGIN;

const rewritten = new Map((REWRITTEN as { slug: string; date: string }[]).map((r) => [r.slug, r.date]));
/** "Before this" and "After this" from src/data/lesson-links.json (drafted offline by a model, then checked). */
const links = LINKS.lessons as Record<string, { before: { slug: string }[]; after: { slug: string }[] }>;

export interface AgentLesson {
  slug: string; title: string; summary: string; url: string; markdown: string;
  minutes?: number; objectives: string[]; rewritten?: string;
  /** Lessons to review first and to study next, by slug. */
  reviewFirst?: string[]; studyNext?: string[];
}
export interface AgentCourse {
  slug: string; title: string; tagline: string; tier: string; level: string; mcat: boolean; url: string;
  /** The subject's key (see AgentSubject); its page is at /<subject>/. */
  subject: string;
  units: { name: string; lessons: AgentLesson[] }[];
}

export interface AgentSubject { key: string; name: string; url: string; line: string; courses: string[] }

/** The subjects that have at least one course in `courses`, in the site's subject order, each with its course slugs. */
export function agentSubjects(courses: AgentCourse[]): AgentSubject[] {
  return SUBJECTS.filter((s) => courses.some((c) => c.subject === s.key)).map((s) => ({
    key: s.key, name: s.name, url: SITE + subjectHref(s.key), line: SUBJECT_LINES[s.key] ?? '',
    courses: courses.filter((c) => c.subject === s.key).map((c) => c.slug),
  }));
}

export async function agentCatalog(): Promise<AgentCourse[]> {
  const all = (await getCollection('lessons')).filter((l) => !l.data.draft);
  const live = new Set(all.map((l) => l.data.slug));
  const slugs = (xs?: { slug: string }[]) => { const out = (xs ?? []).map((x) => x.slug).filter((s) => live.has(s)); return out.length ? out : undefined; };
  return COURSES.map((c) => {
    const mine = all.filter((l) => l.data.course === c.slug);
    return {
      slug: c.slug, title: c.title, tagline: c.tagline, tier: c.tier, level: courseLevelLabel(c),
      mcat: !!c.mcat, url: SITE + courseHref(c.slug), subject: subjectOf(c),
      units: unitsFor(c, mine).map((u) => ({
        name: u.name,
        lessons: u.entries.map(({ l }) => ({
          slug: l.data.slug,
          title: l.data.title,
          summary: l.data.summary,
          url: `${SITE}/lessons/${l.data.slug}/`,
          markdown: `${SITE}/lessons/${l.data.slug}.md`,
          minutes: wholeMinutes(l),
          objectives: l.data.objectives ?? [],
          rewritten: rewritten.get(l.data.slug),
          reviewFirst: slugs(links[l.data.slug]?.before),
          studyNext: slugs(links[l.data.slug]?.after),
        })),
      })),
    };
  }).filter((c) => c.units.some((u) => u.lessons.length > 0));
}
