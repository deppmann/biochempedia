import { electric } from './electric.ts';
import { fluids } from './fluids.ts';
import { levers } from './levers.ts';
import { motion } from './motion.ts';
import type { Family, NumericFamily, PracticeProblem } from './core.ts';

export const sets = { H3: motion, A16: levers, A24: fluids, B3: electric };
export type PracticeSet = keyof typeof sets;
export const families: Family[] = Object.values(sets).flat();
export const numericFamilies = families.filter((family): family is NumericFamily => family.kind === 'numeric');

export function problemSignature(problem: PracticeProblem): string {
  return problem.kind === 'numeric'
    ? JSON.stringify(problem.givens)
    : JSON.stringify([problem.prompt, problem.diagram.description, problem.choices]);
}

export function freshSeed(family: Family, avoid: number[]): number | undefined {
  const previous = new Set(avoid.map((seed) => problemSignature(family.generate(seed))));
  let seed = crypto.getRandomValues(new Uint32Array(1))[0];
  for (let trial = 0; trial < 128; trial++, seed = (seed + 1) >>> 0) {
    if (!previous.has(problemSignature(family.generate(seed)))) return seed;
  }
}
