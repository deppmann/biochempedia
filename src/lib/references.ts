/* The full references behind a lesson and its films (src/data/references/<lesson>.json), and the standards,
   frameworks, course outlines and open books that shaped each course (src/data/course-research.json).
   Both are shown in the lesson's Sources box and nowhere else; the lesson keeps its short citations.
   scripts/check-references.mjs checks both files. */
import researchFile from '../data/course-research.json';

export interface Reference {
  id: string;
  /** "Crowley SJ", in the paper's order (the first 20 of a longer list; the box prints six); a body such as "Centers for Disease Control and Prevention" as it is written. */
  authors: string[];
  year: number;
  title: string;
  /** Journal, or the book a chapter is in. */
  container?: string;
  publisher?: string;
  volume?: string;
  issue?: string;
  pages?: string;
  doi?: string;
  url: string;
  kind: 'study' | 'dataset' | 'report' | 'book' | 'historical' | 'web';
  /** Where the lesson uses it: "text", "interactive", "figure", "scientist", or "film:<film id>". */
  usedIn: string[];
  /** The short forms it answers for: "Crowley et al., 2014". */
  match: string[];
  /** The lesson's own words that rest on this study, when they name nobody ("a 2014 review pooled 47 trials"). The box
      shows them, so a reader can tell which line the reference stands behind. */
  said?: string[];
  /** Years the lesson gives for the work itself (the experiment, the harvest) when the paper came out later. Not shown. */
  yearSaid?: number[];
  /** One plain sentence or two under the reference, for a reader who might be hurt or misled by it: a historical title
      is printed exactly as it was published, and the note says that its term is no longer used. */
  note?: string;
}

export interface ResearchSource {
  name: string;
  /** The people who wrote it, when the work names them. */
  by?: string;
  publisher: string;
  year?: number;
  url: string;
  kind: 'standards' | 'framework' | 'syllabus' | 'course' | 'review' | 'open-textbook';
  /** An open license seen on the work's own page, as the page names it. */
  license?: { name: string; url: string };
  /** The day its page was last opened. */
  accessed: string;
}
export interface PlannedFrom extends ResearchSource { id: string; usedFor: string }

const files = import.meta.glob<{ complete?: boolean; unnamedCited?: boolean; references: Reference[] }>('../data/references/*.json', { eager: true, import: 'default' });

export const referencesFor = (slug: string): Reference[] =>
  [...(files[`../data/references/${slug}.json`]?.references ?? [])].sort((a, b) => a.authors[0].localeCompare(b.authors[0]) || a.year - b.year);

/** True when every study the lesson and its films name is in the list. */
export const referencesComplete = (slug: string): boolean => files[`../data/references/${slug}.json`]?.complete === true;

/** True when, besides the named ones, every study a reader found used without a name has its reference too. */
export const unnamedStudiesCited = (slug: string): boolean => referencesComplete(slug) && files[`../data/references/${slug}.json`]?.unnamedCited === true;

/** The first words of a passage that rests on a study it does not name, without the lesson's markup. */
export const saidLine = (said: string, words = 16): string => {
  const w = said.replace(/[*_`]/g, '').replace(/\s+/g, ' ').trim().split(' ');
  return (w.length > words + 3 ? `${w.slice(0, words).join(' ').replace(/[,;:(]+$/, '')} …` : w.join(' ')).replace(/[.;:,]$/, '');
};

const research = researchFile as unknown as {
  sources: Record<string, ResearchSource>;
  courses: Record<string, { id: string; usedFor: string }[]>;
};
export function researchFor(course: string): PlannedFrom[] {
  return (research.courses[course] ?? []).map((u) => ({ ...research.sources[u.id], ...u }));
}

/** The standards document behind the codes on a school lesson (LS.5 a, BIO.2 b). */
export const VIRGINIA_SCIENCE = research.sources['virginia-science'];

/** "Crowley SJ, Van Reen E, LeBourgeois MK": the first six, then et al. */
export const authorLine = (r: Reference) => (r.authors.length > 7 ? `${r.authors.slice(0, 6).join(', ')}, et al.` : r.authors.join(', '));

/** What follows the journal's name: "9(11): e112199". */
export function locator(r: Reference): string {
  const volume = r.volume ? `${r.volume}${r.issue ? `(${r.issue})` : ''}` : '';
  return [volume, r.pages?.replace(/(\d)-(?=\w)/g, '$1–')].filter(Boolean).join(': ');
}

/** "the text and the film “The Teen Body Clock”" */
export function whereUsed(r: Reference, filmTitle: (id: string) => string | undefined): string {
  const said = [...new Set(r.usedIn.map((u) => {
    if (u.startsWith('film:')) { const t = filmTitle(u.slice(5)); return t ? `the film “${t}”` : 'a film'; }
    return { text: 'the text', figure: 'a figure', interactive: 'the interactive', scientist: 'a scientist profile' }[u] ?? u;
  }))];
  return said.length < 3 ? said.join(' and ') : `${said.slice(0, -1).join(', ')} and ${said[said.length - 1]}`;
}
