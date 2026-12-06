// touched-lessons: which lessons this change touched, for checks that are strict only on what a PR edits
// (2026-12-06; check-flashcards, check-listen). Compared against TOUCHED_BASE (or the older FLASHCARD_BASE)
// if set, else HEAD^1 in CI (checkout fetch-depth 2: the PR merge ref's base tip, or the previous main on a
// push), else the merge-base with origin/main. The diff includes uncommitted edits. `base` is '' when no
// base resolves; callers then say so and stay lenient.
import { execSync } from 'node:child_process';

const git = (cmd) => { try { return execSync(`git ${cmd}`, { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim(); } catch { return ''; } };

/** @param {string[]} paths repo paths to diff; a lesson folder or `<dir>/<slug>.json` maps to its slug */
export function touchedLessons(paths = ['src/content/lessons', 'src/data/flashcards']) {
  const base = process.env.TOUCHED_BASE || process.env.FLASHCARD_BASE
    || (process.env.GITHUB_ACTIONS ? git('rev-parse --verify -q HEAD^1') : git('merge-base origin/main HEAD'));
  const slugs = new Set();
  if (base) {
    for (const path of git(`diff --name-only ${base} -- ${paths.join(' ')}`).split('\n')) {
      const m = path.match(/^src\/content\/lessons\/([^/]+)\//) ?? path.match(/^src\/data\/[^/]+\/([^/]+)\.json$/);
      if (m) slugs.add(m[1]);
    }
  }
  return { base, slugs };
}
