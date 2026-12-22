/**
 * Gives every slider in a lesson's interactives a spoken value.
 *
 * A screen reader announces a range input's bare number: "20" where the page shows "10 nM", because
 * the slider runs on a log scale. This copies the value the reader can see, with its unit, from the
 * slider's own label into aria-valuetext, and keeps it in step however the value changes.
 * A piece that sets aria-valuetext itself always wins: once its text differs from ours, we stop.
 */
const VALUE = '[data-out], output, em, strong, .val';

/** The visible value: the label's text from its first value element to its end, controls left out. */
function shown(label: HTMLElement): string {
  const first = label.querySelector<HTMLElement>(VALUE);
  if (!first) return '';
  const range = document.createRange();
  range.setStartBefore(first);
  range.setEnd(label, label.childNodes.length);
  const part = range.cloneContents();
  part.querySelectorAll('input, select, button, svg, [aria-hidden="true"], [class*="tick"]').forEach((e) => e.remove());
  return (part.textContent ?? '').replace(/\s+/g, ' ').trim().slice(0, 120);
}

export function initSliderVoice(root: ParentNode = document) {
  root.querySelectorAll<HTMLInputElement>('figure input[type="range"]').forEach((input) => {
    if (input.hasAttribute('aria-valuetext')) return;
    const label = input.labels?.[0];
    if (!label || !label.querySelector(VALUE)) return;
    let ours: string | null = null;
    const seen = new MutationObserver(() => say());
    function say() {
      const now = input.getAttribute('aria-valuetext');
      if (now !== ours) { seen.disconnect(); input.removeEventListener('input', later); return; } // the piece speaks for itself
      const text = shown(label!);
      if (text && text !== ours) { ours = text; input.setAttribute('aria-valuetext', text); }
    }
    const later = () => requestAnimationFrame(say);
    seen.observe(label, { childList: true, characterData: true, subtree: true });
    input.addEventListener('input', later);
    say();
  });
}
