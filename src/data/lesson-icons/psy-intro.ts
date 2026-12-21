import type { IconArt } from '../signaling-icons';
import { AF, AS, n1, c, p, dot, ad, ap, af, head, eye, speech, thought, person } from './psy-kit';

/* Small local helpers. */
const ah = (x: number, y: number, dir: 'r' | 'l' | 'u' | 'd', s = 3) =>
  dir === 'r' ? `M${x - s} ${y - s} L${x} ${y} L${x - s} ${y + s}`
  : dir === 'l' ? `M${x + s} ${y - s} L${x} ${y} L${x + s} ${y + s}`
  : dir === 'u' ? `M${x - s} ${y + s} L${x} ${y} L${x + s} ${y + s}`
  : `M${x - s} ${y - s} L${x} ${y} L${x + s} ${y - s}`;
const DASH = 'stroke-dasharray="2 3.5"';
/** Accent person: filled head, stroked shoulders. */
const aperson = (x: number, y: number, s = 1) =>
  ad(x, n1(y + 4 * s), n1(4 * s)) + ap(`M${n1(x - 7 * s)} ${n1(y + 20 * s)} C${n1(x - 7 * s)} ${n1(y + 11 * s)} ${n1(x + 7 * s)} ${n1(y + 11 * s)} ${n1(x + 7 * s)} ${n1(y + 20 * s)}`);
/** Accent-stroked speech bubble. */
const aspeech = (x: number, y: number, w: number, h: number) => speech(x, y, w, h).replace('<path ', `<path ${AS} `);
/** Solid ink pac-man at (x, y), radius r, mouth opening between angles a1 and a2 (degrees, a2 > a1, opening < 180). */
const pac = (x: number, y: number, r: number, a1: number, a2: number) => {
  const pt = (a: number) => `${n1(x + r * Math.cos((a * Math.PI) / 180))} ${n1(y + r * Math.sin((a * Math.PI) / 180))}`;
  return `<path d="M${x} ${y} L${pt(a2)} A${r} ${r} 0 1 1 ${pt(a1)} Z" fill="currentColor" stroke="none" />`;
};

export const ICONS: Record<string, IconArt> = {
  'psychological-science-validity': {
    label: 'A target with its rings drawn in ink and three hits clustered tightly on the bullseye, a measure that is both reliable and valid',
    ink: c(28, 28, 22) + c(28, 28, 14.5) + c(28, 28, 7),
    gold: ad(27, 27, 2.8) + ad(31.5, 29.5, 2.8) + ad(26.5, 32, 2.8),
  },
  'quantitative-reasoning-in-psychology': {
    label: 'A forest plot: three studies shown as boxes on confidence-interval lines around a dashed line of no effect, and a diamond for the pooled effect below',
    ink: p('M22 5 V51', DASH) + p('M10 10 H38') + `<rect x="21" y="7" width="6" height="6" />` + p('M27 21 H47') + `<rect x="34" y="18" width="6" height="6" />` + p('M16 32 H44') + `<rect x="27" y="29" width="6" height="6" />`,
    gold: af('M22 45 L31 40.5 L40 45 L31 49.5 Z'),
  },
  'neurons-and-neural-communication': {
    label: 'A neuron with branching dendrites and a long axon, its signal crossing the small gap to the next cell',
    ink: c(14, 26, 6.5) + p('M10 21 L5 13 M14 19.5 V10 M18.5 21 L23 14 M8 28 L3 32 M11 32 L8 40') + p('M20.5 27 C27 29 30 32 35 34') + c(37.5, 35, 2.6)
      + p('M50 30 C44 33 43 42 48 48'),
    gold: ad(42, 34, 1.5) + ad(41.5, 38.5, 1.5) + ad(39.5, 42, 1.5) + ap('M24 23 L28 25.5 L26.5 28 L31 31'),
  },
  'brain-imaging-and-behavior': {
    label: 'A brain scanner ring seen end-on, a brain inside it with one region lit up, and the patient table below',
    ink: c(28, 25, 21) + c(28, 25, 13) + p('M19 26 C19 17 37 17 37 26 C37 32 19 32 19 26 Z M28 18.5 V31.5') + p('M5 50 H51 M12 50 V46 M44 50 V46'),
    gold: ad(32.5, 23.5, 3.2),
  },
  'neurotransmitters-hormones-behavioral-genetics': {
    label: 'Two identical twins standing side by side with a strand of DNA between them',
    ink: person(13, 16, 1.5) + person(43, 16, 1.5),
    gold: ap('M24 8 C32 14 32 18 28 22 C24 26 24 30 28 34 C32 38 32 42 24 48') + ap('M32 8 C24 14 24 18 28 22 C32 26 32 30 28 34 C24 38 24 42 32 48') + ap('M25.5 14 H30.5 M25.5 42 H30.5'),
  },
  'genes-evolution-and-behavior': {
    label: 'A branching family tree of people with one inherited line marked from parent to child',
    ink: person(28, 4, 0.8) + person(13, 32, 0.95) + person(43, 32, 0.95) + p('M28 26 H43 V30'),
    gold: ap('M28 22 V26 H13 V30') + ad(28, 7.2, 2) + ad(13, 35.8, 2.2),
  },
  'brain-development-sensitive-periods': {
    label: 'A curve of how easily the brain is shaped across life, high early and falling later, with the early sensitive window shaded',
    ink: p('M6 6 V49 H51') + p('M9 46 C12 12 19 10 25 22 C31 36 40 40 50 41'),
    gold: `<rect x="11" y="9" width="14" height="40" rx="2" style="fill:var(--psy-accent)" opacity="0.38" />` + ap('M11 49 V10 M25 49 V10'),
  },
  'psychophysics-and-signal-detection': {
    label: 'Two overlapping bell curves, noise alone and signal plus noise, cut by an upright criterion line',
    ink: p('M4 47 H52') + p('M5 47 C11 47 13 14 20 14 C27 14 29 47 35 47') + p('M19 47 C25 47 27 14 34 14 C41 14 43 47 50 47'),
    gold: ap('M27 6 V51'),
  },
  'senses-behavioral-perspectives': {
    label: 'An eye at the top left and an ear at the lower right, with sound waves reaching the ear',
    ink: eye(19, 17, 13) + dot(19, 17, 2) + p('M34 30 C34 21 49 21 49 31 C49 38 42 39 42 45 C42 50 35 51 34 47') + p('M38.5 32 C38.5 27 44.5 27 44.5 32 C44.5 34 42 35 41 35'),
    gold: ap('M26 32 C23.5 35 23.5 40 26 43') + ap('M19.5 28.5 C15 33 15 42 19.5 46.5'),
  },
  'perceptual-constancies-and-integration': {
    label: 'Three solid discs with wedges cut out, arranged so the mind sees a triangle between them that is not really drawn',
    ink: pac(28, 10, 7.5, 60, 120) + pac(9.5, 42, 7.5, -60, 0) + pac(46.5, 42, 7.5, 180, 240),
    gold: `<path d="M28 10 L9.5 42 H46.5 Z" style="fill:var(--psy-accent)" opacity="0.4" />`,
  },
  'consciousness-sleep-circadian-rhythms': {
    label: 'A crescent moon above a night of sleep drawn as a stepped line dropping into deep sleep and rising again, with the dream-sleep stretches marked',
    ink: p('M43 4 A9 9 0 1 0 52 15 A7 7 0 0 1 43 4 Z') + p('M4 26 H8 V33 H12 V40 H16 V48 H22 V40 H26 V33 H29 V26 H35 V35 H39 V43 H43 V33 H45 V26 H51'),
    gold: ap('M29 26 H35 M45 26 H51', 'stroke-width="3.5"'),
  },
  'drugs-reward-and-addiction': {
    label: 'A capsule inside a circular arrow that keeps coming back on itself, the loop of reward and craving',
    ink: p('M45.9 34.5 A19 19 0 1 1 41.4 14.6') + p('M36.5 13.9 L41.4 14.6 L40.7 9.7'),
    gold: af('M20.3 33.7 L31.7 22.3 A4.5 4.5 0 0 1 38 28.7 L26.7 40 A4.5 4.5 0 0 1 20.3 33.7 Z'),
  },
  'selective-and-divided-attention': {
    label: 'A spotlight shining down on one person while two others stand in the dark on either side',
    ink: p('M22 4 H34 L31 10 H25 Z') + p('M25 10 L15 46 M31 10 L41 46') + p('M15 46 C15 50 41 50 41 46') + person(7, 30, 0.75) + person(49, 30, 0.75),
    gold: aperson(28, 25, 1.05),
  },
  'memory-architecture-and-consolidation': {
    label: 'Three boxes of growing size joined by arrows, sensory memory to working memory to long-term memory, the last one highlighted',
    ink: `<rect x="3" y="23" width="9" height="10" rx="2" />` + `<rect x="17" y="18" width="13" height="20" rx="2.5" />` + p(`M12.5 28 H15 ${ah(15.5, 28, 'r', 2)}`) + p(`M30.5 28 H34 ${ah(34.5, 28, 'r', 2)}`),
    gold: `<rect x="37" y="10" width="16" height="36" rx="3" ${AS} />` + ad(45, 20, 2) + ad(45, 28, 2) + ad(45, 36, 2),
  },
  'retrieval-forgetting-memory-dysfunction': {
    label: 'A thought bubble holding a memory as four tiles, one tile missing and a new piece being fitted into the gap',
    ink: thought(31, 22, 19) + `<rect x="21" y="12" width="9" height="9" rx="1" />` + `<rect x="32" y="12" width="9" height="9" rx="1" />` + `<rect x="21" y="23" width="9" height="9" rx="1" />` + p('M32 23 H41 V32 H32 Z', 'stroke-dasharray="1.5 2.5"'),
    gold: `<rect x="35" y="26" width="9" height="9" rx="1" ${AF} />`,
  },
  'problem-solving-and-judgment': {
    label: 'A simple maze with the winding path from the entrance to the exit traced through it',
    ink: p('M8 8 H48 V36 M48 46 V48 H8 V20') + p('M8 20 H36 M20 34 H48'),
    gold: ap('M3 14 H42 V27 H14 V41 H53') + ap(ah(53, 41, 'r', 3)),
  },
  'intelligence-and-its-measurement': {
    label: 'A three by three puzzle grid of shapes, like a reasoning test, with the missing last answer filled in',
    ink: `<rect x="6" y="6" width="44" height="44" rx="2" />` + p('M20.7 6 V50 M35.3 6 V50 M6 20.7 H50 M6 35.3 H50')
      + c(13.3, 13.3, 3.5) + `<rect x="24.5" y="9.8" width="7" height="7" />` + p('M42.6 9.3 L46.6 16.6 H38.6 Z')
      + c(13.3, 28, 3.5) + `<rect x="24.5" y="24.5" width="7" height="7" />` + p('M42.6 24 L46.6 31.3 H38.6 Z')
      + c(13.3, 42.6, 3.5) + `<rect x="24.5" y="39.1" width="7" height="7" />`,
    gold: af('M42.6 38.3 L47.3 46.6 H37.9 Z'),
  },
  'language-structure-acquisition-pathways': {
    label: 'A head in profile speaking into a speech bubble, with the two language areas inside the head joined by a curved pathway',
    ink: head(4, 12) + speech(37, 4, 16, 11),
    gold: ap('M13 29 C14 20 25 19 27 27') + ad(13, 29, 2.8) + ad(27, 27, 2.8),
  },
  'habituation-and-classical-conditioning': {
    label: 'A ringing bell with an arrow to a drop of saliva, the bell alone now bringing the response',
    ink: p('M6 36 C6 24 9 16 16 14 C23 16 26 24 26 36 Z') + p('M16 14 V10') + c(16, 8.5, 1.8) + dot(16, 39.5, 2.4) + p('M4 13 C2 16 2 20 3 23 M28 13 C30 16 30 20 29 23') + p(`M30 33 H37 ${ah(38, 33, 'r', 3)}`),
    gold: af('M46 18 C42 26 40 30 40 35 A6 6 0 0 0 52 35 C52 30 50 26 46 18 Z'),
  },
  'operant-conditioning-and-observational-learning': {
    label: 'A lever on a wall pressed down to drop a food pellet into a tray, with an eye above watching and learning',
    ink: p('M14 8 V49 M4 49 H52') + c(14, 26, 2) + p('M16 26.5 L34 32') + c(36, 32.6, 2.6) + p('M14 42 H26 V49') + eye(39, 13, 9) + dot(39, 13, 1.8),
    gold: ad(20, 45, 3) + ap('M20 34 V39', 'stroke-dasharray="1.5 2.5"'),
  },
  'motivation-homeostasis-drives-incentives': {
    label: 'A gauge like a thermostat with its needle pointing to the middle, the set point a body tries to hold',
    ink: p('M7 40 A21 21 0 0 1 49 40') + p('M7 40 H11 M45 40 H49 M28 19 V23 M13 25 L16 28 M43 25 L40 28') + p('M4 47 H52'),
    gold: ap('M28 40 L35 24', 'stroke-width="2.6"') + ad(28, 40, 3.4),
  },
  'emotion-theories-and-physiology': {
    label: 'A surprised face with raised brows and an open mouth, beside a heart that has begun to race',
    ink: c(23, 24, 17) + p('M13 16 C15 13 19 13 20 15 M26 15 C27 13 31 13 33 16') + dot(16.5, 21, 2) + dot(29.5, 21, 2) + `<ellipse cx="23" cy="32" rx="3" ry="4" />`,
    gold: af('M44 52 C35 45 35 37 39.5 36 C41.5 35.5 44 37 44 39.5 C44 37 46.5 35.5 48.5 36 C53 37 53 45 44 52 Z'),
  },
  'stress-theories-and-coping': {
    label: 'A person sheltering under an umbrella while rain falls around them, coping with a storm of demands',
    ink: person(28, 27, 1.3) + p('M6 27 L4.5 32 M50 27 L48.5 32 M9 37 L7.5 42 M47 37 L45.5 42 M14 3 L12.5 7 M42 3 L40.5 7 M28 3 V6'),
    gold: ap('M9 22 C11 9 45 9 47 22 C44 19 40.5 19 37.5 22 C34.5 19 31 19 28 22 C25 19 21.5 19 18.5 22 C15.5 19 12 19 9 22 Z M28 22 V26'),
  },
  'cognitive-moral-socioemotional-development': {
    label: 'A staircase of developmental stages with a small figure on the bottom step and a larger figure climbing near the top',
    ink: p('M4 50 H15 V40 H26 V30 H37 V20 H52') + person(9.5, 37, 0.62),
    gold: aperson(43, 1, 0.9),
  },
  'self-concept-and-social-identity': {
    label: 'A person standing before a mirror and seeing their own reflection looking back',
    ink: person(12, 24, 1.05) + `<ellipse cx="37" cy="24" rx="12" ry="17" />` + p('M37 41 V48 M29 50 H45'),
    gold: aperson(37, 14, 0.8),
  },
  'personality-biological-and-social-cognitive': {
    label: 'A five-sided trait chart with spokes for the five big traits and one person profile traced across it',
    ink: p('M28 8 L48.9 23.2 L40.9 47.8 H15.1 L7.1 23.2 Z') + p('M28 29 V8 M28 29 L48.9 23.2 M28 29 L40.9 47.8 M28 29 L15.1 47.8 M28 29 L7.1 23.2'),
    gold: `<path d="M28 13 L42.6 25 L33.5 37.5 L19.5 40.5 L14.6 25.6 Z" style="fill:var(--psy-accent);stroke:var(--psy-accent)" fill-opacity="0.35" stroke-width="2" stroke-linejoin="round" />`,
  },
  'attitudes-persuasion-and-dissonance': {
    label: 'A megaphone sending a message outward in widening waves, the work of persuasion',
    ink: p('M7 23 H14 L34 11 V45 L14 33 H7 Z') + p('M14 23 V33') + p('M14 33 L17 46 H23 L20.5 35'),
    gold: ap('M39 21 C42 25 42 31 39 35') + ap('M44 16 C49 23 49 33 44 40') + ap('M49 11 C55 21 55 35 49 45'),
  },
  'social-influence-and-group-dynamics': {
    label: 'Four arrows all pointing the same way and a fifth that has turned to go along with them',
    ink: p(`M6 8 H40 ${ah(41, 8, 'r', 3.5)}`) + p(`M6 18 H40 ${ah(41, 18, 'r', 3.5)}`) + p(`M6 38 H40 ${ah(41, 38, 'r', 3.5)}`) + p(`M6 48 H40 ${ah(41, 48, 'r', 3.5)}`),
    gold: ap(`M8 34 C8 26 14 28 22 28 H48 ${ah(49, 28, 'r', 3.5)}`),
  },
  'social-cognition-stereotypes-prejudice': {
    label: 'A person with a label tag hung on them, the shortcut of judging someone by a category',
    ink: person(22, 8, 1.9),
    gold: ap('M31 40 L39 31') + af('M37 30 L44 23 H53 V35 H44 Z') + `<circle cx="46.5" cy="29" r="1.6" fill="currentColor" />`,
  },
  'interpersonal-behavior-and-self-presentation': {
    label: 'A face holding up a masquerade mask on a stick, the face a person chooses to show others',
    ink: c(26, 26, 18) + p('M17 38 C22 42 30 42 35 38') + p('M10 51 C10 46 14 44 18 44 M34 44 C38 44 42 46 42 51'),
    gold: ap('M9 22 C15 16 21 18 26 21 C31 18 37 16 43 22 C43 30 36 32 31 29 C29 28 27 26 26 26 C25 26 23 28 21 29 C16 32 9 30 9 22 Z') + ap('M43 24 L50 48', 'stroke-width="2.4"'),
  },
  'psychopathology-diagnosis-and-stigma': {
    label: 'A clipboard with a list of criteria, one of them ticked',
    ink: `<rect x="11" y="8" width="34" height="44" rx="3" />` + p('M21 5 H35 V12 H21 Z') + `<rect x="16" y="19" width="6" height="6" rx="1" />` + `<rect x="16" y="30" width="6" height="6" rx="1" />` + `<rect x="16" y="41" width="6" height="6" rx="1" />` + p('M27 22 H39 M27 33 H39 M27 44 H36'),
    gold: ap('M15 32 L19 36.5 L26 26', 'stroke-width="2.6"'),
  },
  'anxiety-ocd-trauma-somatic-disorders': {
    label: 'A person with a looping arrow circling their head, a worry or urge that keeps coming back',
    ink: person(28, 17, 1.75),
    gold: ap('M43 24 A15 11 0 1 1 35.5 14.5') + ap('M30.6 15.7 L35.5 14.5 L33 10.1'),
  },
  'depressive-and-bipolar-disorders': {
    label: 'A line of mood over time swinging above and below a dashed steady level',
    ink: p('M5 6 V50 H51') + p('M8 28 H51', DASH),
    gold: ap('M8 28 C12 12 17 12 20 28 C23 44 29 46 32 28 C34 16 37 14 40 22 C42 28 44 40 47 42 C49 43 50 40 51 37'),
  },
  'schizophrenia-dissociation-personality-disorders': {
    label: 'A person in profile and, behind them, a speech bubble with no speaker, a voice heard that others do not hear',
    ink: head(18, 12),
    gold: aspeech(3, 4, 16, 11) + ap('M8 9.5 H14', 'stroke-width="1.8"'),
  },
  'psychological-and-biomedical-therapies': {
    label: 'Two chairs facing each other in conversation, with a small medicine capsule on the table between them',
    ink: p('M5 16 V48 M5 36 H16 V48') + p('M51 16 V48 M51 36 H40 V48') + p('M22 44 H34 M28 44 V50') + `<rect x="23" y="38.5" width="10" height="5" rx="2.5" />` + p('M28 38.5 V43.5'),
    gold: aspeech(18, 6, 20, 12) + ap('M23 12 H33'),
  },
};
export const COURSE: Record<string, IconArt> = {
  'course:introductory-psychology': {
    label: 'Two faces in profile that also make a vase, the classic figure-ground picture, a dotted line joining their minds',
    ink: head(1, 12) + p('M47 52 V44 C55 40 56 28 50 20 C44 12 30 10 24 20 C21 25 22 29 23 31 L19 37 L23 38 V42 C23 45 26 46 30 45 V52'),
    gold: ap('M17 22 C22 12 34 12 39 22', 'stroke-dasharray="1.5 3.5"') + ad(17, 22, 2.6) + ad(39, 22, 2.6),
  },
};
