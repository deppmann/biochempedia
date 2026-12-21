import type { IconArt } from '../signaling-icons';
import { AF, AS, n1, c, p, dot, ad, ap, af, head, eye, speech, thought, person } from './psy-kit';

/* Card icons for Psychology (high school, AP level). Objects from the lab, the clinic and daily life
   (a lens, a clipboard, a bell, a lever, a gauge, two chairs, a gavel) plus people and faces.
   The terracotta accent marks the one thing each lesson is about. */

/** A person drawn in the accent instead of ink. */
const aperson = (x: number, y: number, s = 1) => `<g ${AS}>${person(x, y, s)}</g>`;
const rect = (x: number, y: number, w: number, h: number, rx = 3, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" ${extra}/>`;

export const ICONS: Record<string, IconArt> = {
  'psychology-as-science': {
    label: 'A magnifying glass held over a terracotta question mark, a hunch put to the test',
    ink: c(23, 23, 15) + p('M34 34 L47 47', 'stroke-width="4.5"'),
    gold: ap('M17.5 18.5 C17.5 12 28.5 12 28.5 18.5 C28.5 23 23 23 23 27.5') + ad(23, 32.5, 2),
  },
  'research-designs-in-psychology': {
    label: 'A scatterplot of dots with a terracotta trend line rising through them',
    ink: p('M7 5 V49 H51') + dot(14, 41, 1.9) + dot(18, 35, 1.9) + dot(23, 38, 1.9) + dot(27, 29, 1.9) + dot(32, 32, 1.9)
      + dot(35, 23, 1.9) + dot(40, 26, 1.9) + dot(44, 16, 1.9) + dot(48, 20, 1.9),
    gold: ap('M12 43 L50 13'),
  },
  'distributions-significance-replication': {
    label: 'Two overlapping bell curves, the second drawn in terracotta, two groups of scores that overlap',
    ink: p('M3 47 H53') + p('M4 46 C12 46 14 12 21.5 12 C29 12 31 46 39 46'),
    gold: ap('M17 46 C25 46 27 12 34.5 12 C42 12 44 46 52 46'),
  },
  'psychological-research-ethics': {
    label: 'A person standing inside a terracotta shield, a research volunteer protected',
    ink: person(28, 16, 1.25),
    gold: ap('M28 5 L46 11 V25 C46 37 38 46 28 51 C18 46 10 37 10 25 V11 Z'),
  },
  'neurons-synapses-brain-organization': {
    label: 'A neuron with branching dendrites and a long axon, terracotta dots crossing the synapse to the next cell',
    ink: c(14, 20, 6.5) + p('M10 15.5 L6 9.5 L3.5 10 M6 9.5 L6 5 M8 21 L3.5 22 M11 25.5 L7 31 M15 13.5 L16 5.5 M19 16 L24 11 L28 12')
      + p('M19.5 23 C26 27 29 33 33.5 37') + c(36, 39.5, 3.4) + p('M50 29 C46 35.5 46 43.5 50 50'),
    gold: ad(42, 36.5, 1.5) + ad(42.5, 42.5, 1.5) + ad(44.5, 39.5, 1.3),
  },
  'genes-environment-neuroplasticity': {
    label: 'A DNA double helix sending out a terracotta branching nerve connection, genes and experience shaping the brain together',
    ink: p('M8 4 C8 12 22 12 22 20 C22 28 8 28 8 36 C8 44 22 44 22 52') + p('M22 4 C22 12 8 12 8 20 C8 28 22 28 22 36 C22 44 8 44 8 52')
      + p('M10 20 H20 M10 36 H20 M11.5 5 H18.5'),
    gold: ap('M24 28 C31 28 35 24 39 16 M39 16 L37 7 M39 16 L49 12 M32 26 L41 32 L51 29 M41 32 L44 42') + ad(37, 7, 2) + ad(49, 12, 2) + ad(51, 29, 2) + ad(44, 42, 2),
  },
  'sensory-thresholds-and-systems': {
    label: 'An ear with faint terracotta sound waves reaching it',
    ink: p('M30 7 C40 7 47 14 47 23 C47 31 41 33 39 39 C37 45 33 50 27 49 C23 48 22 44 24 41')
      + p('M31 16 C35.5 15 39 18.5 39 23 C39 27.5 33.5 28 32.5 33'),
    gold: ap('M20 18 Q15 26 20 34') + ap('M12 12 Q4 26 12 40', 'stroke-dasharray="3 4"'),
  },
  'sleep-dreams-circadian-rhythms': {
    label: 'A clock face with a terracotta crescent moon above it, the daily cycle of sleep and waking',
    ink: c(25, 32, 19) + p('M25 32 V20 M25 32 L33 37') + p('M25 15 V17.5 M25 46.5 V49 M8 32 H10.5 M39.5 32 H42'),
    gold: af('M44 3 A10 10 0 1 0 53 17 A8 8 0 0 1 44 3 Z'),
  },
  'altered-states-and-drugs': {
    label: 'A head in profile with a terracotta spiral inside, a shifted state of consciousness',
    ink: head(11, 8),
    gold: ap('M27 20 C27 18 30 18 30 20.5 C30 24 24 24 24 20 C24 15 33.5 15 33.5 21 C33.5 27.5 20.5 27.5 20.5 20'),
  },
  'attention-and-perceptual-organization': {
    label: 'A grid of circles in which the terracotta middle column pops out and is seen as one group',
    ink: c(13, 13, 4.5) + c(43, 13, 4.5) + c(13, 28, 4.5) + c(43, 28, 4.5) + c(13, 43, 4.5) + c(43, 43, 4.5),
    gold: ad(28, 13, 5) + ad(28, 28, 5) + ad(28, 43, 5),
  },
  'encoding-storage-and-retrieval': {
    label: 'A filing cabinet with its top drawer open and a terracotta card being pulled out, a memory retrieved',
    ink: p('M12 22 V51 H44 V22') + p('M12 36.5 H44') + p('M24 29 H32 M24 44 H32') + p('M9 16 H47 V22 H9 Z'),
    gold: ap('M19 16 V5 H37 V16') + ap('M23 10 H33'),
  },
  'eyewitness-memory-and-reconstruction': {
    label: 'Three people standing in a police lineup, the middle one picked out in terracotta',
    ink: p('M3 50 H53') + person(11, 30, 1) + person(45, 30, 1),
    gold: aperson(28, 26, 1.2),
  },
  'thinking-and-judgment-biases': {
    label: 'A balance scale tipped to one side by its terracotta pan, a judgment pulled off level',
    ink: p('M28 20 V49 M19 49 H37') + p('M9 14 L47 26') + dot(28, 20, 2.3) + p('M9 14 L4 27 M9 14 L14 27 M3 27 Q9 33 15 27 Z'),
    gold: ap('M47 26 L41.5 39 M47 26 L52.5 39 M40.5 39 Q47 45 53.5 39 Z'),
  },
  'intelligence-theories-tests-misuse': {
    label: 'A multiple choice answer sheet with terracotta bubbles filled in',
    ink: rect(11, 4, 34, 48) + c(20, 15, 3.3) + c(36, 15, 3.3) + c(28, 26, 3.3) + c(36, 26, 3.3) + c(20, 37, 3.3) + c(28, 37, 3.3) + p('M18 45.5 H38'),
    gold: ad(28, 15, 3.6) + ad(20, 26, 3.6) + ad(36, 37, 3.6),
  },
  'classical-conditioning': {
    label: 'A bell with a terracotta drop beside it, the sound that comes to bring on salivation',
    ink: p('M9 41 C14 37 12 19 24 16 C36 19 34 37 39 41 Z') + p('M24 16 V12') + c(24, 9.5, 2.5) + p('M20 44 a4 4 0 0 0 8 0'),
    gold: af('M46 20 C49 25 51.5 28.5 51.5 31 a5.5 5.5 0 0 1 -11 0 C40.5 28.5 43 25 46 20 Z'),
  },
  'operant-and-observational-learning': {
    label: 'A lever beside a food chute dropping a terracotta pellet into a tray, a reward for pressing',
    ink: p('M4 49 H52') + p('M14 49 V14') + p('M14 27 L30 33') + c(31.5, 33.5, 2.2) + p('M37 5 V19 M47 5 V19') + p('M34 49 V43 H50 V49'),
    gold: ad(42, 27, 3) + ad(42, 39.5, 3),
  },
  'language-acquisition-and-thought': {
    label: 'A large speech bubble answered by a small one holding terracotta dots, a child picking up words',
    ink: speech(4, 5, 32, 20) + p('M11 12 H29 M11 18 H23')
      + p('M34 28 H46 Q50 28 50 32 V38 Q50 42 46 42 H45 L47 48 L40 42 H34 Q30 42 30 38 V32 Q30 28 34 28 Z'),
    gold: ad(35, 35, 1.9) + ad(40, 35, 1.9) + ad(45, 35, 1.9),
  },
  'infancy-and-child-development': {
    label: 'A smiling baby face with a terracotta curl of hair',
    ink: c(28, 31, 18) + dot(21.5, 30, 2) + dot(34.5, 30, 2) + p('M22.5 38 Q28 42.5 33.5 38') + p('M10 31 H8 M46 31 H48'),
    gold: ap('M28 13 C24.5 8 29.5 3.5 33.5 7 C35 9 33 12 30.5 10.5'),
  },
  'adolescence-adulthood-aging': {
    label: 'A child, an adult and an older adult with a cane side by side under a terracotta arc of the lifespan',
    ink: person(8, 35, 0.75) + person(24, 27, 1.15) + person(40, 30, 1.0) + p('M50 39 V50 M50 39 C50 35 45.5 35 46 38.5') + p('M3 50 H53'),
    gold: ap('M6 27 C14 9 38 9 47 19') + ap('M41.5 17.5 L47 19.5 L46 14'),
  },
  'motivation-drives-incentives-goals': {
    label: 'A target with a terracotta arrow in the bullseye, a goal being reached',
    ink: c(25, 31, 20) + c(25, 31, 12.5) + c(25, 31, 5),
    gold: ap('M25 31 L47 9') + ap('M47 9 V3 M47 9 H53 M43 13 V7 M43 13 H49'),
  },
  'emotion-body-appraisal-expression': {
    label: 'A surprised face above a terracotta heartbeat trace, emotion in the face and the body',
    ink: c(27, 21, 16) + dot(21, 19.5, 2) + dot(33, 19.5, 2) + p('M17.5 13 Q21 10.5 24 13 M30 13 Q33 10.5 36.5 13') + c(27, 29, 3),
    gold: ap('M3 46 H17 L21 40 L25 53 L29 43 L31.5 46 H53'),
  },
  'personality-traits-and-social-cognition': {
    label: 'Five slider scales, each with a terracotta marker at a different point, a personality described by five traits',
    ink: p('M8 8 H48 M8 18 H48 M8 28 H48 M8 38 H48 M8 48 H48'),
    gold: ad(37, 8, 3.8) + ad(17, 18, 3.8) + ad(42, 28, 3.8) + ad(25, 38, 3.8) + ad(31, 48, 3.8),
  },
  'traits-situations-behavior': {
    label: 'A jagged line of single moments that swings up and down around a steady terracotta average line',
    ink: p('M6 30 L12 17 L18 39 L24 21 L30 41 L36 15 L42 35 L49 23') + dot(6, 30, 2) + dot(12, 17, 2) + dot(18, 39, 2) + dot(24, 21, 2)
      + dot(30, 41, 2) + dot(36, 15, 2) + dot(42, 35, 2) + dot(49, 23, 2),
    gold: ap('M4 28.5 H52'),
  },
  'attributions-and-attitudes': {
    label: 'One person with a thought bubble pointing a terracotta arrow at another, judging why that person acted',
    ink: person(11, 28, 1.1) + person(45, 28, 1.1) + thought(25, 10, 6),
    gold: ap('M19 34 H36 M31.5 29.5 L36 34 L31.5 38.5'),
  },
  'conformity-obedience-groups': {
    label: 'Three people standing together beside one person drawn in terracotta, an individual facing group pressure',
    ink: person(8, 24, 0.95) + person(20, 24, 0.95) + person(32, 24, 0.95) + p('M3 48 H53'),
    gold: aperson(46, 24, 0.95),
  },
  'prejudice-aggression-prosocial-behavior': {
    label: 'Two people with a terracotta heart between them, one choosing to help the other',
    ink: person(12, 22, 1.2) + person(44, 22, 1.2) + p('M3 48 H53'),
    gold: af('M28 30 C21 24.5 21 17 25 17 C26.8 17 28 18.8 28 20 C28 18.8 29.2 17 31 17 C35 17 35 24.5 28 30 Z'),
  },
  'culture-diversity-gender': {
    label: 'A globe with terracotta dots for people spread across many places',
    ink: c(28, 28, 21) + `<ellipse cx="28" cy="28" rx="9" ry="21" />` + p('M7 28 H49 M10.5 17 H45.5 M10.5 39 H45.5'),
    gold: ad(17, 22, 2.6) + ad(38, 13, 2.6) + ad(41, 33, 2.6) + ad(22, 43, 2.6) + ad(30, 26, 2.2),
  },
  'stress-health-coping': {
    label: 'A pressure gauge with its terracotta needle pushed toward the high end',
    ink: p('M7 41 A21 21 0 0 1 49 41 Z') + p('M10.5 30 L14 32 M17 19 L19.5 22 M28 14 V18 M39 19 L36.5 22 M45.5 30 L42 32') + dot(28, 41, 2.8),
    gold: ap('M28 41 L41 25'),
  },
  'disorders-and-stigma': {
    label: 'A person with a terracotta label tag hung on them, the stigma that can follow a diagnosis',
    ink: person(22, 10, 1.6),
    gold: ap('M28 36 L36 30') + ap('M36 30 L42 24 H52 V36 H42 Z') + ad(40.5, 30, 1.6),
  },
  'categories-of-psychological-disorders': {
    label: 'Four boxes that sort dots into groups, one box marked in terracotta, symptom patterns sorted into categories',
    ink: rect(6, 6, 19, 19) + rect(6, 31, 19, 19) + rect(31, 31, 19, 19)
      + dot(12, 12) + dot(19, 12) + dot(15.5, 19) + dot(11, 40.5) + dot(15.5, 40.5) + dot(20, 40.5)
      + dot(37, 37) + dot(44, 37) + dot(37, 44) + dot(44, 44) + dot(40.5, 15.5),
    gold: ap('M34 6 H47 Q50 6 50 9 V22 Q50 25 47 25 H34 Q31 25 31 22 V9 Q31 6 34 6 Z'),
  },
  'evidence-based-therapy-and-medication': {
    label: 'Two chairs facing each other with a terracotta speech bubble between them, a therapy session',
    ink: p('M7 22 V50 M7 36 H20 V50') + p('M49 22 V50 M49 36 H36 V50'),
    gold: ap('M19 6 H37 Q40 6 40 9 V18 Q40 21 37 21 H31 L26 26.5 L26.5 21 H19 Q16 21 16 18 V9 Q16 6 19 6 Z'),
  },
  'mental-health-care-ethics-law': {
    label: 'A judge gavel on its block beside a terracotta padlock, the law and the privacy of care',
    ink: rect(9, 31, 22, 10, 2, 'transform="rotate(35 20 36)"') + p('M23 32 L35 15') + p('M5 52 H35 M8 52 V48.5 H32 V52'),
    gold: ap('M40 28 H52 V40 H40 Z') + ap('M42.5 28 V24 a3.5 3.5 0 0 1 7 0 V28') + ad(46, 34, 1.6),
  },
};

export const COURSE: Record<string, IconArt> = {
  'course:psychology': {
    label: 'A head in profile with the Greek letter psi, the symbol of psychology, inside',
    ink: head(10, 8),
    gold: ap('M19 17 V25 C19 30 31 30 31 25 V17 M25 13 V35'),
  },
};
