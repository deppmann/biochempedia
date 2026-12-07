// The day each film's captions and poster were first added to git (scripts/film-dates.mjs), for
// the VideoObject uploadDate. Google wants a full ISO 8601 datetime with a timezone.
import DATES from '../data/film-dates.json';

const D = DATES as Record<string, string>;
const DAY = /^\d{4}-\d{2}-\d{2}$/;

export function filmUploadDate(film: { captions?: string; poster?: string }, fallback?: string): string {
  const day = (film.captions && D[film.captions])
    || (film.poster && D[film.poster])
    || (fallback && DAY.test(fallback) ? fallback : '2026-06-12');
  return `${day}T12:00:00+00:00`;
}
