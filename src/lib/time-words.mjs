/* What a lesson's minutes count, in words (2026-12-03). The figure is the whole lesson
   (src/lib/reading-time.ts wholeMinutes: reading, films and Side Hops), so its films are inside it.
   An ages 5 to 10 guide is the exception: its figure is the hands-on time, and the film is for the
   grown-up beforehand. Worked out at build time and printed the same way everywhere: the homepage
   staircase, every lesson ladder, the idea pages, Find an idea and the start page. */

/**
 * @param {number | undefined} min   whole-lesson minutes
 * @param {number} films             films in the lesson (its explainer counts)
 * @param {boolean} guide            an ages 5 to 10 activity guide
 * @returns {string | undefined}
 */
export function timeWords(min, films, guide) {
  if (!min) return undefined;
  if (guide) return `about ${min} min of activity${films ? ', after a film for the grown-up' : ''}`;
  return `about ${min} min in all${films ? `, film${films > 1 ? 's' : ''} included` : ''}`;
}

/** Films in a lesson's frontmatter: its explainer and its films. */
export const filmCount = (d) => (d?.explainer ? 1 : 0) + (d?.films?.length ?? 0);
