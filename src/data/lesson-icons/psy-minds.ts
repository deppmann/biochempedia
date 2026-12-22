import type { IconArt } from '../signaling-icons';
import { AF, AS, n1, c, p, dot, ad, ap, af, head, eye, speech, thought, person } from './psy-kit';

/* Card icons for Minds Together (ages 5 to 10, hands-on psychology activities for families and K-5 classrooms).
   Everyday tabletop things a parent recognises (cards, cups, a ruler, bowls, markers) plus eyes, ears,
   hearts and faces. The terracotta accent marks the one thing each activity tests. */

/** A point on a circle, angle in degrees clockwise from 3 o'clock. */
const pol = (cx: number, cy: number, r: number, deg: number): [number, number] => [n1(cx + r * Math.cos(deg * Math.PI / 180)), n1(cy + r * Math.sin(deg * Math.PI / 180))];
/** A circular arc from angle a0 to a1 (clockwise) with an arrowhead at its end. */
const arcArrow = (cx: number, cy: number, r: number, a0: number, a1: number, s = 3.2) => {
  const [x0, y0] = pol(cx, cy, r, a0), [x1, y1] = pol(cx, cy, r, a1);
  const t = (a1 + 90) * Math.PI / 180, ux = Math.cos(t), uy = Math.sin(t);
  const nx = -uy, ny = ux;
  const b = (k: number) => `${n1(x1 - ux * s + nx * k * s)} ${n1(y1 - uy * s + ny * k * s)}`;
  return `M${x0} ${y0} A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${x1} ${y1} M${b(1)} L${x1} ${y1} L${b(-1)}`;
};
/** A five-point star centred at (x, y), outer radius r. */
const star = (x: number, y: number, r: number) => {
  const pts: string[] = [];
  for (let i = 0; i < 10; i++) { const [px, py] = pol(x, y, i % 2 ? r * 0.45 : r, -90 + i * 36); pts.push(`${px} ${py}`); }
  return `M${pts.join(' L')} Z`;
};
/** Almond eye outline only, centred at (x, y), half-width w. */
const lid = (x: number, y: number, w: number) => p(`M${x - w} ${y} Q${x} ${n1(y - w * 0.8)} ${x + w} ${y} Q${x} ${n1(y + w * 0.8)} ${x - w} ${y} Z`);
const rect = (x: number, y: number, w: number, h: number, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="1.5" ${extra}/>`;

export const ICONS: Record<string, IconArt> = {
  'be-the-brain': {
    label: 'A head in profile with an accent swirl for the brain, and a dashed line running from it to a hand reaching for a cup',
    ink: head(1, 3) + p('M39 30 H52 L50 46 H41 Z') + p('M22 52 H31 C34 52 36 50 38 47'),
    gold: ap('M9 17 C8 11 14 8 18 11 C22 8 28 11 26 16 C28 20 23 23 19 21 C15 24 9 22 9 17 Z M18 11 V21') + ap('M14 26 V44 Q14 52 21 52', 'stroke-dasharray="2 3"'),
  },
  'blind-spot-hunt': {
    label: 'An index card with a cross and a dot, the dot fading into a dashed ring where the blind spot hides it, and one eye looking on',
    ink: rect(4, 6, 48, 26) + p('M14 14 V24 M9 19 H19') + eye(18, 44, 9),
    gold: ad(40, 19, 3.2) + ap('M40 12.5 A6.5 6.5 0 1 1 39.9 12.5', 'stroke-dasharray="2 2.6"'),
  },
  'same-size-different-look': {
    label: 'Two equal circles, one ringed by big circles and one ringed by small circles, so they look different in size',
    ink: c(15, 18, 5.5) + c(24.5, 34.5, 5.5) + c(5.5, 34.5, 5.5)
      + c(41, 20.5, 2.2) + c(48.4, 24.8, 2.2) + c(48.4, 33.2, 2.2) + c(41, 37.5, 2.2) + c(33.6, 33.2, 2.2) + c(33.6, 24.8, 2.2)
      + p('M6 49 H50 M10 49 V52 M18 49 V52 M26 49 V52 M34 49 V52 M42 49 V52 M50 49 V52'),
    gold: ad(15, 29, 4.2) + ad(41, 29, 4.2),
  },
  'two-eyes-one-aim': {
    label: 'Two eyes aiming at a paper ball as it drops into a cup',
    ink: eye(14, 11, 8) + eye(42, 11, 8) + p('M17 34 L21 51 H35 L39 34') + p('M15.5 34 H40.5'),
    gold: ap('M16 18 L26 26 M40 18 L30 26', 'stroke-dasharray="1.6 3"') + ad(28, 28.5, 3.6),
  },
  'warm-cold-getting-used-to-it': {
    label: 'Three bowls of water, warm on one side and cold on the other, with a hand dipped into the middle bowl',
    ink: p('M3 38 H17 C17 46 3 46 3 38 Z') + p('M21 38 H35 C35 46 21 46 21 38 Z') + p('M39 38 H53 C53 46 39 46 39 38 Z')
      + p('M7 33 C5 30 9 28 7 25 M12 33 C10 30 14 28 12 25')
      + p('M43 31 L49 31 M46 28 V34 M43.8 28.8 L48.2 33.2 M48.2 28.8 L43.8 33.2') + p('M2 51 H54'),
    gold: ap('M22 5 V31 C22 35 25 35 25 31 C25 36 28 36 28 32 C28 36 31 36 31 31 C31 35 34 35 34 30 V5 M22 17 C18 17 16.5 21 18.5 24 L22 27'),
  },

  'catch-a-ruler': {
    label: 'A ruler falling between an open thumb and finger, the catch point marked on it',
    ink: rect(23, 3, 10, 38) + p('M23 9 H27 M23 15 H29 M23 21 H27 M23 27 H29 M23 33 H27')
      + p('M19 52 C9 50 9 40 18 40 C20 40 21 42 20 44') + p('M37 52 C47 50 47 40 38 40 C36 40 35 42 36 44')
      + p('M14 8 V18 M10 14 V24', 'opacity="0.6"'),
    gold: ap('M19 37 H37', 'stroke-width="2.6"') + ad(28, 37, 2),
  },
  'counting-trap': {
    label: 'Three shape cards in a row with tally marks below, the star picked out because it is the shape being counted',
    ink: rect(3, 8, 14, 20) + rect(21, 8, 14, 20) + rect(39, 8, 14, 20) + c(10, 18, 4) + p('M42.5 14.5 L49.5 21.5 M49.5 14.5 L42.5 21.5')
      + p('M14 38 V50 M20 38 V50 M26 38 V50 M32 38 V50 M10 47 L36 41'),
    gold: af(star(28, 18.5, 6.5)),
  },

  'color-words-gone-wrong': {
    label: 'A marker above the word BLUE written in an orange-red ink that does not match the word',
    ink: p('M10 5 L34 16 L31.5 22 L7.5 11 Z') + p('M34 16 L40 19 L38 22.5 L31.5 22') + p('M42 22 C46 24 48 23 51 21'),
    gold: ap('M6 31 V46 H10.5 C15 46 15 38.5 10.5 38.5 H6 M6 38.5 H10 C13.6 38.5 13.6 31 10 31 H6', 'stroke-width="2.4"')
      + ap('M18.5 31 V46 H25', 'stroke-width="2.4"') + ap('M29 31 V41.5 C29 47.5 37 47.5 37 41.5 V31', 'stroke-width="2.4"')
      + ap('M50 31 H42 V46 H50 M42 38.5 H48', 'stroke-width="2.4"'),
  },
  'one-job-or-two': {
    label: 'A shape card being sorted into a two-box mat while a speech bubble of spoken words asks for attention at the same time',
    ink: rect(4, 36, 44, 16) + p('M26 36 V52') + c(15, 44, 3.2) + p('M33 41 H41 V47 H33 Z')
      + rect(8, 12, 14, 18) + p('M15 17 L19 25 H11 Z') + speech(28, 4, 24, 16),
    gold: ad(34, 12, 2.2) + ad(40, 12, 2.2) + ad(46, 12, 2.2),
  },
  'find-the-odd-one-out': {
    label: 'A crowd of small X marks and rings with one ring picked out in colour',
    ink: [[10, 10, 0], [22, 10, 1], [34, 10, 0], [46, 10, 0], [10, 22, 1], [22, 22, 0], [34, 22, 1], [46, 22, 0], [10, 34, 0], [22, 34, 0], [34, 34, 0], [46, 34, 1], [10, 46, 0], [22, 46, 1], [46, 46, 0]]
      .map(([x, y, o]) => o ? c(x, y, 3.6) : p(`M${x - 3.2} ${y - 3.2} L${x + 3.2} ${y + 3.2} M${x + 3.2} ${y - 3.2} L${x - 3.2} ${y + 3.2}`)).join(''),
    gold: ap('M34 42 A4 4 0 1 1 33.9 42', 'stroke-width="2.8"'),
  },
  'noise-and-focus': {
    label: 'An ear hearing scribbly noise and one smooth sound wave, the smooth wave picked out because it is the one to follow',
    ink: p('M8 18 C8 7 26 5 27 18 C28 25 20 27 20 34 C20 41 17 48 10 46') + p('M13 18 C13 12 22 12 22 18 C22 22 16 23 16 28')
      + p('M32 10 L35 14 L38 9 L41 15 L44 10 L47 14 L50 11') + p('M32 44 L35 40 L38 46 L41 40 L44 45 L47 41 L50 44'),
    gold: ap('M30 27 C34 21 37 21 40 27 C43 33 46 33 50 27'),
  },
  'memory-span-game': {
    label: 'A thought bubble holding a short row of dots, with extra dots spilling out because only a few fit at once',
    ink: thought(30, 20, 17) + dot(44, 42, 2) + dot(48.5, 47.5, 1.8) + dot(51, 52.5, 1.5),
    gold: ad(18, 20, 2.6) + ad(26, 20, 2.6) + ad(34, 20, 2.6) + ad(42, 20, 2.6),
  },
  'group-it-to-keep-it': {
    label: 'A tray of small household objects sorted into two groups, a loop around one group',
    ink: rect(3, 8, 50, 40) + c(13, 22, 3.4) + c(21, 22, 3.4) + c(17, 30, 3.4)
      + p('M33 17 H40 V24 H33 Z M42 17 H49 V24 H42 Z M37.5 27 H44.5 V34 H37.5 Z'),
    gold: ap('M17 13 C27 13 29 25 25 33 C21 40 11 39 8 32 C5 25 8 13 17 13 Z'),
  },

  'first-last-middle': {
    label: 'A list of word lines where the first and the last lines are picked out because they are the easiest to remember',
    ink: p('M14 15 H40 M14 21 H44 M14 27 H38 M14 33 H42 M14 39 H36', 'opacity="0.55"') + dot(8, 15, 1.3) + dot(8, 21, 1.3) + dot(8, 27, 1.3) + dot(8, 33, 1.3) + dot(8, 39, 1.3),
    gold: ap('M8 8 H44', 'stroke-width="3"') + ap('M8 46 H40', 'stroke-width="3"'),
  },
  'practice-now-or-spread-it-out': {
    label: 'A stack of practice cards crammed together on top, and the same cards spread out along a line with breaks below',
    ink: rect(6, 6, 11, 15) + rect(9, 8, 11, 15) + rect(12, 10, 11, 15) + p('M30 17 H50', 'stroke-dasharray="1.5 3"') + p('M4 47 H52'),
    gold: rect(6, 32, 10, 14, `${AS}`) + rect(23, 32, 10, 14, `${AS}`) + rect(40, 32, 10, 14, `${AS}`),
  },
  'pass-the-story-along': {
    label: 'Three people in a row, a story bubble passing from one to the next',
    ink: person(9, 32, 0.85) + person(28, 32, 0.85) + person(47, 32, 0.85) + speech(3, 4, 20, 14) + p('M8 9 H18 M8 13 H15'),
    gold: ap('M13 28 C15 22 23 22 25 27 M22.5 25.5 L25 27 L26.2 24.2') + ap('M32 28 C34 22 42 22 44 27 M41.5 25.5 L44 27 L45.2 24.2'),
  },
  'try-check-change': {
    label: 'A small grid with one guessed square crossed out and the hidden secret square found, and a loop arrow for try again',
    ink: p('M5 18 H37 V50 H5 Z M13 18 V50 M21 18 V50 M29 18 V50 M5 26 H37 M5 34 H37 M5 42 H37') + p('M7 28 L11 32 M11 28 L7 32')
      + p(arcArrow(44, 11, 7, 200, 520 - 30)),
    gold: `<rect x="22" y="35" width="6" height="6" ${AF} />`,
  },
  'practice-makes-a-curve': {
    label: 'A dot graph where each practice try gets faster, the dots falling along a curve that levels off',
    ink: p('M7 4 V49 H52') + dot(14, 12) + dot(21, 23) + dot(28, 31) + dot(35, 35) + dot(42, 38) + dot(49, 39),
    gold: ap('M13 10 C20 26 28 34 50 38'),
  },
  'watch-and-copy': {
    label: 'An eye watching a block tower and a copy of it being built beside it, the last block going on',
    ink: eye(28, 9, 8) + p('M28 20 V52', 'stroke-dasharray="1.5 3"') + rect(5, 42, 16, 10) + rect(8, 32, 10, 10) + rect(5, 24, 16, 8)
      + rect(35, 42, 16, 10) + rect(38, 32, 10, 10),
    gold: `<rect x="35" y="21" width="16" height="8" rx="1.5" ${AF} />` + ap('M43 16 V19', 'stroke-width="1.6"'),
  },
  'breaking-a-tiny-habit': {
    label: 'A card heading toward a cup on its usual path, and a bright star note that breaks the habit',
    ink: p('M36 30 L39 50 H49 L52 30 Z') + p('M34.5 30 H53.5') + `<rect x="4" y="36" width="12" height="16" rx="1.5" transform="rotate(-10 10 44)" />`
      + p('M12 32 C16 14 36 10 43 25 M39.8 23.4 L43 25 L43.7 21.5', 'stroke-dasharray="2 3"'),
    gold: af(star(22, 42, 7)),
  },
  'same-signal-new-meaning': {
    label: 'A wooden spoon tapping an upside down bowl, the sound arcs pointing to a circle card and a star card that can swap',
    ink: p('M4 50 C4 36 26 36 26 50 Z') + p('M2 50 H28') + p('M14 36 L26 20') + `<ellipse cx="28" cy="17" rx="3" ry="4.5" transform="rotate(37 28 17)" />`
      + rect(38, 6, 14, 14) + c(45, 13, 3.6) + rect(38, 34, 14, 14) + p(star(45, 41, 4.6))
      + p('M45 22 V32 M43 24 L45 22 L47 24 M43 30 L45 32 L47 30'),
    gold: ap('M31 27 C33 29 33 32 31 34 M34.5 24.5 C38 28 38 33 34.5 36.5'),
  },
  'day-and-night-log': {
    label: 'A clock face with a sun on one side and a moon on the other for a day and night log',
    ink: c(28, 32, 16) + p('M28 32 V22 M28 32 L35 36') + dot(28, 32, 1.6) + p('M28 18 V20 M42 32 H40 M28 46 V44 M14 32 H16')
      + p('M47 4 C42 6 42 14 48 16 C44 18 38 14 39 9 C40 6 43 4 47 4 Z'),
    gold: ad(9, 9, 4) + ap('M9 1.5 V2.5 M1.5 9 H2.5 M16.5 9 H15.5 M9 16.5 V15.5 M3.7 3.7 L4.4 4.4 M14.3 3.7 L13.6 4.4 M3.7 14.3 L4.4 13.6 M14.3 14.3 L13.6 13.6', 'stroke-width="1.6"'),
  },
  'bright-room-dark-room': {
    label: 'Two eyes, the one under a lamp with a small pupil and the one under a moon with a big pupil',
    ink: lid(14, 38, 11) + lid(42, 38, 11) + c(14, 38, 4.5) + c(42, 38, 4.5)
      + p('M10 18 C10 10 18 10 18 18 C18 21 16 22 16 24 H12 C12 22 10 21 10 18 Z M12 27 H16') + p('M5 13 L3 11 M23 13 L25 11 M14 6 V3')
      + p('M45 10 C40 12 40 20 46 22 C42 24 36 20 37 15 C38 12 41 10 45 10 Z'),
    gold: ad(14, 38, 1.6) + ad(42, 38, 4),
  },
  'heartbeats-on-the-move': {
    label: 'A heart with motion lines beside it above a pulse line that jumps as the body moves',
    ink: p('M4 47 H15 L19 40 L24 53 L28 42 L31 47 H52') + p('M3 16 H9 M2 22 H8 M3 28 H9'),
    gold: af('M30 38 C17 29 11 22 14 15 C17 8 26 8 30 15 C34 8 43 8 46 15 C49 22 43 29 30 38 Z'),
  },
  'steady-breath-steady-hand': {
    label: 'A slow breath wave above a pencil tracing a steady line inside a lane',
    ink: p('M4 34 H52 M4 48 H52') + p('M6 41 H30') + p('M30 41 L44 27 L48 31 L34 45 Z M30 41 L34 45 L29 46 Z M41 30 L45 34'),
    gold: ap('M4 16 C10 4 16 4 22 16 C28 28 34 28 40 16 C44 8 48 8 52 12'),
  },
  'faces-voices-posture': {
    label: 'A face peeking over a folder screen with raised eyebrows, and sound waves of a voice coming from beside it',
    ink: p('M17 30 C17 13 39 13 39 30') + dot(23.5, 24, 1.8) + dot(32.5, 24, 1.8) + p('M10 30 H46 V52 H10 Z') + p('M28 30 V52', 'opacity="0.5"')
      + p('M45 10 C47 13 47 17 45 20 M49 7 C52 11 52 19 49 23'),
    gold: ap('M20 19 C21 16.5 25 16 26.5 18 M29.5 18 C31 16 35 16.5 36 19', 'stroke-width="2.4"'),
  },
  'sort-it-two-ways': {
    label: 'Four button cards split two ways by dashed lines, by colour across and by shape down',
    ink: p('M28 4 V52 M4 28 H52', 'stroke-dasharray="2 3"') + c(16, 16, 7) + dot(14, 16, 1.2) + dot(18, 16, 1.2)
      + rect(33, 9, 14, 14) + dot(38, 16, 1.2) + dot(42, 16, 1.2),
    gold: ad(16, 40, 7) + `<rect x="33" y="33" width="14" height="14" rx="1.5" ${AF} />`,
  },
  'wait-for-a-bigger-turn': {
    label: 'One token now, an hourglass, and a bigger stack of tokens for waiting',
    ink: `<ellipse cx="10" cy="44" rx="7" ry="3" />` + p('M3 44 V47 C3 51 17 51 17 47 V44')
      + p('M22 12 H34 M22 46 H34 M23 12 C23 22 33 24 33 29 C33 34 23 36 23 46 M33 12 C33 22 23 24 23 29 C23 34 33 36 33 46') + p('M25 44 C27 41 29 41 31 44'),
    gold: af('M38 47 C38 51 52 51 52 47 V43 C52 39 38 39 38 43 Z') + af('M38 38 C38 42 52 42 52 38 V34 C52 30 38 30 38 34 Z') + af('M38 29 C38 33 52 33 52 29 V25 C52 21 38 21 38 25 Z'),
  },
  'see-from-another-seat': {
    label: 'A block on a table hides a ball from the eye on one side while the eye on the other side can see it',
    ink: p('M3 48 H53') + rect(21, 22, 9, 26) + c(39, 43, 4.5) + eye(9, 16, 7) + eye(47, 16, 7) + p('M14 21 L21 28', 'stroke-dasharray="1.5 3"'),
    gold: ap('M45 22 L40.5 37', 'stroke-dasharray="1.6 3"') + ad(39, 43, 2.2),
  },
  'same-facts-different-picture': {
    label: 'A divider with a speech bubble above, the same two shapes arranged one way on one side and a different way on the other',
    ink: p('M28 14 V53', 'stroke-width="2.6"') + speech(4, 3, 18, 10) + p('M4 53 H52')
      + p('M14 22 L20 32 H8 Z') + rect(8, 36, 12, 12),
    gold: ap('M40 48 L46 38 L52 48 Z') + `<rect x="34" y="24" width="12" height="12" rx="1.5" ${AS} />`,
  },
  'fair-test-of-a-claim': {
    label: 'A paper ball tossed in an arc into a basket, with tally marks counting the baskets',
    ink: p('M30 34 H52 L48 52 H34 Z') + p('M32 40 H50.6 M33.5 46 H49.2', 'opacity="0.6"') + p('M6 48 C10 18 30 12 40 28', 'stroke-dasharray="2 3"') + c(41, 29, 3),
    gold: ap('M6 6 V16 M11 6 V16 M16 6 V16 M21 6 V16 M3 14 L24 8'),
  },
};
export const COURSE: Record<string, IconArt> = {
  'course:minds-together': {
    label: 'A grown-up and a child side by side, sharing one thought bubble',
    ink: person(15, 22, 1.45) + person(36, 31, 1.0) + thought(33, 12, 8),
    gold: ad(33, 12, 3.2),
  },
};
