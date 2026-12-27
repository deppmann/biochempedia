import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { stripTypeScriptTypes } from 'node:module';
import { parseFrontmatter } from '@astrojs/markdown-remark';
import { COURSES, courseOf, courseVisible, unitsFor } from '../../src/data/courses.ts';
import { courseLevelLabel } from '../../src/data/stages.ts';
import { grade, shown, tolerance } from '../../src/lib/physics/practice/core.ts';
import { textNumber } from '../../src/lib/physics/practice/diagrams.ts';
import { families, freshSeed, numericFamilies, problemSignature, sets } from '../../src/lib/physics/practice/index.ts';
import { clearSet, loadSkill, recordAnswer, updateSkill } from '../../src/lib/physics/practice/storage.ts';
import { parseAnswer } from '../../src/lib/physics/practice/units.ts';

function close(actual, expected, epsilon = 1e-10 * Math.abs(expected)) {
  assert(Math.abs(actual - expected) <= epsilon, `expected ${expected}, got ${actual} (within ${epsilon})`);
}

const diagrams = (problem) => {
  const marks = problem.diagram.marks;
  return {
    arrows: marks.filter(({ kind }) => kind === 'arrow'),
    dots: marks.filter(({ kind }) => kind === 'dot'),
    lines: marks.filter(({ kind }) => kind === 'line'),
    labels: marks.filter(({ kind }) => kind === 'text').map(({ label }) => label),
  };
};

function graphConsistent(problem, abscissas, ordinates) {
  const { dots, labels, arrows } = diagrams(problem);
  assert.equal(dots.length, abscissas.length);
  const zeroY = arrows[1].from[1];
  close(arrows[1].to[1], zeroY);
  for (const [index, value] of abscissas.entries()) {
    const xFraction = (dots[index].at[0] - dots[0].at[0]) / (dots.at(-1).at[0] - dots[0].at[0]);
    close(xFraction, value / abscissas.at(-1));
    assert(labels.includes(textNumber(value)));
    assert(labels.includes(textNumber(ordinates[index])));
    assert.equal(Math.sign(zeroY - dots[index].at[1]), Math.sign(ordinates[index]));
  }
  const index = ordinates.findIndex((value) => value !== 0);
  const yScale = (zeroY - dots[index].at[1]) / ordinates[index];
  assert(yScale > 0);
  for (const [i, value] of ordinates.entries()) close(zeroY - dots[i].at[1], yScale * value, 1e-10);
}

function elbow(problem, g) {
  assert(0 < g.attachmentCm && g.attachmentCm < g.armCm && g.armCm < g.wristCm);
  assert(g.angleDeg >= 55 && g.angleDeg <= 90);
  const { arrows, labels } = diagrams(problem);
  const [pull, arm, wrist] = arrows;
  const moment = g.wristN * g.wristCm + g.armN * g.armCm;
  close((wrist.from[0] - 65) / (arm.from[0] - 65), g.wristCm / g.armCm);
  close((pull.from[0] - 65) / (wrist.from[0] - 65), g.attachmentCm / g.wristCm);
  assert(arm.to[1] > arm.from[1] && wrist.to[1] > wrist.from[1]);
  const angle = Math.atan2(pull.from[1] - pull.to[1], pull.from[0] - pull.to[0]);
  close(angle * 180 / Math.PI, g.angleDeg);
  assert(labels.includes(`${g.wristN} N · ${g.wristCm} cm`) && labels.includes(`${g.armN} N · ${g.armCm} cm`));
  const up = moment / g.attachmentCm;
  const joint = { x: up / Math.tan(angle), y: g.wristN + g.armN - up };
  close(joint.y * -g.wristCm + up * (g.attachmentCm - g.wristCm) - g.armN * (g.armCm - g.wristCm), 0, 1e-10);
  return { moment, joint, angle };
}

const physics = {
  'h3-velocity-slope': (problem, { startMps, endMps, timeS }) => {
    assert(timeS > 0 && Math.abs(startMps) <= 9 && Math.abs(endMps) <= 21);
    close(startMps + problem.answer * timeS, endMps);
    graphConsistent(problem, [0, timeS], [startMps, endMps]);
  },
  'h3-signed-displacement': (problem, { startMps, endMps, timeS }) => {
    assert(startMps * endMps < 0 && timeS >= 5);
    const timeToTurn = timeS * Math.abs(startMps) / (Math.abs(startMps) + Math.abs(endMps));
    const firstArea = startMps * timeToTurn / 2;
    const secondArea = endMps * (timeS - timeToTurn) / 2;
    close(firstArea + secondArea, problem.answer, 1e-10);
    assert(Math.abs(problem.answer) < Math.abs(firstArea) + Math.abs(secondArea));
    graphConsistent(problem, [0, timeS], [startMps, endMps]);
  },
  'h3-stopping-distance': (problem, { speedMps, reactionS, brakingS }) => {
    const brakingDistance = problem.answer - speedMps * reactionS;
    const acceleration = -speedMps / brakingS;
    close(speedMps ** 2 + 2 * acceleration * brakingDistance, 0, 1e-10);
    assert(problem.answer > speedMps * reactionS && problem.answer < speedMps * (reactionS + brakingS));
    graphConsistent(problem, [0, reactionS, reactionS + brakingS], [speedMps, speedMps, 0]);
  },
  'a16-elbow-tension': (problem, g) => {
    const { moment, angle } = elbow(problem, g);
    close(problem.answer * Math.sin(angle) * g.attachmentCm, moment);
    assert(problem.answer > g.wristN + g.armN);
  },
  'a16-elbow-reaction': (problem, g) => {
    const { joint } = elbow(problem, g);
    close(problem.answer ** 2 - joint.x ** 2, joint.y ** 2);
    assert(joint.x > 0 && joint.y < 0);
  },
  'a16-tiptoe-joint': (problem, { normalN, ankleCm, achillesCm }) => {
    assert(0 < ankleCm && ankleCm < achillesCm);
    const tendon = -problem.answer - normalN;
    assert(tendon > 0);
    // Force balance gives the tendon pull. Check torques about the heel and the ball.
    close(-normalN * achillesCm + problem.answer * (ankleCm - achillesCm), 0, 1e-10);
    close(problem.answer * ankleCm + tendon * achillesCm, 0, 1e-10);
    const { dots, arrows, labels } = diagrams(problem);
    close((dots[0].at[0] - arrows[0].from[0]) / (arrows[1].from[0] - arrows[0].from[0]), ankleCm / achillesCm);
    assert(arrows.every(({ from, to }) => to[1] < from[1]));
    assert(labels.includes(`${ankleCm} cm`) && labels.includes(`${achillesCm} cm`));
  },
  'a24-pipe-flow': (problem, { radiusMm, lengthCm, dropPa, viscosityMpas }) => {
    const radius = radiusMm * 1e-3;
    const speed = problem.answer / (Math.PI * radius ** 2);
    const viscosity = viscosityMpas * 1e-3;
    // Integrate the parabolic profile over the cross-section using Simpson's
    // rule. In normalized radial coordinates the integrand is cubic.
    const profile = (fraction) => dropPa * radius ** 2 * (1 - fraction ** 2) / (4 * viscosity * lengthCm * 1e-2);
    const annulus = (fraction) => 2 * Math.PI * radius ** 2 * fraction * profile(fraction);
    close((annulus(0) + 4 * annulus(0.5) + annulus(1)) / 6, problem.answer);
    assert(1200 * speed * 2 * radius / viscosity < 30);
    const { lines, labels } = diagrams(problem);
    assert(labels.includes(`Radius ${radiusMm} mm`) && labels.includes(`Length ${lengthCm} cm`));
    close((lines[1].from[1] - lines[0].from[1]) / 36, radiusMm);
    close((lines[0].to[0] - 97) / 7, lengthCm);
  },
  'a24-fixed-flow-pressure': (problem, { oldRadiusMm, newRadiusMm, oldDropPa }) => {
    assert(newRadiusMm < oldRadiusMm && problem.answer > oldDropPa);
    close(problem.answer * newRadiusMm ** 4, oldDropPa * oldRadiusMm ** 4);
    const { lines, labels } = diagrams(problem);
    const width = (edge) => lines[edge + 1].from[1] - lines[edge].from[1];
    close(width(0) / width(2), oldRadiusMm / newRadiusMm);
    assert(labels.includes(`${oldRadiusMm} mm`) && labels.includes(`${newRadiusMm} mm`));
    assert.equal(lines[0].to[0] - lines[0].from[0], lines[2].to[0] - lines[2].from[0]);
  },
  'a24-series-pressure': (problem, { wideRadiusMm, narrowRadiusMm, totalDropPa, lengthCm }) => {
    const narrowDrop = problem.answer;
    const wideDrop = totalDropPa - narrowDrop;
    assert(narrowDrop > wideDrop && wideDrop > 0);
    close(narrowDrop * narrowRadiusMm ** 4 / lengthCm, wideDrop * wideRadiusMm ** 4 / lengthCm);
    const { lines, labels, dots } = diagrams(problem);
    assert(lines[0].to[0] === dots[0].at[0] && lines[2].from[0] === dots[0].at[0]);
    close((lines[1].from[1] - lines[0].from[1]) / (lines[3].from[1] - lines[2].from[1]), wideRadiusMm / narrowRadiusMm);
    assert(labels.includes(`Total drop ${totalDropPa} Pa`) && labels.includes(`Length of each tube ${lengthCm} cm`));
  },
  'b3-voltage-slope': (problem, { leftV, rightV, widthCm }) => {
    close(leftV - problem.answer * (widthCm / 100), rightV, 1e-10);
    graphConsistent(problem, [0, widthCm], [leftV, rightV]);
  },
  'b3-membrane-force': (problem, { changeMv, thicknessNm, chargeE, elementaryC }) => {
    close(problem.answer * thicknessNm * 1e-9, -chargeE * elementaryC * changeMv * 1e-3);
    assert.equal(Math.sign(problem.answer), Math.sign(chargeE));
    const { lines, arrows, labels } = diagrams(problem);
    close((lines[1].from[0] - lines[0].from[0]) / 16, thicknessNm);
    assert(arrows[0].to[0] > arrows[0].from[0]);
    assert(labels.includes(`${textNumber(changeMv)} mV`) && labels.includes(`${textNumber(chargeE)} e`));
  },
  'h3-speed-up': (problem, { endMps, timeS }) => close(problem.answer * timeS, endMps),
  'a24-width-flow': (problem, { firstMl, firstMm, newMm }) => close(problem.answer, firstMl * newMm ** 4 / firstMm ** 4),
  'b3-volts-per-meter': (problem, { volts, cm }) => close(problem.answer * cm, volts * 100),
  'b3-point-field': (problem, { leftNc, rightNc, distanceCm, coulombConstant }) => {
    const radius = distanceCm * 1e-2;
    const samplePotential = (x) => coulombConstant * 1e-9 * (leftNc / (radius + x) + rightNc / (radius - x));
    const offset = radius * 1e-4;
    close(samplePotential(0), 0);
    const fieldFromSlope = (samplePotential(-offset) - samplePotential(offset)) / (2 * offset);
    close(problem.answer, fieldFromSlope, 2e-8 * Math.abs(fieldFromSlope));
    const { dots, arrows, labels } = diagrams(problem);
    close(dots[1].at[0] - dots[2].at[0], 14 * distanceCm);
    close(dots[2].at[0] - dots[0].at[0], 14 * distanceCm);
    assert(arrows[0].to[0] > arrows[0].from[0]);
    assert(labels.includes(`${textNumber(leftNc)} nC`) && labels.includes(`${textNumber(rightNc)} nC`));
  },
};

const ranges = {
  'h3-speed-up': [1, 10], 'a24-width-flow': [0.5, 2000], 'b3-volts-per-meter': [10, 10000],
  'h3-velocity-slope': [-3, 3], 'h3-signed-displacement': [-30, 30], 'h3-stopping-distance': [20, 150],
  'a16-elbow-tension': [240, 1500], 'a16-elbow-reaction': [200, 1450], 'a16-tiptoe-joint': [-3600, -650],
  'a24-pipe-flow': [7e-11, 1.7e-7], 'a24-fixed-flow-pressure': [29, 1800], 'a24-series-pressure': [10, 80],
  'b3-voltage-slope': [-5000, 5000], 'b3-membrane-force': [-8e-12, 8e-12], 'b3-point-field': [-225000, 225000],
};

const choicePhysics = {
  'h3-motion-signs': (problem, { arrows }) => {
    assert.equal(problem.answer, arrows.length === 1 ? 2 :
      Math.sign(arrows[0].to[0] - arrows[0].from[0]) === Math.sign(arrows[1].to[0] - arrows[1].from[0]) ? 0 : 1);
  },
  'a16-lever-ranking': (problem, { arrows }) => {
    const nearFirst = arrows[0].from[0] < arrows[2].from[0];
    assert.equal(problem.answer, nearFirst ? 0 : 1);
  },
  'a24-speed-ranking': (problem, { lines, labels }) => {
    const narrowsFirst = (lines[1].from[1] - lines[0].from[1]) < (lines[3].from[1] - lines[2].from[1]);
    assert.equal(problem.answer, labels.includes('Section A') === narrowsFirst ? 0 : 1);
  },
  'b3-field-force': (problem, { labels }) => {
    const choices = ['Negative charge', 'No probe', 'Larger positive charge'];
    assert.equal(problem.answer, choices.findIndex((label) => labels.includes(label)));
  },
};

function checkProblem(family, problem) {
  const { id } = family;
  assert(problem.prompt.length > 30 && problem.diagram.description.length > 30 && problem.steps.length >= 2);
  for (const mark of problem.diagram.marks) {
    const points = 'from' in mark ? [mark.from, mark.to] : [mark.at];
    for (const [x, y] of points) {
      assert(Number.isFinite(x) && x >= 0 && x <= 300 && Number.isFinite(y) && y >= 0 && y <= problem.diagram.height);
    }
  }
  if (problem.kind === 'choice') {
    assert.equal(new Set(problem.choices).size, problem.choices.length);
    assert.equal(grade(problem, String(problem.answer)).status, 'correct');
    assert.equal(grade(problem, String((problem.answer + 1) % problem.choices.length)).status, 'incorrect');
    choicePhysics[id](problem, diagrams(problem));
    return;
  }
  const { answer, mistakes, unit, givens, fields } = problem;
  assert(Number.isFinite(answer) && answer >= ranges[id][0] && answer <= ranges[id][1]);
  const reparsed = {};
  assert.deepEqual(fields.map(({ key }) => key).sort(), Object.keys(givens).sort());
  for (const { key, label, value, unit: givenUnit } of fields) {
    assert(label.length > 0 && givenUnit.length > 0);
    const rendered = textNumber(value).replace(/−/gu, '-');
    reparsed[key] = Number(rendered);
    assert.equal(reparsed[key], givens[key]);
    if (!['elementaryC', 'coulombConstant'].includes(key)) {
      assert(problem.diagram.description.includes(`${textNumber(value)}`), `diagram text omits ${key} (${value})`);
    }
  }
  physics[id](problem, reparsed);
  assert.equal(grade(problem, `${shown(answer)} ${unit}`).status, 'correct');
  assert.equal(grade(problem, String(answer)).status, 'input');
  const finalWorking = problem.steps.at(-1).working;
  assert(finalWorking.includes(`${shown(answer)} ${unit}`));
  for (const [index, { value, help }] of mistakes.entries()) {
    assert(Number.isFinite(value) && help.length > 0);
    assert(Math.abs(value - answer) > tolerance(value) + tolerance(answer), `mistake collides with correct answer: ${help}`);
    assert(!mistakes.slice(index + 1).some((other) =>
      Math.abs(value - other.value) <= tolerance(value) + tolerance(other.value)), 'overlapping misconception ranges');
    assert.equal(grade(problem, `${shown(value)} ${unit}`).message, `Try again. ${help}`);
  }
  const farWrong = 123456789;
  assert.equal(grade(problem, `${farWrong} ${unit}`).message,
    'That value is outside the tolerance. Check your setup, sign and units, then try again.');
}

assert.equal(new Set(families.map(({ id }) => id)).size, families.length);
for (const list of Object.values(sets)) {
  assert(list.length >= 3 && list.length <= 5 && list.some(({ kind }) => kind === 'choice'));
}
for (const family of families) {
  const variants = new Set();
  for (let seed = 0; seed < 10_000; seed++) {
    const problem = family.generate(seed);
    try {
      checkProblem(family, problem);
      if (seed % 1000 === 0 || seed === 9999) assert.deepEqual(family.generate(seed), problem);
      variants.add(problemSignature(problem));
    } catch (error) {
      throw new Error(`${family.id} v${family.version} seed ${seed}: ${JSON.stringify(problem.kind === 'numeric' ? problem.givens : problem.prompt)}`, { cause: error });
    }
  }
  assert(variants.size >= (family.id === 'h3-speed-up' ? 30 : family.kind === 'numeric' ? 100 : 2), `${family.id} has too few distinct variants`);
  console.log(`${family.id}: 10,000 seeds checked, ${variants.size} distinct variants`);
}

const elbowExample = { wristN: 70, armN: 15, wristCm: 30, armCm: 14, attachmentCm: 5.2, angleDeg: 90 };
const fixtures = [
  ['h3-velocity-slope', { startMps: 8, endMps: 8, timeS: 4 }, 0],
  ['h3-velocity-slope', { startMps: 12, endMps: -4, timeS: 4 }, -4],
  ['h3-signed-displacement', { startMps: 6, endMps: -6, timeS: 6 }, 0],
  ['h3-signed-displacement', { startMps: -4, endMps: 8, timeS: 6 }, 12],
  ['h3-stopping-distance', { speedMps: 20, reactionS: 0.5, brakingS: 5 }, 60],
  ['a16-elbow-tension', elbowExample, 444.2307692307692],
  ['a16-elbow-reaction', elbowExample, 359.2307692307692],
  ['a16-elbow-reaction', { ...elbowExample, angleDeg: 60 }, 441.39, 0.01],
  ['a16-tiptoe-joint', { normalN: 300, ankleCm: 12, achillesCm: 18 }, -900],
  ['a24-pipe-flow', { radiusMm: 0.5, lengthCm: 4, dropPa: 2, viscosityMpas: 8.81 }, 1.393e-10, 1e-13],
  ['a24-fixed-flow-pressure', { oldRadiusMm: 1, newRadiusMm: 0.5, oldDropPa: 20 }, 320],
  ['a24-series-pressure', { wideRadiusMm: 2, narrowRadiusMm: 1, lengthCm: 15, totalDropPa: 34 }, 32],
  ['b3-voltage-slope', { leftV: 9, rightV: 0, widthCm: 1 }, 900],
  ['b3-membrane-force', { changeMv: -73.9, thicknessNm: 5, chargeE: -1, elementaryC: 1.602e-19 }, -2.367756e-12],
  ['b3-point-field', { leftNc: 3, rightNc: -3, distanceCm: 3, coulombConstant: 8.99e9 }, 59933.33333333333],
];
for (const [id, givens, expected, epsilon] of fixtures) {
  const family = numericFamilies.find((candidate) => candidate.id === id);
  close(family.fromGivens(givens).answer, expected, epsilon);
}
console.log(`${fixtures.length} hand-worked fixtures passed.`);

for (const [raw, unit, value] of [
  ['−1.5 kN', 'N', -1500], ['1.5e+3 mN', 'N', 1.5], ['1.5 * 10^-3 kN', 'N', 1.5],
  ['−4.2×10⁻⁶ kN', 'N', -0.0042], ['2 µL/s', 'm³/s', 2e-9], ['2 μL/s', 'm³/s', 2e-9],
  ['2 mm³/s', 'm³/s', 2e-9], ['3 m s⁻²', 'm/s²', 3], ['3 m/s2', 'm/s²', 3],
  ['72 km/h', 'm/s', 20], ['1 pN', 'N', 1e-12], ['5 kV/m', 'N/C', 5000],
  ['5 N/C', 'V/m', 5], ['1 kg m/s²', 'N', 1], ['1 cm²', 'm²', 1e-4], ['0 m', 'm', 0],
]) {
  const parsed = parseAnswer(raw, unit);
  assert.equal(parsed.status, 'ok', raw);
  close(parsed.value, value);
}
for (const [raw, unit, status] of [
  ['', 'N', 'number'], ['NaN N', 'N', 'number'], ['Infinity N', 'N', 'number'],
  ['1e309 N', 'N', 'number'], ['1e-900 N', 'N', 'number'], ['10', 'N', 'missing-unit'],
  ['-2 s', 'N', 'dimension'], ['1 V·m', 'N/C', 'dimension'], ['5 N**s', 'N', 'unit'],
  ['2 m/', 'm', 'unit'], ['1 kkg', 'g', 'unit'], ['1 foo', 'N', 'unit'], ['1e N', 'N', 'unit'],
  ['3 m/s/Pa', 'm/s²', 'unit'], ['1 m^99', 'm', 'unit'],
]) assert.equal(parseAnswer(raw, unit).status, status, raw);

const slope = numericFamilies.find(({ id }) => id === 'h3-velocity-slope');
const flat = slope.fromGivens({ startMps: 8, endMps: 8, timeS: 4 });
assert.equal(grade(flat, '0.01 m/s²').status, 'correct');
assert.equal(grade(flat, '−0.0101 m/s²').status, 'incorrect');
const accelerating = slope.fromGivens({ startMps: 8, endMps: 16, timeS: 4 });
assert.equal(grade(accelerating, '2.02 m/s²').status, 'correct');
assert.equal(grade(accelerating, '2.021 m/s²').status, 'incorrect');
assert.equal(grade(accelerating, '−2 m/s²').status, 'incorrect');
const first = slope;
const nextSeed = freshSeed(first, [0]);
assert.notEqual(problemSignature(first.generate(nextSeed)), problemSignature(first.generate(0)));
console.log('Units, tolerance edges, and fresh seed checks passed.');

const local = new Map();
let blocked = false;
const storageAvailable = () => { if (blocked) throw new Error('storage unavailable'); };
globalThis.window = { localStorage: {
  getItem: (key) => { storageAvailable(); return local.get(key) ?? null; },
  setItem: (key, value) => { storageAvailable(); local.set(key, value); },
  removeItem: (key) => { storageAvailable(); local.delete(key); },
} };
local.set('biochempedia:progress:v1', 'site progress');
updateSkill('H3', first, (skill) => {
  skill.variants.solo = { seed: 7 };
  recordAnswer(skill, 'solo', 7, false, false, 0);
});
let skill = loadSkill('H3', first);
assert.deepEqual(skill.variants.solo, { seed: 7, helped: false });
assert.equal(skill.review.due, 86_400_000);
updateSkill('H3', first, (record) => {
  record.review.seed = 8;
  recordAnswer(record, 'solo', 8, false, true, 86_400_000);
});
skill = loadSkill('H3', first);
assert.equal(skill.soloCorrect, 1);
assert.equal(skill.review.due, 4 * 86_400_000);
updateSkill('H3', first, (record) => {
  record.review.seed = 9;
  recordAnswer(record, 'solo', 9, true, true, 4 * 86_400_000);
});
assert.equal(loadSkill('H3', first).review.stage, 1);
const storageKey = [...local.keys()].find((key) => key.endsWith(first.id));
local.set(storageKey, '{');
assert.equal(loadSkill('H3', first).attempts, 0);
local.set(storageKey, JSON.stringify({ version: 0, variants: { solo: { seed: 7 } } }));
assert.equal(loadSkill('H3', first).variants.solo, undefined);
blocked = true;
updateSkill('H3', first, (record) => { record.variants.solo = { seed: 23 }; });
assert.equal(loadSkill('H3', first).variants.solo.seed, 23);
blocked = false;
clearSet('H3', sets.H3);
assert.equal(loadSkill('H3', first).attempts, 0);
assert.deepEqual([...local], [['biochempedia:progress:v1', 'site progress']]);
delete globalThis.window;
console.log('Isolated progress, review, versioning and blocked storage checks passed.');

const root = new URL('../../', import.meta.url);
const physicsCourses = {
  'high-school-physics': ['High School Physics', 'High school', 'High school physics', [
    ['Motion', ['physics-speeding-up', 'physics-falling']],
    ['Forces', ['physics-glide', 'physics-pushes', 'physics-scale']],
    ['Curves and gravity', ['physics-projectile', 'physics-circle']],
  ]],
  'college-physics-1': ['College Physics 1', 'Starting college, algebra-based', 'College Physics 1 (algebra-based)', [
    ['Turning, holding, stretching', ['physics-muscles-pull-hard']], ['Fluids', ['physics-narrow-pipes']],
  ]],
  'college-physics-2': ['College Physics 2', 'Starting college, algebra-based', 'College Physics 2 (algebra-based)', [
    ['Charge and voltage', ['physics-field-from-voltage']],
  ]],
};
const schemaTs = await readFile(new URL('src/schema.ts', root), 'utf8');
// Astro provides the content module during dev/build. Use its standalone
// Zod export in Node so the source check can run without either.
const zodUrl = import.meta.resolve('astro/zod');
const shortVersion = new URL('src/lib/short-version.mjs', root).href;
const schemaJs = stripTypeScriptTypes(schemaTs)
  .replace("'astro:content'", JSON.stringify(zodUrl))
  .replace("'./lib/short-version.mjs'", JSON.stringify(shortVersion));
const { lessonSchema } = await import(`data:text/javascript,${encodeURIComponent(schemaJs)}`);
for (const [slug, [title, level, levelLine, units]] of Object.entries(physicsCourses)) {
  const course = courseOf(slug);
  assert.equal(course.title, title);
  assert.equal(course.subject, 'physics');
  assert.equal(courseLevelLabel(course), level);
  assert(courseVisible(slug) && COURSES.includes(course));
  assert.deepEqual(course.units.map((unit) => [unit.name, unit.slugs]), units);

  const lessons = [];
  for (const lessonSlug of units.flatMap(([, slugs]) => slugs)) {
    const lesson = await readFile(new URL(`src/content/lessons/${lessonSlug}/lesson.mdx`, root), 'utf8');
    const { frontmatter } = parseFrontmatter(lesson);
    const data = lessonSchema.parse(frontmatter);
    assert.equal(data.slug, lessonSlug);
    assert.equal(data.course, slug);
    assert.equal(data.draft, false);
    assert(lesson.includes(`\n**${levelLine}.** `), `${lessonSlug} needs its level line`);
    assert(data.practiceQuestions.length > 0, `${lessonSlug} needs a review quiz`);
    assert.equal(data.explainer?.src, `/explainers/${lessonSlug}/explainer.mp4`);
    lessons.push({ data });
  }
  assert.deepEqual(unitsFor(course, lessons).map((unit) => [unit.name, unit.entries.map(({ l }) => l.data.slug)]), units);
}
console.log('Physics course membership, level labels, quiz and explainer frontmatter passed.');
