/* The lesson playlist (approved by Chris 2026-12-12): tick up to five lessons on a course page, then
   play them in a row, whole (/playlist/?lessons=a,b,c, one page, the lesson player run on each in turn)
   or films only (the films run page, /films/run/?list=..., with Play all on).

   The ticks are kept on this device, one list per course, like the film playlist "kept on this device"
   (src/lib/film-playlist.ts): localStorage, every access in try/catch, so with storage blocked the ticks
   last until the page is left. No account.

   The pure rules (the cap, course order, "the next 5 unwatched", the minutes, the links) are kept apart
   from the page so scripts/test-course-ticks.mjs can check them in plain Node. The course page's script
   is src/components/CoursePlaylist.astro; the playlist page is src/pages/playlist/index.astro. */

/** Most lessons ticked at once on a course page. */
export const MAX_TICKS = 5;
/** Most lessons a /playlist/ link may carry (a teacher's share link can be longer than five). */
export const MAX_SHARED = 10;

export type PlayMode = 'whole' | 'films';

/** A lesson as the course page's card knows it. */
export interface TickLesson {
  slug: string;
  /** Its number in the course. */
  n: number;
  /** "Play the lesson" in its default state, seconds (src/lib/listen-length.ts). */
  sec: number;
  /** Its films: key (file under /explainers/ without .mp4) and length in seconds. */
  films: { f: string; d: number }[];
}

const SLUG = /^[a-z0-9][a-z0-9-]{0,120}$/;
export const validSlug = (s: string) => SLUG.test(s);

/** Ticks in course order, unknown slugs dropped, each once. */
export function inCourseOrder(slugs: readonly string[], order: readonly string[]): string[] {
  const want = new Set(slugs);
  return order.filter((s) => want.has(s));
}

/** Tick or untick one lesson. A tick past the cap is refused and the list is unchanged. */
export function toggleTick(ticked: readonly string[], slug: string, order: readonly string[], max = MAX_TICKS): { list: string[]; refused: boolean; on: boolean } {
  if (ticked.includes(slug)) return { list: inCourseOrder(ticked.filter((s) => s !== slug), order), refused: false, on: false };
  if (ticked.length >= max) return { list: inCourseOrder(ticked, order), refused: true, on: false };
  return { list: inCourseOrder([...ticked, slug], order), refused: false, on: true };
}

/** The first `max` lessons in course order not marked done on this device. */
export function nextUnwatched(order: readonly string[], done: (slug: string) => boolean, max = MAX_TICKS): string[] {
  return order.filter((s) => !done(s)).slice(0, max);
}

/** Seconds the ticked lessons run: whole lessons, or their films only. */
export function totalSeconds(ticked: readonly string[], bySlug: ReadonlyMap<string, TickLesson>, mode: PlayMode): number {
  let t = 0;
  for (const s of ticked) {
    const l = bySlug.get(s);
    if (!l) continue;
    t += mode === 'films' ? l.films.reduce((a, f) => a + f.d, 0) : l.sec;
  }
  return t;
}

/** "about 41 min", "under a minute", as the lesson player says it. */
export const aboutMinutes = (sec: number) => (sec < 60 ? 'under a minute' : `about ${Math.round(sec / 60)} min`);

/** The tray's first line: "3 lessons ticked". */
export const tickedWords = (n: number) => `${n} ${n === 1 ? 'lesson' : 'lessons'} ticked`;

/** The one-page playlist for these lessons, in the order given (the course page gives course order). */
export function playlistHref(slugs: readonly string[]): string {
  return `/playlist/?lessons=${slugs.filter(validSlug).join(',')}`;
}

/** The lessons a /playlist/ link asks for: valid slugs, each once, at most MAX_SHARED. */
export function lessonsFromQuery(search: string): string[] {
  const raw = new URLSearchParams(search).get('lessons') ?? '';
  const out: string[] = [];
  for (const s of raw.split(',').map((x) => x.trim().toLowerCase())) {
    if (validSlug(s) && !out.includes(s)) out.push(s);
    if (out.length >= MAX_SHARED) break;
  }
  return out;
}

/** The ticked lessons' films, in course order, each once. */
export function filmKeys(ticked: readonly string[], bySlug: ReadonlyMap<string, TickLesson>): string[] {
  const out: string[] = [];
  for (const s of ticked) for (const f of bySlug.get(s)?.films ?? []) if (!out.includes(f.f)) out.push(f.f);
  return out;
}

/** The films run page for these films (src/lib/film-run.ts reads ?list=key,key&from=key). */
export function filmsRunHref(keys: readonly string[]): string {
  const p = new URLSearchParams();
  p.set('list', keys.join(','));
  p.set('from', keys[0] ?? '');
  return `/films/run/?${p.toString().replace(/%2C/g, ',').replace(/%2F/g, '/')}`;
}

/** A card's films as the course page writes them: "key~sec key~sec". */
export function parseFilms(attr: string): { f: string; d: number }[] {
  return attr.split(' ').filter(Boolean).map((x) => {
    const i = x.lastIndexOf('~');
    return { f: i > 0 ? x.slice(0, i) : x, d: i > 0 ? Number(x.slice(i + 1)) || 0 : 0 };
  }).filter((x) => /^[a-z0-9][a-z0-9/._-]{0,160}$/i.test(x.f) && !x.f.includes('..'));
}

// ---- storage (browser only) -------------------------------------------------------------------------

const keyFor = (course: string) => `stemhop:course-ticks:v1:${course}`;
const MODE_KEY = 'stemhop:course-ticks:mode';
const memory = new Map<string, string[]>();
let memoryMode: PlayMode = 'whole';

export function readTicks(course: string): string[] {
  try {
    const raw = localStorage.getItem(keyFor(course));
    if (raw === null) return memory.get(course) ?? [];
    const list = JSON.parse(raw);
    return Array.isArray(list) ? list.filter((s): s is string => typeof s === 'string' && validSlug(s)) : [];
  } catch {
    return memory.get(course) ?? [];
  }
}

export function writeTicks(course: string, list: readonly string[]): void {
  memory.set(course, [...list]);
  try {
    if (list.length) localStorage.setItem(keyFor(course), JSON.stringify(list));
    else localStorage.removeItem(keyFor(course));
  } catch { /* kept in memory for this page */ }
}

export function readMode(): PlayMode {
  try { return localStorage.getItem(MODE_KEY) === 'films' ? 'films' : memoryMode; } catch { return memoryMode; }
}

export function writeMode(m: PlayMode): void {
  memoryMode = m;
  try { if (m === 'films') localStorage.setItem(MODE_KEY, 'films'); else localStorage.removeItem(MODE_KEY); } catch { /* this page only */ }
}
