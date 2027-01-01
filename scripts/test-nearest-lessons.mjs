#!/usr/bin/env node
// The 404 page's guesses (src/lib/nearest-lessons.mjs). Run: node scripts/test-nearest-lessons.mjs
import assert from 'node:assert/strict';
import { nearestLessons } from '../src/lib/nearest-lessons.mjs';

const rows = [
  ['glycolysis', 'Glycolysis'], ['action-potential', 'The Action Potential'], ['enzyme-kinetics', 'Enzyme Kinetics'],
  ['diffusion-and-osmosis', 'Diffusion and Osmosis'], ['physics-falling', 'Free fall: what does gravity do?'], ['membrane-transport', 'Membrane Transport'],
];
const slugs = (p) => nearestLessons(p, rows).map((r) => r[0]);
assert.equal(slugs('/lessons/glycolisis/')[0], 'glycolysis', 'a misspelling');
assert.equal(slugs('/lessons/enzymes-kinetics')[0], 'enzyme-kinetics', 'a plural');
assert.equal(slugs('/biochem/action_potential.html')[0], 'action-potential', 'underscores and an ending');
assert.equal(slugs('/lessons/osmosis/')[0], 'diffusion-and-osmosis', 'one word of the title');
assert.deepEqual(slugs('/wp-login.php'), [], 'nothing close');
assert.deepEqual(slugs('/'), [], 'no words');
assert.deepEqual(slugs('/lessons/%E0%A4%A/'), [], 'a broken % does not throw');
assert.ok(nearestLessons('/potential-transport-kinetics-osmosis', rows).length <= 3, 'three at most');
console.log('test-nearest-lessons: ok');
