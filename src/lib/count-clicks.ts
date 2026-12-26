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
  ['.fr .subj-opt input, .fr .hh-next', 'Home: change subject or idea'],
  ['.fr .hh-rung', 'Home: ladder level'],
  ['.fr .hh-poster', 'Home: ladder film'],
  ['.fr .hh a', 'Home: ladder lesson'],
  ['.home-resume a', 'Home: welcome back'],
  ['.fr .hg a', 'Home: what brings you here'],
  ['.fr .hf a', 'Home: film row'],
  ['.fr .sm a, .fr .sm summary', 'Home: subject map'],
  ['.fr .shc a, .fr .shc button', 'Home: Side Hop'],
  ['.fr #wip a', 'Home: how it is made'],
  // The header, on every page
  ['.sj-panel a', 'Header: a subject'],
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
