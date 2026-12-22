/** A lesson's MDX as the HTML tree the site's rehype plugins see, without a build. For scripts only. */
import { readFileSync } from 'node:fs';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import remarkSmartypants from 'remark-smartypants';
import remarkMdx from 'remark-mdx';
import remarkRehype from 'remark-rehype';
import yaml from 'js-yaml';
import rehypeSubSup from '../src/lib/rehype-sub-sup.mjs';

const MDX = ['mdxFlowExpression', 'mdxJsxFlowElement', 'mdxJsxTextElement', 'mdxTextExpression', 'mdxjsEsm'];
const proc = unified().use(remarkParse).use(remarkMdx).use(remarkGfm).use(remarkSmartypants).use(remarkRehype, { passThrough: MDX }).use(rehypeSubSup);

export function lessonTree(file) {
  const raw = readFileSync(file, 'utf8');
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n/.exec(raw);
  const data = yaml.load(m[1]);
  return { data, body: raw.slice(m[0].length), tree: proc.runSync(proc.parse(raw.slice(m[0].length)), { path: file }) };
}
