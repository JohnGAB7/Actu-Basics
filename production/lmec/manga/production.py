"""Production d'une fiche manga (`type_fiche: manga`) par `produire.py` : voix, vidéo 16:9, sous-titres,
script, miniature, métadonnées, planche de contrôle et rapport, dans `sortie/<id>/<langue>/`.

La voix est celle de `tts.yaml` (`fournisseur_par_langue` : Qwen3 en français, Chatterbox en anglais, DEC-043), sauf
`--voix` ou `LMEC_TTS`. Chaque réplique est découpée en phrases (comme les autres vidéos) : une phrase par
synthèse, pauses selon la ponctuation, cache partagé `.cache-tts`.

Structure de la fiche : voir docs/technique/style-manga.md, section « Fiche manga ».
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

import yaml

from ..narration import CIBLE_LUFS, _assembler, pause_apres, preparer_pour_voix
from ..pedagogie import CalculInvalide, evaluer
from ..tts import Cache, ErreurTTS, creer_avec_secours, duree_wav
from .pages import LIBELLES, PageInvalide, construire
from .scene import Rendu, lire_wav_48k, piste_audio, srt

LANGUES = ("fr", "en")
STATUTS = ("brouillon", "valide")


class FicheMangaInvalide(ValueError):
    pass


def est_manga(chemin: Path) -> bool:
    try:
        brut = yaml.safe_load(Path(chemin).read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return False
    return isinstance(brut, dict) and brut.get("type_fiche") == "manga"


def charger(chemin: Path) -> dict:
    """Lit et contrôle la fiche ; lève FicheMangaInvalide avec la liste de toutes les erreurs."""
    brut = yaml.safe_load(Path(chemin).read_text(encoding="utf-8"))
    err = []
    for champ in ("id", "langues", "pages", "editions", "validation"):
        if champ not in brut:
            err.append(f"champ « {champ} » manquant")
    if err:
        raise FicheMangaInvalide("\n".join(err))
    if brut["id"] != Path(chemin).stem:
        err.append(f"id « {brut['id']} » différent du nom du fichier « {Path(chemin).stem} »")
    langues = brut["langues"]
    if not langues or any(l not in LANGUES for l in langues):
        err.append(f"langues : {langues} (attendu parmi {', '.join(LANGUES)})")
    statut = (brut["validation"] or {}).get("statut")
    if statut not in STATUTS:
        err.append(f"validation.statut « {statut} » ({' | '.join(STATUTS)})")
    if statut == "valide" and not (brut["validation"].get("valide_par") and brut["validation"].get("date")):
        err.append("validation : « valide_par » et « date » requis pour une fiche validée")
    for l in langues:
        ed = (brut["editions"] or {}).get(l) or {}
        for champ in ("titre", "description", "hashtags"):
            if not ed.get(champ):
                err.append(f"editions.{l}.{champ} manquant")
    # Chaque page se construit dans chaque langue, avec le même nombre de répliques.
    nb = {}
    for i, page in enumerate(brut["pages"] or []):
        for l in langues:
            try:
                nb[(i, l)] = len(construire(page, l).repliques)
            except PageInvalide as exc:
                err.append(f"pages[{i}] ({l}) : {exc}")
        if len({nb.get((i, l)) for l in langues}) > 1:
            err.append(f"pages[{i}] : nombre de répliques différent selon la langue "
                       f"({', '.join(f'{l}={nb.get((i, l))}' for l in langues)})")
    if not brut["pages"]:
        err.append("aucune page")
    elif (brut["pages"][-1] or {}).get("type") != "retenir":
        err.append("la dernière page doit être « retenir » (résumé, question au public, appel à l'action, logo)")
    err += _glyphes(brut["pages"] or [], langues, brut.get("editions"))
    err += controler_voix(brut, langues)
    # Nombres recalculés par la machine (comme le bloc « verifier » des fiches pédagogiques).
    verifs = brut.get("verifier") or []
    if not verifs:
        err.append("bloc « verifier » vide : chaque nombre affiché doit être recalculé")
    for j, v in enumerate(verifs):
        try:
            calcule = evaluer(v["expression"])
            if abs(calcule - float(v["attendu"])) > float(v.get("tolerance", 1e-9)):
                err.append(f"verifier[{j}] « {v.get('libelle', v['expression'])} » : calculé {calcule}, "
                           f"annoncé {v['attendu']}")
        except (KeyError, TypeError, ValueError, CalculInvalide) as exc:
            err.append(f"verifier[{j}] : {exc}")
    if err:
        raise FicheMangaInvalide("\n".join(err))
    return brut


# Textes affichés et police qui les dessine (Bangers pour les titres et onomatopées, Comic Neue sinon).
TEXTES_TITRE = ("titre", "onomatopee", "tampon")
TEXTES_CORPS = ("bulle_cubo", "cartouche", "hypotheses", "lecture", "bulle", "enonce", "phrase", "sous_titre")


def _glyphes(pages: list, langues, editions: dict | None = None) -> list[str]:
    """Chaque caractère affiché doit exister dans la police BD, sinon il sort en case vide (ex. « ∩ » :
    écrire la formule dans un champ de formule, rendu en mathtext)."""
    from ..qc import _glyphe_absent
    from .encre import POLICES
    polices = {"titre": str(POLICES / "Bangers-Regular.ttf"), "corps": str(POLICES / "ComicNeue-Bold.ttf")}
    err = []
    for i, page in enumerate(pages):
        champs = [(c, page.get(c), "titre") for c in TEXTES_TITRE] + [(c, page.get(c), "corps") for c in TEXTES_CORPS]
        if isinstance(page.get("verification"), dict):
            champs.append(("verification.bulle", page["verification"].get("bulle"), "corps"))
        for nom, valeur, style in champs:
            for l in langues:
                texte = valeur.get(l, "") if isinstance(valeur, dict) else (valeur or "")
                absents = sorted({c for c in str(texte) if ord(c) > 127 and _glyphe_absent(polices[style], c)})
                if absents:
                    err.append(f"pages[{i}].{nom} ({l}) : caractère(s) absent(s) de la police, affiché(s) en case vide : "
                               + " ".join(f"« {c} » (U+{ord(c):04X})" for c in absents))
    # Le bandeau de la miniature est écrit en Bangers (encre.bandeau) : même contrôle (ex. « → », « θ »).
    for l in langues:
        texte = ((editions or {}).get(l) or {}).get("miniature") or ""
        absents = sorted({c for c in str(texte) if ord(c) > 127 and _glyphe_absent(polices["titre"], c)})
        if absents:
            err.append(f"editions.{l}.miniature : caractère(s) absent(s) de la police, affiché(s) en case vide : "
                       + " ".join(f"« {c} » (U+{ord(c):04X})" for c in absents))
    return err


MOTS_MIN = 4


def _mots(phrase: str) -> int:
    return sum(1 for m in phrase.split() if any(c.isalnum() for c in m))


def decouper_voix(replique: str) -> list[str]:
    """Morceaux envoyés un par un à la synthèse. Défaut constaté par JG le 12/12/2026 (vidéo FR, 2 min 39) :
    un morceau coupé après « : » commençait en minuscule (« la probabilité de A… ») ou ne faisait que deux
    mots (« À retenir : »), et Chatterbox en prononçait mal le début. Donc : coupure seulement après
    « . ! ? … » (jamais après « : » ou « ; »), et un morceau de moins de 4 mots est lu avec le suivant."""
    texte = re.sub(r"\s+", " ", replique).strip()
    brut = [p for p in re.split(r"(?<=[.!?…])\s+(?=\S)", texte) if p.strip()]
    sortie, attente = [], ""
    for ph in brut:
        ph = f"{attente} {ph}".strip() if attente else ph
        if _mots(ph) < MOTS_MIN:
            attente = ph
            continue
        sortie.append(ph)
        attente = ""
    if attente:
        if sortie:
            sortie[-1] = f"{sortie[-1]} {attente}"
        else:
            sortie.append(attente)
    return sortie


# Signe × entre deux expressions (DEC-120, JG 24/12/2026) : « E[N] × E[X] », jamais « E[N] E[X] ». Repère les
# produits implicites écrits « \, » devant une lettre, une commande ou une parenthèse (pas un coefficient numérique
# comme 2x, ni le séparateur de milliers, ni \,\text, ni le dx d'une intégrale) et deux expressions accolées
# (« ](… », « )E[ »). Avertissement non bloquant : les anciennes fiches ne sont pas refaites.
_CLES_TEX = {"tex", "formule", "faux", "correction", "explication", "resultat"}
_PRODUITS_IMPLICITES = (
    re.compile(r"(?<![0-9,])(?<![0-9]\})\\,(?!\\text|\\mathrm\{d\}|d[a-z]\b|\d|\\ )"
               r"(?=[A-Za-z(]|\\(?!quad|qquad|,|;|text|ldots|dots|cdots))"),
    re.compile(r"[\])](?:\\right\))?\s*(?=E\[|\\mathrm\{Var\}|\\left\(|\((?!\s*[-+]?\d))"),
)


def controler_produits(brut: dict) -> list[str]:
    """Produits implicites entre expressions dans les formules (signe × manquant)."""
    sortie = []

    def visite(x, chemin, cle=None):
        if isinstance(x, dict):
            for k, v in x.items():
                visite(v, f"{chemin}.{k}", k if k in _CLES_TEX else cle if k in ("fr", "en") else None)
        elif isinstance(x, list):
            for i, v in enumerate(x):
                visite(v, f"{chemin}[{i}]", cle)
        elif isinstance(x, str) and cle:
            for motif in _PRODUITS_IMPLICITES:
                for t in motif.finditer(x):
                    sortie.append(f"{chemin} : signe de multiplication manquant (× ou ·) entre deux expressions, « {x[max(0, t.start() - 20):t.end() + 12]} »")

    for i, page in enumerate(brut.get("pages") or []):
        visite(page, f"pages[{i}]")
    return sortie


def controler_voix(brut: dict, langues) -> list[str]:
    """Contrôle bloquant au chargement : aucun morceau de voix qui commence en minuscule ou trop court."""
    err = []
    for i, page in enumerate(brut.get("pages") or []):
        for l in langues:
            voix = (page.get("voix") or {}).get(l) or []
            for k, replique in enumerate(voix if isinstance(voix, list) else []):
                for morceau in decouper_voix(str(replique)):
                    if morceau[:1].islower():
                        err.append(f"pages[{i}].voix.{l}[{k}] : morceau de voix en minuscule (début mal prononcé) : « {morceau[:60]} »")
                    elif _mots(morceau) < MOTS_MIN and len(voix) > 1 and _mots(str(replique)) >= MOTS_MIN:
                        err.append(f"pages[{i}].voix.{l}[{k}] : morceau de voix trop court : « {morceau} »")
    return err


def _voix(plans, langue, fournisseur, cache, lexique, travail: Path) -> tuple[list[list], dict]:
    """Une piste par réplique (phrases synthétisées une à une) ; retourne les audios 48 kHz par plan."""
    stats = {"synthese": 0, "cache": 0, "caracteres": 0}
    travail.mkdir(parents=True, exist_ok=True)
    par_plan = []
    n = 0
    for p in plans:
        audios = []
        for replique in p.repliques:
            n += 1
            parties = []
            phrases = decouper_voix(replique)
            for k, phrase in enumerate(phrases):
                dite = preparer_pour_voix(phrase, langue, lexique)
                wav = travail / f"r{n:03d}-{k:02d}.wav"
                if cache.obtenir(fournisseur, dite, wav):
                    stats["cache"] += 1
                else:
                    stats["synthese"] += 1
                    stats["caracteres"] += len(dite)
                if k:
                    parties.append((None, pause_apres(phrases[k - 1])))
                parties.append((wav, duree_wav(wav)))
            dest = travail / f"replique-{n:03d}.wav"
            _assembler(parties, dest)
            audios.append(lire_wav_48k(dest))
            print(f"    voix {n} : {len(audios[-1]) / 48000:.1f} s", flush=True)
        par_plan.append(audios)
    return par_plan, stats


def normaliser_volume(wav: Path, duree: float) -> None:
    """Volume de la piste finale (voix, bruitages, ambiance) ramené à CIBLE_LUFS, crête vraie -1,5 dBTP (DEC-067).

    YouTube baisse les vidéos plus fortes que -14 LUFS mais ne monte jamais les plus faibles : sans ce réglage, la
    piste manga sortait vers -21 LUFS. loudnorm peut perdre quelques ms en fin de piste : apad complète."""
    tmp = wav.with_name(wav.stem + "-norm.wav")
    cible = f"I={CIBLE_LUFS}:TP=-1.5:LRA=11"
    # Deux passes (14/12/2026) : en une passe, loudnorm reste dynamique et la voix coupée de silences sortait vers
    # -15 LUFS au lieu de -14. La première passe mesure, la seconde applique un gain linéaire calé sur la mesure.
    mesure = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", f"loudnorm={cible}:print_format=json",
                             "-f", "null", "-"], capture_output=True, text=True)
    filtre = f"loudnorm={cible}"
    try:
        m = json.loads(mesure.stderr[mesure.stderr.rindex("{"):mesure.stderr.rindex("}") + 1])
        filtre += (f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                   f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    except (ValueError, KeyError):
        pass                                           # mesure illisible : une passe, comme avant
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af",
                        f"{filtre},aresample=48000,apad=whole_dur={duree:.3f}",
                        "-ar", "48000", "-ac", "1", "-t", f"{duree:.3f}", str(tmp)], capture_output=True, text=True)
    if r.returncode != 0:
        raise ErreurTTS(f"Normalisation du volume impossible : {r.stderr.strip()[:200]}")
    tmp.replace(wav)


def _miniature(rendu: Rendu, plans, edition: dict, langue: str, sortie: Path) -> None:
    """Première page juste avant sa dernière réplique (la case du bas, encore vide, reçoit le titre)."""
    from . import encre as E
    p = plans[0]
    t = p.debuts[-1] - 0.05 if len(p.debuts) > 1 else p.duree - 0.05
    im = rendu.image(p, max(0.0, t)).convert("RGBA")
    titre = edition.get("miniature") or edition["titre"]
    b = E.bandeau(titre, 1840, 150)
    im.alpha_composite(b, (40, im.height - 40 - b.height))
    im.convert("RGB").save(sortie, quality=90)


def _rapport(brut, langue_infos: dict, bloquants: list, avert: list, mode: str, sortie: Path) -> str:
    etat = "❌ BLOQUÉ" if bloquants else ("⚠️ À VÉRIFIER" if avert else "✅ PRÊT POUR RELECTURE")
    lignes = [f"# Rapport QC — {brut['id']} (manga, mode {mode})", "", f"**État : {etat}**", "",
              f"Statut de la fiche : {brut['validation']['statut']}"
              + (" (non validée par JG)" if brut["validation"]["statut"] != "valide" else ""), "",
              "## Production", ""]
    lignes += [f"- {l.upper()} : {i}" for l, i in langue_infos.items()]
    lignes += ["", "## Calculs recalculés par la machine", ""]
    lignes += [f"- ✅ {v.get('libelle', v['expression'])} : `{v['expression']}` = {v['attendu']}" for v in brut["verifier"]]
    if bloquants:
        lignes += ["", "## Erreurs bloquantes", ""] + [f"- ❌ {b}" for b in bloquants]
    if avert:
        lignes += ["", "## Avertissements", ""] + [f"- ⚠️ {a}" for a in avert]
    lignes += ["", "## À vérifier par un humain", "",
               "- Exactitude pédagogique : définition, notations, raisonnement, lecture à voix haute des formules.",
               "- Écoute de la voix (prononciation des formules, aucun sigle prononcé).",
               "- Lisibilité sur téléphone : voir `planche-controle.jpg` de chaque langue.", ""]
    sortie.write_text("\n".join(lignes), encoding="utf-8")
    return etat


def produire(chemin: Path, args, config_tts: dict, cache_dir: Path, resume: list[str]) -> bool:
    print(f"\n=== {chemin}  (manga, mode {args.mode})")
    try:
        brut = charger(chemin)
    except (FicheMangaInvalide, PageInvalide) as exc:
        print(f"❌ Fiche inexploitable :\n{exc}")
        resume += [f"### ❌ `{chemin}` — fiche inexploitable", "", "```", str(exc), "```", ""]
        return False
    bloquants, avert = [], []
    langues = [l for l in LANGUES if l in (args.langues or brut["langues"])]
    absentes = [l for l in langues if l not in brut["langues"]]
    if absentes:
        bloquants.append(f"Langue(s) absente(s) de la fiche : {', '.join(absentes).upper()}")
        langues = [l for l in langues if l in brut["langues"]]
    if brut["validation"]["statut"] != "valide":
        (bloquants if args.mode == "final" else avert).append("Fiche en brouillon : non validée par JG")
    avert += controler_produits(brut)
    avert += [f"pages[{i}] ({l}) : {a}" for i, page in enumerate(brut["pages"]) for l in langues
              for a in construire(page, l).alertes]
    if getattr(args, "verifier", False):
        for a in avert[1:] if avert and avert[0].startswith("Fiche en brouillon") else avert:
            print(f"⚠️ {a}")
        print("✅ Fiche manga cohérente (pages, répliques FR/EN, calculs)" if not bloquants else "\n".join(bloquants))
        return not bloquants
    racine = Path(args.sortie) / brut["id"]
    if args.mode == "final" and bloquants:
        print("❌ Mode final : production refusée.\n  " + "\n  ".join(bloquants))
        resume += [f"### {brut['id']}", "", "**❌ BLOQUÉ**", ""] + [f"- ❌ {b}" for b in bloquants] + [""]
        return False

    voix_imposee = args.voix or os.environ.get("LMEC_TTS")
    cache = Cache(cache_dir)
    lexique = config_tts.get("prononciation") or {}
    infos, tableau = {}, []
    for langue in langues:
        t0 = time.time()
        edition = brut["editions"][langue]
        dossier = racine / langue
        if dossier.exists():
            shutil.rmtree(dossier)
        dossier.mkdir(parents=True)
        travail = dossier / "_travail"
        plans = [construire(page, langue) for page in brut["pages"]]
        nom_voix = voix_imposee or (config_tts.get("fournisseur_par_langue") or {}).get(langue) \
            or config_tts.get("fournisseur", "kokoro")
        if nom_voix == "manuel":
            bloquants.append(f"[{langue}] voix « manuel » non prise en charge par le manga")
            continue
        try:
            fournisseur, bascule = creer_avec_secours(nom_voix, config_tts, langue)
            if bascule:
                avert.append(f"[{langue}] {bascule}")
            voix, stats = _voix(plans, langue, fournisseur, cache, lexique, travail)
        except ErreurTTS as exc:
            bloquants.append(f"[{langue}] Narration impossible ({nom_voix}) : {exc}. Rien n'est produit.")
            print(f"  ❌ {langue} : narration impossible ({exc})")
            continue
        if not fournisseur.publiable:
            bloquants.append(f"[{langue}] Voix « {fournisseur.nom} » réservée aux tests : non publiable")
        if getattr(args, "voix_seule", False):   # première étape du rendu en deux temps : la voix remplit le cache
            shutil.rmtree(dossier, ignore_errors=True)
            info = (f"voix seule, {stats['synthese']} phrase(s) synthétisée(s), {stats['cache']} reprise(s) du cache, "
                    f"en {time.time() - t0:.0f} s")
            infos[langue] = info
            tableau.append(f"| {langue.upper()} | voix seule | {fournisseur.nom} | {len(plans)} | {time.time() - t0:.0f} s |")
            print(f"  {langue}: {info}")
            continue
        for p, audios in zip(plans, voix):
            p.caler([len(x) / 48000 for x in audios])
        duree = sum(p.duree for p in plans)
        rendu = Rendu(plans)
        piste_audio(plans, voix, dossier / "narration.wav")
        normaliser_volume(dossier / "narration.wav", duree)
        srt(plans, dossier / "sous-titres.srt")
        (dossier / "script-voix-off.txt").write_text(
            "\n\n".join(" ".join(p.repliques) for p in plans) + "\n", encoding="utf-8")
        _miniature(rendu, plans, edition, langue, dossier / "miniature.jpg")
        meta = {
            "id": brut["id"], "langue": langue, "type_fiche": "manga", "format": "manga", "image": "16:9",
            "titre": edition["titre"], "description": edition["description"], "hashtags": edition["hashtags"],
            "validation": brut["validation"], "duree_video_s": round(duree, 2),
            "durees_pages_s": [round(p.duree, 2) for p in plans], "mode": args.mode,
            "voix": {"fournisseur": fournisseur.nom, "publiable": fournisseur.publiable, "config": fournisseur.config},
            "fichiers": {"video": "video.mp4", "sous_titres": "sous-titres.srt", "narration": "narration.wav"},
            "publication": {"statut": "a_publier", "plateformes": {}},
        }
        (dossier / "metadonnees.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2, default=str) + "\n",
                                                  encoding="utf-8")
        if not args.sans_video:
            rendu.video(dossier / "video.mp4", dossier / "narration.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(dossier / "video.mp4"), "-vf",
                            "fps=1/4,scale=480:-1,tile=4x8:padding=6:color=white", "-frames:v", "1", "-q:v", "3",
                            str(dossier / "planche-controle.jpg")], check=True)
        shutil.rmtree(travail, ignore_errors=True)
        info = (f"{len(plans)} pages, {duree:.1f} s, voix {fournisseur.nom} ({stats['synthese']} phrase(s) "
                f"synthétisée(s), {stats['cache']} reprise(s) du cache), rendu en {time.time() - t0:.0f} s")
        infos[langue] = info
        tableau.append(f"| {langue.upper()} | {duree:.1f} s | {fournisseur.nom} | {len(plans)} | {time.time() - t0:.0f} s |")
        print(f"  {langue}: {dossier} — {info}")
    racine.mkdir(parents=True, exist_ok=True)
    etat = _rapport(brut, infos, bloquants, avert, args.mode, racine / "rapport-qc.md")
    print(f"{etat}\nRapport : {racine / 'rapport-qc.md'}")
    resume += [f"### {brut['id']} (manga)", "", f"**{etat}**", "",
               "| Langue | Durée | Voix | Pages | Rendu |", "|---|---|---|---|---|", *tableau, ""]
    resume += [f"- ❌ {b}" for b in bloquants] + [f"- ⚠️ {a}" for a in avert] + [""]
    return args.mode == "apercu" or not bloquants


__all__ = ["est_manga", "charger", "produire", "FicheMangaInvalide", "LIBELLES"]
