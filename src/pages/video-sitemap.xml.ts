import type { APIRoute } from 'astro';
import { METHODS, methodHref } from '../data/methods';
import { firstFilms } from '../lib/films';
import { filmUploadDate } from '../lib/film-dates';
import { filmDescription } from '../lib/meta';
import { filmSearch, filmSearchTitle } from '../lib/search-title';
import { SITE_ORIGIN } from '../lib/site-host.mjs';

/* /video-sitemap.xml (2027-01-01): the film on each film page that /sitemap.xml already lists, in the
   form Google reads for video search (https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps).
   It names no page /sitemap.xml leaves out: on 2026-12-24 Google had about 1,170 pages waiting to be crawled. */
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const abs = (p: string) => esc(new URL(p, SITE_ORIGIN).href);

interface Entry { page: string; title: string; description: string; film: { src: string; poster: string; captions: string; durationSec: number } }
const entry = ({ page, title, description, film }: Entry) => `  <url>
    <loc>${abs(page)}</loc>
    <video:video>
      <video:thumbnail_loc>${abs(film.poster)}</video:thumbnail_loc>
      <video:title>${esc(title)}</video:title>
      <video:description>${esc(description.slice(0, 2048))}</video:description>
      <video:content_loc>${abs(film.src)}</video:content_loc>
      <video:duration>${Math.round(film.durationSec)}</video:duration>
      <video:publication_date>${filmUploadDate(film)}</video:publication_date>
      <video:family_friendly>yes</video:family_friendly>
      <video:requires_subscription>no</video:requires_subscription>
      <video:live>no</video:live>
    </video:video>
  </url>`;

export const GET: APIRoute = async () => {
  const lessons = await Promise.all((await firstFilms()).map(async (film) => {
    const { topic, title } = await filmSearch(film);
    return { page: film.href, title, description: filmDescription(film, film.summary, topic), film };
  }));
  const methods = METHODS.flatMap((m) => (m.film
    ? [{ page: methodHref(m.slug), title: filmSearchTitle(m.film, m.name), description: `${m.name}: ${m.summary}`, film: m.film }]
    : []));
  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">
${[...lessons, ...methods].map(entry).join('\n')}
</urlset>
`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
