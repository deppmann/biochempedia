import { choice, numeric, shown } from './core.ts';
import { arrow, dot, graph, label, line, textNumber } from './diagrams.ts';

const motionSigns = choice({
  id: 'h3-motion-signs', title: 'Read the arrows', version: 1,
}, (random) => {
  const velocity = random(-1, 1);
  const acceleration = random(0, 1) === 0 ? -1 : 1;
  const direction = (sign: number) => sign > 0 ? 'east' : 'west';
  const moving = velocity === 0 ? 'The cart has zero velocity.' : `The velocity arrow points ${direction(velocity)}.`;
  const accelerating = `The acceleration arrow points ${direction(acceleration)}.`;
  const answer = velocity === 0 ? 2 : velocity === acceleration ? 0 : 1;
  const explanation = [
    'Both arrows point the same way, so the cart is speeding up.',
    'The two arrows point opposite ways, so the cart is slowing down.',
    `The cart is stopped for this instant. Its velocity is still changing, toward the ${direction(acceleration)}.`,
  ][answer];
  return {
    prompt: 'The arrows show a cart at one moment. What is the cart doing?',
    choices: ['It is moving and speeding up.', 'It is moving and slowing down.',
      'It is stopped for an instant, and its velocity is still changing.', 'It is moving at a steady velocity.'],
    answer,
    diagram: {
      height: 123, description: `East is to the right. ${moving} ${accelerating}`,
      marks: [
        label([90, 33], 'Velocity', 'end'), label([90, 70], 'Acceleration', 'end'),
        velocity === 0 ? label([150, 33], 'zero') : arrow([150, 29], [150 + 66 * velocity, 29], 'accent'),
        arrow([150, 66], [150 + 66 * acceleration, 66]),
        label([135, 107], 'West', 'end'), label([166, 107], 'East', 'start'),
      ],
    },
    steps: [
      { cue: 'Look at the velocity arrow first. It shows which way the cart is going.', working: moving },
      { cue: 'Now compare it with the acceleration arrow.', working: explanation },
    ],
  };
});

const speedUp = numeric<{ endMps: number; timeS: number }>({
  id: 'h3-speed-up', title: 'How much faster each second?', version: 1,
  unit: 'm/s²',
  fields: {
    endMps: { label: 'Speed at the end', unit: 'm/s' },
    timeS: { label: 'Time taken', unit: 's' },
  },
  first: [{ endMps: 12, timeS: 3 }, { endMps: 10, timeS: 5 }, { endMps: 18, timeS: 3 }],
  sample: (random) => {
    const timeS = random(2, 6);
    return { endMps: timeS * random(2, 8), timeS };
  },
  solve: ({ endMps, timeS }) => endMps / timeS,
  describe: ({ endMps, timeS }, answer) => ({
    prompt: `A car goes from 0 to ${endMps} meters per second in ${timeS} seconds, speeding up steadily. How much does its speed change in each second? Answer in meters per second, every second (m/s²).`,
    diagram: {
      height: 100,
      description: `At the start the car has a speed of 0 m/s. After ${timeS} s its speed is ${endMps} m/s.`,
      marks: [
        line([20, 58], [280, 58]), dot([32, 58]), dot([220, 58]), arrow([220, 40], [278, 40], 'accent'),
        label([10, 84], 'Start: 0 m/s', 'start'), label([290, 84], `After ${timeS} s: ${endMps} m/s`, 'end'),
      ],
    },
    steps: [
      { cue: 'First find how much the speed changed.', working: `From 0 to ${endMps} m/s is a change of ${endMps} m/s.` },
      { cue: 'Then share that change among the seconds.', working: `${endMps} m/s divided by ${timeS} s gives ${shown(answer)} m/s in each second, written ${shown(answer)} m/s².` },
    ],
    mistakes: [
      { value: endMps, help: 'That is how fast it is going at the end. Share the change among the seconds.' },
      { value: endMps * timeS, help: 'Divide by the time. Do not multiply.' },
    ],
  }),
});

const velocitySlope = numeric<{
  startMps: number; endMps: number; timeS: number;
}>({
  id: 'h3-velocity-slope', title: 'Find the change in each second', version: 1,
  unit: 'm/s²',
  fields: {
    startMps: { label: 'Velocity at the start', unit: 'm/s' },
    endMps: { label: 'Velocity at the end', unit: 'm/s' },
    timeS: { label: 'Time', unit: 's' },
  },
  sample: (random) => {
    const startMps = random(4, 9) * (random(0, 1) ? 1 : -1);
    const timeS = random(2, 4);
    return { startMps, endMps: startMps + random(-3, 3) * timeS, timeS };
  },
  solve: ({ startMps, endMps, timeS }) => (endMps - startMps) / timeS,
  describe: ({ startMps, endMps, timeS }, answer) => ({
    prompt: 'The graph shows the velocity of a cart, changing steadily. East counts as positive and west as negative. What is the cart’s acceleration: how much does its velocity change in each second?',
    diagram: graph({
      xAxis: 'Time (s)', yAxis: 'Velocity (m/s)', points: [[0, startMps], [timeS, endMps]],
      description: `The velocity goes steadily from ${textNumber(startMps)} m/s at the start to ${textNumber(endMps)} m/s after ${timeS} s.`,
    }),
    steps: [
      { cue: 'First find how much the velocity changed: the end minus the start.', working: `(${shown(endMps)}) − (${shown(startMps)}) = ${shown(endMps - startMps)} m/s.` },
      { cue: 'Then share that change among the seconds.', working: `${shown(endMps - startMps)} m/s divided by ${timeS} s gives ${shown(answer)} m/s in each second, written ${shown(answer)} m/s².` },
    ],
    mistakes: [
      { value: startMps, help: 'That is the velocity at the start. The question asks how fast the velocity changes.' },
      ...(answer === 0 ? [] : [{ value: -answer, help: 'Check the direction. Take the end minus the start, and keep the minus sign if there is one.' }]),
    ],
  }),
});

const displacement = numeric<{
  startMps: number; endMps: number; timeS: number;
}>({
  id: 'h3-signed-displacement', title: 'Displacement through a turnaround', version: 1,
  unit: 'm',
  fields: {
    startMps: { label: 'Initial velocity', unit: 'm/s' },
    endMps: { label: 'Final velocity', unit: 'm/s' },
    timeS: { label: 'Elapsed time', unit: 's' },
  },
  sample: (random) => {
    const direction = random(0, 1) ? 1 : -1;
    return { startMps: direction * random(4, 10), endMps: -direction * random(4, 10), timeS: random(5, 10) };
  },
  solve: ({ startMps, endMps, timeS }) => (startMps + endMps) * timeS / 2,
  describe: ({ startMps, endMps, timeS }, answer) => {
    const crossing = timeS * startMps / (startMps - endMps);
    const firstArea = crossing * startMps / 2;
    const secondArea = (timeS - crossing) * endMps / 2;
    return {
      prompt: 'A cart turns around under constant acceleration. East is positive. What is its signed displacement over the whole interval?',
      diagram: graph({
        xAxis: 'Time (s)', yAxis: 'Velocity (m/s)', points: [[0, startMps], [timeS, endMps]],
        description: `The straight graph crosses zero between velocities ${textNumber(startMps)} m/s at 0 s and ${textNumber(endMps)} m/s at ${timeS} s.`,
      }),
      steps: [
        { cue: 'Use the signed area under the velocity graph.', working: 'Area above zero contributes eastward displacement and area below zero contributes westward displacement.' },
        { cue: 'Find average velocity using the mean of the endpoint velocities.', working: `[(${shown(startMps)}) + (${shown(endMps)})] ÷ 2 gives a signed average of ${shown((startMps + endMps) / 2)} m/s.` },
        { cue: 'Multiply by the elapsed time.', working: `Over ${timeS} s, the total displacement is ${shown(answer)} m.` },
      ],
      mistakes: [
        { value: Math.abs(firstArea) + Math.abs(secondArea), help: 'Adding both areas as positive gives distance. Keep the area below zero negative for displacement.' },
        { value: (endMps - startMps) * timeS / 2, help: 'For the signed mean velocity, add the endpoint velocities before halving. Their difference measures a change in velocity.' },
      ],
    };
  },
});

const stopping = numeric<{
  speedMps: number; reactionS: number; brakingS: number;
}>({
  id: 'h3-stopping-distance', title: 'Reaction and braking distance', version: 1,
  unit: 'm',
  fields: {
    speedMps: { label: 'Speed before braking', unit: 'm/s' },
    reactionS: { label: 'Time before the brakes engage', unit: 's' },
    brakingS: { label: 'Time from braking to rest', unit: 's' },
  },
  sample: (random) => ({
    speedMps: random(10, 25), reactionS: random(1, 4) / 2, brakingS: random(3, 8),
  }),
  solve: ({ speedMps, reactionS, brakingS }) => speedMps * (reactionS + brakingS / 2),
  describe: ({ speedMps, reactionS, brakingS }, answer) => {
    const before = speedMps * reactionS;
    const after = speedMps * brakingS / 2;
    const totalTime = reactionS + brakingS;
    return {
      prompt: 'A driver continues east at constant speed while reacting, then brakes with constant acceleration until the car stops. How far does the car travel from seeing the signal to stopping?',
      diagram: graph({
        xAxis: 'Time (s)', yAxis: 'Velocity (m/s)', points: [[0, speedMps], [reactionS, speedMps], [totalTime, 0]],
        description: `Velocity holds at ${speedMps} m/s for ${reactionS} s, then falls linearly to zero over ${brakingS} s.`,
      }),
      steps: [
        { cue: 'Find the rectangular area during the reaction interval.', working: `${speedMps} m/s × ${reactionS} s gives ${shown(before)} m before braking.` },
        { cue: 'Find the triangular area during braking.', working: `½ × ${speedMps} m/s × ${brakingS} s gives ${shown(after)} m while braking.` },
        { cue: 'Add the distances for the two stages.', working: `From signal to stop, the car travels ${shown(answer)} m.` },
      ],
      mistakes: [
        { value: after, help: 'Include the distance the car travels before the brakes engage.' },
        { value: speedMps * totalTime, help: 'During braking the velocity falls to zero, so that part of the graph is a triangle.' },
      ],
    };
  },
});

export const motion = [speedUp, motionSigns, velocitySlope, displacement, stopping];
