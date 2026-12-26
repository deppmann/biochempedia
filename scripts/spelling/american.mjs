// American spelling across the site (heartbeat idea, 2026-12-16; Chris 2026-12-14: one sweep per course
// after its clarity pass). British spellings become American in what a reader sees: lesson text, flashcards,
// and the visible words of simulations, pages and data. Word list: british-american.json (the film rule's
// list plus the Neuroscience sweep's, 2026-12-15).
//
//   node scripts/spelling/american.mjs            # list what would change (nothing is written)
//   node scripts/spelling/american.mjs --apply    # change it
//   node scripts/spelling/american.mjs --check    # CI: fail if a swept place has a British spelling
//
// What is never changed: headings (flashcard sections, anchors and film timelines are keyed on them), import
// and export lines, citation and source lines, file names, URLs and paths, attribute values with no space
// (ids, slugs, classes), frontmatter values with no space, flashcard ids and hash keys, and in code files
// anything that is not visible words: only markup text and quoted strings that contain a space are read.
// Courses in HELD are left until their clarity pass ships (their plans hold exact sentence edits); take a
// course out of HELD when its pass has merged, run --apply, and ship it with its Listen clips.
import { readFileSync, writeFileSync, globSync } from 'node:fs';
import { join, dirname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '../..');
export const HELD = new Set(['high-school-biology', 'life-science', 'ap-biology', 'psychology']);
const WORDS = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), 'british-american.json'), 'utf8'));
const WORD_RE = new RegExp(`(?<![\\w-])(${Object.keys(WORDS).sort((a, b) => b.length - a.length).join('|')})(?![\\w])`, 'gi');

const like = (src, dst) => (src.length > 1 && src === src.toUpperCase() ? dst.toUpperCase() : src[0] === src[0].toUpperCase() ? dst[0].toUpperCase() + dst.slice(1) : dst);

/* Proper names that keep the British spelling (journal titles, institutes). Extend when a dry run shows one. */
const PROPER = /\b(?:Sulphur, Louisiana|Nature Human Behaviour|Animal Behaviour|Behavioural (?:Processes|Brain Research|Ecology|Neuroscience)|Behaviour Research and Therapy|British Journal of Haematology|Thrombosis and Haemostasis|Journal of Paediatrics|Archives of Disease in Childhood|Ministry of Defence|(?:[A-Z][\w']+ )+(?:Research )?Centre|(?:[A-Z][\w']+ )*Centre for [A-Z][\w ]+?(?=[,.;)]|$)|Cancer Research UK|Royal [A-Z]\w+ (?:of|for) [A-Z][\w ]+?(?=[,.;)]|$)|Tumour Viruses|electrical activity in giant nerve fibres)\b/g;

/** Spans of a line that must not change: URLs, paths, link targets, attribute values with no space, comments. */
function lockedSpans(line) {
  const spans = [];
  const add = (re) => { for (const m of line.matchAll(re)) spans.push([m.index, m.index + m[0].length]); };
  add(PROPER); // names keep their own spelling: journals, institutes, ministries
  add(/\$\{[^}]*\}/g); // a template expression: names in code, not words
  add(/https?:\/\/\S+/g);
  add(/\]\([^)]*\)/g);
  add(/\{\/\*[\s\S]*?\*\/\}/g);
  add(/\b[\w-]+=(?:"[^"\s]*"|'[^'\s]*'|\{`[^`\s]*`\})/g); // id="centre-surround", class="grey-dot"
  add(/\b(?:href|src|poster|captions|id|class|slug|key|name|for|data-[\w-]+)=(?:"[^"]*"|'[^']*')/g);
  add(/(["'`])[^"'`\s]*\1/g); // a quoted value with no space: a key, id, colour name or class
  add(/[{,]\s*\w+(?=\s*:)/g); // an object key in a JSX prop
  add(/[\w.-]*\/[\w./-]*|[\w-]+\.(?:mp4|vtt|jpg|png|svg|webp|json|mdx|astro|mjs|ts|css)\b/g); // paths and file names
  return spans;
}

function replaceIn(text, offset, locked, hits) {
  return text.replace(WORD_RE, (w, _g, at) => {
    const pos = offset + at;
    if (locked.some(([a, b]) => pos >= a && pos < b)) return w;
    hits.push(w);
    return like(w, WORDS[w.toLowerCase()]);
  });
}

// ---- lessons (.mdx) and flashcards (.json): line by line, prose everywhere except the locked lines --------
const SKIP_LINE = /^\s*(#|import\s|export\s)/;
const CITE_LINE = /^\s*(?:-\s*)?(?:citation|source|sources|cite|ref|reference|doi|journal|pmid)\b/i;
const FM_KEY = /^\s*-?\s*(slug|course|courseChapter|id|image|src|href|film|video|poster|anchor|heading|section|cardId|type|kind|source|sources|captions|key|from|stage|level)\s*:/;
const FM_BARE = /^\s*-?\s*[\w]+:\s*["']?[^\s"']*["']?\s*$/; // a frontmatter value with no space

function fixMdx(src, hits) {
  const lines = src.split('\n');
  let fm = lines[0] === '---' ? 1 : 0;
  return lines.map((line, i) => {
    if (fm === 1 && i > 0 && line === '---') { fm = 2; return line; }
    const inFm = fm === 1 && i > 0;
    if (SKIP_LINE.test(line) && !inFm) return line;
    if (CITE_LINE.test(line)) return line;
    if (inFm && (FM_KEY.test(line) || FM_BARE.test(line))) return line;
    return replaceIn(line, 0, lockedSpans(line), hits);
  }).join('\n');
}

function fixCardJson(src, hits) {
  return src.split('\n').map((line) => {
    if (/"(?:section|id|slug|anchor|lesson|hash|sections)"\s*:/.test(line)) return line;
    if (/^\s*"[^"]+"\s*:\s*"[0-9a-f]{8,}",?\s*$/.test(line)) return line; // heading -> hash map
    return replaceIn(line, 0, lockedSpans(line), hits);
  }).join('\n');
}

// ---- code files (.astro, .ts, .mjs): only visible words -----------------------------------------------------
// .astro: markup text between > and < (outside <script> and <style>), and quoted strings that contain a space
// (sentences, labels, captions), never keys, identifiers, class names or CSS.
function fixCode(src, hits) {
  let out = '';
  const n = src.length;
  // Regions: frontmatter (code), markup, <script>/<style> (code / untouched CSS).
  const regions = [];
  let body = 0;
  if (src.startsWith('---')) {
    const end = src.indexOf('\n---', 3);
    if (end > 0) { regions.push(['code', 0, end + 4]); body = end + 4; }
  }
  let last = body;
  for (const m of src.slice(body).matchAll(/<(script|style)\b[^>]*>[\s\S]*?<\/\1>/g)) {
    const a = body + m.index, b = a + m[0].length;
    regions.push(['markup', last, a]);
    regions.push([m[1] === 'style' ? 'css' : 'code', a, b]);
    last = b;
  }
  regions.push(['markup', last, n]);
  for (const [kind, a, b] of regions) {
    const part = src.slice(a, b);
    if (kind === 'css') { out += part; continue; }
    if (kind === 'code') { out += fixStrings(part, hits); continue; }
    // markup: text nodes, and quoted attribute values / expression strings with a space
    out += part.replace(/>([^<>{}]+)</g, (m, t) => `>${replaceIn(t, 0, lockedSpans(t), hits)}<`)
      .replace(/(\{[^{}]*\})/g, (m) => fixStrings(m, hits))
      .replace(/(\b(?:aria-label|title|alt|placeholder|caption|label|text|summary|note)=")([^"]*\s[^"]*)"/g, (m, k, v) => `${k}${replaceIn(v, 0, lockedSpans(v), hits)}"`);
  }
  return out;
}

function fixStrings(code, hits) {
  return code
    .replace(/(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|('(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"|`(?:[^`\\]|\\.)*`)/g, (m, comment, str) => {
      if (comment) return m;
      if (!/\s/.test(str.slice(1, -1))) return m; // a key, id or class name
      if (/^\s*[.#]?[\w-]+(\s+[.#]?[\w-]+)*\s*$/.test(str.slice(1, -1)) && /[-.#]/.test(str)) return m; // class lists
      return replaceIn(str, 0, lockedSpans(str), hits);
    });
}

// ---- what is swept ------------------------------------------------------------------------------------------
function courseOf(src) {
  const m = src.slice(0, 4000).match(/^course:\s*"?([\w-]+)"?\s*$/m);
  return m ? m[1] : 'biochemistry';
}

export function targets() {
  const out = [];
  for (const f of globSync('src/content/lessons/*/lesson.mdx', { cwd: ROOT })) {
    const src = readFileSync(join(ROOT, f), 'utf8');
    const course = courseOf(src);
    if (HELD.has(course)) continue;
    const slug = basename(dirname(f));
    out.push({ file: f, kind: 'mdx', slug, course });
    const fc = `src/data/flashcards/${slug}.json`;
    try { readFileSync(join(ROOT, fc)); out.push({ file: fc, kind: 'cards', slug, course }); } catch { /* no deck */ }
  }
  for (const g of ['src/components/**/*.astro', 'src/components/**/*.ts', 'src/pages/**/*.astro', 'src/lib/*.ts', 'src/data/*.ts', 'src/data/subject-table.mjs']) {
    for (const f of globSync(g, { cwd: ROOT })) out.push({ file: f, kind: f.endsWith('.astro') ? 'code' : 'script' });
  }
  // Site data shown as text: idea names and blurbs on the map and lesson pages, "why read this next" lines.
  // Only these display fields change; ids, anchors, aliases and search phrases (British readers search too) stay.
  for (const f of ['src/data/topic-graph.json', 'src/data/lesson-links.json']) out.push({ file: f, kind: 'data' });
  return out;
}

const DISPLAY = /^(\s*"(?:name|short|blurb|adds|why)"\s*:\s*)("(?:[^"\\]|\\.)*")(,?\s*)$/;
function fixDataJson(src, hits) {
  return src.split('\n').map((line) => {
    const m = line.match(DISPLAY);
    if (!m || !/\s/.test(m[2])) return line;
    return m[1] + replaceIn(m[2], 0, lockedSpans(m[2]), hits) + m[3];
  }).join('\n');
}

// Lines that hold match terms, not prose: method terms and aka lists are matched against lesson text,
// and the held courses still spell the British way.
const MATCH_LINE = /^\s*(?:terms|aka|aliases|search|keywords|match)\s*:/;
const fixScript = (src, hits) => src.split('\n').map((l) => (MATCH_LINE.test(l) ? l : fixStrings(l, hits))).join('\n');
const FIX = { mdx: fixMdx, cards: fixCardJson, code: fixCode, script: fixScript, data: fixDataJson };

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const mode = process.argv.includes('--apply') ? 'apply' : process.argv.includes('--check') ? 'check' : 'list';
  const changed = [];
  const tally = {};
  const slugs = new Set();
  for (const t of targets()) {
    const abs = join(ROOT, t.file);
    const src = readFileSync(abs, 'utf8');
    const hits = [];
    const next = FIX[t.kind](src, hits);
    if (!hits.length) continue;
    changed.push({ ...t, n: hits.length });
    if (t.slug && t.kind === 'mdx') slugs.add(t.slug);
    for (const h of hits) { const k = `${h.toLowerCase()} -> ${WORDS[h.toLowerCase()]}`; tally[k] = (tally[k] ?? 0) + 1; }
    if (mode === 'apply') writeFileSync(abs, next);
  }
  const total = changed.reduce((s, c) => s + c.n, 0);
  if (mode === 'check') {
    if (total) {
      for (const c of changed.slice(0, 40)) console.error(`  ${c.file}: ${c.n}`);
      console.error(`check-spelling: ${total} British spellings in ${changed.length} files. Run: node scripts/spelling/american.mjs --apply (and re-render Listen clips for changed lessons).`);
      process.exit(1);
    }
    console.log(`check-spelling: no British spellings in the swept lessons, flashcards and pages (held until their clarity pass: ${[...HELD].join(', ')}).`);
  } else {
    console.log(JSON.stringify({ mode, files: changed.length, replacements: total, lessons: slugs.size, pairs: Object.fromEntries(Object.entries(tally).sort((a, b) => b[1] - a[1])) }, null, 1));
    if (process.argv.includes('--slugs')) console.log([...slugs].sort().join(' '));
    if (process.argv.includes('--files')) for (const c of changed) console.log(`${c.n}\t${c.file}`);
  }
}
