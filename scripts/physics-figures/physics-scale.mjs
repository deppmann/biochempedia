import { mkdirSync, writeFileSync } from 'node:fs';

const output = new URL('../../public/figures/physics-scale/', import.meta.url);
const width = 375;
const height = 440;
const centerX = width / 2;
const pixelsPerNewton = 1.4;
const weight = 5 * 9.8;
const pull = 14;
const slidingFriction = 11;
const horizontal = '#2257a0';
const vertical = '#08665e';
const coordinate = (number) => Number(number.toFixed(2));

function arrow(centerY, dx, dy, force, color) {
  const length = force * pixelsPerNewton;
  const tipX = coordinate(centerX + dx * length);
  const tipY = coordinate(centerY + dy * length);
  const baseX = coordinate(tipX - 7 * dx);
  const baseY = coordinate(tipY - 7 * dy);
  const corner = (side) => `${coordinate(baseX + side * 4 * dy)},${coordinate(baseY - side * 4 * dx)}`;
  return `<path d="M${centerX} ${centerY} L${baseX} ${baseY}" stroke="${color}" stroke-width="2.5"/>
    <polygon points="${tipX},${tipY} ${corner(1)} ${corner(-1)}" fill="${color}"/>`;
}

function panel(top, title, frictionName, friction) {
  const centerY = top + 102;
  return `<g>
    <rect x="8" y="${top}" width="359" height="192" rx="8" fill="#f4f7fa" stroke="#d7e1ec"/>
    <text x="22" y="${top + 27}" font-size="18" font-weight="700">${title}</text>
    ${arrow(centerY, 0, -1, weight, vertical)}
    ${arrow(centerY, 0, 1, weight, vertical)}
    ${arrow(centerY, 1, 0, pull, horizontal)}
    ${arrow(centerY, -1, 0, friction, horizontal)}
    <circle cx="${centerX}" cy="${centerY}" r="3.5" fill="#24334b"/>
    <g fill="${vertical}">
      <text x="201" y="${top + 39}">Normal force · ${weight} N</text>
      <text x="201" y="${top + 176}">Weight · ${weight} N</text>
    </g>
    <g fill="${horizontal}">
      <text x="153" y="${centerY - 5}" text-anchor="end">${frictionName}</text>
      <text x="153" y="${centerY + 15}" text-anchor="end">${friction} N</text>
      <text x="222" y="${centerY - 5}">Tension</text>
      <text x="222" y="${centerY + 15}">${pull} N</text>
    </g>
  </g>`;
}

const scaleForce = 20;
const scaleStart = 22;
const scaleEnd = scaleStart + scaleForce * pixelsPerNewton;

mkdirSync(output, { recursive: true });
writeFileSync(new URL('tray-forces.svg', output), `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title">
  <title id="title">Forces on a tray at rest and a tray sliding to the right</title>
  <rect width="${width}" height="${height}" rx="8" fill="#fffdf8"/>
  <g font-family="Arial, sans-serif" font-size="16" fill="#24334b">
    ${panel(8, 'Tray at rest', 'Static friction', pull)}
    ${panel(210, 'Tray sliding right', 'Kinetic friction', slidingFriction)}
    <path d="M${scaleStart} 413v10m0-5H${scaleEnd}m0-5v10" fill="none" stroke="#52647b" stroke-width="1.5"/>
    <text x="${scaleEnd + 10}" y="423">${scaleForce} N on either diagram</text>
  </g>
</svg>\n`);
