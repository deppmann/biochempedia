#!/usr/bin/env node
/**
 * words — the check and the desk for "Words on this page" (src/lib/words.mjs).
 *
 *   node scripts/words.mjs --check             the lists still stand (run by CI)
 *   node scripts/words.mjs SLUG                print a lesson's list, and the bold terms left out with the reason
 *   node scripts/words.mjs SLUG --keep "term"  you read its sentence and it says what the term is
 *   node scripts/words.mjs SLUG --drop "term"  you read its sentence and it does not
 *   node scripts/words.mjs SLUG --forget       the lesson no longer defines the terms the check calls lost; fine
 *
 * src/data/words-read.json holds what has been read: per lesson, `yes` (term → fingerprint of its sentence)
 * and `no` (fingerprints refused). One lesson a line, so two branches rarely collide.
 *
 * --check FAILS when a term somebody passed no longer has a defining sentence, in a lesson this change
 * touched (scripts/touched-lessons.mjs); elsewhere it warns. A reworded sentence that still defines the term
 * is fine and only counted. When dist/ is there it also FAILS if, on a built page, a listed term's address
 * is missing or doubled, its sentence is not in the text it points to, or a guide for ages 5 to 10 has a list.
 */
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { fromHtml } from 'hast-util-from-html';
import { lessonTree } from './words-tree.mjs';
import { boldTerms, wordsOf, keyOf, fingerprint, MIN_WORDS } from '../src/lib/words.mjs';
import { touchedLessons } from './touched-lessons.mjs';

const DATA = 'src/data/words-read.json';
const read = JSON.parse(readFileSync(DATA, 'utf8'));
const treeOf = (slug) => lessonTree(`src/content/lessons/${slug}/lesson.mdx`);
const isGuide = (d) => /^(?:biology|minds)-together$/.test(d.course ?? '');
const save = () => writeFileSync(DATA, `{\n${Object.keys(read).sort().map((k) => `${JSON.stringify(k)}: ${JSON.stringify(read[k])}`).join(',\n')}\n}\n`);
const args = process.argv.slice(2);

if (args[0] === '--check') check();
else if (args[0]) desk(args[0], args[1], args[2]);
else { console.error('usage: node scripts/words.mjs --check | SLUG [--keep|--drop "term" | --forget]'); process.exit(2); }

function lost(slug, tree) {
  const now = new Set(wordsOf(tree, read[slug]).map((w) => w.key));
  return Object.keys(read[slug]?.yes ?? {}).filter((k) => !now.has(k));
}

function desk(slug, flag, term) {
  const { tree } = treeOf(slug);
  const mine = (read[slug] ??= { yes: {}, no: [] });
  if (flag === '--keep' || flag === '--drop') {
    const rows = boldTerms(tree).filter((r) => r.shape && keyOf(r.term) === keyOf(term ?? ''));
    if (!rows.length) { console.error(`"${term}" is not a bold term in the text of ${slug}.`); process.exit(1); }
    const listed = wordsOf(tree, mine).find((w) => w.key === keyOf(term));
    const print = listed?.print ?? rows.flatMap((r) => [r, r.wide].filter(Boolean).map((o) => fingerprint(r.term, o.meaning))).find((p) => !mine.no.includes(p)) ?? fingerprint(rows[0].term, rows[0].meaning);
    if (flag === '--keep') { mine.yes[keyOf(term)] = print; mine.no = mine.no.filter((p) => p !== print); }
    else { delete mine.yes[keyOf(term)]; if (!mine.no.includes(print)) mine.no.push(print); }
    save();
  } else if (flag === '--forget') {
    for (const k of lost(slug, tree)) delete mine.yes[k];
    save();
  }
  const list = wordsOf(tree, mine);
  console.log(`${slug}: ${list.length} words${list.length < MIN_WORDS ? ` (fewer than ${MIN_WORDS}: the page shows no list)` : ''}\n`);
  for (const w of list) console.log(`  ${w.term}: ${w.meaning}${mine.yes[w.key] === w.print ? '' : '   [not read yet]'}`);
  const on = new Set(list.map((w) => w.key));
  const out = boldTerms(tree).filter((r) => r.why !== 'label' && r.why !== 'not a term' && !on.has(keyOf(r.term)));
  if (out.length) console.log('\nBold, left out:');
  for (const r of out) console.log(`  ${r.term}: ${!r.shape ? r.why : mine.no.includes(fingerprint(r.term, r.meaning)) ? 'read: its sentence does not say what it is' : 'its sentence may not say what it is; --keep if it does'}`);
}

function check() {
  const fail = [];
  const warn = [];
  const { base, slugs: touched } = touchedLessons(['src/content/lessons']);
  if (!base) console.log('words: NOTE no git base found (set TOUCHED_BASE); lost terms only warn this run.');
  let lists = 0, terms = 0, unread = 0, pages = 0;
  for (const slug of readdirSync('src/content/lessons')) {
    if (!existsSync(`src/content/lessons/${slug}/lesson.mdx`)) continue;
    const { data, tree } = treeOf(slug);
    if (isGuide(data)) { onPage(slug, [], fail); continue; }
    const list = wordsOf(tree, read[slug]);
    const gone = lost(slug, tree);
    if (gone.length) (touched.has(slug) ? fail : warn).push(`${slug}: no longer defined where it is bold: ${gone.join(', ')}. Mend the sentence, or: node scripts/words.mjs ${slug} --forget`);
    unread += list.filter((w) => read[slug]?.yes?.[w.key] !== w.print).length;
    const shown = list.length >= MIN_WORDS ? list : [];
    if (shown.length) lists++;
    terms += shown.length;
    if (!data.draft && onPage(slug, shown, fail)) pages++;
  }
  for (const slug of Object.keys(read)) if (!existsSync(`src/content/lessons/${slug}/lesson.mdx`)) warn.push(`${slug}: in ${DATA} but there is no such lesson`);
  for (const w of warn) console.log(`words: WARN ${w}`);
  for (const f of fail) console.error(`words: FAIL ${f}`);
  console.log(`words: ${terms} terms in ${lists} lessons; ${unread} rest on the shape of their sentence alone; ${pages ? `${pages} built pages checked` : 'no build to check'}.`);
  process.exit(fail.length ? 1 : 0);
}

/** The built page against the lesson: every listed term is there, points at one place, and that place says it. */
function onPage(slug, list, fail) {
  const file = `dist/lessons/${slug}/index.html`;
  if (!existsSync(file)) return false;
  const flat = (s) => s.replace(/\s+/g, '');
  const text = (n) => (n.type === 'text' ? n.value : n.properties?.dataNoHl !== undefined || n.tagName === 'button' ? '' : (n.children || []).map(text).join(''));
  const ids = new Map();
  const items = [];
  let has = false;
  const walk = (n, block) => {
    const p = n.properties ?? {};
    if (p.id === 'words') has = true;
    if (n.tagName === 'strong' && String(p.id ?? '').startsWith('word-')) ids.set(p.id, [...(ids.get(p.id) ?? []), block]);
    if (n.tagName === 'div' && n.children.some((c) => c.tagName === 'dt') && has) {
      const said = text(n.children.find((c) => c.tagName === 'dd'));
      for (const a of n.children.find((c) => c.tagName === 'dt').children) if (String(a.properties?.href ?? '').startsWith('#word-')) items.push({ id: a.properties.href.slice(1), said });
    }
    for (const c of n.children || []) walk(c, ['p', 'li'].includes(n.tagName) ? n : block);
  };
  walk(fromHtml(readFileSync(file, 'utf8')), null);
  if (items.length !== list.length) fail.push(`${slug}: the page lists ${items.length} words, the lesson defines ${list.length} (an old build?)`);
  for (const { id, said } of items) {
    const at = ids.get(id) ?? [];
    if (at.length !== 1) fail.push(`${slug}: #${id} is on the page ${at.length} times`);
    else if (!flat(text(at[0])).includes(flat(said))) fail.push(`${slug}: the meaning listed for #${id} is not in the text it points to`);
  }
  return true;
}
