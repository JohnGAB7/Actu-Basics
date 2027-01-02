#!/usr/bin/env python3
"""Contenu de l'application mobile (application/), tiré des mêmes séances et fiches que le site.

    python3 outils/application/contenu.py          # écrit application/src/content/ (jamais versionné ni modifié à la main)
    python3 outils/application/contenu.py --site D # écrit aussi le paquet de mises à jour lu par l'application dans D/v1/

Sources, lues sans rien y changer : labs/contenus/<parcours>/ (plans et séances), docs/storyboards/*/fiche-resume-*.md
(fiches résumé) et docs/fiches/*.pdf. Corriger une séance : dans labs/contenus/, jamais ici. Les formules sont dessinées
une fois pour toutes par formules.mjs (Node, MathJax), pour s'afficher sans connexion et sans page web.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = ICI.parents[1]
LABS = DEPOT / "labs"
APPLI = DEPOT / "application"
sys.path.insert(0, str(LABS))

import yaml  # noqa: E402
import tools.construire as moteur  # noqa: E402
import tools.site_general as site  # noqa: E402

PARCOURS = ("statistique", "probabilites", "mathematiques", "actuariat", "excel")
LAB_DE_FICHE = {"stat": "statistique", "proba": "probabilites", "math": "mathematiques", "act": "actuariat"}
SITE = "https://actu-basics.pages.dev/"


def cle(lab: str, sid: str) -> str:
    """Nom de fichier d'une séance : a1/s01 devient a1-s01."""
    return sid.replace("/", "-")


def seance(lab: str, sid: str, langue: str) -> dict:
    s = moteur.charger_seance(sid, langue)
    f = s.get("fiche") or {}
    ab = s.get("actu_basics") or {}
    d = {"id": cle(lab, sid), "lab": lab, "titre": s["en"] if langue == "en" else s["titre"], "minutes": s["duree"],
         "accroche": ab.get(f"accroche_{langue}", ""), "etapes": [], "cours": None}
    for e in s["etapes"]:
        t = e["type"]
        x = {"type": t, "titre": e["titre"], "minutes": e["minutes"]}
        if t == "quiz":
            x |= {"intro": e["intro"], "questions": [{"q": q["q"], "options": q["options"], "reponse": q["reponse"], "pourquoi": q["pourquoi"]} for q in e["questions"]]}
        elif t == "rappel":
            x["blocs"] = [b for b in e["blocs"] if "interactif" not in b]
        elif t == "calcul":
            x |= {k: e[k] for k in ("intro", "donnees", "champs", "solution")}
        elif t == "vocabulaire":
            x["cartes"] = [{"fr": a, "en": b, "phrase": c} for a, b, c in e["cartes"]]
        elif t == "code":
            x |= {k: e[k] for k in ("intro", "enonce", "fonctions", "exemple", "indices", "solution")}
        elif t == "video":
            continue
        else:
            raise SystemExit(f"{sid} : étape {t!r} inconnue de l'application (outils/application/contenu.py)")
        d["etapes"].append(x)
    if f:
        d["cours"] = {"vue": {k: f["vue_ensemble"][k] for k in ("question", "pourquoi", "objectifs", "prerequis")},
                      "sections": f["cours_complet"]["sections"], "methodes": f["methodes"]["methodes"],
                      "exemples": f["exemples_guides"]["exemples"], "applications": f["applications_labs"]["applications"],
                      "memo": f["synthese_references"]["memo"], "glossaire": f["synthese_references"]["glossaire"],
                      "maitrise": f["synthese_references"]["maitrise"], "references": f["synthese_references"]["references"]}
        d["exercices"] = f["exercices_corriges"]["exercices"]
    return d


def parties(s: dict) -> list[str]:
    """Parties d'une séance, dans l'ordre où l'application les propose."""
    types = [e["type"] for e in s["etapes"]]
    quiz = types.count("quiz")
    return [p for p, ok in (("debut", quiz > 1), ("rappel", "rappel" in types), ("verifie", quiz > 0), ("calcul", "calcul" in types),
                            ("exercices", bool((s.get("fiche") or {}).get("exercices_corriges"))), ("code", "code" in types), ("mots", "vocabulaire" in types)) if ok]


def resume(lab: str, sid: str) -> dict:
    fr, en = moteur.charger_seance(sid, "fr"), moteur.charger_seance(sid, "en")
    return {"id": cle(lab, sid), "titre": {"fr": fr["titre"], "en": en["en"]}, "minutes": fr["duree"], "parties": parties(fr),
            "videos": [v["id"] for v in (fr.get("actu_basics") or {}).get("videos") or []]}


def catalogue(donnees: dict) -> dict:
    """Plan des parcours, dans les deux langues : domaines, modules, séances, vidéos sorties ou datées, fiches."""
    plans = []
    for lab in PARCOURS:
        moteur.choisir_lab(lab)
        p = moteur.charger_parcours()
        infos = {m["id"]: m for m in donnees["labs"][lab]["modules"]} if lab in donnees["labs"] else {}
        domaines = []
        for d in p["domaines"]:
            modules = []
            for m in d["modules"]:
                i = infos[m["id"]]
                modules.append({
                    "id": m["id"], "code": i["code"], "titre": i["titre"],
                    "seances": [resume(lab, sid) for sid in m.get("seances", [])],
                    "videos": [{"id": v["id"], "langue": v["langue"], "titre": v["titre"], "sortie": v["sortie"]} for v in i["videos"]],
                    "fiches": [f["slug"] for f in i["fiches"]],
                    "fichiers": [{"titre": {"fr": f["titre"], "en": f.get("en", f["titre"])},
                                  "lien": {"fr": f"{SITE}labs/{lab}/fichiers/{f['fichier']}", "en": f"{SITE}labs/{lab}/fichiers/{f.get('fichier_en', f['fichier'])}"}} for f in m.get("fichiers", [])],
                })
            domaines.append({"id": d["id"], "titre": {"fr": d["titre"], "en": d.get("en", d["titre"])},
                             "accroche": {"fr": d.get("accroche", ""), "en": d.get("accroche_en", "")}, "modules": modules})
        plans.append({"id": lab, "titre": {la: moteur.titre_site(la).split(" · ")[0] for la in ("fr", "en")},
                      "sous": {"fr": p["sous_titre"], "en": p.get("sous_titre_en", p["sous_titre"])}, "domaines": domaines})
    fiches = {}
    for f in donnees["fiches"]:
        lab = (f["lab_module"] or ("",))[0] or LAB_DE_FICHE.get(f["slug"].split("-")[3], "")
        fiches[f["slug"]] = {"lab": lab, "titre": f["titre"], "etiquette": f["etiquette"], "pdf": {la: SITE + lien for la, lien in f["pdf"].items()}}
    comptes = yaml.safe_load((LABS / "contenus/site/comptes.yaml").read_text(encoding="utf-8"))["youtube"]
    return {"parcours": plans, "fiches": fiches, "chaines": comptes}


def tout() -> dict:
    donnees = site.charger()
    fichiers = {}
    for lab in PARCOURS:
        moteur.choisir_lab(lab)
        for sid in moteur.seances(moteur.charger_parcours()):
            sid = sid if isinstance(sid, str) else sid[-1]
            for la in ("fr", "en"):
                fichiers[f"{la}/seances/{cle(lab, sid)}"] = seance(lab, sid, la)
    for f in donnees["fiches"]:
        for la in f["pdf"]:
            md = site.STORYBOARDS / f["slug"] / f"fiche-resume-{la}.md"
            if md.is_file():
                fichiers[f"{la}/fiches/{f['slug']}"] = {"id": f["slug"], "md": md.read_text(encoding="utf-8")}
    return {"catalogue": catalogue(donnees), "fichiers": fichiers, "notation": str(LABS / "site/assets/seance.js")}


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--site", type=Path, help="dossier où écrire aussi les mises à jour pour les applications installées")
    o = a.parse_args()
    with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8") as t:
        json.dump(tout(), t, ensure_ascii=False)
        t.flush()
        return subprocess.run(["node", str(APPLI / "scripts" / "formules.mjs"), t.name, *([str(o.site.resolve())] if o.site else [])], cwd=APPLI).returncode


if __name__ == "__main__":
    sys.exit(main())
