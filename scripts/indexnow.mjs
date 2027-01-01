#!/usr/bin/env node
/**
 * indexnow — tell the IndexNow search engines (Bing, Yandex, Seznam, Naver, Yep and others; not Google
 * or Brave) which pages a deploy changed (2027-01-01). .github/workflows/indexnow.yml runs it after
 * Cloudflare has put a push to main live.
 *
 *   node scripts/indexnow.mjs --from <commit> --to <commit> [--dry-run]
 *   node scripts/indexnow.mjs --all [--dry-run]          every page in the sitemap; once, at the start
 *
 * Only pages in the live sitemap are ever sent. The key is public by design: it is the name and the
 * text of a file in public/, which is how the engines see that the site itself is asking.
 */
import { execFileSync } from 'node:child_process';
import { readdirSync, readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { PRIMARY_HOST, SITE_ORIGIN } from '../src/lib/site-host.mjs';

const GRAPH = 'src/data/topic-graph.json';
const ENDPOINT = 'https://api.indexnow.org/indexnow';

export function readKey(dir = 'public') {
  const keys = readdirSync(dir).filter((f) => /^[0-9a-f]{32}\.txt$/.test(f));
  if (keys.length !== 1) throw new Error(`indexnow: expected one key file in ${dir}/, found ${keys.length}`);
  const key = keys[0].slice(0, -4);
  if (readFileSync(`${dir}/${keys[0]}`, 'utf8') !== key) throw new Error('indexnow: the key file does not hold its own name');
  return key;
}

/** Site paths for changed files. `graphs` is the hop graph before and after, when it changed. */
export function pathsFor(files, { courseOf = () => undefined, graphs } = {}) {
  const out = new Set();
  for (const f of files) {
    let m;
    if ((m = /^src\/content\/lessons\/([^/]+)\//.exec(f))) {
      out.add(`/lessons/${m[1]}/`);
      const course = courseOf(m[1]);
      if (course) out.add(`/courses/${course}/`);
    } else if ((m = /^public\/explainers\/method-([^/]+)\//.exec(f))) out.add(`/methods/${m[1]}/`);
    else if ((m = /^public\/explainers\/([^/]+)\//.exec(f))) { out.add(`/watch/${m[1]}/`); out.add(`/lessons/${m[1]}/`); }
    else if ((m = /^src\/pages(\/.*)\.astro$/.exec(f)) && !f.includes('[')) out.add(`${m[1].replace(/\/index$/, '')}/`);
  }
  if (graphs) {
    for (const [id, record] of Object.entries(graphs.after)) {
      if (JSON.stringify(record) !== JSON.stringify(graphs.before[id])) out.add(`/ideas/${id}/`);
    }
  }
  return [...out].sort();
}

async function main() {
  const args = process.argv.slice(2);
  const opt = (name) => (args.includes(name) ? args[args.indexOf(name) + 1] : undefined);
  const dry = args.includes('--dry-run');
  const key = readKey();
  const get = async (path) => {
    const res = await fetch(`${SITE_ORIGIN}${path}`, { signal: AbortSignal.timeout(30_000) });
    if (!res.ok) throw new Error(`indexnow: ${path} answered ${res.status}`);
    return res.text();
  };
  const live = new Set([...(await get('/sitemap.xml')).matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]));
  let urls;
  if (args.includes('--all')) urls = [...live];
  else {
    const [from, to] = [opt('--from'), opt('--to') ?? 'HEAD'];
    if (!from) throw new Error('indexnow: give --from <commit>, or --all');
    const git = (...a) => execFileSync('git', a, { encoding: 'utf8', maxBuffer: 256 * 1024 * 1024 });
    const files = git('diff', '--name-only', '--no-renames', from, to).split('\n').filter(Boolean);
    const concepts = (rev) => JSON.parse(git('show', `${rev}:${GRAPH}`)).concepts;
    const courseOf = (slug) => {
      try { return /^course:\s*["']?([\w-]+)/m.exec(readFileSync(`src/content/lessons/${slug}/lesson.mdx`, 'utf8'))?.[1]; } catch { return undefined; }
    };
    urls = pathsFor(files, { courseOf, graphs: files.includes(GRAPH) ? { before: concepts(from), after: concepts(to) } : undefined })
      .map((p) => `${SITE_ORIGIN}${p}`).filter((u) => live.has(u));
  }
  console.log(`indexnow: ${urls.length} changed pages${dry ? ' (dry run, nothing sent)' : ''}`);
  for (const u of urls.slice(0, 40)) console.log(`  ${u}`);
  if (urls.length > 40) console.log(`  and ${urls.length - 40} more`);
  if (dry || !urls.length) return;
  if ((await get(`/${key}.txt`)).trim() !== key) throw new Error('indexnow: the live key file does not match');
  const res = await fetch(ENDPOINT, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify({ host: PRIMARY_HOST, key, keyLocation: `${SITE_ORIGIN}/${key}.txt`, urlList: urls.slice(0, 10_000) }),
    signal: AbortSignal.timeout(60_000),
  });
  // 200: taken. 202: taken, the key is still being checked.
  if (res.status !== 200 && res.status !== 202) throw new Error(`indexnow: ${res.status} ${(await res.text()).slice(0, 300)}`);
  console.log(`indexnow: sent, ${res.status}`);
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) await main();
