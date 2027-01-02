// Paths, sessions, videos and summary sheets, made by outils/application/contenu.py from the same files as the site.
import { useSyncExternalStore } from 'react';
import { Lang, PartId, PathId, State, useStore } from './store';

/** A text ready to draw: plain, styled runs, or words holding drawn formulas (see scripts/formules.mjs). */
export type Atom = [style: string, text: string] | number;
export type Rich = string | { s: [string, string][] } | { w: Atom[][]; g?: Record<string, number>; a: string };
export type Display = { f: [gap: number, formula: number][][]; a: string };
export type Formula = [w: number, h: number, d: number, glyphs: (string | number)[], bars: number[]];
export type Block = { p?: Rich; formule?: Display; note?: Rich; donnees?: Data; sources?: Source[] };
export type Data = { entetes: Rich[]; lignes: Rich[][] };
export type Source = { titre: Rich; detail?: Rich; url?: string };
export type Code = { code: string };
export type Question = { q: Rich; options: Rich[]; reponse: number; pourquoi: { rappel: Rich; formule: Display; exemple: Rich; piege?: Rich } };
export type Field = { cle: string; libelle: Rich; valeur: number; tolerance: number };
export type Word = { fr: string; en: string; phrase: string };
type Base<K extends string> = { type: K; titre: string; minutes: number };
export type Step =
  | (Base<'quiz'> & { intro: Rich; questions: Question[] })
  | (Base<'rappel'> & { blocs: Block[] })
  | (Base<'calcul'> & { intro: Rich; donnees: Data; champs: Field[]; solution: (Rich | Display)[] })
  | (Base<'vocabulaire'> & { cartes: Word[] })
  | (Base<'code'> & { intro: Rich; enonce: Block[]; fonctions: { signature: string; role: Rich; recoit: Rich; renvoie: Rich; exemple: Rich }[]; exemple: { texte: Rich; python: string; explication: Rich[] }; indices: Rich[]; solution: { python: string; explication: Rich[] } });
export type Exercise = { titre: Rich; niveau: string; enonce: Rich; corrige: Rich[]; feedback: Rich };
export type Course = {
  vue: { question: Rich; pourquoi: Rich; objectifs: Rich[]; prerequis: Rich[] };
  sections: { titre: Rich; contenu: Rich; formules?: { formule: Display; explication: Rich }[] }[];
  methodes: { titre: Rich; quand_utiliser: Rich; etapes: Rich[]; controles: Rich[]; erreurs: Rich[] }[];
  exemples: { titre: Rich; enonce: Rich; raisonnement: Rich[]; resultat: Rich; interpretation: Rich; controles: Rich[] }[];
  applications: { titre: Rich; contexte: Rich; objectif: Rich; entrees: Rich[]; hypotheses: Rich[]; procedure: (Rich | Code | { m: (Rich | Code)[] })[]; sorties: Rich[]; validation: Rich[]; limites: Rich[] }[];
  memo: Rich[]; glossaire: { terme_fr: string; terme_en: string; definition: Rich }[]; maitrise: Rich[]; references: Source[];
};
export type Session = { id: string; lab: PathId; titre: string; minutes: number; accroche: Rich; etapes: Step[]; cours: Course | null; exercices?: Exercise[]; F: Formula[] };
export type Sheet = { id: string; blocs: { h?: Rich; l?: string; p?: Rich | Display; t?: Rich[][]; in?: number }[]; F: Formula[] };

export type PartName = PartId;
type Two = Record<Lang, string>;
export type SessionInfo = { id: string; titre: Two; minutes: number; parties: PartId[]; videos: string[] };
export type Video = { id: string; langue: Lang; titre: string; sortie: string };
export type Module = { id: string; code: string; titre: Two; seances: SessionInfo[]; videos: Video[]; fiches: string[]; fichiers: { titre: Two; lien: Two }[] };
export type Domain = { id: string; titre: Two; accroche: Two; modules: Module[] };
export type Path = { id: PathId; titre: Two; sous: Two; domaines: Domain[] };
export type Catalogue = { parcours: Path[]; fiches: Record<string, { lab: PathId; titre: Two; etiquette: Two; pdf: Two }>; chaines: Record<'fr' | 'en' | 'excel', string> };

const inside: Record<string, () => unknown> = require('../content/load.js');
// Newer texts fetched from the site (updates.ts) take the place of the ones inside the app.
const newer = new Map<string, unknown>(), listeners = new Set<() => void>();
export const replaceWith = (key: string, data: unknown) => { newer.set(key, data); if (key === 'catalogue') { cat = data as Catalogue; maps = null; } listeners.forEach((l) => l()); };
let cat: Catalogue = require('../content/catalogue.json');
export const catalogue = () => cat;
export const useCatalogue = () => useSyncExternalStore((l) => { listeners.add(l); return () => { listeners.delete(l); }; }, catalogue, catalogue);
const file = <X,>(key: string) => (newer.get(key) ?? inside[key]?.()) as X | undefined;
export const session = (lang: Lang, id: string) => file<Session>(`${lang}/seances/${id}`);
export const sheet = (lang: Lang, id: string) => file<Sheet>(`${lang}/fiches/${id}`);

type Place = { path: Path; domain: Domain; module: Module };
let maps: { sessions: Map<string, Place & { info: SessionInfo }>; modules: Map<string, Place>; videos: Map<string, Place & { video: Video }> } | null = null;
function places() {
  if (!maps) {
    maps = { sessions: new Map(), modules: new Map(), videos: new Map() };
    for (const path of cat.parcours) for (const domain of path.domaines) for (const module of domain.modules) {
      const at = { path, domain, module };
      maps.modules.set(`${path.id}/${module.id}`, at);
      module.seances.forEach((info) => maps!.sessions.set(info.id, { ...at, info }));
      module.videos.forEach((video) => maps!.videos.set(video.id, { ...at, video }));
    }
  }
  return maps;
}
export const placeOf = (session: string) => places().sessions.get(session);
export const moduleAt = (path: string, id: string) => places().modules.get(`${path}/${id}`);
export const videoAt = (id: string) => places().videos.get(id);
export const sessionsOf = (path: Path) => path.domaines.flatMap((d) => d.modules).flatMap((m) => m.seances);
/** Public videos only: a video planned for later appears by itself at its time. */
export const isOut = (v: Video) => !v.sortie || Date.parse(v.sortie) <= Date.now();
export const poster = (id: string) => `https://i.ytimg.com/vi/${id}/mqdefault.jpg`;
export const hasContent = (m: Module) => m.seances.length > 0 || m.fiches.length > 0 || m.videos.some(isOut);
export const channel = (path: PathId, lang: Lang) => (path === 'excel' ? cat.chaines.excel : cat.chaines[lang]);

/** Parts that make a session "done": the code is for a computer and stays optional. */
export const needed = (s: SessionInfo) => s.parties.filter((p) => p !== 'code');
export const doneParts = (s: State, x: SessionInfo) => needed(x).filter((p) => s.parts[x.id]?.[p]).length;
export const isDone = (s: State, x: SessionInfo) => doneParts(s, x) === needed(x).length;
/** The open session first, then the first one not finished in the chosen path. */
export function nextSession(s: State): SessionInfo | undefined {
  const open = s.last ? placeOf(s.last) : undefined;
  if (open && open.path.id === s.path && !isDone(s, open.info)) return open.info;
  const all = sessionsOf(cat.parcours.find((p) => p.id === s.path) ?? cat.parcours[0]);
  return all.find((x) => !isDone(s, x));
}
export const useLang = () => useStore((s) => s.lang);
