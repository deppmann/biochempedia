/* The verification ladder (2026-12-01): how far each lesson has been checked, shown under its title.

   Step 1 is every published lesson: drafted with AI and checked by AI models from more than one
   company, claim by claim, against sources (the claim /about/ makes for the whole site).
   Step 2 is a named scientist or teacher who read the whole lesson and signed off on it.
   Step 3 is a real course that assigned the lesson to its students.

   Steps 2 and 3 are facts about people, so they are typed here by hand, never inferred. Keep this
   file, not the lesson frontmatter, as the one place they live: reviewers adopt lessons in batches,
   and one file is easier to read and harder to collide on than dozens of MDX edits. */

export interface Review {
  /** The reviewer's name as they want it shown. */
  name: string;
  /** One short line: their position and field, e.g. "Postdoctoral fellow, sensory neuroscience". */
  role: string;
  /** The day they signed off, YYYY-MM-DD. */
  date: string;
}

export interface Use {
  /** The course, as a reader would recognise it. */
  course: string;
  /** When, as "Mon YYYY". */
  term: string;
}

const GRAD_NEURO_NOV_2026: Use = { course: 'Graduate neuroscience course, University of Virginia', term: 'Nov 2026' };

export const REVIEWS: Record<string, Review[]> = {};

/* Chris's two lectures in BIOL 7240 (Nov 13 and 16, 2026) assigned these lessons as readings. */
export const USES: Record<string, Use[]> = Object.fromEntries(
  [
    'ltmr-classes', 'mechanotransduction-channels', 'dorsal-horn-touch', 'nociceptors-and-sodium-channels', 'proprioception',
    'wiring-problem', 'growth-cone', 'guidance-cues-and-pioneers', 'netrin-and-dcc', 'crossing-the-midline', 'semaphorins', 'topographic-maps',
  ].map((slug) => [slug, [GRAD_NEURO_NOV_2026]]),
);

export const verificationFor = (slug: string) => ({
  reviews: REVIEWS[slug] ?? [],
  uses: USES[slug] ?? [],
});
