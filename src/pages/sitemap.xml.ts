import type { APIContext } from 'astro';
import { PATHS } from '../data/paths';
import { getCollection } from '../lib/content';
import { METHODS, methodHref } from '../data/methods';
import { methodCourses } from '../lib/method-courses';
import { SETS as MCAT_SETS } from '../lib/mcat';
import { firstFilms } from '../lib/films';
import { PAGE_DATES, captionsDate, ideaDate, lessonDate } from '../lib/page-dates';
import { filmUploadDate } from '../lib/film-dates';
import { SITE_ORIGIN } from '../lib/site-host.mjs';
import { allIdeas } from '../lib/hop';
import { learnerCourses } from '../lib/calendar/data';
import { recordFor } from '../lib/production-record';
import { navSubjects } from '../lib/nav-subjects';
import { MILESTONES } from '../data/updates';
import updatesPRs from '../data/updates-prs.json';

/**
 * Hand-rolled sitemap (no @astrojs/sitemap — Astro deps are pinned). Lists the
 * static pages plus every non-draft lesson, using the canonical `site` from
 * astro.config.mjs. Prerendered to /sitemap.xml at build time.
 */
export async function GET(context: APIContext): Promise<Response> {
  const base = (context.site?.href ?? SITE_ORIGIN).replace(/\/$/, '');
  const lessons = (await getCollection('lessons')).filter((l) => !l.data.draft);
  // A course page exists only once the course has a published lesson.
  const courses = [...new Set(lessons.map((l) => l.data.course))];
  // Only dates that are known: a page's own file, lesson, film or idea record, as git last saw its content
  // change (scripts/page-dates.mjs). A page with no date gets no <lastmod>.
  const lastmod = new Map<string, string>(PAGE_DATES);
  const later = (path: string, date?: string) => { if (date && date > (lastmod.get(path) ?? '')) lastmod.set(path, date); };
  const films = await firstFilms();
  const ideas = await allIdeas();
  for (const f of films) later(f.href, [filmUploadDate(f).slice(0, 10), captionsDate(f.captions) ?? ''].sort().at(-1));
  for (const m of METHODS) if (m.film) later(methodHref(m.slug), [filmUploadDate(m.film).slice(0, 10), captionsDate(m.film.captions) ?? ''].sort().at(-1));
  for (const i of ideas) later(`/ideas/${i.id}/`, ideaDate(i.id));
  for (const { data } of lessons) {
    const record = recordFor(data.slug);
    const date = [record?.levelUp?.shipped, record?.sideHops?.updated, lessonDate(data.slug)].filter(Boolean).sort().at(-1);
    // Course pages list these lessons and their times; the calendar plans them. The course catalog and home list the courses.
    for (const path of [`/lessons/${data.slug}/`, `/courses/${data.course}/`, `/calendar/student/${data.course}/`, `/calendar/teacher/${data.course}/`, '/courses/', '/']) later(path, date);
  }
  const updatesDate = [updatesPRs.at(-1)?.d, ...MILESTONES.map((m) => m.date)].filter(Boolean).sort().at(-1);
  later('/updates/', updatesDate);
  const paths = [
    '/', ...(await navSubjects()).map((s) => s.href), '/courses/', '/about/', '/updates/', '/fun/', '/play/', '/contact/', '/license/',
    '/math-toolkit/', '/privacy/', '/hex/', '/contributors/',
    '/parents/', '/teachers/', '/teachers/talk-notes/', '/teachers/demo/', '/teachers/how-its-built/',
    '/teachers/do-it-yourself/', '/teachers/checklist/', '/teachers/sources/', '/teachers/talk/',
    '/teachers/life-science/', '/teachers/biology/',
    '/teach/', '/teach/privacy/',
    '/mcat/', '/mcat/diagnostic/', '/mcat/practice/', ...MCAT_SETS.map((s) => `/mcat/${s.id}/`),
    '/paths/', ...PATHS.map((p) => `/paths/${p.id}/`),
    ...courses.map((c) => `/courses/${c}/`),
    ...lessons.map((l) => `/lessons/${l.data.slug}/`),
    '/methods/', ...METHODS.map((m) => methodHref(m.slug)), ...methodCourses(lessons).map((c) => methodHref(c.slug)),
    // One film page per lesson: its first (the opening film, or films[0] where a lesson has no opening film).
    // Further films (/watch/<lesson>/<film-id>/) stay live, indexable and linked, but are left out here: on 2026-12-24
    // Google had about 1,170 pages found and not crawled, psychology lessons and course pages among them, and film
    // pages filled much of that queue.
    '/films/', ...films.map((f) => f.href),
    // The calendar (approved 2026-11-22). Its email-design preview stays out: it is a design page, not a tool.
    '/calendar/', '/calendar/parent/', '/calendar/student/', '/calendar/student/mcat/', '/calendar/teacher/',
    ...(await learnerCourses()).flatMap((c) => [`/calendar/student/${c.s}/`, `/calendar/teacher/${c.s}/`]),
    // Find an idea, and one page per idea the hop graph holds.
    // The map: every subject, level and course on one page, and where the subjects meet (2026-12-17).
    '/ideas/', '/ideas/map/', '/start/', ...ideas.map((i) => `/ideas/${i.id}/`),
  ];
  const body =
    '<?xml version="1.0" encoding="UTF-8"?>\n' +
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    paths.map((p) => {
      const date = lastmod.get(p);
      const loc = new URL(p, base).href.replace(/&/g, '&amp;');
      return `  <url><loc>${loc}</loc>${date ? `<lastmod>${date}</lastmod>` : ''}</url>`;
    }).join('\n') +
    '\n</urlset>\n';
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
