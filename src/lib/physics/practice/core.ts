import { parseAnswer } from './units.ts';
import type { Diagram } from './diagrams.ts';

export type Givens = Record<string, number>;
export type Step = { cue: string; working: string };
export type Mistake = { value: number; help: string };
type Field = { label: string; unit: string };
type Fields<G> = { [K in keyof G]: Field };
export type RandomInt = (min: number, max: number) => number;

type Problem = {
  prompt: string;
  diagram: Diagram;
  steps: Step[];
};
export type NumericProblem = Problem & {
  kind: 'numeric';
  givens: Givens;
  fields: (Field & { key: string; value: number })[];
  unit: string;
  answer: number;
  mistakes: Mistake[];
};
export type ChoiceProblem = Problem & {
  kind: 'choice';
  choices: string[];
  answer: number;
};
export type PracticeProblem = NumericProblem | ChoiceProblem;

type FamilyInfo = { id: string; title: string; version: number };
export type NumericFamily = FamilyInfo & {
  kind: 'numeric';
  /** Seeds below this number are hand-chosen opening problems. */
  fixed: number;
  generate: (seed: number) => NumericProblem;
  fromGivens: (givens: Givens) => NumericProblem;
};
export type ChoiceFamily = FamilyInfo & {
  kind: 'choice';
  generate: (seed: number) => ChoiceProblem;
};
export type Family = NumericFamily | ChoiceFamily;

function seededInt(seed: number): RandomInt {
  let state = seed >>> 0;
  return (min, max) => {
    // 32-bit seeded PRNG. All arithmetic is explicitly reduced to 32 bits.
    state = (state + 0x6d2b79f5) | 0;
    let value = Math.imul(state ^ (state >>> 15), state | 1);
    value ^= value + Math.imul(value ^ (value >>> 7), value | 61);
    const fraction = ((value ^ (value >>> 14)) >>> 0) / 2 ** 32;
    return min + Math.floor(fraction * (max - min + 1));
  };
}

export function numeric<G extends Givens>(definition: FamilyInfo & {
  fields: Fields<G>;
  sample: (random: RandomInt) => G;
  first?: G[];
  unit: string;
  solve: (givens: G) => number;
  describe: (givens: G, answer: number) => Problem & { mistakes: Mistake[] };
}): NumericFamily {
  const { id, title, version, fields, sample, first = [], unit, solve, describe } = definition;
  const build = (givens: G): NumericProblem => {
    const answer = solve(givens);
    return {
      kind: 'numeric', givens, unit, answer, ...describe(givens, answer),
      fields: Object.keys(fields).map((key) => ({ ...fields[key], key, value: givens[key] })),
    };
  };
  return {
    id, title, version, kind: 'numeric', fixed: first.length,
    generate: (seed) => build(seed < first.length ? first[seed] : sample(seededInt(seed))),
    fromGivens: (givens) => build(givens as G),
  };
}

export function choice(info: FamilyInfo, describe: (random: RandomInt) => Omit<ChoiceProblem, 'kind'>): ChoiceFamily {
  return { ...info, kind: 'choice', generate: (seed) => ({ kind: 'choice', ...describe(seededInt(seed)) }) };
}

export const relativeTolerance = 0.01;
export const zeroTolerance = 0.01;
export const tolerance = (answer: number): number =>
  answer === 0 ? zeroTolerance : Math.abs(answer) * relativeTolerance;
export const withinTolerance = (value: number, target: number): boolean =>
  Math.abs(value - target) <= tolerance(target) + Number.EPSILON * Math.abs(target);

// Enough precision to put the printed answer inside the grading tolerance.
const raised = (power: number): string => [...String(power)].map((c) => '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'['-0123456789'.indexOf(c)]).join('');
/** Four significant figures; very large and very small values as powers of ten. */
export const shown = (value: number): string => {
  const size = Math.abs(value);
  if (size >= 1e5 || (size > 0 && size < 1e-3)) {
    const [digits, power] = value.toExponential(3).split('e');
    return `${String(Number(digits))} × 10${raised(Number(power))}`.replace(/-/gu, '−');
  }
  return String(Number(value.toPrecision(4))).replace(/-/gu, '−');
};

type Grade = { status: 'correct' | 'incorrect' | 'input'; message: string };
export function grade(problem: PracticeProblem, raw: string): Grade {
  if (problem.kind === 'choice') {
    if (!/^\d+$/u.test(raw) || !problem.choices[Number(raw)]) {
      return { status: 'input', message: 'Choose an answer first.' };
    }
    return Number(raw) === problem.answer
      ? { status: 'correct', message: 'Correct. ' + problem.steps.at(-1)?.working }
      : { status: 'incorrect', message: 'That choice is incorrect. Try again with the same diagram.' };
  }

  const parsed = parseAnswer(raw, problem.unit);
  switch (parsed.status) {
    case 'number': return { status: 'input', message: 'Enter a finite number, for example −1.2 or 1.2e3.' };
    case 'missing-unit': return { status: 'input', message: `Add a unit, for example ${problem.unit}.` };
    case 'unit': return { status: 'input', message: `I couldn’t read that unit. Try ${problem.unit} or an equivalent unit.` };
    case 'dimension': return { status: 'input', message: `That unit measures a different quantity. Use ${problem.unit} or an equivalent unit.` };
    case 'ok': {
      if (withinTolerance(parsed.value, problem.answer)) {
        return { status: 'correct', message: `Correct. ${shown(problem.answer)} ${problem.unit}.` };
      }
      const matches = problem.mistakes.filter(({ value }) => withinTolerance(parsed.value, value));
      return { status: 'incorrect', message: matches.length === 1
        ? `Try again. ${matches[0].help}`
        : 'That value is outside the tolerance. Check your setup, sign and units, then try again.' };
    }
  }
}
