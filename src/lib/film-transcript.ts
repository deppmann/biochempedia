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
export interface TranscriptBlock { text: string; answer?: boolean }

/** Paragraph breaks as they have always been, as ranges of cues: a new paragraph at a pause of a second
 *  and a half or more once the current one is a few sentences long, and never longer than about 650
 *  characters. */
function paragraphCues(cues: Cue[]): [number, number][] {
  const out: [number, number][] = [];
  let cur = '';
  let from = 0;
  let prevEnd = 0;
  cues.forEach((c, i) => {
    const pause = c.start - prevEnd;
    const ended = /[.?!…]["”')\]]*$/.test(cur);
    if (cur && ended && ((pause >= 1.5 && cur.length >= 220) || cur.length >= 650)) { out.push([from, i]); cur = ''; from = i; }
    cur = cur ? `${cur} ${c.text}` : c.text;
    prevEnd = c.end;
  });
  if (cur) out.push([from, cues.length]);
  return out;
}

/** True between a cue (or line) that ends in a question mark and the one after it, when the silence
 *  between them is the film's predict pause. */
const isPredictGap = (prev: { text: string; end: number }, nextStart: number) =>
  /\?["”')\]]*$/.test(prev.text) && nextStart - prev.end >= PREDICT_GAP;

/** The cue where the film's answer begins: the one after a cue that ends in a question mark and
 *  PREDICT_GAP seconds or more of silence. Only the first such place counts, so at most one answer is
 *  hidden per film. Nothing is guessed from the wording. */
function answerCue(cues: Cue[]): number {
  for (let i = 1; i < cues.length; i++) if (isPredictGap(cues[i - 1], cues[i].start)) return i;
  return -1;
}

/** The same rule for the watch page, whose transcript is timed lines (whole sentences, each with the second
 *  it starts) and not paragraphs: the index of the line after the predict pause, or -1. One line, not the
 *  sentence-and-a-half the paragraph transcript hides, because each line is its own row with its own time
 *  and highlight there and a second fold would read as a second question. A line that holds two sentences
 *  (a caption cue can) is hidden whole: a line is the smallest piece that page can fold. */
export function answerLine(lines: { start: number; end: number; text: string }[]): number {
  for (let i = 1; i < lines.length; i++) if (isPredictGap(lines[i - 1], lines[i].start)) return i;
  return -1;
}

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
function build(vtt: string, fold: boolean): TranscriptBlock[] {
  const cues = cuesFromVtt(vtt);
  const text = (from: number, to: number) => cues.slice(from, to).map((c) => c.text).join(' ');
  const k = fold ? answerCue(cues) : -1;
  const out: TranscriptBlock[] = [];
  for (const [from, to] of paragraphCues(cues)) {
    if (k < from || k >= to) { out.push({ text: text(from, to) }); continue; }
    if (k > from) out.push({ text: text(from, k) });
    let [answer, rest] = firstSentence(text(k, to));
    // "No." or "Yes." alone says nothing; the sentence that gives the reason is part of the answer.
    if (rest && answer.split(/\s+/).length < 4) { const [more, after] = firstSentence(rest); answer = `${answer} ${more}`; rest = after; }
    out.push({ text: answer, answer: true });
    if (rest) out.push({ text: rest });
  }
  return out;
}

/** The transcript as shown on the page: paragraphs, with the film's answer flagged. */
export const blocksFromVtt = (vtt: string): TranscriptBlock[] => build(vtt, true);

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

/** The same transcript for the page, with the film's answer flagged (see blocksFromVtt). Null if there is none. */
export function transcriptBlocksFor(captions: string | undefined): TranscriptBlock[] | null {
  try {
    if (!captions || !/^\/explainers\/[a-z0-9/._-]+\.vtt$/i.test(captions) || captions.includes('..')) return null;
    const file = normalize(join(process.cwd(), 'public', captions));
    const blocks = blocksFromVtt(readFileSync(file, 'utf8'));
    return blocks.length ? blocks : null;
  } catch {
    return null;
  }
}
