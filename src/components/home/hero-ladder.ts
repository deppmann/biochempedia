/* The homepage hero's live ladder (2026-12-01): a few ideas, each at every level the site teaches it,
   with the lesson, the line on what that level adds, its film and whether it has a simulation.

   Everything comes from the hop graph (src/lib/hop.ts) at build time; nothing is typed here but the
   list of ideas. One lesson stands for each level: the first one there with a film, else the first.
   An idea taught at fewer than three levels is left out, because the point of the hero is the climb. */
import { getCollection } from '../../lib/content';
import { idea } from '../../lib/hop';
import { courseOf } from '../../data/courses';
import { LEVEL_LABEL, LEVEL_SHORT } from '../../lib/hop-words.mjs';
import { timeWords, filmCount } from '../../lib/time-words.mjs';

/** Osmosis first: the students' story below names its grade 7 lesson. */
export const HERO_IDEAS = ['osmosis', 'photosynthesis', 'inheritance', 'immunity', 'natural-selection', 'cellular-respiration'];

/** Shown when the homepage's subject switch is on Psychology (heartbeat 2026-12-07): ideas the four
 *  psychology courses teach at every level, from Minds Together up, joined by the same hop graph. */
export const PSY_HERO_IDEAS = ['reconstructive-memory', 'classical-conditioning', 'observational-learning'];

export interface HeroLevel {
  rank: number;
  label: string;
  title: string;
  href: string;
  course: string;
  adds?: string;
  /** What the lesson's minutes count, in words: the course card's figure, with its films said to be inside it. */
  time?: string;
  film?: { href: string; poster: string; seconds: number; title: string };
  sims: number;
}
export interface HeroIdea { id: string; subject: 'biology' | 'psychology'; name: string; short: string; blurb: string; /** "from grade 7 up": the idea's first step. */ from: string; levels: HeroLevel[] }


export async function heroIdeas(): Promise<HeroIdea[]> {
  const lessons = await getCollection('lessons', ({ data }) => !data.draft);
  const simsOf = new Map(lessons.map((l) => [l.data.slug, l.data.simulations.length]));
  const filmsOf = new Map(lessons.map((l) => [l.data.slug, filmCount(l.data)]));
  const out: HeroIdea[] = [];
  const ids = [...HERO_IDEAS.map((id) => [id, 'biology'] as const), ...PSY_HERO_IDEAS.map((id) => [id, 'psychology'] as const)];
  for (const [id, subject] of ids) {
    const h = await idea(id);
    if (!h) continue;
    const ranks = [...new Set(h.rungs.map((r) => r.rank))].sort((a, b) => a - b);
    if (ranks.length < 3) continue;
    const levels = ranks.map((rank) => {
      const here = h.rungs.filter((r) => r.rank === rank);
      const r = here.find((x) => x.film) ?? here[0];
      const f = r.film && h.films.find((x) => x.href === r.film!.href);
      return {
        rank,
        label: LEVEL_LABEL[rank],
        title: r.title,
        href: r.href,
        course: r.courseTitle,
        adds: r.adds,
        time: timeWords(r.minutes, filmsOf.get(r.slug) ?? 0, courseOf(r.course).tier === 'families'),
        film: r.film && f ? { href: r.film.href, poster: f.poster, seconds: r.film.seconds, title: r.film.title } : undefined,
        sims: simsOf.get(r.slug) ?? 0,
      };
    });
    out.push({ id, subject, name: h.name, short: h.short, blurb: h.blurb, from: `from ${LEVEL_SHORT[ranks[0]]} up`, levels });
  }
  if (!out.length || out[0].id !== 'osmosis') throw new Error('Homepage hero: osmosis must lead the live ladder (the students’ story names its grade 7 lesson).');
  return out;
}

export const clock = (s: number) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}`;
