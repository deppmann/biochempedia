// made-plainer: write src/data/made-plainer.json, the lessons a clarity pass changed, for the
// "Made plainer on <date>" line under each lesson title (src/lib/rewritten.ts) and the "Made plainer"
// list on /updates/ (heartbeat ideas, 2026-12-15 and 2026-12-16).
//
//   node scripts/made-plainer.mjs        # after a clarity-pass PR merges; commit the JSON it writes
//
// Source: git history only. Every first-parent merge on origin/main whose branch is named clarity-*
// is one clarity pass; each lesson.mdx it changed gets an entry dated with the merge day. `moved` is
// true when that merge grew the lesson's "Going deeper" section by at least MOVED_WORDS words: the
// pass moved study detail there. A lesson changed twice keeps its newest pass. No private notes are
// read, so any clone with origin/main fetched writes the same file.
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const OUT = join(ROOT, 'src/data/made-plainer.json');
const REF = process.argv[2] || 'origin/main';
const MOVED_WORDS = 40;
const git = (...a) => execFileSync('git', a, { cwd: ROOT, encoding: 'utf8', maxBuffer: 1 << 28 });

/** Words in the "## Going deeper" section of a lesson at a commit (0 if none). */
function deeperWords(rev, path) {
  let src = '';
  try { src = git('show', `${rev}:${path}`); } catch { return 0; }
  const m = src.match(/^##\s+Going deeper\s*$([\s\S]*?)(?=^##\s|(?![\s\S]))/m);
  return m ? m[1].split(/\s+/).filter(Boolean).length : 0;
}

const merges = git('log', REF, '--first-parent', '--merges', '--date=short', '--pretty=%H %ad %s')
  .trim().split('\n')
  .map((line) => line.match(/^(\w+) (\S+) Merge pull request #(\d+) from deppmann\/(clarity-\S+)/))
  .filter(Boolean)
  .map(([, sha, date, pr]) => ({ sha, date, pr: Number(pr) }));

const bySlug = new Map();
// Oldest first, so a later pass on the same lesson replaces the earlier one.
for (const { sha, date, pr } of merges.reverse()) {
  const files = git('diff', '--name-only', `${sha}^1`, sha, '--', 'src/content/lessons/*/lesson.mdx').trim().split('\n').filter(Boolean);
  for (const path of files) {
    const slug = path.split('/')[3];
    const moved = deeperWords(sha, path) - deeperWords(`${sha}^1`, path) >= MOVED_WORDS;
    bySlug.set(slug, { slug, date, pr, moved });
  }
}

const list = [...bySlug.values()].sort((a, b) => b.date.localeCompare(a.date) || a.slug.localeCompare(b.slug));
writeFileSync(OUT, JSON.stringify(list, null, 1) + '\n');
console.log(`made-plainer: ${list.length} lessons from ${merges.length} clarity passes; ${list.filter((e) => e.moved).length} moved detail into Going deeper.`);
