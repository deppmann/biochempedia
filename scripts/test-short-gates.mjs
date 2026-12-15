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
check('relative test: grade, long words and term load pass or fail it, and each failure is named', () => {
  const lesson = 'The cell moves a very large number of different molecules across its outer boundary, and it does so by several routes that need careful study, so students should look at each route in turn. '.repeat(3);
  const plain = 'A cell moves things in and out through its edge. Some things slip through on their own. Others need a door, and a door is a protein called a channel. The channel opens, and the thing goes through. Then it closes again.';
  const terms = new Set(['channel', 'pump']);
  const ok = relativeTest(plain, lesson, { lessonTerms: terms, lowerTerms: new Set(['channel']), level: 'highschool' });
  assert.ok(ok.simpler && ok.fails.length === 0, JSON.stringify(ok));
  const hard = 'Transmembrane flux of heterogeneous macromolecular substrates necessitates conformationally regulated electrochemical gradients, and phosphorylation-dependent gating mechanisms accommodate heterogeneous physiological requirements throughout multicellular organisms. ' + 'Intracellular electrochemical compartmentalization necessitates extraordinarily sophisticated regulatory machinery.';
  const harder = relativeTest(hard, lesson, { lessonTerms: terms, lowerTerms: new Set(), level: 'highschool' });
  assert.ok(!harder.simpler && harder.fails.some((f) => /reading grade/.test(f)) && harder.fails.some((f) => /syllables/.test(f)), JSON.stringify(harder));
  const termy = relativeTest(plain.replace('channel', 'pump') + ' The pump uses energy, and so does the channel.', lesson, { lessonTerms: new Set(['pump', 'channel', 'door']), lowerTerms: new Set(), level: 'highschool' });
  assert.ok(!termy.simpler && termy.fails.some((f) => /new terms/.test(f)) && termy.newTerms.includes('pump'), JSON.stringify(termy));
  const asked = relativeTest(plain, lesson, { lessonTerms: new Set(['channel']), lowerTerms: { has: (t) => t === 'channel' }, level: 'highschool' });
  assert.ok(asked.simpler && asked.newTerms.length === 0, 'lowerTerms may be any object with has()');
  const one = relativeTest(plain, lesson, { lessonTerms: new Set(['channel']), lowerTerms: new Set(), level: 'highschool' });
  assert.ok(one.simpler, 'a version that introduces one term and defines it is still simpler: ' + JSON.stringify(one));
  const tiny = relativeTest('Cells move things.', lesson, { lessonTerms: new Set(), lowerTerms: new Set(), level: 'highschool' });
  assert.ok(!tiny.simpler && tiny.shortGrade === undefined, 'too little text to measure is a Short summary: when unsure, Short summary');
  const g7 = relativeTest(plain, lesson, { lessonTerms: terms, lowerTerms: new Set(), level: 'grade7' });
  assert.ok(g7.cap < ok.cap, 'a lower level has a lower grade cap');
});
check('short status: an up version passes gate 1 only; the down version gets gate 2', () => {
  const ctx = { names: NAMES, isDown: false, lessonBody: 'Water moves. '.repeat(30), lessonTerms: new Set(), lowerTerms: new Set() };
  assert.equal(shortStatus({ level: 'grad', text: 'Water moves across a membrane by osmosis in many very different ways that depend on the cell.' }, ctx).status, 'shown');
  assert.equal(shortStatus({ level: 'grad', text: 'This lesson is about water.' }, ctx).status, 'hide');
  const dense = 'Transmembrane flux of heterogeneous macromolecular substrates necessitates conformationally regulated electrochemical gradients, and phosphorylation-dependent gating mechanisms accommodate heterogeneous physiological requirements throughout multicellular organisms.';
  assert.equal(shortStatus({ level: 'highschool', text: dense }, { ...ctx, isDown: true, lessonBody: 'Water moves across a membrane by osmosis in many ways. '.repeat(30) }).status, 'summary');
  const plain = 'Water moves across a membrane. It goes toward the side with more dissolved stuff. The cell swells when water comes in. The cell shrinks when water leaves. Cells keep the balance with pumps.';
  assert.equal(shortStatus({ level: 'highschool', text: plain }, { ...ctx, isDown: true, lessonBody: 'Water moves across a membrane by osmosis in many ways. '.repeat(30) }).status, 'simpler');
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
// ------------------------------------------------------------------ the hand-marked check set
const cs = JSON.parse(readFileSync(fileURLToPath(new URL('./fixtures/short-gate-checkset.json', import.meta.url)), 'utf8')).items;
check('the check set: 40 or more hand-marked short versions, 8 or more courses, every level', () => {
  assert.ok(cs.length >= 40, `${cs.length} items`);
  assert.ok(new Set(cs.map((c) => c.course)).size >= 8);
  for (const lv of ['grade7', 'highschool', 'college']) assert.ok(cs.some((c) => c.level === lv), lv);
  for (const c of cs) { assert.ok(site.lessons.has(c.slug), `${c.slug} is not a live lesson`); assert.ok(c.reason, c.slug); }
});
check('the check set: the gate agrees with the hand marks (at least 80% overall, no more than one dense version called Simpler)', () => {
  const t = { tp: 0, fp: 0, fn: 0, tn: 0 };
  const miss = [];
  for (const c of cs) {
    const l = site.lessons.get(c.slug);
    const v = gates.statuses(c.slug, levelsOf(l)).get(c.level);
    assert.ok(v && v.status !== 'hide', `${c.slug}: hidden or missing: ${JSON.stringify(v)}`);
    const said = v.status === 'simpler';
    const truth = c.label === 'simpler';
    t[said ? (truth ? 'tp' : 'fp') : truth ? 'fn' : 'tn']++;
    if (said !== truth) miss.push(`${c.slug} (${c.label}; gate ${v.status}${v.why.length ? ': ' + v.why.join('; ') : ''})`);
  }
  const agree = (t.tp + t.tn) / cs.length;
  console.log(`      check set ${cs.length}: gate Simpler & marked simpler ${t.tp}, gate Simpler & marked not ${t.fp}, gate Summary & marked simpler ${t.fn}, gate Summary & marked not ${t.tn}; agreement ${(agree * 100).toFixed(0)}%`);
  for (const m of miss) console.log(`      disagrees: ${m}`);
  assert.ok(agree >= 0.8, `agreement ${agree}`);
  assert.ok(t.fp <= 1, `${t.fp} dense versions called Simpler: ${miss.join(' | ')}`);
  assert.ok(t.tn >= 22, 'must keep calling the dense ones Short summary');
});
const ho = JSON.parse(readFileSync(fileURLToPath(new URL('./fixtures/short-gate-holdout.json', import.meta.url)), 'utf8')).items;
check('the holdout (marked by a reader who never saw the rule): agreement of 75% or more', () => {
  let agree = 0;
  const miss = [];
  for (const c of ho) {
    assert.ok(site.lessons.has(c.slug), `${c.slug} is not a live lesson`);
    const v = gates.statuses(c.slug, levelsOf(site.lessons.get(c.slug))).get(c.level);
    assert.ok(v && v.status !== 'hide', `${c.slug}: hidden or missing`);
    if ((v.status === 'simpler') === (c.label === 'simpler')) agree++; else miss.push(`${c.slug} (marked ${c.label}; gate ${v.status})`);
  }
  console.log(`      holdout ${ho.length}: agreement ${agree}/${ho.length} = ${((agree / ho.length) * 100).toFixed(0)}%`);
  for (const m of miss) console.log(`      disagrees: ${m}`);
  assert.ok(agree / ho.length >= 0.75, `agreement ${agree}/${ho.length}`);
});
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
