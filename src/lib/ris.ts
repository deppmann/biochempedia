/* A lesson's references as one RIS file, the format Zotero, EndNote and Mendeley all import (heartbeat idea,
   2026-12-25). It is written into the page as a data: link, not as a file per lesson: the site is close to
   Cloudflare's limit on static files (scripts/assets-ignore.mjs), and a link needs no script or server. */
import type { Reference } from './references';

const TYPE: Record<Reference['kind'], string> = { study: 'JOUR', historical: 'JOUR', dataset: 'DATA', report: 'RPRT', book: 'BOOK', web: 'ELEC' };

/** "Van Reen E" -> "Van Reen, E"; a body ("Centers for Disease Control and Prevention") keeps its name (inner commas dropped) and ends in a comma, so no program splits it into first and last names. */
export function risAuthor(name: string): string {
  const m = /^(.+?)\s+(\p{Lu}[\p{Lu}-]{0,4})(?:\s+(Jr|Sr|II|III|IV))?$/u.exec(name.normalize('NFC').trim());
  // Initials are written together ("RA"); a body's last word is never all capitals unless it is an acronym of its own.
  if (m && !/\b(of|for|and|the)\b/i.test(m[1])) return `${m[1]}, ${[...m[2].replace(/-/g, '')].join('.')}.${m[3] ? `, ${m[3]}` : ''}`;
  const body = name.replace(/,/g, '').replace(/\s+/g, ' ').trim();
  return /\s/.test(body) ? `${body},` : body;
}

/** One reference as an RIS record. */
export function risRecord(r: Reference): string {
  const inBook = r.kind === 'book' && !!r.container;
  const type = inBook ? 'CHAP' : (r.kind === 'historical' && !r.container ? 'BOOK' : TYPE[r.kind]);
  const pages = /^([A-Za-z]?\d+)\s*[-–]\s*([A-Za-z]?\d+)$/.exec(r.pages ?? '');
  const rows: [string, string | number | undefined][] = [
    ['TY', type],
    ...r.authors.map((a) => ['AU', risAuthor(a)] as [string, string]),
    ['PY', r.year],
    ['TI', r.title.replace(/[*_`]/g, '')],
    ['T2', r.container],
    ['PB', r.publisher],
    ['VL', r.volume],
    ['IS', r.issue],
    ['SP', pages ? pages[1] : r.pages],
    ['EP', pages?.[2]],
    ['DO', r.doi],
    ['UR', r.url],
  ];
  return [...rows.filter(([, v]) => v !== undefined && v !== '').map(([k, v]) => `${k}  - ${String(v).replace(/\s+/g, ' ').trim()}`), 'ER  - '].join('\r\n');
}

export const risFile = (refs: Reference[]): string => `${refs.map(risRecord).join('\r\n\r\n')}\r\n`;
export const risHref = (refs: Reference[]): string => `data:application/x-research-info-systems;charset=utf-8,${encodeURIComponent(risFile(refs))}`;
