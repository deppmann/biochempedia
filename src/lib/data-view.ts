/* "View my data" on /account/ (heartbeat idea, 2026-12-29): the account's own export (worker/learner.js, /export)
   written out as headings and lists, so a reader or a parent can check it without opening a JSON file. Everything
   is set as text, never as HTML: names, notes and quotes are the reader's own words. Anything technical (key ids,
   counters) stays in the download, and the page says so. */

interface Item { kind?: string; slug?: string; title?: string; section?: string; quote?: string; color?: string; note?: string; updated?: number; deleted?: boolean }
export interface Exported {
  exported?: string;
  account?: { name?: string | null; email?: string | null; googleLinked?: boolean; googleAccountId?: string | null; created?: string | null; lastActive?: string | null; role?: string | null };
  passkeys?: { created?: string | null }[];
  sessions?: { created?: string | null; expires?: string | null; signedInWith?: string | null }[];
  studyPlans?: { title?: string | null; notes?: string | null; start?: string | null; updated?: string | null }[];
  lastSynced?: string | null;
  notebook?: { items?: Record<string, Item> };
  progress?: { path?: string; last?: string; lessons?: Record<string, { v?: number; d?: number; u?: number }>; items?: Record<string, { l?: string; n?: number; c?: number }> } | null;
}

const day = (t?: string | number | null) => {
  const d = new Date(t ?? NaN);
  return Number.isNaN(d.getTime()) ? 'date not recorded' : d.toLocaleDateString(undefined, { year: 'numeric', month: 'long', day: 'numeric' });
};
const count = (n: number, one: string, many = `${one}s`) => `${n} ${n === 1 ? one : many}`;

function add<K extends keyof HTMLElementTagNameMap>(to: HTMLElement, tag: K, text = ''): HTMLElementTagNameMap[K] {
  const e = document.createElement(tag);
  if (text) e.textContent = text;
  to.append(e);
  return e;
}

export function renderData(body: HTMLElement, x: Exported, titles: Map<string, string>): void {
  body.replaceChildren();
  const nameOf = (slug: string, title?: string) => titles.get(slug) ?? title ?? slug.replace(/-/g, ' ');
  const list = (rows: string[]) => { const ul = add(body, 'ul'); for (const r of rows) add(ul, 'li', r); };
  const part = (title: string, rows: string[], none: string) => { add(body, 'h3', title); if (rows.length) list(rows); else add(body, 'p', none); };

  add(body, 'p', `As of ${day(x.exported)}. The download has the same record, plus technical details such as passkey ids and question-by-question scores.`);

  const a = x.account ?? {};
  part('Your account', [
    `Name: ${a.name || 'none'}`,
    `Email: ${a.email || 'none'}`,
    `Google account: ${a.googleLinked ? `linked${a.googleAccountId ? ` (Google’s id for it: ${a.googleAccountId})` : ''}` : 'not linked'}`,
    `Student, parent or teacher: ${a.role || 'not answered'}`,
    `Made on ${day(a.created)}`,
    `Last active on ${day(a.lastActive)}`,
    `Last synced: ${x.lastSynced ? day(x.lastSynced) : 'not yet'}`,
  ], '');

  part('Passkeys', (x.passkeys ?? []).map((p) => `Added on ${day(p.created)}`), 'None.');
  part('Where you are signed in', (x.sessions ?? []).map((s) => `Signed in on ${day(s.created)}${s.signedInWith ? ` with ${s.signedInWith === 'google' ? 'Google' : `a ${s.signedInWith}`}` : ''}, until ${day(s.expires)}`), 'Nowhere.');

  add(body, 'h3', 'Highlights and notes');
  const all = Object.values(x.notebook?.items ?? {});
  const items = all.filter((i) => !i.deleted);
  const gone = all.length - items.length;
  if (!items.length) add(body, 'p', 'None.');
  const groups = new Map<string, Item[]>();
  for (const i of items) { const k = i.slug ?? ''; if (!groups.has(k)) groups.set(k, []); groups.get(k)!.push(i); }
  for (const [slug, g] of groups) {
    add(body, 'h4', nameOf(slug, g[0].title));
    const ul = add(body, 'ul');
    for (const i of g) {
      const li = add(ul, 'li', i.kind === 'note' ? `Note on the lesson, ${day(i.updated)}: ${i.note ?? ''}` : `${i.color ?? ''} highlight, ${day(i.updated)}: “${i.quote ?? ''}”`.trim().replace(/^./, (c) => c.toUpperCase()));
      if (i.kind !== 'note' && i.note?.trim()) { add(li, 'br'); li.append(`Your note: ${i.note}`); }
    }
  }
  if (gone) add(body, 'p', `${count(gone, 'deleted item')} still in the record, so your other devices know to remove ${gone === 1 ? 'it' : 'them'}.`);

  const p = x.progress ?? {};
  const lessons = Object.entries(p.lessons ?? {}).sort((m, n) => (n[1].v ?? 0) - (m[1].v ?? 0));
  part('Lessons and practice sets you opened', lessons.map(([slug, l]) => `${slug.startsWith('mcat-') ? `MCAT practice: ${slug.slice(5).replace(/-/g, ' ')}` : nameOf(slug)}: first opened ${day(l.v)}${l.d ? `, marked done ${day(l.d)}` : ''}`), 'None.');
  const qs = Object.values(p.items ?? {});
  const tries = qs.reduce((n, q) => n + (q.n ?? 0), 0);
  part('Questions you answered', qs.length ? [`${count(qs.length, 'question')}, answered ${count(tries, 'time')} in all, ${qs.reduce((n, q) => n + (q.c ?? 0), 0)} of them right`] : [], 'None.');
  if (p.path) part('Your path', [`You chose: ${p.path.replace(/-/g, ' ')}`], '');

  part('Study plans', (x.studyPlans ?? []).map((s) => `${s.title || 'Untitled plan'}: starts ${day(s.start)}, last changed ${day(s.updated)}${s.notes ? `. Notes: ${s.notes}` : ''}`), 'None.');
}
