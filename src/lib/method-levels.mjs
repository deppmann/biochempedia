/* "What to know at your level" on a method page: which of the four levels a method is met at, and
   the words shown for each. A level is never stored on a lesson; it is worked out from the lesson's
   course (stageOf in src/data/stages.ts), so a relabel of the stage bands never touches method data.
   Shared by MethodDetail.astro and scripts/check-method-levels.mjs. */

/** Simplest first. Order here is the order a method page lists them. */
export const METHOD_LEVELS = ['grade-7', 'high-school', 'college', 'graduate'];

export const METHOD_LEVEL_LABEL = {
  'grade-7': 'Grade 7',
  'high-school': 'High school',
  college: 'College',
  graduate: 'Graduate',
};

/** Stage band key (stageOf) to a method level. Ages 5 to 10 lessons count as Grade 7. */
const BAND_TO_LEVEL = {
  'ages-5-10': 'grade-7',
  'grade-7': 'grade-7',
  'high-school': 'high-school',
  'starting-college': 'college',
  'college-core': 'college',
  'college-further': 'college',
  graduate: 'graduate',
};

export const levelOfStage = (stageKey) => BAND_TO_LEVEL[stageKey];

/** The levels whose lessons link this method, simplest first.
 *  `lessonLevel` maps a lesson slug to a level, or undefined for a lesson that is a draft or sits in a hidden course. */
export function methodLevels(m, lessonLevel) {
  const seen = new Set((m.lessons ?? []).map(lessonLevel).filter(Boolean));
  return METHOD_LEVELS.filter((l) => seen.has(l));
}
