// STEMhop edge worker.
//
// Everything is served as static assets from dist/ exactly as before; this script runs FIRST only
// for the paths in run_worker_first (wrangler.jsonc): media, /api/* and /g/* today, every page once
// the site's address moves. It first decides, from the host, whether the request belongs here at all
// (worker/host.js: the site's address, src/lib/site-host.mjs); on the primary host a page goes
// straight to the static assets, untouched. If anything in here throws on a GET or HEAD outside the
// API, the request falls back to the static assets (fail open). For media it adds
// HTTP byte-range support, which the static-asset server does not provide: Safari
// (macOS and iOS) refuses to play <video>, and is unreliable with <audio>, unless
// the server answers "Range: bytes=…" with 206 Partial Content.
import { handleApi } from './api.js';
import { HOSTS, route, redirectResponse, webauthnOrigins, switched } from './host.js';
import { handoffPage, signinPage, doneResponse, receive, receiveFailed, mergeEndpoint, accountNote } from './handoff.js';
import { redeemBridge } from './learner.js';

// Paths the media code below is for (byte ranges, files in R2). Everything else that reaches the
// worker is passed to the static assets as it is.
// math-toolkit/say: the one-second "how to say it" clips on /math-toolkit/ (in git, not R2).
const MEDIA = /^\/(explainers|listen|side-hops|math-toolkit\/say)\//;

const MEDIA_CACHE = 'public, max-age=86400, stale-while-revalidate=604800';

const TYPES = { mp4: 'video/mp4', vtt: 'text/vtt; charset=utf-8', jpg: 'image/jpeg', png: 'image/png', mp3: 'audio/mpeg', m4a: 'audio/mp4', webm: 'video/webm' };

// Media can also live in an R2 bucket bound as MEDIA (see wrangler.jsonc), under the same
// path it has on the site: /explainers/x/explainer.mp4 is the object "explainers/x/explainer.mp4".
// R2 answers byte ranges itself, so nothing is buffered. Returns null when there is no bucket,
// no such object, or anything goes wrong, and the caller falls back to the static assets, so
// a file can be in either place (or both) while media moves out of the repository.
async function fromBucket(request, env) {
  if (!env.MEDIA) return null;
  try {
    const key = decodeURIComponent(new URL(request.url).pathname).replace(/^\/+/, '');
    const head = request.method === 'HEAD';
    const obj = head ? await env.MEDIA.head(key) : await env.MEDIA.get(key, { range: request.headers });
    if (!obj) return null;
    const headers = new Headers();
    obj.writeHttpMetadata(headers);
    if (!headers.has('Content-Type')) headers.set('Content-Type', TYPES[key.split('.').pop().toLowerCase()] || 'application/octet-stream');
    headers.set('ETag', obj.httpEtag);
    headers.set('Accept-Ranges', 'bytes');
    headers.set('Cache-Control', MEDIA_CACHE);
    headers.set('X-Served-From', 'r2');   // lets a curl tell the bucket from the static assets
    const r = obj.range;
    if (!head && r && request.headers.has('Range')) {
      const start = r.offset ?? Math.max(0, obj.size - r.suffix);
      const length = r.length ?? obj.size - start;
      headers.set('Content-Range', `bytes ${start}-${start + length - 1}/${obj.size}`);
      headers.set('Content-Length', String(length));
      return new Response(obj.body, { status: 206, headers });
    }
    headers.set('Content-Length', String(obj.size));
    return new Response(head ? null : obj.body, { status: 200, headers });
  } catch {
    return null;
  }
}

/** The subjects that have a front page, from the build's own /subjects.json (src/pages/subjects.json.ts). */
async function subjectKeys(env, url) {
  try {
    const res = await env.ASSETS.fetch(new Request(new URL('/subjects.json', url), { method: 'GET' }));
    if (res.status !== 200) return [];
    const list = (await res.json()).subjects;
    return Array.isArray(list) ? list.filter((k) => typeof k === 'string') : [];
  } catch {
    return [];
  }
}

/** The worker for one set of host settings. Production uses the settings in src/lib/site-host.mjs;
 *  scripts/test-host.mjs builds one for each phase. */
export function createWorker(cfg = HOSTS) {
  async function handle(request, env) {
    // Which host is this? Another of ours answers with a redirect (worker/host.js).
    const r = route(request, cfg);
    if (r.kind === 'redirect') return redirectResponse(r.status, r.location);
    if (r.kind === 'webauthn') {
      return new Response(JSON.stringify({ origins: webauthnOrigins(cfg) }), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'public, max-age=3600', 'Access-Control-Allow-Origin': '*' } });
    }
    if (r.kind === 'handoff') return handoffPage(r.to, cfg);
    if (r.kind === 'signin') return signinPage(request.url, cfg);
    if (r.kind === 'done') return doneResponse(request, r.to, cfg);
    if (r.kind === 'receive') {
      try { return await receive(request, env, cfg, (code) => redeemBridge(env.CLASSES, request, code)); } catch (e) {
        console.error('handoff receive error', e && (e.stack || e.message));
        return receiveFailed(request, cfg);
      }
    }
    if (r.kind === 'merge') return mergeEndpoint(request);
    if (cfg !== HOSTS) env = { ...env, SITE_HOSTS: cfg };   // tests only

    // Teacher classes API (worker/api.js).
    const { pathname } = new URL(request.url);
    if (pathname.startsWith('/api/')) return handleApi(request, env);
    const sideHopPath = pathname.startsWith('/side-hops/') ? decodeURIComponent(pathname) : '';
    if (/^\/side-hops\/[^/]+\.mp3$/.test(sideHopPath) && !/-card[1-9]\d*\.mp3$/.test(sideHopPath)) {
      return new Response(null, { status: 410 });
    }
    // The old shareable address of a homepage subject: /?subject=<key> goes to that subject's own page
    // (2026-12-16). Only for a subject that has a page (the build's /subjects.json lists them), so any other
    // value, any other query and /courses/?subject= are served exactly as before. /<key>/ never redirects back.
    if (pathname === '/' && (request.method === 'GET' || request.method === 'HEAD')) {
      const url = new URL(request.url);
      const want = url.searchParams.get('subject');
      if (want !== null && /^[a-z0-9-]{1,40}$/.test(want) && (await subjectKeys(env, url)).includes(want)) {
        // 301 only for the bare shape; with other parameters the answer is not kept for good.
        return redirectResponse(url.search === `?subject=${want}` ? 301 : 302, new URL(`/${want}/`, url).href);
      }
    }
    // Group pages: every /g/<slug>/ is the one static page /g/, which reads the slug itself.
    if (/^\/g(\/[a-z0-9-]+)?\/?$/.test(pathname)) {
      if (!pathname.endsWith('/')) return Response.redirect(new URL(pathname + '/', request.url), 301);
      return env.ASSETS.fetch(new Request(new URL('/g/', request.url), request));
    }
    // Pages and every other file: the static assets, exactly as when the worker did not run first.
    if (!MEDIA.test(pathname)) {
      const page = await env.ASSETS.fetch(request);
      // Retired film pages (Search Console 404s, 2026-12-07): /watch/<lesson>/<film>/ goes to the lesson's film page
      // when that still exists. A lesson whose first film stands in the text (2026-12-23) has no /watch/<lesson>/:
      // its first film is /watch/<lesson>/explainer/, and both addresses go there.
      const retired = page.status === 404 && (request.method === 'GET' || request.method === 'HEAD')
        && /^\/watch\/([a-z0-9-]+)(?:\/[a-z0-9-]+)?\/?$/.exec(pathname);
      if (retired) {
        // origins-of-glia (2026-12-25): its first film was retired and the lesson now opens with its second.
        const RETIRED_FIRST = { 'origins-of-glia': 'marked-in-the-yolk-sac' };
        const also = RETIRED_FIRST[retired[1]] ? [`/watch/${retired[1]}/${RETIRED_FIRST[retired[1]]}/`] : [];
        for (const path of [`/watch/${retired[1]}/`, `/watch/${retired[1]}/explainer/`, ...also]) {
          if (path === pathname.replace(/\/?$/, '/')) continue;
          const to = new URL(path, request.url);
          const head = await env.ASSETS.fetch(new Request(to, { method: 'HEAD' }));
          if (head.status === 200) return redirectResponse(301, to.href);
        }
      }
      // After the switch only: the passkey way back for browsers without Related Origin Requests.
      return switched(cfg) && pathname === '/account/' && page.status === 200 ? accountNote(page, cfg) : page;
    }
    if (request.method === 'GET' || request.method === 'HEAD') {
      const hit = await fromBucket(request, env);
      if (hit) return hit;
    }
    const res = await env.ASSETS.fetch(request);
    if (res.status !== 200 || (request.method !== 'GET' && request.method !== 'HEAD')) return res;

    const headers = new Headers(res.headers);
    headers.set('Accept-Ranges', 'bytes');
    headers.set('Cache-Control', MEDIA_CACHE);
    const range = request.headers.get('Range');
    const m = range && /^bytes=(\d*)-(\d*)$/.exec(range.trim());
    // HEAD has no body to measure, so a ranged HEAD gets the plain 200 headers, not a 416.
    if (!m || (m[1] === '' && m[2] === '') || request.method === 'HEAD') {
      return new Response(request.method === 'HEAD' ? null : res.body, { status: 200, headers });
    }

    const body = await res.arrayBuffer();
    const size = body.byteLength;
    let start, end;
    if (m[1] === '') {                 // suffix range: the last N bytes
      start = Math.max(0, size - Number(m[2]));
      end = size - 1;
    } else {
      start = Number(m[1]);
      end = m[2] === '' ? size - 1 : Math.min(Number(m[2]), size - 1);
    }
    if (start >= size || start > end) {
      headers.set('Content-Range', `bytes */${size}`);
      headers.delete('Content-Length');
      return new Response(null, { status: 416, headers });
    }
    headers.set('Content-Range', `bytes ${start}-${end}/${size}`);
    headers.set('Content-Length', String(end - start + 1));
    return new Response(body.slice(start, end + 1), { status: 206, headers });
  }

  return {
    async fetch(request, env) {
      try {
        return await handle(request, env);
      } catch (e) {
        // Fail open: a page, a film or a file is still served from the static assets. The API keeps
        // its own errors (worker/api.js answers them); anything else unexpected there is rethrown.
        console.error('worker error', request.method, new URL(request.url).pathname, e && (e.stack || e.message));
        const get = request.method === 'GET' || request.method === 'HEAD';
        if (get && !new URL(request.url).pathname.startsWith('/api/') && env?.ASSETS) return env.ASSETS.fetch(request);
        throw e;
      }
    },
  };
}

export default createWorker();
