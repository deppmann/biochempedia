/* The fields: how the site stays easy to scan when it covers dozens or hundreds of subjects (Chris,
   2026-12-23: "the design needs to eventually be able to accommodate dozens or even hundreds of
   different topics").

   Up to SUBJECT_LIMIT subjects, the homepage map, the header's Subjects menu and the phone menu list every
   subject. Past that they list these fields, each opening to its subjects, so none of them gets
   longer as subjects are added. A field with no built subject is never shown.

   Adding a subject: its key goes in one field here. scripts/check-subjects.mjs fails if a subject with a
   page is in no field, or in two. A key may wait here before its subject has a course; it shows nowhere until then.

   Plain data and pure functions, no imports, so the check scripts can load it directly. */

/** @type {{ key: string, name: string, subjects: string[] }[]} */
export const FIELDS = [
  { key: 'life', name: 'Life and health', subjects: ['biology'] },
  { key: 'mind', name: 'Mind and society', subjects: ['psychology', 'sociology'] },
  { key: 'matter', name: 'Matter and energy', subjects: ['physics', 'chemistry'] },
  { key: 'math', name: 'Math and data', subjects: ['mathematics'] },
  { key: 'earth', name: 'Earth and space', subjects: [] },
  { key: 'making', name: 'Computing and engineering', subjects: [] },
];

/** The most subjects a list shows one by one. Past this it shows fields. */
export const SUBJECT_LIMIT = 8;

/**
 * How a list of subjects is laid out: one by one, or folded into fields.
 * @template {{ key: string }} S
 * @param {S[]} subjects
 * @param {{ key: string, name: string, subjects: string[] }[]} [fields]
 * @returns {{ mode: 'subjects', subjects: S[] } | { mode: 'fields', fields: { key: string, name: string, subjects: S[] }[] }}
 */
export function layoutSubjects(subjects, fields = FIELDS) {
  if (subjects.length <= SUBJECT_LIMIT) return { mode: 'subjects', subjects };
  const groups = fields.map((f) => ({ key: f.key, name: f.name, subjects: subjects.filter((s) => f.subjects.includes(s.key)) }));
  return { mode: 'fields', fields: groups.filter((g) => g.subjects.length > 0) };
}

/**
 * "biology", "biology and psychology", "biology, psychology and sociology"; past four, "biology,
 * psychology, sociology and 9 more subjects".
 * @param {string[]} names
 */
export function subjectWords(names) {
  const n = names.map((x) => x.toLowerCase());
  const list = n.length > 4 ? [...n.slice(0, 3), `${n.length - 3} more subjects`] : n;
  return list.length < 2 ? list.join('') : `${list.slice(0, -1).join(', ')} and ${list.at(-1)}`;
}
