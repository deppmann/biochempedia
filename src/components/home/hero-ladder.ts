/* The homepage hero's live ladder (2026-12-01): a few ideas, each at every level the site teaches it,
   with the lesson, the line on what that level adds, its film and whether it has a simulation.

   Everything comes from the hop graph (src/lib/hop.ts) at build time; nothing is typed here but the
   list of ideas. One lesson stands for each level: the first one there with a film, else the first.
   An idea taught at fewer than three levels is left out, because the point of the hero is the climb. */
import { getCollection } from '../../lib/content';
import { idea } from '../../lib/hop';
import { LEVEL_LABEL } from '../../lib/hop-words.mjs';

/** Osmosis first: the students' story below names its grade 7 lesson. */
export const HERO_IDEAS = ['osmosis', 'photosynthesis', 'inheritance', 'immunity', 'natural-selection', 'cellular-respiration'];

export interface HeroLevel {
  rank: number;
  label: string;
  title: string;
  href: string;
  course: string;
  adds?: string;
  minutes?: number;
  film?: { href: string; poster: string; seconds: number; title: string };
  sims: number;
}
export interface HeroIdea { id: string; name: string; short: string; blurb: string; levels: HeroLevel[] }

export async function heroIdeas(): Promise<HeroIdea[]> {
  const lessons = await getCollection('lessons', ({ data }) => !data.draft);
  const simsOf = new Map(lessons.map((l) => [l.data.slug, l.data.simulations.length]));
  const out: HeroIdea[] = [];
  for (const id of HERO_IDEAS) {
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
        minutes: r.minutes,
        film: r.film && f ? { href: r.film.href, poster: f.poster, seconds: r.film.seconds, title: r.film.title } : undefined,
        sims: simsOf.get(r.slug) ?? 0,
      };
    });
    out.push({ id, name: h.name, short: h.short, blurb: h.blurb, levels });
  }
  if (!out.length || out[0].id !== 'osmosis') throw new Error('Homepage hero: osmosis must lead the live ladder (the students’ story names its grade 7 lesson).');
  return out;
}

export const clock = (s: number) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}`;
