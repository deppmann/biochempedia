import { grade, relativeTolerance, type Family, type PracticeProblem, type Step } from './core.ts';
import { renderDiagram, textNumber } from './diagrams.ts';
import { freshSeed, sets, type PracticeSet } from './index.ts';
import {
  activeFamily, clearSet, loadSkill, recordAnswer, saveActiveFamily, updateSkill, type Mode,
} from './storage.ts';

function fillSteps(list: HTMLOListElement, steps: Step[], mode: Mode) {
  const doc = list.ownerDocument;
  list.replaceChildren(...steps.map(({ cue, working }, index) => {
    const li = doc.createElement('li');
    const heading = doc.createElement('strong');
    const body = doc.createElement('p');
    heading.textContent = cue;
    body.textContent = mode === 'partial' && index > 0 ? '_____ (your working)' : working;
    li.append(heading, body);
    return li;
  }));
}

export function startPractice(root: HTMLElement, set: PracticeSet) {
  const doc = root.ownerDocument;
  const get = <T extends Element>(name: string) => root.querySelector<T>(`[data-pp="${name}"]`)!;
  const skillSelect = get<HTMLSelectElement>('skill');
  const support = get<HTMLSelectElement>('support');
  const prompt = get<HTMLParagraphElement>('prompt');
  const givens = get<HTMLDListElement>('givens');
  const svg = get<SVGSVGElement>('diagram');
  const description = get<HTMLElement>('description');
  const work = get<HTMLOListElement>('work');
  const advance = get<HTMLButtonElement>('advance');
  const form = get<HTMLFormElement>('form');
  const numeric = get<HTMLElement>('numeric');
  const input = get<HTMLInputElement>('input');
  const choices = get<HTMLFieldSetElement>('choices');
  const instructions = get<HTMLElement>('instructions');
  const submit = get<HTMLButtonElement>('submit');
  const retry = get<HTMLButtonElement>('retry');
  const newNumbers = get<HTMLButtonElement>('new');
  const hint = get<HTMLDetailsElement>('hint');
  const solution = get<HTMLDetailsElement>('solution');
  const feedback = get<HTMLElement>('feedback');
  const status = get<HTMLElement>('status');
  const summary = get<HTMLElement>('summary');
  const review = get<HTMLButtonElement>('review');
  const only = root.dataset.skills?.split(',');
  const familyList: Family[] = only ? sets[set].filter((family) => only.includes(family.id))
    .sort((x, y) => only.indexOf(x.id) - only.indexOf(y.id)) : sets[set];
  let family = familyList.find(({ id }) => id === activeFamily(set)) ?? familyList[0];
  let mode: Mode;
  let seed: number;
  let problem: PracticeProblem;
  let checked: boolean;

  const nextDue = () => familyList
    .map((candidate) => ({ candidate, due: loadSkill(set, candidate).review?.due ?? Infinity }))
    .filter(({ due }) => due <= Date.now())
    .sort((first, second) => first.due - second.due)[0];

  function refreshProgress() {
    const { attempts, correct, soloCorrect } = loadSkill(set, family);
    summary.textContent = `${correct} of ${attempts} right · ${soloCorrect} with no help`;
    summary.closest<HTMLElement>('.pp-progress')!.hidden = attempts === 0;
    review.hidden = !nextDue();
  }

  function resetAnswer() {
    form.reset();
    checked = false;
    submit.disabled = false;
    retry.hidden = true;
    input.removeAttribute('aria-invalid');
    feedback.textContent = '';
  }

  function render() {
    skillSelect.value = family.id;
    support.value = mode;
    prompt.textContent = problem.prompt;
    renderDiagram(svg, problem.diagram);
    description.textContent = problem.diagram.description;
    givens.hidden = problem.kind !== 'numeric';
    givens.replaceChildren();
    if (problem.kind === 'numeric') {
      for (const { label, value, unit } of problem.fields) {
        const term = doc.createElement('dt');
        const data = doc.createElement('dd');
        term.textContent = label;
        data.textContent = `${textNumber(value)} ${unit}`;
        givens.append(term, data);
      }
    }

    form.hidden = mode === 'full';
    numeric.hidden = problem.kind !== 'numeric';
    choices.hidden = problem.kind !== 'choice';
    for (const option of choices.querySelectorAll('label')) option.remove();
    if (problem.kind === 'numeric') {
      const { unit } = problem;
      const said: Record<string, string> = { 'm/s²': ' (you can type m/s2)', 'V/m': ' (volts for every meter)', mL: ' (milliliters)' };
      instructions.textContent = `Write the number, then the unit: ${unit}${said[unit] ?? ''}. An answer within ${relativeTolerance * 100}% counts.`;
      input.placeholder = unit;
    } else {
      problem.choices.forEach((choice, index) => {
        const option = doc.createElement('label');
        const radio = doc.createElement('input');
        radio.type = 'radio';
        radio.name = 'choice';
        radio.value = String(index);
        option.append(radio, choice);
        choices.append(option);
      });
    }

    work.hidden = mode === 'solo';
    if (mode === 'solo') work.replaceChildren();
    else fillSteps(work, problem.steps, mode);
    advance.hidden = mode === 'solo';
    advance.textContent = mode === 'full' ? 'Continue with some steps' : 'Continue on your own';
    newNumbers.textContent = problem.kind === 'numeric' ? 'New numbers' : 'New diagram';
    hint.hidden = mode !== 'solo';
    hint.open = false;
    get('hint-text').textContent = problem.steps[0].cue;
    solution.hidden = mode === 'full';
    solution.open = false;
    get('solution-steps').replaceChildren();
    resetAnswer();
    refreshProgress();
  }

  function open(nextFamily: Family, nextMode: Mode, renew = false, reviewing = false) {
    const current = loadSkill(set, nextFamily);
    const saved = current.variants[nextMode];
    const otherSeeds = Object.values(current.variants).map((variant) => variant.seed);
    const used = renew && saved ? [saved.seed] : [];
    const step = ['full', 'partial', 'solo'].indexOf(nextMode);
    const nextSeed = !renew && saved ? saved.seed
      : !renew && nextFamily.kind === 'numeric' && step < nextFamily.fixed ? step
      : freshSeed(nextFamily, otherSeeds) ?? freshSeed(nextFamily, used);
    if (nextSeed === undefined) {
      status.textContent = 'There is no different version available for this step.';
      return false;
    }
    family = nextFamily;
    mode = nextMode;
    seed = nextSeed;
    problem = family.generate(seed);
    updateSkill(set, family, (skill) => {
      skill.mode = mode;
      if (renew || !saved) skill.variants[mode] = { seed };
      if (reviewing && skill.review) skill.review.seed = seed;
      else if (renew && mode === 'solo' && skill.review) delete skill.review.seed;
    });
    saveActiveFamily(set, family);
    render();
    return true;
  }

  function useHelp() {
    updateSkill(set, family, (skill) => {
      const variant = skill.variants[mode];
      if (variant?.seed === seed) variant.helped = true;
    });
  }

  function focusProblem(message: string) {
    status.textContent = message;
    prompt.focus();
  }

  skillSelect.addEventListener('change', () => {
    const selected = familyList.find(({ id }) => id === skillSelect.value);
    if (selected && open(selected, loadSkill(set, selected).mode)) status.textContent = '';
  });
  support.addEventListener('change', () => {
    const nextMode = support.value as Mode;
    if (open(family, nextMode)) status.textContent = '';
  });
  advance.addEventListener('click', () => {
    if (open(family, mode === 'full' ? 'partial' : 'solo')) focusProblem('Next practice problem.');
  });
  newNumbers.addEventListener('click', () => {
    if (open(family, mode, true)) focusProblem(problem.kind === 'numeric' ? 'New numbers.' : 'New diagram.');
  });
  review.addEventListener('click', () => {
    const due = nextDue();
    if (due && open(due.candidate, 'solo', true, true)) focusProblem('Review problem with a fresh setup.');
  });
  const clear = get<HTMLButtonElement>('clear');
  clear.addEventListener('click', () => {
    clearSet(set, familyList);
    open(familyList[0], 'full');
    status.textContent = 'Practice progress cleared for this lesson.';
  });
  doc.defaultView?.addEventListener('storage', refreshProgress);

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    if (checked || mode === 'full') return;
    const raw = problem.kind === 'numeric' ? input.value : new FormData(form).get('choice')?.toString() ?? '';
    const result = grade(problem, raw);
    feedback.textContent = result.message;
    if (problem.kind === 'numeric') input.setAttribute('aria-invalid', String(result.status === 'input'));
    if (result.status === 'input') return;
    checked = true;
    submit.disabled = true;
    retry.hidden = false;
    updateSkill(set, family, (skill) => {
      const assisted = mode !== 'solo' || hint.open || solution.open || skill.variants[mode]?.helped === true;
      recordAnswer(skill, mode, seed, assisted, result.status === 'correct');
    });
    refreshProgress();
    // Disabling the focused submit button can otherwise send keyboard focus to the page body.
    if (doc.activeElement === submit || doc.activeElement === doc.body) retry.focus();
  });
  retry.addEventListener('click', () => {
    resetAnswer();
    const firstInput = problem.kind === 'numeric' ? input : choices.querySelector('input');
    firstInput?.focus();
  });
  hint.addEventListener('toggle', () => { if (hint.open) useHelp(); });
  solution.addEventListener('toggle', () => {
    if (!solution.open) return;
    fillSteps(get<HTMLOListElement>('solution-steps'), problem.steps, 'full');
    useHelp();
  });
  open(family, loadSkill(set, family).mode);
  get<HTMLElement>('ready').hidden = false;
  get<HTMLElement>('loading').hidden = true;
}
