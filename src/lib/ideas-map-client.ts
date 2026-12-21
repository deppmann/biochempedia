/* The map's one script (/ideas/map/). Everything on the page is plain HTML and works without it; this adds:
   - "You are here": the lesson in ?at=<slug> (a link from a lesson), else the last lesson opened on this
     device (biochempedia:progress:v1 `last`, read only, never written). Hex moves onto that lesson's course,
     and one line says what is one level simpler, one level deeper, beside it in the other subject, and the
     lesson's own "Also seen as" line. The lesson's title and course come from /ideas/lessons.json.
   - ?idea=<id> opens that idea and scrolls to it.
   - a box that narrows the list of ideas by a word in their names.
   Nothing is stored and nothing is sent anywhere. */

type Row = [slug: string, title: string, rank: number, sol: string[], unit: string, course?: string];

const qs = new URLSearchParams(location.search);

function el<K extends keyof HTMLElementTagNameMap>(tag: K, text?: string, attrs: Record<string, string> = {}) {
  const e = document.createElement(tag);
  if (text) e.textContent = text;
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  return e;
}

function openIdea() {
  const id = qs.get('idea');
  if (!id) return;
  const d = document.getElementById(`idea-${id}`);
  if (d instanceof HTMLDetailsElement) {
    d.open = true;
    d.scrollIntoView({ block: 'start' });
    d.querySelector('summary')?.focus({ preventScroll: true });
  } else {
    const box = document.querySelector<HTMLElement>('[data-map-none]');
    if (box) {
      box.textContent = 'That idea is taught in one subject so far, so it is not on this map. ';
      box.append(el('a', 'See every level of it', { href: `/ideas/${encodeURIComponent(id)}/` }), '.');
      box.hidden = false;
    }
  }
}

function filter() {
  const wrap = document.querySelector<HTMLElement>('[data-map-filter]');
  const input = wrap?.querySelector('input');
  const items = [...document.querySelectorAll<HTMLElement>('[data-map-idea-name]')];
  const count = document.querySelector<HTMLElement>('[data-map-filter-n]');
  const none = document.querySelector<HTMLElement>('[data-map-none]');
  if (!wrap || !input || !items.length) return;
  wrap.hidden = false;
  input.addEventListener('input', () => {
    const q = input.value.trim().toLowerCase();
    let shown = 0;
    for (const li of items) {
      const hit = !q || (li.dataset.mapIdeaName ?? '').includes(q);
      li.hidden = !hit;
      if (hit) shown++;
    }
    if (count) count.textContent = q ? `${shown} of ${items.length}` : '';
    if (none && !qs.get('idea')) none.hidden = !(q && shown === 0);
  });
}

function lastLesson(): string | null {
  try {
    return (JSON.parse(localStorage.getItem('biochempedia:progress:v1') ?? 'null')?.last as string | undefined) ?? null;
  } catch {
    return null; // storage blocked or empty: nothing to mark
  }
}

async function here() {
  const fromLink = qs.get('at');
  const slug = fromLink ?? lastLesson();
  const line = document.querySelector<HTMLElement>('[data-map-here]');
  if (!slug || !line || !/^[a-z0-9-]+$/.test(slug)) return;
  let rows: Row[] = [];
  try {
    rows = ((await (await fetch('/ideas/lessons.json')).json()) as { lessons: Row[] }).lessons;
  } catch {
    return;
  }
  const row = rows.find((r) => r[0] === slug);
  const course = row?.[5];
  const pill = course ? document.querySelector<HTMLAnchorElement>(`[data-map-course="${course}"]`) : null;
  if (!row || !pill) return;

  // Hex steps onto the course.
  const hex = document.querySelector<HTMLElement>('[data-map-hex]');
  const cell = pill.closest<HTMLElement>('.im-cell');
  if (hex && cell) {
    cell.classList.add('im-is-here');
    pill.parentElement?.prepend(hex);
    document.querySelector('[data-map-foot]')?.classList.add('im-foot-left');
  }
  pill.setAttribute('aria-current', 'location');
  pill.classList.add('im-here-pill');
  const you = pill.querySelector<HTMLElement>('.im-you');
  if (you) you.hidden = false;

  // What is next door, read from the ladders and the links already on the page.
  const subject = pill.dataset.mapSubject ?? '';
  const rowEl = pill.closest<HTMLElement>('.im-row');
  const levelOf = (r: HTMLElement | null) => (r?.querySelector(`[data-map-cell$="|${subject}"] .im-alt`)?.textContent ?? r?.querySelector('.im-level')?.textContent ?? '').trim();
  const allRows = [...document.querySelectorAll<HTMLElement>('.im-row')];
  const i = rowEl ? allRows.indexOf(rowEl) : -1;
  const coursesIn = (r: HTMLElement | undefined, subj: string) => (r ? [...r.querySelectorAll<HTMLAnchorElement>(`[data-map-subject="${subj}"]`)] : []);
  // Rows run deepest first, so "deeper" is up the list and "simpler" is down it; skip levels this subject has not built.
  const step = (dir: 1 | -1) => {
    for (let k = i + dir; k >= 0 && k < allRows.length; k += dir) {
      const cs = coursesIn(allRows[k], subject);
      if (cs.length) return cs;
    }
    return [];
  };
  const links = (cs: HTMLAnchorElement[]) => {
    const out: (string | Node)[] = [];
    cs.forEach((c, n) => {
      if (n) out.push(n === cs.length - 1 ? ' or ' : ', ');
      out.push(el('a', c.querySelector('.im-course-t')?.textContent ?? '', { href: c.getAttribute('href') ?? '#' }));
    });
    return out;
  };

  line.replaceChildren();
  const lead = el('b', fromLink ? 'You are here: ' : 'Where you left off: ');
  line.append(lead, el('a', row[1], { href: `/lessons/${slug}/` }), ', in ', el('a', pill.querySelector('.im-course-t')?.textContent ?? '', { href: pill.getAttribute('href') ?? '#' }), ` (${levelOf(rowEl).toLowerCase()}). Hex is standing on it below.`);
  const simpler = step(1);
  const deeper = step(-1);
  if (simpler.length) line.append(' One level simpler: ', ...links(simpler), '.');
  if (deeper.length) line.append(' One level deeper: ', ...links(deeper), '.');
  else line.append(' Nothing deeper in this subject yet.');
  const others = [...new Set([...(rowEl?.querySelectorAll<HTMLElement>('[data-map-subject]') ?? [])].map((x) => x.dataset.mapSubject ?? ''))].filter((s) => s && s !== subject);
  for (const s of others) {
    const cs = coursesIn(rowEl ?? undefined, s);
    const name = rowEl?.querySelector(`[data-map-cell$="|${s}"] .im-chip`)?.textContent ?? s;
    if (cs.length) line.append(` The same level in ${name.toLowerCase()}: `, ...links(cs), '.');
  }
  // "Also seen as": the same sentence the lesson page prints under its hop line (alsoSeenLine in hop-words.mjs),
  // from the same checked links (src/data/cross-links.json), loaded only when the page knows the lesson.
  const [{ alsoSeenLine }, cross] = await Promise.all([import('./hop-words.mjs'), import('../data/cross-links.json')]);
  const bySlug = new Map(rows.map((r) => [r[0], r]));
  const pillOf = (c?: string) => (c ? document.querySelector<HTMLElement>(`[data-map-course="${c}"]`) : null);
  const lessonOf = (s: string) => {
    const r = bySlug.get(s);
    const p = pillOf(r?.[5]);
    return r && p ? { title: r[1], rank: r[2], lane: p.dataset.mapLane ?? '', subject: p.dataset.mapSubject } : undefined;
  };
  const crossOut = (cross.default ?? cross).lessons as Record<string, { kind: 'same' | 'near'; to: string; name?: string }[]>;
  const segs = alsoSeenLine(crossOut[slug], { rank: row[2], lane: pill.dataset.mapLane ?? '' }, lessonOf, (to: string) => `/lessons/${to}/`) as { t: string; href?: string }[] | null;
  if (segs) {
    line.append(' ');
    for (const sg of segs) line.append(sg.href ? el('a', sg.t, { href: sg.href }) : sg.t);
  }
  // The pairs that name this lesson, under "Where the subjects meet", are opened and marked.
  for (const li of document.querySelectorAll<HTMLElement>('[data-map-link]')) {
    if (!(li.dataset.mapLink ?? '').split(' ').includes(slug)) continue;
    li.closest('details')?.setAttribute('open', '');
    li.classList.add('im-link-here');
  }
  line.hidden = false;
}

export function mapStart() {
  filter();
  openIdea();
  void here();
}
