import { mkdirSync, writeFileSync } from 'node:fs';

const output = new URL('../../public/figures/physics-glide/', import.meta.url);
const width = 375;
const ink = '#21354b';
const muted = '#53667c';
const grid = '#d0dae4';
const blue = '#23548d';
const orange = '#af430d';

function label(x, y, text, attributes = '') {
  return `<text x="${x}" y="${y}" ${attributes}>${text}</text>`;
}

function line(x1, y1, x2, y2, attributes = '') {
  return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" ${attributes}/>`;
}

function writeFigure(name, height, title, drawing) {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" width="${width}" height="${height}">
  <title>${title}</title>
  <rect width="${width}" height="${height}" rx="12" fill="#f8fafc"/>
  <g fill="${ink}" font-family="system-ui, sans-serif" font-size="16">
    ${drawing.join('\n    ')}
  </g>
</svg>
`;
  writeFileSync(new URL(name, output), svg);
}

function drawStageVelocity() {
  const samples = [[0, 0], [2, -0.8], [6, -0.8], [8, 0]];
  const x = (time) => 58 + 35 * time;
  const y = (velocity) => 85 - 100 * velocity;
  const left = x(samples[0][0]);
  const right = x(samples.at(-1)[0]);
  const bottom = 195;
  const endLabel = 'text-anchor="end"';
  const centerLabel = 'text-anchor="middle"';
  const heading = 'font-weight="700"';

  writeFigure('stage-velocity.svg', 250, 'Velocity of a stage sled', [
    label(17, 29, 'Velocity (m/s)', heading),
    label(355, 234, 'Time (s)', `${endLabel} ${heading}`),
    ...[0, -0.4, -0.8].flatMap((velocity) => [
      line(left - 4, y(velocity), right, y(velocity), `stroke="${velocity === 0 ? muted : grid}"`),
      label(left - 9, y(velocity) + 5, String(velocity).replace('-', '−'), endLabel),
    ]),
    ...samples.flatMap(([time]) => [
      line(x(time), 56, x(time), bottom, `stroke="${grid}" stroke-dasharray="4 4"`),
      label(x(time), 216, time, centerLabel),
    ]),
    line(left, 54, left, bottom, `stroke="${muted}"`),
    line(left, bottom, right, bottom, `stroke="${muted}"`),
    ...['A', 'B', 'C'].map((name, index) => {
      const midpoint = (samples[index][0] + samples[index + 1][0]) / 2;
      return label(x(midpoint), 61, name, `${heading} ${centerLabel}`);
    }),
    `<polyline points="${samples.map(([time, velocity]) => `${x(time)},${y(velocity)}`).join(' ')}" fill="none" stroke="${blue}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>`,
  ]);
}

function caseDot(x, y) {
  return `<circle cx="${x}" cy="${y}" r="6" fill="${orange}" stroke="#fff" stroke-width="1.5"/>`;
}

function drawBrakingBus() {
  const scale = 11;
  const busLength = 12 * scale;
  const initialSpeed = 4;
  const busAcceleration = -0.625;
  const busBack = (time) => initialSpeed * time + 0.5 * busAcceleration * time ** 2;
  const casePosition = (time) => 5 + initialSpeed * time;
  const roadOrigin = 97;
  const busOrigin = 144;
  const sampleTimes = [0, 2, 4];
  const heading = 'font-weight="700"';

  function snapshot(y, back, caseX) {
    const front = back + busLength;
    const bracketY = y + 17;
    return [
      `<path d="M${back},${y - 12} H${front - 10} Q${front},${y - 12} ${front},${y - 4} V${y + 4} Q${front},${y + 12} ${front - 10},${y + 12} H${back} Z" fill="#dce9f6" stroke="${blue}" stroke-width="1.5"/>`,
      line(front - 6, y - 8, front - 6, y + 8, `stroke="${blue}" stroke-width="2"`),
      caseDot(caseX, y),
      `<path d="M${caseX},${bracketY - 3} v6 m0,-3 H${front} m0,-3 v6" fill="none" stroke="${orange}" stroke-width="1.5"/>`,
    ];
  }

  writeFigure('braking-bus.svg', 367, 'The same braking bus from two viewpoints', [
    caseDot(28, 28),
    label(42, 34, 'Case'),
    label(351, 34, 'Bus front →', 'text-anchor="end"'),
    label(20, 77, 'View from the curb', heading),
    line(87, 92, 87, 200, `stroke="${muted}" stroke-dasharray="4 4"`),
    ...sampleTimes.flatMap((time, index) => {
      const y = 105 + index * 39;
      return [
        label(20, y + 5, `${time} s`),
        ...snapshot(y, roadOrigin + scale * busBack(time), roadOrigin + scale * casePosition(time)),
      ];
    }),
    line(20, 213, 355, 213, `stroke="${grid}"`),
    label(20, 239, 'View from a bus seat', heading),
    ...sampleTimes.flatMap((time, index) => {
      const y = 263 + index * 39;
      return [
        label(20, y + 5, `${time} s`),
        ...snapshot(y, busOrigin, busOrigin + scale * (casePosition(time) - busBack(time))),
      ];
    }),
  ]);
}

mkdirSync(output, { recursive: true });
drawStageVelocity();
drawBrakingBus();
