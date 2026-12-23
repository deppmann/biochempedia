/**
 * rehype-listen — mark each readable block of a lesson so the Listen player can read it aloud.
 *
 * Runs AFTER rehype-sub-sup (so <sub>/<sup> already exist). For every paragraph, list item and
 * blockquote paragraph in the lesson prose it adds data-say="<hash>", where hash is the first 12
 * hex digits of sha256(speakable text). It skips anything inside details/summary (but see "Folded answers"), tables, figures,
 * code/pre, headings, blockquotes (the lesson's callout boxes: "The one idea to carry", "The key
 * inference", worked-number lines; Chris 2026-12-03 "narration should skip over boxes") and MDX components
 * (mdxJsx* nodes: EquationCard, Support, CER...) and the "Your answer first" box, which the player does not read.
 *
 * A block that cites studies in brackets also gets data-say-quiet="<hash>": the same text without the
 * citations (src/lib/citations.mjs), listed with variant "nocite" so it is recorded too (2026-12-03).
 *
 * Folded answers (2026-12-22). A <details> fold whose label says it answers the question above it ("Check
 * your prediction", "One way to do it"; the rule is isAnswerLabel in src/lib/listen-answers.mjs) is read
 * too: its paragraphs and list items are marked like any others, listed with answer: true, and the fold
 * gets data-listen-answer (seconds to think first) and data-listen-cue (which spoken line comes before it)
 * for the player. Boxes, tables, figures and components inside the fold are still skipped, and so is every
 * fold the rule does not name: notes for teachers and families, safety folds, data notes, derivations.
 * An answer's text goes through answerSpeech ("=" is said "equals"), and its block carries data-say-words,
 * the words spoken, for the time left. Nothing outside these folds goes through it: every other block's
 * text, and so its hash and its recorded clip, is exactly what it was.
 *
 * Speakable text is the block's text with <sub>X</sub> read as " sub X", <sup>N</sup> as
 * " to the N", "×" as " times ", "−" as " minus ", and whitespace collapsed.
 *
 * For lesson files (src/content/lessons/<dir>/lesson.mdx) it also writes .listen/<slug>.json, a list
 * of {hash, text, answer?} in reading order (duplicates dropped), which scripts/listen-render.mjs turns into
 * Kokoro clips. .listen/ is gitignored. The hash ties a clip to its exact text: edit a paragraph and
 * its old clip is simply no longer used, and that paragraph is skipped until the next render.
 *
 * It also adds each EquationCard's `say` sentence to the same list (2026-11-06), so the card's
 * "Read aloud" button plays a Kokoro clip too. The site never uses the device voice (Chris:
 * "we should never do that").
 */
import { createHash } from 'node:crypto';
import { withoutCitations } from './citations.mjs';
import { isAnswerLabel, thinkSeconds, cueFor, answerSpeech } from './listen-answers.mjs';
import { mkdirSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const OUT_DIR = fileURLToPath(new URL('../../.listen/', import.meta.url));
const SKIP_TAGS = new Set(['details', 'summary', 'blockquote', 'aside', 'table', 'figure', 'pre', 'code', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'script', 'style', 'svg', 'math', 'button', 'dialog', 'nav']);
const NO_TEXT = new Set(['script', 'style', 'svg', 'math', 'button']);

const hasClass = (n, cls) => { const c = n.properties?.className; return (Array.isArray(c) ? c : String(c || '').split(/\s+/)).includes(cls); };
const isJsx = (n) => n.type === 'mdxJsxFlowElement' || n.type === 'mdxJsxTextElement';

/** How a paragraph writes its small letters: words in the lesson's own prose, ^{…} and _{…} in an answer
 *  (answerSpeech reads those by what they are: a charge, a power, a formula). */
const PLAIN = { sub: (x) => ` sub ${x}`, sup: (x) => ` to the ${x}` };
const MARKED = { sub: (x) => `_{${x}}`, sup: (x) => `^{${x}}` };

/** Text a listener should hear for one node (nested lists excluded: they are read on their own). */
function speak(node, small = PLAIN) {
  if (node.type === 'text') return node.value;
  if (node.type === 'element') {
    if (NO_TEXT.has(node.tagName) || node.tagName === 'ul' || node.tagName === 'ol') return '';
    if (node.tagName === 'br') return ' ';
    const inner = (node.children || []).map((c) => speak(c, small)).join('');
    if (node.tagName === 'sub') return small.sub(inner);
    if (node.tagName === 'sup') return small.sup(inner);
    return inner;
  }
  if (node.type === 'mdxJsxTextElement') return (node.children || []).map((c) => speak(c, small)).join('');
  return '';
}

export function speakable(node) {
  return speak(node)
    .replace(/×/g, ' times ')
    .replace(/−/g, ' minus ')
    .replace(/\s+/g, ' ')
    .trim();
}

export const hashOf = (text) => createHash('sha256').update(text).digest('hex').slice(0, 12);

/** What an EquationCard's Read aloud button says: its `say` prop, with notation spoken as words. */
export const cardSpeakable = (say) => String(say || '')
  .replace(/_/g, ' sub ')
  .replace(/×/g, ' times ')
  .replace(/−/g, ' minus ')
  .replace(/\s+/g, ' ')
  .trim();

/** Every EquationCard's say sentence, wherever it sits in the tree. */
function cards(node, out) {
  for (const c of node.children || []) {
    if (isJsx(c) && c.name === 'EquationCard') {
      const a = (c.attributes || []).find((x) => x.type === 'mdxJsxAttribute' && x.name === 'say');
      const text = cardSpeakable(typeof a?.value === 'string' ? a.value : '');
      if (text) out.push({ hash: hashOf(text), text });
    }
    cards(c, out);
  }
}

/** The label on a fold, or null for anything that is not a fold. */
const plainText = (n) => (n.type === 'text' ? n.value : (n.children || []).map(plainText).join(''));
const nameOf = (n) => (n.type === 'element' ? n.tagName : isJsx(n) ? n.name : null);
function foldLabel(node) {
  if (nameOf(node) !== 'details') return null;
  const find = (n) => { for (const c of n.children || []) { if (nameOf(c) === 'summary') return c; const d = nameOf(c) === 'p' ? find(c) : null; if (d) return d; } return null; };
  const s = find(node);
  return s ? plainText(s).replace(/\s+/g, ' ').trim() : '';
}
function setAttr(node, name, value) {
  if (isJsx(node)) node.attributes = [...(node.attributes || []), { type: 'mdxJsxAttribute', name, value: String(value) }];
  else node.properties = { ...(node.properties || {}), [name]: String(value) };
}

/** A fold written on one line, <details><summary>…</summary>It falls.</details>, has no paragraph to mark:
 *  its words go into a <span>, which looks the same. Null when the fold holds paragraphs. */
const INLINE = new Set(['em', 'strong', 'sub', 'sup', 'code', 'a', 'br', 'del']);
function bareAnswer(fold) {
  const at = (fold.children || []).findIndex((c) => nameOf(c) === 'summary');
  const rest = fold.children.slice(at + 1);
  if (at < 0 || !rest.some((c) => c.type === 'text' && c.value.trim()) || !rest.every((c) => c.type === 'text' || (c.type === 'element' && INLINE.has(c.tagName)))) return null;
  const span = { type: 'element', tagName: 'span', properties: {}, children: rest };
  fold.children = [...fold.children.slice(0, at + 1), span];
  return span;
}

/** A paragraph of a folded answer. */
function markAnswer(node, out) {
  const raw = speak(node, MARKED).replace(/\s+/g, ' ').trim();
  const text = answerSpeech(raw);
  if (!text || !/[\p{L}\p{N}]/u.test(text)) return;
  const hash = hashOf(text);
  node.properties = { ...(node.properties || {}), dataSay: hash, dataSayWords: text.split(' ').length };
  out.push({ hash, text, answer: true });
  const cut = withoutCitations(raw);
  if (cut === raw) return;
  const quiet = answerSpeech(cut);
  if (!/[\p{L}\p{N}]/u.test(quiet)) { node.properties.dataSayQuiet = 'none'; return; }
  const qh = hashOf(quiet);
  if (qh === hash) return;
  node.properties.dataSayQuiet = qh;
  out.push({ hash: qh, text: quiet, variant: 'nocite', answer: true });
}

function mark(node, out) {
  const text = speakable(node);
  if (!text || !/[\p{L}\p{N}]/u.test(text)) return;
  const hash = hashOf(text);
  node.properties = { ...(node.properties || {}), dataSay: hash };
  out.push({ hash, text });
  // The same paragraph without its citations (src/lib/citations.mjs), recorded as a second clip that the
  // lesson player uses unless Citations is on. "none" when nothing would be left to say.
  const quiet = withoutCitations(text);
  if (quiet === text) return;
  if (!/[\p{L}\p{N}]/u.test(quiet)) { node.properties.dataSayQuiet = 'none'; return; }
  const qh = hashOf(quiet);
  node.properties.dataSayQuiet = qh;
  out.push({ hash: qh, text: quiet, variant: 'nocite' });
}

function walk(node, out, say = mark) {
  for (const c of node.children || []) {
    const label = foldLabel(c);
    if (label !== null) {
      if (!isAnswerLabel(label)) continue;
      const before = out.length;
      const bare = bareAnswer(c);
      if (bare) markAnswer(bare, out);
      walk(c, out, markAnswer);
      if (out.length === before) continue;   // only boxes or figures inside: nothing to say
      setAttr(c, 'data-listen-answer', thinkSeconds(label));
      setAttr(c, 'data-listen-cue', cueFor(label));
      continue;
    }
    if (isJsx(c)) continue;
    if (c.type !== 'element') continue;
    if (SKIP_TAGS.has(c.tagName)) continue;
    if (hasClass(c, 'design-answer')) continue;   // the "Your answer first" box (rehype-design-answer): its label and buttons are not lesson prose
    if (c.tagName === 'p') { say(c, out); continue; }
    if (c.tagName === 'li') {
      // A loose list item holds paragraphs: mark those. A tight one is read as one block.
      const hasBlocks = (c.children || []).some((k) => k.type === 'element' && k.tagName === 'p');
      if (!hasBlocks) say(c, out);
      walk(c, out, say);
      continue;
    }
    walk(c, out, say);
  }
}

/** The lesson slug for a lesson file, or null for any other MDX file. */
function lessonSlug(file) {
  const path = (file.path || file.history?.[0] || '').split('\\').join('/');
  const m = /\/src\/content\/lessons\/([^/]+)\/lesson\.mdx?$/.exec(path);
  if (!m) return null;
  const fm = file.data?.astro?.frontmatter;
  return (fm && typeof fm.slug === 'string' && fm.slug) || m[1];
}

export default function rehypeListen() {
  return (tree, file) => {
    const out = [];
    walk(tree, out);
    cards(tree, out);
    const slug = lessonSlug(file);
    if (!slug) return;
    const seen = new Set();
    const list = out.filter((b) => (seen.has(b.hash) ? false : seen.add(b.hash)));
    try {
      mkdirSync(OUT_DIR, { recursive: true });
      writeFileSync(`${OUT_DIR}${slug}.json`, JSON.stringify(list, null, 1) + '\n');
    } catch { /* a read-only checkout still builds; only the render script needs these files */ }
  };
}
