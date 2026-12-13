/* =============================================================================
   Unit icons for the psychology lesson cards
   -----------------------------------------------------------------------------
   Five engravings (brain, eye, bell, speech bubbles, heart) in the same hand as
   signaling-icons.ts: a 56 x 56 box, navy linework in currentColor, one gold
   accent. Every lesson in Minds Together, Brain and Behavior, Psychology and
   Introductory Psychology that has no icon of its own shows the one for its
   unit's theme, so the atom that stands in for "no icon yet" is never used on a
   psychology card. LessonIcon looks a slug up here after the other icon lists.

   Mapping rule (psychIconFor): read the lesson slug first, then its unit's name;
   the theme word that appears earliest wins. Anything unmatched gets the brain.
     brain          brain, neuro, biology, genes, consciousness, sleep, drugs
     eye            sensation, perception, vision, senses
     bell           learning, conditioning, memory, cognition, thinking, habits
                    (and "attention" when only the unit's name says so)
     speech bubbles social, development, language, personality, groups, culture
     heart          emotion, motivation, stress, health, disorders, therapy
   ============================================================================ */
import { COURSES } from './courses';
import type { IconArt } from './signaling-icons';

const GF = 'style="fill:var(--ddp-color-secondary)"';
const GS = 'style="stroke:var(--ddp-color-secondary)" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"';

export type PsychIcon = 'brain' | 'eye' | 'bell' | 'speech' | 'heart';

export const PSYCH_ICON_ART: Record<PsychIcon, IconArt> = {
  brain: {
    label: 'A brain, the icon for lessons on the biology of behavior, the nervous system, consciousness and sleep',
    ink: '<path d="M14 30 C10 22 16 13 25 14 C28 9 38 10 40 15 C47 14 51 22 47 28 C50 34 45 41 39 40 C37 45 29 46 27 41 C21 44 14 40 16 34 C14 33 14 31 14 30 Z" />'
      + '<path d="M25 14 C24 20 28 22 27 27" /><path d="M40 15 C37 20 40 24 36 28" /><path d="M28 41 L30 50 H36" />',
    gold: `<path d="M19 31 C22 27 26 33 31 29 C34 27 36 30 39 30" ${GS} />`,
  },
  eye: {
    label: 'An eye, the icon for lessons on sensation and perception',
    ink: '<path d="M6 30 C14 17 42 17 50 30 C42 43 14 43 6 30 Z" /><circle cx="28" cy="30" r="8.5" /><path d="M28 9 V14 M15 12 L17.5 16.5 M41 12 L38.5 16.5" />',
    gold: `<circle cx="28" cy="30" r="3.6" ${GF} />`,
  },
  bell: {
    label: 'A bell, the icon for lessons on learning, memory and thinking',
    ink: '<path d="M17 38 C19 36 20 32 20 26 C20 18 23 13 28 13 C33 13 36 18 36 26 C36 32 37 36 39 38 Z" /><path d="M13 38 H43" /><path d="M28 13 V9" /><circle cx="28" cy="7.5" r="1.8" />'
      + '<path d="M9 21 Q6 28 9 35 M47 21 Q50 28 47 35" />',
    gold: `<circle cx="28" cy="44" r="3.4" ${GF} />`,
  },
  speech: {
    label: 'Two speech bubbles, the icon for lessons on social behavior, development, language and personality',
    ink: '<path d="M10 8 H30 Q34 8 34 12 V22 Q34 26 30 26 H18 L12 32 V26 H10 Q6 26 6 22 V12 Q6 8 10 8 Z" /><circle cx="14" cy="17" r="1.2" /><circle cx="20" cy="17" r="1.2" /><circle cx="26" cy="17" r="1.2" />',
    gold: `<path d="M29 25 H46 Q50 25 50 29 V38 Q50 42 46 42 H44 V48 L38 42 H29 Q25 42 25 38 V29 Q25 25 29 25 Z" ${GS} />`,
  },
  heart: {
    label: 'A heart with a pulse line, the icon for lessons on emotion, motivation, stress, health and therapy',
    ink: '<path d="M28 47 C10 35 8 23 14 17 C20 12 26 15 28 20 C30 15 36 12 42 17 C48 23 46 35 28 47 Z" />',
    gold: `<path d="M13 30 H22 L25 24 L30 36 L33 30 H43" ${GS} />`,
  },
};

const THEMES: [PsychIcon, RegExp][] = [
  ['brain', /brain|neuro|synap|biolog|gene|conscious|sleep|dream|circadian|drug|altered/],
  ['eye', /sens|percept|vision|visual|\beye(?!witness)|sight|fills-in|blind|illusion|psychophys|same-size|two-eyes/],
  ['bell', /learn|condition|memor|remember|cognition|cognitive-(?!moral)|think|judg|intellig|habit|practice|eyewitness|encod|puzzle|study/],
  ['speech', /social|socio|develop|language|personal|peer|group|conform|prejud|cultur|attribut|communicat|infan|adolesc|lifespan|identity|trait|obedien|another-seat|story/],
  ['heart', /emotion|motivat|stress|health|disorder|therap|coping|anxiety|depress|mental|stigma|schizo|psychopath|trauma|reward|addiction|heart|faces|bipolar/],
];

function themeOf(text: string, withAttention: boolean): PsychIcon | undefined {
  let best: PsychIcon | undefined;
  let at = Infinity;
  for (const [icon, re] of THEMES) {
    const m = re.exec(text);
    if (m && m.index < at) { best = icon; at = m.index; }
  }
  if (withAttention) {
    const m = /attention/.exec(text);
    if (m && m.index < at) best = 'bell';
  }
  return best;
}

/** The icon a psychology lesson shows: its slug's theme, else its unit's, else the brain. */
export function psychIconFor(slug: string, unitName: string): PsychIcon {
  return themeOf(slug.toLowerCase(), false) ?? themeOf(unitName.toLowerCase(), true) ?? 'brain';
}

const PSYCH_COURSES = new Set(['minds-together', 'brain-and-behavior', 'psychology', 'introductory-psychology']);

/** slug -> icon for every lesson in the four psychology courses. */
export const PSYCH_LESSON_ICONS: Record<string, IconArt> = {};
export const PSYCH_LESSON_THEME: Record<string, PsychIcon> = {};
for (const c of COURSES) {
  if (!PSYCH_COURSES.has(c.slug)) continue;
  for (const u of c.units) for (const slug of u.slugs) {
    const t = psychIconFor(slug, u.name);
    PSYCH_LESSON_THEME[slug] = t;
    PSYCH_LESSON_ICONS[slug] = PSYCH_ICON_ART[t];
  }
}
