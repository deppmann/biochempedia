/** The rule for "Words on this page" on fixed sentences (src/lib/words.mjs). Needs no build. */
import assert from 'node:assert/strict';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkRehype from 'remark-rehype';
import { boldTerms, wordsOf, rowsOf, sentences, fingerprint, keyOf } from '../src/lib/words.mjs';

const tree = (md) => { const p = unified().use(remarkParse).use(remarkRehype); return p.runSync(p.parse(md)); };
const listed = (md, read) => wordsOf(tree(md), read).map((w) => `${w.term}: ${w.meaning}`);

// Sure shapes: in without anyone reading them.
for (const s of [
  'A **niche** is an organism’s role: how it lives and uses resources there.',
  'The forest is their **habitat**, the place where an organism lives.',
  'Selection sorts **alleles** (alternative gene versions) each generation.',
  'The pocket shifts slightly to grip it snugly (**induced fit**).',
  'It needs **active transport**: movement across a membrane that costs energy.',
  'Many fungi grow as threads called **hyphae**.',
  'The energy needed to reach the peak is the **activation energy**.',
  'Substrate sits in an **active site**, a pocket matching its shape and charge.',
]) assert.equal(listed(s).length, 1, `should be listed: ${s}`);

// Used, not defined; labels; emphasis; lists; questions: out.
for (const s of [
  '**Adrenaline** comes from the inner medulla.',
  '**Predict.** What happens to the rate?',
  'This is **not** the same thing.',
  'It needs **enzymes**, the ribosome, and mRNA.',
  'What is a **niche**, the role an organism plays?',
  'The value is **680 W m−2**.',
  '**The whole paragraph is bold.**',
  '<details>A **niche** is an organism’s role in its habitat.</details>',
]) assert.equal(listed(s).length, 0, `should be left out: ${s}`);

// A sentence that leans on the one before brings it along; with nothing to lean on it is dropped.
assert.deepEqual(listed('A single working copy is not enough. This shortfall is called **haploinsufficiency**.'), ['haploinsufficiency: A single working copy is not enough. This shortfall is called haploinsufficiency.']);
assert.equal(listed('This is called **haploinsufficiency**.').length, 0);

// Readers: a yes lets a loose sentence in, a no keeps a sure one out, and either dies with its sentence.
const loose = '**Encoding** turns sights into a mental code.';
const yes = { yes: { encoding: fingerprint('Encoding', 'Encoding turns sights into a mental code.') } };
assert.equal(listed(loose).length, 0);
assert.equal(listed(loose, yes).length, 1);
assert.equal(listed('**Encoding** turns sounds into a mental code.', yes).length, 0);
const sure = 'A **latency** is the time before the total moves.';
assert.equal(listed(sure, { no: [fingerprint('latency', 'A latency is the time before the total moves.')] }).length, 0);

// One entry a term, A to Z, italics kept, links and other bold dropped.
const two = wordsOf(tree('A **zygote** is a fertilized *egg* cell. **Alleles** are the [versions](/x/) of a **gene**.\n\nA **zygote** is the first cell of an embryo.'));
assert.deepEqual(two.map((w) => w.term), ['Alleles', 'zygote']);
assert.equal(two[1].html, 'A <strong>zygote</strong> is a fertilized <em>egg</em> cell.');
assert.equal(two[0].html, '<strong>Alleles</strong> are the versions of a gene.');
// Neighbors with one sentence share a row; both words stay bold in it.
const shared = rowsOf(wordsOf(tree('A **lock** (a closed gate) meets a **locket** (a small case).')));
assert.equal(shared.length, 1);
assert.equal(shared[0].html, 'A <strong>lock</strong> (a closed gate) meets a <strong>locket</strong> (a small case).');
assert.equal(sentences('In E. coli it grows. Smith et al. 2003 saw it. Done.').length, 3);
assert.equal(keyOf('Alleles'), keyOf('allele'));
assert.equal(keyOf('species'), 'species');
assert.ok(boldTerms(tree(loose))[0].shape === 'loose');
console.log('test-words: ok');
