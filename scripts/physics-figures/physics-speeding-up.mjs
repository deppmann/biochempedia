import { mkdirSync, writeFileSync } from 'node:fs';

const output = new URL('../../public/figures/physics-speeding-up/', import.meta.url);
const width = 375;
const left = 55;
const right = 348;
const ink = '#23334b';
const muted = '#475569';
const blue = '#2257a0';
const orange = '#a04316';
const teal = '#08665e';

const escape = (value) => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;');
const signed = (value) => value > 0 ? `+${value}` : String(value).replace('-', '−');
const label = (x, y, value, style = '') => `<text x="${x}" y="${y}" ${style}>${escape(value)}</text>`;
const points = (vertices) => vertices.map((point) => point.map((n) => Number(n.toFixed(3))).join(',')).join(' ');
const polyline = (vertices, style) => `<polyline points="${points(vertices)}" ${style}/>`;
const polygon = (vertices, style) => `<polygon points="${points(vertices)}" ${style}/>`;
const stroke = (color, extra = '') => `fill="none" stroke="${color}" stroke-width="3" ${extra}`;
const dash = 'stroke-dasharray="6 5"';
const heading = (x, y, value) => label(x, y, value, 'font-size="18" font-weight="700"');
const colored = (color) => `fill="${color}" font-weight="700"`;
const dot = ([x, y], color) => `<circle cx="${x}" cy="${y}" r="4" fill="${color}" stroke="#fffdf8" stroke-width="1.5"/>`;

function plot(top, height, duration, [min, max], yTicks, tTicks, options = {}) {
  const bottom = top + height;
  const x = (t) => left + t / duration * (right - left);
  const y = (value) => bottom - (value - min) / (max - min) * height;
  const at = (t, value) => [x(t), y(value)];
  const grid = [
    ...yTicks.map((v) => polyline([at(0, v), at(duration, v)], `stroke="${v === 0 ? '#8793a4' : '#d9e0e8'}"`)),
    ...tTicks.slice(1).map((t) => polyline([at(t, min), at(t, max)], 'stroke="#e4e8ee"')),
  ].join('\n');
  const axes = [
    polyline([at(0, max), at(0, min), at(duration, min)], 'fill="none" stroke="#8793a4"'),
    ...yTicks.map((v) => label(left - 9, y(v) + 5, options.signed ? signed(v) : v, 'text-anchor="end"')),
    ...(options.hideTime ? [] : [
      ...tTicks.map((t) => label(x(t), bottom + 22, t, 'text-anchor="middle"')),
      label((left + right) / 2, bottom + 44, 'Time (s)', 'text-anchor="middle"'),
    ]),
  ].join('\n');
  return { at, x, y, grid, axes };
}

function quadratic(graph, start, end, value, slope, style) {
  // A quadratic Bézier is exact when its control point is halfway in time on the initial tangent.
  const half = (end - start) / 2;
  const curve = points([graph.at(start + half, value(start) + slope(start) * half), graph.at(end, value(end))]);
  return `<path d="M ${points([graph.at(start, value(start))])} Q ${curve}" ${style}/>`;
}

function figure(file, height, description, body) {
  writeFileSync(new URL(file, output), `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title">
  <title id="title">${escape(description)}</title>
  <rect width="${width}" height="${height}" fill="#fffdf8"/>
  <g font-family="Arial, sans-serif" font-size="16" fill="${ink}" stroke-linejoin="round">
    ${body.join('\n    ')}
  </g>
</svg>\n`);
}

const motion = (v0, a) => ({ v: (t) => v0 + a * t, x: (t) => v0 * t + a * t ** 2 / 2, a });
const triangleArea = (base, height) => base * height / 2;

function twoCars() {
  const carA = motion(25, 0);
  const carB = motion(0, 4);
  const end = 2;
  const times = [0, 1, end];
  const position = plot(77, 112, end, [0, 50], [0, 25, 50], times, { hideTime: true });
  const velocity = plot(242, 114, end, [0, 28], [0, 8, 25], times, { hideTime: true, signed: true });
  const acceleration = plot(413, 78, end, [0, 5], [0, 4], times, { signed: true });
  const riseRun = [velocity.at(0, carB.v(0)), velocity.at(end, carB.v(0)), velocity.at(end, carB.v(end))];
  figure('two-cars.svg', 552, 'Position, velocity and acceleration for two eastbound cars', [
    polyline([[22, 24], [48, 24]], stroke(blue)), label(57, 29, 'Car A', colored(blue)),
    polyline([[143, 24], [169, 24]], stroke(orange)), label(178, 29, 'Car B', colored(orange)),
    heading(20, 61, 'Position (m)'), position.grid, position.axes,
    polyline([position.at(0, carA.x(0)), position.at(end, carA.x(end))], stroke(blue)),
    quadratic(position, 0, end, carB.x, carB.v, stroke(orange)),
    heading(20, 224, 'Velocity (m/s)'), velocity.grid, velocity.axes,
    polyline([velocity.at(0, carA.v(0)), velocity.at(end, carA.v(end))], stroke(blue)),
    polyline(riseRun, stroke(orange, dash)),
    polyline([riseRun[0], riseRun[2]], stroke(orange)),
    label(velocity.x(1), velocity.y(carA.v(0)) + 23, 'a = 0 m/s²', colored(blue)),
    label(velocity.x(1), velocity.y(carB.v(end)) - 11, `a = ${signed(carB.a)} m/s²`, colored(orange)),
    heading(20, 395, 'Acceleration (m/s²)'), acceleration.grid, acceleration.axes,
    polyline([acceleration.at(0, carA.a), acceleration.at(end, carA.a)], stroke(blue)),
    polyline([acceleration.at(0, carB.a), acceleration.at(end, carB.a)], stroke(orange)),
  ]);
}

function fanCart() {
  const cart = motion(6, -2);
  const stop = -cart.v(0) / cart.a;
  const end = 2 * stop;
  const seconds = Array.from({ length: end + 1 }, (_, t) => t);
  const position = plot(65, 108, end, [0, 10], [0, 5, 9], seconds, { hideTime: true });
  const velocity = plot(231, 113, end, [-7, 7], [-6, 0, 6], seconds, { hideTime: true, signed: true });
  const acceleration = plot(396, 82, end, [-3, 1], [-2, 0], seconds, { signed: true });
  const guides = [1, stop, 5].flatMap((t) => [
    [position.at(t, 10), position.at(t, 0)],
    [velocity.at(t, 7), velocity.at(t, -7)],
    [acceleration.at(t, 1), acceleration.at(t, -3)],
  ].map((segment) => polyline(segment, `stroke="${t === stop ? '#536882' : '#a0adbf'}" ${dash}`)));
  figure('fan-cart.svg', 541, 'Fan-cart turnaround on three graphs with a shared time axis', [
    position.grid, velocity.grid, acceleration.grid, ...guides,
    heading(20, 45, 'Position (m)'), position.axes,
    quadratic(position, 0, end, cart.x, cart.v, stroke(blue)),
    ...seconds.map((t) => dot(position.at(t, cart.x(t)), blue)),
    label(position.x(stop) + 11, position.y(cart.x(stop)) + 27, `${signed(cart.x(stop))} m`, colored(blue)),
    heading(20, 213, 'Velocity (m/s)'), velocity.axes,
    polyline([velocity.at(0, cart.v(0)), velocity.at(end, cart.v(end))], stroke(orange)),
    dot(velocity.at(stop, cart.v(stop)), orange),
    label(velocity.x(stop) + 11, velocity.y(cart.v(stop)) - 10, '0 m/s', colored(orange)),
    heading(20, 378, 'Acceleration (m/s²)'), acceleration.axes,
    polyline([acceleration.at(0, cart.a), acceleration.at(end, cart.a)], stroke(teal)),
    dot(acceleration.at(stop, cart.a), teal),
    label(acceleration.x(stop) + 11, acceleration.y(cart.a) - 10, `${signed(cart.a)} m/s²`, colored(teal)),
  ]);
}

function displacement() {
  const scooter = motion(2, 3);
  const end = 4;
  const startSpeed = scooter.v(0);
  const endSpeed = scooter.v(end);
  const rectangle = startSpeed * end;
  const triangle = triangleArea(end, endSpeed - startSpeed);
  const panel = plot(82, 166, end, [0, 15], [0, startSpeed, endSpeed], [0, 1, 2, 3, end]);
  const base = [panel.at(0, 0), panel.at(end, 0), panel.at(end, startSpeed), panel.at(0, startSpeed)];
  const extra = [panel.at(0, startSpeed), panel.at(end, startSpeed), panel.at(end, endSpeed)];
  const early = 3;
  const late = 2 * early;
  const rest = motion(0, scooter.a);
  const doubled = plot(462, 166, late, [0, rest.v(late)], [0, rest.v(early), rest.v(late)], [0, early, late]);
  const a = doubled.at(0, 0);
  const b = doubled.at(early, 0);
  const c = doubled.at(late, 0);
  const d = doubled.at(early, rest.v(early));
  const e = doubled.at(late, rest.v(early));
  const f = doubled.at(late, rest.v(late));
  const tiles = [[a, b, d], [b, c, e], [b, d, e], [d, e, f]];
  figure('displacement.svg', 720, 'Velocity–time areas for a scooter and for motion from rest', [
    heading(20, 31, 'Scooter'), label(20, 59, 'Velocity (m/s)'), panel.grid,
    polygon(base, 'fill="#d4e6fb"'), polygon(extra, 'fill="#ffe7a0"'), panel.axes,
    polyline([panel.at(0, endSpeed), panel.at(end, endSpeed), panel.at(end, 0)], `fill="none" stroke="${muted}" stroke-width="1.6" ${dash}`),
    polyline([panel.at(0, startSpeed), panel.at(end, startSpeed)], 'stroke="#758791"'),
    polyline([extra[0], extra[2]], stroke(blue)),
    label(left + 12, panel.y(endSpeed) + 25, 'Common mistake', `fill="${muted}"`),
    label(left + 12, panel.y(endSpeed) + 46, `${endSpeed} × ${end} = ${endSpeed * end} m`, `fill="${muted}"`),
    label(panel.x(2.1), panel.y(startSpeed / 2) + 5, `${rectangle} m`, `text-anchor="middle" ${colored(blue)}`),
    label(panel.x(3), panel.y(6.3), `${triangle} m`, `text-anchor="middle" ${colored('#764c00')}`),
    label(20, 324, `Displacement = ${rectangle} + ${triangle} = ${rectangle + triangle} m`, colored(ink)),
    polyline([[20, 352], [355, 352]], 'stroke="#d9e0e8"'),
    heading(20, 388, 'Starting from rest'),
    label(20, 418, 'Velocity (m/s)'), label(350, 418, `a = ${signed(rest.a)} m/s²`, 'text-anchor="end"'),
    doubled.grid,
    ...tiles.map((tile, index) => polygon(tile, `fill="${index === 0 ? '#92cbc1' : '#d9eeea'}" stroke="${teal}" stroke-width="1.5"`)),
    doubled.axes,
    polyline([a, f], stroke(teal)),
    label(20, 698, `${late} s has 4 × the displacement of ${early} s`, colored(teal)),
  ]);
}

function sprinter() {
  const speeds = [0, 5, 8, 9, 9];
  const samples = speeds.map((speed, time) => [time, speed]);
  const end = 10;
  const firstSlope = speeds[1] - speeds[0];
  const prediction = firstSlope * end;
  const graph = plot(57, 256, end, [0, prediction], [0, 10, 20, 30, 40, prediction], [0, 2, 4, 6, 8, end]);
  // The first three one-second gains (5, 3, 1) fit a quadratic with zero slope at 3 s.
  // The final two samples are connected at that same constant speed.
  const curvature = (speeds[2] - 2 * speeds[1] + speeds[0]) / 2;
  const linear = firstSlope - curvature;
  const fit = (t) => speeds[0] + linear * t + curvature * t ** 2;
  const fitSlope = (t) => linear + 2 * curvature * t;
  const plateau = -linear / (2 * curvature);
  figure('sprinter.svg', 380, 'Sprinter’s sample velocities and a constant-acceleration extrapolation', [
    heading(20, 30, 'Velocity (m/s)'), graph.grid, graph.axes,
    polyline([graph.at(0, speeds[0]), graph.at(end, prediction)], stroke(orange, dash)),
    quadratic(graph, 0, plateau, fit, fitSlope, stroke(blue)),
    polyline([graph.at(plateau, fit(plateau)), graph.at(samples.length - 1, speeds.at(-1))], stroke(blue)),
    ...samples.map(([time, speed]) => dot(graph.at(time, speed), blue)),
    label(graph.x(3), graph.y(47), `${signed(prediction)} m/s at ${end} s`, colored(orange)),
    label(graph.x(3), graph.y(42), 'First-second slope', `fill="${orange}"`),
    label(graph.x(5), graph.y(8) + 5, 'Sprinter samples', colored(blue)),
  ]);
}

mkdirSync(output, { recursive: true });
twoCars();
fanCart();
displacement();
sprinter();
