/** A row of "Words on this page", as rehype-words.mjs hands it to the page. */
export interface WordRow { terms: { term: string; id: string }[]; html: string }
export const countWords = (rows: WordRow[]) => rows.reduce((n, r) => n + r.terms.length, 0);
