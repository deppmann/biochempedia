#!/usr/bin/env node
/** The study finder behind the Sources box: every part of a lesson is read, every way of naming a study is caught, and a long list of capitalized titles does not stall it. */
import assert from 'node:assert/strict';
import { studiesIn, proseOf, stillSaid, yearsToDigits, answers } from './references/lib.mjs';

const names = (t) => studiesIn(t).map((s) => `${s.surname} ${s.year}`.trim());
const cases = [
  ['Teens slept later (Crowley et al., 2014).', ['Crowley 2014']],
  ['Hodgkin and Huxley (1952) fitted the currents.', ['Hodgkin 1952']],
  ['In 1952, Alfred Hershey and Martha Chase labeled the phage.', ['Hershey 1952']],
  ['Experimentally, Ingolia and Murray (2007) tuned the loop.', ['Ingolia 2007']],
  ["Brown, Todd, and Rosenzweig, 'Multiple Duplications of Transport Genes', Molecular Biology and Evolution 15:931-942 (1998).", ['Brown 1998']],
  ['Kessler and colleagues found the same.', ['Kessler']],
  ['The Nobel Prize in 1962 went to three people in March 1963.', []],
];
for (const [text, want] of cases) assert.deepEqual(names(text), want, text);
assert.equal(yearsToDigits('in nineteen fifty-two and two thousand twenty-four, two thousand people'), 'in 1952 and 2024, two thousand people');

const lesson = {
  fm: {
    summary: 'Adams (1901).', objectives: ['Baker (1902).'], anecdotes: [{ text: 'Clark (1903).', source: 'Davis (1904).' }],
    explainLevels: [{ text: 'Evans (1905).' }], practiceQuestions: [{ stem: 'Foster (1906).', rationale: 'Grant (1907).' }],
    mcatQuestions: [{ stem: 'Hughes (1908).', rationale: '' }], scientists: [{ contribution: 'Irwin (1909).', profileSourceAnchor: 'Jensen (1910).' }],
    simulations: [{ attribution: 'Keller (1911).' }], techniques: [{ name: 'Method', blurb: 'Lopez (1912).' }],
  },
  body: 'Morris (1913).\n\n<LessonFigure src="/a.webp" alt="Drawing. Norton (1914)." caption="Source: Olsen (1915)." />\n\n<EquationCard symbols={[["C", "Parker (1916)"]]} />\n\n<details><summary>More</summary>Quinn (1917).</details>',
};
const found = new Set(proseOf(lesson).flatMap((p) => names(p.text)));
for (const [i, n] of 'Adams Baker Clark Davis Evans Foster Grant Hughes Irwin Jensen Keller Lopez Morris Norton Olsen Parker Quinn'.split(' ').entries()) assert.ok(found.has(`${n} ${1901 + i}`), `${n} ${1901 + i} was not found in its part of the lesson`);

assert.ok(answers({ authors: ['van de Groep S'], year: 2020 }, { surname: 'van de Groep', year: '2020' }));
assert.ok(!answers({ authors: ['Crowley SJ'], year: 2014 }, { surname: 'Crowley', year: '2009' }));

const page = ['One 1998 study of 9,508 adults linked childhood adversity to heart disease.'];
assert.ok(stillSaid(page, 'a 1998 study of 9508 adults linked childhood adversity to heart disease'), 'an edited comma must not lose the passage');
assert.ok(!stillSaid(page, 'a 2016 study of 17,000 adults linked childhood adversity to stroke'), 'another study must not pass for this one');

const t = Date.now();
studiesIn(`${'Brain Development and Sensitive Periods Across Behavior, Retrieval, Forgetting, Cognitive, Moral and Socioemotional Development, '.repeat(6)}and Neurodegeneration trace the mechanisms.`);
assert.ok(Date.now() - t < 2000, 'a list of capitalized titles stalls the study finder');
console.log('test-references: every part of a lesson is read, and every short form is caught');
