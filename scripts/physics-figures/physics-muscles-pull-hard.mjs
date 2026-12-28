// Generate the A16 diagrams with Node. Distances are in meters and forces in newtons.
// SVG coordinates point down; force vectors and angles use up as positive.
import { mkdir, writeFile } from 'node:fs/promises';

const output = new URL('../../public/figures/physics-muscles-pull-hard/', import.meta.url);
const width = 360;
const c = {
  paper: '#f3f0e7', panel: '#fffcf5', ink: '#182d3e', guide: '#637180',
  bone: '#7b8894', body: '#dde5e8', tendon: '#00675c', joint: '#863052',
  load: '#91410f',
};

const point = (x, y) => [x, y];
const move = ([x, y], dx, dy) => point(x + dx, y + dy);
const polar = (origin, radius, angle) => move(origin, radius * Math.cos(angle), -radius * Math.sin(angle));
const xy = (p) => p.map((n) => +n.toFixed(3)).join(' ');
const degrees = (angle) => angle * Math.PI / 180;
const integer = (value) => Math.round(value).toLocaleString('en-US');
const newtons = (value) => `${integer(value)} N`;
const meters = (value, decimals = 2) => `${value.toFixed(decimals)} m`;
const cm = (value) => `${Math.round(value * 1000) / 10} cm`;

function label(x, y, value, { size = 16, color = c.ink, align = 'start', weight = 600 } = {}) {
  return `<text x="${x}" y="${y}" font-size="${size}" font-weight="${weight}" text-anchor="${align}" fill="${color}">${value}</text>`;
}

function path(d, stroke, weight, fill = 'none', dash = '') {
  return `<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${weight}" stroke-linecap="round" stroke-linejoin="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`;
}

function line(a, b, stroke = c.guide, weight = 1.3, dash = '') {
  return path(`M ${xy(a)} L ${xy(b)}`, stroke, weight, 'none', dash);
}

function dot(p, fill = c.ink, r = 4) {
  return `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="${fill}"/>`;
}

function box(x, y, w, h, fill, r = 0) {
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}"/>`;
}

function panel(top, height, title) {
  return box(10, top, width - 20, height, c.panel, 10)
    + label(24, top + 28, title, { size: 19, weight: 700 });
}

function head(tip, angle, color, size = 8) {
  const a = polar(tip, size, angle + Math.PI * 0.82);
  const b = polar(tip, size, angle - Math.PI * 0.82);
  return path(`M ${xy(a)} L ${xy(tip)} L ${xy(b)} Z`, color, 1, color);
}

function arrow(a, b, color, { weight = 3, dash = '' } = {}) {
  const angle = Math.atan2(a[1] - b[1], b[0] - a[0]);
  const size = Math.min(9, Math.hypot(b[0] - a[0], b[1] - a[1]) * 0.55);
  const shaftEnd = polar(b, size * 0.45, angle + Math.PI);
  return line(a, shaftEnd, color, weight, dash) + head(b, angle, color, size);
}

function force(origin, fx, fy, scale, color, options) {
  return arrow(origin, move(origin, fx * scale, -fy * scale), color, options);
}

function arc(origin, radius, start, end, color, weight = 2, showArrow = false) {
  const a = polar(origin, radius, start);
  const b = polar(origin, radius, end);
  const increasing = end > start;
  const large = Math.abs(end - start) > Math.PI ? 1 : 0;
  return path(`M ${xy(a)} A ${radius} ${radius} 0 ${large} ${increasing ? 0 : 1} ${xy(b)}`, color, weight)
    + (showArrow ? head(b, end + (increasing ? Math.PI / 2 : -Math.PI / 2), color) : '');
}

function dimension(x1, x2, y, text, textX = (x1 + x2) / 2, align = 'middle') {
  return line(point(x1, y), point(x2, y))
    + line(point(x1, y - 4), point(x1, y + 4))
    + line(point(x2, y - 4), point(x2, y + 4))
    + label(textX, y + 19, text, { align });
}

async function save(filename, height, body) {
  await writeFile(new URL(filename, output), `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">
  <g font-family="Arial, Helvetica, sans-serif" style="font-variant-numeric: tabular-nums">
    ${box(0, 0, width, height, c.paper)}
    ${body}
  </g>
</svg>
`);
}

const wristArm = 0.30;
const bicepsArm = 0.052;
const wristLoad = 70;
const torque = wristLoad * wristArm;
const bicepsY = torque / bicepsArm;
const jointY = wristLoad - bicepsY;

function elbowTorque() {
  const elbow = point(64, 168);
  const pxPerM = 830;
  const tendon = move(elbow, bicepsArm * pxPerM, 0);
  const wrist = move(elbow, wristArm * pxPerM, 0);
  const joint = point(elbow[0], 370);
  const effort = point(tendon[0], joint[1]);
  const load = point(wrist[0], joint[1]);
  const scale = 0.20;

  return panel(10, 220, 'Arm bent at 90°')
    + line(move(elbow, 0, -89), elbow, c.body, 32)
    + line(elbow, move(wrist, 5, 0), c.body, 29)
    + line(move(elbow, 0, -89), elbow, c.bone, 5)
    + line(elbow, wrist, c.bone, 5)
    + line(move(tendon, 0, -76), move(tendon, 0, -44), '#b4d9cb', 16)
    + line(move(tendon, 0, -60), tendon, c.tendon, 4)
    + path(`M ${xy(move(elbow, 0, -17))} h 17 v 17`, c.guide, 1.4)
    + dot(elbow) + dot(tendon, c.tendon)
    + label(tendon[0] + 13, 121, 'Biceps tendon', { color: c.tendon })
    + force(wrist, 0, -wristLoad, 0.42, c.load)
    + label(331, 217, newtons(wristLoad), { color: c.load, align: 'end' })
    + dimension(elbow[0], tendon[0], 197, cm(bicepsArm))

    + panel(240, 286, 'Forearm free-body diagram')
    + line(joint, load, c.bone, 7)
    + force(effort, 0, bicepsY, scale, c.tendon)
    + force(joint, 0, jointY, scale, c.joint)
    + force(load, 0, -wristLoad, scale, c.load)
    + dot(joint) + dot(effort, c.tendon, 3) + dot(load, c.load, 3)
    + label(effort[0] + 12, 309, `Biceps ${newtons(bicepsY)}`, { color: c.tendon })
    + label(joint[0] + 11, 409, 'Elbow reaction', { color: c.joint })
    + label(joint[0] + 11, 429, newtons(-jointY), { color: c.joint })
    + label(331, 413, `Wrist ${newtons(wristLoad)}`, { color: c.load, align: 'end' })
    + arc(point(183, 341), 13, degrees(-65), degrees(66), c.ink, 1.8, true)
    + label(204, 346, 'CCW is positive')
    + dimension(joint[0], effort[0], 456, meters(bicepsArm, 3), effort[0] + 10, 'start')
    + dimension(joint[0], load[0], 489, meters(wristArm));
}

function forceBalance() {
  const positions = [67, 166, 278];
  const base = point(positions[0], 177);
  const stackScale = 0.245;
  const up = move(base, 0, -bicepsY * stackScale);
  const down = point(positions[1], up[1] + wristLoad * stackScale);
  const pencil = [point(66, 339), point(123, 339), point(294, 339)];
  const pencilUp = (pencil[2][0] - pencil[0][0]) / (pencil[1][0] - pencil[0][0]);
  const tilt = degrees(75);
  const tension = bicepsY / Math.sin(tilt);
  const jointX = tension * Math.cos(tilt);
  const elbow = point(71, 575);
  const tendon = move(elbow, bicepsArm * 816, 0);
  const wrist = move(elbow, wristArm * 816, 0);
  const scale = 0.262;
  const verticalTip = move(tendon, 0, -bicepsY * scale);

  return panel(10, 222, '90° tendon · vertical balance')
    + line(move(base, -22, 0), point(318, base[1]), c.guide, 1.3, '4 5')
    + line(up, point(positions[1], up[1]), c.guide, 1.3, '4 5')
    + line(down, point(positions[2], down[1]), c.guide, 1.3, '4 5')
    + force(base, 0, bicepsY, stackScale, c.tendon)
    + force(point(positions[1], up[1]), 0, -wristLoad, stackScale, c.load)
    + force(point(positions[2], down[1]), 0, jointY, stackScale, c.joint)
    + label(77, 116, `+${newtons(bicepsY)}`, { color: c.tendon })
    + label(176, 72, `−${newtons(wristLoad)}`, { color: c.load })
    + label(267, 144, `−${newtons(-jointY)}`, { color: c.joint, align: 'end' })
    + label(positions[0], 201, 'Biceps', { align: 'middle' })
    + label(positions[1], 201, 'Wrist', { align: 'middle' })
    + label(positions[2], 201, 'Elbow', { align: 'middle' })
    + label(180, 222, 'Sum: 0 N', { align: 'middle' })

    + panel(242, 169, 'Try it with a pencil')
    + box(pencil[0][0] - 8, 307, 16, 28, c.body, 8)
    + box(pencil[1][0] - 8, 344, 16, 25, c.body, 8)
    + box(pencil[2][0] - 8, 307, 16, 28, c.body, 8)
    + line(move(pencil[0], -5, 0), pencil[2], c.bone, 6)
    + path(`M ${xy(move(pencil[2], -2, -3))} l 12 3 -12 3 Z`, c.bone, 1, c.bone)
    + force(pencil[0], 0, 1 - pencilUp, 14, c.joint)
    + force(pencil[1], 0, pencilUp, 14, c.tendon)
    + force(pencil[2], 0, -1, 14, c.load)
    + label(66, 396, 'Hold down', { align: 'middle', color: c.joint })
    + label(137, 306, 'Lift', { color: c.tendon })
    + label(290, 396, 'Press down', { align: 'middle', color: c.load })

    + panel(421, 315, '75° tendon · two directions')
    + line(elbow, wrist, c.bone, 7)
    + force(tendon, 0, bicepsY, scale, c.tendon, { weight: 1.7, dash: '4 4' })
    + force(verticalTip, -jointX, 0, scale, c.tendon, { weight: 1.7, dash: '4 4' })
    + force(tendon, -jointX, bicepsY, scale, c.tendon)
    + arc(tendon, 23, Math.PI, Math.PI - tilt, c.ink, 1.4)
    + label(57, 556, '75°')
    + label(134, 478, `Biceps pull ${newtons(tension)}`, { color: c.tendon })
    + label(134, 500, `↑ ${newtons(bicepsY)}`, { color: c.tendon })
    + label(134, 520, `← ${newtons(jointX)}`, { color: c.tendon })
    + force(elbow, jointX, 0, scale, c.joint)
    + force(elbow, 0, jointY, scale, c.joint)
    + force(wrist, 0, -wristLoad, scale, c.load)
    + dot(elbow) + dot(tendon, c.tendon, 3) + dot(wrist, c.load, 3)
    + label(109, 608, `→ ${newtons(jointX)}`, { color: c.joint })
    + label(82, 658, `↓ ${newtons(-jointY)}`, { color: c.joint })
    + label(330, 621, `Wrist ${newtons(wristLoad)}`, { color: c.load, align: 'end' })
    + label(42, 707, `Elbow reaction: ${newtons(Math.hypot(jointX, jointY))} down and right`, { color: c.joint });
}

function leverClasses() {
  const pivot = point(40, 167);
  const scale = 925;
  const shortening = 0.015;
  const rotation = shortening / bicepsArm;
  const sweep = wristArm * rotation;
  // Chords close the similar triangles; the labeled travel distances follow the arcs.
  const sweepArc = (radius) => {
    const start = polar(pivot, radius, 0);
    const finish = polar(pivot, radius, rotation);
    return line(start, finish, c.guide, 1.1, '3 4')
      + arc(pivot, radius, 0, rotation, c.tendon, 3, true)
      + dot(start, c.tendon, 3) + dot(finish, c.tendon, 3);
  };
  const elbow = point(50, 299);
  const attachment = move(elbow, bicepsArm * 850, 0);
  const wrist = move(elbow, wristArm * 850, 0);
  const skullEffort = point(64, 435);
  const neck = point(178, 435);
  const faceLoad = point(295, 435);
  const ballToAnkle = 0.12;
  const ballToHeel = 0.17;
  const ball = point(48, 622);
  const ankle = move(ball, ballToAnkle * 1490, 0);
  const heel = move(ball, ballToHeel * 1490, 0);
  const ground = 700;
  const achilles = ground * ballToAnkle / (ballToHeel - ballToAnkle);
  const ankleReaction = ground + achilles;
  const footForceScale = 0.039;
  const arcMidpoint = polar(pivot, bicepsArm * scale, rotation / 2);

  return panel(10, 220, 'One angle, two arc lengths')
    + line(pivot, polar(pivot, wristArm * scale, 0), c.bone, 5)
    + line(pivot, polar(pivot, wristArm * scale, rotation), c.ink, 5)
    + sweepArc(bicepsArm * scale) + sweepArc(wristArm * scale) + dot(pivot)
    + label(151, 116, 'Finish', { align: 'end' })
    + label(309, 192, 'Start', { align: 'end' })
    + label(298, 139, `Hand ${cm(sweep)}`, { align: 'end', color: c.tendon })
    + line(move(arcMidpoint, 6, 0), point(123, 198))
    + label(128, 207, `Biceps ${cm(shortening)}`, { color: c.tendon })

    + panel(240, 107, 'Third class · biceps')
    + line(elbow, wrist, c.bone, 5)
    + dot(elbow) + dot(attachment, c.tendon) + dot(wrist, c.load)
    + label(28, 325, 'Pivot')
    + label(95, 325, 'Effort', { color: c.tendon })
    + label(174, 325, `MA = ${(bicepsArm / wristArm).toFixed(2)}`)
    + label(326, 325, 'Load', { align: 'end', color: c.load })

    + panel(357, 130, 'First class · head and neck')
    + path(`M ${xy(move(neck, -77, 0))}
      Q ${xy(move(neck, -60, -43))} ${xy(move(neck, 18, -42))}
      Q ${xy(move(neck, 73, -42))} ${xy(move(faceLoad, -33, -17))}
      L ${xy(move(faceLoad, -16, -9))} ${xy(move(faceLoad, -29, 0))} Z`, c.bone, 1.3, c.body)
    + line(skullEffort, faceLoad, c.bone, 5)
    + dot(skullEffort, c.tendon) + dot(neck) + dot(faceLoad, c.load)
    + label(skullEffort[0], 461, 'Effort', { align: 'middle', color: c.tendon })
    + label(neck[0], 461, 'Pivot', { align: 'middle' })
    + label(faceLoad[0], 461, 'Load', { align: 'middle', color: c.load })

    + panel(497, 321, 'Second class · tiptoe')
    + path(`M ${xy(ball)} Q ${xy(move(ball, 32, -3))} ${xy(move(ankle, -23, -15))}
      L ${xy(move(ankle, -9, -42))} H ${ankle[0] + 15}
      Q ${xy(move(ankle, 36, -19))} ${xy(heel)} Z`, c.bone, 1.3, c.body)
    + line(ball, heel, c.bone, 5)
    + force(ball, 0, ground, footForceScale, c.load)
    + force(heel, 0, achilles, footForceScale, c.tendon)
    + force(ankle, 0, -ankleReaction, footForceScale, c.joint)
    + dot(ball) + dot(ankle, c.joint) + dot(heel, c.tendon)
    + label(25, 581, `Ground ${newtons(ground)}`, { color: c.load })
    + label(286, 554, `Achilles ${newtons(achilles)}`, { align: 'end', color: c.tendon })
    + label(26, 651, 'Ball (pivot)')
    + label(329, 651, 'Heel', { align: 'end' })
    + label(215, 685, 'Ankle', { align: 'end', color: c.joint })
    + label(215, 705, newtons(ankleReaction), { align: 'end', color: c.joint })
    + dimension(ball[0], ankle[0], 737, cm(ballToAnkle))
    + dimension(ball[0], heel[0], 775, cm(ballToHeel));
}

function backLoading() {
  const torsoWeight = 350;
  const boxWeight = 150;
  const muscleArm = 0.050;
  const torsoRadius = 0.35;
  const pxPerM = 390;

  function posture(top, title, torsoArm, boxArm, hipHeight, kneeOffset, boxDrop) {
    const hip = point(65, top + hipHeight);
    const tilt = Math.acos(torsoArm / torsoRadius);
    const torso = polar(hip, torsoRadius * pxPerM, tilt);
    const shoulder = polar(hip, 0.43 * pxPerM, tilt);
    const neck = polar(hip, 0.47 * pxPerM, tilt);
    const headCenter = move(neck, 7, -16);
    const hand = point(hip[0] + boxArm * pxPerM - 12, shoulder[1] + boxDrop);
    const load = move(hand, 12, 6);
    const knee = move(hip, kneeOffset, (top + 318 - hip[1]) * 0.61);
    const foot = point(hip[0] + kneeOffset * 0.35, top + 318);
    const compression = (torsoWeight * torsoArm + boxWeight * boxArm) / muscleArm;
    const compressionTip = polar(hip, 16, tilt + Math.PI / 2);
    const compressionTail = polar(compressionTip, compression * 0.026, tilt);
    const horizontal = tilt === 0;
    const compressionLabel = move(hip, horizontal ? -40 : 109, horizontal ? -56 : -35);
    const torsoLabel = move(torso, -12, horizontal ? 30 : 25);
    const boxLabel = move(load, horizontal ? -16 : 23, 26);
    const dimensionY = top + 343;

    return panel(top, 408, title)
      + line(hip, shoulder, c.body, 25)
      + line(hip, shoulder, c.bone, 4)
      + line(shoulder, neck, c.bone, 8)
      + dot(headCenter, c.body, 12)
      + path(`M ${xy(hip)} L ${xy(knee)} L ${xy(foot)} h 17`, c.bone, 10)
      + line(shoulder, hand, c.bone, 8)
      + box(load[0] - 15, load[1] - 13, 30, 26, '#ecd4ae', 2)
      + line(point(27, foot[1] + 6), point(331, foot[1] + 6), c.guide, 1.1)
      + line(move(torso, 0, 42), point(torso[0], dimensionY), c.guide, 1.2, '3 4')
      + line(move(load, 0, 23), point(load[0], dimensionY + 30), c.guide, 1.2, '3 4')
      + force(torso, 0, -torsoWeight, 0.092, c.load)
      + force(load, 0, -boxWeight, 0.092, c.load)
      + dot(hip)
      + arrow(compressionTail, compressionTip, c.joint, { weight: 4 })
      + label(...compressionLabel, newtons(compression), { color: c.joint, weight: 700 })
      + label(...move(compressionLabel, 0, 20), 'Muscle compression', { color: c.joint })
      + label(...torsoLabel, newtons(torsoWeight), { color: c.load, align: 'end' })
      + label(...boxLabel, newtons(boxWeight), {
        color: c.load, align: horizontal ? 'end' : 'start',
      })
      + dimension(hip[0], torso[0], dimensionY, `Torso ${meters(torsoArm)}`,
        horizontal ? (hip[0] + torso[0]) / 2 : load[0] + 11, horizontal ? 'middle' : 'start')
      + dimension(hip[0], load[0], dimensionY + 30, `Box ${meters(boxArm)}`, load[0] - 6, 'end');
  }

  return label(24, 33, 'Invented classroom model', { weight: 700 })
    + posture(48, 'A · Bent at the waist', 0.35, 0.60, 198, -14, 54)
    + posture(466, 'B · Knees bent, box close', 0.10, 0.20, 244, 50, 56)
    + label(24, 899, 'Weight and compression use different scales.', { size: 15 });
}

await mkdir(output, { recursive: true });
await save('elbow-torque.svg', 536, elbowTorque());
await save('elbow-force-balance.svg', 746, forceBalance());
await save('sweep-and-lever-classes.svg', 828, leverClasses());
await save('spine-moment-arms.svg', 912, backLoading());
