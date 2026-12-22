/**
 * rehype-words — "Words on this page" (2026-12-22): finds the bold terms a lesson defines (src/lib/words.mjs),
 * gives each one an address where it is defined (id="word-…" on its <strong>), and hands the list to the
 * page as remarkPluginFrontmatter.words, so list and lesson can never be two different texts.
 *
 * Runs after rehype-sub-sup (so V<sub>m</sub> keeps its subscript in the list) and before rehype-abbr (the
 * list has the lesson's own words, without the spelled-out names added on the page). It changes no text:
 * Listen's hashes and saved highlights are as before.
 */
import { readFileSync } from 'node:fs';
import { wordsOf, rowsOf, MIN_WORDS } from './words.mjs';

const READ = JSON.parse(readFileSync(new URL('../data/words-read.json', import.meta.url), 'utf8'));

export default function rehypeWords() {
  return (tree, file) => {
    const path = (file.path || file.history?.[0] || '').split('\\').join('/');
    const dir = /lessons\/([^/]+)\/lesson\.mdx$/.exec(path)?.[1];
    if (!dir || !file.data.astro?.frontmatter) return;
    // Guides for ages 5 to 10 have no list: a parent is doing an activity, not looking up terms.
    if (/^(?:biology|minds)-together$/.test(file.data.astro.frontmatter.course)) return;
    // One or two words out of a dozen would look like the whole list, so a lesson that defines so few has none.
    const words = wordsOf(tree, READ[dir]);
    if (words.length < MIN_WORDS) return;
    for (const w of words) (w.node.properties ??= {}).id ??= w.id;
    file.data.astro.frontmatter.words = rowsOf(words).map((r) => ({ terms: r.words.map((w) => ({ term: w.term, id: w.node.properties.id })), html: r.html }));
  };
}
