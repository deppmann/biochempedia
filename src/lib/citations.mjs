/* Citations a listener can do without (Chris, 2026-12-03: "when we're playing the entire page, it can
   probably skip saying the citations by default").

   Lesson prose cites studies in brackets: "(Griffiths and colleagues, 1998)", "(Hille, 1967)",
   "(Canon et al., 2019)", "(Science, 1997)", "(Rekvig, Frontiers in Immunology 10:1104, 2019)",
   "(Kim and colleagues 2013)", "(Hodgkin and Huxley 1952)". withoutCitations() takes those brackets out
   of a paragraph's spoken text; a bracket that mixes a citation with a remark keeps the remark
   ("(Tikidji-Hamburyan and colleagues, 2017; the nominal values ignore bleaching)" becomes
   "(the nominal values ignore bleaching)"). Anything it is not sure of stays: a bracket must start with
   a capital and end in a year, after a comma, "and colleagues", "et al." or two surnames joined by "and".

   2026-12-06 (Chris: "it's reading some of the citations throughout... I still want them there, though, in
   the written form"): the psychology courses mostly cite in the sentence, "Kessler et al. (2005) found",
   and end figures with a source line, "Source: Chang et al. (2015), PNAS, 112(4)...". Neither was caught.
   Now also: a bracketed year after a name is dropped and "et al." is said "and colleagues" ("Kessler and
   colleagues found"); a paragraph that is only a source or reference line is not read; and a bracket may
   end in a table, figure, experiment or page after its year ("(Rasberry et al., MMWR, 2017, Table 1)").

   rehype-listen.mjs uses it to give each cited paragraph a second recording without its citations
   (data-say-quiet); the lesson player plays that one unless the listener switches Citations on. */

const YEAR = String.raw`(?:1[5-9]|20)\d{2}[a-z]?`;
const NAME = String.raw`[A-Z][\p{L}'’.-]+`;
const WHERE = String.raw`(?:,\s*(?:Table|Tables|Fig\.?|Figure|Figures|Experiment|Exp\.|Study|Studies|p\.|pp\.)\s*[\w.–-]+(?:\s*(?:and|to|–|-)\s*[\w.]+)?)*`;
const CITE = new RegExp(
  String.raw`^(?:(?:after|see|cf\.?|e\.g\.,?)\s+)?(?:`
    + String.raw`\p{Lu}[^;()]{0,120}?(?:,|\band colleagues|\bet al\.?)\s*(?:online\s+|in press,?\s+)?${YEAR}${WHERE}`
    + String.raw`|${NAME}(?:,\s+${NAME})*\s+and\s+${NAME}\s+${YEAR}${WHERE}`
    + ')$',
  'u',
);
/* Names cited in the sentence: "Kessler et al. (2005)", "Hecht, Shlaer, and Pirenne (1942)", "Piaget’s (1954)",
   "Pavlov (1927, Lecture IV)". Group 1 is what stays said. */
const AUTHORS = String.raw`${NAME}(?:(?:,\s+(?:and\s+)?|\s+(?:and|&)\s+)${NAME})*(?:\s+et al\.|\s+and colleagues)?(?:’s|'s)?`;
const IN_SENTENCE = new RegExp(String.raw`(${AUTHORS})\s+\(${YEAR}(?:,\s*[^()]{1,40})?\)`, 'gu');
/* A paragraph that is only a source or reference line: "Source: ...", "Data: ...", "Judge & Bono (2001), Journal ...". */
const SOURCE_LINE = new RegExp(String.raw`^(?:(?:Data\s+)?Sources?|Data|Reference|References)\s*:|^${AUTHORS}\s+\(${YEAR}\),\s`, 'u');

/** True when one ;-separated part of a bracket is a citation. */
export const isCitation = (part) => CITE.test(part.trim());

/** The text with its citation brackets removed (and the spaces around them tidied). */
export function withoutCitations(text) {
  if (SOURCE_LINE.test(String(text).trim())) return '';
  return String(text)
    .replace(IN_SENTENCE, (whole, who) => who.replace(/\s+et al\.(’s|'s)?$/, (m, pos) => (pos ? ' and colleagues’' : ' and colleagues')))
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
