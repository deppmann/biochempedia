import { INTERVALS } from '../../progress.ts';
import type { Family } from './core.ts';
import type { PracticeSet } from './index.ts';

export const modes = ['full', 'partial', 'solo'] as const;
export type Mode = typeof modes[number];
type Variant = { seed: number; helped?: boolean };
export type Skill = {
  version: number;
  mode: Mode;
  variants: Partial<Record<Mode, Variant>>;
  attempts: number;
  correct: number;
  soloCorrect: number;
  review?: { stage: number; due: number; seed?: number };
};

const prefix = 'stemhop:physics-practice:v1:';
const day = 86_400_000;
const memory = new Map<string, string>();
const skillKey = (set: PracticeSet, family: Family) => `${prefix}${set}:${family.id}`;
const activeKey = (set: PracticeSet) => `${prefix}${set}:active`;
const validSeed = (seed: unknown) => typeof seed === 'number' && Number.isInteger(seed) && seed >= 0 && seed <= 0xffffffff;
const validCount = (count: unknown) => typeof count === 'number' && Number.isSafeInteger(count) && count >= 0;

function read(key: string): string | null {
  if (memory.has(key)) return memory.get(key) ?? null;
  try { return window.localStorage.getItem(key); } catch { return null; }
}

function write(key: string, value: string): void {
  try {
    window.localStorage.setItem(key, value);
    memory.delete(key);
  } catch {
    memory.set(key, value);
  }
}

function remove(key: string): void {
  memory.delete(key);
  try { window.localStorage.removeItem(key); } catch { /* storage is unavailable */ }
}

export function loadSkill(set: PracticeSet, family: Family): Skill {
  const empty: Skill = { version: family.version, mode: 'full', variants: {}, attempts: 0, correct: 0, soloCorrect: 0 };
  try {
    const skill: Skill | null = JSON.parse(read(skillKey(set, family)) ?? 'null');
    if (!skill || skill.version !== family.version || !modes.includes(skill.mode)
      || !validCount(skill.attempts) || !validCount(skill.correct) || !validCount(skill.soloCorrect)
      || skill.soloCorrect > skill.correct || skill.correct > skill.attempts) return empty;
    const variants: Skill['variants'] = {};
    for (const mode of modes) {
      const variant = skill.variants?.[mode];
      if (variant && validSeed(variant.seed)) variants[mode] = { seed: variant.seed, helped: variant.helped === true };
    }
    const review = skill.review;
    const validReview = review && validCount(review.stage) && review.stage < INTERVALS.length
      && validCount(review.due) && (review.seed === undefined || validSeed(review.seed));
    return { version: skill.version, mode: skill.mode, variants, attempts: skill.attempts, correct: skill.correct,
      soloCorrect: skill.soloCorrect, review: validReview ? review : undefined };
  } catch {
    return empty;
  }
}

export function updateSkill(set: PracticeSet, family: Family, update: (skill: Skill) => void): Skill {
  const skill = loadSkill(set, family);
  update(skill);
  write(skillKey(set, family), JSON.stringify(skill));
  return skill;
}

export function activeFamily(set: PracticeSet): string | null {
  return read(activeKey(set));
}

export function saveActiveFamily(set: PracticeSet, family: Family): void {
  write(activeKey(set), family.id);
}

export function clearSet(set: PracticeSet, families: Family[]): void {
  remove(activeKey(set));
  for (const family of families) remove(skillKey(set, family));
}

export function recordAnswer(skill: Skill, mode: Mode, seed: number, assisted: boolean, correct: boolean, now = Date.now()): void {
  skill.attempts++;
  if (correct) {
    skill.correct++;
    if (!assisted) skill.soloCorrect++;
  }
  if (skill.review?.seed === seed && mode === 'solo') {
    if (!assisted && correct) {
      const stage = skill.review.stage + 1;
      skill.review = stage < INTERVALS.length ? { stage, due: now + INTERVALS[stage] * day } : undefined;
    } else if (!correct) {
      skill.review = { stage: 0, due: now + INTERVALS[0] * day };
    } else {
      delete skill.review.seed;
    }
  } else if (!correct && !skill.review) {
    skill.review = { stage: 0, due: now + INTERVALS[0] * day };
  }
}
