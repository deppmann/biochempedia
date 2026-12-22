/**
 * words — the lesson's bold terms with their meanings, in the lesson's own words (2026-12-22).
 *
 * Lessons put a term in bold where they explain it. wordsOf() walks the rendered lesson (a hast tree)
 * and keeps a bold term only when the sentence it stands in says what it is. The meaning is that
 * sentence, unchanged; nothing is written here. A bold term whose sentence only uses it is left out:
 * a wrong or half meaning is worse than none.
 *
 * What counts as a defining sentence (RULES, one shape each):
 *   is       "A reflex is a rapid, automatic response…"         the term opens the sentence
 *   named    "…is an epithelial cycle", "gill cells called ionocytes"   the meaning comes first
 *   comma    "a thermoreceptor, a sensor that…"
 *   colon    "active transport: movement across a membrane…"
 *   gloss    "alleles (alternative gene versions)"
 *   behind   "the pocket shifts to grip it (induced fit)"
 * Every other bold term is "loose" ("Encoding turns sights into a mental code" defines, "Adrenaline comes from the
 * inner medulla" does not): the shape cannot tell, so it is listed only once somebody has read it and said yes.
 * A sentence that leans on the one before it ("This is called…") brings that sentence along, and is
 * dropped if that one leans too.
 *
 * Never read: headings, tables, figures, components, quizzes and anything folded in a <details> (the
 * answers to Predict questions live there).
 */

import { createHash } from 'node:crypto';
import { toHtml } from 'hast-util-to-html';

export const fingerprint = (term, meaning) => createHash('sha256').update(`${keyOf(term)}\n${meaning}`).digest('hex').slice(0, 8);

const isJsx = (n) => typeof n.type === 'string' && n.type.startsWith('mdx');
const SKIP = new Set(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'table', 'details', 'figure', 'pre', 'code', 'svg', 'math', 'script', 'style', 'button']);
const squash = (s) => s.replace(/\s+/g, ' ');

function textOf(n) {
  if (n.type === 'text') return n.value;
  if (n.tagName === 'br') return ' ';
  if (isJsx(n) || n.tagName === 'script' || n.tagName === 'style') return '';
  return (n.children || []).map(textOf).join('');
}

/** Full stops that do not end a sentence. */
const ABBR = /(?:\b(?:vs|cf|Dr|Mr|Mrs|Ms|St|Fig|Figs|Eq|No|al|e\.g|i\.e|approx|sp|spp|ca|Jr|U\.S)|\b[A-Z])\.$/;

/** [start, end) of each sentence in a block's text. */
export function sentences(text) {
  const out = [];
  let from = 0;
  for (const m of text.matchAll(/[.!?]["”’')\]]*(?=\s+["“‘'(\[]?[\p{Lu}\d])/gu)) {
    const end = m.index + m[0].length;
    if (ABBR.test(text.slice(from, m.index + 1))) continue;
    out.push([from, end]);
    from = end;
    while (/\s/.test(text[from] || '')) from++;
  }
  if (from < text.length) out.push([from, text.length]);
  return out;
}

const LEANS = /^(?:(?:And|But|So|Thus|Here|Then|Also|Instead|Together|In (?:this|that|these|those|such|both|each)|For (?:this|that|these)|At (?:this|that)|During (?:this|that))\b|(?:It|Its|This|That|These|Those|They|Their|He|She|His|Her|Both|Such|Another|Neither|Either|One|Others?|Some|The (?:first|second|third|other|others|same|latter|former|next|last|result|answer|two|three|four|rest|opposite|reverse))\b)/;
const LABEL = /^(?:Predict|Misconception|Scope|Try|The one idea)\b/;
const PRONOUN = /\b(?:this|these|those|they|it|them|their|its)\s*$/i;
const ART = '(?:an?|the|any|one|each|every)';
const words = (s) => (s.match(/[\p{L}\p{N}][\p{L}\p{N}’'-]*/gu) || []).length;
const abbreviation = (t) => /^[A-Z0-9][A-Za-z0-9αβγδ+-]{0,7}s?$/.test(t) && (t.match(/[A-Z]/g) || []).length > 1;

/** The shape of definition a sentence gives a term, or null. `pre` and `post` are the sentence before and after it. */
export function shapeOf(pre, term, post) {
  const p = pre.trimEnd();
  const after = post.replace(/^["”’]/, '');
  // "T (short form) is": step over a short form between the term and its meaning.
  const paren = /^\s\(([^()]*)\)/.exec(after);
  const rest = paren ? after.slice(paren[0].length) : after;

  const opens = /^["“]?(?:(?:An?|The|Each|Every|In [\p{L} -]{3,30}, (?:an?|the)?)\s*)?["“]?$/u.test(p);
  if (opens) {
    const v = /^,?\s(is|are|was|means|mean|refers to|refer to|describes|describe)\s(.*)$/s.exec(rest);
    if (v) {
      const tail = v[2].replace(/^(?:simply|just|usually|really|roughly|mostly|largely|therefore|also)\s/, '');
      if (!/^(?:is|are|was)$/.test(v[1])) { if (words(tail) >= 3) return 'is'; }
      else if (new RegExp(`^(?:${ART}|how|when|where|what|anything|everything|something|all|two|three|four)\\s`).test(tail) && words(tail) >= 3
        && !/^(?:the (?:same|most|main|key|only|best|first|second|third|next|last|reason|answer|other|one)|one (?:reason|example|way|of)|an example|a (?:good|common|key|major|classic|useful|second|third|clear|clean|different|poor|better) )/.test(tail)) return 'is';
      else if (/^(?!not\b|used\b|also\b|\p{L}+ed\b|\p{L}+ly\b|\p{L}+ing\b)[\p{L}-]+(?:,? [\p{L}-]+){0,5} (?:that|which|whose|who|where|of|with|from|for|made|in which|between|across)\b/u.test(tail) && words(tail) >= 4
        && !/^(?:common|rare|part|full|small|large|big|high|low|central|key|important|essential|different|similar|independent|specific|sensitive|responsible|necessary|true|good|bad|more|less|most|many|several|like|in|on|at|from|to|for|by|near|above|below|here|there|out|visible|present|absent|free|better|worse|easy|hard|enough)\b/.test(tail)) return 'is';
    }
  }
  if (/^:\s/.test(rest) && words(rest) >= 3 && /^:\s["“]?[\p{Ll}]/u.test(rest) && !/^:\s(?:for example|see|not|if|but|both|and)\b/.test(rest)) return 'colon';
  if (/^,\s/.test(rest)) {
    if (new RegExp(`^,\\s(?:${ART}|meaning|or|in which|where|when|which (?:is|are|means))\\s`).test(rest) && words(rest) >= 3
      && !/^,\s(?:the (?:same|most|main|only|one|other|first|next))\b/.test(rest)
      // "enzymes, the ribosome and mRNA": a list, not a meaning.
      && !/^,\s(?:an?|the|any|one|each|every|or)\s[^,.;:()]{1,40}(?:,\s(?:and|or)|\s(?:and|or)\s(?:an?|the))\s[^,.;:()]{1,40}[.,;]/.test(rest)
      && !/^,\s(?:where|when|or|in which)\s(?:it|they|we|you|he|she)\b/.test(rest)) return 'comma';
  }
  if (paren) {
    const g = paren[1].trim();
    if (words(g) >= 2 && !/^(?:see|read|going|figure|fig|as in|such as|for example|like|e\.g|i\.e|also|short for|formerly|about|from|in|at|on|or|and|not|usually|often|here|the \p{L}+ lesson|mostly|\d|symbol|written|abbreviated|plural|singular|now|once|both|by|near|up to|with|after|before|under|this|left|right|top|bottom|blue|red|Greek|Latin)\b/iu.test(g) && !/\b(?:19|20)\d\d\b/.test(g) && !/[=→]/.test(g)) return 'gloss';
  }
  if (/\($/.test(p) && /^\)/.test(after) && words(p) >= 4 && !abbreviation(term)) return 'behind';
  if (/(?:\bcalled|\bknown as|\btermed|\bnamed|\bnicknamed|\bcalls?(?: (?:this|these|that|it|them))?|\bname (?:for|of) [\p{L} ]{2,40} is)(?: (?:an?|the|its|their))?\s*["“]?$/u.test(p) && words(p) >= 4 && !/\b(?:so-called|not called|never called)\s*$/.test(p)) return 'named';
  if (/\b(?:is|are)(?: (?:an?|the|its|their))?\s*["“]?$/.test(p) && /^(?:[.;:,!]|$|\s\()/.test(after) && words(p) >= 5 && !/^,\s\p{L}+ed\b/u.test(after)) return 'named';
  return null;
}

/** Bold that marks something other than a term. */
export function isTerm(t) {
  const n = words(t);
  if (!n || n > 6 || t.length > 60) return false;
  if (/[.!?=×→≈<>%:]|https?|^\d/.test(t)) return false;
  if (/^(?:not|and|or|but|if|no|yes|all|only|never|both|same|this|that|these|those|you|your|we|it|its|before|after|more|less|increase[sd]?|decrease[sd]?)\b/i.test(t)) return false;
  return /\p{L}{2}/u.test(t);
}

export const keyOf = (t) => {
  const k = squash(t).trim().toLowerCase().replace(/[’']/g, "'").replace(/^(?:an?|the) /, '');
  return k.replace(/(?<=\p{L}{3})(?<!s|u|i|ie)s$/u, '');
};
const slugOf = (t) => keyOf(t).normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '');

/** The words of one block: its bold spans with their places in the block's text. */
function boldIn(block) {
  let text = '';
  const bold = [];
  const walk = (n) => {
    if (n.type === 'text') { text += n.value; return; }
    if (n.tagName === 'br') { text += ' '; return; }
    if (n.tagName === 'ul' || n.tagName === 'ol') return;
    // A formula or component in the line cannot be repeated outside the lesson: its sentence is dropped.
    if (isJsx(n) || SKIP.has(n.tagName)) { text += HOLE; return; }
    const at = text.length;
    (n.children || []).forEach(walk);
    if (n.tagName === 'strong') bold.push({ node: n, at, end: text.length });
  };
  (block.children || []).forEach(walk);
  return { text, bold };
}

/** A page shows its list from this many words up. */
export const MIN_WORDS = 3;
const MAX_WORDS = 60;
const HOLE = '\uFFFC';

/** Every bold span the lesson has in readable prose, each with its verdict. */
export function boldTerms(tree) {
  const out = [];
  const visit = (n, inItem) => {
    if (isJsx(n) || SKIP.has(n.tagName)) return;
    if (n.tagName === 'p' || n.tagName === 'li') {
      const { text, bold } = boldIn(n);
      const cuts = bold.length ? sentences(text) : [];
      for (const b of bold) {
        const raw = text.slice(b.at, b.end);
        const lead = raw.length - raw.trimStart().length;
        const term = squash(raw).trim();
        const row = { term, node: b.node, shape: null, meaning: '', why: '' };
        out.push(row);
        // A list entry that opens with its term: "**Repolarization.** The return toward rest…"
        if ((inItem || n.tagName === 'li') && text.slice(0, b.at).trim() === '' && (/[.:]$/.test(term) || /^\s*:/.test(text.slice(b.end)))) {
          const t = term.replace(/[.:]$/, '');
          const next = cuts.find(([s, e]) => e > b.end + 1 && s <= b.end + 2) ?? null;
          const said = next ? squash(text.slice(b.end, next[1])).replace(/^\s*:?\s*/, '') : '';
          if (isTerm(t) && /^(?:An?|The|Any|How|When|Where|a|an|the|any|how|when)\s/.test(said) && words(said) >= 4 && words(said) <= MAX_WORDS && !/\?$|\uFFFC/.test(said)) {
            let from = b.end;
            while (/[\s:]/.test(text[from])) from++;
            Object.assign(row, { term: t, shape: 'loose', meaning: said, block: n, range: [from, next[1]] });
          } else row.why = 'label';
          continue;
        }
        if (/[.:!?]$/.test(term) || term === squash(text).trim()) { row.why = 'label'; continue; }
        if (!isTerm(term)) { row.why = 'not a term'; continue; }
        const i = cuts.findIndex(([s, e]) => b.at + lead >= s && b.at + lead < e);
        if (i < 0) { row.why = 'no sentence'; continue; }
        let [s, e] = cuts[i];
        // Emphasised lead-ins ("**Predict.** …") are not part of the sentence.
        const pre = squash(text.slice(s, b.at + lead));
        const post = squash(text.slice(b.at + lead + raw.trim().length, e));
        const shape = shapeOf(pre, term, post) ?? 'loose';
        const said = text.slice(s, e);
        if (/\?["”’)]*$/.test(said)) { row.why = 'a question'; continue; }
        const prev = cuts[i - 1];
        const before = prev && !LEANS.test(text.slice(...prev)) && !/\?["”’)]*$/.test(text.slice(...prev)) && !LABEL.test(text.slice(...prev)) ? prev[0] : null;
        const leans = LEANS.test(said) || (shape === 'named' && PRONOUN.test(pre.replace(/\s*(?:is|are|called|known as|termed)(?: (?:an?|the))?\s*$/, '')));
        if (leans && !['gloss', 'comma', 'colon'].includes(shape)) {
          if (before === null) row.why = 'leans on what came before';
          else s = before;
        }
        const span = (from) => {
          const meaning = squash(text.slice(from, e)).trim();
          return meaning.includes(HOLE) || words(meaning) > MAX_WORDS ? null : { meaning, range: [from, e] };
        };
        const own = row.why ? null : span(s);
        // The same with the sentence before it: listed only when read, for "The energy needed to reach that peak is…".
        const wide = before !== null && before !== s ? span(before) : null;
        if (!own && !wide) { row.why ||= /\uFFFC/.test(said) ? 'holds a component' : 'sentence too long'; continue; }
        row.why = '';
        Object.assign(row, own ? { shape, ...own } : { shape: 'loose', ...wide }, { block: n, wide: own ? wide : null });
      }
    }
    for (const c of n.children || []) if (c.type === 'element' || c.type === 'root') visit(c, n.tagName === 'li');
  };
  visit(tree, false);
  return out;
}

/** A stretch of a block as HTML: italics, subscripts and superscripts kept, links and other bold dropped. */
function sliceHtml(block, [from, to], bold) {
  let at = 0;
  const cut = (n) => {
    if (n.type === 'text' || n.tagName === 'br') {
      const v = n.type === 'text' ? n.value : ' ';
      const a = at;
      at += v.length;
      const value = v.slice(Math.max(0, from - a), Math.max(0, to - a)).replace(/\s+/g, ' ');
      return value ? [{ type: 'text', value }] : [];
    }
    if (n.tagName === 'ul' || n.tagName === 'ol') return [];
    if (isJsx(n) || SKIP.has(n.tagName)) { at += HOLE.length; return []; }
    const kids = (n.children || []).flatMap(cut);
    if (!kids.length) return [];
    const keep = ['em', 'i', 'sub', 'sup'].includes(n.tagName) || bold.includes(n);
    return keep ? [{ type: 'element', tagName: n.tagName, properties: {}, children: kids }] : kids;
  };
  return toHtml((block.children || []).flatMap(cut)).trim();
}

/**
 * The list a page shows: one entry a term, A to Z. `read` is what readers have said about this lesson's
 * sentences (src/data/words-read.json): `yes` are the ones they passed, `no` the ones they refused, each by
 * the fingerprint of term and sentence. A sentence nobody has read is listed when its shape is a sure one.
 */
export function wordsOf(tree, read = {}) {
  const yes = new Set(Object.values(read.yes ?? {}));
  const no = new Set(read.no ?? []);
  const seen = new Map();
  for (const r of boldTerms(tree)) {
    if (!r.shape) continue;
    // Its own sentence first, then (only if read and passed) with the sentence before it.
    const pick = [r, r.wide && { ...r.wide, shape: 'loose' }].filter(Boolean)
      .map((o) => ({ ...o, print: fingerprint(r.term, o.meaning) }))
      .find((o) => yes.has(o.print) || (o.shape !== 'loose' && !no.has(o.print)));
    if (!pick) continue;
    const k = keyOf(r.term);
    // A sure sentence beats a looser one; between equals, the first on the page.
    const had = seen.get(k);
    if (had && !(had.shape === 'loose' && pick.shape !== 'loose')) continue;
    seen.set(k, { key: k, term: r.term, meaning: pick.meaning, html: sliceHtml(r.block, pick.range, [r.node]), block: r.block, range: pick.range, id: `word-${slugOf(r.term)}`, node: r.node, shape: pick.shape, print: pick.print });
  }
  return [...seen.values()].sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
}

/** The list as rows: two neighbors in the A to Z that rest on the very same sentence share one ("cGAS; cyclic GMP-AMP"). */
export function rowsOf(list) {
  const rows = [];
  for (const w of list) {
    const last = rows.at(-1);
    if (last && last.words[0].block === w.block && last.words[0].meaning === w.meaning) {
      last.words.push(w);
      last.html = sliceHtml(w.block, w.range, last.words.map((x) => x.node));
    } else rows.push({ words: [w], html: w.html });
  }
  return rows;
}
