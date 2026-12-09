// Math toolkit: render the one-second "how to say it" clips beside each Greek letter (and E sub K)
// in the lessons' Listen voice, Kokoro-82M af_heart (scripts/kokoro_say.py), never a device voice.
//
//   node scripts/math-say-render.mjs          # render public/math-toolkit/say/<name>.mp3
//
// The clips are a few KB each, so they live in git beside the page rather than in R2. The words come
// from SAY in src/data/math-say.mjs, the same list the page reads, so a new row gets its clip here.
// Env: KOKORO_PY (default ~/.venvs/kokoro/bin/python).
import { spawn, execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir, homedir } from 'node:os';
import { createInterface } from 'node:readline';
import { SAY } from '../src/data/math-say.mjs';

const OUT = 'public/math-toolkit/say';
const KOKORO_PY = process.env.KOKORO_PY || join(homedir(), '.venvs/kokoro/bin/python');
mkdirSync(OUT, { recursive: true });
const tmp = mkdtempSync(join(tmpdir(), 'math-say-'));

const py = spawn(KOKORO_PY, ['scripts/kokoro_say.py'], { stdio: ['pipe', 'pipe', 'inherit'] });
const lines = createInterface({ input: py.stdout });
const pending = new Map();
lines.on('line', (line) => {
  const msg = JSON.parse(line);
  if (msg.ready) {
    for (const s of SAY) {
      const wav = join(tmp, `${s.file}.wav`);
      pending.set(wav, s);
      py.stdin.write(JSON.stringify({ text: s.spoken, out: wav }) + '\n');
    }
    return;
  }
  const s = pending.get(msg.out);
  if (msg.error) { console.error('FAILED', s.file, msg.error); process.exitCode = 1; }
  else {
    const mp3 = join(OUT, `${s.file}.mp3`);
    // Trim Kokoro's leading/trailing silence to 0.1 s, mono 64 kbps like the Listen clips.
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', msg.out,
      '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,adelay=100,apad=pad_dur=0.1',
      '-ac', '1', '-codec:a', 'libmp3lame', '-b:a', '64k', mp3]);
    console.log(`${mp3}  (${msg.seconds}s raw) "${s.spoken}"`);
  }
  pending.delete(msg.out);
  if (pending.size === 0) { py.stdin.end(); rmSync(tmp, { recursive: true, force: true }); }
});
