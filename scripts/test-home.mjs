#!/usr/bin/env node
/**
 * The front door, checked in the built page (dist/index.html). Run after `npm run build`.
 * Rewritten 2026-12-23 with the page: headline and ladder, four goals, films, one subject map, Side Hops.
 *
 * It guards what older links and other pages rely on, and the promises the page makes:
 *  - every anchor an old link points at still lands (#stage, #courses, #lessons, #goals, #students, #wip), and
 *    /#parents, /#teachers and ?role= go to /parents/ and /teachers/;
 *  - "Welcome back" present and hidden until the page's script fills it;
 *  - the h1, the hero search, who directs it (never a name), and the Methods Library;
 *  - no link to a feature that is switched off, no "Coming" subject, no count of what is left or due;
 *  - the ladder opens on high school, and the subject tabs work before paint and with scripts off;
 *  - the map counts every lesson, and with dozens of subjects the page shows fields instead of a longer list.
 */
import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';

const FILE = 'dist/index.html';
if (!existsSync(FILE)) { console.error(`test-home: ${FILE} not found. Run "npm run build" first.`); process.exit(1); }
const html = await readFile(FILE, 'utf8');
const main = html.match(/<main[^>]*>([\s\S]*)<\/main>/)?.[1] ?? '';
const fails = [];
const ok = (cond, msg) => { if (!cond) fails.push(msg); };
const count = (re, s = main) => (s.match(re) ?? []).length;
const flags = await readFile('src/components/home/flags.ts', 'utf8');
const flagOn = (name) => new RegExp(`export const ${name} = true`).test(flags);

ok(main, 'the page has no <main>');
for (const id of ['stage', 'courses', 'lessons', 'goals', 'wip', 'students', 'map', 'hop']) {
  ok(count(new RegExp(`\\sid="${id}"`, 'g')) === 1, `anchor #${id} must appear exactly once in the page body`);
}
const section = (id) => main.match(new RegExp(`<section[^>]*id="${id}"[\\s\\S]*?</section>`))?.[0] ?? '';
const map = section('map'), goals = section('goals');
for (const id of ['stage', 'courses', 'lessons']) ok(map.includes(`id="${id}"`), `#${id} must land on the subject map`);
ok(goals.includes('id="students"'), '#students must land on "What brings you here?"');
ok(!/name="home-role"|data-door=/.test(main), 'the Student / Parent / Teacher switch is gone; nothing asks who the reader is');
// Old addresses of the two sections that moved.
{
  const vm = await import('node:vm');
  const script = [...main.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).find((t) => t.includes("'/parents/'"));
  ok(script, 'the script that sends old section links on is missing');
  const go = (hash, search = '') => { let to = null; vm.runInNewContext(script ?? '', { location: { hash, search, replace: (u) => { to = u; } }, URLSearchParams, Object }); return to; };
  for (const [hash, search, want] of [['#parents', '', '/parents/'], ['#teachers', '', '/teachers/'], ['', '?role=parent', '/parents/'], ['#teachers', '?role=teacher', '/teachers/'], ['', '?role=student', null], ['#stage', '', null], ['#constructor', '?role=toString', null], ['', '', null]])
    ok(go(hash, search) === want, `/${search}${hash} must go to ${want ?? 'nowhere else'} (went to ${go(hash, search)})`);
  ok(existsSync('dist/parents/index.html') && existsSync('dist/teachers/index.html'), '/parents/ and /teachers/ must be built');
}

ok(/<p[^>]*data-resume[^>]*\shidden/.test(main), '"Welcome back" must be in the page and hidden until its script fills it');
ok(/<h1[^>]*id="home-h1"[^>]*>One idea\. <span[^>]*>Every level\.<\/span><\/h1>/.test(main), 'the h1 must be "One idea. Every level."');
ok(main.includes('Directed by a university biologist'), 'the first screen must say who directs the site (without a name)');
ok(/role="search"[^>]*action="\/search\/"/.test(main) && main.includes('Search every lesson'), 'the hero must carry the search box, labelled "Search every lesson"');
// Chris, 2026-11-21: his name is not on the homepage; the credit is on /contributors/ with everyone else.
ok(!main.includes('Deppmann') && main.includes('href="/contributors/"'), 'the homepage must not name its maker; it links /contributors/ instead');
ok(main.includes('href="/methods/"'), 'the homepage must link the Methods Library');
// 2026-12-01 (Chris: "what's absolutely essential"): no "Recently rewritten" shelf (now on /updates/) and no "Things to try".
ok(!/Recently rewritten|Things to try/.test(main), 'the homepage must not carry the rewritten shelf or Things to try');
// The live ladder: photosynthesis first, open on high school, one level showing at a time.
const hh = main.match(/<section class="hh"[\s\S]*?<\/section>/)?.[0] ?? '';
ok(/data-hh-idea="photosynthesis"[^>]*data-hh-first/.test(hh) && !/data-hh-idea="photosynthesis"[^>]*data-pane-rest/.test(hh), 'the ladder must open on photosynthesis');
const ideaBlocks = hh.split(/(?=<div class="hh-idea")/).slice(1);
ok(ideaBlocks.length > 0, 'the ladder has no ideas');
for (const block of ideaBlocks) {
  const id = block.match(/data-hh-idea="([^"]+)"/)?.[1];
  const rungs = [...block.matchAll(/<a class="hh-rung"[^>]*>/g)].map((m) => m[0]);
  const panels = [...block.matchAll(/<div class="hh-panel"[^>]*>/g)].map((m) => m[0]);
  const rank = (t) => Number(t.match(/data-hh-(?:rung|level)="(\d)"/)?.[1]);
  ok(rungs.length >= 3 && rungs.length === panels.length, `${id}: the ladder must have three or more levels, each with its film and lesson`);
  ok(rungs.every((r) => /href="\/lessons\//.test(r)), `${id}: every rung must link its lesson, for readers without scripts`);
  ok(rungs.every((r, i) => i === 0 || rank(rungs[i - 1]) > rank(r)), `${id}: the rungs must run from the deepest level down`);
  const on = rungs.filter((r) => /aria-current="true"/.test(r)), open = panels.filter((t) => !/\shidden/.test(t));
  ok(on.length === 1 && open.length === 1 && rank(on[0]) === rank(open[0]), `${id}: one rung must be chosen, and only its film and lesson shown`);
  if (rungs.some((r) => rank(r) === 2)) ok(rank(on[0] ?? '') === 2, `${id}: the ladder must open on high school`);
}
ok(main.indexOf('id="home-h1"') < main.indexOf('class="hh"') && main.indexOf('class="hh"') < main.indexOf('id="goals"'), 'the ladder must sit beside the headline, before the goals');
// The minutes are the whole lesson, so no step may call them reading or add the film beside them.
ok(!/min read/.test(hh) && /about \d+ min in all, films? included/.test(hh), 'each level must say what its minutes count');
// Four goals, each with links; four films, each with a picture.
ok((goals.match(/class="hg-one"/g) ?? []).length === 4, '"What brings you here?" must have four parts');
ok(((main.match(/<ul class="hf-grid"[\s\S]*?<\/ul>/)?.[0] ?? '').match(/href="\/watch\//g) ?? []).length === 4, 'the film row must have four films');

// The map: one row per subject with a course, a cell per level, and the counts add up to the catalog's.
const F = await import('../src/data/fields.mjs');
const catalog = JSON.parse(await readFile('dist/catalog.json', 'utf8'));
const liveSubjects = [...new Set(catalog.courses.map((c) => c.subject))];
if (liveSubjects.length <= F.SUBJECT_LIMIT) {
  for (const k of liveSubjects) ok(map.includes(`href="/${k}/"`), `the map must have a row for ${k}, linking /${k}/`);
  const cells = [...map.matchAll(/<a class="sm-cell" href="([^"]+)"[^>]*>([\d,]+)</g)].map((m) => [m[1], Number(m[2].replace(/,/g, ''))]);
  const total = catalog.courses.reduce((n, c) => n + c.units.reduce((t, u) => t + u.lessons.length, 0), 0);
  ok(cells.reduce((n, c) => n + c[1], 0) === total, `the map's lessons (${cells.reduce((n, c) => n + c[1], 0)}) must add up to the catalog's (${total})`);
  const courses = await readFile('dist/courses/index.html', 'utf8');
  for (const [href] of cells) ok(liveSubjects.includes(href.match(/subject=([a-z-]+)#/)?.[1]) && courses.includes(`id="${href.split('#')[1]}"`), `the map links ${href}, which is not a level on /courses/`);
}
// Dozens or hundreds of subjects (Chris, 2026-12-23): the page shows at most the fields, whatever the number.
{
  const many = (n) => Array.from({ length: n }, (_, i) => ({ key: `s${i}`, name: `Subject ${i}` }));
  const fields = F.FIELDS.map((f, i) => ({ ...f, subjects: many(300).filter((_, k) => k % F.FIELDS.length === i).map((s) => s.key) }));
  ok(F.layoutSubjects(many(F.SUBJECT_LIMIT)).mode === 'subjects', `${F.SUBJECT_LIMIT} subjects are listed one by one`);
  for (const n of [F.SUBJECT_LIMIT + 1, 60, 300]) {
    const l = F.layoutSubjects(many(n), fields);
    ok(l.mode === 'fields' && l.fields.length <= F.FIELDS.length && l.fields.reduce((t, f) => t + f.subjects.length, 0) === n, `${n} subjects must fold into at most ${F.FIELDS.length} fields and lose none`);
  }
  ok(F.layoutSubjects(many(20), [{ key: 'a', name: 'A', subjects: many(20).map((s) => s.key) }, { key: 'b', name: 'B', subjects: [] }]).fields.length === 1, 'an empty field is never shown');
  ok(F.subjectWords(['Biology']) === 'biology' && F.subjectWords(['Biology', 'Psychology', 'Sociology']) === 'biology, psychology and sociology' && F.subjectWords(['A', 'B', 'C', 'D', 'E', 'F']) === 'a, b, c and 3 more subjects', 'the subject list in the headline text must stay short');
}

const site = await readFile('src/data/site-flags.ts', 'utf8');
const plannerOn = /export const PLANNER_TILE = true/.test(site);
for (const off of [...(plannerOn ? [] : ['/plan/']), '/teach/syllabus/', '/curious/']) ok(!main.includes(`href="${off}`), `the homepage must not link ${off} (off, or not what the page says it is)`);
if (!/export const IDEAS_LINK = true/.test(site)) ok(!html.includes('href="/ideas/"'), 'IDEAS_LINK is off, so no page chrome may link /ideas/');
if (!flagOn('CALENDAR_LINK')) ok(!main.includes('/calendar/'), 'CALENDAR_LINK is off, so the page must not link the calendar');
else ok((await readFile('dist/parents/index.html', 'utf8')).includes('href="/calendar/parent/"'), 'CALENDAR_LINK is on (approved 2026-11-22), so /parents/ must link /calendar/parent/');
// The page hands off to the on-device matcher by a plain link: no box here, so nothing pasted can travel.
ok(main.includes('href="/teach/match/"') && !main.includes('<textarea'), 'the homepage must link /teach/match/ and carry no syllabus box of its own');
ok(!main.includes('href="/start/'), 'the homepage must not link /start/');

// Coming subjects are named, never links.
ok(!new RegExp(`href="/(${['chemistry', 'physics', 'mathematics', 'psychology', 'sociology'].filter((k) => !liveSubjects.includes(k)).join('|') || '-'})/`).test(main) && !/>Coming</.test(main), 'a coming subject must not be on the page');
// Calm: the homepage says what was done, never what is left or due.
const scripts = (await Promise.all((existsSync('dist/_astro') ? await readdir('dist/_astro') : [])
  .filter((f) => /^index\.astro.*\.js$|client.*\.js$/.test(f)).map((f) => readFile(`dist/_astro/${f}`, 'utf8')))).join('\n');
// The Side Hops of the day are left out: they are prose that changes daily, and one may say "to go" in a sentence
// (a psychology card did on 2026-12-29, which failed every build made that day).
const hopAt = main.indexOf('id="hop"'), hopEnd = main.indexOf('id="wip"');
ok(hopAt > 0 && hopEnd > hopAt, 'the Side Hops (#hop) must sit just before #wip, so the check below can leave them out');
const chrome = main.slice(0, hopAt) + main.slice(hopEnd);
for (const [re, what] of [[/min left/, '"min left"'], [/questions? to review/, '"N questions to review"'], [/\bto go\b/, '"to go"']]) {
  ok(!re.test(chrome) && !re.test(scripts), `the homepage must not count what is left or due (${what})`);
}

// 2026-12-16: the subject switch is a remembered choice, not an address. Nothing on the page writes ?subject=,
// the old address is redirected (worker/index.js; the page's own script does it where the worker is not in front),
// and the choice is applied before first paint from the shared preferences.
{
  const vm = await import('node:vm');
  const { readdir: ls } = await import('node:fs/promises');
  // (/courses/?subject= is that page's own filter, which the map's cells use.)
  ok(!/(?<!\/courses\/)\?subject=/.test(main), 'no link or script in the homepage body may carry ?subject=, except to /courses/');
  const walkSrc = async (dir) => (await Promise.all((await ls(dir, { withFileTypes: true })).map((e) => (e.isDirectory() ? walkSrc(`${dir}/${e.name}`) : [`${dir}/${e.name}`])))).flat();
  for (const f of (await walkSrc('src')).filter((f) => /\.(astro|ts|mjs|js)$/.test(f))) {
    const t = await readFile(f, 'utf8');
    for (const [i, line] of t.split('\n').entries()) {
      if (/["'`(=]\/\?subject=/.test(line)) fails.push(`${f}:${i + 1} links /?subject= (a subject has its own page, /<key>/)`);
    }
  }
  const built = await Promise.all((existsSync('dist/_astro') ? await readdir('dist/_astro') : []).filter((f) => f.endsWith('.js')).map(async (f) => [f, await readFile(`dist/_astro/${f}`, 'utf8')]));
  const pool = [...built.map(([, t]) => t), ...[...html.matchAll(/<script type="module">([\s\S]*?)<\/script>/g)].map((m) => m[1])];
  const switchJs = pool.filter((t) => t.includes('data-subject-switch')).join('\n');
  ok(switchJs, 'the subject switch script is not in the build');
  ok(!/searchParams\.(set|append|delete)\(["'`]subject/.test(switchJs) && !/replaceState/.test(switchJs), 'the subject switch must not write the address');
  ok(/stemhop:subject/.test(switchJs) && /data-subject-zone/.test(switchJs) && /data-home-subject/.test(switchJs),
    'the switch must color its zones and tell the ladder (stemhop:subject), starting from data-home-subject');
  ok(pool.some((t) => t.includes('stemhop:prefs:v1') && /subject/.test(t)),
    'the switch must save its choice in the shared preferences (stemhop:prefs:v1, field subject)');
  const ladderJs = pool.filter((t) => t.includes('data-hh-idea')).join('\n');
  ok(ladderJs, 'the hero ladder script is not in the build');
  ok(/stemhop:subject/.test(ladderJs) && !/location\.search/.test(ladderJs) && !/URLSearchParams/.test(ladderJs), 'the hero ladder must follow the stemhop:subject event and not read the address');
  const lists = [...main.matchAll(/<input[^>]*name="home-subject"[^>]*>/g)].map((m) => m[0].match(/value="([a-z-]+)"/)?.[1]);
  const rows = [...hh.matchAll(/data-hh-of="([a-z-]+)"/g)].map((m) => m[1]);
  if (lists.length > 1) {
    ok(new Set(rows).size === lists.length && lists.every((k) => rows.includes(k)), `the ladder's ideas (${[...new Set(rows)]}) and the subject tabs (${lists}) must cover the same subjects`);
    const script = [...main.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).find((t) => t.includes('data-home-subject'));
    const css = [...main.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)].map((m) => m[1]).find((t) => t.includes('data-home-subject'));
    ok(script && script.includes('stemhop:prefs:v1') && /\.subject/.test(script) && script.includes('biochempedia:progress:v1'), 'the pre-paint script must read the preference (stemhop:prefs:v1) and the last lesson');
    ok(css, 'the pre-paint rules are missing');
    for (const k of lists.slice(1)) ok(css && css.includes(`html[data-home-subject="${k}"]`), `no pre-paint rule for subject ${k}`);
    // The other subjects start folded by the stylesheet (data-pane-rest), never by the hidden attribute: the site-wide
    // [hidden] rule always wins, so a hidden pane could not be shown before first paint.
    const panes = [...main.matchAll(/<[a-z0-9]+\s[^>]*(?:data-subj-pane|data-hh-idea)="[^"]*"[^>]*>/g)].map((m) => m[0]);
    ok(panes.length > 0 && panes.every((t) => !/\shidden[\s>=]/.test(t)), 'no subject pane may use the hidden attribute in the built page (use data-pane-rest)');
    ok(!new RegExp(`data-hh-of="${lists[0]}"[^>]*data-hh-first[^>]*data-pane-rest`).test(main) && new RegExp(`data-hh-of="${lists[1]}"[^>]*data-hh-first[^>]*data-pane-rest`).test(main), 'only the other subjects start folded');
    {
      // 2026-12-16: folded unless another subject's radio is checked (scripts off); a browser without :has() folds always.
      const hc = await readFile('src/components/home/home.css', 'utf8');
      ok(/html:not\(\[data-home-subject\]\):not\(:has\(\.subj-pick \.subj-other:checked\)\) \[data-pane-rest\]\s*\{\s*display:\s*none/.test(hc)
        && /@supports not selector\(:has\(\*\)\)\s*\{\s*html:not\(\[data-home-subject\]\) \[data-pane-rest\]\s*\{\s*display:\s*none/.test(hc), 'home.css must fold data-pane-rest panes when no other subject is chosen');
    }
    if (script) {
      // Run the script against a fake page: what does it pick?
      const slugs = JSON.parse(script.match(/L=(\{[^;]*?\}),s=/)?.[1] ?? '{}');
      const psy = lists[1];
      const psyLesson = (slugs[psy] ?? '').trim().split(' ')[0];
      ok(psyLesson, `the script carries no lesson of ${psy}`);
      const run = (store, search = '') => {
        const attrs = {}; let replaced = null;
        const ctx = { localStorage: { getItem: (k) => store[k] ?? null }, location: { search, replace: (u) => { replaced = u; } }, URLSearchParams,
          document: { documentElement: { setAttribute: (k, v) => { attrs[k] = v; } } } };
        vm.runInNewContext(script, ctx);
        return { subject: attrs['data-home-subject'] ?? null, replaced };
      };
      const prefs = (o) => ({ 'stemhop:prefs:v1': JSON.stringify(o) });
      const last = (slug) => ({ 'biochempedia:progress:v1': JSON.stringify({ last: slug }) });
      ok(run({}).subject === null, 'with nothing stored the page opens on the first subject');
      ok(run(prefs({ subject: psy })).subject === psy, 'a stored subject must be applied before paint');
      ok(run(prefs({ subject: lists[0] }), '').subject === null, 'a stored first subject opens on the first subject');
      ok(run(prefs({ subject: 'chemistry' })).subject === null, 'a stored subject that has no page is ignored');
      ok(run(last(psyLesson)).subject === psy, 'with nothing stored, the subject of the last lesson is the default');
      ok(run({ ...last(psyLesson), ...prefs({ subject: lists[0] }) }).subject === null, 'a stored choice beats the last lesson');
      ok(run({}, `?subject=${psy}`).replaced === `/${psy}/`, 'an old ?subject= address must go to the subject page where the worker is not in front');
      ok(run({}, '?subject=chemistry').replaced === null, 'an unknown ?subject= value is left alone');
      ok(run({ 'stemhop:prefs:v1': '{broken' }).subject === null, 'damaged storage must not break the page');
    }
  }
}

// 2026-12-16 (S4): the subject switch sits right above the live ladder, one native radio group, and works with
// scripts off (the stylesheet shows the checked subject's panes); the pressed pill is right before any script runs.
{
  const vm = await import('node:vm');
  const lists = [...main.matchAll(/<input[^>]*name="home-subject"[^>]*>/g)].map((m) => m[0].match(/value="([a-z-]+)"/)?.[1]);
  if (lists.length > 1) {
    const fs = main.match(/<fieldset[^>]*data-subject-switch[^>]*>[\s\S]*?<\/fieldset>/)?.[0] ?? '';
    ok(fs, 'the subject switch must be a <fieldset data-subject-switch>');
    ok(count(/data-subject-switch/g) === 1 && !/class="subj-btn"|aria-pressed/.test(fs), 'there must be one subject control on the page, made of radios (no pressed buttons)');
    const at = main.indexOf('data-subject-switch'), hhAt = main.indexOf('<section class="hh"');
    ok(at > hhAt && at < main.indexOf('class="hh-idea"'), 'the subject tabs must sit at the top of the ladder card');
    ok(main.indexOf('id="home-h1"') < at, 'the subject switch must come after the hero');
    ok(/<legend[^>]*>Subject<\/legend>/.test(fs), 'the subject group must have the legend "Subject"');
    const radios = [...fs.matchAll(/<input[^>]*>/g)].map((m) => m[0]);
    ok(radios.length === lists.length && radios.every((r) => /type="radio"/.test(r) && /name="home-subject"/.test(r) && /autocomplete="off"/.test(r)), `the switch must be ${lists.length} radios named home-subject, not restored by the browser`);
    ok(lists.every((k, i) => radios[i]?.includes(`id="home-subj-${k}"`) && radios[i].includes(`value="${k}"`)), 'one radio per subject, in the site\u2019s order, with id home-subj-<key>');
    ok(radios.filter((r) => /\schecked/.test(r)).length === 1 && /\schecked/.test(radios[0] ?? ''), 'the first subject must be the one checked in the HTML');
    ok(radios.slice(1).every((r) => /class="subj-other"/.test(r)) && !/class="subj-other"/.test(radios[0] ?? ''), 'the other subjects carry subj-other (the fold rule reads it)');
    // The inline script right after the switch presses the remembered subject before paint.
    const after = main.slice(main.indexOf('</fieldset>', at)).match(/^<\/fieldset>\s*<script>([\s\S]*?)<\/script>/)?.[1];
    ok(after && after.includes('data-home-subject') && after.includes('home-subj-'), 'an inline script right after the switch must check the remembered subject’s radio');
    if (after) {
      const press = (attr) => {
        const els = Object.fromEntries(lists.map((k) => [`home-subj-${k}`, { checked: k === lists[0] }]));
        vm.runInNewContext(after, { document: { documentElement: { getAttribute: (n) => (n === 'data-home-subject' ? attr : null) }, getElementById: (id) => els[id] ?? null } });
        return lists.filter((k) => els[`home-subj-${k}`].checked);
      };
      ok(press(lists[1]).includes(lists[1]), `with <html data-home-subject="${lists[1]}"> the ${lists[1]} radio must be checked before paint`);
      ok(JSON.stringify(press(null)) === JSON.stringify([lists[0]]), 'with nothing remembered the first subject stays checked');
      ok(JSON.stringify(press('chemistry')) === JSON.stringify([lists[0]]), 'an unknown remembered subject changes nothing');
    }
    // Scripts off: the checked radio decides through :has(); the colour follows it in every state.
    const css = [...main.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)].map((m) => m[1]).find((t) => t.includes('data-home-subject')) ?? '';
    for (const k of lists.slice(1)) {
      for (const sel of ['[data-hh-idea]', '[data-subj-pane]']) {
        ok(css.includes(`html:not([data-subj-js]):has(#home-subj-${k}:checked) ${sel}:not(`), `scripts off: no rule hides the other subjects’ ${sel} when ${k} is checked`);
      }
      // A selector the browser does not know drops its whole rule: the :has() rules stand apart from the pre-paint ones.
      for (const rule of css.split('}')) ok(!(rule.includes(':has(') && rule.includes('html[data-home-subject')), 'the pre-paint rules and the :has() rules must be separate rules');
    }
    for (const k of lists) ok(css.includes(`.home:has(#home-subj-${k}:checked) [data-subject-zone] { --subj: var(--subj-${k}); }`), `the zones must take ${k}’s colour when it is checked`);
    // The pressed pill comes from the stylesheet (checked radio), not from a script placing it.
    const hc = await readFile('src/components/home/home.css', 'utf8');
    ok(/\.subj-opt input:checked \+ span \{[^}]*background: var\(--subj-own\)/.test(hc), 'the checked option must be filled by the stylesheet, before any script');
    ok(/\.subj-pick:not\(\[data-pill\]\) \.subj-pill \{\s*display: none/.test(hc), 'the sliding pill must stay out of sight until its script has placed it');
    ok(lists.every((k) => fs.includes(`--subj-own: var(--subj-${k})`)), 'each option must carry its own subject colour');
    // The pre-paint script marks scripts as on, so the :has() rules give way to the parts' own scripts.
    const pre = [...main.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).find((t) => t.includes('biochempedia:progress:v1')) ?? '';
    ok(pre.includes("setAttribute('data-subj-js'"), 'the pre-paint script must set data-subj-js');
  }
}

// 2026-12-16 (S5): "Side Hops of the day" follows the subject. The pick: day d shows card d mod N of the chosen
// subject's own list (N = that subject's count) and the next four, the same for everyone that day; a subject with
// no cards falls back to every subject's list and says so. The rule (hop-pick.ts) is run here in a VM.
let hopCounts = '';
{
  const vm = await import('node:vm');
  const { stripTypeScriptTypes } = await import('node:module');
  const lists = [...main.matchAll(/<input[^>]*name="home-subject"[^>]*>/g)].map((m) => m[0].match(/value="([a-z-]+)"/)?.[1]);
  const src = stripTypeScriptTypes(await readFile('src/components/home/hop-pick.ts', 'utf8')).replace(/^export /gm, '');
  const R = {};
  vm.runInNewContext(`${src}\nR.dayNumber = dayNumber; R.dayPick = dayPick; R.poolFor = poolFor; R.poolLabel = poolLabel;`, { R, Date, Math, Array });
  const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  // The day number: stable through the day, one more the next day.
  ok(R.dayNumber(new Date(2026, 11, 16, 0, 0, 1)) === R.dayNumber(new Date(2026, 11, 16, 23, 59, 59)), 'the day number must not change during a day');
  ok(R.dayNumber(new Date(2026, 11, 17, 0, 0, 1)) === R.dayNumber(new Date(2026, 11, 16, 12)) + 1, 'the day number must go up by one each day');
  ok(same(R.dayPick(5, 0, 5), []) && same(R.dayPick(7, 3, 5), [1, 2, 0]), 'a list shorter than the carousel shows each card once');
  const fake = [{ subject: 'biology', t: 1 }, { subject: 'psychology', t: 2 }, { subject: 'biology', t: 3 }];
  const fb = R.poolFor('sociology', fake);
  ok(fb.all === true && fb.hops.length === 3 && R.poolLabel('Sociology', true) === 'from every subject', 'a subject with no cards falls back to every subject’s cards and says "from every subject"');
  const own = R.poolFor('psychology', fake);
  ok(own.all === false && same(own.hops.map((h) => h.t), [2]) && R.poolLabel('Psychology', false) === 'psychology', 'a subject with cards uses only its own, named in the heading');

  const shc = main.match(/<section class="shc"[\s\S]*?<\/section>/)?.[0] ?? '';
  const json = shc.match(/<script type="application\/json" data-shc-data>([\s\S]*?)<\/script>/)?.[1];
  ok(json, 'the Side Hops block must carry its cards as JSON');
  const built = json ? JSON.parse(json) : { pools: [] };
  if (lists.length > 1) {
    ok(same(built.pools.map((p) => p.key), lists), `the Side Hops must have one pool per subject (${lists}), found ${built.pools.map((p) => p.key)}`);
    const counts = [];
    for (const [k, p] of built.pools.entries()) {
      counts.push(`${p.key} ${p.n}`);
      ok(!p.all && p.n > 0, `${p.key} has no Side Hops of its own on the homepage`);
      ok(p.base === `/hop-of-the-day/${p.key}/`, `${p.key}'s cards must be fetched from /hop-of-the-day/${p.key}/`);
      ok(p.hops.every((h) => h.subject === p.key), `every card shown for ${p.key} must be from ${p.key}`);
      ok(same(p.hops.map((h) => h.i), R.dayPick(built.day, p.n, 5)), `${p.key}: the built five must be cards day mod ${p.n} onward`);
      // Several days, both subjects: the pick is the day's card of that subject's own list and the next four.
      for (const d of [0, 1, built.day, built.day + 1, built.day + p.n, 20000 + p.n - 1, 123456]) {
        ok(same(R.dayPick(d, p.n, 5), Array.from({ length: Math.min(5, p.n) }, (_, j) => (d + j) % p.n)), `${p.key}, day ${d}: the pick must be card ${d} mod ${p.n} and the next four`);
      }
      const dir = `dist/hop-of-the-day/${p.key}`;
      const files = existsSync(dir) ? (await readdir(dir)).filter((f) => /^\d+\.json$/.test(f)) : [];
      ok(files.length === p.n, `${dir} must hold one file per ${p.key} card (${p.n}), found ${files.length}`);
      for (const i of [0, p.n - 1, ...R.dayPick(built.day, p.n, 5)]) {
        const f = `${dir}/${i}.json`;
        const h = existsSync(f) ? JSON.parse(await readFile(f, 'utf8')) : null;
        ok(h && h.i === i && h.subject === p.key, `${f} must be card ${i} of ${p.key}`);
      }
      // The heading names the subject; scripts off, the stylesheet shows the checked subject's card and label.
      ok(new RegExp(`class="shc-subj"[^>]*data-subj-pane="${p.key}"${k > 0 ? '[^>]*data-pane-rest' : '(?![^>]*data-pane-rest)'}[^>]*> · ${p.key}<`).test(shc), `the Side Hops heading must name ${p.key} ("Side Hops of the day · ${p.key}")`);
      ok(new RegExp(`<article class="shc-card"[^>]*data-subj-pane="${p.key}"`).test(shc), `the page must hold today's ${p.key} card for readers without scripts`);
    }
    const ids = [...shc.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
    ok(new Set(ids).size === ids.length, 'the Side Hops cards must not repeat an id');
    hopCounts = ` Side Hops by subject: ${counts.join(', ')}.`;
    const pool = [...(existsSync('dist/_astro') ? await Promise.all((await readdir('dist/_astro')).filter((f) => f.endsWith('.js')).map((f) => readFile(`dist/_astro/${f}`, 'utf8'))) : []), ...[...html.matchAll(/<script type="module">([\s\S]*?)<\/script>/g)].map((m) => m[1])];
    const shcJs = pool.filter((t) => t.includes('data-shc')).join('\n');
    ok(/stemhop:subject/.test(shcJs) && /\.base/.test(shcJs) && !/["'`]\/hop-of-the-day\/\$\{/.test(shcJs), 'the carousel must follow stemhop:subject and fetch from the chosen subject’s files');
  }
}

if (fails.length) { console.error(`test-home: ${fails.length} problem(s)\n - ${fails.join('\n - ')}`); process.exit(1); }
console.log(`test-home: ok (${ideaBlocks.length} ideas on the ladder, ${count(/<a\s/g)} links in the page body, old anchors in place).${hopCounts}`);
