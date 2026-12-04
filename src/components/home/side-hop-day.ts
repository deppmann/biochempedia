/* The Side Hop of the day on the homepage (2026-12-03). Chris: "start small so as not to take up too
   much space on the homepage and then expand upon clicking."

   Every live lesson outside Biology Together has three Side Hops; the parent-facing cards (Say it,
   Point at it…) are left out, and so is any card without both its picture and its recording. The
   rest are put in a fixed, shuffled order (a hash of lesson and card, so neighbouring days come from
   different lessons and the order barely moves when cards are added). Day d shows card d mod N,
   d counted in whole days since 1970 on the reader's own calendar. The homepage carousel (2026-12-04)
   shows that card and the next four, so the cards are the same for everyone on the same day.

   The page is built with the card for the day it was built, which is what a reader without scripts
   sees. With scripts, the card for today is fetched from /hop-of-the-day/<i>.json (one small file
   per card, written by src/pages/hop-of-the-day/[i].json.ts) when it is not already the one shown. */
import { getCollection } from '../../lib/content';
import { courseOf } from '../../data/courses';
import { sideHopsFor, KIND_LOOK, type SideHopKind } from '../../lib/side-hops';
import { mediaHref } from '../../lib/media-manifest';

export interface DayHop {
  i: number;
  kind: string;
  /** Which of Hex's poses goes with this kind of card. */
  pose: string;
  title: string;
  text: string;
  image: { src: string; alt: string; caption: string; width: number; height: number };
  audio: { src: string; seconds: number };
  lesson: { title: string; href: string; course: string };
}

const STORY_KINDS: SideHopKind[] = ['real-world-case', 'true-story', 'see-or-do', 'myth', 'analogy'];

/** FNV-1a: a stable 32-bit hash, so the order is the same on every build. */
const hash = (s: string) => { let h = 0x811c9dc5; for (let k = 0; k < s.length; k++) { h ^= s.charCodeAt(k); h = Math.imul(h, 0x01000193); } return h >>> 0; };

let cache: Promise<DayHop[]> | undefined;
export function dayHops(): Promise<DayHop[]> {
  cache ??= (async () => {
    const out: (Omit<DayHop, 'i'> & { key: string })[] = [];
    for (const l of await getCollection('lessons', ({ data }) => !data.draft)) {
      const d = l.data as any;
      const c = courseOf(d.course);
      if (c.tier === 'families') continue;
      const data = sideHopsFor(d.slug);
      data?.hops.forEach((h, n) => {
        if (!STORY_KINDS.includes(h.kind) || !h.image || !h.audio) return;
        out.push({
          key: `${d.slug}#${n + 1}`,
          kind: KIND_LOOK[h.kind].label,
          pose: KIND_LOOK[h.kind].pose,
          title: h.title,
          text: h.text,
          image: { src: `/${h.image.file}`, alt: h.image.alt, caption: h.image.caption, width: h.image.width, height: h.image.height },
          audio: { src: mediaHref(h.audio.file), seconds: Math.round(h.audio.durationSec) },
          lesson: { title: d.title, href: `/lessons/${d.slug}/#sh-${n + 1}`, course: c.title },
        });
      });
    }
    out.sort((a, b) => hash(a.key) - hash(b.key) || a.key.localeCompare(b.key));
    return out.map(({ key, ...h }, i) => ({ i, ...h }));
  })();
  return cache;
}

/** How many cards the homepage carousel holds: today's and the next few in the fixed order. */
export const CAROUSEL_SIZE = 5;

/** Whole days since 1970 on the reader's calendar (the same sum runs in the page script). */
export const dayNumber = (t: Date) => Math.floor(Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()) / 864e5);
