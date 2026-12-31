/* Hopping, at build time: what the hop sentence on a lesson and the pages under /ideas/ show.

   Everything here is joined from files when the site is built: the hop graph (src/lib/topic-graph.ts),
   each lesson's own short versions at other levels (frontmatter explainLevels), the hand-picked
   ladder links on school lessons (frontmatter ladder, activity.stepUp), reading time, films and
   practice-question counts. No model runs and nothing is fetched when someone visits.

   The words are in hop-words.mjs; this file only gathers facts. */
import { getCollection } from './content';
import { COURSES, courseOf, subjectOf, laneOf } from '../data/courses';
import crossLinks from '../data/cross-links.json';
import { SUBJECTS } from '../data/subjects';
import { stageOf } from '../data/stages';
import { SETS as MCAT_SETS } from './mcat';
import { wholeMinutes } from './reading-time';
import { timeWords, filmCount } from './time-words.mjs';
import { filmCatalog } from './film-catalog';
import { makeGates } from './short-gates.mjs';
import { concept, concepts, hops, ladder, usedBy, filmsFor, areaName, areas, stageRank, type LadderRung, type JoinedFilm } from './topic-graph';
import { alsoSeenLine, lessonSentence, authoredLinks, inSentence, maskOf, QUICK_DOWN, QUICK_DOWN_BY_COURSE, QUICK_UP, QUICK_NAME, quickName, readTime } from './hop-words.mjs';

export interface Rung {
  slug: string;
  title: string;
  /** The lesson, at the section that teaches the idea when the graph names one. */
  href: string;
  course: string;
  courseTitle: string;
  /** The course's level note ("AP level"), when it has one: the ladder's facts line prints it after the course title. */
  levelNote?: string;
  /** The course's subject, and its name, so a ladder that crosses subjects can say so. */
  subject: string;
  subjectName: string;
  rank: number;
  /** What this level adds, from the graph. */
  adds?: string;
  minutes?: number;
  /** The minutes in words, films said to be inside them (src/lib/time-words.mjs). */
  time?: string;
  /** The idea's first film from this lesson. */
  film?: { href: string; seconds: number; title: string };
  /** The lesson's own films, when none of them is filed under this idea: the row then gives their total. */
  ownFilms?: { href: string; n: number; seconds: number };
  /** MCAT-style practice questions on this lesson. */
  questions: number;
  /** Virginia standards codes, on school lessons and activities. */
  sol: string[];
  /** Not a rung of the idea in the graph: a lesson picked by hand for the lesson being read, drawn at its level. */
  also?: boolean;
}
export interface Idea {
  id: string;
  name: string;
  /** The name as it reads inside a sentence. */
  short: string;
  blurb: string;
  area: string;
  areaName: string;
  aliases: string[];
  /** Levels with a lesson, as a bit mask (bit 0 = ages 5 to 10). */
  mask: number;
  rungs: Rung[];
  near: { id: string; name: string; short: string; why: string; mask: number }[];
  uses: Rung[];
  films: JoinedFilm[];
  /** "Play the ladder": present when the idea has films at two or more levels. */
  play?: { href: string; n: number; minutes: number; from: number; to: number };
}

interface Facts { minutes?: number; time?: string; questions: number; sol: string[]; unit: string; rank: number; data: any; body: string }

let factsCache: Promise<Map<string, Facts>> | undefined;
/** Per live lesson: reading time, practice questions, standards codes, unit and frontmatter. */
export function lessonFacts(): Promise<Map<string, Facts>> {
  factsCache ??= (async () => {
    const out = new Map<string, Facts>();
    const unitOf = new Map<string, string>();
    for (const c of COURSES) for (const u of c.units) for (const s of u.slugs) unitOf.set(s, u.name);
    const passage = new Map<string, number>();
    for (const st of MCAT_SETS) for (const q of st.questions) passage.set(q.lesson.slug, (passage.get(q.lesson.slug) ?? 0) + 1);
    for (const l of await getCollection('lessons', ({ data }) => !data.draft)) {
      const d = l.data as any;
      const tier = courseOf(d.course).tier;
      const own = tier !== 'highschool' && tier !== 'families' ? (d.mcatQuestions?.length ?? 0) : 0;
      out.set(d.slug, {
        // The whole lesson (reading, films, Side Hops): the same figure course cards and the time box print.
        minutes: wholeMinutes(l as any),
        time: timeWords(wholeMinutes(l as any), filmCount(d), tier === 'families'),
        questions: own + (passage.get(d.slug) ?? 0),
        sol: d.ladder?.sol ?? d.activity?.sol ?? [],
        unit: unitOf.get(d.slug) ?? '',
        rank: stageRank(stageOf(courseOf(d.course))),
        data: d,
        body: (l as any).body ?? '',
      });
    }
    return out;
  })();
  return factsCache;
}

let filmsCache: Promise<Map<string, { href: string; n: number; seconds: number }>> | undefined;
/** Per lesson: its first film's page, how many films it has and their seconds together. */
function lessonFilms() {
  filmsCache ??= filmCatalog().then((all) => {
    const out = new Map<string, { href: string; n: number; seconds: number }>();
    for (const f of all) {
      if (!f.lesson || !['first', 'second', 'series'].includes(f.kind)) continue;
      const o = out.get(f.lesson);
      if (o) { o.n += 1; o.seconds += f.durationSec; } else out.set(f.lesson, { href: f.href, n: 1, seconds: f.durationSec });
    }
    return out;
  });
  return filmsCache;
}

async function toRung(r: Pick<LadderRung, 'slug' | 'title' | 'href' | 'course' | 'courseTitle' | 'rank' | 'adds'> & { films?: JoinedFilm[] }): Promise<Rung> {
  const f = (await lessonFacts()).get(r.slug);
  const film = r.films?.[0];
  const own = film ? undefined : (await lessonFilms()).get(r.slug);
  return {
    slug: r.slug, title: r.title, href: r.href, course: r.course, courseTitle: r.courseTitle, rank: r.rank, adds: r.adds, ...(courseOf(r.course).levelNote ? { levelNote: courseOf(r.course).levelNote } : {}),
    subject: subjectOf(courseOf(r.course)), subjectName: SUBJECTS.find((s) => s.key === subjectOf(courseOf(r.course)))?.name ?? 'Biology',
    minutes: f?.minutes, time: f?.time, questions: f?.questions ?? 0, sol: f?.sol ?? [],
    ...(film ? { film: { href: film.href, seconds: Math.round(film.durationSec), title: film.title } } : own ? { ownFilms: own } : {}),
  };
}

/* "Play the ladder": an idea's films in order from the simplest level to the deepest, as a run with
   a stated end. The run page is the film library's: /films/run/?idea=<id> plays them one at a time,
   says how many films and minutes it holds and where it ends, and waits for the viewer between
   films (src/lib/film-run.ts). The films it plays are those of playable() below, so the link's
   count, /ideas/film-runs.json, /films/idea/<id>.json and the run itself always agree. */
export const PLAY_LADDER = true;
export const playHref = (id: string) => `/films/run/?idea=${encodeURIComponent(id)}`;
/** A film a run plays: one that teaches the idea and has its own page. An ages 5 to 10 film shows a
 *  grown-up how to set up an activity, so it is not one. */
export const playable = (f: JoinedFilm): boolean => f.kind !== 'activity' && f.href.startsWith('/watch/');
/** An idea's playable films, simplest level first (the order of the run). */
export const runOf = (films: JoinedFilm[]): JoinedFilm[] => films.filter(playable).sort((a, b) => a.rank - b.rank);

const ideaCache = new Map<string, Promise<Idea | undefined>>();
const maskCache = new Map<string, Promise<number>>();
const maskFor = (id: string): Promise<number> => {
  if (!maskCache.has(id)) maskCache.set(id, ladder(id).then((rs) => maskOf([...new Set(rs.map((r) => r.rank))])));
  return maskCache.get(id)!;
};

/** One idea with its ladder, simplest first, gaps said in words. undefined when no live lesson teaches it. */
export function idea(id: string): Promise<Idea | undefined> {
  if (!ideaCache.has(id)) ideaCache.set(id, (async () => {
    const c = concept(id);
    if (!c) return undefined;
    const rungs = await Promise.all((await ladder(id)).map(toRung));
    if (!rungs.length) return undefined;
    const short = inSentence(id, c.short ?? c.name);
    const ranks = [...new Set(rungs.map((r) => r.rank))].sort((a, b) => a - b);
    const films = await filmsFor(id);
    const run = runOf(films);
    const filmRanks = [...new Set(run.map((f) => f.rank))].sort((a, b) => a - b);
    const near = [];
    for (const n of c.near) {
      const t = concept(n.id);
      const m = t ? await maskFor(n.id) : 0;
      if (t && m) near.push({ id: n.id, name: t.name, short: inSentence(n.id, t.short ?? t.name), why: n.why, mask: m });
    }
    return {
      id, name: c.name, short, blurb: c.blurb, area: c.area, areaName: areaName(c.area), aliases: c.aliases,
      mask: maskOf(ranks), rungs, near,
      uses: await Promise.all((await usedBy(id)).map(toRung)),
      films,
      ...(PLAY_LADDER && filmRanks.length > 1 ? { play: { href: playHref(id), n: run.length, minutes: Math.max(1, Math.round(run.reduce((t, f) => t + f.durationSec, 0) / 60)), from: filmRanks[0], to: filmRanks[filmRanks.length - 1] } } : {}),
    };
  })());
  return ideaCache.get(id)!;
}

/** Every idea that has a live lesson, in the graph's order (by area). */
export async function allIdeas(): Promise<Idea[]> {
  return (await Promise.all(concepts.map((c) => idea(c.id)))).filter((x): x is Idea => Boolean(x));
}
export { areas };

// ------------------------------------------------------------------ one lesson

export interface Quick {
  key: string;
  /** "The grade 7 version" */
  label: string;
  time: string;
  paras: string[];
}
type Seg = { t: string; href?: string; quick?: string; k?: string; short?: boolean };
export interface LessonHop {
  slug: string;
  title: string;
  rank: number;
  ideas: (Idea & { sideways: { id: string; name: string; why: string; lesson?: { title: string; href: string; rank: number; subject?: string } }[] })[];
  lines: { teaches: Seg[]; simpler?: Seg[]; deeper?: Seg[]; next?: Seg[] };
  /** The short version that opens under the sentence. */
  quickDown?: Quick;
  /** The other short versions, listed inside the panel. */
  quickRest: Quick[];
  /** "See every level", or "See nearby ideas" when every idea here is taught at one level only. */
  more: string;
  /** Hand-picked ladder links the graph does not already show, so none is lost. */
  extra: { label: string; items: { title: string; href: string }[] }[];
  /** Levels (0 ages 5 to 10, 1 grade 7, 2 high school, 3 college, 4 graduate) where a hand-picked lesson exists,
   *  so a ladder does not say "no lesson" there. */
  also: number[];
  /** Titles of the lessons a reader can hop here from, for the arrival line. */
  from: Record<string, string>;
  /** "Also seen as: …": the same idea, or one next door, in another subject (src/data/cross-links.json). */
  alsoSeen?: Seg[];
}

const paras = (t: string) => t.split(/\n\n+/).map((p) => p.trim()).filter(Boolean);
function quick(levels: { level: string; text: string }[] | undefined, key: string | null | undefined, subject?: string): Quick | undefined {
  const l = key ? levels?.find((x) => x.level === key) : undefined;
  if (!l || !key) return undefined;
  return { key, label: (quickName(key, subject) as string[] | undefined)?.[0] ?? l.level, time: readTime(l.text.split(/\s+/).length), paras: paras(l.text) };
}

/** A hop link from one lesson to another: the top of the lesson, carrying where the reader came from. */
export const hopHref = (to: string, from: string) => `/lessons/${to}/?from=${from}`;

/* The gates on short versions (src/lib/short-gates.mjs), built once for all lessons: the live lessons' bold terms
   and each lesson's ladder decide which short versions are offered and under which word. */
type ShortLevel = { level: string; label?: string; text: string };
let gatesCache: Promise<ReturnType<typeof makeGates>> | undefined;
function shortGates() {
  gatesCache ??= (async () => {
    const facts = await lessonFacts();
    const ladders = new Map<string, string[]>();
    for (const slug of facts.keys()) {
      const id = (await hops(slug))[0]?.id;
      ladders.set(slug, id ? (await ladder(id)).map((r) => r.slug) : []);
    }
    return makeGates({
      lessons: new Map([...facts.entries()].map(([s, f]) => [s, { title: f.data.title as string, rank: f.rank, subject: subjectOf(courseOf(f.data.course)), body: f.body }])),
      courses: COURSES.map((c) => c.title),
      ladderSlugs: (s: string) => ladders.get(s) ?? [],
      downKey: (s: string) => { const f = facts.get(s)!; return QUICK_DOWN_BY_COURSE[f.data.course as keyof typeof QUICK_DOWN_BY_COURSE] ?? QUICK_DOWN[f.rank]; },
    });
  })();
  return gatesCache;
}
/** A lesson's short versions without the ones gate 1 (the catalog screen) hides. Every page that lists them uses this. */
export async function shownLevels<T extends ShortLevel>(slug: string, levels: T[] | undefined): Promise<T[]> {
  return (await shortGates()).shown(slug, levels ?? []) as T[];
}

const hopCache = new Map<string, Promise<LessonHop | undefined>>();
/** Everything the hop sentence and its panel show on one lesson. undefined for a lesson that is not live. */
export function lessonHop(slug: string): Promise<LessonHop | undefined> {
  if (!hopCache.has(slug)) hopCache.set(slug, (async () => {
    const facts = await lessonFacts();
    const me = facts.get(slug);
    if (!me) return undefined;
    const d = me.data;
    const course = courseOf(d.course);
    const rank = stageRank(stageOf(course));
    const lessons = new Map([...facts.entries()].map(([s, f]) => [s, { title: f.data.title as string, rank: f.rank, order: f.data.order as number | undefined, ladder: f.data.ladder, activity: f.data.activity }]));
    const authored = authoredLinks(slug, lessons);
    // The gates on short versions: a catalog-like one is dropped, and the one a level down is "Simpler" or "Short summary".
    const gates = await shortGates();
    const levels = gates.shown(slug, d.explainLevels) as ShortLevel[];
    const downKey = QUICK_DOWN_BY_COURSE[d.course as keyof typeof QUICK_DOWN_BY_COURSE] ?? QUICK_DOWN[rank];
    const quickStatus = gates.statuses(slug, d.explainLevels).get(downKey ?? '')?.status === 'summary' ? 'summary' : 'simpler';
    const said = lessonSentence(await hops(slug), { slug, title: d.title, rank, course: course.slug, courseTitle: course.title, explainLevels: levels, authored, subject: subjectOf(course), levelNote: course.levelNote, subjectOf: (s: string) => { const f = facts.get(s); return f ? subjectOf(courseOf(f.data.course)) : undefined; }, quickStatus });
    const mine = said.ideas as Awaited<ReturnType<typeof hops>>;
    const ideas: LessonHop['ideas'] = [];
    const from: Record<string, string> = {};
    for (const h of mine) {
      const v = await idea(h.id);
      if (!v) continue;
      for (const r of v.rungs) if (r.slug !== slug) from[r.slug] = r.title;
      const sideways = h.sideways.map((s) => {
        if (s.to) from[s.to.slug] = s.to.title;
        return { id: s.id, name: s.name, why: s.why, ...(s.to ? { lesson: { title: s.to.title, href: hopHref(s.to.slug, slug), rank: s.to.rank, subject: facts.get(s.to.slug) ? subjectOf(courseOf(facts.get(s.to.slug)!.data.course)) : undefined } } : {}) };
      });
      ideas.push({ ...v, sideways });
    }
    // A hand-picked lesson the sentence names that is not a rung of the main idea is drawn on that
    // idea's ladder at its level, so the sentence and the ladder never disagree.
    if (ideas.length && said.also.length) {
      const added: Rung[] = [];
      for (const x of said.also as { slug: string; title: string; rank: number }[]) {
        const f = facts.get(x.slug);
        if (!f || ideas[0].rungs.some((r) => r.slug === x.slug)) continue;
        const c = courseOf(f.data.course);
        added.push({ ...(await toRung({ slug: x.slug, title: x.title, href: `/lessons/${x.slug}/`, course: c.slug, courseTitle: c.title, rank: x.rank })), also: true });
        from[x.slug] = x.title;
      }
      ideas[0] = { ...ideas[0], rungs: [...ideas[0].rungs, ...added].sort((a, b) => a.rank - b.rank) };
    }
    const mySubject = subjectOf(course);
    const quickDown = quick(levels, said.quickDown, mySubject);
    const more = said.more;
    const lines = said.lines as LessonHop['lines'];

    const rest = [QUICK_UP[rank], rank === 1 ? 'bio2' : null, 'eli5']
      .filter((k, i, a) => k && k !== quickDown?.key && a.indexOf(k) === i)
      .map((k) => quick(levels, k, mySubject))
      .filter((q): q is Quick => Boolean(q));

    const shown = new Set([slug, ...ideas.flatMap((i) => i.rungs.map((r) => r.slug))]);
    const titled = (label: string, slugs: string[] = []) => {
      const items = [];
      for (const s of slugs) {
        const f = facts.get(s);
        if (f && !shown.has(s)) { items.push({ title: f.data.title as string, href: hopHref(s, slug) }); shown.add(s); from[s] = f.data.title; }
      }
      return items.length ? [{ label, items }] : [];
    };
    // Hand-picked links that are not on these ladders: close to the idea, not claimed as the same idea.
    const extra: LessonHop['extra'] = [];
    const also: number[] = [];
    for (const [label, band, ranks] of [['at grade 7', 1, [1]], ['at high school', 2, [2]], ['at college', 3, [3, 4, 5]]] as const) {
      const list = [...authored.down, ...authored.up].filter((x) => (ranks as readonly number[]).includes(x.rank));
      if (list.length) also.push(band);
      extra.push(...titled(`Also ${label}`, list.map((x) => x.slug)));
    }
    // The same idea in another subject: read from src/data/cross-links.json, whose links were each read in both lessons.
    const lessonOf = (s: string) => {
      const f = facts.get(s);
      if (!f) return undefined;
      const c = courseOf(f.data.course);
      return { title: f.data.title as string, rank: f.rank, lane: laneOf(c), subject: subjectOf(c) };
    };
    const crossOut = (crossLinks.lessons as Record<string, { kind: 'same' | 'near'; to: string; name?: string }[]>)[slug];
    const alsoSeen = alsoSeenLine(crossOut, { rank, lane: laneOf(course) }, lessonOf, (to: string) => hopHref(to, slug)) ?? undefined;
    for (const x of crossOut ?? []) { const l = lessonOf(x.to); if (l) from[x.to] = l.title; }
    return { slug, title: d.title, rank, ideas, lines, quickDown, quickRest: rest, more, extra, also, from, alsoSeen };
  })());
  return hopCache.get(slug)!;
}
