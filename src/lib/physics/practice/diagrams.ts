type Point = readonly [x: number, y: number];
type Tone = 'ink' | 'accent';
type Mark =
  | { kind: 'line' | 'arrow'; from: Point; to: Point; tone: Tone }
  | { kind: 'dot'; at: Point; tone: Tone }
  | { kind: 'text'; at: Point; label: string; anchor: 'start' | 'middle' | 'end' };

export interface Diagram {
  description: string;
  marks: Mark[];
  height: number;
}
export const line = (from: Point, to: Point, tone: Tone = 'ink'): Mark => ({ kind: 'line', from, to, tone });
export const arrow = (from: Point, to: Point, tone: Tone = 'ink'): Mark => ({ kind: 'arrow', from, to, tone });
export const dot = (at: Point, tone: Tone = 'ink'): Mark => ({ kind: 'dot', at, tone });
export const label = (at: Point, text: string, anchor: 'start' | 'middle' | 'end' = 'middle'): Mark =>
  ({ kind: 'text', at, label: text, anchor });

export function textNumber(value: number): string {
  return String(value).replace(/-/gu, '−');
}

export function graph({
  xAxis, yAxis, points, description,
}: {
  xAxis: string; yAxis: string; points: Point[]; description: string;
}): Diagram {
  const lastX = points[points.length - 1][0];
  const minY = Math.min(0, ...points.map((point) => point[1]));
  const maxY = Math.max(0, ...points.map((point) => point[1]));
  const padding = (maxY - minY || 1) * 0.12;
  const x = (value: number) => 53 + value / lastX * 203;
  const y = (value: number) => 133 - (value - minY + padding) / (maxY - minY + 2 * padding) * 95;
  const zero = y(0);
  const marks: Mark[] = [
    arrow([53, 133], [53, 35]), arrow([53, zero], [274, zero]),
    label([16, 20], yAxis, 'start'), label([280, 183], xAxis, 'end'),
  ];
  for (const [index, [xValue, yValue]] of points.entries()) {
    const at = [x(xValue), y(yValue)] as const;
    const previous = points[index - 1];
    if (previous) marks.push(line([x(previous[0]), y(previous[1])], at, 'accent'));
    const tightTick = previous && at[0] - x(previous[0]) < 32;
    marks.push(dot(at, 'accent'), label([at[0], tightTick ? 172 : 157], textNumber(xValue)));
    if (yValue !== previous?.[1]) {
      const onLeft = index === 0;
      marks.push(label([onLeft ? at[0] - 7 : at[0] + 7, at[1] - 7], textNumber(yValue), onLeft ? 'end' : 'start'));
    }
  }
  return { description, marks, height: 189 };
}

export function renderDiagram(svg: SVGSVGElement, diagram: Diagram) {
  const document = svg.ownerDocument;
  const namespace = 'http://www.w3.org/2000/svg';
  const add = (name: string, attributes: Record<string, string | number>) => {
    const element = document.createElementNS(namespace, name);
    for (const [attribute, value] of Object.entries(attributes)) element.setAttribute(attribute, String(value));
    svg.append(element);
    return element;
  };
  svg.replaceChildren();
  svg.setAttribute('viewBox', `0 0 300 ${diagram.height}`);
  svg.setAttribute('aria-label', diagram.description);
  for (const mark of diagram.marks) {
    if (mark.kind === 'text') {
      add('text', { x: mark.at[0], y: mark.at[1], 'text-anchor': mark.anchor }).textContent = mark.label;
    } else if (mark.kind === 'dot') {
      add('circle', { cx: mark.at[0], cy: mark.at[1], r: 3.5, class: mark.tone });
    } else {
      const [x1, y1] = mark.from;
      const [x2, y2] = mark.to;
      add('line', { x1, y1, x2, y2, class: mark.tone });
      if (mark.kind === 'arrow') {
        const angle = Math.atan2(y2 - y1, x2 - x1);
        const backX = x2 - 8 * Math.cos(angle);
        const backY = y2 - 8 * Math.sin(angle);
        const wingX = 4 * Math.sin(angle);
        const wingY = 4 * Math.cos(angle);
        add('polygon', {
          points: `${x2},${y2} ${backX + wingX},${backY - wingY} ${backX - wingX},${backY + wingY}`,
          class: mark.tone,
        });
      }
    }
  }
}
