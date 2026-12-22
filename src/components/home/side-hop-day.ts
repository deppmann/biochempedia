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
   per card, written by src/pages/hop-of-the-day/[i].json.ts) when it is not already the one shown.

   Per subject (2026-12-16, Chris: "I think maybe we wanted to even switch the side hops too"): every card
   carries its subject (its course's), and subjectPools() splits the same fixed order into one list per
   subject. The homepage shows the chosen subject's day card, d mod N_subject (hop-pick.ts); each subject's
   cards are also written one per file at /hop-of-the-day/<subject>/<i>.json. The all-subject files stay
   for pages built before this change.

   The compact strip opens with teaserOf(text), the card's first sentence, picked here at build time;
   the picture's caption stays under the picture when the card is opened (2026-12-05). */
import { getCollection } from '../../lib/content';
import { courseOf, subjectOf } from '../../data/courses';
import { lookOf } from '../../data/subjects';
import { poolFor, dayNumber as dayNo } from './hop-pick';
import { sideHopsFor, KIND_LOOK, type SideHopKind } from '../../lib/side-hops';
import { figureAltText } from '../../lib/figure-kind.mjs';
import { mediaHref } from '../../lib/media-manifest';

export interface DayHop {
  /** Place in its list: the all-subject list, or its subject's list in a subject pool. */
  i: number;
  /** The subject of the card's course ('biology', 'psychology'). */
  subject: string;
  kind: string;
  /** Which of Hex's poses goes with this kind of card. */
  pose: string;
  title: string;
  text: string;
  /** The compact strip's opening line: the card's own first sentence (two if the first is very short). */
  teaser: string;
  image: { src: string; alt: string; caption: string; width: number; height: number };
  audio: { src: string; seconds: number };
  lesson: { title: string; href: string; course: string };
}

/** Abbreviations and initials whose full stop does not end a sentence. */
const NOT_AN_END = /\b(?:Dr|Mr|Mrs|Ms|St|Prof|Sr|Jr|vs|etc|No|Fig|approx|Inc|Co|Ltd|Mt|al|ca|cf|i\.e|e\.g|U\.S|U\.K|a\.m|p\.m)\.$|(?:^|[\s(])[A-Z]\.$/;
/** True while a quotation is still open, so a full stop inside it does not end the sentence. */
const inQuote = (s: string) => (s.match(/"/g) || []).length % 2 === 1 || (s.match(/“/g) || []).length > (s.match(/”/g) || []).length;

/** The text's sentences, in order (good enough for card prose: no sentence starts with a lower-case word). */
function sentences(t: string): string[] {
  const out: string[] = [];
  const re = /[.!?]["”’)]*(?=\s+["“‘(]?[A-Z0-9])/g;
  let start = 0;
  for (let m; (m = re.exec(t)); ) {
    const end = m.index + m[0].length;
    const piece = t.slice(start, end);
    if (NOT_AN_END.test(t.slice(start, m.index + 1)) || inQuote(piece)) continue;
    out.push(piece.trim());
    start = end;
  }
  const rest = t.slice(start).trim();
  if (rest) out.push(rest);
  return out;
}

/** Teaser for the compact strip (2026-12-05, Chris: "open the homepage Side Hop with its plain first line").
    The card's own first sentence, not the picture's caption, which is often written for adults. A first
    sentence under 60 characters ("Chili peppers burn.") takes the next one with it. */
export function teaserOf(text: string): string {
  const s = sentences(text);
  let out = s[0] ?? '';
  for (let k = 1; out.length < 60 && k < s.length; k++) out += ` ${s[k]}`;
  return out;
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
          subject: subjectOf(c),
          kind: KIND_LOOK[h.kind].label,
          pose: KIND_LOOK[h.kind].pose,
          title: h.title,
          text: h.text,
          teaser: teaserOf(h.text),
          image: { src: `/${h.image.file}`, alt: figureAltText(h.image.alt), caption: h.image.caption, width: h.image.width, height: h.image.height },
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

/** Whole days since 1970 on the reader's calendar (the same function runs in the page script). */
export const dayNumber = dayNo;

export interface HopPool { key: string; all: boolean; hops: DayHop[] }

/** A subject with fewer cards than this gets a build warning (it still shows them; it falls back only at zero). */
export const THIN_POOL = 15;

/** Every subject's own list, in the same fixed order, numbered within the subject. A subject with no cards gets
    every subject's list (all: true). Pass the live subjects' keys; any key may be asked for. */
export async function subjectPools(keys: string[]): Promise<HopPool[]> {
  const every = await dayHops();
  return keys.map((key) => {
    // The subject's pool rule is in the subject table: 'all' draws from every subject, 'subject' from its own.
    if (lookOf(key).sideHops === 'all') return { key, all: true, hops: every };
    const p = poolFor(key, every);
    if (p.all) return { key, all: true, hops: every };
    if (p.hops.length < THIN_POOL) console.warn(`[side-hop-day] subject ${key} has only ${p.hops.length} Side Hops for the homepage (fewer than ${THIN_POOL})`);
    return { key, all: false, hops: p.hops.map((h, i) => ({ ...h, i })) };
  });
}

/** Subjects with cards of their own, and their lists: what /hop-of-the-day/<subject>/<i>.json is written from. */
export async function poolsWithCards(): Promise<HopPool[]> {
  const keys = [...new Set((await dayHops()).map((h) => h.subject))];
  return (await subjectPools(keys)).filter((p) => !p.all);
}
