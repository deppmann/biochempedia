/* The front door's script. Two small jobs, and the page is complete without either:
   1. old #tier-* links go to the catalog;
   2. "Welcome back": what this visitor was doing, from this device's own records. */
import { load, dueNow, onChange, lastLessonAt } from '../../lib/progress';
import { loadFilms, keepWatching, isWatched, onFilmsChange, resumeHref } from '../../lib/film-progress';
import { PATHS } from '../../data/paths';

// ---------------------------------------------------------------- 1. old anchors

/* The old homepage had #tier-* anchors. The catalog moved to /courses/, so send those hashes to
   the matching band there. */
const OLD_TIERS: Record<string, string> = {
  'tier-families': 'stage-ages-5-10',
  'tier-highschool': 'stage-grade-7',
  'tier-foundation': 'stage-starting-college',
  'tier-core': 'stage-college-core',
  'tier-elective': 'stage-college-further',
  'tier-advanced': 'research',
};
const oldTier = OLD_TIERS[location.hash.slice(1)];
if (oldTier) location.replace(`/courses/#${oldTier}`);

// ---------------------------------------------------------------- 2. welcome back

/* The last lesson, an unfinished film or play-in-order queue, the review page and the chosen path,
   all from this device. Hidden on a first visit, without JavaScript, or with storage blocked. It says
   what the visitor was doing and never how much is left or due: those counts stay on /progress/ and
   /review/, the pages a person opens to see them. */
const box = document.querySelector<HTMLElement>('[data-resume]');
const text = document.querySelector<HTMLElement>('[data-resume-text]');
type Item = { at: number; label: string; href: string; meta?: string };
/* The newest unfinished film: a film stopped part-way, or a course's play-in-order queue. */
function filmItem(): Item | null {
  const r = loadFilms();
  const part = keepWatching(r);
  const q = Object.entries(r.q)
    .filter(([, x]) => x.title && !(isWatched(r, x.f) && x.t < 5))
    .sort((a, b) => b[1].at - a[1].at)[0];
  if (q && (!part || q[1].at >= part.at)) {
    const [course, x] = q;
    return { at: x.at, label: `Keep watching: ${x.title}`, href: `/films/play/${encodeURIComponent(course)}/`, meta: x.courseTitle ? `${x.courseTitle}, films in order` : 'films in order' };
  }
  if (!part) return null;
  return { at: part.at, label: `Keep watching: ${part.title}`, href: resumeHref(part), meta: part.course };
}
function draw() {
  if (!box || !text) return;
  const p = load();
  const due = dueNow(p).length;
  const path = PATHS.find((x) => x.id === p.path);
  const film = filmItem();
  text.textContent = '';
  if (!p.last && !path && !due && !film) { box.hidden = true; return; }
  box.hidden = false;
  let links = 0;
  const add = (it: Omit<Item, 'at'>) => {
    const a = document.createElement('a');
    a.href = it.href; a.textContent = it.label;
    if (links++) text.append(' · ');
    text.append(a);
    if (it.meta) text.append(Object.assign(document.createElement('span'), { className: 'home-resume-meta', textContent: ` (${it.meta})` }));
  };
  text.append('Welcome back. ');
  const recent: Item[] = [];
  if (p.last) recent.push({ at: lastLessonAt(p), label: 'Continue your last lesson', href: `/lessons/${p.last}/` });
  if (film) recent.push(film);
  recent.sort((a, b) => b.at - a.at).forEach(add);
  if (due) add({ label: 'Your review questions', href: '/review/' });
  if (path) add({ label: `Your path: ${path.label}`, href: `/paths/${path.id}/` });
}
onChange(draw);
onFilmsChange(draw);
