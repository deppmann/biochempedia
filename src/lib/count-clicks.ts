/* Which parts of the homepage and the film pages people press (2026-12-23). Plausible counted page visits
   only, so nobody could say whether anyone uses the search box, the ladder or "Continue in the lesson".

   What is sent: the name in the list below, to Plausible, which adds the page's address as it does for a
   visit. Never what was typed, never which lesson was chosen, no cookie, nothing about the reader. Nothing
   is sent where the page carries no Plausible script (astro dev, /admin/). The privacy pages say this;
   change them with this file. A name shows in Plausible once it is added there as a goal, spelled the same.

   First match wins, so a narrower place comes before the wider one that holds it. */
const PLACES: [selector: string, name: string][] = [
  ['.new-here a', 'New here: look around'],
  // Film pages (/watch/)
  ['[data-count="film-lesson"]', 'Film: continue in the lesson'],
  ['[data-count="film-level"]', 'Film: another level'],
  ['.th-chap a', 'Film: next or previous film'],
  ['.th-next a', 'Film: where next, after the end'],
  ['.th-hops a', 'Film: other levels and next door'],
  // The homepage
  ['.home-zone .subj-opt input, .home-zone [data-hh-pick]', 'Home: change subject or idea'],
  ['.home-zone .hh-poster', 'Home: ladder film'],
  ['.home-zone .hh a', 'Home: ladder lesson'],
  ['.home-zone .shc a, .home-zone .shc button', 'Home: Side Hop'],
  ['.home-resume a', 'Home: welcome back'],
  ['.home-roles input', 'Home: student, parent or teacher'],
  ['.home #students .home-levels a', 'Home: course by level'],
  ['.home #students a', 'Home: student link'],
  ['.home #parents a', 'Home: parent link'],
  ['.home #teachers a', 'Home: teacher link'],
  ['.home-subjects a', 'Home: what is here'],
];

/** The name to count for a press on this element, or null. */
export function placeOf(el: Element): string | null {
  for (const [selector, name] of PLACES) if (el.closest(selector)) return name;
  return null;
}

export function countClicks(): void {
  const send = (name: string) => {
    try { (window as unknown as { plausible?: (event: string) => void }).plausible?.(name); } catch { /* counting never gets in the way */ }
  };
  document.addEventListener('click', (e) => {
    // Only a person's own press, and only on something that does something.
    const el = e.isTrusted && e.target instanceof Element ? e.target.closest('a[href], button, input') : null;
    const name = el && placeOf(el);
    if (name) send(name);
  }, { capture: true });
  // The search box on the homepage: that it was used, never the words.
  document.addEventListener('submit', (e) => {
    if (e.target instanceof Element && e.target.closest('.home-search')) send('Home: search');
  }, { capture: true });
}
