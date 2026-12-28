import { mkdirSync, writeFileSync } from 'node:fs';

// Generate the lesson's figures with a phone-width viewBox. Each SVG carries its own palette.
const output = new URL('../../public/figures/physics-narrow-pipes/', import.meta.url);
const width = 360;
const ink = '#1b3043';
const muted = '#496078';
const border = '#cddae3';
const water = '#d9eff4';
const blue = '#00667c';
const rust = '#913f35';
const round = (value) => Number(value.toFixed(2));
const rect = (x, y, w, h, fill, extra = '') =>
  `<rect x="${round(x)}" y="${round(y)}" width="${round(w)}" height="${round(h)}" fill="${fill}" ${extra}/>`;
const line = (x1, y1, x2, y2, color = ink, weight = 1.5, extra = '') =>
  `<line x1="${round(x1)}" y1="${round(y1)}" x2="${round(x2)}" y2="${round(y2)}" stroke="${color}" stroke-width="${weight}" ${extra}/>`;
const label = (x, y, text, extra = '') =>
  `<text x="${x}" y="${y}" ${extra}>${text}</text>`;
const center = 'text-anchor="middle"';
const end = 'text-anchor="end"';
const small = `font-size="15" fill="${muted}"`;
const heading = 'font-size="20" font-weight="700"';
const strong = 'font-weight="700"';
const dash = 'stroke-dasharray="5 4"';
const sub = (text) => `<tspan font-size="12" baseline-shift="sub">${text}</tspan>`;
const dot = (x, y, radius, fill) =>
  `<circle cx="${round(x)}" cy="${round(y)}" r="${radius}" fill="${fill}"/>`;
const pointList = (points) => points.map(([x, y]) => `${round(x)},${round(y)}`).join(' ');
const trace = (points, color = blue, weight = 2, extra = '') =>
  `<polyline points="${pointList(points)}" fill="none" stroke="${color}" stroke-width="${weight}" ${extra}/>`;
const sample = (segments, point) => Array.from({ length: segments + 1 }, (_, i) => point(i / segments));

function arrow(x1, y1, x2, y2, color = blue, weight = 2.4) {
  const length = Math.hypot(x2 - x1, y2 - y1);
  const ux = (x2 - x1) / length;
  const uy = (y2 - y1) / length;
  const head = Math.min(7, length / 2);
  const baseX = x2 - head * ux;
  const baseY = y2 - head * uy;
  const points = [[x2, y2], [baseX - head * uy / 2, baseY + head * ux / 2],
    [baseX + head * uy / 2, baseY - head * ux / 2]];
  return line(x1, y1, baseX, baseY, color, weight) +
    `<polygon points="${pointList(points)}" fill="${color}"/>`;
}

const panel = (y, h) => rect(8, y, width - 16, h, '#fff', `rx="14" stroke="${border}"`);

function save(name, height, body) {
  // The larger intrinsic size also gives the lesson's zoom view room to enlarge labels.
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${2 * width}" height="${2 * height}" viewBox="0 0 ${width} ${height}">
  <g font-family="Arial, Helvetica, sans-serif" font-size="16" fill="${ink}" stroke-linecap="round" stroke-linejoin="round">
    ${rect(0, 0, width, height, '#edf4f7')}
    ${body}
  </g>
</svg>
`;
  writeFileSync(new URL(`${name}.svg`, output), svg);
}

function pressureDrop() {
  const lengthCm = 20;
  const restingHead = 30;
  const flowingHeads = [30, 20, 10];
  const pixelsPerCm = 7.5;
  const axisY = 310;
  const left = (width - lengthCm * pixelsPerCm) / 2;
  const right = width - left;
  const taps = flowingHeads.map((_, i) => left + (right - left) * i / (flowingHeads.length - 1));
  const headY = (head) => axisY - pixelsPerCm * head;
  const staticY = headY(restingHead);
  const halfBore = 11;
  const tapRadius = 8;
  const standpipes = taps.map((x, i) => {
    const top = staticY - 12;
    const bottom = axisY - halfBore;
    const waterY = headY(flowingHeads[i]);
    return rect(x - tapRadius, top, 2 * tapRadius, bottom - top, '#fff') +
      rect(x - tapRadius, waterY, 2 * tapRadius, bottom - waterY + 1, water) +
      line(x - tapRadius, top, x - tapRadius, bottom, muted) +
      line(x + tapRadius, top, x + tapRadius, bottom, muted);
  }).join('');
  const levels = taps.map((x, i) => {
    const y = headY(flowingHeads[i]);
    return line(x - tapRadius, y, x + tapRadius, y, blue, 3) +
      label(x + 13, y - 8, `${flowingHeads[i]} cm`, `fill="${blue}" ${strong}`);
  }).join('');

  // Equal area and a common force scale. Each wall arrow represents half of the net drag.
  const forcePerCm = 2.35;
  const inlet = flowingHeads[0] * forcePerCm;
  const outlet = flowingHeads.at(-1) * forcePerCm;
  const halfDrag = (inlet - outlet) / 2;
  const plugLeft = 109;
  const plugRight = 253;
  const plugY = 489;
  const plugRadius = 20;
  const capDepth = 7;
  const wallStart = 197;
  save('pressure-drop', 580, `
    ${panel(8, 360)}
    ${label(24, 36, 'Water heights in standpipes', heading)}
    ${line(24, 59, 48, 59, muted, 2, dash)}
    ${label(55, 64, 'At rest', small)}
    ${line(164, 59, 188, 59, blue, 2.5)}
    ${label(195, 64, 'Steady flow', small)}
    ${rect(left - tapRadius, axisY - halfBore, right - left + 2 * tapRadius, 2 * halfBore, water)}
    ${line(left - tapRadius, axisY - halfBore, right + tapRadius, axisY - halfBore, muted)}
    ${line(left - tapRadius, axisY + halfBore, right + tapRadius, axisY + halfBore, muted)}
    ${standpipes}
    ${line(left - tapRadius, staticY, right + tapRadius, staticY, muted, 2, dash)}
    ${trace(taps.map((x, i) => [x, headY(flowingHeads[i])]), blue)}
    ${levels}
    ${arrow(left + 18, axisY, right - 18, axisY)}
    ${line(left, 329, left, 340, muted)}
    ${line(right, 329, right, 340, muted)}
    ${line(left, 335, right, 335, muted)}
    ${label(width / 2, 356, `${lengthCm} cm`, center)}

    ${panel(378, 194)}
    ${label(24, 407, 'Forces on a liquid plug', heading)}
    ${label(width / 2, 437, 'Wall drag', `${center} fill="${rust}" ${strong}`)}
    <path d="M ${plugLeft} ${plugY - plugRadius} H ${plugRight}
      a ${capDepth} ${plugRadius} 0 0 1 0 ${2 * plugRadius} H ${plugLeft}
      a ${capDepth} ${plugRadius} 0 0 1 0 ${-2 * plugRadius} Z"
      fill="${water}" stroke="${muted}" stroke-width="1.5"/>
    <ellipse cx="${plugLeft}" cy="${plugY}" rx="${capDepth}" ry="${plugRadius}" fill="none" stroke="${muted}" stroke-width="1.5"/>
    ${[plugY - plugRadius, plugY + plugRadius].map((y) => arrow(wallStart, y, wallStart - halfDrag, y, rust, 3)).join('')}
    ${arrow(plugLeft - capDepth - inlet, plugY, plugLeft - capDepth, plugY, blue, 3)}
    ${arrow(plugRight + capDepth + outlet, plugY, plugRight + capDepth, plugY, blue, 3)}
    ${label(61, 474, `P${sub('in')} · A`, `${center} ${strong}`)}
    ${label(304, 474, `P${sub('out')} · A`, `${center} ${strong}`)}
    ${label(width / 2, 551, `(P${sub('in')} − P${sub('out')}) · A = wall drag`, `${center} ${strong}`)}
  `);
}

function velocityProfiles() {
  const topWall = 87;
  const bottomWall = 196;
  const gap = bottomWall - topWall;
  const velocityOrigin = 60;
  const platePeak = 147;
  const layers = [0, 0.25, 0.5, 0.75, 1];
  const plateArrows = layers.map((fraction) => {
    const y = bottomWall - fraction * gap;
    return fraction === 0 ? dot(velocityOrigin, y, 3.4, blue) :
      arrow(velocityOrigin, y, velocityOrigin + fraction * platePeak, y);
  }).join('');

  const wideRadius = 38;
  const sleeveFractions = [0.25, 0.5, 0.75, 1];
  const speedScale = 158;
  function pipe(y, radiusFraction, title) {
    const radius = wideRadius * radiusFraction;
    const origin = 141;
    // v(s) is proportional to (r² − s²) at the same pressure gradient and viscosity.
    const tip = (fraction) => origin + speedScale * radiusFraction ** 2 * (1 - fraction ** 2);
    const wallY = (fraction) => y + radius * fraction;
    return label(24, y - 52, title, strong) +
      label(332, y - 52, radiusFraction === 1 ? '1× peak' : '¼× peak', `${end} fill="${blue}" ${strong}`) +
      sleeveFractions.map((fraction) =>
        `<circle cx="72" cy="${y}" r="${radius * fraction}" fill="${fraction === 1 ? water : 'none'}"
          stroke="${muted}" stroke-width="${fraction === 1 ? 1.8 : 1}"/>`
      ).reverse().join('') +
      rect(127, wallY(-1), 205, 2 * radius, water) +
      [-1, 1].map((side) => sleeveFractions.map((fraction) => {
        const row = wallY(side * fraction);
        return line(127, row, 332, row, fraction === 1 ? muted : '#a7c4cd',
          fraction === 1 ? 1.8 : 0.8, fraction === 1 ? '' : dash);
      }).join('')).join('') +
      line(origin, wallY(-1), origin, wallY(1), muted, 1, dash) +
      trace(sample(40, (t) => [tip(2 * t - 1), wallY(2 * t - 1)])) +
      [-1, -0.75, -0.5, 0, 0.5, 0.75, 1].map((fraction) =>
        Math.abs(fraction) === 1 ? dot(origin, wallY(fraction), 3.4, blue) :
          arrow(origin, wallY(fraction), tip(fraction), wallY(fraction))
      ).join('');
  }

  save('no-slip-profiles', 592, `
    ${panel(8, 251)}
    ${label(24, 36, 'Shear between flat plates', heading)}
    ${label(24, 66, 'Moving plate · speed v', small)}
    ${label(215, 66, 'Force F', `fill="${rust}" ${strong}`)}
    ${arrow(276, 61, 327, 61, rust)}
    ${rect(34, topWall, 250, gap, water)}
    ${rect(34, topWall - 6, 250, 6, muted)}
    ${rect(34, bottomWall, 250, 6, muted)}
    ${trace([[velocityOrigin, bottomWall], [velocityOrigin + platePeak, topWall]])}
    ${plateArrows}
    ${line(302, topWall, 302, bottomWall, muted)}
    ${line(296, topWall, 308, topWall, muted)}
    ${line(296, bottomWall, 308, bottomWall, muted)}
    ${label(314, (topWall + bottomWall) / 2 + 5, 'd', strong)}
    ${label(34, 224, 'Fixed plate · v = 0', small)}
    ${label(326, 224, 'τ = F/A', `${end} ${strong}`)}
    ${label(326, 245, 'γ̇ = v/d', `${end} ${strong}`)}

    ${panel(269, 315)}
    ${label(24, 298, 'Flow in round pipes', heading)}
    ${label(24, 322, 'Same ΔP/L and viscosity', small)}
    ${pipe(391, 1, 'Wide pipe · radius r')}
    ${pipe(504, 0.5, 'Narrow pipe · radius r/2')}
    ${dot(29, 542, 3.4, blue)}
    ${label(41, 547, 'v = 0 at the walls', small)}
    ${label(24, 571, 'Narrow pipe: ¼ of peak and average speed', `font-size="15" ${strong}`)}
  `);
}

function modelLimits() {
  const barStart = 83;
  const barScale = 17;
  const viscosityAtOne = [[35, 8.81], [50, 12.2]];
  const bars = viscosityAtOne.map(([hematocrit, viscosity], i) => {
    const y = 108 + 34 * i;
    const length = viscosity * barScale;
    return label(24, y + 5, `${hematocrit}%`, strong) +
      rect(barStart, y - 10, length, 20, blue, 'rx="3"') +
      label(barStart + length + 8, y + 5, viscosity, strong);
  }).join('');

  // Méndez-Mora et al. (2021), §3 and Eq. 16: fit, with no synthetic data markers.
  const eta = (rate) => 10.674 * rate ** -0.148;
  const minRate = 0.5;
  const maxRate = 20;
  const logSpan = Math.log(maxRate / minRate);
  const plotX = (rate) => 58 + 258 * Math.log(rate / minRate) / logSpan;
  const plotY = (viscosity) => 344 - (viscosity - 6) * 15;
  const graph = [7, 9, 11, 13].map((viscosity) => {
    const y = plotY(viscosity);
    return label(48, y + 5, viscosity, `${end} ${small}`) + line(58, y, 316, y, border, 1);
  }).join('') + [0.5, 1, 5, 20].map((rate) => {
    const x = plotX(rate);
    return line(x, 344, x, 350, muted) + label(x, 369, rate, `${center} ${small}`);
  }).join('') + line(58, 239, 58, 344, muted) + line(58, 344, 316, 344, muted) +
    trace(sample(60, (t) => {
      const rate = minRate * Math.exp(t * logSpan);
      return [plotX(rate), plotY(eta(rate))];
    }), rust, 2.8);

  function cells(cx, cy, aligned) {
    return Array.from({ length: 4 }, (_, i) => {
      const x = aligned ? cx + (i - 1.5) * 24 : cx + (i - 1.5) * 12;
      const y = aligned ? cy : cy + (i % 2 - 0.5) * 8;
      const tilt = aligned ? 0 : (i - 1.5) * 46;
      const ry = aligned ? 4.5 : 6.5;
      return `<g transform="translate(${x} ${y}) rotate(${tilt})">
        <ellipse rx="10" ry="${ry}" fill="#f2c2b9" stroke="${rust}" stroke-width="1.3"/>
        <path d="M -4 0 Q 0 3 4 0" fill="none" stroke="${rust}" stroke-width="1.1"/>
      </g>`;
    }).join('');
  }

  // Idealized dye filaments. Loops use a growing rotating displacement along the downstream axis.
  function dyePipe(y, speed, diameter, turbulent) {
    const re = 1000 * speed * diameter / 0.001;
    const filament = (phase, spread) => sample(180, (t) => {
      const growth = Math.min(1, Math.max(0, (t - 0.15) / 0.35));
      const amplitude = Math.min(growth, 20 * (1 - t));
      const angle = t * 10 * Math.PI + phase;
      const x = 36 + 287 * t + amplitude * (18 * Math.cos(angle) + 4 * Math.sin(1.7 * angle));
      const dy = amplitude * (9 * Math.sin(angle) + 3 * Math.sin(1.45 * angle) + spread);
      return [x, y + dy];
    });
    const dye = turbulent ?
      trace(filament(0.8, 5), blue, 1.4, 'opacity="0.55"') +
      trace(filament(-0.8, -5), blue, 1.4, 'opacity="0.55"') +
      trace(filament(0, 0), blue, 2.4) :
      trace([[36, y], [323, y]], blue, 2.6);
    return label(24, y - 31, turbulent ? 'Turbulent' : 'Laminar', strong) +
      label(332, y - 31, `Re = ${Math.round(re).toLocaleString('en-US')}`, `${end} ${small}`) +
      rect(24, y - 20, 308, 40, water) +
      line(24, y - 20, 332, y - 20, muted) + line(24, y + 20, 332, y + 20, muted) +
      dye;
  }

  save('model-limits', 712, `
    ${panel(8, 475)}
    ${label(24, 36, 'Apparent viscosity of blood', heading)}
    ${label(24, 62, 'Changing hematocrit at 1 s⁻¹', strong)}
    ${label(24, 84, 'Apparent viscosity (mPa·s)', small)}
    ${line(barStart, 94, barStart, 156, muted)}
    ${bars}
    ${line(24, 173, 336, 173, border)}
    ${label(24, 199, 'Changing shear at 42% hematocrit', strong)}
    ${label(24, 222, 'Apparent viscosity (mPa·s) · study fit', small)}
    ${graph}
    ${label(width / 2, 391, 'Shear rate (s⁻¹, log scale)', `${center} ${small}`)}
    ${cells(93, 418, false)}
    ${cells(262, 418, true)}
    ${label(93, 448, 'Cells cluster', `${center} ${small}`)}
    ${label(262, 448, 'Cells can align', `${center} ${small}`)}
    ${label(24, 470, 'Méndez-Mora et al. (2021)', small)}

    ${panel(493, 211)}
    ${label(24, 522, 'Dye streaks in water', heading)}
    ${dyePipe(577, 0.05, 0.002, false)}
    ${dyePipe(655, 2, 0.02, true)}
    ${label(24, 693, 'Schematic', small)}
  `);
}

mkdirSync(output, { recursive: true });
pressureDrop();
velocityProfiles();
modelLimits();
