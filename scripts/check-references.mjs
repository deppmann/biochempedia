#!/usr/bin/env node
/**
 * References guard (source-level). Checks the two files behind the first parts of the Sources box:
 *
 *   src/data/references/<lesson>.json   the full references of one lesson and its films
 *   src/data/course-research.json       what shaped each course
 *
 * FAILS on: a file for a lesson that does not exist; a reference without authors, year, title or link; a DOI that
 * is not one, or a link that is not that DOI; the same paper twice; a year in `match` that is not the
 * reference's own year, the one before or after it (print and online dates differ), or a year in `yearSaid`; a `usedIn` film the lesson
 * does not have; a reference no sentence of the lesson or its films calls for; a course or source id that does not
 * exist or is never used; an open license without a creativecommons.org link, or an open textbook without a
 * license; a source with no plain sentence on what we took from it (a source that was only opened to compare is not listed).
 *
 * A file marked `complete` also FAILS when the lesson or a film of it names a study with no reference.
 *
 * A study the lesson uses without naming anyone ("a 2014 review pooled 47 trials") carries the lesson's words in `said`.
 * FAILS when those words are no longer in the lesson or its films: correct them, or take the reference out. A file
 * marked `unnamedCited` (a reader looked for such studies, and each one found is cited) must also be `complete`.
 *
 * It says nothing about other lessons that still lack references: scripts/references-collect.mjs lists those.
 *
 * Run: node scripts/check-references.mjs   (also run by CI on every push)
 */
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import yaml from 'js-yaml';
import { ROOT, REF_DIR, RESEARCH_FILE, referenceFiles, answers, filmsOf, proseOf, stillSaid, collect, fold, studyName } from './references/lib.mjs';
import { splitMdx } from './lesson-links/lib.mjs';

const fail = [];
const KINDS = ['study', 'dataset', 'report', 'book', 'historical', 'web'];
const PLACES = ['text', 'figure', 'interactive', 'scientist'];
const isUrl = (u) => { try { return new URL(u).protocol === 'https:'; } catch { return false; } };
const read = (f, name) => { try { return JSON.parse(readFileSync(f, 'utf8')); } catch (e) { fail.push(`${name} is not valid JSON: ${e.message}`); return null; } };

let count = 0;
for (const file of referenceFiles()) {
  const slug = file.replace(/\.json$/, '');
  const at = (m) => fail.push(`references/${file}: ${m}`);
  const lessonFile = join(ROOT, 'src', 'content', 'lessons', slug, 'lesson.mdx');
  const data = read(join(REF_DIR, file), `references/${file}`);
  if (!data) continue;
  if (!existsSync(lessonFile)) { at('there is no such lesson'); continue; }
  if (data.lesson !== slug) at(`"lesson" says ${data.lesson}`);
  const { fm, body } = splitMdx(readFileSync(lessonFile, 'utf8'));
  const lesson = { slug, fm: yaml.load(fm) ?? {}, body };
  const films = new Set(filmsOf(lesson.fm).map((f) => f.id));
  const found = collect(lesson);
  const named = found.studies;
  // `complete` tells readers that every study here is cited, so it has to stay true: a study added later needs its reference.
  if (data.complete) for (const s of [...found.studies, ...found.unnamed]) if (!s.reference) at(`says it is complete, but "${studyName(s)}" has no full reference (${s.where}). Add it, or list the name in notStudies if it is not a study`);
  // Forms the collector does not read ("Carl and Gerty Cori isolated G1P in 1936"): the surname and the year in one paragraph.
  if (data.unnamedCited && !data.complete) at('says unnamedCited, but is not marked complete');
  const parts = proseOf(lesson);
  const prose = parts.map((p) => fold(p.text));
  const said = (r) => prose.some((t) => r.match?.some((m) => { const [who, y] = m.split(', '); return t.includes(fold(who.replace(/ et al\.$/, ''))) && (!y || t.includes(y)); }));
  const ids = new Set(); const works = new Set();
  if (!Array.isArray(data.references) || !data.references.length) { at('has no references: remove the file'); continue; }
  for (const r of data.references) {
    count++;
    const say = (m) => at(`${r.id ?? '?'}: ${m}`);
    if (!r.id || ids.has(r.id)) say('id missing or used twice');
    ids.add(r.id);
    if (!Array.isArray(r.authors) || !r.authors.length || r.authors.some((a) => !a.trim())) say('no authors');
    if (!Number.isInteger(r.year) || r.year < 1500 || r.year > 2100) say('no year');
    for (const k of ['title', 'url']) if (!r[k]?.trim()) say(`no ${k}`);
    for (const k of ['title', 'container', 'publisher']) if (/<\/?\w|&\w+;/.test(r[k] ?? '')) say(`${k} holds markup`);
    if (!KINDS.includes(r.kind)) say(`kind "${r.kind}" is not one of ${KINDS.join(', ')}`);
    if (!isUrl(r.url)) say('the link is not an https address');
    if (r.doi && (!/^10\.\d{4,9}\/\S+$/.test(r.doi) || r.url !== `https://doi.org/${r.doi}`)) say('the DOI is malformed, or the link is not https://doi.org/ followed by it');
    const work = (r.doi || r.url).toLowerCase();
    if (works.has(work)) say('the same work is listed twice');
    works.add(work);
    if (r.note !== undefined && !/^[A-Z].{10,200}\.$/.test(r.note)) say('the note must be one or two plain sentences');
    // A historical title keeps its words; a reader is told that the term is no longer used.
    if (/\bmongol(?:oid|ism)|mental(?:ly)? retard|psychomotor retard|human intersexuality|feeble-?minded|\bidiots?\b|imbecil|\bmorons?\b|\bnegro|\binsan(?!ity (?:defen|plea|acquit))/i.test(r.title ?? '') && !r.note) say('the title carries a term that is no longer used: keep it as printed and add a note');
    if (!r.usedIn?.length) say('no usedIn');
    for (const u of r.usedIn ?? []) if (!PLACES.includes(u) && !(u.startsWith('film:') && films.has(u.slice(5)))) say(`usedIn "${u}" is not text, figure, interactive, scientist or one of the lesson's films (${[...films].join(', ')})`);
    for (const m of r.match ?? []) { const y = /\b(1[5-9]\d\d|20\d\d)/.exec(m)?.[1]; if (y && Math.abs(y - r.year) > 1 && !r.yearSaid?.includes(+y)) say(`match "${m}" names another year than ${r.year}`); }
    for (const s of r.said ?? []) if (!stillSaid(parts, s)) say(`the lesson no longer says "${s.slice(0, 90)}": put its new words in "said", or remove the reference if the study is gone`);
    // A study a film uses without naming it has no short form to match; its usedIn names the film instead.
    if (!named.some((s) => answers(r, s)) && !said(r) && !r.said?.length && !r.usedIn?.some((u) => u.startsWith('film:'))) say('no study named in the lesson or its films answers to this reference (check "match")');
  }
}

const research = read(RESEARCH_FILE, 'course-research.json');
if (research) {
  const { COURSES } = await import(join(ROOT, 'src/data/courses.ts'));
  const at = (m) => fail.push(`course-research.json: ${m}`);
  const used = new Set();
  const usable = ['standards', 'framework', 'syllabus', 'course', 'review', 'open-textbook'];
  for (const [id, s] of Object.entries(research.sources)) {
    if (!s.name || !s.publisher) at(`${id} has no name or publisher`);
    if (!isUrl(s.url)) at(`${id}: the link is not an https address`);
    if (!usable.includes(s.kind)) at(`${id}: kind "${s.kind}" is not one of ${usable.join(', ')}`);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(s.accessed ?? '')) at(`${id}: no day it was opened ("accessed")`);
    if (s.kind === 'open-textbook' && !s.license) at(`${id}: an open textbook needs the open license seen on its own page`);
    if (s.license && (!s.license.name || !/^https:\/\/creativecommons\.org\/(licenses|publicdomain)\//.test(s.license.url))) at(`${id}: the license needs its name and its creativecommons.org link`);
  }
  for (const [course, list] of Object.entries(research.courses)) {
    if (!COURSES.some((c) => c.slug === course)) at(`there is no course "${course}"`);
    if (new Set(list.map((u) => u.id)).size !== list.length) at(`${course} lists a source twice`);
    for (const u of list) {
      used.add(u.id);
      if (!research.sources[u.id]) at(`${course} uses "${u.id}", which is not in sources`);
      if (!/^[A-Z].*\.$/.test(u.usedFor ?? '')) at(`${course} / ${u.id}: usedFor must be a plain sentence`);
    }
  }
  for (const id of Object.keys(research.sources)) if (!used.has(id)) at(`${id} is used by no course`);
}

for (const f of fail) console.log(`FAIL  ${f}`);
console.log(`${fail.length ? 'FAIL' : 'ok'}: ${count} full references in ${referenceFiles().length} lessons; ${Object.keys(research?.sources ?? {}).length} course sources`);
process.exit(fail.length ? 1 : 0);
