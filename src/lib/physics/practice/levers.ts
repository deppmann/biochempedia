import { choice, numeric, shown, type RandomInt } from './core.ts';
import { arrow, dot, label, line, type Diagram } from './diagrams.ts';

type Elbow = {
  wristN: number; armN: number; wristCm: number; armCm: number; attachmentCm: number; angleDeg: number;
};
const elbowFields = {
  wristN: { label: 'Wrist load', unit: 'N' },
  armN: { label: 'Forearm and hand weight', unit: 'N' },
  wristCm: { label: 'Elbow to wrist', unit: 'cm' },
  armCm: { label: 'Elbow to forearm and hand center of mass', unit: 'cm' },
  attachmentCm: { label: 'Elbow to tendon attachment along the forearm', unit: 'cm' },
  angleDeg: { label: 'Tendon angle above the inward horizontal', unit: '°' },
};
const radians = (degrees: number) => degrees * Math.PI / 180;

function sampleElbow(random: RandomInt, angleDeg: number): Elbow {
  return {
    wristN: random(40, 110), armN: random(12, 22), wristCm: random(27, 36),
    armCm: random(12, 17), attachmentCm: random(35, 55) / 10, angleDeg,
  };
}

function tension(g: Elbow): number {
  const momentArm = g.attachmentCm / 100 * Math.sin(radians(g.angleDeg));
  return (g.wristN * g.wristCm / 100 + g.armN * g.armCm / 100) / momentArm;
}

function jointComponents(g: Elbow) {
  const tendon = tension(g);
  return {
    x: tendon * Math.cos(radians(g.angleDeg)),
    y: g.wristN + g.armN - tendon * Math.sin(radians(g.angleDeg)),
  };
}

function elbowDiagram(g: Elbow): Diagram {
  const x = (distance: number) => 65 + distance * 5.6;
  const tendonX = x(g.attachmentCm);
  const wristX = x(g.wristCm);
  const armX = x(g.armCm);
  const angle = radians(g.angleDeg);
  return {
    height: 165,
    description: `Horizontal forearm with elbow at left. The tendon attaches ${g.attachmentCm} cm from the elbow and pulls up at ${g.angleDeg}° above the inward horizontal. The ${g.armN} N arm weight acts down at ${g.armCm} cm and the ${g.wristN} N wrist load acts down at ${g.wristCm} cm. Arrows show directions.`,
    marks: [
      line([65, 83], [wristX, 83]), dot([65, 83]), label([62, 106], 'Elbow', 'end'),
      arrow([tendonX, 83], [tendonX - 45 * Math.cos(angle), 83 - 45 * Math.sin(angle)], 'accent'),
      label([tendonX, 24], `Tendon · ${g.angleDeg}°`), label([tendonX + 5, 69], `${g.attachmentCm} cm`, 'start'),
      arrow([armX, 83], [armX, 111]), arrow([wristX, 83], [wristX, 111]),
      label([armX, 131], `${g.armN} N · ${g.armCm} cm`),
      label([wristX, 151], `${g.wristN} N · ${g.wristCm} cm`, 'end'),
    ],
  };
}

const elbowSetup = 'The forearm and hand are at rest, with the hand to the right. The biceps is the only muscle pulling in this model. Its tendon lies above the forearm. Gravity acts downward and the elbow joint force acts at the pivot.';

const elbowTension = numeric<Elbow>({
  id: 'a16-elbow-tension', title: 'How hard does the biceps pull?', version: 1,
  unit: 'N', fields: elbowFields,
  sample: (random) => sampleElbow(random, random(60, 90)),
  solve: tension,
  describe: (g, answer) => {
    const angle = radians(g.angleDeg);
    const torque = (g.wristN * g.wristCm + g.armN * g.armCm) / 100;
    const momentArm = g.attachmentCm / 100 * Math.sin(angle);
    return {
      prompt: 'Your forearm is held still with a weight in your hand. The forearm has a weight of its own, too. In this model the biceps is the only muscle working. How hard does it pull?',
      diagram: elbowDiagram(g),
      steps: [
        { cue: 'First add up how hard the two weights try to turn the arm down. Each is a force times its distance from the elbow.', working: `${g.wristN} N × ${shown(g.wristCm / 100)} m, plus ${g.armN} N × ${shown(g.armCm / 100)} m, is ${shown(torque)} newton-meters.` },
        { cue: 'Find the muscle’s useful distance from the elbow: the distance to where it attaches times the sine of its angle.', working: `That distance is ${shown(momentArm)} m.` },
        { cue: 'The muscle has to turn the arm up just as hard. Divide.', working: `${shown(torque)} newton-meters divided by ${shown(momentArm)} m is ${shown(answer)} N.` },
      ],
      mistakes: [
        { value: answer / 100, help: 'Check the units: write every distance in meters.' },
        { value: g.wristN * g.wristCm / (g.attachmentCm * Math.sin(angle)), help: 'You left out the forearm. It has weight too, and it also turns the arm down.' },
      ],
    };
  },
});

const elbowReaction = numeric<Elbow>({
  id: 'a16-elbow-reaction', title: 'Force at the elbow joint', version: 1,
  unit: 'N', fields: elbowFields,
  sample: (random) => sampleElbow(random, random(55, 70)),
  solve: (g) => {
    const { x, y } = jointComponents(g);
    return Math.hypot(x, y);
  },
  describe: (g, answer) => {
    const { x, y } = jointComponents(g);
    return {
      prompt: `${elbowSetup} Take right and up as positive. What is the magnitude of the joint force on the forearm?`,
      diagram: elbowDiagram(g),
      steps: [
        { cue: 'Use torque balance about the elbow to find the tendon tension.', working: `The tendon supplies ${shown(tension(g))} N along its slanted line of pull.` },
        { cue: 'Balance the total force separately to the right and upward.', working: `The joint balances the tendon’s leftward pull with ${shown(x)} N to the right. Subtract the tendon’s upward component from the two weights to get the joint’s vertical component of ${shown(y)} N.` },
        { cue: 'Combine the two perpendicular force components.', working: `The resultant magnitude is ${shown(answer)} N.` },
      ],
      mistakes: [
        { value: Math.abs(y), help: 'The tilted tendon also pulls sideways. Include the horizontal joint-force component.' },
        { value: -answer, help: 'Report the magnitude of the whole force, which is positive.' },
      ],
    };
  },
});

const tiptoe = numeric<{
  normalN: number; ankleCm: number; achillesCm: number;
}>({
  id: 'a16-tiptoe-joint', title: 'Joint force during a tiptoe stand', version: 1,
  unit: 'N',
  fields: {
    normalN: { label: 'Upward ground force on the ball of this foot', unit: 'N' },
    ankleCm: { label: 'Horizontal ball-to-ankle distance', unit: 'cm' },
    achillesCm: { label: 'Horizontal ball-to-Achilles distance', unit: 'cm' },
  },
  sample: (random) => {
    const ankleCm = random(10, 14);
    return { normalN: random(25, 80) * 10, ankleCm, achillesCm: ankleCm + random(4, 6) };
  },
  solve: ({ normalN, ankleCm, achillesCm }) => -normalN * achillesCm / (achillesCm - ankleCm),
  describe: ({ normalN, ankleCm, achillesCm }, answer) => {
    const ankleX = 39 + 10.5 * ankleCm;
    const heelX = 39 + 10.5 * achillesCm;
    const achilles = normalN * ankleCm / (achillesCm - ankleCm);
    return {
      prompt: 'One foot is held still on tiptoe. The ground pushes straight up at the ball of the foot and the Achilles tendon pulls straight up at the heel. Ignore foot weight. Take up as positive and counterclockwise torque as positive. What is the signed vertical force of the ankle joint on the foot?',
      diagram: {
        height: 126,
        description: `The ball of the foot is at left with ${normalN} N up. The ankle is ${ankleCm} cm to its right. The Achilles pulls up at ${achillesCm} cm to its right.`,
        marks: [
          line([39, 71], [heelX, 71]),
          arrow([39, 71], [39, 38], 'accent'), label([18, 25], `${normalN} N`, 'start'),
          dot([ankleX, 71]), label([ankleX, 93], 'Ankle'), label([ankleX, 113], `${ankleCm} cm`),
          arrow([heelX, 71], [heelX, 38], 'accent'), label([284, 25], 'Achilles', 'end'),
          label([heelX, 93], `${achillesCm} cm`), label([39, 93], 'Ball'),
        ],
      },
      steps: [
        { cue: 'Take torques about the ankle so the joint force has no moment arm.', working: `The ground acts ${ankleCm} cm to one side and the tendon ${achillesCm - ankleCm} cm to the other.` },
        { cue: 'Use the ground torque to find the Achilles pull.', working: `The upward Achilles force is ${shown(achilles)} N.` },
        { cue: 'Balance both upward forces with the signed joint force.', working: `The resulting joint force on the foot is ${shown(answer)} N, downward.` },
      ],
      mistakes: [
        { value: -answer, help: 'Both the ground and the tendon act upward, so the joint force on the foot is negative in this convention.' },
        { value: normalN - achilles, help: 'Both the ground and tendon forces point up. Add their magnitudes before taking the opposite sign.' },
      ],
    };
  },
});

const leverRanking = choice({
  id: 'a16-lever-ranking', title: 'Which muscle pulls harder?', version: 1,
}, (random) => {
  const nearer = random(0, 1);
  const near = nearer === 0 ? 'A' : 'B';
  const x = (row: number) => row === nearer ? 98 : 157;
  return {
    prompt: 'Two arms hold the same weight at the same place. In each one a muscle pulls straight up. Leave out the weight of the arms themselves. In which arm does the muscle have to pull harder to hold the weight still?',
    diagram: {
      height: 140,
      description: `In both arms the elbow is on the left and the weight is on the right. The muscle in arm ${near} is attached closer to the elbow.`,
      marks: [0, 1].flatMap((row) => {
        const y = 53 + row * 66;
        return [
          label([24, y + 5], row === 0 ? 'A' : 'B'), dot([53, y]),
          line([53, y], [246, y]), arrow([x(row), y], [x(row), y - 24], 'accent'),
          arrow([246, y - 25], [246, y]), label([x(row), y - 31], 'Muscle'),
          label([246, y - 31], 'Weight'),
        ];
      }),
    },
    choices: ['Arm A', 'Arm B', 'The same in both.'],
    answer: nearer,
    steps: [
      { cue: 'First look at the weights.', working: 'Both are the same and in the same place, so they try to turn each arm equally hard.' },
      { cue: 'Now look at where each muscle is attached.', working: `The muscle in arm ${near} is closer to the elbow, the hinge. Close to a hinge, it takes a harder pull to do the same turning.` },
    ],
  };
});

export const levers = [leverRanking, elbowTension, elbowReaction, tiptoe];
