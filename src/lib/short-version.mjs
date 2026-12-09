/* Short versions ("Explain it simply" / explainLevels) are for a quick, simpler read, so they start on
   the idea. 19 of them opened "Building on <one to three lesson titles>, …", which made the reader meet
   prerequisite titles before the first idea; the lesson already lists them under "Builds on". The schema
   drops that lead-in at build time (heartbeat idea, 2026-12-09), so the change reaches every reader of
   explainLevels: the lightbox, the ladder, the helpers, the Markdown copy.

   Lesson titles hold commas ("Thinking, Problem Solving and Judgment Biases", "Research Designs, and
   Ethics"), so the lead-in ends at the first comma whose next words read as a clause: lowercase, not
   "and"/"or", and at least four words before the next comma or full stop. */

const MAX_LEAD_WORDS = 30;

/** "Building on X, this lesson shows …" -> "This lesson shows …". Anything else comes back unchanged. */
export function dropBuildingOn(text) {
  const m = /^\s*Building on\s/.exec(text);
  if (!m) return text;
  const re = /,\s+/g;
  re.lastIndex = m[0].length;
  let hit;
  while ((hit = re.exec(text))) {
    const lead = text.slice(0, hit.index);
    if (lead.split(/\s+/).length > MAX_LEAD_WORDS) return text;
    const rest = text.slice(hit.index + hit[0].length);
    if (!/^[a-z]/.test(rest) || /^(and|or)\s/.test(rest)) continue;
    const clause = rest.split(/[,.;:(]/)[0].trim().split(/\s+/);
    if (clause.length < 4) continue;
    return rest.charAt(0).toUpperCase() + rest.slice(1);
  }
  return text;
}
