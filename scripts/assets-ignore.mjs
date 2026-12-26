// Keep the deploy under Cloudflare's limit on static files per Worker version (20,000 on the free plan, 100,000 on
// the paid one). Film captions and posters also live in the R2 bucket, and worker/index.js serves them from there first.
// So the build writes dist/.assetsignore with every caption, poster and clip whose exact bytes (sha256) are listed in
// media-manifest.json: wrangler then leaves those out. A file that is not in R2, or differs from it, is still deployed.
import { createHash } from 'node:crypto';
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const LIMIT = 20000;
const WARN = 19000;
const MEDIA = /^(explainers|side-hops)\/.+\.(vtt|jpg|mp3|mp4)$/;
if (!existsSync('dist')) { console.error('assets-ignore: no dist/, build the site first'); process.exit(1); }
const manifest = JSON.parse(readFileSync('media-manifest.json', 'utf8'));
const files = readdirSync('dist', { recursive: true, withFileTypes: true })
  .filter((e) => e.isFile())
  .map((e) => join(e.parentPath, e.name).split('\\').join('/').slice('dist/'.length))
  .filter((f) => f !== '.assetsignore');
const inBucket = files.filter((f) => MEDIA.test(f) && manifest[f]?.sha256
  && createHash('sha256').update(readFileSync(join('dist', f))).digest('hex') === manifest[f].sha256);
writeFileSync('dist/.assetsignore', inBucket.map((f) => '/' + f).join('\n') + '\n');

// Films and clips that sit only on this machine are not part of a deploy, so they do not count here.
const local = files.filter((f) => /\.(mp4|mp3)$/.test(f) && !inBucket.includes(f)).length;
const count = files.length - inBucket.length - local;
console.log(`assets-ignore: ${count} files to deploy, ${inBucket.length} already in the media bucket`);
if (count > LIMIT) { console.error(`assets-ignore: over Cloudflare's ${LIMIT} static files; the deploy would fail`); process.exit(1); }
if (count > WARN) console.warn(`assets-ignore: close to Cloudflare's ${LIMIT} static files`);
