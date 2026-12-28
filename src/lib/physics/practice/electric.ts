import { choice, numeric, shown } from './core.ts';
import { arrow, dot, graph, label, line, textNumber } from './diagrams.ts';

const fieldAndForce = choice({
  id: 'b3-field-force', title: 'Change the probe charge', version: 1,
}, (random) => {
  const change = random(0, 2);
  const probe = ['Negative charge', 'No probe', 'Larger positive charge'][change];
  const force = ['The electric force reverses.', 'There is no force on a probe because the probe is gone.', 'The electric force gets larger.'][change];
  const choices = [
    'The field stays the same and the force reverses.',
    'The field stays the same and there is no force on a probe.',
    'The field stays the same and the force gets larger.',
  ];
  return {
    prompt: 'The two plates stay at fixed potentials. At the same spot, the positive probe is replaced as shown. Treat probes as too small to affect the sources. What happens to the electric field and to the force on the probe?',
    diagram: {
      height: 128,
      description: `Both views show the same plates at fixed voltage. Before, there is a positive probe at the center. After, the center has ${change === 1 ? 'no probe' : 'a ' + probe.toLowerCase()}.`,
      marks: [60, 200].flatMap((x, index) => [
        label([x + 20, 21], index === 0 ? 'Before' : 'After'),
        line([x - 19, 36], [x - 19, 85]), line([x + 59, 36], [x + 59, 85]),
        label([x - 26, 65], '+'), label([x + 66, 65], '−'),
        label([x + 20, 65], index === 0 ? '+' : ['−', '×', '++'][change]),
        label([x + 20, 108], index === 0 ? 'Positive charge' : probe),
      ]),
    },
    choices: [
      ...choices, 'Both the electric field and the force change with the probe.',
    ],
    answer: change,
    steps: [
      { cue: 'Identify the source of the electric field.', working: 'The plates still set the same electric field at the marked spot.' },
      { cue: 'Use the new probe charge to reason about the force.', working: force },
    ],
  };
});

const voltageSlope = numeric<{
  leftV: number; rightV: number; widthCm: number;
}>({
  id: 'b3-voltage-slope', title: 'How steep is the voltage drop?', version: 1,
  unit: 'V/m',
  fields: {
    leftV: { label: 'Voltage at the left end', unit: 'V' },
    rightV: { label: 'Voltage at the right end', unit: 'V' },
    widthCm: { label: 'Distance between the ends', unit: 'cm' },
  },
  sample: (random) => {
    const leftV = 5 * random(-20, 20);
    return { leftV, rightV: leftV + 5 * random(6, 20) * (random(0, 1) ? 1 : -1), widthCm: random(2, 8) };
  },
  solve: ({ leftV, rightV, widthCm }) => -(rightV - leftV) / (widthCm / 100),
  describe: ({ leftV, rightV, widthCm }, answer) => ({
    prompt: 'The graph shows the voltage changing steadily along a short line. What is the electric field: how many volts for every meter? Give it as positive if it pushes a positive charge to the right, and negative if to the left.',
    diagram: graph({
      xAxis: 'Position (cm)', yAxis: 'Voltage (V)', points: [[0, leftV], [widthCm, rightV]],
      description: `The voltage goes steadily from ${textNumber(leftV)} V at 0 cm to ${textNumber(rightV)} V at ${widthCm} cm.`,
    }),
    steps: [
      { cue: 'First find how much the voltage changes from the left end to the right end.', working: `Right minus left is ${shown(rightV - leftV)} V.` },
      { cue: 'Write the distance in meters.', working: `${widthCm} cm is ${shown(widthCm / 100)} m.` },
      { cue: 'Divide, then turn the sign around, because the push is toward the lower voltage.', working: `The field is ${shown(answer)} V/m (volts for every meter), pointing ${answer > 0 ? 'right' : 'left'}.` },
    ],
    mistakes: [
      { value: -answer, help: 'Check the direction. A positive charge is pushed toward the lower voltage.' },
      { value: answer / 100, help: 'Check the units: write the distance in meters.' },
    ],
  }),
});

const membraneForce = numeric<{
  changeMv: number; thicknessNm: number; chargeE: number; elementaryC: number;
}>({
  id: 'b3-membrane-force', title: 'Electric force in a model membrane', version: 1,
  unit: 'N',
  fields: {
    changeMv: { label: 'Inside potential minus outside potential', unit: 'mV' },
    thicknessNm: { label: 'Membrane thickness', unit: 'nm' },
    chargeE: { label: 'Signed ion charge in elementary charges', unit: 'e' },
    elementaryC: { label: 'Elementary charge used in this model', unit: 'C' },
  },
  sample: (random) => ({
    changeMv: -random(40, 90), thicknessNm: random(4, 8),
    chargeE: [-2, -1, 1, 2][random(0, 3)], elementaryC: 1.602e-19,
  }),
  solve: ({ changeMv, thicknessNm, chargeE, elementaryC }) =>
    -(changeMv / 1000) / (thicknessNm * 1e-9) * chargeE * elementaryC,
  describe: ({ changeMv, thicknessNm, chargeE, elementaryC }, answer) => {
    const field = -(changeMv / 1000) / (thicknessNm * 1e-9);
    const left = 84;
    const right = left + 16 * thicknessNm;
    return {
      prompt: 'Model a membrane as a flat slab with a uniform electric field. The outside is at zero potential and inward is positive. Treat the ion as a probe. What is the signed electric force on the ion inside the slab?',
      diagram: {
        height: 141,
        description: `Outside at left is zero millivolts and inside at right is ${textNumber(changeMv)} mV. The faces are ${thicknessNm} nm apart. The ion has charge ${textNumber(chargeE)} e. Positive direction is inward.`,
        marks: [
          line([left, 35], [left, 100]), line([right, 35], [right, 100]),
          label([left - 9, 60], 'Outside', 'end'), label([left - 9, 81], '0 mV', 'end'),
          label([right + 9, 60], 'Inside', 'start'), label([right + 9, 81], `${textNumber(changeMv)} mV`, 'start'),
          dot([(left + right) / 2, 67]), label([(left + right) / 2, 56], `${textNumber(chargeE)} e`),
          label([(left + right) / 2, 116], `${thicknessNm} nm`),
          arrow([110, 132], [153, 132]), label([162, 137], 'Inward', 'start'),
        ],
      },
      steps: [
        { cue: 'Convert the face-to-face voltage change and thickness to SI units.', working: `Use ${shown(changeMv / 1000)} V and ${shown(thicknessNm * 1e-9)} m.` },
        { cue: 'Find the signed electric field in the slab.', working: `The negative voltage slope gives an inward field of ${shown(field)} V/m.` },
        { cue: 'Multiply by the signed ion charge in coulombs.', working: `The charge is ${shown(chargeE * elementaryC)} C and the signed electric force is ${shown(answer)} N.` },
      ],
      mistakes: [
        { value: -answer, help: 'Check both signs. The field points toward lower potential, and a negative charge feels force opposite the field.' },
        { value: answer * 1000, help: 'Convert the membrane’s millivolts to volts.' },
        { value: answer * 1e-9, help: 'Convert nanometers to meters before dividing by thickness.' },
      ],
    };
  },
});

const pointSources = numeric<{
  leftNc: number; rightNc: number; distanceCm: number; coulombConstant: number;
}>({
  id: 'b3-point-field', title: 'Net electric field at a midpoint', version: 1,
  unit: 'N/C',
  fields: {
    leftNc: { label: 'Signed source charge at left', unit: 'nC' },
    rightNc: { label: 'Signed source charge at right', unit: 'nC' },
    distanceCm: { label: 'Distance from midpoint to either source', unit: 'cm' },
    coulombConstant: { label: 'Coulomb constant used in this model', unit: 'N·m²/C²' },
  },
  sample: (random) => {
    const leftNc = random(1, 10) / 2 * (random(0, 1) ? 1 : -1);
    return { leftNc, rightNc: -leftNc, distanceCm: random(2, 8), coulombConstant: 8.99e9 };
  },
  solve: ({ leftNc, rightNc, distanceCm, coulombConstant }) =>
    coulombConstant * (leftNc - rightNc) * 1e-9 / (distanceCm / 100) ** 2,
  describe: ({ leftNc, rightNc, distanceCm, coulombConstant }, answer) => {
    const distance = distanceCm / 100;
    const leftField = coulombConstant * leftNc * 1e-9 / distance ** 2;
    const rightField = -coulombConstant * rightNc * 1e-9 / distance ** 2;
    const left = 150 - 14 * distanceCm;
    const right = 150 + 14 * distanceCm;
    return {
      prompt: 'Only the two fixed point charges shown contribute to the electric field at the empty midpoint P. Treat the surrounding medium as vacuum and take right as positive. What is the signed field at P?',
      diagram: {
        height: 132,
        description: `The left source is ${textNumber(leftNc)} nC and the right source is ${textNumber(rightNc)} nC. The empty midpoint P is ${distanceCm} cm from each source. Right is positive.`,
        marks: [
          line([left, 60], [right, 60]), dot([left, 60], 'accent'), dot([right, 60], 'accent'), dot([150, 60]),
          label([left, 38], `${textNumber(leftNc)} nC`), label([right, 38], `${textNumber(rightNc)} nC`),
          label([150, 39], 'P'), label([150, 87], `P to either source: ${distanceCm} cm`),
          arrow([108, 112], [164, 112]), label([171, 117], 'Positive', 'start'),
        ],
      },
      steps: [
        { cue: 'Convert the distances and charges to SI units.', working: `The separation from each source to P is ${shown(distance)} m. The charges are ${shown(leftNc * 1e-9)} C and ${shown(rightNc * 1e-9)} C.` },
        { cue: 'Find each source field with its direction.', working: `Use k|q| / r² for each magnitude. Fields point away from positive charges and toward negative charges. The left source contributes ${shown(leftField)} N/C and the right source contributes ${shown(rightField)} N/C along the axis.` },
        { cue: 'Add the signed fields at P.', working: `The two contributions point the same way and give ${shown(answer)} N/C.` },
      ],
      mistakes: [
        { value: 0, help: 'At the midpoint the potentials cancel, but both fields point toward the negative source. Add their field contributions.' },
        { value: answer / 2, help: 'Include the field from both source charges.' },
        { value: answer * distance, help: 'A point charge’s electric field uses the square of the distance in the denominator.' },
      ],
    };
  },
});

const perMeter = numeric<{ volts: number; cm: number }>({
  id: 'b3-volts-per-meter', title: 'Volts for every meter', version: 1,
  unit: 'V/m',
  fields: {
    volts: { label: 'Voltage across the gap', unit: 'V' },
    cm: { label: 'Width of the gap', unit: 'cm' },
  },
  first: [{ volts: 12, cm: 4 }, { volts: 9, cm: 1 }, { volts: 6, cm: 2 }],
  sample: (random) => ({ volts: random(2, 60), cm: [1, 2, 4, 5][random(0, 3)] }),
  solve: ({ volts, cm }) => volts / (cm / 100),
  describe: ({ volts, cm }, answer) => ({
    prompt: `${volts} volts drop evenly across a gap of ${cm} ${cm === 1 ? 'centimeter' : 'centimeters'}. How many volts is that for every meter?`,
    diagram: {
      height: 110,
      description: `Two plates with ${volts} V between them, ${cm} cm apart.`,
      marks: [
        line([90, 14], [90, 74]), line([210, 14], [210, 74]), arrow([96, 44], [204, 44], 'accent'),
        label([150, 34], `${volts} V`), label([150, 98], `${cm} cm apart`),
      ],
    },
    steps: [
      { cue: 'First write the distance in meters.', working: `${cm} cm is ${shown(cm / 100)} m.` },
      { cue: 'Then divide the volts by the meters.', working: `${volts} V divided by ${shown(cm / 100)} m is ${shown(answer)} V/m: that many volts for every meter.` },
    ],
    mistakes: [
      { value: volts / cm, help: 'That is volts for every centimeter. There are 100 centimeters in a meter.' },
      { value: volts * cm / 100, help: 'Divide by the distance. Do not multiply.' },
    ],
  }),
});

export const electric = [perMeter, voltageSlope, fieldAndForce, membraneForce, pointSources];
