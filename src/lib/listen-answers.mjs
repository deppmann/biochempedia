/* Folded answers, read aloud (Chris, 2026-12-22, asked whether to add the answers to the Listen button for
   every lesson, "a short pause, then the answer": "go ahead and make the extra recordings. I think that'll be
   helpful on the site").

   A lesson asks ("Predict. ...", a Design problem) and keeps its answer in a <details> fold. The player used
   to skip every fold, so a listener heard the question and never the answer. This file holds what the build
   (rehype-listen.mjs, listen-length.ts), the recorder (scripts/listen-render.mjs) and the player
   (listen-player.ts) share about those folds:

     isAnswerLabel   which folds answer a question. Decided by the fold's label, by a short list of patterns;
                     a label the list does not know is NOT read. scripts/test-listen-answers.mjs names every
                     label on the site that is left out, so a new one is noticed.
     thinkSeconds    how long the player waits before it opens the fold and reads
     CUES            the short spoken line before an answer, one shared clip each (/listen/shared/<hash>.mp3)
     answerSpeech    the answer's text as a voice should say it: "=" as "equals", "10^-3" as "10 to the minus 3",
                     "8 mV" as "8 millivolts". ANSWERS ONLY: the lesson's other paragraphs were recorded before
                     this existed, their clips are tied to their exact text, and none may change.

   Imports nothing, so the browser, the build and plain Node can all load it. */

/* ---- which folds ------------------------------------------------------------------------------------- */

const ANSWER_LABELS = [
  /^check\b/i,                             // Check your prediction, Check your calculation, Check, Check the dose …
  /^answers?\b/i,                          // Answer, Answers to question 2
  /^one (?:good )?answer\b/i,              // One answer, One good answer
  /^one way to\b/i,                        // One way to do it (a Design problem), One way to test it …
  /^work it (?:through|out)\b/i,
  /^test your prediction\b/i,
  /^(?:test, then|calculate and) check\b/i,
  // The open questions of the sociology courses (2026-12-26): a model answer, one of several good ones.
  /^what (?:a (?:careful|fair)|an) answer (?:sounds|looks) like\b/i,
  /^what (?:one|each side|you) might\b/i,
  /^what each side can use$/i,
  /^what to (?:look for|expect when you check)$/i,
  /^three questions that could surprise you$/i,
  /^one (?:student['’]s answer|example)$/i,
  /^how the two cases can sound$/i,
];

/** True when a fold with this label answers the question above it. Anything unknown is false. */
export const isAnswerLabel = (label) => {
  const l = String(label ?? '').replace(/\s+/g, ' ').trim();
  return ANSWER_LABELS.some((re) => re.test(l));
};

/** "One way to do it": one possible answer, not the answer. */
const isOneWay = (label) => /^(?:one (?:way|good|answer|example|student)|what (?:a|an|one|each side|you)|three questions|how the two cases)\b/i.test(String(label ?? '').trim());

/** Seconds to think before the answer: a design needs a little longer than a prediction. */
export const thinkSeconds = (label) => (isOneWay(label) ? 10 : 6);

/** What the player says before the answer. Recorded once for the whole site. */
export const CUES = { answer: 'Here’s the answer.', way: 'Here’s one way to do it.' };
export const cueFor = (label) => (isOneWay(label) ? 'way' : 'answer');
/** The folder of the shared clips, beside the lessons' own: /listen/shared/<hash>.mp3 */
export const SHARED = 'shared';
/** About how long a cue lasts, for the time left. */
export const CUE_SEC = 1.6;

/* ---- how an answer is said ---------------------------------------------------------------------------- */

const SUP = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁺': '+', '⁻': '-', 'ᵃ': 'a', 'ᵇ': 'b', 'ᶜ': 'c', 'ᵈ': 'd', 'ⁿ': 'n', 'ˢ': 's', 'ˣ': 'x', 'ʸ': 'y' };
const SUB = { '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9', '₊': '+', '₋': '-', 'ᵢ': 'i', 'ₐ': 'a', 'ₘ': 'm', 'ₙ': 'n', 'ₓ': 'x' };
const run = (map) => new RegExp(`[${Object.keys(map).join('')}]+`, 'g');
const SUPS = run(SUP), SUBS = run(SUB);

const GREEK = { α: 'alpha', β: 'beta', γ: 'gamma', δ: 'delta', ε: 'epsilon', ζ: 'zeta', η: 'eta', θ: 'theta', κ: 'kappa', λ: 'lambda', μ: 'mu', µ: 'mu', ν: 'nu', π: 'pi', ρ: 'rho', σ: 'sigma', τ: 'tau', φ: 'phi', χ: 'chi', ψ: 'psi', ω: 'omega', Δ: 'delta', Σ: 'the sum of', Φ: 'phi', Ψ: 'psi', Ω: 'omega' };
const IONS = { Ca: 'calcium', Mg: 'magnesium', Na: 'sodium', K: 'potassium', Cl: 'chloride', 'HCO_{3}': 'bicarbonate' };
const NAMES = [...new Set(Object.values(GREEK))].join('|');

/* Units, [one, many]. The first list is safe wherever it stands; the second only straight after a number. */
const UNITS = {
  mV: ['millivolt', 'millivolts'], kV: ['kilovolt', 'kilovolts'], pA: ['picoamp', 'picoamps'], nA: ['nanoamp', 'nanoamps'], 'µA': ['microamp', 'microamps'],
  'MΩ': ['megohm', 'megohms'], 'GΩ': ['gigohm', 'gigohms'], 'kΩ': ['kilohm', 'kilohms'], pF: ['picofarad', 'picofarads'], nF: ['nanofarad', 'nanofarads'], 'µF': ['microfarad', 'microfarads'],
  pS: ['picosiemens', 'picosiemens'], nS: ['nanosiemens', 'nanosiemens'], mS: ['millisiemens', 'millisiemens'],
  ms: ['millisecond', 'milliseconds'], 'µs': ['microsecond', 'microseconds'],
  nm: ['nanometer', 'nanometers'], 'µm': ['micrometer', 'micrometers'], mm: ['millimeter', 'millimeters'], cm: ['centimeter', 'centimeters'], km: ['kilometer', 'kilometers'],
  kg: ['kilogram', 'kilograms'], mg: ['milligram', 'milligrams'], 'µg': ['microgram', 'micrograms'], ng: ['nanogram', 'nanograms'],
  mL: ['milliliter', 'milliliters'], 'µL': ['microliter', 'microliters'], dL: ['deciliter', 'deciliters'], nL: ['nanoliter', 'nanoliters'],
  mM: ['millimolar', 'millimolar'], 'µM': ['micromolar', 'micromolar'], nM: ['nanomolar', 'nanomolar'], pM: ['picomolar', 'picomolar'],
  mmol: ['millimole', 'millimoles'], 'µmol': ['micromole', 'micromoles'], nmol: ['nanomole', 'nanomoles'], pmol: ['picomole', 'picomoles'], mol: ['mole', 'moles'],
  mOsm: ['milliosmole', 'milliosmoles'], kJ: ['kilojoule', 'kilojoules'], kcal: ['kilocalorie', 'kilocalories'], kDa: ['kilodalton', 'kilodaltons'],
  mmHg: ['millimeter of mercury', 'millimeters of mercury'], kPa: ['kilopascal', 'kilopascals'], MPa: ['megapascal', 'megapascals'], kHz: ['kilohertz', 'kilohertz'], Hz: ['hertz', 'hertz'], dB: ['decibel', 'decibels'],
  mN: ['millinewton', 'millinewtons'], pN: ['piconewton', 'piconewtons'], cd: ['candela', 'candelas'],
};
const AFTER_NUMBER = {
  s: ['second', 'seconds'], sec: ['second', 'seconds'], min: ['minute', 'minutes'], h: ['hour', 'hours'], hr: ['hour', 'hours'], m: ['meter', 'meters'], g: ['gram', 'grams'], L: ['liter', 'liters'],
  M: ['molar', 'molar'], V: ['volt', 'volts'], J: ['joule', 'joules'], W: ['watt', 'watts'], Da: ['dalton', 'daltons'], 'Å': ['angstrom', 'angstroms'], 'Ω': ['ohm', 'ohms'],
  bp: ['base pair', 'base pairs'], kb: ['kilobase', 'kilobases'], Mb: ['megabase', 'megabases'], deg: ['degree', 'degrees'], ha: ['hectare', 'hectares'], ft: ['foot', 'feet'],
};
const ALL = { ...UNITS, ...AFTER_NUMBER };
const alt = (o) => Object.keys(o).sort((a, b) => b.length - a.length).join('|');
const EDGE = String.raw`(?![\p{L}\p{N}_^])`;
const NUM = String.raw`\d[\d,]*(?:\.\d+)?`;
const POWER = String.raw`(?:\^\{([23])\})?`;
const squared = (p) => (p === '2' ? 'square ' : p === '3' ? 'cubic ' : '');
const PER_UNIT = new RegExp(String.raw`(?:\s*\/\s*|\s+per\s+)(${alt(ALL)})${POWER}${EDGE}`, 'gu');
const NUM_UNIT = new RegExp(String.raw`((?<![\p{L}\p{N}.])${NUM}|(?<=\d)\^\{-?\d+\})(\s?)(${alt(ALL)})${POWER}${EDGE}`, 'gu');
const BARE_UNIT = new RegExp(String.raw`(?<![\p{L}\p{N}_^])(${alt(UNITS)})${POWER}${EDGE}`, 'gu');
const INVERSE = new RegExp(String.raw`(?<![\p{L}\p{N}])(${alt(ALL)})\^\{-([12])\}`, 'gu');
const FRACTIONS = { '1/2': 'one half', '1/3': 'one third', '2/3': 'two thirds', '1/4': 'one quarter', '3/4': 'three quarters' };
const GLYPH_FRACTIONS = { '½': 'one half', '¼': 'one quarter', '¾': 'three quarters', '⅓': 'one third', '⅔': 'two thirds' };

/** A power: "squared", "cubed" or "to the …". Ten keeps "to the 3". */
const power = (base, x) => {
  const e = x.replace(/^\((.*)\)$/, '$1').trim();
  if (e === '*') return ' star';
  if (/^(?:st|nd|rd|th)$/.test(e)) return e;
  if (base !== '10' && e === '2') return ' squared';
  if (base !== '10' && e === '3') return ' cubed';
  return ` to the ${e.replace(/^-/, 'minus ').replace(/^\+/, '')}`;
};

/**
 * An answer's text as it should be spoken. `text` is the block's own text with superscripts written ^{…}
 * and subscripts _{…} (rehype-listen.mjs writes them so for answers).
 */
export function answerSpeech(text) {
  let t = ` ${String(text)} `
    .replace(/[\u200b\u2060\ufeff]/g, '').replace(/\u00a0|\u202f|\u2009/g, ' ')
    .replace(/[▮▯█░■□]+/g, ' ')                              // bars drawn with characters
    .replace(SUPS, (r) => `^{${[...r].map((c) => SUP[c]).join('')}}`)
    .replace(SUBS, (r) => `_{${[...r].map((c) => SUB[c]).join('')}}`)
    .replace(/(?<=[\p{L}\p{N})])\u2212(?=[\p{L}\p{N}(])/gu, ' minus ')
    .replace(/[\u2212\u2010\u2011]/g, '-')
    .replace(/μ/g, 'µ')
    .replace(/(?<=\p{Lu})\^\{([a-z]{1,2})\/(\p{L})\}/gu, '^{$1}/$2')             // A^y/a: rehype-sub-sup raises the "y/a" whole
    // powers written on the keyboard: 10^-3, e^(−2), h^2, (3/4)^n
    .replace(/\s?\^\s?(\([^()]*\)|[-+]?[\p{L}\p{N}]+(?:\.\d+)?)/gu, (_, x) => `^{${x.replace(/^\((.*)\)$/, '$1')}}`)
    .replace(/\^\{([^{}]*)\}/g, (_, x) => `^{${x.trim()}}`);

  t = t
    .replace(/\+\s?\/\s?\+/g, ' plus plus ').replace(/\+\s?\/\s?-/g, ' plus minus ').replace(/(?<=[\p{L}\s(])-\s?\/\s?-/gu, ' minus minus ')   // genotypes
    .replace(INVERSE, (_, u, p) => ` per ${p === '2' ? 'square ' : ''}${ALL[u][0]}`)
    // ions by their names: the voice reads Ca and CO as words
    .replace(/(?<![\p{L}\p{N}])(Ca|Mg|Na|K|Cl|HCO_\{3\})(?:\^\{(?:2?\+|-)\}|2?\+(?![\p{L}\p{N}]))/gu, (_, i) => IONS[i])
    // charges: Ca2+, Na+, Cl-, NAD+ (a sign at the end of a superscript)
    .replace(/\^\{(\d*)([+-])\}/g, (_, n, s) => ` ${n}${n ? ' ' : ''}${s === '+' ? 'plus' : 'minus'} `)
    .replace(/(?<=\p{L}\d?)\+(?=[\s,.;:)\]\/])/gu, ' plus')
    // strands and other primes: 5′-AUG…-3′
    .replace(/(?<![\d.])([35])’(?=-|[\s.,;:)]|[ACGTU]{2})/g, '$1′')
    .replace(/(\p{L}|\d)[′']-?(?=[\s,.;:)\-]|[ACGTU]{2})/gu, '$1 prime ').replace(/-(?=[35] prime)/g, ' ')
    .replace(/ΔG\s?°\s?[′'’]?|ΔG_\{0\}/g, (m) => ` delta G naught${/[′'’]/.test(m) ? ' prime' : ''} `)
    .replace(/°\s?C\b/g, ' degrees Celsius').replace(/°\s?F\b/g, ' degrees Fahrenheit').replace(/°/g, ' degrees')
    // letters of a sequence, one by one; hyphens, or the voice says a lone A as "uh"
    .replace(/(?<![\p{L}\p{N}])[ACGTU]{3,}(?![\p{L}\p{N}])/gu, (s) => [...s].join('-'))
    .replace(/NAD\(P\)H/g, 'NADPH').replace(/NAD\(P\)/g, 'NADP')
    // units, before letters are touched
    .replace(PER_UNIT, (m, u, p, at, all) => (/[\p{L}\p{N}})]\s*$/u.test(all.slice(0, at)) ? ` per ${squared(p)}${ALL[u][0]}` : m))
    .replace(NUM_UNIT, (m, n, _sp, u, p, at, all) => `${n} ${squared(p)}${ALL[u][n === '1' || (/\b(?:an?|the|its|this|each) $/i.test(all.slice(0, at)) && /^\s(?!(?:of|that|in|at|is|was|and|or|to|on|for|from|per|with|it|we|you|between|after|before)\b)\p{L}/u.test(all.slice(at + m.length))) ? 0 : 1]}`)   // a 20 nm gap
    .replace(BARE_UNIT, (_, u, p, at, all) => `${squared(p)}${ALL[u][/\d-$/.test(all.slice(0, at)) ? 0 : 1]}`)   // a 10-cm card
    // fractions, ratios and division
    .replace(/(\d)([½¼¾⅓⅔])/g, (_, n, f) => `${n} and ${GLYPH_FRACTIONS[f].replace(/^one half$/, 'a half')}`)
    .replace(/[½¼¾⅓⅔]/g, (f) => ` ${GLYPH_FRACTIONS[f]} `)
    .replace(/(?<![\p{L}\d./])([123]\/[234])(?![\d/]|\.\d)/gu, (m, f) => FRACTIONS[f] ?? m)
    .replace(new RegExp(String.raw`(?<![\p{L}\p{N}/.])(${NUM})\/(${NUM})(?!\/)`, 'gu'), '$1 over $2')
    .replace(/(?<=\))\s?\/\s?(?=[(\p{L}\p{N}])|\/(?=\(|√)/gu, ' divided by ').replace(/ \/ |÷/g, ' divided by ')
    .replace(/(?<=\d):(?=\d(?!\d))/g, ' to ')                // 3:1, 9:3:3:1, never 8:30
    .replace(/\}\/(?=\d)/g, '} divided by ').replace(/\}\/(?=\p{L})/gu, '} ')                        // A^y/A^y, a genotype
    .replace(/(?<![\p{L}\p{N}/}])(\p{L})\/(\p{L})(?![\p{L}\p{N}/])/gu, (m, a, b) => (b === a || b === a.toLowerCase() ? `${a}-${b}` : m))   // a/a, a genotype
    .replace(/(?<![\p{L}\p{N}/}]|\p{L}-)(\p{L}|\d[\d.]*)\/(?=(?:\p{L}|\p{Lu}\p{Ll})(?![\p{L}\p{N}/])(?!\s(?:layers?|cells?|neurons?|pathways?|streams?)\b))|(?<![\p{L}\p{N}/}])(\p{L})\/(?=\d)/gu, (_, a, b) => `${a ?? b} over `)   // L/P, 5/r, 1/Ne, σ/10
    .replace(/(?<=\(.*) \| (?=.*\))/g, ' given ').replace(/\|/g, ' ')          // P(a | b); |A|
    .replace(/(?<=(?<!\p{L})\p{Lu}\d{0,3})\*/gu, ' star').replace(/(?<=\p{L})_(?![\p{L}\p{N}{])/gu, ' blank')   // N*; C_, either allele
    .replace(/\bCl-(?=\s)/g, 'chloride').replace(/(?<=[\s(\[])-(?=\p{Lu})/gu, '').replace(/[{}](?<![\^_]\{)(?<!\^\{[^{}]*\}|_\{[^{}]*\})/g, ' ')
    .replace(/\bcos\(/g, 'cosine of (').replace(/\bsin\(/g, 'sine of (')
    .replace(/√\s?/g, ' the square root of ')
    // ranges and signs
    .replace(/(?<=\d%?)\s?–\s?(?=[\d.])/g, ' to ').replace(/(?<=[\p{L}\p{N}])–(?=[\p{L}\p{N}])/gu, ' ')
    .replace(/(?<=\d)(?<!-\d*)-(?=\d)(?!-\d+-)(?!\d+-\d)/g, ' to ')
    .replace(/±/g, ' plus or minus ')
    .replace(/(?<=[\s(=×,])-\s?(?=[\d.(_]|\p{L}\b)/gu, ' minus ').replace(/(?<=[\s)}])-(?=\s)/g, ' minus ')
    .replace(/^\s+minus\s+(?=\p{Lu})/u, ' ')
    // relations
    .replace(/≈|≅|≃/g, ' is about ').replace(/≤/g, ' is at most ').replace(/≥/g, ' is at least ').replace(/≠/g, ' does not equal ').replace(/∝/g, ' is proportional to ')
    .replace(/\s<\s?(?!-)|<(?=\d)/g, ' is less than ').replace(/\s>\s?|>(?=\d)/g, ' is greater than ').replace(/~\s?(?=\d)/g, 'about ')
    .replace(/=/g, ' equals ').replace(/×|⋅|·/g, ' times ').replace(/(?<=[\d}])\s?x\s?(?=\d)/g, ' times ')
    .replace(/⇌|↔/g, ' in balance with ')
    .replace(/(?<=\d)\s*→\s*(?=\d)/g, ' to ');
  t = t.replace(/→/g, /\splus?\s|\s\+\s/.test(t) ? ' gives ' : ' leads to ')
    .replace(/\s\+\s?|\+(?=\d)/g, ' plus ')
    .replace(/\bln\b/g, 'natural log of').replace(/\blog_?\{?10\}?\b/g, 'log').replace(/\bvs\.?(?=\s)/g, 'versus')
    // powers and subscripts that are left
    .replace(/(?<=(?<!\p{L})[IXOAP])\^\{([A-Za-z]{1,2})\}/gu, '-$1 ')   // alleles: I^A, X^a, O^c
    .replace(/(10|)\^\{([^{}]*)\}/g, (_, b, x) => b + power(b, x))
    .replace(/(?<!\p{L})CO_?\{?2\}?(?!\d)/gu, 'C-O 2 ').replace(/(?<=\p{L})_\{(\d+)\}/gu, ' $1 ').replace(/_\{([^{}]*)\}/g, (_, x) => ` ${x.replace(/^-/, 'minus ')} `)
    .replace(/(?<=[\p{L}\p{N}])_(?=[\p{L}\p{N}])/gu, ' ')
    .replace(/[α-ωΑ-Ωµ]/g, (c) => (GREEK[c] ? ` ${GREEK[c]} ` : c));

  return t
    .replace(/\s+/g, ' ')
    .replace(new RegExp(String.raw`-\s+(?=(?:${NAMES})\b)`, 'g'), ' ').replace(new RegExp(String.raw`\b(${NAMES}) +-(?=[\p{L}\d])`, 'gu'), '$1 ')   // TGF-β, β-lactamase
    .replace(/\b(is about|equals|is less than|is greater than) (?:about|is about) /g, '$1 about ')
    .replace(/\s+([.,;:!?)\]]|’s\b)/g, '$1').replace(/\(\s+/g, '(')
    .replace(/\s+/g, ' ')
    .trim();
}

/** "; about 29 min to read and watch it yourself": the time picker's figure for the whole lesson, said beside
 *  the listening time so the two read as a choice, not a mistake (heartbeat idea, 2026-12-25). Only next to a
 *  narrated length. Used by listen-length.ts (build) and listen-player.ts (browser).
 *  @param {number} readMin @returns {string} */
export const readNote = (readMin) => (readMin > 0 ? `; about ${readMin} min to read and watch it yourself` : '');
