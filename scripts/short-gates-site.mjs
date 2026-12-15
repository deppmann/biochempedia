/* The short-version gates (src/lib/short-gates.mjs) wired to the live lessons and the topic graph, from source.
   Shared by scripts/list-short-rewrites.mjs and scripts/test-short-gates.mjs. Same inputs the page uses at build:
   lesson text from the files (with the "Building on" lead-in dropped, as the schema does), the main idea's ladder
   from the graph. No network, no model. */
import { loadGraphSite, coreSite, readGraph, makeTopicGraph } from './topic-graph/lib.mjs';
import { makeGates } from '../src/lib/short-gates.mjs';
import { QUICK_DOWN, QUICK_DOWN_BY_COURSE } from '../src/lib/hop-words.mjs';
import { dropBuildingOn } from '../src/lib/short-version.mjs';

export async function loadGates() {
  const site = await loadGraphSite();
  const api = makeTopicGraph(readGraph(), coreSite(site));
  const levelsOf = (l) => (l.fm.explainLevels ?? []).map((e) => ({ ...e, text: dropBuildingOn(e.text) }));
  const gates = makeGates({
    lessons: new Map([...site.lessons.entries()].map(([s, l]) => [s, { title: l.title, rank: l.rank, subject: l.subject, body: l.body }])),
    courses: site.COURSES.map((c) => c.title),
    ladderSlugs: (slug) => { const id = api.hops(slug)[0]?.id; return id ? api.ladder(id).map((r) => r.slug) : []; },
    downKey: (slug) => { const l = site.lessons.get(slug); return QUICK_DOWN_BY_COURSE[l.course] ?? QUICK_DOWN[l.rank]; },
  });
  return { site, api, gates, levelsOf };
}
