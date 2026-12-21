/* Who animated a lesson film and how, for the disclosure in the Sources & Integrity panel and on
   /watch/ pages. Read at build time from the film's own record, so the credit follows the film:

   - the animator's model family comes from the production record (production/record/<course>.jsonl,
     films[].animator); "unknown" names no model rather than guessing one;
   - whether the film places finished illustrations (people, objects) comes from its scene code,
     explainers/<slug>/[<film-id>/]scenes.py: a film that loads pictures from its `img` folder with
     ImageMobject is illustrated, not a pure schematic. A film made in Remotion keeps its scene code in
     scenes.remotion.tsx.txt instead, and is illustrated when that code places pictures with <Img>.

   Before this, every film was credited "in code (Manim) by Claude, a schematic with no drawn molecular
   structures", which was wrong for films animated by other models, for films that draw their people as
   illustrations, and odd on lessons with no molecules at all (heartbeat idea, 2026-12-09). */
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { recordFor } from './production-record';

const FAMILY_NAME: Record<string, string> = {
  claude: 'Claude',
  openai: 'Codex (OpenAI)',
  gemini: 'Gemini',
};

/** explainers/<slug> for an opening film (/explainers/<slug>/explainer.mp4),
 *  explainers/<slug>/<name> for a further film (/explainers/<slug>/<name>.mp4). */
export function filmSourceDir(src: string): string | null {
  const m = src.match(/^\/explainers\/([a-z0-9-]+)\/([a-z0-9-]+)\.mp4$/);
  if (!m) return null;
  const [, slug, name] = m;
  return name === 'explainer' ? join('explainers', slug) : join('explainers', slug, name);
}

const REMOTION_SCENES = 'scenes.remotion.tsx.txt';

/** True when the film's scene code is a Remotion file (a film has that or scenes.py, never both). */
export function madeInRemotion(src: string): boolean {
  const dir = filmSourceDir(src);
  return !!dir && existsSync(join(process.cwd(), dir, REMOTION_SCENES));
}

const illustratedCache = new Map<string, boolean>();

/** True when the film's scenes load finished pictures from an `img` folder. */
export function drawsIllustrations(src: string): boolean {
  const dir = filmSourceDir(src);
  if (!dir) return false;
  if (illustratedCache.has(dir)) return illustratedCache.get(dir)!;
  const file = join(process.cwd(), dir, 'scenes.py');
  let yes = false;
  if (madeInRemotion(src)) {
    yes = /<Img\b/.test(readFileSync(join(process.cwd(), dir, REMOTION_SCENES), 'utf8'));
  } else if (existsSync(file)) {
    const code = readFileSync(file, 'utf8');
    yes = /ImageMobject\s*\(/.test(code) && /["']img\/?["']|["']img\//.test(code);
  }
  illustratedCache.set(dir, yes);
  return yes;
}

export interface FilmCredit {
  /** "Gemini", "Codex (OpenAI)", "Claude", or null when the record does not say. */
  by: string | null;
  /** The film places finished AI-drawn illustrations in its scenes. */
  illustrated: boolean;
  /** The code library the film was animated in. */
  tool: 'Manim' | 'Remotion';
}

/** filmId: null (or "explainer") for the lesson's opening film. */
export function filmCredit(lesson: string, filmId: string | null, src: string): FilmCredit {
  const id = filmId ?? 'explainer';
  const row = recordFor(lesson) as { films?: { id: string; animator?: string }[] } | undefined;
  const family = row?.films?.find((f) => f.id === id)?.animator;
  return { by: (family && FAMILY_NAME[family]) || null, illustrated: drawsIllustrations(src), tool: madeInRemotion(src) ? 'Remotion' : 'Manim' };
}

/** The words after "AI-generated" in a film's animation credit, e.g.
 *  "in code (Manim) by Gemini, with finished illustrations drawn by an AI image model".
 *  `molecular`: the lesson shows molecular structures, so saying the film draws none is informative. */
export function animationWords(credit: FilmCredit, molecular: boolean): string {
  const who = credit.by ? ` by ${credit.by}` : '';
  if (credit.illustrated) {
    return `in code (${credit.tool})${who}, with finished illustrations drawn by an AI image model placed in the scenes`;
  }
  return `in code (${credit.tool})${who}, a schematic${molecular ? ' with no drawn molecular structures' : ''}`;
}
