// Exponents of mass, length, time and electric current, in that order.
type Dimensions = readonly [number, number, number, number];
type Unit = { scale: number; dimensions: Dimensions };
const units: Record<string, Unit> = {
  '1': { scale: 1, dimensions: [0, 0, 0, 0] },
  g: { scale: 1e-3, dimensions: [1, 0, 0, 0] },
  m: { scale: 1, dimensions: [0, 1, 0, 0] },
  s: { scale: 1, dimensions: [0, 0, 1, 0] },
  h: { scale: 3600, dimensions: [0, 0, 1, 0] },
  min: { scale: 60, dimensions: [0, 0, 1, 0] },
  A: { scale: 1, dimensions: [0, 0, 0, 1] },
  C: { scale: 1, dimensions: [0, 0, 1, 1] },
  N: { scale: 1, dimensions: [1, 1, -2, 0] },
  Pa: { scale: 1, dimensions: [1, -1, -2, 0] },
  J: { scale: 1, dimensions: [1, 2, -2, 0] },
  V: { scale: 1, dimensions: [1, 2, -3, -1] },
  L: { scale: 1e-3, dimensions: [0, 3, 0, 0] },
};
const prefixes: Record<string, number> = {
  Q: 1e30, R: 1e27, Y: 1e24, Z: 1e21, E: 1e18, P: 1e15, T: 1e12, G: 1e9, M: 1e6,
  k: 1e3, h: 1e2, da: 1e1, d: 1e-1, c: 1e-2, m: 1e-3, u: 1e-6, n: 1e-9,
  p: 1e-12, f: 1e-15, a: 1e-18, z: 1e-21, y: 1e-24, r: 1e-27, q: 1e-30,
};
const superscripts: Record<string, string> = {
  '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9',
  '⁺': '+', '⁻': '-',
};

function normalize(text: string): string {
  return text.trim().replace(/−/gu, '-').replace(/[µμ]/gu, 'u')
    .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+/gu, (power) => '^' + [...power].map((character) => superscripts[character]).join(''));
}

function resolveUnit(symbol: string): Unit | undefined {
  if (Object.hasOwn(units, symbol)) return units[symbol];
  const prefix = symbol.startsWith('da') ? 'da' : symbol[0];
  const base = symbol.slice(prefix.length);
  if (!Object.hasOwn(prefixes, prefix) || !Object.hasOwn(units, base) || base === '1' || base === 'h' || base === 'min') return;
  return { scale: prefixes[prefix] * units[base].scale, dimensions: units[base].dimensions };
}

function parseUnit(text: string): Unit | undefined {
  // A single slash puts the remaining factors in the denominator. Negative
  // powers also work, so V/m and V m^-1 describe the same unit.
  const sides = text.split('/');
  if (sides.length > 2) return;
  let scale = 1;
  const dimensions: [number, number, number, number] = [0, 0, 0, 0];
  for (const [side, terms] of sides.entries()) {
    const factors = terms.trim().replace(/\s*\^\s*/gu, '^').replace(/\s*[·⋅*]\s*/gu, ' ').split(/\s+/u);
    if (/^[·⋅*]|[·⋅*]$/u.test(terms.trim()) || /[·⋅*]\s*[·⋅*]/u.test(terms)) return;
    for (const factor of factors) {
      const token = /^(1|[A-Za-z]+)(?:\^?([+-]?\d+))?$/u.exec(factor);
      if (!token) return;
      const unit = resolveUnit(token[1]);
      const exponent = Number(token[2] ?? 1) * (side === 0 ? 1 : -1);
      if (!unit || Math.abs(exponent) > 12) return;
      scale *= unit.scale ** exponent;
      unit.dimensions.forEach((power, index) => { dimensions[index] += power * exponent; });
    }
  }
  if (!Number.isFinite(scale) || scale === 0) return;
  return { scale, dimensions };
}

export type ParsedAnswer = { status: 'ok'; value: number } |
  { status: 'number' | 'missing-unit' | 'unit' | 'dimension' };

/** Return a value in the requested answer unit, or the specific input problem. */
export function parseAnswer(raw: string, expectedUnit: string): ParsedAnswer {
  const text = normalize(raw);
  const match = /^([+-]?(?:\d+(?:\.\d*)?|\.\d+))(?:(?:[eE]([+-]?\d+))|(?:\s*[×x*]\s*10\s*\^\s*([+-]?\d+)))?(.*)$/u.exec(text);
  if (!match) return { status: 'number' };
  const exponent = match[2] ?? match[3];
  const value = Number(exponent === undefined ? match[1] : `${match[1]}e${exponent}`);
  if (!Number.isFinite(value) || (value === 0 && /[1-9]/u.test(match[1]))) return { status: 'number' };
  const unitText = match[4].trim();
  if (!unitText && expectedUnit !== '1') return { status: 'missing-unit' };
  const unit = parseUnit(unitText || '1');
  if (!unit) return { status: 'unit' };
  const target = parseUnit(normalize(expectedUnit));
  if (!target) throw new Error(`Invalid answer unit: ${expectedUnit}`);
  if (unit.dimensions.some((power, index) => power !== target.dimensions[index])) return { status: 'dimension' };
  const converted = value * (unit.scale / target.scale);
  if (!Number.isFinite(converted) || (converted === 0 && value !== 0)) return { status: 'number' };
  return { status: 'ok', value: converted };
}
