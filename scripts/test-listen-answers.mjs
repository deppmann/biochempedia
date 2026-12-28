// test-listen-answers: which folds the lesson player reads, and that nothing already recorded changed
// (2026-12-22; src/lib/listen-answers.mjs, src/lib/rehype-listen.mjs, src/lib/listen-length.ts).
//
//   node scripts/test-listen-answers.mjs
//
// Reads the lessons' own labels, so a fold with a new kind of label fails here until someone decides
// whether it is an answer (add it to ANSWER_LABELS) or not (add it to NOT_ANSWERS below).
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { isAnswerLabel, thinkSeconds, cueFor, answerSpeech, CUES } from '../src/lib/listen-answers.mjs';
import rehypeListen, { hashOf } from '../src/lib/rehype-listen.mjs';
import { answersOf, narrationOf, listenLengthOf } from '../src/lib/listen-length.ts';

let n = 0;
const test = (name, fn) => { fn(); n += 1; console.log(`  ok  ${name}`); };

test('labels that answer a question are read', () => {
  for (const l of ['Check your prediction', 'One way to do it', 'Check your calculation', 'Check', 'Answer', 'Answers to question 2', 'Work it through', 'Work it out',
    'One good answer', 'One answer', 'Test your prediction', 'Test, then check', 'Calculate and check', 'Check answer and rationale', 'One way to test it', '  Check the\n dose ']) assert.ok(isAnswerLabel(l), l);
});

/* Left out on purpose, by pattern. */
const NOT_ANSWERS = [
  /^For teachers/, /^Note for teachers/, /^If it doesn['’]t go as planned$/, /^More safety/, /^See all the numbers$/, /^About these data$/, /^Notes on /,
  /^Optional: where the general formula comes from$/, /^The full routes, step by step$/,
  /^Type \d+: /, /^Compare with full and partial samples and site scoring guide$/,   // the AP free-response practice page
  // Physics: optional further material and the examples' sources, none of them the answer to a question (2026-12-27).
  /^Sources for the examples$/,
  /^(Keep the field fixed while moving the plates|What the flat membrane model leaves out|From an average to a local field)$/,
  /^(Compare the three lever layouts|Find a joint force that points in two directions|Explore a movable tendon attachment)$/,
  /^(Compare equal changes in width|Measure shear and check the flow regime|Find the speed profile with calculus)$/,
  /^(Compare a model with the sprinter’s readings|Try a different setting on the motion control|Use motion graphs to find displacement)$/,
  /^Sources for (the lesson|the motion and the video method|the force diagrams and rocket case|the forces and units)$/,
  /^(How the graph shows a return to the same height|Inertial viewpoints can give different velocities|Why the ideal path is a parabola)$/,
  /^(What a video can reveal about friction|Friction ratios for starting and sliding)$/,
];
test('notes, safety, data and derivations are not read, nor is a label nobody has ruled on', () => {
  for (const l of ['For teachers: Virginia standards', 'Note for teachers and families', 'If it doesn’t go as planned', 'More safety: the erosion walk', 'See all the numbers', 'Notes on the sources',
    'Optional: where the general formula comes from', 'Type 2: Respirometer with graphing (made-up data, 9 points)', 'A label nobody has seen', '', undefined]) assert.ok(!isAnswerLabel(l), String(l));
});
test('every fold in the lessons is either an answer or left out on purpose', () => {
  const unknown = new Map();
  let answers = 0;
  for (const d of readdirSync('src/content/lessons')) {
    const f = join('src/content/lessons', d, 'lesson.mdx');
    if (!existsSync(f)) continue;
    for (const m of readFileSync(f, 'utf8').matchAll(/<details\b[^>]*>\s*<summary\b[^>]*>([\s\S]*?)<\/summary>/g)) {
      const l = m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
      if (isAnswerLabel(l)) { answers += 1; assert.ok(!NOT_ANSWERS.some((re) => re.test(l)), `both an answer and not: ${l}`); } else if (!NOT_ANSWERS.some((re) => re.test(l))) unknown.set(l, d);
    }
  }
  assert.ok(answers > 2000, `${answers} answers`);
  assert.deepEqual([...unknown], [], 'new fold labels: rule on each (ANSWER_LABELS in src/lib/listen-answers.mjs, or NOT_ANSWERS here)');
});
test('a design gets longer to think and its own spoken line', () => {
  assert.equal(thinkSeconds('Check your prediction'), 6);
  assert.equal(thinkSeconds('One way to do it'), 10);
  assert.equal(CUES[cueFor('Check your prediction')], 'Here’s the answer.');
  assert.equal(CUES[cueFor('One way to do it')], 'Here’s one way to do it.');
});

/* A small lesson as the plugin sees it. */
const t = (value) => ({ type: 'text', value });
const h = (tagName, ...children) => ({ type: 'element', tagName, properties: {}, children });
const jsx = (name, ...children) => ({ type: 'mdxJsxFlowElement', name, attributes: [], children });
const fold = (label, ...body) => jsx('details', jsx('summary', t(label)), ...body);
const run = (...children) => { const tree = { type: 'root', children }; rehypeListen()(tree, { path: 'x.mdx' }); return tree; };
const prose = () => [
  h('p', t('Raise the salt to 10'), h('sup', t('-3')), t(' M. The rate = 5 × 2, or −4 mV (Hille, 1967).')),
  h('ul', h('li', t('CO'), h('sub', t('2')), t(' leaves → the leaf.'))),
  h('blockquote', h('p', t('A box.'))),
];
test('text outside folds keeps the hash its clip was recorded under', () => {
  // Fixed values, made with the plugin as it was before answers were read. If one changes, about 40,000 clips are orphaned.
  const { children: [p, ul, bq] } = run(...prose());
  assert.equal(p.properties.dataSay, hashOf('Raise the salt to 10 to the -3 M. The rate = 5 times 2, or minus 4 mV (Hille, 1967).'));
  assert.equal(p.properties.dataSay, '5284a235e440');
  assert.equal(p.properties.dataSayQuiet, '970563d7e4e3');
  assert.equal(ul.children[0].properties.dataSay, '158baa652516');
  assert.equal(p.properties.dataSayWords, undefined);
  assert.equal(bq.children[0].properties.dataSay, undefined);
});
test('an answer beside it changes nothing, and is marked for the player', () => {
  const alone = run(...prose()).children;
  const { children } = run(...prose(), fold('Check your prediction', h('p', t('It falls to 8 mV.')), h('blockquote', h('p', t('8 = 8'))), h('table'), jsx('EquationCard'), h('ul', h('li', t('One.')))));
  for (let i = 0; i < 2; i++) assert.deepEqual(children[i], alone[i]);
  const f = children[3], attr = Object.fromEntries(f.attributes.map((a) => [a.name, a.value]));
  assert.deepEqual(attr, { 'data-listen-answer': '6', 'data-listen-cue': 'answer' });
  assert.equal(f.children[1].properties.dataSay, hashOf('It falls to 8 millivolts.'));
  assert.equal(f.children[1].properties.dataSayWords, 5);
  assert.equal(f.children[2].children[0].properties.dataSay, undefined, 'a box in a fold is skipped');
  assert.ok(f.children[5].children[0].properties.dataSay, 'a list in a fold is read');
});
test('an answer written on the same line as its label is read too', () => {
  const { children: [f] } = run(fold('Check your calculation', t('Pale: about '), h('strong', t('23%')), t('.')));
  assert.equal(f.children[1].tagName, 'span');
  assert.equal(f.children[1].properties.dataSay, hashOf('Pale: about 23%.'));
});
test('a fold that is no answer stays unread, and so does an answer with nothing but a box', () => {
  const { children } = run(fold('For teachers', h('p', t('Words.'))), fold('Check your prediction', h('blockquote', h('p', t('8 = 8')))));
  assert.equal(children[0].children[1].properties.dataSay, undefined);
  assert.deepEqual(children.map((c) => c.attributes), [[], []]);
});

test('math in an answer is said in words', () => {
  for (const [a, b] of [
    ['10^-3 M', '10 to the minus 3 molar'], ['Copies = 1 × 2^{10} = 1,024.', 'Copies equals 1 times 2 to the 10 equals 1,024.'],
    ['8 mV / 50 pA = 160 MΩ', '8 millivolts divided by 50 picoamps equals 160 megohms'], ['40 ÷ 17.0 ≈ 2.4 ms', '40 divided by 17.0 is about 2.4 milliseconds'],
    ['+60 − (−5) = +65 mV', 'plus 60 minus (minus 5) equals plus 65 millivolts'], ['ATP → AMP + PPᵢ', 'ATP gives AMP plus PP i'], ['300 → 330', '300 to 330'],
    ['0.30 mg O2 L^-1 h^-1', '0.30 milligrams O2 per liter per hour'], ['Ca^{2+} and Cl^{-}, K+ and Na⁺', 'calcium and chloride, potassium and sodium'], ['NAD⁺', 'NAD plus'], ['CO₂ and CO2', 'C-O 2 and C-O 2'], ['a 20 nm gap of 20 nm', 'a 20 nanometer gap of 20 nanometers'], ['I^{A}i', 'I-A i'], ['above the 12 mV threshold, and the 12 mV of drive', 'above the 12 millivolt threshold, and the 12 millivolts of drive'], ['Dlx1/2 mice', 'Dlx1/2 mice'], ['A^{y/A}^y dies, A^{y/a} and a/a live', 'A-y A-y dies, A-y a and a-a live'], ['an N-X-S/T site', 'an N-X-S/T site'], ['L/P = 10, in M/P layers', 'L over P equals 10, in M/P layers'], ['E_{Na}’s 17.5 mV', 'E Na’s 17.5 millivolts'],
    ['r² = 0.7³', 'r squared equals 0.7 cubed'], ['ΔG°′ = −7.3 kcal/mol', 'delta G naught prime equals minus 7.3 kilocalories per mole'], ['5′-AUGCCU-3′', '5 prime A-U-G-C-C-U 3 prime'],
    ['a 9:3:3:1 ratio at 8:30', 'a 9 to 3 to 3 to 1 ratio at 8:30'], ['20–30 °C', '20 to 30 degrees Celsius'], ['call 1-800-222-1222 or 988', 'call 1-800-222-1222 or 988'],
    ['26/38 is about 1/3', '26 over 38 is about one third'], ['TGF-β and β-lactamase', 'TGF beta and beta lactamase'],
  ]) assert.equal(answerSpeech(a), b);
});
test('plain words come through as they are', () => {
  for (const s of ['No. River flow, temperature and wind vary, so a well-known rule (and its limits) still holds.', 'It’s a 50-year-old idea: “use it or lose it”.', 'Pre- and post-synaptic cells; go/no-go and BAX/BAK.', 'A 2-person relay takes about 3 days, and the 2N cells wait.'])
    assert.equal(answerSpeech(s), s);
});

test('the printed length counts the answers and the waits', () => {
  const body = 'Why does it fall?\n\n**Predict.** Up or down?\n\n<details>\n<summary>Check your prediction</summary>\n\nIt falls.\n\n> a box\n\n- one two\n- three\n\n</details>\n\n<details>\n<summary>For teachers</summary>\n\nNot read at all.\n\n</details>\n\n## Going deeper\n\n<details>\n<summary>Answer</summary>\n\nMore.\n\n</details>\n';
  const a = answersOf(body.split('## Going deeper')[0]);
  assert.deepEqual({ answers: a.answers, words: a.words, items: a.items }, { answers: 1, words: 5, items: 3 });
  assert.deepEqual(narrationOf(body.split('## Going deeper')[0]), { words: 8, items: 2 }, 'the prose count itself is as it was');
  const l = listenLengthOf({ body, clips: 1 });
  assert.equal(l.answers, 1);
  assert.ok(Math.abs(l.narrationSec - (13 / 131 * 60 + 5 * 0.35 + 6 + 1.6)) < 0.01, String(l.narrationSec));
  assert.equal(listenLengthOf({ body, clips: 0 }).totalSec, 0);
});

console.log(`test-listen-answers: ${n} tests pass`);
