/* /subjects.json: the keys of the subjects that have a front page (/<key>/), in site order. The worker reads it
   to redirect the old /?subject=<key> address (worker/index.js), so no subject list is copied into the worker.
   Same list as the header's subject links (src/lib/nav-subjects.ts). Static, built with the site. */
import type { APIRoute } from 'astro';
import { navSubjects } from '../lib/nav-subjects';

export const GET: APIRoute = async () => {
  const subjects = (await navSubjects()).map((s) => s.key);
  return new Response(JSON.stringify({ subjects }) + '\n', { headers: { 'Content-Type': 'application/json' } });
};
