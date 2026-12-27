import { mkdirSync, writeFileSync } from 'node:fs';

const output = new URL('../../public/figures/physics-falling/', import.meta.url);
const width = 375;
const gravity = 9.8;
const ink = '#20314a';
const muted = '#475569';
const axis = '#75849a';
const grid = '#d8dfe6';
const blue = '#1b5292';

function line(x1, y1, x2, y2, color, thickness = 1) {
  return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${color}" stroke-width="${thickness}" />`;
}

function label(x, y, text, { anchor = 'start', bold = false } = {}) {
  return `<text x="${x}" y="${y}" text-anchor="${anchor}" font-weight="${bold ? 700 : 400}">${text}</text>`;
}

function dot(x, y, radius) {
  return `<circle cx="${x}" cy="${y}" r="${radius}" fill="${blue}" stroke="#fffdf8" stroke-width="2" />`;
}

function writeFigure(file, height, title, parts) {
  writeFileSync(new URL(file, output), `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title">
  <title id="title">${title}</title>
  <rect width="${width}" height="${height}" rx="8" fill="#fffdf8" />
  <g font-family="Arial, sans-serif" font-size="17" fill="${ink}">
    ${parts.join('\n    ')}
  </g>
</svg>
`);
}

mkdirSync(output, { recursive: true });

{
  const ruler = 68;
  const center = 166;
  const y = (cm) => Number((66 + cm * 5.6).toFixed(2));
  const ticks = [0, 10, 20, 30, 40, 50];
  const samples = [0, 0.08, 0.16, 0.24, 0.32];
  // Convert the modeled distance from meters to centimeters for the ruler.
  const positions = samples.map((time) => y(100 * gravity * time ** 2 / 2));
  const labelOffsets = [-5, 8, 0, 0, 0];
  const parts = [
    label(22, 29, 'Below release (cm)', { bold: true }),
    label(234, 29, 'Time (s)', { bold: true }),
    line(ruler, y(0), ruler, y(51), axis),
    line(center, positions[0], center, positions.at(-1), grid, 2),
  ];

  for (const cm of ticks) {
    parts.push(line(ruler - 6, y(cm), ruler, y(cm), axis));
    parts.push(line(ruler, y(cm), center + 9, y(cm), grid));
    parts.push(label(ruler - 13, y(cm) + 6, cm, { anchor: 'end' }));
  }

  for (const [index, time] of samples.entries()) {
    const position = positions[index];
    const annotation = position + labelOffsets[index];
    parts.push(line(center, position, 222, annotation, muted));
    parts.push(dot(center, position, 5.5));
    parts.push(label(234, annotation + 6, time.toFixed(2)));
  }

  writeFigure('drop-frames.svg', 376, 'Equal-time snapshots of a ball dropped from rest', parts);
}

{
  const left = 62;
  const right = 345;
  const top = 58;
  const bottom = 258;
  const peakTime = 0.4;
  const duration = 2 * peakTime;
  const launchSpeed = gravity * peakTime;
  const velocity = (time) => launchSpeed - gravity * time;
  const x = (time) => Number((left + (time / duration) * (right - left)).toFixed(2));
  const y = (speed) => Number((bottom - ((speed + 4.5) / 9) * (bottom - top)).toFixed(2));
  const peakX = x(peakTime);
  const zeroY = y(0);
  const parts = [label(22, 29, 'Velocity (m/s), up positive', { bold: true })];

  for (const speed of [4, 2, 0, -2, -4]) {
    const signed = speed > 0 ? `+${speed}` : String(speed).replace('-', '−');
    parts.push(line(left, y(speed), right, y(speed), speed === 0 ? axis : grid));
    parts.push(label(left - 12, y(speed) + 6, signed, { anchor: 'end' }));
  }

  for (const time of [0, 0.2, peakTime, 0.6, duration]) {
    parts.push(line(x(time), top, x(time), bottom + 5, time === 0 ? axis : grid));
    parts.push(label(x(time), bottom + 25, time.toFixed(1), { anchor: 'middle' }));
  }

  parts.push(
    line(left, bottom, right, bottom, axis),
    label((left + right) / 2, 311, 'Time (s)', { anchor: 'middle' }),
    line(x(0), y(velocity(0)), x(duration), y(velocity(duration)), blue, 3),
    line(peakX, zeroY, peakX + 10, zeroY - 15, muted),
    dot(peakX, zeroY, 6),
    label(peakX + 14, zeroY - 20, 'Top of the toss', { bold: true }),
  );

  writeFigure('toss-velocity.svg', 324, 'Velocity through the top of a vertical toss', parts);
}
