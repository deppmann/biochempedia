import type { IconArt } from '../signaling-icons';
import { AF, AS, n1, c, p, dot, ad, ap, af, head, eye, speech, thought, person } from './psy-kit';

/** Accent group: children drawn in the accent stroke (fill none). */
const ag = (inner: string, extra = '') => `<g ${AS} ${extra}>${inner}</g>`;
/** Chevron arrowhead (path data) with its tip at (x, y), pointing along (dx, dy). */
const tip = (x: number, y: number, dx: number, dy: number, l = 4.5) => {
  const m = Math.hypot(dx, dy), bx = -dx / m * l, by = -dy / m * l, cs = 0.77, sn = 0.64;
  return `M${n1(x + bx * cs - by * sn)} ${n1(y + bx * sn + by * cs)} L${n1(x)} ${n1(y)} L${n1(x + bx * cs + by * sn)} ${n1(y - bx * sn + by * cs)}`;
};

export const ICONS: Record<string, IconArt> = {
  'observation-versus-experiment': {
    label: 'A coin toss sorting two people into groups, the step that turns watching into an experiment',
    ink: person(14, 24, 1.15) + person(42, 24, 1.15) + p('M4 50 H52'),
    gold: ad(28, 11, 5.5) + ap('M20 7 Q23 2 27 3 M36 7 Q33 2 29 3') + ap('M22 16 Q17 17 15 22') + ap(tip(15, 22, -0.4, 1)) + ap('M34 16 Q39 17 41 22') + ap(tip(41, 22, 0.4, 1)),
  },
  'stimulus-receptor-response': {
    label: 'A stopwatch with a thin slice of time marked, the short delay between a signal and a response',
    ink: c(28, 31, 18) + p('M24 8 H32 M28 8 V13') + p('M41 16 L44 13') + p('M28 31 V18') + dot(28, 31, 2.2) + p('M28 16 v1 M43 31 h-1 M28 46 v-1 M13 31 h1'),
    gold: af('M28 31 V17 A14 14 0 0 1 37 20.3 Z'),
  },
  'nervous-system-highway': {
    label: 'A simple body with nerves running to the arms and legs, the spinal cord down the middle marked as the main highway',
    ink: c(28, 9, 5.5) + p('M28 20 L17 27 L10 36 M28 20 L39 27 L46 36') + p('M28 38 L21 46 L19 53 M28 38 L35 46 L37 53') + dot(10, 36, 2) + dot(46, 36, 2),
    gold: ap('M28 16 V38', 'stroke-width="3"'),
  },
  'brain-regions-and-changing-connections': {
    label: 'A head in profile with a brain divided into regions, two of them joined by a marked connection',
    ink: head(10, 8) + p('M17 27 C14 21 18 14 26 14 C34 14 38 19 36 25 C35 30 28 31 24 30 C21 31 18 30 17 27 Z') + p('M26 14 C24 18 27 21 25 24 M25 24 L36 23'),
    gold: ad(21, 21.5, 2.4) + ad(31, 19, 2.4) + ap('M21 21.5 Q26 26.5 31 19'),
  },
  'sensors-versus-brains': {
    label: 'An eye sending what it senses up to a thought bubble, where the brain builds the picture of a ball',
    ink: eye(14, 42, 9) + thought(38, 18, 12),
    gold: ad(38, 18, 5.5),
  },
  'touch-smell-taste-body-position': {
    label: 'An open hand with its fingertips marked, where the touch sensors are packed most densely',
    ink: p('M22 52 V42 L12 32 C9 29 12 25 16 27 L20 31 V14 C20 10.5 25 10.5 25 14 V27 V10 C25 6.5 30 6.5 30 10 V27 V12 C30 8.5 35 8.5 35 12 V28 V18 C35 15 39 15 39 18 V38 C39 44 36 47 36 52'),
    gold: ad(22.5, 14.5, 1.7) + ad(27.5, 10.5, 1.7) + ad(32.5, 12.5, 1.7) + ad(37, 18.5, 1.5) + ad(13.3, 29.3, 1.5),
  },
  'brain-fills-in-blanks': {
    label: 'An eye inside a ring with a missing piece, the gap filled in by the brain',
    ink: p('M48 28 A20 20 0 1 1 38 10.7') + eye(28, 28, 11),
    gold: ap('M38 10.7 A20 20 0 0 1 48 28', 'stroke-dasharray="3 3.5" stroke-width="2.5"'),
  },
  'limited-attention-multitasking': {
    label: 'An eye with a narrow beam of attention on one thing, while another thing sits outside the beam unseen',
    ink: eye(12, 28, 8) + c(43, 22, 4) + p('M33 40 h10 v9 h-10 Z'),
    gold: ap('M21 27 L51 13 M21 29 L51 31'),
  },
  'memories-built-and-rebuilt': {
    label: 'A thought bubble holding a memory built from blocks, one block being set back in place',
    ink: thought(31, 24, 18) + p('M20 26 h9 v9 h-9 Z') + p('M31 26 h9 v9 h-9 Z'),
    gold: `<rect x="25" y="12" width="9" height="9" transform="rotate(14 29.5 16.5)" ${AF} />`,
  },
  'forgetting-curves-and-practice': {
    label: 'A graph where memory drops fast without practice, while spaced review keeps lifting it back up',
    ink: p('M7 5 V49 H52') + p('M10 9 C13 30 20 40 50 44'),
    gold: ap('M10 9 C12 17 14 21 18 22 L18 11 C21 18 24 20 29 20 L29 12 C32 17 36 18 40 18 L40 13 C43 16 46 16 50 16'),
  },
  'sleep-and-daily-clock': {
    label: 'A clock face with a crescent moon beside it, the body clock that sets when we sleep',
    ink: c(25, 31, 19) + p('M25 31 V19 M25 31 L33 36') + p('M25 15 v2 M25 47 v-2 M9 31 h2 M41 31 h-2') + dot(25, 31, 2),
    gold: af('M44 3 A9 9 0 1 0 53 15 A7.5 7.5 0 0 1 44 3 Z'),
  },
  'screens-algorithms-attention': {
    label: 'A phone whose screen shows a looping arrow, a feed built to keep you watching',
    ink: p('M21 4 H35 Q40 4 40 9 V47 Q40 52 35 52 H21 Q16 52 16 47 V9 Q16 4 21 4 Z') + p('M25 9 H31') + p('M21 43 H35 M21 47 H30'),
    gold: ap('M36 26 A8 8 0 1 1 32 19') + ap(tip(32, 19, 0.9, 0.45)),
  },
  'learning-pairing-consequences': {
    label: 'A flashing light paired with a food bowl, the pairing that teaches a new signal',
    ink: p('M24 26 V34 M20 30 H28') + p('M27 38 H53 C53 46 47 50 40 50 C33 50 27 46 27 38 Z') + p('M32 38 C34 33 46 33 48 38'),
    gold: `<circle cx="14" cy="16" r="6" ${AF} />` + ap('M14 4 V6 M2 16 H4 M24 16 H26 M5.5 7.5 L7 9 M22.5 7.5 L21 9 M5.5 24.5 L7 23'),
  },
  'learning-by-watching': {
    label: 'One person watches another tap out a beat, learning just by looking',
    ink: person(13, 22, 1.2) + person(42, 22, 1.2) + p('M37 13 l-2 -3 M42 11 V7 M47 13 l2 -3') + dot(16, 26, 1.2),
    gold: ap('M19 22 Q27 14 34 21', 'stroke-dasharray="2.5 3"') + ap(tip(34.5, 21.5, 0.7, 0.7)),
  },
  'habit-loops-and-goals': {
    label: 'A light switch inside a looping arrow, a habit loop that runs before you choose',
    ink: p('M23 18 H33 V38 H23 Z') + p('M26 22 H30 V29 H26 Z'),
    gold: ap('M28 9 A19 19 0 1 1 11.5 18.5') + ap(tip(13.5, 15.5, 0.55, -0.85)),
  },
  'thinking-shortcuts-and-decisions': {
    label: 'A path splitting in two, a quick straight shortcut and a slower winding route',
    ink: p('M28 52 V33') + p('M28 33 C18 32 11 29 12 22 C13 15 23 16 20 10 C18 7 14 6 9 6') + p(tip(9, 6, -1, -0.1)),
    gold: ap('M28 33 L45 9') + ap(tip(45, 9, 0.58, -0.82)) + ad(28, 33, 2.6),
  },
  'body-alarm-system': {
    label: 'A heart with a racing pulse line across it, the body alarm switching on',
    ink: p('M28 49 C12 38 6 30 6 21 C6 13 12 8 18 8 C23 8 26 11 28 15 C30 11 33 8 38 8 C44 8 50 13 50 21 C50 30 44 38 28 49 Z'),
    gold: ap('M3 28 H15 L19 20 L25 38 L31 15 L36 28 H53', 'stroke-width="2.4"'),
  },
  'emotion-signals-and-appraisals': {
    label: 'A face with a thought bubble asking what the feeling means, the brain reading a body signal',
    ink: c(18, 39, 13) + dot(13, 37, 1.8) + dot(23, 37, 1.8) + p('M13 45 H23') + p('M38 11 Q38 7 41.5 7 Q45 7 45 10.5 Q45 13 41.5 14 V16') + dot(41.5, 19.5, 1.3),
    gold: ag(thought(41, 14, 11)),
  },
  'everyday-stress-and-coping': {
    label: 'A battery being recharged, the recovery that helps after ongoing stress',
    ink: p('M9 15 H43 Q46 15 46 18 V38 Q46 41 43 41 H9 Q6 41 6 38 V18 Q6 15 9 15 Z') + p('M46 22 H50 V34 H46'),
    gold: af('M29 18 L18 30 H26 L23 38 L35 25 H27 L31 18 Z'),
  },
  'reliable-health-information': {
    label: 'A speech bubble holding a health cross, asking a trusted person for health help',
    ink: speech(5, 7, 46, 33),
    gold: af('M24 13 H32 V20 H39 V28 H32 V35 H24 V28 H17 V20 H24 Z'),
  },
  'growing-up-teen-body-brain-sleep': {
    label: 'A shorter and a taller figure side by side beneath a crescent moon, growing up and sleeping later',
    ink: person(14, 32, 0.9) + person(34, 21, 1.4) + p('M4 51 H52') + p('M14 27 V21 M11.5 23.5 L14 21 L16.5 23.5'),
    gold: af('M47 5 A8 8 0 1 0 51.5 17 A7 7 0 0 1 47 5 Z'),
  },
  'groups-shape-choices': {
    label: 'One person standing in front of a small group, picking up cues from the people behind',
    ink: person(11, 5, 0.95) + person(28, 4, 0.95) + person(45, 5, 0.95),
    gold: ag(person(28, 27, 1.25)),
  },
  'boundaries-and-consent': {
    label: 'Two people standing apart with a clear space between them, the personal boundary marked',
    ink: person(13, 14, 1.3) + person(43, 14, 1.3) + p('M4 46 H52'),
    gold: ap('M28 8 V50', 'stroke-dasharray="3 4" stroke-width="2.4"'),
  },
  'conflict-and-perspectives': {
    label: 'Two speech bubbles facing each other, two sides of the same moment',
    ink: speech(4, 5, 32, 19) + p('M10 12 H29 M10 18 H22'),
    gold: ag(speech(4, 26, 32, 19) + p('M10 33 H29 M10 39 H22'), 'transform="translate(56 0) scale(-1 1)"'),
  },
  'stereotypes-fairness-speaking-up': {
    label: 'A balance scale held level, treating each person fairly',
    ink: c(28, 9, 2.5) + p('M28 12 V47 M18 48 H38') + p('M11 17 L6 31 M11 17 L16 31 M4 31 H18 Q11 39 4 31 Z') + p('M45 17 L40 31 M45 17 L50 31 M38 31 H52 Q45 39 38 31 Z'),
    gold: ap('M9 17 H47', 'stroke-width="2.6"'),
  },
  'correlation-is-not-cause': {
    label: 'Two things that rise together, both pushed by a hidden third factor',
    ink: c(12, 43, 8) + c(44, 43, 8) + p('M12 47 V39 M9 42 L12 39 L15 42') + p('M44 47 V39 M41 42 L44 39 L47 42') + p('M22 43 H34', 'stroke-dasharray="2 3"'),
    gold: ad(28, 11, 6) + ap('M24 17 L16 32') + ap(tip(16, 32, -0.47, 0.88)) + ap('M32 17 L40 32') + ap(tip(40, 32, 0.47, 0.88)),
  },
  'samples-averages-misleading-graphs': {
    label: 'Two bars on a chart whose cut-off base makes a small difference look huge',
    ink: p('M10 5 V50 H51') + p('M17 50 V37 H27 V50') + p('M34 50 V9 H44 V50'),
    gold: ap('M5 41 L10 38.5 L15 41 M5 46 L10 43.5 L15 46', 'stroke-width="2.4"'),
  },
  'checking-brain-claims': {
    label: 'A magnifying glass held over a spoken claim, checking it before trusting it',
    ink: speech(4, 5, 36, 25) + p('M10 12 H33 M10 19 H25'),
    gold: `<circle cx="36" cy="34" r="10" ${AS} />` + `<rect x="44" y="40" width="5" height="14" rx="2.5" transform="rotate(-45 46.5 47)" ${AF} />`,
  },
};
export const COURSE: Record<string, IconArt> = {
  'course:brain-and-behavior': {
    label: 'A head in profile with a brain inside, and an arrow leaving it: the brain turning into behavior',
    ink: head(6, 8) + p('M14 22 C12 16 18 12 23 14 C26 11 32 12 33 17 C37 18 37 24 33 26 C32 30 26 30 24 28 C20 31 14 29 14 22 Z') + p('M23 14 C22 19 25 21 24 28'),
    gold: ap('M37 21 H50 M46 17 L50 21 L46 25'),
  },
};
