// Side Hop recordings at one loudness (2026-12-03).
//
// Chris: "there seems to be a volume difference between the side hops and the normal text being read".
// Measured: lesson narration and films sit at about -26 LUFS (EBU R128 integrated), but Side Hop clips
// came in two groups, about -26 and about -16.7 (10 dB louder). This brings every card to TARGET.
//
//   node scripts/side-hops/loudness.mjs --dry-run   # measure every card, list the ones off by more than 1 dB
//   node scripts/side-hops/loudness.mjs             # fix those in public/side-hops/ (fetched from the site
//                                                   # when not on disk); then upload with upload-media.mjs
//
// The fix is a plain gain (ffmpeg volume=…dB), never compression, so the voice sounds the same, only
// quieter or louder; a clip that would clip is limited at -1 dBTP. import-kit.mjs calls normalizeClip()
// on every new card, so new recordings arrive at the same level.
import { execFile } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { promisify } from 'node:util';

const run = promisify(execFile);
export const TARGET = -26;     // LUFS: Kokoro narration and the films
export const TOLERANCE = 1;    // dB

/** Integrated loudness (LUFS) and true peak (dBTP) of an audio file. */
export async function measure(file) {
  const { stderr } = await run('ffmpeg', ['-hide_banner', '-nostats', '-i', file, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { maxBuffer: 64 << 20 });
  const tail = stderr.slice(stderr.lastIndexOf('Summary:'));
  const I = Number((/I:\s+(-?[\d.]+) LUFS/.exec(tail) || [])[1]);
  const peak = Number((/Peak:\s+(-?[\d.]+) dBFS/.exec(tail) || [])[1]);
  return { I, peak };
}

/** Bring one mp3 to TARGET in place, mono at its own bitrate. Returns the gain applied, or 0. */
export async function normalizeClip(file, known) {
  const { I, peak } = known ?? (await measure(file));
  if (!Number.isFinite(I)) throw new Error(`loudness: could not measure ${file}`);
  const gain = Math.round((TARGET - I) * 10) / 10;
  if (Math.abs(gain) <= TOLERANCE) return 0;
  const filters = [`volume=${gain}dB`];
  if (Number.isFinite(peak) && peak + gain > -1) filters.push('alimiter=limit=0.89:level=false');
  const tmp = `${file}.tmp.mp3`;
  // Keep the clip's own bitrate (Kokoro narration 64k, card recordings 80k).
  const { stdout } = await run('ffprobe', ['-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=bit_rate', '-of', 'csv=p=0', file]);
  const kbps = Math.max(48, Math.round((Number(stdout.trim()) || 64000) / 8000) * 8);
  await run('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-i', file, '-af', filters.join(','), '-ac', '1', '-b:a', `${kbps}k`, tmp]);
  renameSync(tmp, file);
  return gain;
}

async function main() {
  const dry = process.argv.includes('--dry-run');
  const files = [];
  for (const f of readdirSync('src/data/side-hops').filter((x) => x.endsWith('.json'))) {
    for (const h of JSON.parse(readFileSync(join('src/data/side-hops', f), 'utf8')).hops) if (h.audio?.file) files.push(h.audio.file);
  }
  let i = 0, off = 0, fixed = 0;
  const report = [];
  const worker = async () => {
    while (i < files.length) {
      const file = files[i++];
      const local = join('public', file);
      if (!existsSync(local)) {
        let body = null, status = 0;
        for (let t = 0; t < 4 && !body; t++) {
          try {
            const res = await fetch(`https://stemhop.com/${file}`);
            status = res.status;
            if (res.ok) body = Buffer.from(await res.arrayBuffer());
            else if (res.status === 404) break;
          } catch { await new Promise((r) => setTimeout(r, 1500 * (t + 1))); }   // a dropped connection: try again
        }
        if (!body) { report.push(`MISSING ${file} (${status || 'network'})`); continue; }
        mkdirSync(dirname(local), { recursive: true });
        writeFileSync(local, body);
      }
      const m = await measure(local);
      if (Math.abs(TARGET - m.I) <= TOLERANCE) continue;
      off++;
      report.push(`${m.I.toFixed(1)} LUFS  ${file}`);
      if (!dry) { await normalizeClip(local, m); fixed++; }
    }
  };
  await Promise.all(Array.from({ length: 6 }, worker));
  console.log(report.sort().join('\n'));
  console.log(`${files.length} card recordings measured; ${off} off by more than ${TOLERANCE} dB from ${TARGET} LUFS; ${dry ? 'nothing changed (--dry-run)' : `${fixed} fixed in public/side-hops/. Next: node scripts/upload-media.mjs`}`);
}

if (import.meta.url === `file://${process.argv[1]}`) main().catch((e) => { console.error(e); process.exit(1); });
