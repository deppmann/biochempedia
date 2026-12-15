#!/usr/bin/env node
/**
 * Tests for the gates on short versions (src/lib/short-gates.mjs): the catalog screen, the relative test,
 * and that the hop sentence and the page's level list leave out what the screen hides. Runs from source;
 * needs no build and calls no model.
 *
 *   node scripts/test-short-gates.mjs           the tests (also in CI)
 *   node scripts/test-short-gates.mjs --print   the gate-2 verdict on each of the thirty hand-read versions
 */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { catalogScreen, boldTerms, relativeTest, shortStatus } from '../src/lib/short-gates.mjs';
import { lessonSentence, plain, QUICK_DOWN, QUICK_DOWN_BY_COURSE } from '../src/lib/hop-words.mjs';
import { loadGates } from './short-gates-site.mjs';

let passed = 0;
const check = (name, fn) => { try { fn(); passed++; console.log(`  ok  ${name}`); } catch (e) { console.log(`  FAIL ${name}\n${e.message ?? e}`); process.exitCode = 1; } };

// ------------------------------------------------------------------ the rules, one at a time
const NAMES = { lessons: ['Diffusion and Osmosis', 'Cells', 'Osmosis in Cells and Tissues'], courses: ['Biology', 'Genetics and Molecular Biology', 'AP® Biology exam preparation', 'Brain and Behavior'] };
const hides = (t) => catalogScreen(t, NAMES).hide;

check('catalog screen: a lesson title of three or more words, exact case', () => {
  assert.ok(hides('Cells swap water. Osmosis in Cells and Tissues goes further.'));
  assert.ok(!hides('Cells swap water by osmosis in cells and tissues all day.'), 'lower case is plain words');
  assert.ok(!hides('Cells are small. Diffusion moves things.'), 'a title of fewer than three words is not matched');
  assert.ok(hides('See Diffusion and Osmosis first.'));
});
check('catalog screen: a course title of two or more words', () => {
  assert.ok(hides('In Brain and Behavior you met the amygdala.'));
  assert.ok(hides('Cell Biology covers the nucleus.'));
  assert.ok(hides('AP Biology asks you to compare.'));
  assert.ok(hides('AP® Biology exam preparation asks you to compare.'));
  assert.ok(hides('Developmental Neuroscience adds a timeline.'));
  assert.ok(!hides('Life is science, and life science is fun.'), 'exact case only');
});
check('catalog screen: a one-word course title only in a course frame', () => {
  assert.ok(hides('High school Biology covers this in detail.'));
  assert.ok(hides('A college Psychology unit.'));
  assert.ok(hides('The grade 7 Biology version.'));
  assert.ok(hides('Biology adds the molecules.'));
  assert.ok(hides('Neuroscience traces the circuit.'));
  assert.ok(hides('The Genetics course asks about clones.'));
  assert.ok(!hides('Biology is the study of living things, and a plain subject word is not a course.'));
  assert.ok(!hides('The Physiology of a muscle depends on calcium.'));
  assert.ok(!hides('A cell is the unit of biology.'));
});
check('catalog screen: phrases', () => {
  for (const t of ['Building on cells, the idea is that water moves.', 'This lesson shows how water moves.', 'This course asks how water moves.', 'The college course adds a pump.', 'Next it goes on to the pump.', 'See the next lesson for the pump.']) assert.ok(hides(t), t);
  assert.ok(!hides('The receptor adds a phosphate tag to its own tail.'), 'a molecule that adds is just science');
  assert.ok(!hides('Water moves across the membrane, and the cell adds nothing.'));
});
check('catalog screen: the "In Life Science you learned" recap is kept', () => {
  assert.ok(!hides('In Life Science you learned that water moves. Biology adds the pump.'));
  assert.ok(!hides('  In Life Science you learned about this lesson.'));
  assert.ok(hides('Recall that in Life Science you learned water moves.'), 'only the opening form is exempt');
});
check('catalog screen: says why', () => {
  const r = catalogScreen('This lesson, in Brain and Behavior, shows it.', NAMES);
  assert.ok(r.hide && r.why.some((w) => /Brain and Behavior/.test(w)) && r.why.some((w) => /this lesson/.test(w)), r.why.join('; '));
  assert.deepEqual(catalogScreen('Water moves.', NAMES), { hide: false, why: [] });
});
check('bold terms: folded, trailing punctuation and s dropped', () => {
  const t = boldTerms('A **Receptor** binds a **signal molecule.** and **ATP**. Also **a** and **Receptors**.');
  assert.ok(t.has('receptor') && t.has('signal molecule') && t.has('atp'), [...t].join(','));
  assert.ok(![...t].some((x) => x.length < 3));
});
check('relative test: shorter sentences and no new bold term pass; each failure is named', () => {
  const lesson = 'The cell moves a very large number of different molecules across its outer boundary, and it does so by several routes that need careful study, so students should look at each route in turn.';
  const terms = new Set(['channel', 'pump']);
  const ok = relativeTest('A cell moves things in. It uses a channel.', lesson, { lessonTerms: terms, lowerTerms: new Set(['channel']) });
  assert.ok(ok.simpler, JSON.stringify(ok));
  const longer = relativeTest('A cell that wants to move a very large number of different things in will need a channel, and so it opens one up for them all at once in a single step that is very quick.', lesson, { lessonTerms: terms, lowerTerms: new Set(['channel']) });
  assert.ok(!longer.simpler && longer.shortAvg >= longer.lessonAvg, JSON.stringify(longer));
  const newTerm = relativeTest('A cell moves things in. It uses a pump.', lesson, { lessonTerms: terms, lowerTerms: new Set(['channel']) });
  assert.ok(!newTerm.simpler && newTerm.newTerms.includes('pump'), JSON.stringify(newTerm));
  const asked = relativeTest('A cell moves things in. It uses a pump to do it.', lesson, { lessonTerms: new Set(['pump']), lowerTerms: { has: (t) => t === 'pump' } });
  assert.ok(asked.simpler, 'lowerTerms may be any object with has()');
  const tiny = relativeTest('Cells move things.', lesson, { lessonTerms: new Set(), lowerTerms: new Set() });
  assert.ok(tiny.simpler && tiny.shortAvg === undefined, 'too little text to measure keeps "Simpler"');
});
check('short status: an up version passes gate 1 only; the down version gets gate 2', () => {
  const ctx = { names: NAMES, isDown: false, lessonBody: 'Water moves. '.repeat(30), lessonTerms: new Set(), lowerTerms: new Set() };
  assert.equal(shortStatus({ level: 'grad', text: 'Water moves across a membrane by osmosis in many very different ways that depend on the cell.' }, ctx).status, 'shown');
  assert.equal(shortStatus({ level: 'grad', text: 'This lesson is about water.' }, ctx).status, 'hide');
  const long = 'Water moves across a membrane by osmosis in many very different ways that depend on the cell, its wall, its size, its age, and the salt on either side of it, and the same is true of every other small molecule.';
  assert.equal(shortStatus({ level: 'highschool', text: long }, { ...ctx, isDown: true }).status, 'summary');
});

// ------------------------------------------------------------------ the live lessons
const { site, api, gates, levelsOf } = await loadGates();
const fx = JSON.parse(readFileSync(fileURLToPath(new URL('./fixtures/short-version-verdicts.json', import.meta.url)), 'utf8')).verdicts;
const downKey = (l) => QUICK_DOWN_BY_COURSE[l.course] ?? QUICK_DOWN[l.rank];
const verdictOf = (slug) => { const l = site.lessons.get(slug); return gates.statuses(slug, levelsOf(l)).get(downKey(l)); };
const of = (kind) => Object.entries(fx).filter(([, v]) => v === kind).map(([s]) => s);

check('the thirty hand-read short versions are all on live lessons', () => {
  for (const s of Object.keys(fx)) assert.ok(site.lessons.has(s), `${s} is not a live lesson: update scripts/fixtures/short-version-verdicts.json`);
});
check('the 6 catalog texts are hidden', () => { for (const s of of('catalog')) assert.equal(verdictOf(s)?.status, 'hide', `${s}: ${JSON.stringify(verdictOf(s))}`); });
check('none of the 13 real ones is hidden (the recap form included)', () => {
  const real = [...of('real'), ...of('recap')];
  assert.equal(real.length, 13);
  for (const s of real) assert.notEqual(verdictOf(s)?.status, 'hide', `${s}: ${JSON.stringify(verdictOf(s))}`);
  assert.notEqual(verdictOf('carrying-capacity').status, 'hide');
});
check('at least 9 of the 11 "not simpler" ones come out as "Short summary"', () => {
  const bad = of('notsimpler');
  assert.equal(bad.length, 11);
  const n = bad.filter((s) => verdictOf(s)?.status === 'summary').length;
  console.log(`      ${n} of ${bad.length} "not simpler" versions are a Short summary`);
  assert.ok(n >= 9, `${n} of 11`);
});
{
  const real = [...of('real'), ...of('recap')];
  const simpler = real.filter((s) => verdictOf(s)?.status === 'simpler');
  console.log(`      gate 2 agreement with the 13 real ones: ${simpler.length} stay "Simpler", ${real.length - simpler.length} become "Short summary" (the test is mechanical)`);
  if (process.argv.includes('--print')) for (const s of Object.keys(fx)) console.log(`      ${s.padEnd(42)} ${fx[s].padEnd(11)} ${verdictOf(s)?.status}  ${(verdictOf(s)?.why ?? []).join(' | ').slice(0, 110)}`);
}
check('a hidden short version is in no list: not in the shown levels, and the hop sentence offers no quick link for it', () => {
  let hiddenDown = 0;
  for (const l of site.lessons.values()) {
    const all = levelsOf(l);
    const st = gates.statuses(l.slug, all);
    const shown = gates.shown(l.slug, all);
    for (const [level, s] of st) assert.equal(shown.some((e) => e.level === level), s.status !== 'hide', `${l.slug}/${level}`);
    if (st.get(downKey(l))?.status !== 'hide') continue;
    hiddenDown++;
    const s = lessonSentence(api.hops(l.slug), { slug: l.slug, title: l.title, rank: l.rank, course: l.course, courseTitle: l.courseTitle, explainLevels: shown, authored: { down: [], up: [] }, subject: l.subject });
    assert.ok(!s.lines.simpler || !s.lines.simpler.some((g) => g.quick), `${l.slug}: a hidden short version is still offered`);
    assert.equal(s.quickDown, undefined, l.slug);
  }
  console.log(`      ${hiddenDown} lessons have their one-level-down short version hidden`);
  assert.ok(hiddenDown > 0);
});
check('"Simpler" and "Short summary" only ever apply to the version one level down', () => {
  for (const l of site.lessons.values()) for (const [level, s] of gates.statuses(l.slug, levelsOf(l))) {
    if (level !== downKey(l)) assert.ok(s.status === 'shown' || s.status === 'hide', `${l.slug}/${level}: ${s.status}`);
    else assert.ok(['simpler', 'summary', 'hide'].includes(s.status), `${l.slug}/${level}: ${s.status}`);
  }
});

console.log(`\nshort-gates tests passed (${passed})`);
