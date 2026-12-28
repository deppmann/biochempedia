import { choice, numeric, shown } from './core.ts';
import { arrow, dot, label, line } from './diagrams.ts';

const poiseuille = 'Assume steady, fully developed laminar flow of an incompressible Newtonian liquid in rigid circular tubes with no slip.';
function pipe(start: number, end: number, center: number, halfWidth: number) {
  return [
    line([start, center - halfWidth], [end, center - halfWidth]),
    line([start, center + halfWidth], [end, center + halfWidth]),
    arrow([start + 8, center], [end - 8, center], 'accent'),
  ];
}

const pipeRanking = choice({
  id: 'a24-speed-ranking', title: 'Rank two average speeds', version: 1,
}, (random) => {
  const inSeries = random(0, 1) === 0;
  const narrowFirst = random(0, 1) === 0;
  const narrow = narrowFirst ? 'A' : 'B';
  const wide = narrowFirst ? 'B' : 'A';
  const halfA = narrowFirst ? 9 : 17;
  const halfB = narrowFirst ? 17 : 9;
  const answer = narrowFirst === inSeries ? 0 : 1;
  const context = inSeries
    ? 'Sections A and B are in one unbranched round pipe carrying steady incompressible flow.'
    : 'Round tubes A and B have equal length and carry the same Newtonian liquid in fully developed laminar flow. The same pressure drop drives each tube.';
  const explanation = inSeries
    ? `The volume flow rate is the same through both sections. The same volume per second passes through a smaller area in ${narrow}, so its average speed is greater.`
    : `At the same pressure drop and length, the wider tube ${wide} has the larger average speed in this model.`;
  const seriesDiagram = [
    ...pipe(27, 150, 58, halfA), ...pipe(150, 273, 58, halfB),
    line([150, 58 - halfA], [150, 58 - halfB]), line([150, 58 + halfA], [150, 58 + halfB]),
    label([89, 99], 'Section A'), label([211, 99], 'Section B'),
  ];
  const separateDiagram = [
    ...pipe(100, 272, 36, halfA), ...pipe(100, 272, 94, halfB),
    label([76, 41], 'Tube A', 'end'), label([76, 99], 'Tube B', 'end'),
  ];
  return {
    prompt: `${context} Where is the average liquid speed larger?`,
    diagram: {
      height: inSeries ? 113 : 120,
      description: `${inSeries ? 'One pipe changes width from section A to section B.' : 'Tubes A and B are separate and have equal lengths.'} ${narrow} is narrower. Flow is left to right in both.`,
      marks: inSeries ? seriesDiagram : separateDiagram,
    },
    choices: ['A', 'B', 'The average speeds are equal.'],
    answer,
    steps: [
      { cue: 'Identify what is held equal.', working: inSeries ? 'Steady flow in one unbranched pipe fixes the volume per second.' : 'The driving pressure drop and tube length are equal.' },
      { cue: 'Relate the average speed to the tube width under those conditions.', working: explanation },
    ],
  };
});

const fullFlow = numeric<{
  radiusMm: number; lengthCm: number; dropPa: number; viscosityMpas: number;
}>({
  id: 'a24-pipe-flow', title: 'Flow through a round pipe', version: 1,
  unit: 'm³/s',
  fields: {
    radiusMm: { label: 'Inner radius', unit: 'mm' },
    lengthCm: { label: 'Pipe length', unit: 'cm' },
    dropPa: { label: 'Inlet pressure above outlet', unit: 'Pa' },
    viscosityMpas: { label: 'Dynamic viscosity', unit: 'mPa·s' },
  },
  sample: (random) => ({
    radiusMm: random(5, 12) / 10, lengthCm: random(8, 24), dropPa: random(12, 65), viscosityMpas: random(4, 20),
  }),
  solve: ({ radiusMm, lengthCm, dropPa, viscosityMpas }) =>
    Math.PI * (radiusMm / 1000) ** 4 * dropPa / (8 * (viscosityMpas / 1000) * (lengthCm / 100)),
  describe: ({ radiusMm, lengthCm, dropPa, viscosityMpas }, answer) => {
    const end = 97 + lengthCm * 7;
    const resistance = dropPa / answer;
    return {
      prompt: `${poiseuille} Flow from inlet to outlet is positive. What is the volume flow rate?`,
      diagram: {
        height: 134,
        description: `Pipe of inner radius ${radiusMm} mm and length ${lengthCm} cm. Inlet pressure exceeds outlet pressure by ${dropPa} Pa. The liquid viscosity is ${viscosityMpas} mPa·s.`,
        marks: [
          ...pipe(33, end, 67, radiusMm * 18), label([32, 30], 'Inlet', 'start'), label([end, 30], 'Outlet', 'end'),
          label([(33 + end) / 2, 106], `Radius ${radiusMm} mm`),
          label([(33 + end) / 2, 125], `Length ${lengthCm} cm`),
        ],
      },
      steps: [
        { cue: 'Convert the radius, length and viscosity to SI units.', working: `Use ${shown(radiusMm / 1000)} m, ${shown(lengthCm / 100)} m and ${shown(viscosityMpas / 1000)} Pa·s.` },
        { cue: 'Use the fourth power of the radius to find hydraulic resistance.', working: `With viscosity η, length L, and radius r, resistance R = 8ηL / (πr⁴). This gives ${shown(resistance)} Pa·s/m³.` },
        { cue: 'Divide the pressure drop by the hydraulic resistance.', working: `Dividing ${dropPa} Pa by the resistance gives ${shown(answer)} m³/s.` },
      ],
      mistakes: [
        { value: answer * 16, help: 'Use the inner radius in Poiseuille’s law. Doubling it to the diameter multiplies the result by sixteen.' },
        { value: answer / 1000, help: 'Convert millipascal-seconds to pascal-seconds before using SI dimensions.' },
        { value: answer * 1e9, help: 'The millimeter-to-meter conversion must be raised to the fourth power along with the radius.' },
      ],
    };
  },
});

const fixedFlow = numeric<{
  oldRadiusMm: number; newRadiusMm: number; oldDropPa: number;
}>({
  id: 'a24-fixed-flow-pressure', title: 'The push a narrower pipe needs', version: 1,
  unit: 'Pa',
  fields: {
    oldRadiusMm: { label: 'First pipe, center to wall', unit: 'mm' },
    newRadiusMm: { label: 'New pipe, center to wall', unit: 'mm' },
    oldDropPa: { label: 'Push on the first pipe (pressure difference)', unit: 'Pa' },
  },
  sample: (random) => ({ oldRadiusMm: random(10, 14) / 10, newRadiusMm: random(6, 8) / 10, oldDropPa: random(12, 60) }),
  solve: ({ oldRadiusMm, newRadiusMm, oldDropPa }) => oldDropPa * (oldRadiusMm / newRadiusMm) ** 4,
  describe: ({ oldRadiusMm, newRadiusMm, oldDropPa }, answer) => {
    const ratio = oldRadiusMm / newRadiusMm;
    return {
      prompt: 'A pipe is swapped for a narrower one of the same length. The same liquid has to come through, just as much each second, flowing smoothly. How big a push (pressure difference) does the narrow pipe need?',
      diagram: {
        height: 124,
        description: `Above is the first pipe, ${oldRadiusMm} mm from its center to its wall, with a push of ${oldDropPa} Pa. Below is the new pipe, ${newRadiusMm} mm from center to wall. They are the same length.`,
        marks: [
          ...pipe(113, 275, 33, oldRadiusMm * 14), ...pipe(113, 275, 93, newRadiusMm * 14),
          label([100, 30], 'First pipe', 'end'), label([100, 50], `${oldRadiusMm} mm`, 'end'),
          label([100, 90], 'New pipe', 'end'), label([100, 110], `${newRadiusMm} mm`, 'end'),
        ],
      },
      steps: [
        { cue: 'First decide: is it harder or easier to push liquid through a narrower pipe?', working: 'Harder. There is less room, and everything is closer to a wall.' },
        { cue: 'Find how many times narrower the new pipe is, and multiply that number by itself four times.', working: `It is ${shown(ratio)} times narrower. Four of those multiplied together make ${shown(ratio ** 4)}.` },
        { cue: 'The push has to be that many times bigger.', working: `${oldDropPa} Pa × ${shown(ratio ** 4)} is ${shown(answer)} Pa.` },
      ],
      mistakes: [
        { value: oldDropPa / ratio ** 4, help: 'A narrower pipe needs a bigger push, not a smaller one. Divide the wider radius by the narrower.' },
        { value: oldDropPa * ratio ** 2, help: 'You used the number twice. Room accounts for two, and the walls for two more: use it four times.' },
      ],
    };
  },
});

const seriesPressure = numeric<{
  wideRadiusMm: number; narrowRadiusMm: number; lengthCm: number; totalDropPa: number;
}>({
  id: 'a24-series-pressure', title: 'Pressure drop across a narrow section', version: 1,
  unit: 'Pa',
  fields: {
    wideRadiusMm: { label: 'Upstream tube inner radius', unit: 'mm' },
    narrowRadiusMm: { label: 'Downstream tube inner radius', unit: 'mm' },
    lengthCm: { label: 'Length of each tube', unit: 'cm' },
    totalDropPa: { label: 'Pressure drop across both tubes', unit: 'Pa' },
  },
  sample: (random) => ({
    wideRadiusMm: random(14, 20) / 10, narrowRadiusMm: random(7, 11) / 10,
    lengthCm: random(10, 20), totalDropPa: random(15, 80),
  }),
  solve: ({ wideRadiusMm, narrowRadiusMm, totalDropPa }) =>
    totalDropPa / (1 + (narrowRadiusMm / wideRadiusMm) ** 4),
  describe: ({ wideRadiusMm, narrowRadiusMm, lengthCm, totalDropPa }, answer) => {
    const join = 150;
    const outer = 16 * wideRadiusMm;
    const inner = 16 * narrowRadiusMm;
    const resistanceRatio = (wideRadiusMm / narrowRadiusMm) ** 4;
    return {
      prompt: `${poiseuille} Two tubes of equal length carry the same liquid in series. Ignore junction and entrance losses. What is the positive pressure drop across the narrower tube alone?`,
      diagram: {
        height: 145,
        description: `One flow path through a ${wideRadiusMm} mm radius tube and then a ${narrowRadiusMm} mm radius tube. Each is ${lengthCm} cm long. Total pressure drop is ${totalDropPa} Pa.`,
        marks: [
          ...pipe(25, join, 68, outer), ...pipe(join, 275, 68, inner),
          line([join, 68 - outer], [join, 68 - inner]), line([join, 68 + outer], [join, 68 + inner]),
          dot([join, 68]), label([150, 21], `Total drop ${totalDropPa} Pa`),
          label([86, 117], `Radius ${wideRadiusMm} mm`), label([213, 117], `Radius ${narrowRadiusMm} mm`),
          label([150, 137], `Length of each tube ${lengthCm} cm`),
        ],
      },
      steps: [
        { cue: 'Decide what the two tubes share in steady flow.', working: 'Every unit of liquid flowing through the wide tube also flows through the narrow tube each second.' },
        { cue: 'Compare the hydraulic resistances of the two tubes.', working: `The narrow tube has ${shown(resistanceRatio)} times the resistance of the wide tube.` },
        { cue: 'Share the total drop in proportion to the resistances.', working: `The narrow tube’s fraction is its resistance divided by the sum of the two resistances. Its share of ${totalDropPa} Pa is ${shown(answer)} Pa.` },
      ],
      mistakes: [
        { value: totalDropPa / 2, help: 'Series tubes share flow, but their pressure drops match only when their resistances match.' },
        { value: totalDropPa - answer, help: 'That is the drop across the wide tube. The narrow tube has the larger resistance and takes the larger drop.' },
      ],
    };
  },
});

const HOW: Record<string, { words: string; times: string; sum: (ml: number, answer: string) => string }> = {
  '0.5': { words: 'half as wide', times: '1/2 × 1/2 × 1/2 × 1/2 = 1/16', sum: (ml, a) => `${ml} mL ÷ 16 = ${a} mL` },
  '0.333': { words: 'a third as wide', times: '1/3 × 1/3 × 1/3 × 1/3 = 1/81', sum: (ml, a) => `${ml} mL ÷ 81 = ${a} mL` },
  '2': { words: 'twice as wide', times: '2 × 2 × 2 × 2 = 16', sum: (ml, a) => `${ml} mL × 16 = ${a} mL` },
};
const widthFlow = numeric<{ firstMl: number; firstMm: number; newMm: number }>({
  id: 'a24-width-flow', title: 'How much gets through?', version: 1,
  unit: 'mL',
  fields: {
    firstMl: { label: 'First pipe carries, each minute', unit: 'mL' },
    firstMm: { label: 'Width of the first pipe', unit: 'mm' },
    newMm: { label: 'Width of the new pipe', unit: 'mm' },
  },
  first: [{ firstMl: 80, firstMm: 6, newMm: 3 }, { firstMl: 81, firstMm: 6, newMm: 2 }, { firstMl: 10, firstMm: 3, newMm: 6 }],
  sample: (random) => {
    const kind = random(0, 2);
    if (kind === 0) { const firstMm = 2 * random(2, 10); return { firstMl: 16 * random(2, 12), firstMm, newMm: firstMm / 2 }; }
    if (kind === 1) { const newMm = random(1, 8); return { firstMl: 81 * random(1, 4), firstMm: 3 * newMm, newMm }; }
    const firstMm = random(2, 9);
    return { firstMl: 5 * random(2, 16), firstMm, newMm: 2 * firstMm };
  },
  solve: ({ firstMl, firstMm, newMm }) => firstMl * (newMm / firstMm) ** 4,
  describe: ({ firstMl, firstMm, newMm }, answer) => {
    const ratio = newMm / firstMm;
    const how = HOW[String(Number(ratio.toPrecision(3)))];
    return {
      prompt: `This pipe carries ${firstMl} milliliters in a minute. A new pipe is ${how.words}. It is the same length, carries the same liquid and gets the same push. How much does the new pipe carry in a minute?`,
      diagram: {
        height: 124,
        description: `Above, the first pipe: ${firstMm} mm wide, carrying ${firstMl} mL each minute. Below, the new pipe: ${newMm} mm wide and the same length.`,
        marks: [
          ...pipe(113, 275, 33, ratio > 1 ? 11 : 22), ...pipe(113, 275, 93, ratio > 1 ? 22 : 22 * ratio),
          label([100, 30], 'First pipe', 'end'), label([100, 50], `${firstMm} mm wide`, 'end'),
          label([100, 90], 'New pipe', 'end'), label([100, 110], `${newMm} mm wide`, 'end'),
        ],
      },
      steps: [
        { cue: 'First see how much wider or narrower the new pipe is.', working: `It is ${how.words}: ${newMm} mm instead of ${firstMm} mm.` },
        { cue: 'Use that number four times: twice for the room, twice for the speed.', working: `${how.times}.` },
        { cue: 'Now apply it to what the first pipe carries.', working: `${how.sum(firstMl, shown(answer))}. The new pipe carries ${shown(answer)} mL in a minute.` },
      ],
      mistakes: [
        { value: firstMl * ratio, help: 'The width changes two things, the room and the speed. It counts for more than once.' },
        { value: firstMl * ratio ** 2, help: 'That counts the room only. The speed changes as well.' },
      ],
    };
  },
});

export const fluids = [widthFlow, fullFlow, fixedFlow, pipeRanking, seriesPressure];
