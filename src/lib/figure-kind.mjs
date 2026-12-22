/* How a lesson figure was made, read from the start of its alt text (check-figures guards the wording).
   Used by the lesson page, the sources footer, the skim page, the Markdown copies and the checks. */
const KINDS = [
  { kind: 'ai', start: /^AI-generated illustration:\s*/, label: 'AI-generated illustration' },
  { kind: 'painted', start: /^AI-painted illustration over a layout drawn by code:\s*/, label: 'AI-painted over a layout drawn by code' },
  { kind: 'code', start: /^(Graph|Drawn by code):\s*/, label: 'Drawn by code' },
  { kind: 'photo', start: /^Photograph:\s*/, label: 'Archive photograph' },
];
const find = (alt) => KINDS.find((k) => k.start.test(alt ?? ''));

/** 'ai', 'painted', 'code', 'photo' (a public-domain archive photograph, its source in the caption), or undefined when the alt text does not say. */
export const figureKind = (alt) => find(alt)?.kind;
/** The tag shown under the figure. */
export const figureLabel = (alt) => (find(alt) ?? KINDS[0]).label;
/** The alt text a page prints: the author's, without its opening disclosure and with a capital first, so a screen
 *  reader starts with what the picture shows. Every page that shows a figure prints figureLabel() in its caption,
 *  where everyone meets it once. (A first word like "mRNA" or "c-Fos" keeps its case.) */
export const figureAltText = (alt) => {
  const k = find(alt);
  return k ? alt.replace(k.start, '').replace(/^(?![a-z]-)[a-z](?=[a-z]*(?![A-Za-z0-9]))/, (c) => c.toUpperCase()) : alt;
};
