#!/usr/bin/env node
/**
 * Flashcard deck guard (source-level; needs no build).
 *
 * Every deck in src/data/flashcards/<slug>.json must match a lesson and pass
 * the card schema (type, level 1–4, goals, cloze markup, a source quote).
 * FAILS on schema errors. A card whose quote is no longer in its lesson is
 * hidden on the page, so it FAILS when this change touched that lesson or deck
 * (2026-12-06: PR #567 rewrote the Minds Together guides and silently hid their
 * cards). In lessons the change did not touch it only WARNS, so an old drift
 * never blocks someone else's edit. A section changed since the deck was
 * written always only warns: run `node scripts/flashcards/stale.mjs <slug>`.
 * The fix is to redraft the listed cards (scripts/flashcards/README.md).
 *
 * "Touched" comes from scripts/touched-lessons.mjs (base: TOUCHED_BASE, HEAD^1
 * in CI, else the merge-base with origin/main). If no base resolves it says so
 * and falls back to warning only.
 *
 * Run: node scripts/check-flashcards.mjs   (also run by CI on every push)
 */
import { readdir, readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { touchedLessons } from './touched-lessons.mjs';
import { execSync } from 'node:child_process';
import { splitMdx, checkDeck } from './flashcards/lib.mjs';

const DIR = join(process.cwd(), 'src', 'data', 'flashcards');
const failures = [];
const warnings = [];
const { base, slugs: touched } = touchedLessons();
if (!base) console.log('check-flashcards: NOTE no git base found (set TOUCHED_BASE); lost quotes only warn this run.');
/* A quote this change did not lose (2026-12-18, American-spelling sweep): a card whose quote was already missing
   from its lesson at the base only warns, so a change that touches many lessons is not blocked by older drift. */
const cardOf = (e) => e.match(/card ([^:]+):/)?.[1] ?? e;
function lostAtBase(slug) {
  try {
    const show = (path) => execSync(`git show ${base}:${path}`, { stdio: ['ignore', 'pipe', 'ignore'], maxBuffer: 1 << 26 }).toString();
    const oldDeck = JSON.parse(show(`src/data/flashcards/${slug}.json`));
    const { body: oldBody } = splitMdx(show(`src/content/lessons/${slug}/lesson.mdx`));
    return new Set(checkDeck(oldDeck, oldBody).errors.filter((e) => /quote not found/.test(e)).map(cardOf));
  } catch { return new Set(); }
}
const files = existsSync(DIR) ? (await readdir(DIR)).filter((f) => f.endsWith('.json')).sort() : [];
for (const f of files) {
  const deck = JSON.parse(await readFile(join(DIR, f), 'utf8'));
  const lesson = join(process.cwd(), 'src', 'content', 'lessons', deck.slug ?? '', 'lesson.mdx');
  if (`${deck.slug}.json` !== f) { failures.push(`${f}: slug "${deck.slug}" does not match the file name`); continue; }
  if (!existsSync(lesson)) { failures.push(`${f}: no lesson ${deck.slug}`); continue; }
  const { body } = splitMdx(await readFile(lesson, 'utf8'));
  const { errors, warnings: w, stale } = checkDeck(deck, body);
  const lostBefore = touched.has(deck.slug) ? lostAtBase(deck.slug) : new Set();
  for (const e of errors) {
    const lost = /quote not found/.test(e);
    if (lost && !touched.has(deck.slug)) warnings.push(`${f}: ${e}`);
    else if (lost && lostBefore.has(cardOf(e))) warnings.push(`${f}: ${e} (already lost before this change)`);
    else failures.push(`${f}: ${e}${lost ? ' (this change touched the lesson or deck: redraft the card, see scripts/flashcards/README.md)' : ''}`);
  }
  for (const x of w) warnings.push(`${f}: ${x}`);
  if (stale.length) warnings.push(`${f}: ${stale.length} section(s) changed since generation: ${stale.join('; ')}`);
}
for (const w of warnings) console.log(`warn  ${w}`);
for (const e of failures) console.log(`FAIL  ${e}`);
console.log(`check-flashcards: ${files.length} deck(s), ${touched.size} lesson(s) or deck(s) touched since ${base ? base.slice(0, 9) : 'no base'}, ${failures.length} failure(s), ${warnings.length} warning(s)`);
process.exit(failures.length ? 1 : 0);
