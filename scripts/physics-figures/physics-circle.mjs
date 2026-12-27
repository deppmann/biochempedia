import { mkdirSync, writeFileSync } from 'node:fs';

const output = new URL('../../public/figures/physics-circle/', import.meta.url);
const width = 360;
const ink = '#1e3047';
const muted = '#56687d';
const blue = '#1e5697';
const red = '#a13d1d';
const dash = 'stroke-dasharray="4 5"';

function circle([x, y], radius, attributes) {
  return `<circle cx="${x}" cy="${y}" r="${radius}" ${attributes}/>`;
}

function line([x1, y1], [x2, y2], attributes) {
  return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" ${attributes}/>`;
}

function label(x, y, text, attributes = '') {
  return `<text x="${x}" y="${y}" ${attributes}>${text}</text>`;
}

function arrow(start, end, kind) {
  const color = { force: red, velocity: blue, support: muted }[kind];
  return line(start, end, `stroke="${color}" stroke-width="3.2" marker-end="url(#${kind})"`);
}

function add([x, y], [dx, dy], scale = 1) {
  return [x + dx * scale, y + dy * scale];
}

function figure(filename, height, title, description, shapes) {
  const markers = Object.entries({ force: red, velocity: blue, support: muted }).map(([id, color]) =>
    `<marker id="${id}" viewBox="0 0 10 10" markerWidth="3.6" markerHeight="3.6" refX="9.5" refY="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="${color}"/></marker>`
  );
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title desc">
  <title id="title">${title}</title>
  <desc id="desc">${description}</desc>
  <defs>${markers.join('')}</defs>
  <rect width="${width}" height="${height}" rx="12" fill="#fafcff"/>
  <g font-family="Arial, sans-serif" font-size="16" fill="${ink}">
    ${shapes.join('\n    ')}
  </g>
</svg>
`;
  writeFileSync(new URL(filename, output), svg);
}

function channelForces() {
  const center = [166, 135];
  const outerRadius = 87;
  const innerRadius = 57;
  const diskRadius = 11;
  const pathRadius = outerRadius - diskRadius;
  const disk = add(center, [1, 0], pathRadius);
  const wallLabelPoint = add(center, [Math.cos(Math.PI / 5), Math.sin(Math.PI / 5)], outerRadius);

  const body = [176, 337];
  const verticalLength = 47;

  figure('channel-forces.svg', 418, 'The channel and the forces on the disk',
    'The outer wall pushes the disk left toward the center. A separate force diagram shows that push and the two balanced vertical forces.', [
    label(20, 28, 'Channel from above', 'font-weight="700"'),
    circle(center, outerRadius, `fill="#e8f0fa" stroke="${ink}" stroke-width="2.5"`),
    circle(center, pathRadius, `fill="none" stroke="#7c91a9" ${dash}`),
    circle(center, innerRadius, `fill="#fafcff" stroke="${ink}" stroke-width="2.5"`),
    line(center, disk, `stroke="#7c91a9" ${dash}`),
    circle(center, 3.6, `fill="${ink}"`),
    label(center[0], center[1] + 20, 'Center', 'text-anchor="middle"'),
    circle(disk, diskRadius, `fill="#fff" stroke="${ink}" stroke-width="2"`),
    arrow(disk, add(disk, [-1, 0], 43), 'force'),
    label(256, 119, 'Disk'),
    line(wallLabelPoint, [261, 196], `stroke="${muted}" stroke-width="1.5"`),
    label(250, 216, 'Outer wall'),
    line([20, 240], [340, 240], 'stroke="#bdc9d7"'),
    label(20, 268, 'Forces on the disk', 'font-weight="700"'),
    arrow(body, add(body, [0, -1], verticalLength), 'support'),
    arrow(body, add(body, [0, 1], verticalLength), 'support'),
    arrow(body, add(body, [-1, 0], 62), 'force'),
    circle(body, 4, `fill="${ink}"`),
    label(195, 294, 'Table pushes up'),
    label(195, 389, 'Earth pulls down'),
    label(102, body[1] + 5, 'Wall pushes', `fill="${red}" text-anchor="end"`),
  ]);
}

function velocityChange() {
  const center = [140, 147];
  const radius = 81;
  const angles = [-Math.PI / 6, Math.PI / 6];
  const points = angles.map((angle) => add(center, [Math.cos(angle), -Math.sin(angle)], radius));
  const tangents = angles.map((angle) => [-Math.sin(angle), -Math.cos(angle)]);
  const pathTips = points.map((point, index) => add(point, tangents[index], 57));
  const tail = [182, 375];
  const tips = tangents.map((tangent) => add(tail, tangent, 89));

  figure('velocity-change.svg', 404, 'Velocity at two points and its change',
    'Enlarged copies of the equal tangent arrows share a tail. The change in velocity goes from the first tip to the second tip and points left.', [
    label(20, 28, 'Two points on the path', 'font-weight="700"'),
    circle(center, radius, `fill="none" stroke="${muted}" stroke-width="2"`),
    ...points.map((point) => line(center, point, `stroke="#7c91a9" ${dash}`)),
    circle(center, 3.5, `fill="${ink}"`),
    ...points.map((point, index) => arrow(point, pathTips[index], 'velocity')),
    ...points.map((point) => circle(point, 4, `fill="${ink}"`)),
    label(pathTips[0][0] + 9, pathTips[0][1] + 5, 'First', `fill="${blue}"`),
    label(pathTips[1][0] + 9, pathTips[1][1] + 5, 'Second', `fill="${blue}"`),
    line([20, 241], [340, 241], 'stroke="#bdc9d7"'),
    label(20, 266, 'Enlarged arrows with tails together', 'font-weight="700"'),
    ...tips.map((tip) => arrow(tail, tip, 'velocity')),
    arrow(tips[0], tips[1], 'force'),
    circle(tail, 4, `fill="${ink}"`),
    label(tail[0], tips[0][1] - 7, 'Velocity change', `fill="${red}" text-anchor="middle"`),
    label(tips[0][0] + 9, tips[0][1] + 5, 'First', `fill="${blue}"`),
    label(tips[1][0] - 9, tips[1][1] + 5, 'Second', `fill="${blue}" text-anchor="end"`),
  ]);
}

mkdirSync(output, { recursive: true });
channelForces();
velocityChange();
