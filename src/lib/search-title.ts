/* Plain topic words for search results (2027-01-01).

   Film titles here are written to be enjoyed ("Received Minus Predicted"), and a search engine or an
   AI assistant matching "dopamine reward prediction error" has nothing in such a title to match. The
   page keeps its own title; the <title> and the description also name the topic. The topic comes from
   data the site already has: the idea the hop graph says this film shows, else the lesson's title.
   Nothing here is written by a model. */
import { allFilms, type FilmEntry } from './films';
import { courseOf } from '../data/courses';
import { filmsFor, hops, labelOf } from './topic-graph';

const SMALL = new Set(['about', 'after', 'again', 'from', 'have', 'into', 'more', 'most', 'other', 'over', 'same', 'than', 'that', 'their', 'them', 'then', 'there', 'they', 'this', 'what', 'when', 'where', 'which', 'with', 'your', 'does', 'work', 'works']);

/** The words that carry a phrase, cut to a rough stem so "neurons" matches "neuron". */
export const topicWords = (text: string): string[] => [...new Set(
  (text.normalize('NFKD').toLowerCase().match(/[a-z0-9]+/g) ?? [])
    .filter((w) => w.length > 3 && !SMALL.has(w))
    .map((w) => w.replace(/(?:ies|es|s|y|e)$/, '')),
)];

/** How many of the topic's words the text already has. */
export const topicHits = (topic: string, text: string): number => {
  const have = new Set(topicWords(text));
  return topicWords(topic).filter((w) => have.has(w)).length;
};

/** True when the text already says what the topic is: two of the topic's words, or half of a short one's. */
export const namesTopic = (topic: string, text: string): boolean => {
  const words = topicWords(topic);
  return words.length > 0 && topicHits(topic, text) >= Math.min(2, Math.ceil(words.length / 2));
};

const filmKey = (src: string) => src.replace(/^\/explainers\//, '').replace(/\.mp4$/, '');

/** What the film is about, in plain words. */
export async function filmTopic(film: FilmEntry): Promise<string> {
  const key = filmKey(film.src);
  for (const idea of await hops(film.lesson)) {
    if ((await filmsFor(idea.id)).some((f) => f.key === key)) return labelOf(idea.id);
  }
  return film.lessonTitle;
}

/** A name, then what follows it: "Osmosis: …", and "Who Sets the Rules? …" after a question. */
export const lead = (name: string, text: string): string => `${name}${/[.?!]$/.test(name) ? '' : ':'} ${text}`;

/** "Reward prediction error: Received Minus Predicted". A film title that names the topic stands alone.
 *  One with a colon of its own takes the topic in brackets, "Two Counts: Side and Sign (Basal ganglia)",
 *  unless that is longer than a search result shows. A long topic gives its first part. */
export function filmSearchTitle(film: { title: string }, topic: string): string {
  if (namesTopic(topic, film.title)) return film.title;
  const short = topic.split(/:| \(/)[0].trim();
  if (!film.title.includes(': ')) return lead(short, film.title);
  const both = `${film.title} (${short})`;
  return both.length <= 75 ? both : film.title;
}

let cache: Promise<Map<string, { topic: string; title: string }>> | undefined;
/** Topic and search title for a lesson film. Two films that would share a title each add their course. */
export async function filmSearch(film: FilmEntry): Promise<{ topic: string; title: string }> {
  cache ??= (async () => {
    const rows = await Promise.all((await allFilms()).map(async (f) => {
      const topic = await filmTopic(f);
      return { f, topic, title: filmSearchTitle(f, topic) };
    }));
    const uses = new Map<string, number>();
    for (const r of rows) uses.set(r.title, (uses.get(r.title) ?? 0) + 1);
    return new Map(rows.map(({ f, topic, title }) => [f.href, { topic, title: uses.get(title)! > 1 ? `${title} (${courseOf(f.course).title})` : title }]));
  })();
  return (await cache).get(film.href)!;
}
