import { mkdirSync, writeFileSync } from 'node:fs';

const output = new URL('../../public/figures/physics-projectile/', import.meta.url);
const width = 375;
const height = 255;
const metersToPixels = 60;
const velocityScale = 12;
const accelerationScale = 3.5;
const sideways = 4;
const upward = 5.88;
const gravity = 9.8;
const top = upward / gravity;
const returnTime = 2 * top;

const origin = [40, 172];
const point = (x, y) => [origin[0] + x * metersToPixels, origin[1] - y * metersToPixels];
const position = (t) => point(sideways * t, upward * t - gravity * t ** 2 / 2);
const coordinates = (pair) => pair.map((value) => value.toFixed(2)).join(' ');

function arrow(start, end, kind) {
  return `<path d="M ${coordinates(start)} L ${coordinates(end)}" class="${kind}" marker-end="url(#${kind}-tip)"/>`;
}

const snapshotOffset = 0.4;
const times = [top - snapshotOffset, top, top + snapshotOffset];
const snapshots = times.map((t) => {
  const [x, y] = position(t);
  const tip = [x + sideways * velocityScale, y - (upward - gravity * t) * velocityScale];
  return `${arrow([x, y], tip, 'velocity')}<circle cx="${x}" cy="${y}" r="4" fill="#23334b"/>`;
});

const apex = position(top);
const down = [apex[0], apex[1] + gravity * accelerationScale];
// A quadratic Bézier follows the exact parabola when its control point is
// halfway across the plot and on the tangent at launch.
const control = point(sideways * top, upward * top);

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title description">
  <title id="title">Velocity and acceleration during an upward toss</title>
  <desc id="description">A same-scale side view of an ideal toss. The velocity arrows point along the curve. At the top, the velocity arrow is horizontal while the acceleration arrow points down. Arrow lengths use a separate scale for each quantity.</desc>
  <defs>
    <marker id="velocity-tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#2158a4"/>
    </marker>
    <marker id="acceleration-tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#a04316"/>
    </marker>
  </defs>
  <style>
    text { font: 16px Arial, sans-serif; fill: #23334b }
    .velocity { fill: none; stroke: #2158a4; stroke-width: 2.6 }
    .acceleration { fill: none; stroke: #a04316; stroke-width: 2.6; stroke-dasharray: 4 3 }
  </style>
  <rect width="375" height="255" rx="8" fill="#fffdf8"/>
  <path d="M40 39V172H346" fill="none" stroke="#69798a" stroke-width="1.3"/>
  <text x="13" y="26">Height above release</text>
  <text x="346" y="196" text-anchor="end">Distance forward</text>
  <path d="M ${coordinates(origin)} Q ${coordinates(control)} ${coordinates(position(returnTime))}" fill="none" stroke="#69798a" stroke-width="2"/>
  ${arrow(apex, down, 'acceleration')}
  ${snapshots.join('\n  ')}
  ${arrow([40, 219], [68, 219], 'velocity')}
  <text x="80" y="224">Velocity</text>
  ${arrow([40, 241], [68, 241], 'acceleration')}
  <text x="80" y="246">Acceleration at the apex</text>
</svg>
`;

mkdirSync(output, { recursive: true });
writeFileSync(new URL('turn-at-the-top.svg', output), svg);
