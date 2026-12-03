/* Exam pace and the reader's own passage times. Small on purpose: passage pages and /mcat/ import it
   in the browser, and src/lib/mcat.ts would bring every passage with it. */

/* Exam pace (2026-12-03): the science sections give 95 minutes for 59 questions, so a passage's
   pace is its questions × 95 ÷ 59, rounded. Five questions come to about 8 minutes. */
export const EXAM_MINUTES = 95;
export const EXAM_QUESTIONS = 59;
export const examPace = (questions: number) => Math.max(1, Math.round(questions * EXAM_MINUTES / EXAM_QUESTIONS));

/* The reader's own time on each passage, kept on this device only, written when the last question
   is answered. Seconds, by passage slug ("mcat-<id>"); the latest try wins. */
export const TIMES_KEY = 'biochempedia:mcat-times:v1';
export function loadTimes(): Record<string, number> {
  try { return JSON.parse(window.localStorage.getItem(TIMES_KEY) ?? '{}') ?? {}; } catch { return {}; }
}
export function saveTime(slug: string, seconds: number) {
  try { window.localStorage.setItem(TIMES_KEY, JSON.stringify({ ...loadTimes(), [slug]: Math.round(seconds) })); } catch { /* storage full or blocked */ }
}
export const clockOf = (s: number) => `${Math.floor(s / 60)}:${String(Math.round(s) % 60).padStart(2, '0')}`;
