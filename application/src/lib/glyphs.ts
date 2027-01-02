// The signs of the formulas. One formula becomes one path, made once.
import type { Formula } from './content';

let table: Record<string, string> = require('../content/glyphes.json');
export const addGlyphs = (more: Record<string, string>) => { table = { ...table, ...more }; };
const made = new WeakMap<Formula, string>();
const r = (n: number) => Math.round(n * 10) / 10;
export function pathOf(f: Formula): string {
  let d = made.get(f);
  if (d === undefined) {
    const out: string[] = [], [, , , g, bars] = f;
    for (let i = 0; i < g.length; i += 5) {
      const [name, x, y, a, b] = g.slice(i, i + 5) as [string, number, number, number, number];
      let even = false;                                         // glyphs hold only M, L, C and Z, with pairs of numbers
      out.push((table[name] ?? '').replace(/[MLCZ]|-?\d*\.?\d+/g, (t) => { if (/[MLCZ]/.test(t)) { even = false; return t; } even = !even; return even ? `${r(x + a * Number(t))} ` : `${r(-(y + b * Number(t)))} `; }));
    }
    for (let i = 0; i < bars.length; i += 4) { const [x, y, w, h] = bars.slice(i, i + 4); out.push(`M${x} ${-y}L${x + w} ${-y}L${x + w} ${-(y + h)}L${x} ${-(y + h)}Z`); }
    made.set(f, d = out.join(''));
  }
  return d;
}
