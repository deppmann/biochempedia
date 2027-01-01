import { lead, namesTopic, topicHits, topicWords } from './search-title';

const segmenter = new Intl.Segmenter('en', { granularity: 'sentence' });
const oneLine = (text: string) => text.replace(/\s+/g, ' ').trim();
const sentences = (text: string) => Array.from(segmenter.segment(oneLine(text)), ({ segment }) => segment.trim());

/** A sentence that leans on the one before it, which a search result does not show. */
const LEANS = /^(?:Afterwards|Last|This interlude|Then|Next|Also|But|And|So|Yet|Still|However|It|Its|They|Their|These|Those|That|This (?:is|means|rule)|Use (?:that|this|these|those|it|them)|The (?:same|other|second)|An?other|A second|Both|Each)\b/;

/** Prefer complete sentences from the summary used by Skim, or the first sentence of the hook.
 *  With a topic (the lesson's title), sentences that stand on their own and say most of its words win, and
 *  a description that would not name it starts with it: this line is often all a search result shows. */
export function metaDescription(summary: string, hook = '', topic = ''): string {
  const min = 120;
  const max = 160;
  const parts = summary.trim() ? sentences(summary) : sentences(hook).slice(0, 1);
  const fits: string[] = [];
  for (let start = 0; start < parts.length; start++) {
    if (topic && start && LEANS.test(parts[start])) continue;
    let candidate = '';
    for (const sentence of parts.slice(start)) {
      candidate = candidate ? `${candidate} ${sentence}` : sentence;
      if (candidate.length > max) break;
      if (candidate.length >= min) { fits.push(candidate); break; }
    }
  }
  const best = fits.reduce((a, b) => (topicHits(topic, b) > topicHits(topic, a) ? b : a), fits[0] ?? '');
  const text = best || parts.join(' ');
  return shorten(topicWords(topic).length && !namesTopic(topic, text) ? lead(topic, text) : text, max);
}

function shorten(text: string, max: number): string {
  if (text.length <= max) return text;
  const end = text.lastIndexOf(' ', max - 1);
  return `${text.slice(0, end === -1 ? max - 1 : end).replace(/[,;:.\u2014-]+$/, '')}…`;
}

/** The film's own takeaway, with the title to distinguish films that share a takeaway, and the topic
 *  when neither says it. */
export function filmDescription(film: { title: string; takeaways?: string[] }, lessonSummary: string, topic = ''): string {
  const title = /[.!?]$/.test(film.title) ? film.title : `${film.title}.`;
  const text = oneLine(`${title} ${film.takeaways?.[0] ?? metaDescription(lessonSummary)}`);
  return topic && !namesTopic(topic, text) ? lead(topic, text) : text;
}
