// Everything the learner does, kept on the phone. Only the finished steps go to the account (account.ts).
import 'expo-sqlite/localStorage/install';
import { useSyncExternalStore } from 'react';

export type Lang = 'fr' | 'en';
export type PathId = 'statistique' | 'probabilites' | 'mathematiques' | 'actuariat' | 'excel';
export type PartId = 'debut' | 'rappel' | 'verifie' | 'calcul' | 'exercices' | 'code' | 'mots';
export type Score = { ok: number; n: number };
export type State = {
  ready: boolean;
  user: { id: string; email: string } | null;              // signed-in account, required
  owner: string | null;                                    // account the progress on this phone belongs to
  lang: Lang;
  path: PathId;                                            // the path shown first
  goal: number;                                            // activities a day
  theme: 'auto' | 'light' | 'dark';
  reminder: string | null;                                 // "19:00"
  parts: Record<string, Partial<Record<PartId, Score>>>;   // session -> part -> best score
  cards: Record<string, { s: number; d: string }>;         // card -> step and next day
  fresh: { d: string; n: number };                         // new cards met today
  errors: Record<string, string>;                          // "session|step|question" missed -> date
  days: Record<string, number>;                            // day -> activities
  last: string | null;                                     // last opened session
};

const KEY = 'ab-app-v1';
const START: State = { ready: false, user: null, owner: null, lang: 'fr', path: 'statistique', goal: 2, theme: 'auto', reminder: null, parts: {}, cards: {}, fresh: { d: '', n: 0 }, errors: {}, days: {}, last: null };
function read(): State {
  try { return { ...START, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch { return START; }
}
let state = read();
const listeners = new Set<() => void>();

export const get = () => state;
export function set(change: Partial<State> | ((s: State) => Partial<State>)) {
  state = { ...state, ...(typeof change === 'function' ? change(state) : change) };
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* full storage: keep going in memory */ }
  listeners.forEach((l) => l());
}
const subscribe = (l: () => void) => { listeners.add(l); return () => { listeners.delete(l); }; };
export function useStore<T>(pick: (s: State) => T): T { return useSyncExternalStore(subscribe, () => pick(state), () => pick(state)); }

export function day(plus = 0): string {
  const d = new Date();
  d.setDate(d.getDate() + plus);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}
/** One more activity today (a part of a session, a review). */
export const countActivity = () => set((s) => ({ days: { ...s.days, [day()]: (s.days[day()] || 0) + 1 } }));
export function finishPart(session: string, part: PartId, score: Score) {
  set((s) => {
    const old = s.parts[session]?.[part], best = old && old.n && score.n && old.ok / old.n > score.ok / score.n ? old : score;
    return { parts: { ...s.parts, [session]: { ...s.parts[session], [part]: best } } };
  });
  countActivity();
}
export function setError(key: string, missed: boolean) {
  set((s) => { const errors = { ...s.errors }; if (missed) errors[key] = day(); else delete errors[key]; return { errors }; });
}
/** Days practised in a row, today or yesterday included. */
export function streak(days: Record<string, number>): number {
  let n = 0;
  for (let i = days[day()] ? 0 : -1; days[day(i)]; i--) n++;
  return n;
}
