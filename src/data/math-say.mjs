/* How to say each symbol on /math-toolkit/: the row's symbol, the written pronunciation, the words
   Kokoro reads for its clip (spelled so the voice says them as people do), and the clip's file name
   under /math-toolkit/say/. scripts/math-say-render.mjs renders the clips from this list. */
export const SAY = [
  { symbol: 'Δ', said: 'delta', spoken: 'delta', file: 'delta' },
  { symbol: 'τ', said: 'tau', spoken: 'tau', file: 'tau' },
  { symbol: 'λ', said: 'lambda', spoken: 'lambda', file: 'lambda' },
  { symbol: 'π', said: 'pi', spoken: 'pie', file: 'pi' },
  { symbol: 'Ψ', said: 'psi', spoken: 'sigh', file: 'psi' },
  { symbol: 'Σ', said: 'sigma', spoken: 'sigma', file: 'sigma' },
  { symbol: 'μ', said: 'mu', spoken: 'mew', file: 'mu' },
  { symbol: 'EK', said: 'E sub K', spoken: 'E sub K', file: 'e-sub-k' },
];
