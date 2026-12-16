#!/usr/bin/env node
/**
 * The front door, checked in the built page (dist/index.html). Run after `npm run build`.
 *
 * It guards what older links and other pages rely on, and the promises the page makes:
 *  - the anchors old links point at (#stage, #courses, #lessons, #goals, #wip) and the three doors' addresses;
 *  - the role choice: three native radios in one group, Student checked by default, and the device key;
 *  - "Welcome back" present and hidden until the page's script fills it;
 *  - the hero search, the wordmark as the h1, and one link to the catalog in the page body;
 *  - no link to a feature that is switched off (the study planner, the AI syllabus page); the calendar
 *    link (approved 2026-11-22) only while its flag is on; the syllabus matcher is a link, not a box;
 *  - no count of what is left or due in the page or its script;
 *  - a level row with more than one course gives each course its own first-lesson link.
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
for (const id of ['stage', 'courses', 'lessons', 'goals', 'wip', 'students', 'parents', 'teachers']) {
  ok(count(new RegExp(`\\sid="${id}"`, 'g')) === 1, `anchor #${id} must appear exactly once in the page body`);
}
// The old anchors sit inside the students' door.
const students = main.match(/<section[^>]*id="students"[\s\S]*?<\/section>/)?.[0] ?? '';
for (const id of ['stage', 'courses', 'lessons', 'goals']) ok(students.includes(`id="${id}"`), `#${id} must be inside the students' door`);
ok(!students.includes('id="wip"'), '#wip must sit under every door, not inside one');

const radios = [...main.matchAll(/<input[^>]*type="radio"[^>]*>/g)].map((m) => m[0]).filter((r) => r.includes('name="home-role"'));
ok(radios.length === 3, `the role choice must be three radios named home-role (found ${radios.length})`);
ok(['student', 'parent', 'teacher'].every((v) => radios.some((r) => r.includes(`value="${v}"`))), 'the radios must be student, parent and teacher');
ok(radios.filter((r) => /\schecked/.test(r)).length === 1 && radios.some((r) => r.includes('value="student"') && /\schecked/.test(r)), 'Student must be the one radio checked by default');
ok(/<fieldset[^>]*>\s*<legend>I’m a<\/legend>/.test(main), 'the role choice must be a fieldset with the legend "I’m a"');
ok(main.includes("'stemhop:prefs:v1'"), 'the inline script must read the shared key stemhop:prefs:v1');
for (const role of ['student', 'parent', 'teacher']) ok(count(new RegExp(`data-door="${role}"`, 'g')) === 1, `there must be exactly one ${role} door`);

ok(/<p[^>]*data-resume[^>]*\shidden/.test(main), '"Welcome back" must be in the page and hidden until its script fills it');
// Level rows: one course keeps "First lesson"; more than one course names each course's own first lesson.
for (const row of students.match(/<li class="home-lv"[\s\S]*?(?=<li class="home-lv"|<p class="home-small">Every level)/g) ?? []) {
  const courses = (row.match(/class="home-bc"/g) ?? []).length;
  const starts = (row.match(/class="home-lv-start"/g) ?? []).length;
  const name = row.match(/home-lv-t[^>]*>([^<]*)</)?.[1] ?? '?';
  if (courses > 1) ok(starts === courses && !row.includes('class="home-lv-first"'), `row "${name}" has ${courses} courses, so it must give ${courses} first-lesson links (found ${starts})`);
  else ok(starts === 0, `row "${name}" has one course, so it keeps the single "First lesson" link`);
}
ok((students.match(/<li class="home-lv"/g) ?? []).length > 0, 'the students\u2019 door must have its level rows');
ok(/<h1[^>]*id="home-h1"/.test(main) && /aria-label="STEMhop"|>STEMhop</.test(main.match(/<h1[\s\S]*?<\/h1>/)?.[0] ?? ''), 'the wordmark must be the page h1, named STEMhop');
ok(/role="search"[^>]*action="\/search\/"/.test(main) && main.includes('Search every lesson'), 'the hero must carry the search box, labelled "Search every lesson"');
// 2026-12-05: with two subjects open, each subject card links its own front page (/biology/, /psychology/)
// in place of the one catalog link; with one subject the card links the catalog as before.
const liveSubjects = ((await readFile('dist/index.html', 'utf8')).match(/class="home-bio-top"><h3>[^<]+/g) ?? []).filter((h) => !h.includes('Methods Library')).length;
if (liveSubjects > 1) ok(main.includes('href="/biology/"') && main.includes('href="/psychology/"'), 'each open subject card must link its subject page');
else ok(count(/href="\/courses\/"/g) === 1, `the page body must link the catalog (/courses/) exactly once (found ${count(/href="\/courses\/"/g)})`);
// Chris, 2026-11-21: his name is not on the homepage; the credit is on /contributors/ with everyone else.
ok(!main.includes('Deppmann') && main.includes('href="/contributors/"'), 'the homepage must not name its maker; it links /contributors/ instead');
ok(main.includes('href="/methods/"'), 'the homepage must link the Methods Library');
// 2026-12-01 (Chris: "what's absolutely essential"): no "Recently rewritten" shelf (now on /updates/) and no "Things to try".
ok(!/Recently rewritten|Things to try/.test(main), 'the homepage must not carry the rewritten shelf or Things to try');
// 2026-12-01: the live ladder (HeroLadder.astro) sits above the doors: osmosis first, at three or more levels.
const hh = main.match(/<section class="hh"[\s\S]*?<\/section>/)?.[0] ?? '';
ok(hh.includes('One idea, every level') && /data-hh-pick="osmosis"[^>]*aria-current="true"/.test(hh), 'the hero ladder must open on osmosis');
ok((hh.match(/data-hh-idea="osmosis"[\s\S]*?<\/ol>/)?.[0].match(/class="hh-step"/g) ?? []).length >= 3, 'the hero ladder must show osmosis at three or more levels');
ok(main.indexOf('class="hh"') < main.indexOf('id="students"'), 'the hero ladder must come before the doors');
// 2026-12-02: the minutes are the whole lesson, so no step may call them reading or add the film beside them; each idea has its own line.
ok(!/min read/.test(hh) && /about \d+ min in all, films? included/.test(hh), 'each hero step must say what its minutes count');
for (const [id, from] of [['osmosis', 'from grade 7 up'], ['photosynthesis', 'from ages 5 to 10 up'], ['immunity', 'from high school up']])
  ok(new RegExp(`class="hh-sub"[^>]*data-hh-idea="${id}"[^>]*>The same idea, ${from}\\.`).test(hh), `the line for ${id} must read "${from}"`);
// 2026-12-01: the unbuilt subjects came off the homepage; Biology sits beside the Methods Library.
ok(/Open now/.test(main) && !/home-pill-soon|>Coming</.test(main), 'What is here must show Biology open and no "Coming" subjects');
ok(/class="home-methods"[\s\S]*?href="\/methods\/"/.test(main), 'What is here must carry the Methods Library card, linking /methods/');

const site = await readFile('src/data/site-flags.ts', 'utf8');
const plannerOn = /export const PLANNER_TILE = true/.test(site);
for (const off of [...(plannerOn ? [] : ['/plan/']), '/teach/syllabus/', '/curious/']) ok(!main.includes(`href="${off}`), `the homepage must not link ${off} (off, or not what the page says it is)`);
if (!/export const IDEAS_LINK = true/.test(site)) ok(!html.includes('href="/ideas/"'), 'IDEAS_LINK is off, so no page chrome may link /ideas/');
// The choice is never written into the address by the page's own script when it could be saved instead.
ok(/autocomplete="off"/.test(radios.join('')), 'the role radios must not be restored by the browser (autocomplete="off")');
if (!flagOn('CALENDAR_LINK')) ok(!main.includes('/calendar/'), 'CALENDAR_LINK is off, so the page must not link the calendar');
else ok(main.includes('href="/calendar/parent/"'), 'CALENDAR_LINK is on (approved 2026-11-22), so the parents\u2019 door must link /calendar/parent/');
// The teachers' door hands off to the on-device matcher by a plain link: no box here, so nothing pasted can travel.
ok(main.includes('href="/teach/match/"') && !main.includes('<textarea'), 'the teachers\u2019 door must link /teach/match/ and carry no syllabus box of its own');
ok(!main.includes('href="/start/'), 'the homepage must not link /start/');

// Coming subjects are named, never links.
// Psychology opened 2026-12-05; it is a coming subject only while its courses are hidden.
ok(!new RegExp(`href="/(chemistry|physics|mathematics${liveSubjects > 1 ? '' : '|psychology'})`).test(main), 'a coming subject must not be a link');
// Calm: the homepage says what was done, never what is left or due.
const scripts = (await Promise.all((existsSync('dist/_astro') ? await readdir('dist/_astro') : [])
  .filter((f) => /^index\.astro.*\.js$|client.*\.js$/.test(f)).map((f) => readFile(`dist/_astro/${f}`, 'utf8')))).join('\n');
for (const [re, what] of [[/min left/, '"min left"'], [/questions? to review/, '"N questions to review"'], [/\bto go\b/, '"to go"']]) {
  ok(!re.test(main) && !re.test(scripts), `the homepage must not count what is left or due (${what})`);
}

// 2026-12-16: the subject switch is a remembered choice, not an address. Nothing on the page writes ?subject=,
// the old address is redirected (worker/index.js; the page's own script does it where the worker is not in front),
// and the choice is applied before first paint from the shared preferences.
{
  const vm = await import('node:vm');
  const { readdir: ls } = await import('node:fs/promises');
  ok(!/\?subject=/.test(main), 'no link or script in the homepage body may carry ?subject=');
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
  ok(/stemhop:subject/.test(switchJs) && /data-subject-list/.test(switchJs) && /data-subject-only/.test(switchJs) && /data-home-subject/.test(switchJs),
    'the switch must still swap the level lists (data-subject-list) and tell the ladder (stemhop:subject), starting from data-home-subject');
  ok(pool.some((t) => t.includes('stemhop:prefs:v1') && /subject/.test(t)),
    'the switch must save its choice in the shared preferences (stemhop:prefs:v1, field subject)');
  const ladderJs = pool.filter((t) => t.includes('data-hh-subject')).join('\n');
  ok(ladderJs, 'the hero ladder script is not in the build');
  ok(/stemhop:subject/.test(ladderJs) && !/location\.search/.test(ladderJs) && !/URLSearchParams/.test(ladderJs), 'the hero ladder must follow the stemhop:subject event and not read the address');
  const lists = [...students.matchAll(/data-subject-list="([a-z-]+)"/g)].map((m) => m[1]);
  const rows = [...main.matchAll(/class="hh-picks"[^>]*data-hh-subject="([a-z-]+)"|data-hh-subject="([a-z-]+)"[^>]*class="hh-picks"/g)].map((m) => m[1] ?? m[2]);
  if (lists.length > 1) {
    ok(new Set(rows).size === lists.length && lists.every((k) => rows.includes(k)), `the ladder's idea picks (${rows}) and the course lists (${lists}) must cover the same subjects`);
    const script = [...main.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).find((t) => t.includes('data-home-subject'));
    const css = [...main.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)].map((m) => m[1]).find((t) => t.includes('data-home-subject'));
    ok(script && script.includes('stemhop:prefs:v1') && /\.subject/.test(script) && script.includes('biochempedia:progress:v1'), 'the pre-paint script must read the preference (stemhop:prefs:v1) and the last lesson');
    ok(css, 'the pre-paint rules are missing');
    for (const k of lists.slice(1)) ok(css && css.includes(`html[data-home-subject="${k}"]`), `no pre-paint rule for subject ${k}`);
    // The other subjects start folded by the stylesheet (data-pane-rest), never by the hidden attribute: the site-wide
    // [hidden] rule always wins, so a hidden pane could not be shown before first paint.
    const panes = [...main.matchAll(/<[a-z0-9]+\s[^>]*(?:data-subject-list|data-hh-subject|data-hh-idea)="[^"]*"[^>]*>/g)].map((m) => m[0]);
    ok(panes.length > 0 && panes.every((t) => !/\shidden[\s>=]/.test(t)), 'no subject pane may use the hidden attribute in the built page (use data-pane-rest)');
    ok(!new RegExp(`data-subject-list="${lists[0]}"[^>]*data-pane-rest`).test(main) && new RegExp(`data-subject-list="${lists[1]}"[^>]*data-pane-rest`).test(main), 'only the other subjects start folded');
    ok(/html:not\(\[data-home-subject\]\) \[data-pane-rest\]\s*\{\s*display:\s*none/.test(await readFile('src/components/home/home.css', 'utf8')), 'home.css must fold data-pane-rest panes when no subject is chosen');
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

if (fails.length) { console.error(`test-home: ${fails.length} problem(s)\n - ${fails.join('\n - ')}`); process.exit(1); }
console.log(`test-home: ok (3 doors, ${count(/<a\s/g)} links in the page body, old anchors in place).`);
