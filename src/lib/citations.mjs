/* Citations a listener can do without (Chris, 2026-12-03: "when we're playing the entire page, it can
   probably skip saying the citations by default").

   Lesson prose cites studies in brackets: "(Griffiths and colleagues, 1998)", "(Hille, 1967)",
   "(Canon et al., 2019)", "(Science, 1997)", "(Rekvig, Frontiers in Immunology 10:1104, 2019)",
   "(Kim and colleagues 2013)", "(Hodgkin and Huxley 1952)". withoutCitations() takes those brackets out
   of a paragraph's spoken text; a bracket that mixes a citation with a remark keeps the remark
   ("(Tikidji-Hamburyan and colleagues, 2017; the nominal values ignore bleaching)" becomes
   "(the nominal values ignore bleaching)"). Anything it is not sure of stays: a bracket must start with
   a capital and end in a year, after a comma, "and colleagues", "et al." or two surnames joined by "and".

   rehype-listen.mjs uses it to give each cited paragraph a second recording without its citations
   (data-say-quiet); the lesson player plays that one unless the listener switches Citations on. */

const YEAR = String.raw`(?:1[5-9]|20)\d{2}[a-z]?`;
const NAME = String.raw`[A-Z][\p{L}'’.-]+`;
const CITE = new RegExp(
  String.raw`^(?:(?:after|see|cf\.?|e\.g\.,?)\s+)?(?:`
    + String.raw`\p{Lu}[^;()]{0,120}?(?:,|\band colleagues|\bet al\.?)\s*(?:online\s+|in press,?\s+)?${YEAR}`
    + String.raw`|${NAME}(?:,\s+${NAME})*\s+and\s+${NAME}\s+${YEAR}`
    + ')$',
  'u',
);

/** True when one ;-separated part of a bracket is a citation. */
export const isCitation = (part) => CITE.test(part.trim());

/** The text with its citation brackets removed (and the spaces around them tidied). */
export function withoutCitations(text) {
  return String(text)
    .replace(/\s*\(([^()]{3,200})\)/g, (whole, inner) => {
      const parts = inner.split(/;\s*/);
      const keep = parts.filter((p) => !isCitation(p));
      if (keep.length === parts.length) return whole;
      return keep.length ? whole.replace(`(${inner})`, `(${keep.join('; ')})`) : '';
    })
    .replace(/\s+([.,;:!?])/g, '$1')
    .replace(/\s{2,}/g, ' ')
    .trim();
}
