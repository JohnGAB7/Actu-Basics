// Lecture des réponses tapées et cohérence du contenu fabriqué.   npm test   (après « npm run contenu »)
import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';
import { read, same } from '../src/lib/numbers.ts';

test('les nombres tapés sont bien lus', () => {
  for (const [lang, text, n] of [['fr', '0,25', 0.25], ['fr', '1 234,5', 1234.5], ['fr', '12 %', 12], ['fr', '3/8', 0.375], ['fr', '−2', -2], ['fr', '1,234', 1.234], ['en', '1,234.5', 1234.5], ['en', '1,234', 1234], ['en', '0.25', 0.25], ['en', '€2,000', 2000]]) assert.equal(read(text, lang), n, text);
  for (const text of ['', 'abc', '1,2,3', '--2']) assert.ok(Number.isNaN(read(text, 'fr')), text);
  assert.ok(same('0,0393', { valeur: 0.039285, tolerance: 0.0001 }, 'fr') && !same('0,05', { valeur: 0.039285, tolerance: 0.0001 }, 'fr'));
});
test('chaque question a une bonne réponse, chaque formule existe', () => {
  const at = new URL('../src/content/', import.meta.url), glyphs = JSON.parse(fs.readFileSync(new URL('glyphes.json', at))), cat = JSON.parse(fs.readFileSync(new URL('catalogue.json', at)));
  for (const lang of ['fr', 'en']) for (const kind of ['seances', 'fiches']) for (const name of fs.readdirSync(new URL(`${lang}/${kind}/`, at))) {
    const x = JSON.parse(fs.readFileSync(new URL(`${lang}/${kind}/${name}`, at)));
    for (const f of x.F) f[3].forEach((g, i) => { if (i % 5 === 0) assert.ok(glyphs[g], `${name}: glyph ${g}`); });
    for (const e of x.etapes ?? []) if (e.type === 'quiz') for (const q of e.questions) assert.ok(q.options[q.reponse] !== undefined && q.pourquoi?.rappel, `${lang} ${name}`);
  }
  for (const p of cat.parcours) for (const d of p.domaines) for (const m of d.modules) { for (const s of m.seances) assert.ok(fs.existsSync(new URL(`fr/seances/${s.id}.json`, at)), s.id); for (const f of m.fiches) assert.ok(cat.fiches[f], f); }
});
