/* The map (/ideas/map/, 2026-12-17): what the page shows, gathered once at build time from data the site
   already keeps. Nothing here is typed by hand: the levels come from stages.ts, the subjects and their gap
   lines from the subject table, the courses and lesson counts from the catalog, the links between subjects
   from src/data/cross-links.json (each read in both lessons) and the ideas taught in more than one subject
   from the topic graph's core lessons. scripts/check-map.mjs reads the built page and fails if a course or
   lesson on it does not exist, or if a live course is missing from the ladders or shown twice. */
import { getCollection } from './content';
import { COURSES, courseOf, laneOf, subjectOf, type Course, type CourseLane } from '../data/courses';
import { STAGES, stageOf, stageFor, courseCardNote } from '../data/stages';
import { lookOf } from '../data/subjects';
import { homeData } from '../components/home/data';
import { allIdeas, type Idea } from './hop';
import { levelShort, levelLabel, andList, rank1Subject, LEVEL_KEYS, LANE_ORDER } from './hop-words.mjs';
import crossLinks from '../data/cross-links.json';

/** The order subject lanes are compared in: the order "Also seen as" names them (hop-words.mjs). */
export const LANES = LANE_ORDER as CourseLane[];
const LANE_NAME: Record<CourseLane, string> = { biology: 'Biology', neuroscience: 'Neuroscience', psychology: 'Psychology', sociology: 'Sociology', physics: 'Physics' };
export const laneName = (l: CourseLane) => LANE_NAME[l];
/** The subject a lane belongs to (its colour and page), read from the courses in it: neuroscience is inside biology. */
export const laneSubject = (l: CourseLane): string => subjectOf(COURSES.find((c) => laneOf(c) === l) ?? { subject: l === 'psychology' ? 'psychology' : 'biology' });

/** "Introductory Psychology" not "Introductory Psychology: …": a long title is cut at its subtitle, as the hop sentence does. */
export const shortTitle = (t: string) => t.split(/: | — /)[0];

export interface MapCourse { slug: string; title: string; lessons: number; count: string; note?: string; lane?: string; laneKey: CourseLane }
export interface MapCell { subject: string; gap?: string; courses: MapCourse[] }
export interface MapRow { key: string; rank: number; title: string; cells: MapCell[] }
export interface MapSubject { key: string; name: string; line: string; glyph: string; courses: number; lessons: number }

export interface PairLesson { slug: string; title: string; course: string; courseTitle: string; level: string; lane: CourseLane }
export interface CrossPair { a: PairLesson; b: PairLesson; kind: 'same' | 'near'; name?: string }
export interface CoursePair { id: string; a: Course; b: Course; pairs: CrossPair[]; same: number }

export interface IdeaCell { lane: CourseLane; lessons: { title: string; href: string; courseTitle: string }[] }
export interface IdeaRow { rank: number; label: string; cells: IdeaCell[] }
export interface MapIdea { id: string; name: string; blurb: string; lanes: CourseLane[]; levels: number; rows: IdeaRow[]; lanesText: string; glyph: string }

const countWords = (c: Course, n: number) => `${n} ${c.tier === 'families' ? (n === 1 ? 'activity' : 'activities') : (n === 1 ? 'lesson' : 'lessons')}`;

/** A small picture of an idea across subjects: one short ladder per lane, a rung where a lesson teaches it.
 *  Picture only (aria-hidden); the words beside it name the subjects. */
function laneGlyph(ranks: Record<CourseLane, number[]>): string {
  const y = (r: number) => 40 - r * 5.6;
  let s = '';
  LANES.forEach((l, i) => {
    const x = 4 + i * 14;
    const on = ranks[l].length > 0;
    const subj = laneSubject(l);
    s += `<g class="im-g-lane${on ? '' : ' im-g-off'}${l !== subj ? ' im-g-inner' : ''}" style="--subj: var(--subj-${subj})">`
      + `<line x1="${x}" y1="3" x2="${x}" y2="43"/><line x1="${x + 8}" y1="3" x2="${x + 8}" y2="43"/>`
      + ranks[l].map((r) => `<line class="im-g-rung" x1="${x}" y1="${y(r).toFixed(1)}" x2="${x + 8}" y2="${y(r).toFixed(1)}"/>`).join('')
      + '</g>';
  });
  const width = 14 * LANES.length + 2;
  return `<svg class="im-glyph" viewBox="0 0 ${width} 46" width="${Math.round(width * 36 / 46)}" height="36" aria-hidden="true" focusable="false">${s}</svg>`;
}

let cache: ReturnType<typeof build> | undefined;
export const mapData = () => (cache ??= build());

async function build() {
  const d = await homeData();
  const subjects: MapSubject[] = d.subjects.map((s) => ({
    key: s.key, name: s.name, line: lookOf(s.key).line, glyph: lookOf(s.key).glyph, courses: s.courses, lessons: s.lessons,
  }));

  /* The ladders: every level any subject has built, deepest first (up is deeper, as on every ladder on the site). */
  const spine = STAGES.filter((st) => d.cards.some((k) => stageOf(k.c) === st.key));
  const rows: MapRow[] = spine.map((st) => ({
    key: st.key,
    rank: LEVEL_KEYS.indexOf(st.key),
    title: st.title,
    cells: d.subjects.map((s) => {
      const row = s.rows.find((r) => r.key === st.key)!;
      return {
        subject: s.key,
        gap: row.gap,
        courses: row.cards.map((k) => ({
          slug: k.c.slug,
          title: k.c.title,
          lessons: k.lessons,
          count: countWords(k.c, k.lessons),
          note: courseCardNote(k.c),
          laneKey: laneOf(k.c),
          // A lane inside a subject (neuroscience, inside biology) is named on its courses, unless the title already says it.
          lane: laneOf(k.c) !== subjectOf(k.c) && !k.c.title.toLowerCase().includes(laneOf(k.c)) ? laneOf(k.c) : undefined,
        })),
      };
    }),
  })).reverse();
  /* The words a subject uses for a level ("Middle school" for psychology's grade 7 course). */
  const levelTitle = (stage: string, subject: string) => stageFor(STAGES.find((s) => s.key === stage)!, subject).title;

  /* Where the subjects meet: src/data/cross-links.json, one row per pair of lessons, grouped by the two courses. */
  const lessons = await getCollection('lessons', ({ data }) => import.meta.env.DEV || !data.draft);
  const visible = new Set(COURSES.map((c) => c.slug));
  const live = new Map(lessons.filter((l) => visible.has(l.data.course)).map((l) => [l.data.slug, l.data]));
  const order = new Map(COURSES.map((c, i) => [c.slug, i]));
  const lessonOf = (slug: string): PairLesson | undefined => {
    const l = live.get(slug);
    if (!l) return undefined;
    const c = courseOf(l.course);
    const rank = LEVEL_KEYS.indexOf(stageOf(c));
    return { slug, title: l.title, course: c.slug, courseTitle: c.title, level: levelShort(rank, subjectOf(c)), lane: laneOf(c) };
  };
  const seen = new Map<string, CrossPair>();
  for (const [from, links] of Object.entries(crossLinks.lessons as Record<string, { kind: 'same' | 'near'; to: string; name?: string }[]>)) {
    for (const x of links) {
      let a = lessonOf(from), b = lessonOf(x.to);
      if (!a || !b || a.lane === b.lane) continue;
      if ((order.get(a.course) ?? 0) > (order.get(b.course) ?? 0) || (a.course === b.course && a.slug > b.slug)) [a, b] = [b, a];
      const key = `${a.slug}|${b.slug}`;
      const had = seen.get(key);
      // A "same" link is listed on both sides; a neighbor may be listed from either side. Keep one row, "same" first.
      if (!had || (had.kind === 'near' && x.kind === 'same')) seen.set(key, { a, b, kind: x.kind, name: x.kind === 'near' ? x.name : undefined });
    }
  }
  const byCourses = new Map<string, CoursePair>();
  for (const p of seen.values()) {
    const id = `${p.a.course}--${p.b.course}`;
    if (!byCourses.has(id)) byCourses.set(id, { id, a: courseOf(p.a.course), b: courseOf(p.b.course), pairs: [], same: 0 });
    const g = byCourses.get(id)!;
    g.pairs.push(p);
    if (p.kind === 'same') g.same++;
  }
  const coursePairs = [...byCourses.values()]
    .map((g) => ({ ...g, pairs: g.pairs.sort((x, y) => (x.kind === y.kind ? 0 : x.kind === 'same' ? -1 : 1) || x.a.title.localeCompare(y.a.title)) }))
    .sort((x, y) => y.pairs.length - x.pairs.length || y.same - x.same || (order.get(x.a.slug)! - order.get(y.a.slug)!) || (order.get(x.b.slug)! - order.get(y.b.slug)!));

  /* One idea, more than one subject: ideas whose core lessons sit in two or more lanes, most lanes then most levels first. */
  const ideas: MapIdea[] = (await allIdeas())
    .map((i: Idea) => {
      const withLane = i.rungs.map((r) => ({ r, lane: laneOf(courseOf(r.course)) }));
      const lanes = LANES.filter((l) => withLane.some((x) => x.lane === l));
      const ranks = Object.fromEntries(LANES.map((l) => [l, [...new Set(withLane.filter((x) => x.lane === l).map((x) => x.r.rank))]])) as Record<CourseLane, number[]>;
      const levels = [...new Set(i.rungs.map((r) => r.rank))].sort((a, b) => b - a);
      const rs = rank1Subject(i.rungs);
      return {
        id: i.id,
        name: i.name,
        blurb: i.blurb,
        lanes,
        levels: levels.length,
        lanesText: andList(lanes.map((l) => l)),
        glyph: laneGlyph(ranks),
        rows: levels.map((rank) => ({
          rank,
          label: levelLabel(rank, rs),
          cells: lanes.map((lane) => ({
            lane,
            lessons: withLane.filter((x) => x.lane === lane && x.r.rank === rank).map((x) => ({ title: x.r.title, href: `/lessons/${x.r.slug}/`, courseTitle: x.r.courseTitle })),
          })),
        })),
      };
    })
    .filter((i) => i.lanes.length >= 2)
    .sort((a, b) => b.lanes.length - a.lanes.length || b.levels - a.levels || a.name.replace(/^The /, '').localeCompare(b.name.replace(/^The /, '')));

  const liveCourses = d.cards.length;
  return { subjects, rows, levelTitle, coursePairs, crossPairs: seen.size, ideas, liveCourses, lessonCount: d.lessonCount };
}
