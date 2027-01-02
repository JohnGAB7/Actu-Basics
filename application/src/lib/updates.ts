// Sessions, sheets and videos corrected or added on the site since this app was made: no new version of the app is needed.
import { replaceWith } from './content';
import { addGlyphs } from './glyphs';
import { get, Lang } from './store';

const SITE = process.env.EXPO_PUBLIC_CONTENT || 'https://actu-basics.pages.dev/app/v1/', KEY = 'ab-maj-';
const inside: Record<string, string> = require('../content/marques.json');
type Kept = { mark: string; over: string; data: any };          // over: fingerprint of the text inside the app that it replaces

const list = (): string[] => { try { return JSON.parse(localStorage.getItem(KEY + 'liste') || '[]'); } catch { return []; } };
const kept = (key: string): Kept | null => { try { const x = JSON.parse(localStorage.getItem(KEY + key) || 'null'); return x?.data && x.over === (inside[key] ?? '') ? x : null; } catch { return null; } };
const use = (key: string, data: any) => (key === 'glyphes' ? addGlyphs(data) : replaceWith(key, data));
for (const key of list()) { const x = kept(key); if (x) use(key, x.data); else localStorage.removeItem(KEY + key); }

/** Same kind of data as expected? Otherwise a screen could break. */
function sound(key: string, x: any): boolean {
  if (!x || typeof x !== 'object') return false;
  if (key === 'catalogue') return Array.isArray(x.parcours) && x.parcours.length > 0 && x.parcours.every((p: any) => p.id && Array.isArray(p.domaines)) && !!x.fiches && !!x.chaines;
  if (key === 'glyphes') return Object.values(x).every((d) => typeof d === 'string');
  return Array.isArray(x.F) && (key.includes('/seances/') ? Array.isArray(x.etapes) && x.etapes.length > 0 && typeof x.titre === 'string' : Array.isArray(x.blocs));
}
let busy = false;
/** Fetches only what changed, in the learner's language. Without a connection, nothing changes. */
export async function refresh() {
  if (busy) return;
  busy = true;
  try {
    const r = await fetch(`${SITE}liste.json`);
    if (!r.ok) return;
    const marks: Record<string, string> = await r.json(), lang: Lang = get().lang;
    const changed = Object.keys(marks).filter((k) => (!/^(fr|en)\//.test(k) || k.startsWith(lang + '/')) && marks[k] !== (kept(k)?.mark ?? inside[k]));
    changed.sort((a, b) => Number(a === 'catalogue') - Number(b === 'catalogue') || Number(b === 'glyphes') - Number(a === 'glyphes'));   // the plan last: what it names is already here
    for (const key of changed) {
      const f = await fetch(`${SITE}${key}.json`);
      if (!f.ok) return;
      const data = await f.json();
      if (!sound(key, data)) return;
      try {
        localStorage.setItem(KEY + key, JSON.stringify({ mark: marks[key], over: inside[key] ?? '', data }));
        localStorage.setItem(KEY + 'liste', JSON.stringify([...new Set([...list(), key])]));
      } catch { /* full storage: kept until the app closes */ }
      use(key, data);
    }
  } catch { /* no connection: keep what is here */ } finally { busy = false; }
}
