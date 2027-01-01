/* The last finished MCAT diagnostic, so /mcat/ can show what to study first instead of only offering the test
   again (heartbeat idea, 2026-12-30). Kept in this browser only, like the passage times. */
export const DIAGNOSTIC_KEY = 'stemhop:mcat-diagnostic:v1';
export interface DiagnosticResult {
  /** When it was finished (ms). */
  t: number;
  right: number;
  total: number;
  /** Up to three topics with a miss, weakest first: code, right, asked. */
  weak: [topic: string, right: number, asked: number][];
}

export function saveDiagnostic(right: number, total: number, byTopic: Record<string, { n: number; r: number }>, now = Date.now()) {
  const weak = Object.entries(byTopic)
    .filter(([, s]) => s.r < s.n)
    .sort((a, b) => a[1].r / a[1].n - b[1].r / b[1].n || b[1].n - a[1].n)
    .slice(0, 3)
    .map(([k, s]) => [k, s.r, s.n]);
  try { window.localStorage.setItem(DIAGNOSTIC_KEY, JSON.stringify({ t: now, right, total, weak })); } catch { /* storage full or blocked */ }
}

export function loadDiagnostic(): DiagnosticResult | null {
  try {
    const d = JSON.parse(window.localStorage.getItem(DIAGNOSTIC_KEY) ?? 'null');
    const whole = (n: unknown) => typeof n === 'number' && Number.isFinite(n);
    return d && whole(d.t) && whole(d.right) && whole(d.total) && Array.isArray(d.weak)
      && d.weak.every((w: unknown) => Array.isArray(w) && typeof w[0] === 'string' && whole(w[1]) && whole(w[2])) ? d : null;
  } catch { return null; }
}

export function clearDiagnostic() {
  try { window.localStorage.removeItem(DIAGNOSTIC_KEY); } catch { /* blocked */ }
}
