// Turns the text of the sessions (HTML-like marks, LaTeX) into what the app draws, once, before the app is built.
//   node scripts/formules.mjs raw.json [site folder]      (called by outils/application/contenu.py)
// Every formula becomes a list of glyphs (MathJax, New Computer Modern), so the phone needs neither a web page nor a connection.
import MathJax from '@mathjax/src';
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const OUT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'src', 'content');
const raw = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
await MathJax.init({ loader: { load: ['input/tex', 'output/svg', 'adaptors/liteDOM'] }, svg: { fontCache: 'none' }, startup: { typeset: false }, tex: { formatError: (_, e) => { throw e; } } });
const dom = MathJax.startup.adaptor;
const problems = [], notations = new Set();

// ---------------------------------------------------------------------------------------------------- formulas
const glyphIds = new Map(), glyphs = [];
const glyph = (d) => { if (!glyphIds.has(d)) { glyphIds.set(d, glyphs.length); glyphs.push(d); } return glyphIds.get(d); };
const r1 = (n) => Math.round(n * 10) / 10, num = (s) => parseFloat(s) || 0;

function move([x, y, a, b], text) {                       // translate and scale only: MathJax uses nothing else here
  for (const [, kind, args] of (text || '').matchAll(/(\w+)\(([^)]*)\)/g)) {
    const [p, q] = args.split(/[\s,]+/).map(Number);
    if (kind === 'translate') { x += a * p; y += b * (q || 0); }
    else if (kind === 'scale') { a *= p; b *= q ?? p; }
    else throw new Error(`transform ${kind}`);
  }
  return [x, y, a, b];
}
function box(d) {                                          // rough box of a straight bar
  const xs = [], ys = []; let x = 0, y = 0;
  for (const [, c, args] of d.matchAll(/([MLHVQTCZ])([^MLHVQTCZ]*)/g)) {
    const n = (args.match(/-?[\d.]+/g) || []).map(Number);
    if (c === 'H') { x = n[0]; xs.push(x); } else if (c === 'V') { y = n[0]; ys.push(y); } else for (let i = 0; i + 1 < n.length; i += 2) { x = n[i]; y = n[i + 1]; xs.push(x); ys.push(y); }
  }
  return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
}
function draw(node, at, out) {
  const k = dom.kind(node), g = (n) => dom.getAttribute(node, n);
  if (k === 'path') {
    const d = g('d'), [x, y, a, b] = move(at, g('transform'));
    if (d) out.g.push(glyph(d), r1(x), r1(y), Math.round(a * 1000) / 1000, Math.round(b * 1000) / 1000);
  } else if (k === 'rect') {
    const [x, y, a, b] = at;
    if (num(g('width')) && num(g('height'))) out.r.push(r1(x + a * num(g('x'))), r1(y + b * num(g('y'))), r1(a * num(g('width'))), r1(b * num(g('height'))));
  } else if (k === 'svg') {                                // a stretched bar, cut by its window: one rectangle
    const [vx, vy, vw, vh] = g('viewBox').split(' ').map(Number), [X, Y, A, B] = at;
    for (const p of dom.childNodes(node)) {
      const d = dom.getAttribute(p, 'd'); if (!d) continue;
      const [x, y, a, b] = move([0, 0, 1, 1], dom.getAttribute(p, 'transform')), [x1, y1, x2, y2] = box(d);
      const l = Math.max(vx, x + a * x1), r = Math.min(vx + vw, x + a * x2), t = Math.max(vy, y + b * y1), u = Math.min(vy + vh, y + b * y2);
      if (r > l && u > t) out.r.push(r1(X + A * (num(g('x')) + l - vx)), r1(Y + B * (num(g('y')) + t - vy)), r1(A * (r - l)), r1(B * (u - t)));
    }
  } else if (k === 'g') { const t = move(at, g('transform')); dom.childNodes(node).forEach((c) => draw(c, t, out)); }
  else if (k === 'text') throw new Error(`sign missing in the font: ${dom.textContent(node)}`);
  else if (k !== 'title' && k !== '#text') throw new Error(`element ${k}`);
}
const GAP = { 1: 0.111, 2: 0.167, 3: 0.222, 4: 0.278, 5: 0.333 }, done = new Map();
/** The pieces of a formula, in order, with the space before each one: the line may break between two pieces. */
async function pieces(tex, display) {
  const key = (display ? 'D' : 'I') + tex;
  if (!done.has(key)) {
    const out = []; let gap = 0;
    const walk = (n) => {
      const k = dom.kind(n);
      if (k === 'mjx-break') gap = GAP[dom.getAttribute(n, 'size')] ?? 0;
      else if (k === 'svg') {
        const [, top, w, h] = dom.getAttribute(n, 'viewBox').split(' ').map(Number), f = { w: r1(w), h: r1(-top), d: r1(h + top), g: [], r: [] };
        dom.childNodes(n).forEach((c) => (dom.kind(c) === 'g' ? dom.childNodes(c).forEach((x) => draw(x, [0, 0, 1, 1], f)) : null));
        if (f.g.length || f.r.length) { out.push([gap, f]); gap = 0; }
      } else dom.childNodes(n)?.forEach?.(walk);
    };
    try {
      const n = await MathJax.tex2svgPromise(display ? `\\displaystyle ${tex}` : tex, { display: false });
      if (/merror/.test(dom.outerHTML(n))) throw new Error('merror');
      walk(n);
    } catch (e) { problems.push(`${tex} : ${e.message}`); }
    done.set(key, out);
  }
  return done.get(key);
}

// ---------------------------------------------------------------------------------------------------- simple formulas stay text
const SIGN = { times: '×', cdot: '·', approx: '≈', le: '≤', leq: '≤', ge: '≥', geq: '≥', ne: '≠', neq: '≠', lt: '<', gt: '>', alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', theta: 'θ', lambda: 'λ', mu: 'μ', sigma: 'σ', pi: 'π', omega: 'ω', rho: 'ρ', Delta: 'Δ', infty: '∞', to: '→', pm: '±' };
/** [[style, text]…] for a formula with neither fraction, root nor script; null otherwise. Styles: n upright, v variable. */
function simple(tex) {
  const texts = [];
  let s = tex.trim().replace(/\\text\{([^{}$\\]*)\}/g, (_, x) => `\u0001${texts.push(x) - 1}\u0002`)
    .replace(/\{,\}/g, '\u0003').replace(/(\d)\.(\d)/g, '$1\u0004$2').replace(/(\d)\\,(?=\d)/g, '$1\u202f').replace(/\\[,;: ]/g, ' ').replace(/\\%/g, '%')
    .replace(/\\([a-zA-Z]+) ?/g, (m, w) => SIGN[w] ?? m);
  if (/[\\^_{}&$~]/.test(s)) return null;
  s = s.replace(/\s+/g, '').replace(/-/g, '−').replace(/,/g, ', ').replace(/;/g, ' ; ').replace(/\u0003/g, ',').replace(/\u0004/g, '.');
  s = s.replace(/[=≈≤≥≠<>×·→±+−:]/g, (c, i) => (/[+−±]/.test(c) && (i === 0 || /[=≈≤≥≠<>×·→([;, +−/|]/.test(s[i - 1]) || s[i - 1] === ']') && !(s[i - 1] === ']') ? c : ` ${c}\u00a0`));
  s = s.replace(/ ;\s*/g, '\u00a0; ').trim();
  const out = [];
  for (const c of s.match(/\u0001\d+\u0002|[\p{L}]|[^\p{L}\u0001]+/gu) || []) {
    if (c[0] === '\u0001') out.push(['n', texts[Number(c.slice(1, -1))]]);
    else out.push([/^[\p{Ll}\p{Lu}]$/u.test(c) && !/[ΔΣ]/.test(c) ? 'v' : 'n', c]);
  }
  return out.reduce((a, [k, x]) => { const l = a.at(-1); if (l && l[0] === k) l[1] += x; else a.push([k, x]); return a; }, []);
}

// ---------------------------------------------------------------------------------------------------- x_i or (1 + i)^n written in plain text
const SCRIPT = String.raw`[_^](?:\{(?:[^{}]|\{[^{}]*\})*\}|\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)|[−-]?[\p{L}\d∞]+(?:[.,]\d+)?)`;
const BASE = new RegExp(String.raw`(\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)|[\p{L}]+|\d[\d.,]*|[)\]|])((?:${SCRIPT})+)`, 'gu');
const plain = (x) => x.replace(/√\(([^()]*)\)/g, '\\sqrt{$1}').replace(/√([\p{L}\d]+)/gu, '\\sqrt{$1}').replace(/(\d),(\d)/g, '$1{,}$2').replace(/(\d)[ \u00a0\u202f](?=\d{3}\b)/g, '$1\\,').replace(/²/g, '^{2}').replace(/³/g, '^{3}').replace(/ₜ/g, '_{t}').replace(/₀/g, '_{0}').replace(/₁/g, '_{1}').replace(/₂/g, '_{2}').replace(/₃/g, '_{3}').replace(/%/g, '\\%').replace(/(?<![\\\p{L}])\p{L}{3,}/gu, (w) => `\\text{${w}}`);
const braces = (scripts, base) => scripts.replace(new RegExp(SCRIPT, 'gu'), (s) => { const k = s[0]; let x = s.slice(1); if (/^\{.*\}$/s.test(x)) x = x.slice(1, -1); else if (/^\(.*\)$/s.test(x) && !(/^[id]$/.test(base) && /^\([a-z\d]+\)$/.test(x))) x = x.slice(1, -1); return `${k}{${plain(x)}}`; });
function notation(text) {
  return text.replace(BASE, (all, base, scripts) => {
    if (base.length > 1 && base[0] === '(') {             // (1 + i)^n as a whole, unless the brackets hold a sentence
      if (/\p{L}{3,}|[$<;«]/u.test(base) || base.length > 40) return notation(base.slice(0, -1)) + notation(`)${scripts}`);
      let inner = base.slice(1, -1); const kept = [];
      inner = plain(inner.replace(BASE, (_, b, sc) => `\u0005${kept.push((b[0] === '(' && b.length > 1 ? plain(b) : b.replace(/(\d),(\d)/g, '$1{,}$2')) + braces(sc, b)) - 1}\u0006`)).replace(/\u0005(\d+)\u0006/g, (_, n) => kept[n]);
      notations.add(`${all}  ->  (${inner})${braces(scripts, ')')}`);
      return `$(${inner})${braces(scripts, ')')}$`;
    }
    if (/^\p{L}{3,}$/u.test(base) || (/^\p{L}{2}$/u.test(base) && /^_/.test(scripts) && /[a-z]{2}/.test(scripts))) return all;
    if (/^\d/.test(base) && scripts[0] === '_') return all;                        // a file name, not an index
    const sc = braces(scripts, base);
    const b = base === '|' ? '{|}' : base.replace(/(\d)[,](\d)/g, '$1{,}$2').replace(/ä/g, '\\ddot{a}');
    notations.add(`${all}  ->  ${b}${sc}`);
    return `$${b}${sc}$`;
  });
}

// ---------------------------------------------------------------------------------------------------- text
const ENTITY = { '&lt;': '<', '&gt;': '>', '&amp;': '&', '&nbsp;': '\u00a0', '&quot;': '"' };
const decode = (s) => s.replace(/&(?:lt|gt|amp|nbsp|quot);/g, (m) => ENTITY[m]);
/** French punctuation never starts a line alone. */
const tidy = (x) => x.replace(/« /g, '«\u00a0').replace(/ ([»:;!?%€])(?=[\s.,)]|$)/g, '\u00a0$1').replace(/(\d) (?=\d{3}(?!\d))/g, '$1\u00a0');
const UP = { ᵐ: 'm', ᵏ: 'k', ⁿ: 'n', '⁺': '+', '⁻': '−', '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9' };
/** a⁽ᵐ⁾ and a<sub>n</sub>, as written in the sheets, in the notation read below. */
const scripts = (x) => x.replace(/⁽([^⁾]*)⁾/g, (_, v) => `^{(${[...v].map((c) => UP[c] ?? c).join('')})}`).replace(/<sub>([^<]*)<\/sub>/g, '_{$1}').replace(/<sup>([^<]*)<\/sup>/g, '^{$1}');
/** One paragraph: a plain string, { s: runs } (styled text) or { w: words, a: spoken text } when it holds drawn formulas. */
async function rich(text, F) {
  text = scripts(text.trim());
  const atoms = []; let style = '';                                       // [style, text] or { gap, f }
  const flags = { b: 0, i: 0 };
  const now = () => (flags.b ? 'b' : '') + (flags.i ? 'i' : '');
  const add = (k, x) => { if (x) { const l = atoms.at(-1); if (Array.isArray(l) && l[0] === k) l[1] += x; else atoms.push([k, x]); } };
  const parts = text.replace(/<br\s*\/?>/g, '\n').split(/(<code(?:\s[^>]*)?>[\s\S]*?<\/code>|<\/?(?:b|strong|i|em)(?:\s[^>]*)?>|\*\*|`[^`]+`|\\\([\s\S]*?\\\)|\$\$[\s\S]+?\$\$|\$[^$]+\$)/g);
  for (let n = 0; n < parts.length; n++) {
    const p = parts[n];
    if (n % 2 === 0) {
      const q = notation(tidy(decode(p))).split(/(\$[^$]+\$)/);
      for (let j = 0; j < q.length; j++) if (j % 2) await math(q[j].slice(1, -1)); else add(now(), q[j]);
    } else if (/^<code/.test(p)) add('c', decode(p.replace(/<[^>]+>/g, '')));
    else if (p[0] === '<') { const k = /b|strong/.test(p) ? 'b' : 'i'; flags[k] = p[1] === '/' ? 0 : 1; }
    else if (p === '**') flags.b = flags.b ? 0 : 1;
    else if (p[0] === '`') add('c', p.slice(1, -1));
    else await math(decode(p.replace(/^\$\$?|\$\$?$|^\\\(|\\\)$/g, '')));
  }
  async function math(tex) {
    const s = simple(tex);
    if (s) { s.forEach(([k, x]) => add(k + (flags.b ? 'b' : ''), x)); return; }
    (await pieces(tex.trim(), false)).forEach(([gap, f], i) => atoms.push({ gap, first: i === 0, f }));
  }
  if (!atoms.some((x) => !Array.isArray(x))) return atoms.length === 1 && atoms[0][0] === '' ? atoms[0][1] : atoms.length ? { s: atoms } : '';
  // Words: what is glued together stays on the same line.
  const words = [[]], gaps = [];
  for (const x of atoms) {
    if (!Array.isArray(x)) { if (!x.first) { words.push([]); gaps.push(x.gap); } words.at(-1).push(F.index(x.f)); continue; }
    x[1].split(/([ \n]+)/).forEach((t) => { if (!t) return; if (/^[ \n]+$/.test(t)) { if (words.at(-1).length) { words.push([]); gaps.push(t.includes('\n') ? -1 : 0.26); } } else words.at(-1).push([x[0], t]); });
  }
  if (!words.at(-1).length) { words.pop(); gaps.pop(); }
  for (const w of words) for (const y of w) if (Array.isArray(y) && y[0] !== 'c' && /[_^]\{/.test(y[1])) problems.push(`script left as text: ${y[1]}`);
  return { w: words, g: gaps.some((x) => x !== 0.26) ? Object.fromEntries(gaps.map((x, i) => [i, x]).filter(([, x]) => x !== 0.26)) : undefined, a: spoken(text) };
}
const spoken = (x) => decode(x.replace(/<[^>]+>|\*\*|\$/g, '').replace(/\{,\}/g, ',').replace(/\\,/g, ' ').replace(/\\d?frac\{([^{}]*)\}\{([^{}]*)\}/g, '$1 / $2').replace(/\\q?quad/g, ' ; ').replace(/\\(\w+)/g, (m, w) => SIGN[w] ?? (w === 'text' ? '' : ` ${w} `)).replace(/[{}\\]/g, '')).replace(/\s+/g, ' ').trim();

/** A formula on its own: one entry per line, each made of pieces that may go to the next line on a narrow phone. */
async function display(tex, F) {
  const lines = []; let depth = 0, at = 0;
  tex = tex.trim().replace(/\\"/g, '"');
  for (let i = 0; i < tex.length; i++) {
    if (tex[i] === '{') depth++; else if (tex[i] === '}') depth--;
    else if (/^\\(begin|left)\b/.test(tex.slice(i))) depth++; else if (/^\\(end|right)\b/.test(tex.slice(i))) depth--;
    else if (!depth && /^\\q?quad\b/.test(tex.slice(i))) { lines.push(tex.slice(at, i)); i += tex.startsWith('\\qquad', i) ? 5 : 4; at = i + 1; }
  }
  lines.push(tex.slice(at));
  const out = [];
  for (const l of lines.map((x) => x.trim().replace(/^[,;]\s*|\s*[,;]$/g, '')).filter((x) => x && !/^(\\[,;: ]|\s)*$/.test(x))) out.push((await pieces(l, true)).map(([gap, f]) => [gap, F.index(f)]));
  return { f: out, a: spoken(tex) };
}

// ---------------------------------------------------------------------------------------------------- one file
class Formulas { list = []; known = new Map(); index(f) { const k = JSON.stringify(f); if (!this.known.has(k)) this.known.set(k, this.list.push([f.w, f.h, f.d, f.g, f.r]) - 1); return this.known.get(k); } }
const RAW = new Set(['id', 'lab', 'type', 'url', 'cle', 'python', 'niveau', 'signature', 'outils']);
async function compile(x, F, key = '') {
  if (Array.isArray(x)) { const out = []; for (const v of x) out.push(await compile(v, F, key)); return out; }
  if (x && typeof x === 'object') { const out = {}; for (const [k, v] of Object.entries(x)) out[k] = await compile(v, F, k); return out; }
  if (typeof x !== 'string' || RAW.has(key)) return x;
  if (key === 'formule') return display(x, F);
  const code = /^\s*```(?:\w+)?\n([\s\S]*?)```\s*$/.exec(x);
  if (code) return { code: code[1].replace(/\s+$/, '') };
  if (key === 'solution') { const out = []; for (const l of x.replace(/\$\$[\s\S]*?\$\$/g, (m) => `\n${m.replace(/\n/g, ' ')}\n`).split('\n').filter((v) => v.trim())) out.push(/^\$\$[\s\S]*\$\$$/.test(l.trim()) ? await display(l.trim().slice(2, -2), F) : await rich(l, F)); return out; }
  if (/```/.test(x)) { const out = []; for (const [i, v] of x.split(/```(?:\w+\n)?/).entries()) if (v.trim()) out.push(i % 2 ? { code: v.replace(/\s+$/, '') } : await rich(v.replace(/\s*\n\s*/g, ' '), F)); return { m: out }; }
  if (/\n\s*\n/.test(x)) problems.push(`several paragraphs in ${key}: ${x.slice(0, 80)}`);
  return rich(x.replace(/\s*\n\s*/g, ' '), F);
}
/** Summary sheet: Markdown with titles, lists, tables and paragraphs. */
async function sheet(md, F) {
  const out = [], lines = md.replace(/(^|[\s(])\*([^*\s][^*\n]*)\*(?!\*)/gm, '$1<i>$2</i>').split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    const l = lines[i].trim();
    if (!l || /^-{3,}$/.test(l)) continue;
    const h = /^(#{1,4})\s+(.*)/.exec(l);
    if (h) { if (h[1].length > 1) out.push({ h: await rich(h[2], F) }); continue; }
    if (l[0] === '|') {
      const rows = []; for (; i < lines.length && lines[i].trim()[0] === '|'; i++) rows.push(lines[i].trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map((c) => c.trim().replace(/\\\|/g, '|'))); i--;
      out.push({ t: await Promise.all(rows.filter((r) => !r.every((c) => /^:?-+:?$/.test(c))).map((r) => Promise.all(r.map((c) => rich(c, F))))) }); continue;
    }
    const b = /^(?:([-*])|(\d+)[.)])\s+(.*)/.exec(l), take = () => { let t = ''; while (lines[i + 1]?.trim() && !/^\s*(?:[-*|#]|\d+[.)])\s?/.test(lines[i + 1])) t += ` ${lines[++i].trim()}`; return t; };
    if (b) out.push({ l: b[2] || '', p: await rich(b[3] + take(), F), ...(/^\s{2,}/.test(lines[i]) ? { in: 1 } : {}) });
    else if (/^\$\$.*\$\$$/.test(l)) out.push({ p: await display(l.slice(2, -2), F) });
    else out.push({ p: await rich(l + take(), F) });
  }
  return out;
}

const write = (base, name, data) => { const p = path.join(base, `${name}.json`); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, JSON.stringify(data)); };
const mark = (x) => crypto.createHash('sha256').update(JSON.stringify(x)).digest('hex').slice(0, 10);
const files = {};
for (const [name, x] of Object.entries(raw.fichiers)) {
  const F = new Formulas();
  files[name] = x.md === undefined ? await compile(x, F) : { id: x.id, blocs: await sheet(x.md.replace(/^#[^\n]*\n/, ''), F) };
  files[name].F = F.list;
}
// The glyph list grows with the texts: each file names its own glyphs by fingerprint, so an installed app can read a newer file.
const names = glyphs.map((d) => mark(d).slice(0, 7));
if (new Set(names).size !== names.length) throw new Error('two glyphs with the same name');
for (const x of Object.values(files)) x.F = x.F.map(([w, h, d, g, r]) => [w, h, d, g.map((v, i) => (i % 5 ? v : names[v])), r]);
const glyphTable = Object.fromEntries(names.map((n, i) => [n, glyphs[i]]));
const marks = { catalogue: mark(raw.catalogue), glyphes: mark(glyphTable), ...Object.fromEntries(Object.entries(files).map(([k, v]) => [k, mark(v)])) };

fs.rmSync(OUT, { recursive: true, force: true });
for (const base of [OUT, ...(process.argv[3] ? [path.join(process.argv[3], 'v1')] : [])]) {
  write(base, 'catalogue', raw.catalogue); write(base, 'glyphes', glyphTable); write(base, base === OUT ? 'marques' : 'liste', marks);
  for (const [k, v] of Object.entries(files)) write(base, k, v);
}
// Metro needs every file named once; a file is read only when its screen opens.
fs.writeFileSync(path.join(OUT, 'load.js'), `module.exports = {\n${Object.keys(files).map((k) => `  ${JSON.stringify(k)}: () => require(${JSON.stringify(`./${k}.json`)}),`).join('\n')}\n};\n`);
fs.writeFileSync(path.join(OUT, 'notations.txt'), [...notations].sort().join('\n'));
const size = Object.values(files).reduce((n, x) => n + JSON.stringify(x).length, 0);
console.log(`${Object.keys(files).length} files, ${done.size} formulas, ${glyphs.length} glyphs, ${(size / 1e6).toFixed(1)} MB`);
if (problems.length) { console.error(`${problems.length} problem(s):\n${[...new Set(problems)].slice(0, 60).join('\n')}`); process.exit(1); }
