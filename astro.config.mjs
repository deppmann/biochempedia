// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import tailwindcss from '@tailwindcss/vite';
import rehypeMethodLinks from './src/lib/rehype-method-links.mjs';
import rehypeDesignAnswer from './src/lib/rehype-design-answer.mjs';
import rehypeTableCards from './src/lib/rehype-table-cards.mjs';
import rehypeSubSup from './src/lib/rehype-sub-sup.mjs';
import rehypeListen from './src/lib/rehype-listen.mjs';
import rehypeWords from './src/lib/rehype-words.mjs';
import rehypeAbbr from './src/lib/rehype-abbr.mjs';
import rehypeFilmLinks from './src/lib/rehype-film-links.mjs';
import { METHODS } from './src/data/methods.ts';
import { createReadStream, existsSync, statSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { join, normalize, extname, sep } from 'node:path';
import { SITE_ORIGIN, PRIMARY_HOST } from './src/lib/site-host.mjs';

// Full-text search index. Pagefind reads the built HTML, so it runs once the build has written
// dist/ and puts its files in dist/pagefind/ (config: pagefind.yml). It is an integration, not a
// package.json step, so the index (and its page map, scripts/pagefind-page-map.mjs) exists however the build is started: `npm run build`,
// `astro build`, or a CI/Cloudflare command that calls astro directly. If Pagefind itself fails the
// build fails; a site with no /pagefind/ would quietly fall back to title search, which is the
// regression this is here to prevent.
/** @returns {import('astro').AstroIntegration} */
const pagefindIndex = () => ({
  name: 'pagefind-index',
  hooks: {
    'astro:build:done': ({ dir, logger }) => {
      const site = fileURLToPath(dir);
      // Lesson pages plus the typed records (films with their narration, methods, Side Hops,
      // flashcards, simulations): scripts/build-search-index.mjs, through Pagefind's Node API.
      logger.info('building the site search index with Pagefind');
      const r = spawnSync(process.execPath, ['scripts/build-search-index.mjs', site], { stdio: 'inherit', cwd: process.cwd() });
      if (r.status !== 0) throw new Error('Pagefind failed to build the search index (see output above).');
      // Which lesson each Pagefind result is, so the ranking can use a result before downloading its page.
      // Optional: without the map the search fetches the top results' pages instead (slower, same answers).
      const m = spawnSync(process.execPath, ['scripts/pagefind-page-map.mjs', site], { stdio: 'inherit', cwd: process.cwd() });
      if (m.status !== 0) logger.warn('Could not write dist/pagefind/page-map.json; search will fetch result pages to rank them.');
      // Plain Markdown copies of every lesson, plus llms-full.txt, for AI agents (scripts/agent-markdown.mjs).
      // Written from the built pages, after Pagefind, so they never enter the search index.
      const md = spawnSync(process.execPath, ['scripts/agent-markdown.mjs', site], { stdio: 'inherit', cwd: process.cwd() });
      if (md.status !== 0) throw new Error('agent-markdown failed to write the lesson Markdown copies (see output above).');
    },
  },
});

// `astro dev` has no search index of its own: Pagefind indexes built HTML, so the full-text
// index exists only after `npm run build` (or `npm run build:fast`). So that dev can still try
// full-text search, this serves the last build's dist/pagefind/ at /pagefind/. It is a
// convenience: the index is as old as the last build, and with no build the search falls back
// to titles and headings. Production does not use this (Cloudflare serves dist/ itself).
/** @type {Record<string, string>} */
const PF_TYPES = { '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.wasm': 'application/wasm' };
/** @returns {import('vite').Plugin} */
const devPagefind = () => ({
  name: 'dev-pagefind',
  apply: 'serve',
  configureServer(server) {
    const root = join(process.cwd(), 'dist', 'pagefind');
    server.middlewares.use('/pagefind', (req, res, next) => {
      const file = normalize(join(root, decodeURIComponent((req.url || '/').split('?')[0])));
      if (!file.startsWith(root + sep) || !existsSync(file) || !statSync(file).isFile()) return next();
      res.setHeader('Content-Type', PF_TYPES[extname(file)] || 'application/octet-stream');
      createReadStream(file).pipe(res);
    });
  },
});

// STEMhop (formerly Biochemistrypedia) — static-first Astro site. Islands only where interactive
// (the Mol* viewer and the Michaelis–Menten plotter ship JS; everything else
// renders to static HTML).
//
// Deployed as a Cloudflare Worker (Workers Builds, git-connected to main) whose
// origin is biochempedia.deppmann.workers.dev. `site` is the PUBLIC canonical
// host — every canonical link, OG url and sitemap entry derives from it — so it
// must name the domain actually bound to the Worker, not the origin. It comes from
// src/lib/site-host.mjs, the one place the site's address is set (the Worker reads it too).
export default defineConfig({
  site: SITE_ORIGIN,
  // Method names in lesson prose link to the methods library (first mention per section).
  // Abbreviations are spelled out at first use per section and labelled after (rehype-abbr, src/data/abbreviations.json).
  // Bold terms that are defined where they stand get an address and go into "Words on this page" (rehype-words).
  integrations: [mdx({ rehypePlugins: [[rehypeMethodLinks, { methods: METHODS }], rehypeDesignAnswer, rehypeTableCards, rehypeSubSup, rehypeListen, rehypeWords, rehypeAbbr, rehypeFilmLinks] }), pagefindIndex()],
  vite: {
    plugins: [tailwindcss(), devPagefind()],
    // The site's address for code that runs in the browser, put in as plain text at build time
    // (src/site-host.d.ts), so a browser bundle holds the same string a literal would.
    define: { __SITE_HOST__: JSON.stringify(PRIMARY_HOST), __SITE_ORIGIN__: JSON.stringify(SITE_ORIGIN) },
  },
});
