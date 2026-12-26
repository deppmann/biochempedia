/* References: shared, model-free helpers for scripts/references-*.mjs and scripts/check-references.mjs.

   src/data/references/<lesson>.json holds the full references behind one lesson and its films. The lesson
   keeps its short form ("Crowley et al., 2014"); the Sources box prints the full one. This file finds the
   short forms: every study named in a lesson's text, figure captions, scientist cards and interactives,
   and in the captions of its films. It reads files only; nothing here goes to the network. */

import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { loadSite, plain, ROOT } from '../lesson-links/lib.mjs';

export { loadSite, ROOT };
export const REF_DIR = join(ROOT, 'src', 'data', 'references');
export const RESEARCH_FILE = join(ROOT, 'src', 'data', 'course-research.json');

/** How a lesson's file names a study the collector found: "Crowley 2014", or "film:chapter-2" for a film that names none. */
export const studyName = (s) => (s.surname ? `${s.surname} ${s.year}`.trim() : s.where);
/** The names a lesson's file sets aside because they are not studies (a clinic, a prize, a birth cohort). */
export function setAside(slug) {
  const f = join(REF_DIR, `${slug}.json`);
  return new Set(existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')).notStudies ?? [] : []);
}
/** The full references already on file for a lesson (an empty list when there is no file). */
export function referencesOf(slug) {
  const f = join(REF_DIR, `${slug}.json`);
  return existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')).references : [];
}
export const referenceFiles = () => (existsSync(REF_DIR) ? readdirSync(REF_DIR).filter((f) => f.endsWith('.json')) : []);

/** Lower case, no accents, straight quotes: the form names are compared in. */
export const fold = (s) => String(s).normalize('NFD').replace(/\p{M}/gu, '').replace(/[’‘]/g, "'").toLowerCase();

// ---------------------------------------------------------------- the short forms

const YEAR = String.raw`(?:1[5-9]|20)\d{2}[a-z]?`;
/* (One way only to read each word: a pattern with two would take forever on a long list of capitalized titles.)
   A surname: "Crowley", "O'Keefe", "Barnett-Itzhaki", "McClintock", "de Vries", "van den Berg". */
const NAME = String.raw`(?:(?:van der|van den|van de|van|von|de la|de|del|della|di|du|le|la|ten|ter|den)\s+)?\p{Lu}(?=[\p{L}'’]*\p{Ll})[\p{L}'’]+(?:[-–]\p{Lu}[\p{L}'’]+)*`;
const FULL = String.raw`(?:(?:\p{Lu}[\p{Ll}’']+|\p{Lu}\.)\s+(?:\p{Lu}\.\s*)*)?(${NAME})`; // an optional first name, then the surname
const TEAM = String.raw`(?:\s*,?\s+et al\.?|(?:'s|’s)\s+(?:group|team|lab|laboratory)\b|(?:\s*,)?\s+and (?:his |her |their )?(?:colleagues|coworkers|co-workers|team|coauthors|collaborators|students?))`;
const MORE = String.raw`(?:(?:,\s+(?:and\s+|&\s*)?|\s+(?:and|&)\s+)(?:\p{Lu}[\p{Ll}’']+\s+|(?:\p{Lu}\.\s*)+)?${NAME})`;
/* "Crowley et al., 2014", "Kessler and colleagues (2005)", "Hodgkin and Huxley (1952)", "Piaget's (1954)", "Hille, 1967".
   A journal may stand between the names and the year, inside the bracket or after a comma: "(Rekvig, Frontiers in Immunology, 2019)". */
const CITED = new RegExp(String.raw`${FULL}(${TEAM}|(?:${MORE}){0,5})(?:'s|’s)?(?:,?\s*\(|,\s*|\s+)(?:(?<=[(,]\s*)[*_]?\p{Lu}[^()\n;?!]{2,70}?[,\s(])?(${YEAR})(?=[\s),;.:*]|$)`, 'gu');
/* The spoken order: "In 1952, Alfred Hershey and Martha Chase", "a 2014 study by Stephanie Crowley". */
const SPOKEN = new RegExp(String.raw`\b(?:(?:[Ii]n|[Bb]y)\s+(?:the\s+\p{Ll}+\s+of\s+)?(${YEAR}),?\s+(?:(?!that\b|when\b)[\p{Ll}-]+\s+){0,3}?|(?:[Aa]|[Tt]he(?:ir)?)\s+(${YEAR})\s+(?:[\p{Ll}-]+\s+){0,4}?(?:study|paper|experiments?|trial|report|survey|review|analysis|work)\s+(?:was\s+)?(?:by|from|of)\s+)${FULL}(${TEAM}|(?:${MORE}){0,3})`, 'gu');
/* A reference written out: "Brown, Todd, and Rosenzweig, 'Multiple Duplications ...', Molecular Biology and Evolution 15:931-942 (1998)". */
const WRITTEN = new RegExp(String.raw`${FULL}(${TEAM}|(?:${MORE}){0,12}),\s+(?=['‘“"\p{Lu}])[^;]{10,350}?(?:\d+:\s?[\w.–-]+|['’”"],[^;()]{3,120}?)\s*\((${YEAR})\)`, 'gu');
/* A named study with no year: "Kessler and colleagues found", "the Hershey and Chase experiment". */
const TEAM_ONLY = new RegExp(String.raw`${FULL}(${TEAM})`, 'gu');
const PAIR_ONLY = new RegExp(String.raw`${FULL}(\s+and\s+(?:\p{Lu}[\p{Ll}’']+\s+)?${NAME})(?=(?:'s|’s)?\s+(?:found|showed|show|reported|measured|tested|recorded|asked|used|gave|grew|counted|compared|published|proposed|discovered|studied|experiments?|study|trial|paper|data)\b)`, 'gu');

/* Capitalized words that are not a study's first author. */
const NOT_A_NAME = new Set(`a an the in on at by to of be do go me my us am pm dr mr ms st mt vs ed eds no ok hi oh ah and or but if for from with as is it its this that these those their there then than they we you he she his her our your my
after before since during between until through within under over about around near across along both each every all most many some few no not one two three four five six seven eight nine ten
when where why how what which who while because so also only even still yet now later today again first second third next last early late modern original other another such same
january february march april may june july august september october november december monday tuesday wednesday thursday friday saturday sunday spring summer fall autumn winter
figure fig table chapter section unit lesson part step film card data source sources study studies experiment experiments paper review report survey trial test panel item question answer predict see note table model
grade grades standard standards virginia american british german french english european chinese japanese russian canadian australian african asian indian mexican swedish dutch danish italian spanish
america britain england germany france europe china japan russia canada australia africa asia india mexico sweden california texas boston london paris chicago new north south east west united states york
nobel prize medicine physiology chemistry physics biology nature science cell neuron pnas lancet journal proceedings press university college institute laboratory lab school department association society
world war earth sun moon dna rna atp mrna trna rrna gdp gtp nadh ph covid hiv aids mri fmri pet ct eeg pcr crispr omim pdb rcsb pubchem cid ec phet
congress senate court supreme act law bc ad ce bce hex kokoro chris stemhop ap mcat ngss aamc apa dsm icd version edition volume page pages pp reprinted updated accessed published adapted
researchers scientists doctors people children students adults women men teens participants investigators teams workers patients babies mice rats
check showed shared proposed led introduced argued compare compared reported working senior going using starting earlier born won wrote named called measured found gave used made built joined moved elected received awarded described discovered published developed trained studied ran set took began instruction selection reconstruction original academy national international institutes royal foundation center centre committee organization council bureau agency group groups neurosurgery psychiatry circulation ecology evolution life current annual reviews trends frontiers bulletin archives letters communications reports lecture meeting conference prizes award awards medal environment blood tsds experimentally comparison polymerase evidence results effects acid acids protein proteins cells tissue project projects group african americans asians hispanic costa rica stockholm washington illinois virginia louis`.split(/\s+/));
const looksLikeName = (s) => !fold(s).split(/\s+/).some((w) => NOT_A_NAME.has(w)) && s.length > 1;

export const sentencesOf = (t) => t.replace(/\s+/g, ' ').split(/(?<=[.?!]["”’)]?)\s+(?=["“(]?[\p{Lu}\d])/u)
  // "et al." and initials end in a period without ending a sentence
  .reduce((a, s) => { if (a.length && /(?:\bet al\.|\b\p{Lu}\.|\bvs\.|\bDr\.|\bFig\.|\bNo\.|\bpp?\.)$/u.test(a[a.length - 1])) a[a.length - 1] += ` ${s}`; else a.push(s); return a; }, []);

/** Studies named in one stretch of prose: [{ surname, year, form, sentence }]. */
export function studiesIn(text) {
  const out = [];
  for (const sentence of sentencesOf(text)) {
    const here = [];
    const add = (surname, year, form, others = '') => {
      surname = surname.replace(/['’]s?$/, '');
      if (!looksLikeName(surname)) return;
      if (here.some((h) => fold(h.surname) === fold(surname) && (h.year === year || !year))) return;
      here.push({ surname, year: year || '', form: form.replace(/\s+/g, ' ').trim(), others: others.trim(), sentence: sentence.trim() });
    };
    // When the first word is no surname ("Experimentally, Ingolia and Murray (2007)"), look again from the next word.
    const scan = (re, text, name, use) => {
      re.lastIndex = 0;
      for (let m = re.exec(text); m; m = re.exec(text)) {
        if (looksLikeName(m[name])) use(m); else re.lastIndex = m.index + (/^\S+/.exec(m[0])?.[0].length ?? 1);
      }
    };
    let rest = sentence;
    scan(WRITTEN, sentence, 1, (m) => { add(m[1], m[3], `${m[1]}${m[2]}, ${m[3]}`, m[2]); rest = rest.replace(m[0], ' '); });
    scan(CITED, rest, 1, (m) => add(m[1], m[3], m[0], m[2]));
    scan(SPOKEN, rest, 3, (m) => add(m[3], m[1] ?? m[2], m[0], m[4]));
    scan(TEAM_ONLY, rest, 1, (m) => add(m[1], '', m[0], m[2]));
    scan(PAIR_ONLY, rest, 1, (m) => add(m[1], '', m[0], m[2]));
    // A co-author caught on its own ("Huxley, 1952" inside "Hodgkin and Huxley, 1952") is not a second study.
    out.push(...here.filter((h) => !here.some((o) => o !== h && (!h.year || h.year === o.year) && fold(o.others).includes(fold(h.surname)))));
  }
  return out;
}

/** The words of a passage that carry its meaning: long words and numbers, in the folded form. */
const carrying = (t) => [...new Set(fold(t).replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?|\p{L}{4,}/gu) ?? [])];
/** True when a paragraph of the lesson or its films still holds a passage (a `said` of its reference). Three
    quarters of its carrying words are enough, so an edited comma does not break it and a rewritten claim does. */
export function stillSaid(prose, said) {
  const words = carrying(said);
  return words.length > 0 && prose.some((p) => { const has = new Set(carrying(p.text ?? p)); return words.filter((w) => has.has(w)).length >= 0.75 * words.length; });
}

const SCHOLARLY = /doi\.org|ncbi\.nlm\.nih\.gov|pubmed|europepmc|nature\.com|science\.org|cell\.com|pnas\.org|jstor|wiley|springer|elifesciences|plos|frontiersin|jamanetwork|nejm|thelancet|oup\.com|sagepub|tandfonline|royalsociety|biomedcentral|mdpi|biorxiv|psycnet|cdc\.gov|nih\.gov|who\.int|census\.gov|archive\.org|gutenberg|nobelprize|rupress|asm\.org|jneurosci|physiology\.org|genetics\.org|\.gov\b|\.edu\b|pewresearch|gss\.norc|ourworldindata/i;

/** Links to outside sources in a lesson's source text: [{ url, label, sentence }]. */
export function linksIn(src) {
  const out = [];
  const seen = new Set();
  const push = (url, label, at) => {
    const u = url.replace(/[),.;"'\\]+$/, '');
    if (seen.has(u) || !SCHOLARLY.test(u)) return;
    seen.add(u);
    out.push({ url: u, label, sentence: src.slice(Math.max(0, at - 160), at + 200).replace(/\s+/g, ' ').trim() });
  };
  for (const m of src.matchAll(/\[([^\]]+)\]\((https?:\/\/[^\s)]+(?:\([^\s)]*\))?[^\s)]*)\)/g)) push(m[2], m[1], m.index);
  for (const m of src.matchAll(/https?:\/\/[^\s"'<>\]]+/g)) push(m[0], '', m.index);
  for (const m of src.matchAll(/\b(?:doi:?\s*)(10\.\d{4,9}\/[^\s"'<>\]]+)/gi)) push(`https://doi.org/${m[1]}`, '', m.index);
  return out;
}

const TENS = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
const ONES = Object.fromEntries('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ').map((w, i) => [w, i + 1]));
const SPOKEN_YEAR = new RegExp(String.raw`\b(sixteen|seventeen|eighteen|nineteen|twenty)[\s-]+(?:hundred[\s-]+(?:and[\s-]+)?)?(?:(?:oh|o)[\s-]+)?(?:(${Object.keys(TENS).join('|')})(?:[\s-]+(${Object.keys(ONES).slice(0, 9).join('|')}))?|(${Object.keys(ONES).reverse().join('|')}))\b`, 'gi');
const TWO_THOUSAND = new RegExp(String.raw`\btwo thousand(?: and)?(?:[\s-]+(?:(${Object.keys(TENS).join('|')})(?:[\s-]+(${Object.keys(ONES).slice(0, 9).join('|')}))?|(${Object.keys(ONES).slice(9).reverse().join('|')})|(${Object.keys(ONES).slice(0, 9).join('|')})))?\b(?![\s-]+(?:\w+[\s-]+)?(?:hundred|times|people|years|meters|cells|miles|dollars|species|genes))`, 'gi');
/** The narrator says "nineteen fifty-two"; a citation says 1952. */
export const yearsToDigits = (t) => t
  .replace(TWO_THOUSAND, (_, tens, one, teen, unit) => String(2000 + (tens ? TENS[tens.toLowerCase()] + (ONES[one?.toLowerCase()] ?? 0) : ONES[(teen ?? unit)?.toLowerCase()] ?? 0)))
  .replace(SPOKEN_YEAR, (whole, c, tens, one, teen) => {
    const century = c.toLowerCase() === 'twenty' ? 20 : ONES[c.toLowerCase()];
    const rest = tens ? TENS[tens.toLowerCase()] + (ONES[one?.toLowerCase()] ?? 0) : ONES[teen.toLowerCase()];
    // "twenty-five" is a number, not the year 2005; "nineteen five" is not said for 1905 either.
    return !tens && rest < 10 && !/\b(?:oh|o)\b|hundred/i.test(whole) ? whole : String(century * 100 + rest);
  });

/** A film's captions as running text. */
export const captionText = (vtt) => vtt.split(/\r?\n/).filter((l) => l.trim() && !/^(WEBVTT|NOTE\b|STYLE\b|\d+$)|-->/.test(l)).join(' ').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ');

/** The films of a lesson: its top film, its section films and its scientists' films. */
export function filmsOf(fm) {
  const list = [];
  const idFrom = (src) => src.split('/').pop().replace(/\.mp4$/, '');
  if (fm.explainer) list.push({ id: idFrom(fm.explainer.src), title: fm.explainer.title, captions: fm.explainer.captions });
  for (const f of fm.films ?? []) list.push({ id: f.id, title: f.title, captions: f.captions });
  for (const s of fm.scientists ?? []) if (s.film) list.push({ id: idFrom(s.film.src), title: s.name, captions: s.film.captions });
  return list;
}

/** Every stretch of prose in a lesson (a structure's own credit line is left to the structures list), with where it stands: text, figure, scientist, interactive or film:<id>. */
export function proseOf(lesson) {
  const { fm, body } = lesson;
  const parts = [];
  const add = (where, text) => { if (text) parts.push({ where, text: String(text) }); };
  const noFigures = body.replace(/<(?:LessonFigure|ScaffoldFigure)\b[\s\S]*?\/>/g, (tag) => {
    for (const m of tag.matchAll(/\b(?:caption|alt)=(?:"([^"]*)"|\{(['"`])([\s\S]*?)\2\})/g)) add('figure', plain(m[1] ?? m[3]));
    return ' ';
  });
  for (const p of plain(noFigures).split(/\n\s*\n/)) add('text', p);
  for (const m of body.matchAll(/<details[\s\S]*?<\/details>/g)) add('text', plain(m[0].replace(/<\/?(details|summary)[^>]*>/g, ' ')));
  // Words inside a component's own properties (an equation card's symbols, a table in a figure): plain() drops the whole tag.
  const kept = plain(noFigures).replace(/\s+/g, ' ');
  for (const line of noFigures.replace(/\{\/\*[\s\S]*?\*\/\}/g, ' ').split('\n')) {
    const words = line.replace(/<\/?\w+|\/?>|[{}[\]"`]/g, ' ').replace(/\s+/g, ' ').trim();
    if (/\b(?:1[5-9]|20)\d\d\b|et al\.|and colleagues/.test(words) && !kept.includes(plain(line).replace(/\s+/g, ' ').slice(0, 60) || '\0')) add('text', words);
  }
  for (const k of ['summary', 'hook']) add('text', fm[k]);
  for (const o of fm.objectives ?? []) add('text', o);
  for (const a of fm.anecdotes ?? []) { add('text', a.text); add('text', a.source); }
  for (const v of fm.explainLevels ?? []) add('text', v.text);
  for (const t of fm.techniques ?? []) add('text', `${t.name}. ${t.blurb}`);
  for (const q of [...(fm.practiceQuestions ?? []), ...(fm.mcatQuestions ?? [])]) { add('text', q.stem); add('text', q.rationale); }
  for (const t of [...(fm.explainer?.takeaways ?? []), ...(fm.films ?? []).flatMap((f) => [...(f.takeaways ?? []), ...(f.note ? [f.note] : [])])]) add('text', t);
  for (const v of Object.values(fm.activity ?? {}).flat()) if (typeof v === 'string') add('text', v);
  for (const s of fm.scientists ?? []) add('scientist', `${s.contribution} ${s.story ?? ''} ${s.profileSourceAnchor}`);
  for (const s of fm.simulations ?? []) add('interactive', `${s.attribution} ${s.caption ?? ''}`);
  for (const i of fm.images ?? []) add('figure', `${i.credit ?? ''} ${i.alt}`);
  for (const f of filmsOf(fm)) {
    const file = join(ROOT, 'public', f.captions.replace(/^\//, ''));
    if (existsSync(file)) add(`film:${f.id}`, yearsToDigits(captionText(readFileSync(file, 'utf8'))));
  }
  return parts;
}

/** True when a full reference answers for a short form. */
export function answers(ref, study) {
  // "Damschen EI" and "van de Groep S" to the surname; "Rayleigh, Lord" to Rayleigh.
  const first = fold(String(ref.authors?.[0] ?? '').split(',')[0].replace(/\s+\p{Lu}[\p{Lu}-]{0,3}$/u, ''));
  const inMatch = (ref.match ?? []).some((m) => fold(m).includes(fold(study.surname)) && (!study.year || m.includes(study.year)));
  return inMatch || (first === fold(study.surname) && (!study.year || String(ref.year) === study.year.slice(0, 4)));
}

/* A study a film uses without naming it: "In one study, six healthy men...", "researchers recorded from two cells". */
const UNNAMED = /\b(?:(?:in )?(?:one|a|another|this|that|the|each|a real) (?:\w+ )?(?:study|trial|survey|experiment)\b|(?:researchers|scientists|investigators|a team|doctors) (?:\w+ )?(?:measured|recorded|tested|tracked|followed|asked|counted|compared|found|showed|scanned|gave|put|used|watched|sent|studied|worked out|combined|had)\b)/i;

/** Every study and outside source a lesson names, once each, with the places it is named and its full reference if there is one. */
export function collect(lesson) {
  const aside = setAside(lesson.slug);
  const refs = referencesOf(lesson.slug);
  const found = new Map();
  for (const part of proseOf(lesson)) {
    for (const s of studiesIn(part.text)) {
      const key = `${fold(s.surname)}|${s.year.slice(0, 4)}`;
      const e = found.get(key) ?? { kind: 'study', name: s.form, surname: s.surname, others: s.others, year: s.year.slice(0, 4), sentence: s.sentence, where: new Set() };
      e.where.add(part.where);
      found.set(key, e);
    }
  }
  // "Kessler and colleagues" with no year is the Kessler 2005 of the same lesson, when there is exactly one.
  for (const [key, e] of [...found]) {
    if (e.year) continue;
    const dated = [...found.values()].filter((o) => o.year && fold(o.surname) === fold(e.surname));
    if (dated.length) { for (const w of e.where) dated[0].where.add(w); found.delete(key); }
  }
  // A film says "Griffith's bacteria" or "Hershey and Chase" and leaves the year to the text. It names the same study.
  for (const part of proseOf(lesson).filter((p) => p.where.startsWith('film:'))) {
    for (const e of found.values()) {
      if (e.surname.length > 1 && new RegExp(`(?<![\\p{L}])${e.surname}(?![\\p{L}])`, 'u').test(part.text)) e.where.add(part.where);
    }
  }
  const src = `${JSON.stringify(lesson.fm)}\n${lesson.body}`.replace(/\\n/g, '\n');
  const links = linksIn(src).map((l) => ({ ...l, reference: refs.find((r) => (r.doi && fold(l.url).includes(fold(r.doi))) || r.url === l.url)?.id ?? '' }));
  const studies = [...found.values()].map((e) => ({ ...e, where: [...e.where], reference: refs.find((r) => answers(r, e))?.id ?? '' }));
  const unnamed = [];
  for (const part of proseOf(lesson).filter((p) => p.where.startsWith('film:'))) {
    const at = sentencesOf(part.text).find((x) => UNNAMED.test(x));
    if (at && !studies.some((s) => s.where.includes(part.where))) unnamed.push({ where: part.where, sentence: at.trim(), reference: refs.find((r) => r.usedIn?.includes(part.where))?.id ?? '' });
  }
  return { slug: lesson.slug, course: lesson.course, studies: studies.filter((s) => !aside.has(studyName(s))), links, unnamed: unnamed.filter((u) => !aside.has(studyName(u))) };
}
