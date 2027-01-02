// The account, required to use the app and shared with the site: an email address and the steps finished in each session.
// Sign-in with a code sent by email. Once signed in, the app also works without a connection.
import type { SupabaseClient } from '@supabase/supabase-js';
import { session as content } from './content';
import { get, PartId, set, State } from './store';

const URL = 'https://leogmmukbtftbkuyyiyl.supabase.co';
const KEY = 'sb_publishable_euYU4wZNZ7OpJmVxwRql4g_qi1wWviI';       // public key: the database only opens each person's own rows
/** Only in the build tried on a virtual phone, which has no mailbox: the code 000000 opens a local account. Never in the file for real phones. */
const TRIAL = process.env.EXPO_PUBLIC_ESSAI === '1';
let made: SupabaseClient | null = null;
function client(): SupabaseClient {
  if (!made) {
    const { createClient } = require('@supabase/supabase-js') as typeof import('@supabase/supabase-js');
    made = createClient(URL, KEY, { auth: { storage: localStorage, storageKey: 'ab-session', persistSession: true, autoRefreshToken: true, detectSessionInUrl: false } });
    // Signed out from elsewhere, or account deleted on the site: the app asks to sign in again. A missing connection changes nothing.
    made.auth.onAuthStateChange((event) => { if (event === 'SIGNED_OUT') set({ user: null }); });
  }
  return made;
}

export async function sendCode(email: string) { if (TRIAL) return true; const { error } = await client().auth.signInWithOtp({ email, options: { shouldCreateUser: true } }); return !error; }
export async function enterCode(email: string, code: string) {
  const token = code.replace(/\D/g, '');
  if (TRIAL && token === '000000') { enter({ id: 'essai', email }); return true; }
  const { data, error } = await client().auth.verifyOtp({ email, token, type: 'email' });
  if (error || !data.user) return false;
  enter({ id: data.user.id, email: data.user.email ?? email });
  sync();
  return true;
}
/** Someone else on the same phone starts from their own progress, not from the previous person's. */
function enter(user: NonNullable<State['user']>) {
  const other = get().owner && get().owner !== user.id;
  set({ user, owner: user.id, ...(other ? { parts: {}, cards: {}, errors: {}, days: {}, fresh: { d: '', n: 0 }, last: null } : {}) });
}
export async function signOut() { await sync(); if (!TRIAL) await client().auth.signOut({ scope: 'local' }).catch(() => {}); set({ user: null }); }
export async function deleteAccount() {
  if (!TRIAL) { const { error } = await client().rpc('supprimer_mon_compte'); if (error) return false; await client().auth.signOut({ scope: 'local' }).catch(() => {}); }
  set({ user: null, owner: null, parts: {}, cards: {}, errors: {}, days: {}, fresh: { d: '', n: 0 }, last: null });
  return true;
}

/** The site counts the steps of a session by their position: a1-s02, part "verifie" <-> a1/s02, step 2. Exercises are not a step there. */
function steps(id: string): Partial<Record<PartId, number>> {
  const x = content('fr', id), out: Partial<Record<PartId, number>> = {};
  x?.etapes.forEach((e, i) => {
    if (e.type === 'quiz') { if (out.debut === undefined && x.etapes.filter((y) => y.type === 'quiz').length > 1) out.debut = i; else out.verifie = i; }
    else out[({ rappel: 'rappel', calcul: 'calcul', code: 'code', vocabulaire: 'mots' } as const)[e.type]] = i;
  });
  return out;
}
const there = (id: string) => id.replace(/-(s\d+)$/, '/$1'), here = (id: string) => id.replace('/', '-');

let busy = false;
/** Sends what is finished here, adds what was finished elsewhere. Nothing is ever removed, and the code typed on the site is left alone. */
export async function sync(): Promise<boolean> {
  const user = get().user;
  if (!user || busy) return false;
  if (TRIAL) return true;
  busy = true;
  try {
    const sb = client(), { data: { session } } = await sb.auth.getSession();
    if (!session) return false;
    const { data, error } = await sb.from('progression').select('seance_id,etapes').eq('user_id', user.id).limit(1000);
    if (error) return false;
    const remote: Record<string, Record<string, boolean>> = Object.fromEntries(data.map((r) => [here(r.seance_id), r.etapes ?? {}]));
    const rows: object[] = [], parts = { ...get().parts };
    for (const id of new Set([...Object.keys(parts), ...Object.keys(remote)])) {
      const at = steps(id), far = remote[id] ?? {}, all = { ...far }, mine = { ...parts[id] };
      for (const [part, i] of Object.entries(at) as [PartId, number][]) { if (mine[part]) all[i] = true; else if (far[i] === true) mine[part] = { ok: 0, n: 0 }; }
      if (Object.keys(all).length > Object.keys(far).length) rows.push({ user_id: user.id, seance_id: there(id), etapes: all, updated_at: new Date().toISOString() });
      if (Object.keys(mine).length) parts[id] = mine;
    }
    if (rows.length) { const r = await sb.from('progression').upsert(rows, { onConflict: 'user_id,seance_id' }); if (r.error) return false; }
    if (get().user?.id !== user.id) return false;
    set((now) => ({ parts: { ...parts, ...Object.fromEntries(Object.entries(now.parts).map(([id, p]) => [id, { ...parts[id], ...p }])) } }));
    return true;
  } catch { return false; } finally { busy = false; }
}
