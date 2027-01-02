import type { Field } from './content';
import type { Lang } from './store';
/** Reads what a learner types: "0,25", "1 234,5", "1,234.5" in English, "12 %", "3/8", "−2". */
export function read(text: string, lang: Lang): number {
  let s = text.replace(/[\s\u00a0\u202f€$%]/g, '').replace(/[−–]/g, '-');
  s = lang === 'en' && /^-?\d{1,3}(,\d{3})+(\.\d+)?$/.test(s) ? s.replace(/,/g, '') : s.replace(/,/g, '.');
  const f = /^(-?\d*\.?\d+)\/(\d*\.?\d+)$/.exec(s);
  if (f) return Number(f[1]) / Number(f[2]);
  return /^[-+]?(\d+\.?\d*|\.\d+)$/.test(s) ? Number(s) : NaN;
}
export const same = (text: string, f: Field, lang: Lang) => Math.abs(read(text, lang) - f.valeur) <= f.tolerance + 1e-12;
