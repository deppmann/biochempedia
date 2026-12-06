/* Safari (macOS and iOS) lets a media element start on its own only after a press has started that
   same element once. Listen often opens on the lesson's first film, so its narration player was first
   asked to play three minutes later, when the film ended, with no press: Safari refused, and the lesson
   stopped until play was pressed again (Chris, 2026-12-06: "It'll play the first movie and then require
   me to press play again"). The same held for every later film.

   unlockMedia() runs inside the press that starts Listen or "Play all films": it starts and at once
   pauses each element, which lifts Safari's rule for that element for the rest of the visit. Other
   browsers allow it anyway, and the user hears nothing. The 'play' and 'pause' events this sends are
   marked: page code that listens for a film started by hand asks isPriming(e.target) first. */

const priming = new WeakSet<EventTarget>();
const done = new WeakSet<HTMLMediaElement>();

/** True while el's unlock play and pause events are being delivered: not a press by the reader. */
export const isPriming = (el: EventTarget | null) => !!el && priming.has(el);

/** A tenth of a second of silence, for an element that has no source yet. */
export const SILENCE = (() => {
  const n = 800;
  const bytes = new Uint8Array(44 + n);
  const d = new DataView(bytes.buffer);
  const tag = (at: number, s: string) => { for (let i = 0; i < 4; i++) bytes[at + i] = s.charCodeAt(i); };
  tag(0, 'RIFF'); d.setUint32(4, 36 + n, true); tag(8, 'WAVE'); tag(12, 'fmt ');
  d.setUint32(16, 16, true); d.setUint16(20, 1, true); d.setUint16(22, 1, true);
  d.setUint32(24, 8000, true); d.setUint32(28, 8000, true); d.setUint16(32, 1, true); d.setUint16(34, 8, true);
  tag(36, 'data'); d.setUint32(40, n, true); bytes.fill(128, 44);
  let s = '';
  for (const b of bytes) s += String.fromCharCode(b);
  return `data:audio/wav;base64,${btoa(s)}`;
})();

/** Call inside a click handler. Elements already playing, or unlocked before, are left alone. */
export function unlockMedia(els: Iterable<HTMLMediaElement>) {
  for (const m of els) {
    if (done.has(m) || !m.paused) continue;
    done.add(m);
    if (!m.currentSrc && !m.getAttribute('src') && !m.querySelector('source')) m.src = SILENCE;
    priming.add(m);
    // Capture listeners on the document see the pause before this one clears the mark.
    m.addEventListener('pause', () => window.setTimeout(() => priming.delete(m), 0), { once: true });
    m.play().catch(() => { /* the pause below interrupts it: expected */ });
    m.pause();
  }
}
