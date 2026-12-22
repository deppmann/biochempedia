/* Where each level starts in a methods film that climbs the ladder from grade 7 to graduate (heartbeat idea,
   2026-12-20), worked out at build time from the film's script and its published captions
   (levelStarts in scripts/film-timelines/lib.mjs). Any other film gives []. */
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import * as timelines from '../../scripts/film-timelines/lib.mjs';

export interface FilmLevel { level: string; start: number }
const { levelStarts, parseVtt } = timelines as unknown as {
  levelStarts: (script: unknown, cues: unknown, duration: number) => FilmLevel[];
  parseVtt: (vtt: string) => unknown;
};

export function filmLevels(film: { src: string; captions: string; durationSec: number }): FilmLevel[] {
  const script = join(process.cwd(), film.src.replace(/\/[^/]+$/, '/script.json'));
  const captions = join(process.cwd(), 'public', film.captions);
  if (!existsSync(script) || !existsSync(captions)) return [];
  return levelStarts(JSON.parse(readFileSync(script, 'utf8')), parseVtt(readFileSync(captions, 'utf8')), film.durationSec);
}
