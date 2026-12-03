import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

/**
 * Films are not tracked in git: each is uploaded to R2 by scripts/upload-media.mjs and listed in
 * media-manifest.json, and the Worker serves /explainers/* from R2. A build (on Cloudflare, in CI,
 * in a fresh clone) has no .mp4 files on disk, so build-time code must ask the manifest whether a
 * film exists, never the file system. Build time only.
 */
let manifest: Record<string, { size: number; sha256: string }> | null = null;

const load = () => {
  if (!manifest) {
    const f = join(process.cwd(), 'media-manifest.json');
    manifest = existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : {};
  }
  return manifest!;
};

/** True when a site path such as "/explainers/home/sizzle/explainer.mp4" is listed in media-manifest.json. */
export function filmInR2(src: string): boolean {
  return Boolean(load()[src.replace(/^\/+/, '')]);
}

/** The site address of a file in R2 with "?v=<first 8 of its sha256>", so a file replaced under the same
 *  name (a Side Hop clip brought to the narration's loudness, 2026-12-03) is fetched again, not taken
 *  from a browser's cache. A file not in the manifest gets its plain address. */
export function mediaHref(file: string): string {
  const key = file.replace(/^\/+/, '');
  const sha = load()[key]?.sha256;
  return `/${key}${sha ? `?v=${sha.slice(0, 8)}` : ''}`;
}
