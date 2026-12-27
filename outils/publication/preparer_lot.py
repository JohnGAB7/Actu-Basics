"""Préparer un lot : rassembler les fichiers, calculer les empreintes, créer la version brouillon
« lot-<id> », y déposer fichiers et manifeste, puis lancer la validation par JG.

Tourne dans le flux « Préparer un lot de publication » (publication-preparation.yml), car
l'environnement de Claude ne peut pas créer de version GitHub :

  python -m outils.publication.preparer_lot <lot.yaml> --sources [--valider]

Section « sources » du manifeste (d'où vient chaque fichier) :
  fichier.mp4: {artefact: "<id du passage>/<nom de l'artefact>/<chemin dans l'artefact>"}
  fichier.mp4: {branche: "<branche>", chemin: "<chemin>"}   # fichier en morceaux : <chemin>.part000, .part001…
Les artefacts de rendu expirent (2 à 30 jours) : le lot en garde une copie qui, elle, n'expire pas.

  python -m outils.publication.preparer_lot <lot.yaml> --hors-ligne --dossier <dossier>
calcule seulement le manifeste complet et l'empreinte à partir de fichiers locaux.
Refuse de toucher un lot déjà approuvé ou commencé : en créer un nouveau.
"""
from __future__ import annotations

import argparse
import io
import mimetypes
import os
import subprocess
import sys
import tempfile
import zipfile

import yaml

from . import lot as L
from .github import GitHub, depuis_environnement


def noms_cites(brut: dict) -> list[str]:
    noms = []
    for p in brut.get("publications", []):
        for cle in ("video", "miniature"):
            if p.get(cle):
                noms.append(p[cle])
        if isinstance(p.get("sous_titres"), dict):
            noms.append(p["sous_titres"]["fichier"])
    return sorted(set(noms))


def rassembler(brut: dict, dossier: str, gh: GitHub | None) -> None:
    sources = brut.get("sources") or {}
    archives: dict[tuple, zipfile.ZipFile] = {}
    for nom in noms_cites(brut):
        src = sources.get(nom)
        cible = os.path.join(dossier, nom)
        if not src:
            raise L.LotInvalide(f"{nom} : pas de source")
        if "artefact" in src:
            run_id, art, chemin = src["artefact"].split("/", 2)
            if (run_id, art) not in archives:
                archives[(run_id, art)] = zipfile.ZipFile(io.BytesIO(gh.artefact(run_id, art)))
            with archives[(run_id, art)].open(chemin) as e, open(cible, "wb") as s:
                s.write(e.read())
        elif "branche" in src:
            subprocess.run(["git", "fetch", "-q", "--depth=1", "origin", src["branche"]], check=True)
            arbre = subprocess.run(["git", "ls-tree", "-r", "--name-only", "FETCH_HEAD"], check=True,
                                   capture_output=True, text=True).stdout.split()
            parts = sorted(n for n in arbre if n.startswith(src["chemin"] + ".part")) or [src["chemin"]]
            with open(cible, "wb") as s:
                for part in parts:
                    s.write(subprocess.run(["git", "show", f"FETCH_HEAD:{part}"], check=True,
                                           capture_output=True).stdout)
        else:
            raise L.LotInvalide(f"{nom} : source inconnue {src}")
        print(f"rassemblé : {nom} ({os.path.getsize(cible)} octets)")


def completer(brut: dict, dossier: str) -> dict:
    fichiers = {}
    for nom in noms_cites(brut):
        chemin = os.path.join(dossier, nom)
        if not os.path.isfile(chemin):
            raise L.LotInvalide(f"fichier introuvable : {chemin}")
        fichiers[nom] = {"sha256": L.sha256_fichier(chemin), "octets": os.path.getsize(chemin)}
    brut = dict(brut)
    brut["fichiers"] = fichiers
    return brut


def deposer(gh: GitHub, lot: L.Lot, texte: str, dossier: str) -> dict:
    try:
        version = gh.lot(lot.id)
        ancien = gh.actif(version, "lot.yaml")
        if gh.actif(version, "etat.json") or (ancien and gh.approbation(
                lot.id, L.charger(gh.lire_actif(ancien).decode()).empreinte())):
            raise L.LotInvalide("ce lot est déjà approuvé ou commencé : créer un nouveau lot")
    except LookupError:
        version = gh.creer_lot(lot.id, f"Lot de publication (DEC-094) : {lot.brut.get('description', '')}")
    for nom in lot.fichiers:
        with open(os.path.join(dossier, nom), "rb") as f:
            gh.deposer(version, nom, f, mimetypes.guess_type(nom)[0] or "application/octet-stream")
        print(f"déposé : {nom}")
    gh.deposer(version, "lot.yaml", texte.encode("utf-8"), "text/yaml")
    return version


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("manifeste")
    ap.add_argument("--sources", action="store_true", help="rassembler les fichiers puis déposer le lot")
    ap.add_argument("--hors-ligne", action="store_true")
    ap.add_argument("--dossier", help="fichiers locaux (avec --hors-ligne)")
    ap.add_argument("--valider", action="store_true", help="lancer ensuite la validation par JG")
    a = ap.parse_args(argv)
    with open(a.manifeste, encoding="utf-8") as f:
        brut = yaml.safe_load(f)
    brut.pop("fichiers", None)
    gh = None if a.hors_ligne else depuis_environnement()
    with tempfile.TemporaryDirectory() as tmp:
        dossier = a.dossier if a.hors_ligne else tmp
        if not a.hors_ligne:
            rassembler(brut, dossier, gh)
        brut = completer(brut, dossier)
        texte = yaml.safe_dump(brut, allow_unicode=True, sort_keys=False, width=1000)
        lot = L.charger(texte)
        print(f"Lot {lot.id} : {len(lot.publications)} publications, empreinte {lot.empreinte()}")
        sans = [p.id for p in lot.publications
                if p.plateforme in ("tiktok", "instagram", "facebook_reel") and not p.donnees.get("video_longue")]
        if sans:  # règle du 26/12/2026 : un Short ne sort jamais avant sa vidéo longue
            avis = (f"ATTENTION : {len(sans)} Short(s) sans champ « video_longue » (« <lot>:<publication> » "
                    f"ou « deja_publiee ») : le robot ne pourra pas vérifier que la vidéo longue sort avant : "
                    + ", ".join(sans))
            print(avis)
            if os.environ.get("GITHUB_STEP_SUMMARY"):
                with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
                    f.write(f"> {avis}\n\n")
        if a.hors_ligne:
            print(texte)
            return 0
        version = deposer(gh, lot, texte, dossier)
    resume = os.environ.get("GITHUB_STEP_SUMMARY")
    if resume:
        with open(resume, "a", encoding="utf-8") as f:
            f.write(f"Lot `{lot.id}` déposé, empreinte `{lot.empreinte()}`.\n")
    if a.valider:
        gh.declencher("publication-validation.yml", "main", {"lot": lot.id, "empreinte": lot.empreinte()})
        print("Validation lancée : JG reçoit la demande d'approbation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
