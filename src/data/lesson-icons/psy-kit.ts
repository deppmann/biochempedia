/* =============================================================================
   Drawing kit for the psychology card icons (2026-12-16)
   -----------------------------------------------------------------------------
   Same engraving hand as the biology icons (56 x 56 box, navy single-weight ink,
   one accent), with two differences so a psychology card reads as psychology:
   - the accent is the subject's terracotta (--psy-accent), not biology's gold;
   - LessonIcon sets each one on a faint terracotta "thought" disc.
   Motifs come from people and minds (heads in profile, eyes, hands, speech and
   thought bubbles, everyday objects), not cells and molecules. The accent marks
   the one thing the lesson is about.
   `ink` is stroked inside one <g stroke="currentColor" stroke-width="1.75">;
   `gold` (the field name the shared IconArt type uses) holds the accent
   elements, each carrying its own style from the helpers below.
   ============================================================================ */
export const AF = 'style="fill:var(--psy-accent)"';
export const AS = 'style="stroke:var(--psy-accent)" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"';
export const n1 = (v: number) => +v.toFixed(1);
/** Ink circle. */
export const c = (x: number, y: number, r: number, extra = '') => `<circle cx="${x}" cy="${y}" r="${r}" ${extra}/>`;
/** Ink path. */
export const p = (d: string, extra = '') => `<path d="${d}" ${extra}/>`;
/** Small solid ink dot (pupil, full stop). */
export const dot = (x: number, y: number, r = 2) => `<circle cx="${x}" cy="${y}" r="${r}" fill="currentColor" stroke="none" />`;
/** Accent-filled circle. */
export const ad = (x: number, y: number, r = 3) => `<circle cx="${x}" cy="${y}" r="${r}" ${AF} />`;
/** Accent-stroked path. */
export const ap = (d: string, extra = '') => `<path d="${d}" ${AS} ${extra}/>`;
/** Accent-filled path. */
export const af = (d: string) => `<path d="${d}" ${AF} />`;
/** A head in profile facing right, about 30 wide and 40 tall, top-left at (x, y). */
export const head = (x: number, y: number) =>
  p(`M${x + 8} ${y + 40} V${y + 32} C${x} ${y + 28} ${x - 2} ${y + 16} ${x + 4} ${y + 8} C${x + 10} ${y} ${x + 24} ${y - 2} ${x + 30} ${y + 8} C${x + 33} ${y + 13} ${x + 32} ${y + 17} ${x + 31} ${y + 19} L${x + 35} ${y + 25} L${x + 31} ${y + 26} V${y + 30} C${x + 31} ${y + 33} ${x + 28} ${y + 34} ${x + 24} ${y + 33} V${y + 40}`);
/** An eye, almond outline with iris, centred at (x, y), half-width w. */
export const eye = (x: number, y: number, w = 12) =>
  p(`M${x - w} ${y} Q${x} ${n1(y - w * 0.8)} ${x + w} ${y} Q${x} ${n1(y + w * 0.8)} ${x - w} ${y} Z`) + c(x, y, n1(w * 0.36));
/** A speech bubble: rounded box (x, y, w, h) with a tail at the lower left. */
export const speech = (x: number, y: number, w: number, h: number) =>
  p(`M${x + 4} ${y} H${x + w - 4} Q${x + w} ${y} ${x + w} ${y + 4} V${y + h - 4} Q${x + w} ${y + h} ${x + w - 4} ${y + h} H${x + 11} L${x + 4} ${y + h + 6} L${x + 6} ${y + h} H${x + 4} Q${x} ${y + h} ${x} ${y + h - 4} V${y + 4} Q${x} ${y} ${x + 4} ${y} Z`);
/** A thought bubble: cloud of radius r at (x, y) with two trailing dots toward the lower left. */
export const thought = (x: number, y: number, r: number) =>
  p(`M${n1(x - r)} ${y} C${n1(x - r)} ${n1(y - r * 0.9)} ${n1(x - r * 0.2)} ${n1(y - r * 1.05)} ${x} ${n1(y - r * 0.7)} C${n1(x + r * 0.4)} ${n1(y - r * 1.15)} ${n1(x + r * 1.1)} ${n1(y - r * 0.6)} ${n1(x + r)} ${y} C${n1(x + r * 1.15)} ${n1(y + r * 0.7)} ${n1(x + r * 0.3)} ${n1(y + r * 0.95)} ${x} ${n1(y + r * 0.7)} C${n1(x - r * 0.5)} ${n1(y + r * 1.0)} ${n1(x - r * 1.1)} ${n1(y + r * 0.6)} ${n1(x - r)} ${y} Z`) +
  c(n1(x - r * 1.05), n1(y + r * 1.05), n1(Math.max(1.6, r * 0.16))) + c(n1(x - r * 1.45), n1(y + r * 1.45), n1(Math.max(1.1, r * 0.1)));
/** A person as a simple figure: head circle + rounded shoulders, centred at x, head top at y, scale s (1 = 14 wide). */
export const person = (x: number, y: number, s = 1) =>
  c(x, n1(y + 4 * s), n1(4 * s)) + p(`M${n1(x - 7 * s)} ${n1(y + 20 * s)} C${n1(x - 7 * s)} ${n1(y + 11 * s)} ${n1(x + 7 * s)} ${n1(y + 11 * s)} ${n1(x + 7 * s)} ${n1(y + 20 * s)}`);
