#!/usr/bin/env node
/* Tests for the lesson playlist's rules (src/lib/course-ticks.ts): the cap of five, course order
   whatever the tick order, "Tick the next 5 unwatched", the tray's minutes, and the two links
   (the one-page playlist and the films run page). No build, no browser.

   Run: node scripts/test-course-ticks.mjs   (in `npm test`) */
import assert from 'node:assert/strict';
import {
  MAX_TICKS, MAX_SHARED, toggleTick, inCourseOrder, nextUnwatched, totalSeconds, aboutMinutes, tickedWords,
  playlistHref, lessonsFromQuery, filmKeys, filmsRunHref, parseFilms,
} from '../src/lib/course-ticks.ts';

let n = 0;
const check = (name, fn) => { fn(); n++; console.log(`ok  ${name}`); };
const order = ['a', 'b', 'c', 'd', 'e', 'f', 'g'];

check('ticks are kept in course order, whatever order they were ticked in', () => {
  let list = [];
  for (const s of ['d', 'a', 'c']) list = toggleTick(list, s, order).list;
  assert.deepEqual(list, ['a', 'c', 'd']);
  assert.deepEqual(inCourseOrder(['g', 'zz', 'b', 'b'], order), ['b', 'g']);
});

check('a tick can be taken off again', () => {
  const r = toggleTick(['a', 'c'], 'a', order);
  assert.deepEqual(r, { list: ['c'], refused: false, on: false });
});

check(`a ${MAX_TICKS + 1}th tick is refused and changes nothing`, () => {
  const five = ['a', 'b', 'c', 'd', 'e'];
  assert.equal(MAX_TICKS, 5);
  const r = toggleTick(five, 'f', order);
  assert.equal(r.refused, true);
  assert.deepEqual(r.list, five);
  // Unticking at the cap still works.
  assert.equal(toggleTick(five, 'c', order).refused, false);
});

check('the next 5 unwatched skip the lessons marked done', () => {
  const done = new Set(['a', 'c']);
  assert.deepEqual(nextUnwatched(order, (s) => done.has(s)), ['b', 'd', 'e', 'f', 'g']);
  assert.deepEqual(nextUnwatched(order, () => true), []);
  assert.deepEqual(nextUnwatched(['a', 'b'], () => false), ['a', 'b']);
});

check('minutes: whole lessons add the player lengths; films only add the films', () => {
  const by = new Map([
    ['a', { slug: 'a', n: 1, sec: 600, films: [{ f: 'x/one', d: 120 }, { f: 'x/two', d: 90 }] }],
    ['b', { slug: 'b', n: 2, sec: 900, films: [] }],
  ]);
  assert.equal(totalSeconds(['a', 'b'], by, 'whole'), 1500);
  assert.equal(totalSeconds(['a', 'b'], by, 'films'), 210);
  assert.equal(aboutMinutes(1500), 'about 25 min');
  assert.equal(aboutMinutes(30), 'under a minute');
  assert.equal(tickedWords(1), '1 lesson ticked');
  assert.equal(tickedWords(3), '3 lessons ticked');
  assert.deepEqual(filmKeys(['b', 'a'], by), ['x/one', 'x/two']);
});

check('the playlist link carries the slugs, and reading it back keeps only good ones', () => {
  assert.equal(playlistHref(['a-1', 'b-2']), '/playlist/?lessons=a-1,b-2');
  assert.deepEqual(lessonsFromQuery('?lessons=a-1,B-2,a-1,../x,,c'), ['a-1', 'b-2', 'c']);
  assert.deepEqual(lessonsFromQuery('?nothing=1'), []);
  const many = Array.from({ length: 20 }, (_, i) => `l${i}`).join(',');
  assert.equal(lessonsFromQuery(`?lessons=${many}`).length, MAX_SHARED);
});

check('films only: the run page link, read from the card attribute', () => {
  const films = parseFilms('psych/intro~95 psych/intro-2~130.5 ../bad~3');
  assert.deepEqual(films, [{ f: 'psych/intro', d: 95 }, { f: 'psych/intro-2', d: 130.5 }]);
  assert.equal(filmsRunHref(['psych/intro', 'psych/intro-2']), '/films/run/?list=psych/intro,psych/intro-2&from=psych/intro');
});

console.log(`\n${n} checks passed`);
