/* How long "Play the lesson" runs, worked out when the site is built, so the launch note can say so
   before anyone presses play.

   Chris, 2026-12-04: "Say how long 'Play the lesson' runs before it starts. On Enzymes and Their
   Environment the button's note reads only 'Press play and watch or listen, start to finish', and the
   time left appears only after pressing play, so a student cannot tell whether it fits the bus ride.
   Print 'about N min with films and Side Hops' in that note at build time from the same totals the bar
   uses."

   The bar (src/components/ListenPlayer.astro) adds up three kinds of item in the page's default state,
   with "Going deeper" and "Citations" off, at 1x speed, and this adds up the same three from the data
   they come from, so the figure printed here and the "about N min left" a second after pressing play
   agree:
     narration  words at 131 a minute (WPM there too) plus 0.35 s a paragraph, the pace of the Kokoro
                recordings. Only the lesson's prose counts: the player reads paragraphs and list items
                and skips boxes, tables, figures, headings and anything in "Going deeper"
                (src/lib/rehype-listen.mjs). Citations in brackets are left out, as the quiet clips do.
                A lesson with no recorded clips has no narration to play, so none is counted.
     answers    a fold that answers a question (src/lib/listen-answers.mjs) is read: its words, as they are
                spoken, plus the seconds the player waits first and the short line before it. Counted in
                the narration. Other folds are not read, and are not counted.
     films      durationSec from the lesson's frontmatter (the opening film and `films`), except a film
                placed in "Going deeper"
     Side Hops  durationSec of each recorded card (src/data/side-hops/<slug>.json), except cards that
                close "Going deeper". A card with no recording is not played, so it is not counted.
   The narration count works on the MDX source instead of the rendered page, so it is an estimate: it
   will be a little off, never a whole component's worth of words. It is built for "about N min".

   Build time only; each lesson is worked out once. The pure part, listenLengthOf(), imports nothing
   that needs Astro, so a script can test it. */
import { splitDeeper } from './lesson-time.ts';
import { withoutCitations } from './citations.mjs';
import { isAnswerLabel, thinkSeconds, answerSpeech, CUE_SEC, readNote } from './listen-answers.mjs';

/** The recordings' pace at 1x, measured on the Side Hops' clips. Keep equal to WPM in ListenPlayer.astro. */
const WPM = 131;
/** The player's allowance for the pause between paragraphs (ListenPlayer.astro adds the same). */
const PER_ITEM = 0.35;

export interface ListenLength {
  /** Seconds of narration, films and recorded Side Hops, with "Going deeper" and Citations off. */
  narrationSec: number;
  filmSec: number;
  hopSec: number;
  films: number;
  hops: number;
  /** Folded answers read in the narration. */
  answers: number;
  totalSec: number;
}

export interface ListenInput {
  /** The lesson's MDX body. */
  body: string;
  /** How many Kokoro clips the lesson has (src/data/listen-manifest.json); none means no narration. */
  clips: number;
  explainer?: { durationSec: number };
  films?: { durationSec: number }[];
  hops?: { afterHeading: string; audio?: { durationSec: number } }[];
}

const ATTRS = String.raw`(?:\s+[\w:.-]+(?:=(?:"[^"]*"|'[^']*'|\{[^{}]*\}))?)*\s*`;
const SELF_CLOSING = new RegExp(String.raw`<([A-Z][\w.]*)${ATTRS}/>`, 'g');
const PAIRED = new RegExp(String.raw`<([A-Z][\w.]*)${ATTRS}>[\s\S]*?</\1>`, 'g');

/** The folded answers in one piece of MDX: how many are read, their words, and the seconds before them. */
export function answersOf(mdx: string): { answers: number; words: number; items: number; waitSec: number } {
  const out = { answers: 0, words: 0, items: 0, waitSec: 0 };
  for (const m of mdx.replace(/\{\/\*[\s\S]*?\*\/\}/g, '').matchAll(/<details\b[^>]*>\s*<summary\b[^>]*>([\s\S]*?)<\/summary>([\s\S]*?)<\/details>/g)) {
    const label = m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
    if (!isAnswerLabel(label)) continue;
    const n = narrationOf(m[2], answerSpeech);
    if (!n.items) continue;
    out.answers += 1;
    out.words += n.words;
    out.items += n.items;
    out.waitSec += thinkSeconds(label) + CUE_SEC;
  }
  return out;
}

/** Prose a listener would hear from one piece of MDX: words and paragraphs, in the player's terms. */
export function narrationOf(mdx: string, say: (t: string) => string = (t) => t): { words: number; items: number } {
  let t = mdx
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, '')           // JSX comments
    .replace(/```[\s\S]*?```/g, '')                  // code
    .replace(/<(details|figure|svg|aside|table)\b[^>]*>[\s\S]*?<\/\1>/g, '')   // folds, figures, boxes
    .replace(SELF_CLOSING, '');                      // <LessonFigure … />, <EquationCard … />
  // Components with children (Support, Fragment, SafetyNote …), innermost first, until none are left.
  for (let prev = ''; prev !== t;) { prev = t; t = t.replace(PAIRED, ''); }
  let words = 0;
  let items = 0;
  for (const block of t.split(/\n{2,}/)) {
    const lines = block.split('\n').filter((l) => l.trim());
    if (!lines.length) continue;
    // Lines the player never reads: callout blockquotes, tables, headings, imports, images, stray tags.
    const keep = lines.filter((l) => !/^\s*(?:>|\||#{1,6}\s|import\s|!\[|<)/.test(l));
    if (!keep.length) continue;
    // A list is one item per entry; anything else is one paragraph, however the source wraps it.
    const entries: string[] = [];
    for (const l of keep) {
      if (/^\s*(?:[-*+]|\d+[.)])\s+/.test(l) || !entries.length) entries.push(l);
      else entries[entries.length - 1] += ` ${l}`;
    }
    for (const e of entries) {
      const spoken = say(withoutCitations(e
        .replace(/^\s*(?:[-*+]|\d+[.)])\s+/, '')
        .replace(/\]\([^)]*\)/g, ']')               // link targets are not spoken
        .replace(/<[^>]+>/g, ' ')                    // inline <sub>, <sup>, <em>
        .replace(/\{[^{}]*\}/g, ' ')));
      const n = (spoken.match(/[A-Za-z0-9][A-Za-z0-9'’-]*/g) ?? []).length;
      if (n) { words += n; items += 1; }
    }
  }
  return { words, items };
}

/** Seconds of everything the bar would play in its default state. */
export function listenLengthOf(i: ListenInput): ListenLength {
  const { core, deeper } = splitDeeper(i.body);
  const n = i.clips > 0 ? narrationOf(core) : { words: 0, items: 0 };
  const a = i.clips > 0 ? answersOf(core) : { answers: 0, words: 0, items: 0, waitSec: 0 };
  const narrationSec = ((n.words + a.words) / WPM) * 60 + (n.items + a.items) * PER_ITEM + a.waitSec;
  // A film is placed with <LessonFilm film={frontmatter.films[n]} />; one placed in "Going deeper" is not played.
  const deeperFilms = new Set([...deeper.matchAll(/frontmatter\.films\[(\d+)\]/g)].map((m) => Number(m[1])));
  const films = [...(i.explainer ? [i.explainer] : []), ...(i.films ?? []).filter((_, k) => !deeperFilms.has(k))];
  const hops = (i.hops ?? []).filter((h) => h.audio && !/^going deeper$/i.test(h.afterHeading.trim()));
  const filmSec = films.reduce((s, f) => s + f.durationSec, 0);
  const hopSec = hops.reduce((s, h) => s + h.audio!.durationSec, 0);
  return { narrationSec, filmSec, hopSec, films: films.length, hops: hops.length, answers: a.answers, totalSec: narrationSec + filmSec + hopSec };
}

/** "about 19 min", or "under a minute", as the bar says it. */
export const aboutMinutes = (sec: number) => (sec < 60 ? 'under a minute' : `about ${Math.round(sec / 60)} min`);

/** The sentence after "Press play and watch or listen, start to finish.", saying what the length holds.
 *  Empty when there is nothing to total. */
export function lengthSentence(l: ListenLength, readMin = 0): string {
  if (l.totalSec <= 0) return '';
  const time = aboutMinutes(l.totalSec);
  const extras = [l.films > 0 && 'films', l.hops > 0 && 'Side Hops'].filter(Boolean).join(' and ');
  const s = l.narrationSec > 0
    ? (extras ? `${time} with ${extras}` : `${time}, read aloud`)
    : `${time} of ${extras}`;
  return `${s[0].toUpperCase()}${s.slice(1)}${l.narrationSec > 0 ? readNote(readMin) : ''}.`;
}

type LessonRow = { data: { slug: string; explainer?: { durationSec: number }; films: { durationSec: number }[] }; body?: string };

const cache = new Map<string, ListenLength | null>();
let lessons: Promise<Map<string, LessonRow>> | undefined;

/** The length for a lesson page, from its own body and frontmatter and its Side Hops file. Null when the
 *  lesson cannot be found. */
export async function listenLengthFor(slug: string, clips: number): Promise<ListenLength | null> {
  if (cache.has(slug)) return cache.get(slug)!;
  // Imported here so the pure functions above load in plain Node.
  const { getCollection } = await import('./content');
  const { sideHopsFor } = await import('./side-hops');
  lessons ??= getCollection('lessons').then((all) => new Map(all.map((l) => [l.data.slug, l as LessonRow])));
  const l = (await lessons).get(slug);
  const out = l ? listenLengthOf({ body: l.body ?? '', clips, explainer: l.data.explainer, films: l.data.films, hops: sideHopsFor(slug)?.hops }) : null;
  cache.set(slug, out);
  return out;
}
