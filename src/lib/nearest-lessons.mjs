/* Which lessons a broken address was probably meant for (the 404 page). Plain word matching on the last part of
   the path against each lesson's address and title; a near miss in spelling counts for less than the word itself.
   Tested by scripts/test-nearest-lessons.mjs. */

/** @typedef {[slug: string, title: string, ...rest: unknown[]]} LessonRow */

// Words that say nothing about which lesson was meant.
const SKIP = new Set(['the', 'and', 'of', 'in', 'a', 'an', 'to', 'for', 'how', 'what', 'why', 'is', 'on', 'lessons', 'lesson', 'html', 'htm', 'index', 'php', 'www', 'md', 'watch', 'films', 'film', 'courses', 'course']);

/** @param {string} s */
const words = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/[^a-z0-9]+/).filter((w) => w.length > 1 && !SKIP.has(w));

/** Edits to turn a into b, stopping early past 2. @param {string} a @param {string} b */
function edits(a, b) {
  if (Math.abs(a.length - b.length) > 2) return 3;
  let row = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const next = [i];
    for (let j = 1; j <= b.length; j++) next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    row = next;
  }
  return row[b.length];
}

/** How well one asked-for word matches one lesson word, 0 to 1. @param {string} w @param {string} v */
function match(w, v) {
  if (w === v) return 1;
  if (w.length >= 4 && v.length >= 4 && (v.startsWith(w) || w.startsWith(v))) return 0.8;   // enzyme, enzymes
  if (w.length >= 5 && edits(w, v) <= (w.length >= 8 ? 2 : 1)) return 0.7;                   // glycolisis
  return 0;
}

/**
 * The closest lessons, best first; none when nothing is close.
 * @template {LessonRow} T
 * @param {string} path the broken address
 * @param {T[]} rows [slug, title, ...]
 * @param {number} [max]
 * @returns {T[]}
 */
export function nearestLessons(path, rows, max = 3) {
  let text = path;
  try { text = decodeURIComponent(path); } catch { /* a stray % in the address */ }
  const parts = text.split('/').map(words).filter((p) => p.length);
  const asked = [...new Set(parts[parts.length - 1] ?? [])];
  if (!asked.length) return [];
  const scored = rows.map((row) => {
    const have = [...new Set([...words(row[0]), ...words(row[1])])];
    const hit = asked.reduce((n, w) => n + Math.max(0, ...have.map((v) => match(w, v))), 0);
    // Mostly how much of the address was matched, then how much of the lesson's own address that covers.
    return { row, share: hit / asked.length, fit: hit / Math.max(asked.length, words(row[0]).length) };
  });
  return scored
    .filter((s) => s.share >= 0.5)
    .sort((a, b) => b.share + b.fit - (a.share + a.fit) || a.row[1].length - b.row[1].length)
    .slice(0, max)
    .map((s) => s.row);
}
