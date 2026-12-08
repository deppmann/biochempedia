#!/usr/bin/env node
/**
 * Crisis box guard (source-level; needs no build). 2026-12-06: the psychology
 * lessons' crisis-support box had drifted into five wordings through rewrites.
 *
 * Every lesson line that opens the box ("> **Educational note and crisis
 * support.**") must be exactly the canonical text below, which is the text in
 * the psychology author brief (rule 11). Change it here and in the brief together.
 *
 * Run: node scripts/check-crisis-box.mjs   (also run by CI on every push)
 */
import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';

const OPEN = '> **Educational note and crisis support.**';
const CANON = '> **Educational note and crisis support.** STEMhop lessons are educational and do not diagnose or treat any condition. If you or someone you know needs immediate support, free, confidential help is available: in the US and Canada, call or text **988** for the Suicide & Crisis Lifeline; outside North America, visit **findahelpline.com**; in an immediate emergency, call local emergency services.';

const DIR = join(process.cwd(), 'src', 'content', 'lessons');
const failures = [];
let boxes = 0;
for (const slug of (await readdir(DIR)).sort()) {
  let text;
  try { text = await readFile(join(DIR, slug, 'lesson.mdx'), 'utf8'); } catch { continue; }
  text.split('\n').forEach((line, i) => {
    if (!line.trimStart().startsWith(OPEN)) return;
    boxes++;
    if (line.trim() !== CANON) failures.push(`${slug}/lesson.mdx:${i + 1}: crisis box differs from the canonical text`);
  });
}
for (const f of failures) console.log(`FAIL  ${f}`);
console.log(`check-crisis-box: ${boxes} box(es), ${failures.length} failure(s)`);
process.exit(failures.length ? 1 : 0);
