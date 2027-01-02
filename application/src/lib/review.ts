// Cards: the English terms of the sessions already started. Today, then after 3, 7, 30 and 90 days.
import { placeOf, session } from './content';
import { day, get, Lang, set, State } from './store';

const STEPS = [0, 3, 7, 30, 90], NEW = 10, MAX = 30;
export type Card = { key: string; front: string; back: string; text: string; session: string };
const met = (s: State) => Object.keys(s.parts).filter((id) => placeOf(id));

let memo: { k: string; cards: Card[] } | null = null;
/** French term <-> English term, with a sentence of a job interview. One card per term. */
export function allCards(s: State): Card[] {
  const ids = met(s), k = s.lang + ids.join();
  if (memo?.k !== k) {
    const cards = new Map<string, Card>();
    for (const id of ids) {
      const x = session(s.lang, id); if (!x) continue;
      const add = (fr: string, en: string, text: string) => { const key = en.toLowerCase(); if (fr.toLowerCase() !== key && !cards.has(key)) cards.set(key, { key, front: s.lang === 'fr' ? fr : en, back: s.lang === 'fr' ? en : fr, text, session: id }); };
      x.etapes.forEach((e) => { if (e.type === 'vocabulaire') e.cartes.forEach((w) => add(w.fr, w.en, w.phrase)); });
    }
    memo = { k, cards: [...cards.values()] };
  }
  return memo.cards;
}
const room = (s: State) => Math.max(0, NEW - (s.fresh.d === day() ? s.fresh.n : 0));
export function counts(s: State) {
  let due = 0, fresh = 0, known = 0; const all = allCards(s);
  all.forEach(({ key }) => { const c = s.cards[key]; if (!c) fresh++; else { if (c.d <= day()) due++; if (c.s >= 3) known++; } });
  return { total: all.length, known, today: Math.min(MAX, due) + Math.min(fresh, room(s)), errors: Object.keys(s.errors).filter((k) => placeOf(k.split('|')[0])).length };
}
export function deck(_lang: Lang): Card[] {
  const s = get(), all = allCards(s);
  const old = all.filter((c) => s.cards[c.key] && s.cards[c.key].d <= day()).sort((a, b) => s.cards[a.key].d.localeCompare(s.cards[b.key].d));
  return [...old.slice(0, MAX), ...all.filter((c) => !s.cards[c.key]).slice(0, room(s))];
}
export function mark(key: string, ok: boolean) {
  set((s) => {
    const old = s.cards[key], step = ok ? Math.min(STEPS.length - 1, (old?.s ?? 0) + 1) : 0;
    return { cards: { ...s.cards, [key]: { s: step, d: day(STEPS[step]) } }, fresh: old ? s.fresh : { d: day(), n: (s.fresh.d === day() ? s.fresh.n : 0) + 1 } };
  });
}
