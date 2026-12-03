// Side Hops clarity audit, step 1: each card beside the lesson text it follows (2026-12-03).
//
// Chris, on "The polywater scare and a sweaty T-shirt": "It feels like it kind of comes out of nowhere and
// doesn't really give enough context... Why do we care about Polywater? Especially in the context of the
// lesson." A card can only be judged against the section it closes, so this writes one JSON line per card:
//   { slug, n, lesson, course, level, section, sectionText, kind, title, text, words }
// sectionText is the plain text of the ## section the card follows (components and markup stripped,
// first 1,500 characters). The skill side-hops-clarity-audit sends these lines to the judges.
//
//   node scripts/side-hops/audit-context.mjs > cards.jsonl
//   node scripts/side-hops/audit-context.mjs --only water-and-life --only action-potential
//   node scripts/side-hops/audit-context.mjs --course high-school-biology
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

const argv = process.argv.slice(2);
const pick = (flag) => argv.flatMap((a, i) => (a === flag && argv[i + 1] ? [argv[i + 1]] : []));
const only = new Set(pick('--only'));
const courses = new Set(pick('--course'));

const frontmatter = (src) => (/^---\n([\s\S]*?)\n---/.exec(src) || [])[1] || '';
const field = (fm, k) => ((new RegExp(`^${k}:\\s*["']?([^"'\\n]+?)["']?\\s*$`, 'm').exec(fm)) || [])[1];
const plain = (mdx) => mdx
  .replace(/^import .*$/gm, '')
  .replace(/<[A-Z][\s\S]*?\/>/g, ' ')            // self-closing components (figures, word banks)
  .replace(/<\/?[A-Za-z][^>]*>/g, ' ')           // other tags, keeping their text
  .replace(/\{[^{}]*\}/g, ' ')
  .replace(/\*\*|__|`/g, '')
  .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
  .replace(/\s+/g, ' ')
  .trim();
const norm = (s) => s.replace(/\{#[^}]*\}$/, '').replace(/[*_`]/g, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim();

/** The ## sections of a lesson: heading text -> body text up to the next ##. */
function sections(src) {
  const out = new Map();
  const body = src.replace(/^---\n[\s\S]*?\n---/, '');
  const parts = body.split(/^## /m).slice(1);
  for (const p of parts) {
    const nl = p.indexOf('\n');
    out.set(norm(p.slice(0, nl)), plain(p.slice(nl + 1)));
  }
  return out;
}

const lessonFile = new Map();
for (const dir of readdirSync('src/content/lessons')) {
  const f = join('src/content/lessons', dir, 'lesson.mdx');
  if (!existsSync(f)) continue;
  const fm = frontmatter(readFileSync(f, 'utf8'));
  lessonFile.set(field(fm, 'slug') || dir, f);
}

for (const file of readdirSync('src/data/side-hops').filter((x) => x.endsWith('.json')).sort()) {
  const data = JSON.parse(readFileSync(join('src/data/side-hops', file), 'utf8'));
  if (only.size && !only.has(data.slug)) continue;
  const lf = lessonFile.get(data.slug);
  if (!lf) continue;
  const src = readFileSync(lf, 'utf8');
  const fm = frontmatter(src);
  const course = field(fm, 'course') || 'biochemistry';
  if (courses.size && !courses.has(course)) continue;
  const secs = sections(src);
  data.hops.forEach((h, i) => {
    const sectionText = (secs.get(norm(h.afterHeading)) || '').slice(0, 1500);
    console.log(JSON.stringify({
      slug: data.slug, n: i + 1, lesson: field(fm, 'title') || data.slug, course,
      level: field(fm, 'courseChapter') || course, section: h.afterHeading, sectionText,
      kind: h.kind, title: h.title, text: h.text, words: h.text.split(/\s+/).length,
    }));
  });
}
