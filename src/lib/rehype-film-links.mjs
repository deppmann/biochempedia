/**
 * rehype-film-links — turn a lesson's pointers to its own films into links to those films
 * (heartbeat 2026-12-07).
 *
 * Since the 2026-12-06 rewrites, lessons point to their films instead of re-telling them: "The film
 * above showed…", "The first film shows what they recorded", "The next film walks through…". A reader
 * who skipped or forgot a film had to scroll to find which one was meant. At build time the pointer's
 * first words become an ordinary anchor link to that film, with the film's title in the link's
 * accessible name and tooltip, so it works on phones and with JavaScript off.
 *
 * Films are counted in page order: the opening film (frontmatter `explainer`, drawn above the prose
 * as #explainer) first, then each <LessonFilm film={frontmatter.films[i]} /> where it sits in the body
 * (LessonFilm.astro gives its figure the id film-<id>).
 *   "the first/second/... film", "the opening film"  -> that film in page order
 *   "the final/last film"                             -> the last film on the page
 *   "the film above/earlier", "the previous/earlier film" -> the nearest film before the pointer
 *   "the film below", "the next film"                 -> the nearest film after the pointer
 * A pointer that names no film on the page (a second film in a one-film lesson) is left as text.
 * Never inside headings, links, code, figures, captions or summaries. Lesson text needs no edits.
 */

const SKIP_TAGS = new Set(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'code', 'pre', 'kbd', 'samp', 'script', 'style',
  'svg', 'math', 'button', 'figure', 'figcaption', 'summary', 'cite', 'abbr']);
const isJsx = (n) => typeof n.type === 'string' && n.type.startsWith('mdx');
const ORD = { first: 1, second: 2, third: 3, fourth: 4, fifth: 5, sixth: 6, seventh: 7, eighth: 8 };
const POINTER = /\b[Tt]he (?:(first|second|third|fourth|fifth|sixth|seventh|eighth|opening|final|last|next|previous|earlier) film|film (above|below|earlier))\b(?!-)/g;

/** The id LessonFilm.astro gives a film (the same one its transcript uses, without the sx-film- prefix). */
export const lessonFilmId = (film) => film.id ?? `${film.src.split('/').slice(-2, -1)[0]}-${film.src.split('/').pop().replace(/\.mp4$/, '')}`;

/** The frontmatter film a <LessonFilm film={frontmatter.films[i]} /> element shows, or null. */
function filmOf(node, fm) {
  if (node.name !== 'LessonFilm') return null;
  const attr = (node.attributes || []).find((a) => a.name === 'film');
  const expr = attr && typeof attr.value === 'object' && attr.value ? attr.value.value : '';
  const m = /films\[(\d+)\]/.exec(expr || '');
  const f = m && fm.films?.[Number(m[1])];
  return f && f.src ? { href: `#film-${lessonFilmId(f)}`, title: f.title } : null;
}

export default function rehypeFilmLinks() {
  return (tree, file) => {
    const path = (file.path || file.history?.[0] || '').split('\\').join('/');
    if (!/\/src\/content\/lessons\/[^/]+\/lesson\.mdx?$/.test(path)) return;
    const fm = file.data?.astro?.frontmatter;
    if (!fm) return;

    // Every film on the page, in page order.
    const films = fm.explainer?.src ? [{ href: '#explainer', title: fm.explainer.title }] : [];
    const collect = (node) => {
      for (const c of node.children || []) {
        if (isJsx(c)) { const f = filmOf(c, fm); if (f) { films.push(f); continue; } }
        collect(c);
      }
    };
    collect(tree);
    if (films.length === 0) return;

    let seen = fm.explainer?.src ? 1 : 0;   // films before the current point in the walk
    const target = (word, where) => {
      if (word && ORD[word]) return films[ORD[word] - 1];
      if (word === 'opening') return films[0];
      if (word === 'final' || word === 'last') return films.length > 1 ? films[films.length - 1] : null;
      if (word === 'next' || where === 'below') return films[seen];
      return seen > 0 ? films[seen - 1] : null;   // above, earlier, previous
    };

    const linkText = (node) => {
      const out = [];
      let at = 0;
      for (const m of node.value.matchAll(POINTER)) {
        const f = target(m[1], m[2]);
        if (!f) continue;
        if (m.index > at) out.push({ type: 'text', value: node.value.slice(at, m.index) });
        out.push({
          type: 'element',
          tagName: 'a',
          properties: { href: f.href, className: ['film-ref'], ariaLabel: `${m[0]}: ${f.title}`, title: f.title },
          children: [{ type: 'text', value: m[0] }],
        });
        at = m.index + m[0].length;
      }
      if (!out.length) return null;
      if (at < node.value.length) out.push({ type: 'text', value: node.value.slice(at) });
      return out;
    };

    const walk = (node) => {
      if (!node.children) return;
      const next = [];
      for (const child of node.children) {
        if (child.type === 'text') { next.push(...(linkText(child) ?? [child])); continue; }
        if (isJsx(child) && filmOf(child, fm)) seen++;
        else if (isJsx(child) || (child.type === 'element' && !SKIP_TAGS.has(child.tagName))) walk(child);
        next.push(child);
      }
      node.children = next;
    };
    walk(tree);
  };
}
