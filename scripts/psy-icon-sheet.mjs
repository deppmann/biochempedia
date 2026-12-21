#!/usr/bin/env node
/* Contact sheet of the psychology card icons, as LessonIcon draws them (2026-12-16).
   node scripts/psy-icon-sheet.mjs <psy-file|all> <out.png> [--size 46]
   e.g. node scripts/psy-icon-sheet.mjs psy-minds /tmp/minds.png
   Renders each icon at card size and at 2x, light page and dark page, with its key and label. */
import { build } from 'esbuild';
import { pathToFileURL } from 'node:url';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { chromium } from '/Users/cd2fj/.local/share/headless-browser/node_modules/playwright-core/index.mjs';

const [which = 'all', out = 'psy-icons.png'] = process.argv.slice(2);
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const entry = which === 'all' ? 'psych.ts' : `${which}.ts`;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'psysheet-'));
const outfile = path.join(tmp, 'icons.mjs');
await build({ entryPoints: [path.join(root, 'src/data/lesson-icons', entry)], bundle: true, format: 'esm', platform: 'node', outfile, logLevel: 'error' });
const mod = await import(pathToFileURL(outfile).href);
const icons = which === 'all' ? mod.PSYCH_ICONS : { ...mod.ICONS, ...mod.COURSE };
const svg = (a, s) => `<svg viewBox="0 0 56 56" width="${s}" height="${s}" style="color:var(--ink)">
  <circle cx="29" cy="27" r="25" style="fill:var(--psy-accent)" opacity="0.09" />
  <circle cx="6" cy="50" r="2.6" style="fill:var(--psy-accent)" opacity="0.13" />
  <g fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">${a.ink}</g>${a.gold}</svg>`;
const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const cells = Object.entries(icons).map(([k, a]) => `<div class="cell"><div class="row">
  <span class="lt">${svg(a, 46)}${svg(a, 112)}</span><span class="dk">${svg(a, 46)}${svg(a, 112)}</span></div>
  <b>${esc(k)}</b><small>${esc(a.label)}</small></div>`).join('');
const html = `<!doctype html><html><head><style>
  body { margin: 16px; font: 12px/1.35 system-ui, sans-serif; background: #fff; }
  .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
  .cell { border: 1px solid #ddd; border-radius: 8px; padding: 8px; }
  .row { display: flex; gap: 6px; }
  .lt, .dk { display: flex; align-items: flex-end; gap: 6px; padding: 6px; border-radius: 6px; }
  .lt { background: #fbf8f1; --ink: #1f3a5f; --psy-accent: #b8492b; }
  .dk { background: #161b22; --ink: #c9d6e8; --psy-accent: #ff8f70; }
  b { display: block; margin-top: 4px; } small { color: #555; }
</style></head><body><div class="grid">${cells}</div></body></html>`;
fs.writeFileSync(path.join(tmp, 'sheet.html'), html);
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1500, height: 800 }, deviceScaleFactor: 1 });
await page.goto(pathToFileURL(path.join(tmp, 'sheet.html')).href);
await page.screenshot({ path: path.resolve(out), fullPage: true });
await browser.close();
console.log(`${Object.keys(icons).length} icons -> ${path.resolve(out)}`);
