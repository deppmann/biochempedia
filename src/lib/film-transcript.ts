import { readFileSync } from 'node:fs';
import { join, normalize } from 'node:path';

/**
 * A film's caption file (WebVTT, in public/) as readable paragraphs, for the "Read the transcript"
 * section beside each film. The transcript is real page text: it is searchable (Pagefind indexes it,
 * see src/lib/lesson-search.ts) and it helps anyone who cannot play the film.
 *
 * Runs at build time only. A missing or unreadable file returns null and the page simply shows no
 * transcript; it never fails the build.
 */

const ENTITIES: Record<string, string> = { '&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&#39;': "'", '&nbsp;': ' ', '&lrm;': '', '&rlm;': '' };

const clock = (s: string): number => {
  const p = s.trim().split(':').map(Number);
  return p.length === 3 ? p[0] * 3600 + p[1] * 60 + p[2] : p[0] * 60 + p[1];
};

interface Cue { start: number; end: number; text: string }

function cuesFromVtt(vtt: string): Cue[] {
  const cues: Cue[] = [];
  for (const block of vtt.replace(/\r/g, '').split(/\n{2,}/)) {
    const lines = block.split('\n').map((l) => l.trim()).filter(Boolean);
    if (!lines.length || /^(WEBVTT|NOTE|STYLE|REGION)\b/.test(lines[0])) continue;
    const ti = lines.findIndex((l) => l.includes('-->'));
    if (ti === -1) continue;
    const [a, b] = lines[ti].split('-->');
    const text = lines.slice(ti + 1).join(' ')
      .replace(/<[^>]+>/g, '')
      .replace(/&(?:amp|lt|gt|quot|#39|nbsp|lrm|rlm);/g, (m) => ENTITIES[m] ?? m)
      .replace(/\s+/g, ' ').trim();
    if (text) cues.push({ start: clock(a), end: clock(b.trim().split(/\s+/)[0]), text });
  }
  return cues;
}

/** The silence that follows a film's question, in seconds. Every film asks one question, stays silent
 *  for about 4.5 s while the viewer thinks, then answers; captions show that as a gap of 5 s or more
 *  between the cue that ends in "?" and the next cue. Ordinary pauses between sentences are under 2 s. */
const PREDICT_GAP = 3;

/** One paragraph of a transcript. `answer` marks the run of sentences that answers the film's own
 *  question, which the page folds away so a reader can think first. */
export interface TranscriptBlock { text: string; answer?: boolean; /** The level that starts here, in a film that climbs the ladder. */ level?: string }

/** Where a film's levels start (src/lib/film-levels.ts): each opens a paragraph of its own, under its name. */
type Levels = { level: string; start: number }[];

/** Paragraph breaks as they have always been, as ranges of cues: a new paragraph at a pause of a second
 *  and a half or more once the current one is a few sentences long, and never longer than about 650
 *  characters. A cue in `breaks` always starts a new one. */
function paragraphCues(cues: Cue[], breaks: ReadonlySet<number> = new Set()): [number, number][] {
  const out: [number, number][] = [];
  let cur = '';
  let from = 0;
  let prevEnd = 0;
  cues.forEach((c, i) => {
    const pause = c.start - prevEnd;
    const ended = /[.?!…]["”')\]]*$/.test(cur);
    if (cur && (breaks.has(i) || (ended && ((pause >= 1.5 && cur.length >= 220) || cur.length >= 650)))) { out.push([from, i]); cur = ''; from = i; }
    cur = cur ? `${cur} ${c.text}` : c.text;
    prevEnd = c.end;
  });
  if (cur) out.push([from, cues.length]);
  return out;
}

type Timed = { text: string; start: number; end: number };

/** True between a cue (or line) that ends in a question mark and the one after it, when the silence
 *  between them is the film's predict pause. */
const isPredictGap = (prev: Timed, nextStart: number) =>
  /\?["”')\]]*$/.test(prev.text) && nextStart - prev.end >= PREDICT_GAP;

/** A short narrated prompt that sits between the question and the silence in older films ("Pause and
 *  decide.", "Make your prediction.", "Hold your answer while the two paths move."). Both tests matter:
 *  the words, and a short line, because a hook question is often followed by a longer scene-setting line
 *  ("Watch where each kinase might land…") that merely happens to precede a scene gap. Found by reading
 *  what 118 older films actually say there (2026-12-04); a prompt that names none of these words is left
 *  alone on purpose, so a missed fold is the error to expect, not a wrong one. */
const PROMPT_WORDS = /\b(?:pause|predict|prediction|guess|decide|choose|choosing|think about|think before|your (?:answer|choice|prediction|guess))\b/i;
const isPrompt = (t: string) => t.length <= 100 && PROMPT_WORDS.test(t);

/** The silent title card also follows a question: many films open with a spoken hook that ends on the film's
 *  question, show the card for 2 to 2.4 s (a gap of 3 to 4 s with the pauses around it), and only then begin.
 *  What follows the card is not the answer. So the first silence is taken for the card when it comes in the
 *  first half minute, is short, and a later question in the film gets a silence at least 1.5 s longer. */
const CARD_BY = 30;
const CARD_GAP = 4.2;
const gapBefore = (items: Timed[], i: number) => items[i].start - items[i - 1].end;

/** The index of the item where the film's answer begins, or -1. Two shapes, the plain one first:
 *    question, silence of PREDICT_GAP seconds or more, answer          (every newer film)
 *    question, one short prompt, silence, answer                       (older films)
 *  The plain shape is looked for over the whole film before the older one is tried at all, and only the
 *  first place counts (after the title card, see CARD_BY): at most one answer is hidden per film. Nothing is guessed from anything but the question mark, the timing and the prompt words. */
function answerIndex(items: Timed[]): number {
  const plain: number[] = [];
  const prompted: number[] = [];
  for (let i = 1; i < items.length; i++) if (isPredictGap(items[i - 1], items[i].start)) plain.push(i);
  for (let i = 2; i < items.length; i++) {
    if (/\?["”')\]]*$/.test(items[i - 2].text) && isPrompt(items[i - 1].text) && gapBefore(items, i) >= PREDICT_GAP) prompted.push(i);
  }
  const first = plain[0] ?? prompted[0] ?? -1;
  if (plain.length && items[first - 1].end <= CARD_BY && gapBefore(items, first) < CARD_GAP) {
    const later = [...plain, ...prompted].sort((a, b) => a - b).find((i) => i > first && gapBefore(items, i) >= gapBefore(items, first) + 1.5);
    if (later !== undefined) return later;
  }
  return first;
}

/** The cue where the film's answer begins (see answerIndex). */
const answerCue = (cues: Cue[]): number => answerIndex(cues);

/** The same rule for the watch page, whose transcript is timed lines (whole sentences, each with the second
 *  it starts) and not paragraphs: the index of the line that answers, or -1. One line, not the
 *  sentence-and-a-half the paragraph transcript hides, because each line is its own row with its own time
 *  and highlight there and a second fold would read as a second question. A line that holds two sentences
 *  (a caption cue can) is hidden whole: a line is the smallest piece that page can fold. */
export const answerLine = (lines: Timed[]): number => answerIndex(lines);

/** Words that end in a full stop without ending the sentence. */
const ABBREV = /\b(?:vs|e\.g|i\.e|etc|et al|approx|ca|Dr|Fig|Figs|St)\.$/i;

/** The first sentence of some text, and what is left. The captions do not say where the answer's scene
 *  ends (every sentence is its own scene, 1.5 s apart), and the rest of the paragraph is ordinary content a
 *  reader should not have to open a box to read, so only the one sentence is hidden. Chris's own words
 *  were "wrap the sentence after a film's pause question". */
function firstSentence(t: string): [string, string] {
  for (const m of t.matchAll(/[.?!…]["”')\]]*(?=\s+[A-Z0-9“"(]|$)/g)) {
    const end = m.index! + m[0].length;
    if (!ABBREV.test(t.slice(0, end))) return [t.slice(0, end), t.slice(end).trim()];
  }
  return [t, ''];
}

/** Parses WebVTT text into paragraphs: cue numbers, timings, notes and tags dropped; cues joined into
 *  sentences, broken into paragraphs by paragraphCues().
 *
 *  With `fold`, the film's answer is flagged. Chris, 2026-12-04: "Hide the answer to a film's question in
 *  its transcript… so a reader never gets to think first." The paragraph it sits in is cut around the
 *  answer sentence, so the answer is a block of its own; every other paragraph is exactly as it was. */
function build(vtt: string, fold: boolean, levels: Levels = []): TranscriptBlock[] {
  const cues = cuesFromVtt(vtt);
  const text = (from: number, to: number) => cues.slice(from, to).map((c) => c.text).join(' ');
  const k = fold ? answerCue(cues) : -1;
  const out: TranscriptBlock[] = [];
  // A level's start is its first cue's, rounded down to a tenth of a second.
  const levelAt = new Map(levels.map((l) => [cues.findIndex((c) => c.start >= l.start), l.level]));
  for (const [from, to] of paragraphCues(cues, new Set(levelAt.keys()))) {
    const first = out.length;
    if (k < from || k >= to) { out.push({ text: text(from, to), level: levelAt.get(from) }); continue; }
    if (k > from) out.push({ text: text(from, k) });
    let [answer, rest] = firstSentence(text(k, to));
    // "No." or "Yes." alone says nothing; the sentence that gives the reason is part of the answer.
    if (rest && answer.split(/\s+/).length < 4) { const [more, after] = firstSentence(rest); answer = `${answer} ${more}`; rest = after; }
    out.push({ text: answer, answer: true });
    if (rest) out.push({ text: rest });
    out[first].level = levelAt.get(from);
  }
  return out;
}

/** The transcript as shown on the page: paragraphs, with the film's answer flagged. */
export const blocksFromVtt = (vtt: string, levels?: Levels): TranscriptBlock[] => build(vtt, true, levels);

/** Paragraphs as plain text with no fold: the search keyword data and any other reader want every word. */
export const paragraphsFromVtt = (vtt: string): string[] => build(vtt, false).map((b) => b.text);

/** Reads the transcript for a captions path as written in a lesson's frontmatter, e.g.
 *  "/explainers/sleep-or-travel/explainer.vtt". Null if there is none to show. */
export function transcriptFor(captions: string | undefined): string[] | null {
  try {
    if (!captions || !/^\/explainers\/[a-z0-9/._-]+\.vtt$/i.test(captions) || captions.includes('..')) return null;
    const file = normalize(join(process.cwd(), 'public', captions));
    const paras = paragraphsFromVtt(readFileSync(file, 'utf8'));
    return paras.length ? paras : null;
  } catch {
    return null;
  }
}

/** The whole transcript as one plain text, for a VideoObject's `transcript` (schema.org), so search engines and
 *  AI agents read what the film says (Chris, 2026-12-18: "transcripts ... will make it easier for LLMs and search
 *  engines to find the videos"). Undefined if there is none. */
export function transcriptText(captions: string | undefined): string | undefined {
  const paras = transcriptFor(captions);
  return paras ? paras.join('\n\n') : undefined;
}

/** The same transcript for the page, with the film's answer flagged (see blocksFromVtt). Null if there is none. */
export function transcriptBlocksFor(captions: string | undefined, levels?: Levels): TranscriptBlock[] | null {
  try {
    if (!captions || !/^\/explainers\/[a-z0-9/._-]+\.vtt$/i.test(captions) || captions.includes('..')) return null;
    const file = normalize(join(process.cwd(), 'public', captions));
    const blocks = blocksFromVtt(readFileSync(file, 'utf8'), levels);
    return blocks.length ? blocks : null;
  } catch {
    return null;
  }
}
