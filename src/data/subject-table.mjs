/* The per-subject table (2026-12-16): everything the site says or draws once per subject, in one place.
   Course cards, the subject pages, the homepage, the header and the Menu all read from here, so a new
   subject is one more row and nothing else needs a colour, a line or a list of ideas typed again.

   This file is plain data (no imports) so scripts/check-subjects.mjs can load it directly; the typed
   rows and helpers are in subjects.ts. Colours reach the page once, through SubjectColours.astro in
   BaseLayout, which writes --subj-<key> for light and dark from the two values here. Nothing else may
   define a --subj-<key> colour or repeat a subject's hex (check-subjects fails if it does).

   Not here yet (step S8 of the site-flow plan, after the open psychology doodle and icon work settles):
   which doodle set, lesson-icon family and Hex prop each subject uses. Its parents' door waits for S9.

   @typedef {{ lead: string, text: string, links: { slug: string, name: string }[], after: string }} Beyond
   @typedef {{
     line: string,
     colour: { light: string, dark: string },
     glyph: string,
     depthNames: [string, string, string, string],
     heroIdeas: string[],
     leadIdea?: string,
     sideHops: 'subject' | 'all',
     gaps?: Record<string, string>,
     beyond?: Beyond,
   }} SubjectLook
*/

/** One row per live subject, in the order the site lists them. The first is the site's default subject:
    its colour is the page's base and its first hero idea leads the homepage ladder.
    - line: the one-line description on the subject's page, the hero and the indexes (American spelling).
    - colour: the subject's accent in light and dark; a hex (checked for 3:1 against the page) or a site token.
    - glyph: the subject's engraving, drawn in a 56 x 56 box with the page's ink (currentColor); for the
      subject rail and pills (S7). The accent in it is var(--subj-<key>).
    - depthNames: the four steps of the depth ladder, lowest first.
    - heroIdeas: ideas for the homepage's live ladder, each taught at three or more levels; the first one leads.
    - leadIdea: the idea that gets the full ladder at the top of the subject's page (the deepest climb when
      it is not taught in the subject).
    - sideHops: 'subject' = the Side Hops of the day come from this subject's own lessons; 'all' = from every
      subject. Either way a subject with no cards of its own shows every subject's, and says so.
    - gaps: shown on a level where the subject has no course yet (a level missing here says "Not built yet.").
    - beyond: on the subject's page, the levels above its last built one fold into this one line.
    @type {Record<string, SubjectLook>} */
export const SUBJECT_LOOKS = {
  biology: {
    line: 'Cells, bodies, genes, ecosystems and the brain, from age 5 to current research.',
    colour: { light: 'var(--ddp-color-accent)', dark: 'var(--ddp-color-accent)' },
    glyph: '<ellipse cx="28" cy="28" rx="20" ry="10.5" transform="rotate(-28 28 28)"/><path d="M21 29c4 3 9 3 13 0"/><path d="M13 18l-3-2M19 12l-1-3M27 9l1-3M36 10l2-3M43 15l3-2M46 25l3-1M44 37l3 1M37 44l2 3M27 47l-1 3M18 43l-2 3M11 35l-3 2" stroke-width="1.4"/><circle cx="35" cy="22" r="2.6" fill="var(--subj-biology)" stroke="none"/>',
    depthNames: ['Life Science', 'Biology', 'AP Biology', 'College'],
    heroIdeas: ['photosynthesis', 'osmosis', 'inheritance', 'immunity', 'natural-selection', 'cellular-respiration'],
    leadIdea: 'osmosis',
    sideHops: 'subject',
  },
  psychology: {
    line: 'Minds, brains and behavior, from age 5 to introductory college psychology.',
    colour: { light: '#b8492b', dark: '#ff8f70' },
    glyph: '<path d="M17 33a7 7 0 0 1-1-14 9 9 0 0 1 17-3 8 8 0 0 1 8 12 6 6 0 0 1-4 5z"/><circle cx="16" cy="43" r="2.8"/><circle cx="10" cy="50" r="1.8"/><circle cx="29" cy="25" r="3.2" fill="var(--subj-psychology)" stroke="none"/>',
    depthNames: ['Middle school', 'High school', 'AP level', 'College'],
    heroIdeas: ['reconstructive-memory', 'classical-conditioning', 'observational-learning'],
    leadIdea: 'attention',
    sideHops: 'subject',
    gaps: {
      'college-core': 'Not built for psychology yet.',
      'college-further': 'Not built for psychology yet. Neuroscience, under Biology, covers the brain side.',
      graduate: 'Not built for psychology yet. Sensory Systems, under Biology, is the nearest.',
    },
    beyond: {
      lead: 'Beyond a first college course:',
      text: 'not built for psychology yet; try',
      links: [{ slug: 'neuroscience', name: 'Neuroscience' }, { slug: 'sensory-systems', name: 'Sensory Systems' }],
      after: 'in Biology.',
    },
  },
  sociology: {
    line: 'Groups, institutions and inequality, in high school and a first college course.',
    colour: { light: '#65459a', dark: '#c9afff' },
    glyph: '<circle cx="28" cy="13" r="5"/><circle cx="12" cy="41" r="5"/><circle cx="44" cy="41" r="5"/><path d="M25.4 17.4 14.6 36.6M30.6 17.4 41.4 36.6M17 41h22"/><circle cx="28" cy="31" r="3.2" fill="var(--subj-sociology)" stroke="none"/>',
    depthNames: ['Middle school', 'High school', 'AP level', 'College'],
    heroIdeas: ['conformity', 'intergroup-bias'],
    sideHops: 'subject',
    gaps: {
      'college-core': 'Not built for sociology yet.',
      'college-further': 'Not built for sociology yet.',
      graduate: 'Not built for sociology yet.',
    },
  },
  physics: {
    line: 'Motion and forces in high school, with mechanics, fluid flow and electric fields in algebra-based college physics.',
    colour: { light: '#177088', dark: '#65cbe3' },
    glyph: '<path d="M10 43h36M13 46V11M17 39l8-5 8-9 10-14"/><circle cx="33" cy="25" r="3.2" fill="var(--subj-physics)" stroke="none"/>',
    depthNames: ['Middle school', 'High school', 'AP level', 'College'],
    // Diffusion is taught at three or more levels; the physics lessons do not yet climb that far on one idea.
    heroIdeas: ['diffusion'],
    sideHops: 'subject',
  },
};
