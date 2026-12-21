/* The rule for the homepage's "Side Hops of the day" (2026-12-16: one pool per subject). Pure, with no imports,
   so the build (side-hop-day.ts, SideHopDay.astro), the page script and scripts/test-home.mjs all run the same code.

   Day d (whole days since 1970 on the reader's own calendar) shows card d mod N of the chosen subject's own list
   and the next few, N being that subject's card count. So everyone sees the same cards on the same day, they stay
   the same all day, and each subject cycles through its own cards independently of the others. A subject with no
   cards falls back to every subject's list, and the block says so. */

/** Whole days since 1970 on the reader's calendar. */
export const dayNumber = (t: Date): number => Math.floor(Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()) / 864e5);

/** The indexes shown on day `day` from a list of `n` cards: that day's card and the next ones, `size` in all. */
export function dayPick(day: number, n: number, size: number): number[] {
  if (!(n > 0)) return [];
  const start = ((day % n) + n) % n;
  return Array.from({ length: Math.min(size, n) }, (_, k) => (start + k) % n);
}

/** One subject's list, or every subject's when it has none of its own (`all`). */
export function poolFor<T extends { subject: string }>(key: string, every: T[]): { key: string; all: boolean; hops: T[] } {
  const mine = every.filter((h) => h.subject === key);
  return mine.length ? { key, all: false, hops: mine } : { key, all: true, hops: every };
}

/** The words after "Side Hops of the day": the subject, or that the cards come from every subject. */
export const poolLabel = (name: string, all: boolean): string => (all ? 'from every subject' : name.toLowerCase());
