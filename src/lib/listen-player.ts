/* The "Play the lesson" player's workings, moved out of src/components/ListenPlayer.astro (2026-12-12) so
   the lesson playlist (/playlist/, src/pages/playlist/index.astro) can run the same player on one lesson
   after another without leaving the page. ListenPlayer.astro's header says what the player does; this
   file is that script, unchanged in behaviour on a lesson page, with five additions for the playlist:

     - the lesson can be given directly (slug, clips, the prose column, where to look for films and Side
       Hop cards) instead of being read from the lesson page;
     - one <audio> element can be handed in and reused, so a phone that let it play once keeps letting it
       play in the next lesson (iOS refuses sound that starts without a press on a new element);
     - onFinish, onBlocked and onChange tell the page when the lesson ends, when the browser refused to
       start something by itself, and when what is playing changes;
     - destroy() takes every listener off again, so the next lesson's player can take over the bar;
     - it returns a few controls (start, pause, resume, next, prev) for the page and the Media Session.

   Every switch is still saved on this device under the same keys, so the playlist's lessons all start
   with the switches the listener last chose. */
import { withoutCitations } from './citations.mjs';
import { unlockMedia, isPriming } from './media-unlock';
const RATE_KEY = 'biochempedia:listen:rate';
const KEYS = {
  say: 'biochempedia:listen:narration',
  film: 'biochempedia:listen:film-stops',   // the old "Play films while listening" switch, kept so a choice carries over
  hop: 'biochempedia:listen:side-hops',
  theater: 'biochempedia:listen:theater',
  deeper: 'biochempedia:listen:deeper',
  cite: 'biochempedia:listen:citations',
} as const;
/* Off unless the listener turns them on (Chris, 2026-12-03): the "Going deeper" section and spoken citations. */
const OFF_BY_DEFAULT: Chip[] = ['deeper', 'cite'];
type Chip = keyof typeof KEYS;
type Kind = 'say' | 'film' | 'hop';
const WPM = 131;   // the Kokoro recordings' pace at 1×, measured on the Side Hops' clips (2026-12-03)

export interface ListenOptions {
  /** The bar ([data-listen-player]) and the full-window stage ([data-lp-theater]). */
  player: HTMLElement;
  theaterEl: HTMLElement;
  /** The lesson's reading column. */
  prose: HTMLElement;
  /** The launch row on a lesson page ([data-listen-root]): its button, its note and its data. */
  root?: HTMLElement | null;
  /** The lesson and its recorded clips; read from root when not given. */
  slug?: string;
  clips?: string[];
  /** Where the lesson's films and Side Hop cards are (default: the whole page). */
  scope?: ParentNode;
  /** One audio element reused from lesson to lesson (default: a new one). */
  audio?: HTMLAudioElement;
  /** The lesson has played to its end. */
  onFinish?: () => void;
  /** The browser would not start the next part by itself: a press is needed. */
  onBlocked?: () => void;
  /** Playing or paused, or a new part. */
  onChange?: (s: ListenState) => void;
  /** The close button and Escape pause instead of closing the bar (the playlist keeps its bar). */
  noClose?: boolean;
}

export interface ListenState { playing: boolean; idx: number; kind: Kind | null; label: string }

export interface ListenControls {
  /** From item `from`. `unlock: false` when not inside a press: a refused unlock would spoil a later one. */
  start: (from?: number, o?: { unlock?: boolean }) => void;
  pause: () => void;
  resume: () => void;
  next: () => void;
  prev: () => void;
  playing: () => boolean;
  /** Every element this player plays: for unlocking them inside a press. */
  media: () => HTMLMediaElement[];
  /** The film playing now, if the current part is a film. */
  currentVideo: () => HTMLVideoElement | null;
  destroy: () => void;
}

/** The lesson page: set the player up from what the page holds. */
export function initLessonPage(): ListenControls | null {
  const root = document.querySelector<HTMLElement>('[data-listen-root]');
  if (!root?.dataset.slug) return null;   // the playlist page's own row: no lesson of its own
  const player = document.querySelector<HTMLElement>('[data-listen-player]');
  const theaterEl = document.querySelector<HTMLElement>('[data-lp-theater]');
  const prose = document.querySelector<HTMLElement>('.prose-col[data-lesson-title]');
  return root && player && theaterEl && prose ? initListen({ root, player, theaterEl, prose }) : null;
}

export function initListen(opts: ListenOptions): ListenControls | null {
  const { player, theaterEl, prose } = opts;
  const root = opts.root ?? null;
  const scope: ParentNode = opts.scope ?? document;
  const ac = new AbortController();
  const signal = ac.signal;
  const timers: number[] = [];
  const slug = opts.slug ?? root?.dataset.slug ?? '';
  const clips = new Set(opts.clips ?? (root?.dataset.clips || '').split(' ').filter(Boolean));
  const BOX = 'blockquote, aside:not([data-sh-card]), [data-listen-skip], .eqc, .design-answer, details';
  const paras = Array.from(prose.querySelectorAll<HTMLElement>('[data-say]'))
    .filter((el) => /^[0-9a-f]{12}$/.test(el.dataset.say || '') && !el.closest(BOX) && clips.has(el.dataset.say || ''));
  // Side Hop cards are moved into place by LessonTime after this runs, so they are looked up at each build.
  const cardsNow = () => Array.from(scope.querySelectorAll<HTMLElement>('.prose-col [data-sh-audio], [data-sh-cards] [data-sh-audio]'));
  const videos = Array.from(scope.querySelectorAll<HTMLVideoElement>('video[data-listen-film]'));
  if (!paras.length && !scope.querySelector('[data-sh-audio]') && !videos.length) return null;

  const $ = (k: string) => player.querySelector<HTMLElement>(`[data-lp="${k}"]`)!;
  const th = (k: string) => theaterEl.querySelector<HTMLElement>(`[data-th="${k}"]`)!;
  const toggleBtn = $('toggle'), kindEl = $('kind'), titleEl = $('title'), leftEl = $('left'), strip = $('strip'), liveEl = $('live');
  const speedSel = $('speed') as HTMLSelectElement;
  const note = root?.querySelector<HTMLElement>('[data-listen-note]') ?? document.createElement('span');
  const reduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const follows = (a: Node, b: Node) => !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
  const words = (s: string) => (s.match(/[A-Za-z0-9][A-Za-z0-9'’-]*/g) ?? []).length;
  const clock = (s: number) => `${Math.floor(s / 60)}:${String(Math.round(s) % 60).padStart(2, '0')}`;

  // ---- settings ----------------------------------------------------------------------------------
  const on: Record<Chip, boolean> = { say: true, film: true, hop: true, theater: true, deeper: false, cite: false };
  try {
    for (const k of Object.keys(KEYS) as Chip[]) {
      const v = localStorage.getItem(KEYS[k]);
      on[k] = OFF_BY_DEFAULT.includes(k) ? v === '1' : v !== '0';
    }
  } catch { /* storage blocked: the defaults */ }
  let rate = 1;
  try { const r = Number(localStorage.getItem(RATE_KEY)); if (r >= 0.75 && r <= 2) rate = r; } catch { /* storage blocked */ }
  speedSel.value = String(rate);
  // "Going deeper": the optional section at the end of most lessons (the time box counts it apart).
  const deeperH = Array.from(prose.querySelectorAll<HTMLElement>('h2')).find((h) => h.id === 'going-deeper' || /^going deeper$/i.test((h.textContent || '').trim()));
  const deeperEnd = deeperH ? Array.from(prose.querySelectorAll<HTMLElement>('h2')).find((h) => follows(deeperH, h)) : undefined;
  const inDeeper = (el: HTMLElement) => !!deeperH && follows(deeperH, el) && (!deeperEnd || follows(el, deeperEnd));
  const has: Record<Chip, boolean> = {
    say: paras.length > 0, film: videos.length > 0, hop: !!scope.querySelector('[data-sh-audio]'), theater: videos.length > 0,
    deeper: !!deeperH, cite: paras.some((el) => el.dataset.sayQuiet),
  };

  // ---- the playlist ---------------------------------------------------------------------------------
  interface Item {
    kind: Kind; el: HTMLElement; sec: number; url?: string; video?: HTMLVideoElement; label: string; section: string;
    /** In "Going deeper". */
    extra?: boolean;
    /** The paragraph without its citations: its clip and length, or nothing left to say. */
    quiet?: { url?: string; sec: number; none?: boolean };
  }
  let items: Item[] = [];
  let idx = -1;
  const explainerOf = (v: HTMLVideoElement) => v.closest<HTMLElement>('#explainer');
  const anchorOf = (v: HTMLVideoElement) => explainerOf(v) || v.closest<HTMLElement>('figure') || v;
  const visible = (el: HTMLElement) => el.getClientRects().length > 0 && !el.closest('[hidden], details:not([open])');
  // The opening film sits in a closed <details>: it counts while its row shows.
  const filmShown = (v: HTMLVideoElement) => { const ex = explainerOf(v); return ex ? ex.getClientRects().length > 0 && !ex.closest('[hidden]') : visible(anchorOf(v)) || v.parentElement?.dataset.th === 'stage'; };
  const sectionOf = (el: HTMLElement) => {
    let h = '';
    prose.querySelectorAll('h2').forEach((h2) => { if (follows(h2, el)) h = (h2.textContent || '').trim(); });
    return h;
  };
  const build = () => {
    const out: Item[] = [];
    for (const el of paras) {
      if (!visible(el)) continue;
      const q = el.dataset.sayQuiet;
      const quiet = !q ? undefined
        : q === 'none' ? { none: true, sec: 0 }
        : { url: clips.has(q) ? `/listen/${slug}/${q}.mp3` : undefined, sec: words(withoutCitations(el.textContent || '')) / WPM * 60 + 0.35 };
      out.push({ kind: 'say', el, url: `/listen/${slug}/${el.dataset.say}.mp3`, sec: words(el.textContent || '') / WPM * 60 + 0.35, label: '', section: '', quiet });
    }
    for (const el of new Set(cardsNow())) if (visible(el)) out.push({ kind: 'hop', el, url: el.dataset.shAudio, sec: Number(el.dataset.shSec) || words(el.textContent || '') / WPM * 60, label: el.querySelector('.sh-title')?.textContent?.trim() || 'Side Hop', section: '' });
    for (const v of videos) if (filmShown(v)) out.push({ kind: 'film', el: anchorOf(v), video: v, sec: Number(v.dataset.listenFilmSec) || v.duration || 0, label: v.dataset.listenFilm || 'Film', section: '' });
    out.sort((a, b) => (a.el === b.el ? 0 : follows(a.el, b.el) ? -1 : 1));
    for (const it of out) { it.section = it.kind === 'say' ? sectionOf(it.el) : ''; it.extra = inDeeper(it.el); }
    const keep = idx >= 0 ? items[idx] : undefined;
    items = out;
    idx = keep ? items.indexOf(keep) : -1;
  };
  // Citations off: a paragraph plays its citation-free clip when there is one (else the full clip), and a
  // paragraph that is nothing but citations is skipped.
  const plain = (it: Item) => it.kind === 'say' && !on.cite && !!it.quiet;
  const included = (it?: Item) => !!it && on[it.kind] && (!it.extra || on.deeper) && !(plain(it) && it.quiet!.none);
  const urlOf = (it: Item) => (plain(it) && it.quiet!.url) || it.url;
  const seconds = (it: Item) => (it.kind === 'film' ? it.sec : plain(it) && it.quiet!.url ? it.quiet!.sec : it.sec) / rate;

  // ---- time left and the strip ------------------------------------------------------------------------
  const audio = opts.audio ?? new Audio();
  audio.preload = 'auto';
  const prefetch = new Audio();
  prefetch.preload = 'auto';
  const leftOfCurrent = () => {
    const it = items[idx];
    if (!it) return 0;
    if (it.kind === 'film' && it.video) return Math.max(0, (it.video.duration || it.sec) - it.video.currentTime) / rate;
    if (audio.src && audio.duration) return Math.max(0, (audio.duration - audio.currentTime) / rate);
    return seconds(it);
  };
  const timeLeft = () => items.reduce((t, it, i) => t + (i > idx && included(it) ? seconds(it) : 0), 0) + (idx >= 0 ? leftOfCurrent() : 0);
  const minutesWords = (s: number) => (s < 60 ? 'under a minute' : `about ${Math.round(s / 60)} min`);
  // "about 17 min left"; on a phone the words around the figure fold away (CSS), leaving "17 min".
  const sayLeft = () => {
    const s = timeLeft();
    const bits: [string, string][] = s < 60 ? [['', 'under a minute']] : [['bp-lp-soft', 'about '], ['', `${Math.round(s / 60)} min`]];
    if (idx >= 0 || playing) bits.push(['bp-lp-soft', ' left']);
    leftEl.replaceChildren(...bits.map(([c, t]) => { const e = document.createElement('span'); if (c) e.className = c; e.textContent = t; return e; }));
    leftEl.setAttribute('aria-label', `${minutesWords(s)}${idx >= 0 || playing ? ' left' : ''}`);
  };
  const countOf = (k: Kind) => items.filter((it) => it.kind === k && included(it)).length;
  // Says the same thing as the note the page is built with (src/lib/listen-length.ts, lengthSentence), kept
  // true to the switches and to what is on the page now.
  const sayLaunch = () => {
    if (idx < 0) build();   // the page may have moved cards or folded parts since
    const total = items.reduce((t, it) => t + (included(it) ? seconds(it) : 0), 0);
    const voice = on.say && has.say;
    const extras = [on.film && countOf('film') > 0 && 'films', on.hop && countOf('hop') > 0 && 'Side Hops'].filter(Boolean).join(' and ');
    const time = minutesWords(total);
    const len = !total ? '' : voice ? (extras ? `${time} with ${extras}` : `${time}, read aloud`) : `${time} of ${extras}`;
    note.textContent = `Press play and watch or listen, start to finish.${len ? ` ${len[0].toUpperCase()}${len.slice(1)}.` : ''}`;
  };
  const drawStrip = () => {
    strip.replaceChildren();
    items.forEach((it, i) => {
      if (!included(it)) return;
      const s = document.createElement('span');
      s.className = `bp-seg bp-${it.kind}${i === idx ? ' is-now' : ''}${i < idx ? ' is-done' : ''}`;
      s.style.flexGrow = String(Math.max(2, seconds(it)));
      s.title = it.kind === 'film' ? `Film: ${it.label}` : it.kind === 'hop' ? `Side Hop: ${it.label}` : it.section || 'Narration';
      s.addEventListener('click', () => playAt(i, false));
      strip.appendChild(s);
    });
  };
  const refresh = () => { drawStrip(); sayLeft(); sayLaunch(); };

  // ---- display -------------------------------------------------------------------------------------
  let playing = false;
  const tell = () => { const it = items[idx]; opts.onChange?.({ playing, idx, kind: it?.kind ?? null, label: !it ? '' : it.kind === 'say' ? it.section || lessonTitle : it.label }); };
  // A lesson page names itself as it always did (the page title); the playlist page has another title.
  const lessonTitle = root ? document.title.split(' — ')[0] : prose.dataset.lessonTitle || document.title.split(' — ')[0];
  const setPlaying = (p: boolean) => {
    playing = p;
    player.classList.toggle('is-playing', p);
    toggleBtn.setAttribute('aria-label', p ? 'Pause' : 'Play');
    toggleBtn.title = p ? 'Pause' : 'Play';
    sayLeft();
    tell();
  };
  const setNow = (kind: string, title: string) => { kindEl.textContent = kind; titleEl.textContent = title; };
  const showItem = () => {
    const it = items[idx];
    if (!it) return;
    window.setTimeout(drawPos, 0);
    const n = items.filter((x, i) => x.kind === 'say' && included(x) && i <= idx).length;
    if (it.kind === 'say') setNow(`Narration · ${n} of ${countOf('say')}`, it.section || lessonTitle);
    else if (it.kind === 'hop') setNow('Side Hop', it.label);
    else setNow(`Film · ${clock(it.sec)}`, it.label);
    strip.querySelectorAll('.bp-seg').forEach((s) => s.classList.remove('is-now'));
    drawStrip();
    tell();
  };
  const mark = (el: HTMLElement | null) => {
    prose.querySelectorAll('.bp-reading').forEach((e) => e.classList.remove('bp-reading'));
    if (!el) return;
    el.classList.add('bp-reading');
    const r = el.getBoundingClientRect();
    const bottomLimit = window.innerHeight - player.offsetHeight - 24;
    if (r.top < 72 || r.bottom > bottomLimit) el.scrollIntoView({ block: 'center', behavior: reduced() ? 'auto' : 'smooth' });
  };
  const announce = (msg: string) => { liveEl.textContent = ''; window.setTimeout(() => { liveEl.textContent = msg; }, 50); };

  // ---- the full-window stage -----------------------------------------------------------------------
  const stage = th('stage'), box = th('box');
  let inStage: { video: HTMLVideoElement; holder: HTMLElement } | null = null;
  const theaterOpen = () => !!inStage;
  const grow = (v: HTMLVideoElement) => {
    if (inStage) return;
    const from = v.getBoundingClientRect();
    const holder = document.createElement('div');
    holder.className = 'bp-th-holder';
    holder.style.aspectRatio = '16 / 9';
    holder.setAttribute('aria-hidden', 'true');
    v.before(holder);
    inStage = { video: v, holder };
    th('title').textContent = v.dataset.listenFilm || '';
    stage.appendChild(v);   // a move inside one task does not pause the film
    theaterEl.hidden = false;
    document.body.classList.add('bp-theater-on');
    if (!reduced() && from.width > 0) {
      const to = stage.getBoundingClientRect();
      stage.animate([{ transform: `translate(${from.left - to.left}px, ${from.top - to.top}px) scale(${from.width / to.width}, ${from.height / to.height})`, borderRadius: '10px' }, { transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.2,.75,.2,1)' });
      th('shade').animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320, easing: 'ease-out' });
      box.querySelector('.bp-th-head')?.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: 220, fill: 'backwards' });
    }
  };
  const shrink = (instant = false) => {
    if (!inStage) return Promise.resolve();
    const { video, holder } = inStage;
    inStage = null;
    const done = () => {
      holder.replaceWith(video);
      theaterEl.hidden = true;
      document.body.classList.remove('bp-theater-on');
    };
    if (instant || reduced() || holder.getClientRects().length === 0) { done(); return Promise.resolve(); }
    const from = stage.getBoundingClientRect();
    const to = holder.getBoundingClientRect();
    const a = stage.animate([{ transform: 'none' }, { transform: `translate(${to.left - from.left}px, ${to.top - from.top}px) scale(${to.width / from.width}, ${to.height / from.height})` }], { duration: 380, easing: 'cubic-bezier(.4,0,.2,1)', fill: 'forwards' });
    th('shade').animate([{ opacity: 1 }, { opacity: 0 }], { duration: 380, fill: 'forwards' });
    return a.finished.catch(() => undefined).then(() => { done(); a.cancel(); th('shade').getAnimations().forEach((x) => x.cancel()); });
  };

  // ---- playback ---------------------------------------------------------------------------------------
  let gen = 0;               // bumps on every stop, so late callbacks are ignored
  let byUs = false;          // a pause or play the playlist itself made
  let nextTimer = 0;
  const watched = new Set<HTMLVideoElement>();
  const silence = () => {
    gen += 1;
    window.clearTimeout(nextTimer);
    audio.onended = audio.onerror = null;
    audio.pause();
    const it = items[idx];
    if (it?.video && !it.video.paused) { byUs = true; it.video.pause(); byUs = false; }
  };
  const nextIncluded = (i: number, step = 1) => { while (i >= 0 && i < items.length && !included(items[i])) i += step; return i; };
  const finish = () => {
    idx = -1;
    mark(null);
    shrink();
    setPlaying(false);
    setNow('Finished', 'Press play to start again.');
    announce('Finished the lesson.');
    drawStrip();
    opts.onFinish?.();
  };
  const playAt = (i: number, auto = true) => {
    silence();
    i = nextIncluded(Math.max(0, i));
    // Skip a film already watched to the end this visit, when the playlist arrives at it by itself.
    while (auto && items[i]?.kind === 'film' && watched.has(items[i].video!)) i = nextIncluded(i + 1);
    if (i >= items.length) { finish(); return; }
    idx = i;
    const it = items[i], g = gen;
    showItem();
    const upcoming = items[nextIncluded(i + 1)];
    if (upcoming?.url) prefetch.src = urlOf(upcoming)!;
    if (it.kind === 'film') { if (theaterOpen() && inStage!.video !== it.video) shrink(true); playFilm(it, g); return; }
    if (theaterOpen()) shrink();
    mark(it.el);
    setPlaying(true);
    audio.src = urlOf(it)!;
    audio.playbackRate = rate;
    audio.onended = () => { if (g === gen) playAt(i + 1); };
    audio.onerror = () => { if (g === gen) playAt(i + 1); };   // a missing clip is skipped
    audio.play().catch((err) => {
      if (g !== gen || !playing) return;
      if (err && err.name === 'NotAllowedError') { setPlaying(false); setNow('Paused', 'Press play to listen.'); opts.onBlocked?.(); }
      else playAt(i + 1);
    });
  };
  const playFilm = (it: Item, g: number) => {
    const v = it.video!;
    mark(null);
    if (on.theater) grow(v);
    else {
      const row = v.closest('details');
      if (row && !row.open) row.open = true;
      v.scrollIntoView({ block: 'center', behavior: reduced() ? 'auto' : 'smooth' });
    }
    if (v.ended) v.currentTime = 0;
    v.playbackRate = rate;
    announce(`Film: ${it.label}`);
    byUs = true;
    const p = v.play();
    byUs = false;
    setPlaying(true);
    p.catch(() => {
      // The browser would not start it: the next press of play does.
      if (g !== gen) return;
      setPlaying(false);
      setNow(`Film · ${clock(it.sec)}`, `Press play to watch: ${it.label}`);
      opts.onBlocked?.();
    });
  };
  const pause = () => {
    const it = items[idx];
    if (it?.kind === 'film' && it.video) { byUs = true; it.video.pause(); byUs = false; }
    else audio.pause();
    window.clearTimeout(nextTimer);
    setPlaying(false);
  };
  const resume = () => {
    const it = items[idx];
    if (!it) { start(0); return; }
    if (it.kind === 'film' && it.video) {
      if (it.video.ended) { playAt(idx + 1); return; }
      if (on.theater && !theaterOpen()) grow(it.video);
      it.video.playbackRate = rate;
      byUs = true; const p = it.video.play(); byUs = false;
      setPlaying(true);
      p.catch(() => setPlaying(false));
      return;
    }
    setPlaying(true);
    audio.playbackRate = rate;
    audio.play().catch(() => { if (playing) playAt(idx + 1); });
  };
  const start = (from: number | HTMLElement, unlock = true) => {
    build();
    const i = typeof from === 'number' ? from : Math.max(0, items.findIndex((it) => included(it) && (it.el === from || follows(from, it.el))));
    if (nextIncluded(i) >= items.length) return;
    player.hidden = false;
    document.body.classList.add('bp-listening');
    // Inside the press: let Safari start the narration and the later films by themselves (media-unlock.ts).
    const first = items[nextIncluded(i)];
    if (unlock) unlockMedia([audio, ...(on.film ? videos.filter((v) => v !== first?.video) : [])]);
    playAt(i, true);
  };
  const close = () => {
    if (opts.noClose) { pause(); return; }
    const hadFocus = player.contains(document.activeElement);
    silence();
    shrink(true);
    setPlaying(false);
    idx = -1;
    mark(null);
    player.hidden = true;
    document.body.classList.remove('bp-listening');
    if (hadFocus) root?.querySelector<HTMLElement>('[data-listen-start]')?.focus({ preventScroll: true });
  };

  // ---- the switches -------------------------------------------------------------------------------------
  const chips = Array.from(player.querySelectorAll<HTMLButtonElement>('[data-lp-chip]'));
  const chipOf = (k: Chip) => chips.find((c) => c.dataset.lpChip === k)!;
  const drawChips = () => {
    for (const c of chips) {
      const k = c.dataset.lpChip as Chip;
      c.hidden = !has[k];
      c.setAttribute('aria-pressed', String(on[k]));
    }
    chipOf('theater').disabled = !on.film;
  };
  chips.forEach((c) => c.addEventListener('click', () => {
    const k = c.dataset.lpChip as Chip;
    // Something must stay on: the last of narration, films and Side Hops cannot be switched off.
    if ((['say', 'film', 'hop'] as Chip[]).includes(k) && on[k] && (['say', 'film', 'hop'] as Kind[]).filter((x) => has[x] && on[x]).length === 1) { announce('Something has to stay on.'); return; }
    on[k] = !on[k];
    try { localStorage.setItem(KEYS[k], on[k] ? '1' : '0'); } catch { /* storage blocked: this visit only */ }
    if (k === 'theater') { if (!on.theater && theaterOpen()) shrink(); else if (on.theater && items[idx]?.kind === 'film' && playing) grow(items[idx].video!); }
    drawChips();
    if (idx >= 0) showItem();
    refresh();
    announce(`${c.textContent?.trim()} ${on[k] ? 'on' : 'off'}. ${leftEl.getAttribute('aria-label')}.`);
  }, { signal }));

  // ---- controls ---------------------------------------------------------------------------------------
  if (root) root.hidden = false;
  drawChips();
  sayLaunch();
  // LessonTime places the Side Hop cards after this runs: count again once the page has settled.
  window.addEventListener('load', () => { if (idx < 0) sayLaunch(); }, { signal });
  timers.push(window.setTimeout(() => { if (idx < 0) sayLaunch(); }, 600));
  root?.querySelector('[data-listen-start]')?.addEventListener('click', () => {
    build();
    // From the item nearest the top of the screen when the reader has scrolled into the lesson.
    const proseTop = prose.getBoundingClientRect().top;
    const first = proseTop < 0 ? items.find((it) => included(it) && it.el.getBoundingClientRect().bottom > 80) : undefined;
    start(first ? first.el : 0);
    toggleBtn.focus({ preventScroll: true });
  }, { signal });
  toggleBtn.addEventListener('click', () => (playing ? pause() : resume()), { signal });
  $('prev').addEventListener('click', () => {
    if (idx < 0) return start(0);
    const it = items[idx];
    // A narration clip more than 3 s in starts over; otherwise go to the item before.
    if (it.kind !== 'film' && audio.currentTime > 3) { playAt(idx, false); return; }
    const p = nextIncluded(idx - 1, -1);
    playAt(p < 0 ? idx : p, false);
  }, { signal });
  $('next').addEventListener('click', () => (idx < 0 ? start(0) : playAt(idx + 1, false)), { signal });
  $('close').addEventListener('click', close, { signal });
  th('shrink').addEventListener('click', () => { shrink(); toggleBtn.focus({ preventScroll: true }); }, { signal });
  th('skip').addEventListener('click', () => { playAt(idx + 1); toggleBtn.focus({ preventScroll: true }); }, { signal });
  th('shade').addEventListener('click', () => shrink(), { signal });
  speedSel.addEventListener('change', () => {
    rate = Number(speedSel.value) || 1;
    try { localStorage.setItem(RATE_KEY, String(rate)); } catch { /* storage blocked */ }
    audio.playbackRate = rate;
    const v = items[idx]?.video;
    if (v) v.playbackRate = rate;
    refresh();
  }, { signal });

  // ---- position: the seek bar and the 10-second jumps act on whatever is playing, film or clip ------------
  const seekEl = $('seek') as HTMLInputElement, atEl = $('at'), durEl = $('dur');
  let dragging = false;
  const media = (): HTMLMediaElement | null => { const it = items[idx]; return !it ? null : it.video ?? audio; };
  const drawPos = () => {
    const m = media();
    const d = m && Number.isFinite(m.duration) ? m.duration : (items[idx]?.sec ?? 0);
    const t = m ? m.currentTime : 0;
    atEl.textContent = clock(t);
    durEl.textContent = clock(d);
    if (!dragging) seekEl.value = String(d ? Math.round((t / d) * 1000) : 0);
    seekEl.setAttribute('aria-valuetext', `${clock(t)} of ${clock(d)}`);
  };
  const jump = (by: number) => {
    const m = media();
    if (!m || !Number.isFinite(m.duration)) return;
    m.currentTime = Math.max(0, Math.min(m.duration - 0.1, m.currentTime + by));
    drawPos(); sayLeft();
  };
  $('back10').addEventListener('click', () => jump(-10), { signal });
  $('fwd10').addEventListener('click', () => jump(10), { signal });
  seekEl.addEventListener('input', () => {
    dragging = true;
    const m = media();
    if (m && Number.isFinite(m.duration)) { m.currentTime = (Number(seekEl.value) / 1000) * m.duration; atEl.textContent = clock(m.currentTime); }
  }, { signal });
  seekEl.addEventListener('change', () => { dragging = false; drawPos(); sayLeft(); }, { signal });
  audio.addEventListener('timeupdate', drawPos, { signal });
  document.addEventListener('timeupdate', (e) => { if (e.target === items[idx]?.video) drawPos(); }, { capture: true, signal });
  document.addEventListener('loadedmetadata', (e) => { if (e.target === items[idx]?.video) drawPos(); }, { capture: true, signal });
  audio.addEventListener('loadedmetadata', drawPos, { signal });
  // Escape shrinks a full-window film, then closes the player.
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || e.defaultPrevented || player.hidden) return;
    if (theaterOpen()) { e.preventDefault(); shrink(); return; }
    if (player.contains(document.activeElement)) { e.preventDefault(); close(); }
  }, { signal });

  // A ▶ at each section heading: play from there (a film right under the heading comes first).
  prose.querySelectorAll<HTMLElement>('h2').forEach((h2) => {
    if (h2.closest('details, [data-listen-skip]')) return;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'bp-listen-h2';
    b.setAttribute('aria-label', 'Play from here');
    b.title = 'Play from here';
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>';
    b.addEventListener('click', () => { start(h2); toggleBtn.focus({ preventScroll: true }); });
    h2.appendChild(b);
  }, { signal });

  // Other media on the page: a film the playlist is on drives the bar; anything else pauses the playlist.
  document.addEventListener('play', (e) => {
    if (e.target === audio || e.target === prefetch || !(e.target instanceof HTMLMediaElement) || byUs || isPriming(e.target)) return;
    const it = items[idx];
    if (it?.video === e.target && !player.hidden) { window.clearTimeout(nextTimer); setPlaying(true); return; }
    // A lesson film started from its own controls while the bar is open becomes the playlist's current
    // item: the bar's play, speed, seek and skip then work on it, and the playlist goes on after it.
    if (e.target instanceof HTMLVideoElement && e.target.dataset.listenFilm !== undefined && !player.hidden) {
      const v = e.target;
      let j = items.findIndex((x) => x.video === v);
      if (j < 0) { build(); j = items.findIndex((x) => x.video === v); }
      if (j >= 0) {
        gen += 1;
        window.clearTimeout(nextTimer);
        audio.onended = audio.onerror = null;
        audio.pause();
        const prev = items[idx];
        if (prev?.video && prev.video !== v && !prev.video.paused) { byUs = true; prev.video.pause(); byUs = false; }
        if (theaterOpen() && inStage!.video !== v) shrink(true);
        idx = j;
        mark(null);
        showItem();
        v.playbackRate = rate;
        setPlaying(true);
        drawPos();
        return;
      }
    }
    if (playing) pause();
  }, { capture: true, signal });
  document.addEventListener('pause', (e) => {
    const it = items[idx];
    if (byUs || isPriming(e.target) || !it?.video || e.target !== it.video || it.video.ended) return;
    setPlaying(false);   // paused from the film's own controls: the playlist waits
  }, { capture: true, signal });
  // A film the playlist is on has ended: shrink it back, then after a short beat go on.
  document.addEventListener('ended', (e) => {
    if (e.target instanceof HTMLVideoElement && e.target.dataset.listenFilm !== undefined) watched.add(e.target);
    const it = items[idx];
    if (player.hidden || !it?.video || e.target !== it.video) return;
    const g = gen;
    setNow('Next', 'Picking up the lesson…');
    // With the page out of sight the browser may refuse to start the next clip: carry on when it is back.
    const goOn = () => {
      if (g !== gen) return;
      if (document.visibilityState === 'hidden') { document.addEventListener('visibilitychange', goOn, { once: true, signal }); return; }
      playAt(idx + 1);
    };
    shrink().then(() => { nextTimer = window.setTimeout(goOn, 900); });
  }, { capture: true, signal });
  // The time left ticks while something plays.
  const ticker = window.setInterval(() => { if (playing && !player.hidden) sayLeft(); }, 1000);
  // Another read-aloud control on the page (EquationCard) also pauses the player.
  prose.addEventListener('click', (e) => { if ((e.target as Element).closest?.('.eqc-listen')) pause(); }, true);
  // LessonTime's stops show and hide parts of the page: rebuild the list (and the launch line) after a change.
  document.addEventListener('change', (e) => { if ((e.target as Element).closest?.('[data-lt]')) window.setTimeout(() => { build(); refresh(); }, 50); }, { signal });
  window.addEventListener('pagehide', () => { silence(); setPlaying(false); }, { signal });

  // For tests and debugging: window.__bpListen.state()
  const debug = {
    state: () => ({
      idx, total: items.filter(included).length, kind: items[idx]?.kind ?? null, playing, rate, on: { ...on },
      theater: theaterOpen(), left: Math.round(timeLeft()), src: audio.src, audioPaused: audio.paused,
      films: videos.length, reading: idx >= 0 ? (items[idx].kind === 'say' ? (items[idx].el.textContent || '').slice(0, 60) : items[idx].label) : null,
    }),
    items: () => items.map((it) => ({ kind: it.kind, sec: Math.round(it.sec), label: it.label || it.section })),
  };
  (window as unknown as { __bpListen: unknown }).__bpListen = debug;

  return {
    start: (from = 0, o) => start(from, o?.unlock ?? true),
    pause,
    resume: () => (idx < 0 ? start(0) : resume()),
    next: () => (idx < 0 ? start(0) : playAt(idx + 1, false)),
    prev: () => { if (idx < 0) start(0); else { const p = nextIncluded(idx - 1, -1); playAt(p < 0 ? idx : p, false); } },
    playing: () => playing,
    media: () => [audio, ...videos],
    currentVideo: () => items[idx]?.video ?? null,
    destroy: () => {
      silence();
      shrink(true);
      mark(null);
      ac.abort();
      window.clearInterval(ticker);
      timers.forEach((t) => window.clearTimeout(t));
      prefetch.removeAttribute('src');
      audio.onended = audio.onerror = null;
      setPlaying(false);
      idx = -1;
    },
  };
}
