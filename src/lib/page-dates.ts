// The day each page's own content last changed (scripts/page-dates.mjs), for the sitemaps' <lastmod>.
import DATES from '../data/page-dates.json';

const D = DATES as Record<'lessons' | 'films' | 'ideas' | 'pages', Record<string, string>>;
export const lessonDate = (slug: string): string | undefined => D.lessons[slug];
export const captionsDate = (captions: string): string | undefined => D.films[captions];
export const ideaDate = (id: string): string | undefined => D.ideas[id];
/** Pages with a source file of their own, e.g. "/about/". */
export const PAGE_DATES: [string, string][] = Object.entries(D.pages);
