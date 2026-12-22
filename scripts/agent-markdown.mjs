/**
 * agent-markdown — after the build, write a plain Markdown copy of every lesson for AI agents.
 *
 *   node scripts/agent-markdown.mjs <dist>        (run by the build: astro.config.mjs, astro:build:done)
 *
 * For each lesson in <dist>/catalog.json it reads the built page <dist>/lessons/<slug>/index.html and
 * writes <dist>/lessons/<slug>.md: title, summary, what you'll learn, then the lesson prose with its
 * section headings, lists, tables, worked examples, "check your prediction" answers, figure captions
 * and image descriptions, "Words on this page", Equation Cards (as text) and film transcripts. Abbreviations come out spelled
 * out, as on the page. Left out: page furniture, simulations (named, not drawn), the practice and MCAT
 * questions and their answers, notes and highlights. It also writes <dist>/llms-full.txt, every lesson
 * in catalog order.
 *
 * It reads the BUILT page so the copy says exactly what a reader sees. If a page's layout changes so
 * the lesson body can't be found, the build fails rather than shipping empty copies.
 *
 * It also writes <dist>/methods/<slug>.md for every Methods library page that has a film: the method, its summary,
 * the film's title and full transcript, what to know at each level, what it unlocked, where it is taught, sources
 * (Chris, 2026-12-18: transcripts "will make it easier for LLMs and search engines to find the videos").
 *
 * The copies are linked from each lesson page (<link rel="alternate" type="text/markdown">), from
 * /llms.txt and /catalog.json, and served as text/markdown with noindex (public/_headers).
 */
import { fromHtml } from 'hast-util-from-html';
import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { SITE_ORIGIN } from '../src/lib/site-host.mjs';

const dist = process.argv[2] || 'dist';
const SITE = SITE_ORIGIN;
const catalog = JSON.parse(readFileSync(join(dist, 'catalog.json'), 'utf8'));

const cls = (n) => (n.properties?.className || []).join(' ');
const has = (n, c) => (n.properties?.className || []).includes(c);
const find = (n, pred) => {
  if (pred(n)) return n;
  for (const c of n.children || []) { const r = find(c, pred); if (r) return r; }
  return null;
};
const all = (n, pred, out = []) => {
  if (pred(n)) out.push(n);
  for (const c of n.children || []) all(c, pred, out);
  return out;
};
const SKIP = new Set(['script', 'style', 'svg', 'button', 'input', 'select', 'textarea', 'nav', 'form', 'video', 'audio', 'canvas', 'noscript', 'template', 'dialog']);
const squash = (s) => s.replace(/\s+/g, ' ').trim();

/** Plain text of a node, skipping controls and scripts. */
function text(n) {
  if (n.type === 'text') return n.value;
  if (n.type !== 'element' && n.type !== 'root') return '';
  if (SKIP.has(n.tagName) || n.properties?.ariaHidden === 'true') return '';
  if (n.tagName === 'br') return ' ';
  return (n.children || []).map(text).join('');
}

/** Inline Markdown for a run of phrasing content. */
function inline(n) {
  if (n.type === 'text') return n.value.replace(/([*_`\\])/g, '\\$1');
  if (n.type !== 'element') return '';
  if (SKIP.has(n.tagName) || n.properties?.ariaHidden === 'true') return '';
  const inner = () => (n.children || []).map(inline).join('');
  switch (n.tagName) {
    case 'strong': case 'b': { const t = inner().trim(); return t ? `**${t}**` : ''; }
    case 'em': case 'i': { const t = inner().trim(); return t ? `*${t}*` : ''; }
    case 'code': return '`' + text(n) + '`';
    case 'br': return ' ';
    case 'a': {
      const t = inner().trim();
      let href = String(n.properties?.href || '');
      if (!href || href.startsWith('#') || href.startsWith('javascript:')) return t;
      if (href.startsWith('/')) href = SITE + href;
      return t ? `[${t}](${href})` : '';
    }
    default: return inner();
  }
}

const para = (n) => squash(inline(n));

function table(t) {
  const rows = [];
  const walk = (n) => { if (n.tagName === 'tr') rows.push(n); else (n.children || []).forEach((c) => c.type === 'element' && walk(c)); };
  walk(t);
  if (!rows.length) return '';
  const cells = rows.map((r) => (r.children || []).filter((c) => c.tagName === 'td' || c.tagName === 'th').map((c) => para(c).replace(/\|/g, '\\|')));
  const w = Math.max(...cells.map((r) => r.length));
  const line = (r) => '| ' + Array.from({ length: w }, (_, i) => r[i] ?? '').join(' | ') + ' |';
  return [line(cells[0]), '| ' + Array(w).fill('---').join(' | ') + ' |', ...cells.slice(1).map(line)].join('\n') + '\n\n';
}

function list(n, depth = 0) {
  const ordered = n.tagName === 'ol';
  let out = '';
  let i = 1;
  for (const li of n.children || []) {
    if (li.tagName !== 'li') continue;
    const own = { type: 'element', tagName: 'span', children: (li.children || []).filter((c) => c.tagName !== 'ul' && c.tagName !== 'ol') };
    out += `${'  '.repeat(depth)}${ordered ? `${i++}.` : '-'} ${para(own)}\n`;
    for (const sub of li.children || []) if (sub.tagName === 'ul' || sub.tagName === 'ol') out += list(sub, depth + 1);
  }
  return depth === 0 ? out + '\n' : out;
}

const quote = (s) => s.trim().split('\n').map((l) => (l ? `> ${l}` : '>')).join('\n') + '\n\n';

/** Text of a formula: button labels count, <sub>/<sup> become _x and ^x ("I_ion = g_ion × (Vm − E_ion)"). */
function formula(n) {
  if (n.type === 'text') return n.value;
  if (n.type !== 'element' || n.tagName === 'script' || n.tagName === 'style') return '';
  const inner = (n.children || []).map(formula).join('');
  if (n.tagName === 'sub') return `_${inner}`;
  if (n.tagName === 'sup') return `^${inner}`;
  // Block-level pieces (the steps of a worked example) are separated, not run together.
  if (['li', 'p', 'div', 'dt', 'dd', 'br', 'summary'].includes(n.tagName)) return ` ${inner} `;
  return inner;
}

/** An Equation Card as Markdown: what it is for, the formula, the words, the symbols, then its worked parts. */
function equationCard(f) {
  const lines = [];
  const kids = (f.children || []).filter((c) => c.type === 'element');
  const strip = (n) => ({ ...n, children: (n.children || []).filter((c) => !has(c, 'eqc-kicker')) });
  for (const c of kids) {
    if (has(c, 'eqc-purpose')) lines.push(`**Equation card: ${squash(text(strip(c)))}**`);
    else if (has(c, 'eqc-eq')) lines.push('', '    ' + squash(formula(c)), '');
    else if (has(c, 'eqc-say')) { const t = find(c, (x) => has(x, 'eqc-say-text')); if (t) lines.push(`In words: ${squash(text(t))}`); }
    else if (has(c, 'eqc-key')) {
      lines.push('');
      for (const row of (c.children || []).filter((r) => has(r, 'eqc-row'))) {
        const sym = find(row, (x) => has(x, 'eqc-symtxt'));
        const dd = find(row, (x) => x.tagName === 'dd');
        const unit = dd && find(dd, (x) => has(x, 'eqc-unit'));
        const def = dd ? squash(formula({ ...dd, children: (dd.children || []).filter((x) => x !== unit) })) : '';
        lines.push(`- ${squash(formula(sym || row))}: ${def}${unit ? ` (${squash(text(unit))})` : ''}`);
      }
      lines.push('');
    } else {
      const k = find(c, (x) => has(x, 'eqc-kicker'));
      const label = k ? squash(text(k)) : '';
      if (/refresher/i.test(label) || /^Need a refresher/i.test(squash(text(c)))) continue;
      const body = squash(formula(strip(c)).replace(/▶ Read aloud/g, ''));
      if (body) lines.push(`${label ? `${label.replace(/[.:]?$/, ':')} ` : ''}${body}`);
    }
  }
  return quote(lines.join('\n')) ;
}

function figure(f) {
  const c = cls(f);
  if (has(f, 'lf')) return ''; // a film player; its transcript follows it on the page
  if (has(f, 'lesson-figure')) {
    const img = find(f, (n) => n.tagName === 'img');
    const cap = find(f, (n) => n.tagName === 'figcaption');
    const alt = squash(String(img?.properties?.alt || ''));
    // How it was made is the tag in the caption; the page's alt text starts with what the picture shows.
    const tag = cap && find(cap, (n) => has(n, 'fig-ai'));
    if (!tag) throw new Error(`agent-markdown: a lesson figure has no visible label saying how it was made (${img?.properties?.src})`);
    const kind = squash(text(tag)).replace(/^Drawn/, 'drawn');
    const capText = cap ? para(cap).replace(/\s*(AI-generated illustration|AI-painted over a layout drawn by code|Drawn by code)\.?\s*$/i, '') : '';
    return `*Figure (${kind}).* ${capText}${alt ? ` Image: ${alt}` : ''}`.trim() + '\n\n';
  }
  if (has(f, 'eqc')) return equationCard(f);
  // Any other figure is an interactive simulation or diagram on the page.
  const title = squash(text(f)).split('⚙')[0].split(/drag the sliders/i)[0].trim().slice(0, 120);
  return title ? `*Interactive on the lesson page:* ${title}\n\n` : '';
}

function details(d) {
  const sum = find(d, (n) => n.tagName === 'summary');
  const label = sum ? squash(text(sum)) : '';
  const rest = { type: 'element', tagName: 'div', children: (d.children || []).filter((c) => c !== sum) };
  const body = blocks(rest).trim();
  if (!body) return '';
  // The transcript's folded answer (FilmTranscript.astro) is plain text in the Markdown copy: no quote box, no label.
  if (has(d, 'ft-answer')) return `${body}\n\n`;
  if (has(d, 'film-transcript')) {
    const title = label.replace(/^Read the transcript of\s*/i, '').replace(/^[“"]|[”"]$/g, '');
    return `**Film transcript: ${title}**\n\n${body.replace(/^(#+ )?Film transcript:[^\n]*\n+/i, '')}\n\n`;
  }
  return quote(`**${label.replace(/[.:]?$/, '.')}** ${body}`);
}

function blocks(n) {
  let out = '';
  for (const c of n.children || []) {
    if (c.type === 'text') { const t = squash(c.value); if (t) out += t + '\n\n'; continue; }
    if (c.type !== 'element' || SKIP.has(c.tagName)) continue;
    if (c.properties?.ariaHidden === 'true') continue;
    switch (c.tagName) {
      case 'p': { const t = para(c); if (t) out += t + '\n\n'; break; }
      case 'h2': out += `## ${squash(text(c))}\n\n`; break;
      case 'h3': out += `### ${squash(text(c))}\n\n`; break;
      case 'h4': case 'h5': case 'h6': out += `#### ${squash(text(c))}\n\n`; break;
      case 'ul': case 'ol': out += list(c); break;
      case 'blockquote': { const t = blocks(c); if (t.trim()) out += quote(t); break; }
      case 'table': out += table(c); break;
      case 'figure': out += figure(c); break;
      case 'details': out += details(c); break;
      case 'hr': out += '---\n\n'; break;
      case 'aside': break;
      case 'div': case 'section': case 'span': {
        if (has(c, 'design-answer') || has(c, 'hl-notes')) break; // answer boxes and personal notes
        if (has(c, 'table-cards')) { const t = find(c, (x) => x.tagName === 'table'); if (t) out += table(t); break; }
        out += blocks(c);
        break;
      }
      default: { const t = para(c); if (t) out += t + '\n\n'; }
    }
  }
  return out;
}

const full = [
  '# STEMhop: every lesson',
  '',
  `> Every lesson on ${SITE}, as plain Markdown, in course order. One lesson: ${SITE}/lessons/{slug}.md. Index: ${SITE}/llms.txt.`,
  '',
];
let written = 0;
for (const course of catalog.courses) {
  full.push(`# Course: ${course.title}`, '', `${course.tagline} Level: ${course.level}. ${course.url}`, '');
  for (const unit of course.units) {
    for (const l of unit.lessons) {
      const page = join(dist, 'lessons', l.slug, 'index.html');
      if (!existsSync(page)) throw new Error(`agent-markdown: no built page for ${l.slug}`);
      const tree = fromHtml(readFileSync(page, 'utf8'));
      const main = find(tree, (x) => x.tagName === 'div' && has(x, 'lesson-main'));
      // The lesson text is the prose column that carries the lesson title. A lesson with Supports has an
      // earlier prose column holding only the Supports switch, so "the first prose-col" is not enough.
      const cols = main ? (main.children || []).filter((x) => x.tagName === 'div' && has(x, 'prose-col')) : [];
      const body = cols.find((x) => x.properties?.dataLessonTitle !== undefined) ?? cols[0];
      if (!body) throw new Error(`agent-markdown: lesson body not found in ${page}; did the lesson page layout change?`);
      const review = find(tree, (x) => has(x, 'under-review-tag'));
      const builds = find(tree, (x) => has(x, 'builds-on'));
      const buildsOn = builds
        ? 'Builds on: ' + (builds.children || []).filter((x) => x.tagName === 'a' && !has(x, 'bo-why')).map((x) => squash(text(x))).join(' · ')
        : '';
      const head = [
        `# ${l.title}`,
        '',
        `> ${squash(l.summary)}`,
        '',
        `Course: ${course.title}${unit.name && course.units.length > 1 ? ` (${unit.name})` : ''}. Level: ${course.level}.${l.minutes ? ` About ${l.minutes} minutes.` : ''}`,
        `Lesson page (link this one when citing): ${l.url}`,
        ...(review ? ['Note: parts of this lesson are still being checked ("Under review").'] : []),
        '',
      ];
      if (buildsOn) head.push(buildsOn, '');
      if (l.objectives?.length) head.push("## What you'll learn", '', ...l.objectives.map((o) => `- ${squash(o)}`), '');
      // "Words on this page": in the lesson's own copy, for a teacher to lift; not in llms-full.txt, where every
      // one of those sentences already stands in its lesson.
      const rows = all(find(tree, (x) => x.tagName === 'details' && x.properties?.id === 'words') ?? {}, (x) => x.tagName === 'dl')
        .flatMap((dl) => (dl.children || []).filter((x) => x.tagName === 'div'));
      const words = rows.map((d) => `- **${para(find(d, (x) => x.tagName === 'dt'))}**: ${para(find(d, (x) => x.tagName === 'dd'))}`);
      const text1 = (head.join('\n') + '\n' + blocks(body)).replace(/\n{3,}/g, '\n\n').trim();
      const foot = `\n\n---\n\nFrom STEMhop (${SITE}), free lessons by Christopher Deppmann. Lesson text © the authors. Practice questions: ${l.url}\n`;
      writeFileSync(join(dist, 'lessons', `${l.slug}.md`), text1 + (words.length ? `\n\n## Words on this page\n\n${words.join('\n')}` : '') + foot);
      full.push((text1 + foot).replace(/^(#+) /gm, '#$1 '), '');
      written++;
    }
  }
}
writeFileSync(join(dist, 'llms-full.txt'), full.join('\n'));

// Methods library pages with a film (course pages under /methods/ have no .method-hero and are skipped).
let methods = 0;
const mdir = join(dist, 'methods');
for (const slug of existsSync(mdir) ? readdirSync(mdir) : []) {
  const page = join(mdir, slug, 'index.html');
  if (!existsSync(page)) continue;
  const tree = fromHtml(readFileSync(page, 'utf8'));
  const hero = find(tree, (x) => x.tagName === 'section' && has(x, 'method-hero'));
  const film = find(tree, (x) => x.tagName === 'figure' && has(x, 'mfilm'));
  if (!hero || !film) continue;
  const h1 = find(hero, (x) => x.tagName === 'h1');
  const lede = find(hero, (x) => has(x, 'lede'));
  const aka = find(hero, (x) => has(x, 'aka'));
  const filmH = find(film, (x) => has(x, 'mfilm-h'));
  const filmTitle = filmH ? squash(text(filmH)).replace(/^Watch\s*/, '') : '';
  const transcript = find(tree, (x) => x.tagName === 'details' && has(x, 'film-transcript'));
  const src = find(tree, (x) => has(x, 'film-src'));
  const notes = find(tree, (x) => has(x, 'film-notes'));
  const body = find(tree, (x) => x.tagName === 'div' && has(x, 'method-body'));
  const url = `${SITE}/methods/${slug}/`;
  const md = [
    `# ${squash(text(h1 || hero))}`, '',
    ...(lede ? [`> ${squash(text(lede))}`, ''] : []),
    ...(aka ? [squash(text(aka)) + '.', ''] : []),
    `Methods library page (link this one when citing): ${url}`, '',
    `## Film: ${filmTitle}`, '',
    'A narrated film with captions, on the methods page linked above.', '',
    ...(notes ? ['**Film notes**', '', ...all(notes, (x) => x.tagName === 'li').map((li) => `- ${para(li).trim()}`), ''] : []),
    ...(transcript ? [details(transcript).trim(), ''] : []),
    ...(src ? [para(src), ''] : []),
    body ? blocks(body) : '',
  ].join('\n').replace(/\n{3,}/g, '\n\n').trim() + `\n\n---\n\nFrom STEMhop (${SITE}), free lessons by Christopher Deppmann.\n`;
  writeFileSync(join(mdir, `${slug}.md`), md);
  methods++;
}
if (methods < 50) throw new Error(`agent-markdown: only ${methods} methods pages with a film found; did the methods page layout change?`);
console.log(`agent-markdown: ${written} lesson Markdown copies, llms-full.txt and ${methods} methods copies written`);
