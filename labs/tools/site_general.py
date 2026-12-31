"""Site général Actu-Basics (docs/), généré à partir des données des parcours (JG, 30/12/2026 : « Mets à jour et conçois
les sites internets Actu-Basics … dans leur entièreté »).

Une seule source de vérité : les `parcours.yaml` et les séances des Labs (`labs/contenus/`), les fiches résumé PDF
(`docs/fiches/`, titres tirés de `docs/storyboards/*/fiche-resume-*.md`) et les textes fixes de `labs/contenus/site/`.
Toutes les pages générales du site sont réécrites à chaque exécution, en français et en anglais :

    accueil            /                      /en/
    parcours           /parcours/             /en/paths/
    vidéos             /videos/               /en/videos/
    bibliothèque       /bibliotheque/         /en/library/
    fiches résumé      /fiches/               /en/sheets/
    à propos           /a-propos/             /en/about/
    leçon écrite A0.01 /lecons/A0-01/         /en/lessons/A0-01/
    conditions, confidentialité (français)

Les adresses déjà citées dans des légendes publiées restent les mêmes. Le dossier `docs/fiches-du-soir/` (fil « Fiches du
soir »), `docs/tiktok/` (retour de l'outil de publication) et les renvois `docs/labs/` ne sont pas touchés.

Une vidéo programmée porte sa date de sortie (`sortie`) : la page l'affiche « Sortie le … » jusqu'à cette date, puis
comme une vidéo en ligne, sans reconstruire le site (assets/js/site.js). Les pages ne dépendent donc pas du jour de
construction : `labs/tests/test_site_general.py` vérifie que `docs/` est à jour avec les données.

    python3 labs/tools/site_general.py            # réécrit les pages de docs/
    python3 labs/tools/site_general.py --verifier # échoue si une page de docs/ n'est pas à jour
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comptes import url_court, url_tiktok, url_youtube  # noqa: E402

RACINE = Path(__file__).resolve().parents[2]
LABS = RACINE / "labs"
CONTENUS = LABS / "contenus"
DOCS = RACINE / "docs"
FICHES = DOCS / "fiches"
STORYBOARDS = DOCS / "storyboards"
PAGES_FIXES = CONTENUS / "site" / "pages"

e = html.escape
ORDRE = ["statistique", "probabilites", "mathematiques", "excel", "actuariat"]

# Dates de sortie des premières vidéos, d'après l'inventaire du robot de publication (versions `lot-*`, 29/12/2026),
# pour celles dont la séance ne porte pas encore de `sortie`. Heure de Bruxelles.
SORTIES_CONNUES = {
    "blZ5TAIsz1s": "2026-12-14T10:00:00+01:00", "1oM5-IltPPo": "2026-12-14T16:00:00+01:00",
    "TxfdRgb3RKc": "2026-12-18T10:00:00+01:00", "-phGtwAFBHQ": "2026-12-18T16:00:00+01:00",
    "9HLhXjJA64Y": "2026-12-19T10:00:00+01:00", "UPXeP4ItvU0": "2026-12-19T16:00:00+01:00",
    "rzTuPewXx_E": "2026-12-22T15:00:00+01:00", "AtJfSdS2lPE": "2026-12-22T21:00:00+01:00",
    "laBKHXdDTrE": "2026-12-23T15:00:00+01:00", "FOU9qvTjqDc": "2026-12-23T21:00:00+01:00",
    "K2RCvPfSWAs": "2026-12-21T10:00:00+01:00", "m77ZTqzVH6k": "2026-12-21T16:00:00+01:00",
    "hUXuJjClMvA": "2026-12-21T15:00:00+01:00", "aJD2T5Yk6_4": "2026-12-21T21:00:00+01:00",
    "uD3LWUqg8po": "2026-12-14T10:00:00+01:00", "-27AlyxFztM": "2026-12-14T16:00:00+01:00",
}

# Fiches résumé dont le numéro de vidéo ne suit pas l'identifiant du module.
FICHE_MODULE = {
    "stat-12": ("mathematiques", "math-02"), "stat-31": ("mathematiques", "math-04"),
    "math-01": ("mathematiques", "math-v01"), "math-05": ("mathematiques", "math-03"),
    "math-07": ("mathematiques", "math-v07"),
    "act-01": ("actuariat", "a0"), "act-02": ("actuariat", "a1"),
    "stat-04": ("mathematiques", "math-01"), "math-11": ("mathematiques", "math-05"),
}

# Fiches résumé des niveaux Excel : site Actu-Basics Excel (fil « Produire les vidéos Excel », 30/12/2026).
EXCEL_FICHES = "https://johngab7.github.io/Actu-Basics-Excel/parcours.html"

PARCOURS = {
    "statistique": {
        "fr": "Statistique", "en": "Statistics", "num": "01", "etape": 1,
        "tag": ("Fondamentaux", "Foundations"),
        "desc": ("Décrire une étude, lire et résumer des données, estimer, tester et modéliser.",
                 "Describe a study, read and summarize data, estimate, test and model."),
    },
    "probabilites": {
        "fr": "Probabilités", "en": "Probability", "num": "02", "etape": 1,
        "tag": ("Fondamentaux · examen P", "Foundations · exam P"),
        "desc": ("De la première expérience aléatoire jusqu'au niveau de l'examen P : dénombrement, Bayes, lois et théorèmes limites.",
                 "From the first random experiment to exam P level: counting, Bayes, distributions and limit theorems."),
    },
    "mathematiques": {
        "fr": "Mathématiques", "en": "Mathematics", "num": "03", "etape": 1,
        "tag": ("Bases → examens", "Basics → exams"),
        "desc": ("Les maths de l'actuaire : des bases aux examens professionnels. Fonctions, dérivées et intégrales, matrices, optimisation, démonstrations.",
                 "Math for actuaries: from the basics to the professional exams. Functions, derivatives and integrals, matrices, optimization, proofs."),
    },
    "excel": {
        "fr": "Excel", "en": "Excel", "num": "04", "etape": 2,
        "tag": ("Débutant → professionnel", "Beginner → professional"),
        "desc": ("Du premier classeur au tableau de bord : formules, analyse de données, fonctions avancées, automatisation.",
                 "From the first workbook to a dashboard: formulas, data analysis, advanced functions, automation."),
    },
    "actuariat": {
        "fr": "Actuariat", "en": "Actuarial science", "num": "05", "etape": 3,
        "tag": ("Spécialisation · examens FM et suivants", "Specialization · exam FM and beyond"),
        "desc": ("Le métier, les mathématiques financières, les probabilités et la statistique pour l'assurance, puis l'assurance vie.",
                 "The profession, financial mathematics, probability and statistics for insurance, then life insurance."),
    },
}

CHAINES = {
    "youtube": [("YouTube · Français", url_youtube("fr")), ("YouTube · English", url_youtube("en")),
                ("YouTube · Excel", url_youtube("excel"))],
    "tiktok": [("TikTok · Français", url_tiktok("fr")), ("TikTok · English", url_tiktok("en")),
               ("TikTok · Excel", url_tiktok("excel_fr"))],
}

# Chemin de chaque page, par langue (None : la page n'existe qu'en français).
CHEMINS = {
    "accueil": ("", "en/"), "parcours": ("parcours/", "en/paths/"), "videos": ("videos/", "en/videos/"),
    "bibliotheque": ("bibliotheque/", "en/library/"), "fiches": ("fiches/", "en/sheets/"),
    "apropos": ("a-propos/", "en/about/"), "lecon": ("lecons/A0-01/", "en/lessons/A0-01/"),
    "conditions": ("conditions/", None), "confidentialite": ("confidentialite/", None),
}

T = {
    "fr": {
        "nav": [("parcours", "Parcours"), ("videos", "Vidéos"), ("bibliotheque", "Bibliothèque"), ("fiches", "Fiches résumé"), ("apropos", "À propos")],
        "skip": "Aller au contenu", "menu": "Ouvrir le menu", "compte": "Mon compte", "nav_label": "Navigation principale",
        "leger": "Léger", "leger_titre": "Version légère : moins de données, mêmes contenus",
        "slogan": "Éveiller par les chiffres.", "pied_desc": "Statistique, probabilités, mathématiques, Excel et actuariat : du baccalauréat aux examens professionnels.",
        "pied_projet": "Un projet éducatif indépendant. Les contenus sont pédagogiques et ne constituent pas un conseil personnalisé.",
        "explorer": "Explorer", "gratuit": "Pour réviser", "chaines": "Nos chaînes",
        "fiches_resume": "Fiches résumé", "fiches_soir": "Fiches du soir", "format_court": "Format court",
        "confidentialite": "Confidentialité", "conditions": "Conditions", "droits": "© ACTU-BASICS · Projet éducatif indépendant",
        "fictif": "Actu-Basics Assurance, dans les exemples, est une entreprise fictive.",
        "regarder": "Regarder", "sortie": "Sortie le", "en_ligne": "En ligne depuis le", "a": "à",
        "seance": "séance", "seances": "séances", "module": "Ouvrir le module", "ouvrir_parcours": "Ouvrir le parcours",
        "video": "Vidéo", "videos": "vidéos", "fiche_pdf": "Fiche résumé", "animation": "Animation", "shorts": "Shorts",
        "lecon_ecrite": "Leçon écrite", "a_venir": "À venir", "tous": "Tous les parcours",
    },
    "en": {
        "nav": [("parcours", "Paths"), ("videos", "Videos"), ("bibliotheque", "Library"), ("fiches", "Summary sheets"), ("apropos", "About")],
        "skip": "Skip to content", "menu": "Open the menu", "compte": "My account", "nav_label": "Main navigation",
        "leger": "Lite", "leger_titre": "Lite version: less data, same content",
        "slogan": "Enlightening through numbers.", "pied_desc": "Statistics, probability, mathematics, Excel and actuarial science: from high school to the professional exams.",
        "pied_projet": "An independent educational project. The content is educational and is not personal advice.",
        "explorer": "Explore", "gratuit": "To revise", "chaines": "Our channels",
        "fiches_resume": "Summary sheets", "fiches_soir": "Evening sheets", "format_court": "Short format",
        "confidentialite": "Privacy", "conditions": "Terms", "droits": "© ACTU-BASICS · Independent educational project",
        "fictif": "Actu-Basics Insurance, in the examples, is a fictional company.",
        "regarder": "Watch", "sortie": "Out on", "en_ligne": "Online since", "a": "at",
        "seance": "session", "seances": "sessions", "module": "Open the module", "ouvrir_parcours": "Open the path",
        "video": "Video", "videos": "videos", "fiche_pdf": "Summary sheet", "animation": "Animation", "shorts": "Shorts",
        "lecon_ecrite": "Written lesson", "a_venir": "Coming soon", "tous": "All paths",
    },
}

ICONE_COMPTE = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.7"/>'
                '<path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>')
ICONE_LEGER = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 18h2M10 18v-4M15 18V10M20 18V6" fill="none" stroke="currentColor" '
               'stroke-width="1.8" stroke-linecap="round"/></svg>')
ICONES_THEME = ('<svg class="ico-lune" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
                '<svg class="ico-soleil" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.7"/>'
                '<path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>')

# Thème et version légère appliqués avant l'affichage (mêmes clés que les parcours : « ab-theme », « ab-leger »).
TETE_SCRIPT = ('<script>(function(){var d=document.documentElement,t=null,l=null;try{t=localStorage.getItem("ab-theme");l=localStorage.getItem("ab-leger")}catch(e){}'
               'if(!t)t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";d.setAttribute("data-theme",t);'
               'if(l==="1")d.setAttribute("data-leger","1")})();</script>')


# ---------------------------------------------------------------------------------------------------- données

def cle_date(iso: str) -> str:
    """Clé de tri en temps universel (les dates mélangent +01:00 et Z)."""
    from datetime import datetime, timezone
    if not iso:
        return "0"
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone.utc).isoformat()


def _sortie(v: dict) -> str:
    s = str(v.get("sortie") or SORTIES_CONNUES.get(v["id"], ""))
    if s and not re.search(r"(Z|[+-]\d\d:\d\d)$", s):
        s += ":00+01:00" if len(s) == 16 else "+01:00"
    return s


def _titre_fiche(md: Path) -> tuple[str, str]:
    """(titre de la vidéo, étiquette « Parcours statistique, vidéo 7 ») d'une fiche résumé Markdown.

    Deux formes existent : « # Fiche résumé · Parcours …, vidéo N » suivi du titre en gras, ou « # Titre » suivi
    d'une ligne « Parcours …, vidéo N · Compétences … »."""
    texte = md.read_text(encoding="utf-8")
    h1 = re.search(r"^#\s+(.+)$", texte, re.M)
    h1 = h1.group(1).strip() if h1 else md.parent.name
    if "·" in h1 and re.match(r"(Fiche|Summary)", h1):
        gras = re.search(r"^\*\*(.+?)\*\*", texte, re.M)
        return (gras.group(1).strip() if gras else h1), h1.split("·", 1)[1].strip()
    ligne = re.search(r"^((?:Parcours|Statistics|Probability|Actuarial|Mathematics|Math)[^·\n]*?(?:vidéo|video) \d+)", texte, re.M)
    return h1, (ligne.group(1).strip() if ligne else "")


def module_de_fiche(slug: str) -> tuple[str, str] | None:
    m = re.match(r"\d{4}-\d\d-manga-(stat|math|act|proba)-(\w+?)(?:-|$)", slug)
    if not m:
        return None
    cle = f"{m.group(1)}-{m.group(2)}"
    if cle in FICHE_MODULE:
        return FICHE_MODULE[cle]
    if m.group(1) == "stat":
        return ("statistique", cle)
    if m.group(1) == "proba":
        return ("probabilites", cle)
    if m.group(1) == "act":
        dom = re.match(r"(a\d+b?)", m.group(2).replace("-", ""))
        return ("actuariat", dom.group(1)) if dom else None
    return None


def charger_fiches() -> list[dict]:
    fiches = {}
    for pdf in sorted(FICHES.glob("*.pdf")):
        slug, langue = pdf.stem.rsplit("-", 1)
        if langue not in ("fr", "en"):
            continue
        f = fiches.setdefault(slug, {"slug": slug, "pdf": {}, "titre": {}, "etiquette": {}, "ko": {}})
        f["pdf"][langue] = f"fiches/{pdf.name}"
        f["ko"][langue] = max(1, round(pdf.stat().st_size / 1024))
        md = STORYBOARDS / slug / f"fiche-resume-{langue}.md"
        f["titre"][langue], f["etiquette"][langue] = _titre_fiche(md) if md.is_file() else (slug, "")
        f["lab_module"] = module_de_fiche(slug)
    return list(fiches.values())


def charger() -> dict:
    """Tous les modules des parcours, avec leurs vidéos, séances, animations, Shorts et fiches."""
    fiches = charger_fiches()
    par_module = {}
    for f in fiches:
        if f["lab_module"]:
            par_module.setdefault(f["lab_module"], []).append(f)
    labs = {}
    for lab in ORDRE:
        p = yaml.safe_load((CONTENUS / lab / "parcours.yaml").read_text(encoding="utf-8"))
        modules = []
        for d in p["domaines"]:
            for m in d["modules"]:
                videos = list(m.get("videos_intro") or [])
                for sid in m.get("seances", []):
                    s = yaml.safe_load((CONTENUS / lab / f"{sid}.yaml").read_text(encoding="utf-8")) or {}
                    videos += (s.get("actu_basics") or {}).get("videos") or []
                vus, vids = set(), []
                for v in videos:
                    if v["id"] in vus:
                        continue
                    vus.add(v["id"])
                    vids.append({"id": v["id"], "langue": v["langue"], "titre": v["titre"], "sortie": _sortie(v), "duree": v.get("duree", "")})
                code, _, titre = m["titre"].partition(" · ")
                a_page = bool(m.get("seances") or m.get("videos_intro") or m.get("ressources") or m.get("animations")
                              or m.get("fichiers") or m.get("courts"))
                modules.append({
                    "lab": lab, "id": m["id"], "code": code, "titre": {"fr": titre or code, "en": m.get("en", titre)},
                    "domaine": {"fr": d["titre"], "en": d.get("en", d["titre"])},
                    "page": a_page, "seances": len(m.get("seances", [])), "videos": vids,
                    "animations": [{"id": a["id"], "fr": a["titre"], "en": a.get("en", a["titre"])} for a in m.get("animations", [])],
                    "courts": list(m.get("courts") or []), "fiches": par_module.get((lab, m["id"]), []),
                    "lecon": "A0-01" if (lab, m["id"]) == ("actuariat", "a0") else "",
                })
        labs[lab] = {"modules": modules, "domaines": len(p["domaines"])}
    return {"labs": labs, "fiches": fiches}


# ---------------------------------------------------------------------------------------------------- gabarit

def chemin(page: str, langue: str) -> str | None:
    fr, en = CHEMINS[page]
    return fr if langue == "fr" else en


def lien(page: str, langue: str, base: str) -> str:
    c = chemin(page, langue)
    return base + (c if c is not None else CHEMINS[page][0])


def url_lab(lab: str, langue: str, base: str, module: str = "") -> str:
    return f"{base}labs/{lab}/" + ("en/" if langue == "en" else "") + (f"{module}/" if module else "")


def date_lisible(iso: str, langue: str) -> str:
    if not iso:
        return ""
    a, mo, j = iso[:10].split("-")
    return f"{j}/{mo}/{a}" if langue == "fr" else f"{a}-{mo}-{j}"


def entete(page: str, langue: str, base: str) -> str:
    t = T[langue]
    autre = "en" if langue == "fr" else "fr"
    cible_autre = chemin(page, autre)
    href_autre = base + (cible_autre if cible_autre is not None else CHEMINS["accueil"][0 if autre == "fr" else 1])
    logo = f'{base}assets/img/logo-light{"-en" if langue == "en" else ""}.png'
    nav = "".join(f'<a href="{lien(p, langue, base)}"{" aria-current=page" if p == page else ""}>{libelle}</a>' for p, libelle in t["nav"])
    compte = base + ("compte/en/" if langue == "en" else "compte/")
    return (f'<a class="skip-link" href="#contenu">{t["skip"]}</a><header class="site-header"><div class="nav-wrap">'
            f'<a class="brand" href="{lien("accueil", langue, base)}" aria-label="ACTU-BASICS"><img src="{logo}" alt="ACTU-BASICS" width="54" height="54">'
            f'<span class="brand-name">ACTU-BASICS</span></a>'
            f'<nav class="nav-links" id="menu" aria-label="{t["nav_label"]}">{nav}</nav><div class="nav-actions">'
            f'<a class="icon-btn" href="{compte}" aria-label="{t["compte"]}" title="{t["compte"]}">{ICONE_COMPTE}</a>'
            f'<button class="icon-btn leger-btn" type="button" data-leger-toggle aria-pressed="false" title="{t["leger_titre"]}" aria-label="{t["leger_titre"]}">{ICONE_LEGER}<span>{t["leger"]}</span></button>'
            f'<button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">{ICONES_THEME}</button>'
            f'<a class="lang" href="{href_autre}" lang="{autre}" hreflang="{autre}">{autre.upper()}</a>'
            f'<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="{t["menu"]}">☰</button></div></div></header>')


def pied(langue: str, base: str) -> str:
    t = T[langue]
    explorer = "".join(f'<a href="{lien(p, langue, base)}">{libelle}</a>' for p, libelle in t["nav"])
    gratuit = (f'<a href="{lien("fiches", langue, base)}">{t["fiches_resume"]}</a>'
               f'<a href="{base}fiches-du-soir/">{t["fiches_soir"]}</a>'
               f'<a href="{lien("videos", langue, base)}#format-court">{t["format_court"]}</a>')
    chaines = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n} ↗</a>' for n, u in CHAINES["youtube"] + CHAINES["tiktok"])
    return (f'<footer class="footer"><div class="footer-inner footer-4"><div><h3>ACTU-BASICS</h3><p class="footer-slogan">{t["slogan"]}</p>'
            f'<p>{t["pied_desc"]}</p><p class="footer-small">{t["fictif"]}</p></div>'
            f'<div><h3>{t["explorer"]}</h3><div class="footer-links">{explorer}</div></div>'
            f'<div><h3>{t["gratuit"]}</h3><div class="footer-links">{gratuit}</div></div>'
            f'<div><h3>{t["chaines"]}</h3><div class="footer-links">{chaines}</div></div></div>'
            f'<div class="footer-bottom"><span>{t["droits"]}</span><span><a href="{base}confidentialite/">{t["confidentialite"]}</a> · '
            f'<a href="{base}conditions/">{t["conditions"]}</a> · {t["pied_projet"]}</span></div></footer>')


def document(page: str, langue: str, titre: str, description: str, contenu: str) -> str:
    c = chemin(page, langue)
    base = "../" * c.count("/")
    alternatives = ""
    fr, en = CHEMINS[page]
    if en is not None:
        alternatives = (f'<link rel="alternate" hreflang="fr" href="https://johngab7.github.io/Actu-Basics/{fr}">'
                        f'<link rel="alternate" hreflang="en" href="https://johngab7.github.io/Actu-Basics/{en}">')
    return (f'<!doctype html>\n<!-- Page générée par labs/tools/site_general.py : ne pas modifier à la main. -->\n'
            f'<html lang="{langue}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(titre)}</title><meta name="description" content="{e(description)}"><meta name="theme-color" content="#102638">'
            f'<meta property="og:title" content="{e(titre)}"><meta property="og:description" content="{e(description)}">'
            f'<meta property="og:image" content="https://johngab7.github.io/Actu-Basics/assets/img/logo-dark{"-en" if langue == "en" else ""}.png">'
            f'{alternatives}<link rel="icon" href="{base}assets/img/favicon.png"><link rel="stylesheet" href="{base}assets/css/main.css">'
            f'{TETE_SCRIPT}<script src="{base}assets/js/theme.js" defer></script><script src="{base}assets/js/site.js" defer></script></head>'
            f'<body>{entete(page, langue, base)}<main id="contenu">{contenu}</main>{pied(langue, base)}</body></html>\n')


def hero_page(fil: str, eyebrow: str, h1: str, texte: str, extra: str = "") -> str:
    return (f'<section class="page-hero"><div class="container"><div class="breadcrumb">{fil}</div>'
            f'<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{texte}</p>{extra}</div></section>')


# ---------------------------------------------------------------------------------------------------- éléments

def toutes_videos(donnees: dict, langue: str) -> list[dict]:
    sortie = []
    for lab in ORDRE:
        for m in donnees["labs"][lab]["modules"]:
            for v in m["videos"]:
                if v["langue"] == langue:
                    sortie.append(dict(v, lab=lab, module=m))
    return sortie


def carte_video(v: dict, langue: str, base: str, niveau: str = "h3") -> str:
    t = T[langue]
    m = v["module"]
    vignette = f"https://i.ytimg.com/vi/{e(v['id'])}/mqdefault.jpg"
    date = date_lisible(v["sortie"], langue)
    etat = (f'<span class="vc-etat" data-sortie-etat data-fr-avant="{T["fr"]["sortie"]}" data-fr-apres="{T["fr"]["en_ligne"]}"'
            f' data-en-avant="{T["en"]["sortie"]}" data-en-apres="{T["en"]["en_ligne"]}">{date}</span>') if date else ""
    duree = f'<span class="vc-duree">{e(v["duree"])}</span>' if v.get("duree") else ""
    module = (f'<a class="vc-module" href="{url_lab(v["lab"], langue, base, m["id"])}">{t["module"]} →</a>' if m["page"] else "")
    return (f'<article class="vc" data-sortie="{e(v["sortie"])}" data-lab="{v["lab"]}">'
            f'<a class="vc-image" href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">'
            f'<img data-src="{vignette}" alt="" width="320" height="180" loading="lazy" decoding="async"><span class="vc-play">▶</span>{duree}</a>'
            f'<div class="vc-corps"><span class="vc-code">{e(PARCOURS[v["lab"]][langue])} · {e(m["code"])}</span>'
            f'<{niveau}><a href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener">{e(v["titre"])}</a></{niveau}>'
            f'{etat}{module}</div></article>')


def compte_sorties(dates: list[str], defaut: int) -> str:
    """Nombre de vidéos déjà sorties, recalculé par site.js au chargement (repli : le total)."""
    return f'<span data-compte-sorties="{e(",".join(d for d in dates if d))}" data-compte-sans-date="{sum(1 for d in dates if not d)}">{defaut}</span>'


def stats_lab(donnees: dict, lab: str, langue: str) -> dict:
    mods = donnees["labs"][lab]["modules"]
    return {
        "modules": len(mods), "ouverts": sum(1 for m in mods if m["page"]),
        "seances": sum(m["seances"] for m in mods),
        "dates": [v["sortie"] for m in mods for v in m["videos"] if v["langue"] == langue],
        "fiches": sum(len(m["fiches"]) for m in mods),
        "animations": sum(len(m["animations"]) for m in mods),
        "courts": sum(1 for m in mods for c in m["courts"] if c["langue"] == langue),
    }


def carte_parcours(donnees: dict, lab: str, langue: str, base: str) -> str:
    P, t = PARCOURS[lab], T[langue]
    s = stats_lab(donnees, lab, langue)
    en = langue == "en"
    meta = [f'{compte_sorties(s["dates"], len(s["dates"]))} <span data-un="{t["video"].lower()}" data-plusieurs="{t["videos"]}">{t["videos"] if len(s["dates"]) > 1 else t["video"].lower()}</span>' if s["dates"] else "",
            f'{s["seances"]} {t["seances"] if s["seances"] > 1 else t["seance"]}' if s["seances"] else "",
            f'{s["fiches"]} {"summary sheets" if en else "fiches résumé"}' if s["fiches"] else "",
            f'{s["animations"]} {"animations" if s["animations"] > 1 else "animation"}' if s["animations"] else ""]
    plan = f'{s["modules"]} {"modules in the plan" if en else "modules au programme"}'
    return (f'<article class="card path-card" data-number="{P["num"]}"><div class="card-top"><span class="icon-tile">{P["num"]}</span>'
            f'<span class="tag">{e(P["tag"][1 if en else 0])}</span></div><h3>{e(P[langue])}</h3><p>{e(P["desc"][1 if en else 0])}</p>'
            f'<p class="path-meta">{" · ".join(x for x in meta if x)}<br>{plan}</p>'
            f'<a class="text-link" href="{url_lab(lab, langue, base)}">{t["ouvrir_parcours"]} →</a></article>')


# ---------------------------------------------------------------------------------------------------- pages

HERO_SVG = ('<svg class="hero-svg" viewBox="0 0 420 260" role="img" aria-label="{label}">'
            '<g class="hs-axes"><path d="M40 220H400M40 220V24"/></g>'
            '<g class="hs-bars">' + "".join(
                f'<rect x="{52 + i * 34}" y="{220 - h}" width="26" height="{h}" style="--i:{i}"/>'
                for i, h in enumerate([18, 44, 88, 140, 168, 150, 104, 60, 30, 12])) + '</g>'
            '<path class="hs-courbe" d="M48 214C96 206 120 150 160 90S220 34 236 40 290 104 320 160 370 210 398 214"/>'
            '<g class="hs-moy"><path d="M222 220V30"/><text x="230" y="38">μ</text></g>'
            '<text class="hs-formule" x="52" y="40">E[X] = Σ x · p(x)</text></svg>')


def page_accueil(donnees: dict, langue: str) -> str:
    base, t, en = "", T["fr" if langue == "fr" else "en"], langue == "en"
    base = "../" if en else ""
    videos = sorted(toutes_videos(donnees, langue), key=lambda v: cle_date(v["sortie"]), reverse=True)
    nb_seances = sum(stats_lab(donnees, l, langue)["seances"] for l in ORDRE)
    nb_fiches = len(donnees["fiches"])
    nb_courts = sum(stats_lab(donnees, l, langue)["courts"] for l in ORDRE)
    nb_anim = sum(stats_lab(donnees, l, langue)["animations"] for l in ORDRE)
    dates = [v["sortie"] for v in videos]
    hero = (f'<section class="hero hero-accueil"><div class="hero-inner"><div>'
            f'<span class="eyebrow">{"Statistics · Probability · Mathematics · Excel · Actuarial science" if en else "Statistique · Probabilités · Mathématiques · Excel · Actuariat"}</span>'
            f'<h1>{"Numbers tell stories. <span>Learn to read them.</span>" if en else "Les chiffres racontent. <span>Apprenons à les lire.</span>"}</h1>'
            f'<p class="lead">{"Manga video lessons, guided sessions and summary sheets: from high school to the professional actuarial exams (SOA, CAS), one skill at a time." if en else "Des leçons vidéo en manga, des séances guidées et des fiches résumé : du baccalauréat aux examens professionnels d’actuariat (SOA, CAS), une compétence à la fois."}</p>'
            f'<div class="hero-actions"><a class="button button-primary" href="{lien("parcours", langue, base)}">{"Choose a path" if en else "Choisir un parcours"} <span aria-hidden="true">→</span></a>'
            f'<a class="button button-light" href="{lien("videos", langue, base)}">{"Watch the videos" if en else "Voir les vidéos"}</a></div></div>'
            f'<aside class="hero-visuel">{HERO_SVG.format(label="Histogram and density curve drawn line by line" if en else "Histogramme et courbe de densité tracés trait par trait")}'
            f'<p>{"Define. Compute. Prove. Interpret." if en else "Définir. Calculer. Démontrer. Interpréter."}</p></aside></div>'
            f'<div class="chiffres"><div class="container chiffres-grille">'
            f'<div><strong>{compte_sorties(dates, len(dates))}</strong><span>{"video lessons online" if en else "leçons vidéo en ligne"}</span></div>'
            f'<div><strong>{nb_seances}</strong><span>{"guided sessions" if en else "séances guidées"}</span></div>'
            f'<div><strong>{nb_fiches}</strong><span>{"summary sheets" if en else "fiches résumé"}</span></div>'
            f'<div><strong>{nb_anim}</strong><span>{"interactive animations" if en else "animations interactives"}</span></div>'
            f'<div><strong>{nb_courts}</strong><span>{"Shorts" if en else "Shorts"}</span></div></div></div></section>')
    cartes = "".join(carte_video(v, langue, base) for v in videos)
    nouveautes = (f'<section class="section"><div class="container"><div class="section-head"><div><span class="eyebrow">{"Latest videos" if en else "Les dernières vidéos"}</span>'
                  f'<h2>{"New this week." if en else "Nouveau cette semaine."}</h2></div>'
                  f'<p>{"A new lesson every day, in French and in English. Each one comes with its session, its summary sheet and its Shorts." if en else "Une nouvelle leçon chaque jour, en français et en anglais. Chacune a sa séance, sa fiche résumé et ses Shorts."}</p></div>'
                  f'<div class="vc-grille" data-dernieres="8">{cartes}</div>'
                  f'<p class="prochaine" data-prochaine hidden></p>'
                  f'<p><a class="text-link" href="{lien("videos", langue, base)}">{"All videos, path by path" if en else "Toutes les vidéos, parcours par parcours"} →</a></p></div></section>')
    parcours = (f'<section class="section band"><div class="container"><div class="section-head"><div><span class="eyebrow">{"Five paths" if en else "Cinq parcours"}</span>'
                f'<h2>{"Choose your starting point." if en else "Choisis ton point de départ."}</h2></div>'
                f'<p>{"Each path follows the order of its videos. One Actu-Basics account keeps your progress across all of them." if en else "Chaque parcours suit l’ordre de ses vidéos. Un seul compte Actu-Basics garde ta progression dans tous."}</p></div>'
                f'<div class="grid-3">{"".join(carte_parcours(donnees, l, langue, base) for l in ORDRE)}'
                f'<article class="card path-card path-later" data-number="06"><div class="card-top"><span class="icon-tile">06</span><span class="tag">{"Later" if en else "Plus tard"}</span></div>'
                f'<h3>Finance</h3><p>{"A finance path will come later, once the current paths are well advanced." if en else "Un parcours finance viendra plus tard, une fois les parcours en cours bien avancés."}</p>'
                f'<p class="path-meta">{T[langue]["a_venir"]}</p></article></div>'
                f'<p class="centre"><a class="button button-dark" href="{lien("parcours", langue, base)}">{"Where to start and the roadmap" if en else "Par où commencer et la feuille de route"} →</a></p></div></section>')
    etapes = ([("▶", "Watch", "The manga video sets out the definition, the formula, worked examples step by step and the common mistakes."),
               ("✎", "Practice", "The session: a written recap, questions, a calculation by hand and your own code, with instant feedback."),
               ("∑", "Revise", "The summary sheet in PDF: definitions, formulas, method and solved exercises."),
               ("◎", "Check", "Graded exercises up to exam level, and interactive animations to see the idea move.")] if en else
              [("▶", "Regarder", "La vidéo manga pose la définition, la formule, des exemples résolus pas à pas et les erreurs fréquentes."),
               ("✎", "Pratiquer", "La séance : un rappel écrit, des questions, un calcul à la main et ton propre code, corrigé aussitôt."),
               ("∑", "Réviser", "La fiche résumé en PDF : définitions, formules, méthode et exercices corrigés."),
               ("◎", "Vérifier", "Des exercices gradués jusqu’au niveau examen, et des animations interactives pour voir l’idée bouger.")])
    methode = (f'<section class="section"><div class="container"><div class="section-head"><div><span class="eyebrow">{"The method" if en else "La méthode"}</span>'
               f'<h2>{"One skill, four ways in." if en else "Une compétence, quatre portes d’entrée."}</h2></div>'
               f'<p>{"Every concept is first defined formally, then explained simply. Nothing is used before it has been taught." if en else "Chaque notion est d’abord définie formellement, puis expliquée simplement. Rien n’est utilisé avant d’avoir été enseigné."}</p></div>'
               f'<ol class="methode">{"".join(f"<li><span class=icon-tile>{i}</span><h3>{h}</h3><p>{p}</p></li>" for i, h, p in etapes)}</ol></div></section>')
    ressources = (f'<section class="section band"><div class="container"><div class="section-head"><div><span class="eyebrow">{"No account needed" if en else "Sans compte"}</span>'
                  f'<h2>{"Everything to revise." if en else "Tout pour réviser."}</h2></div></div><div class="grid-3">'
                  f'<article class="card"><div class="card-top"><span class="icon-tile">∑</span><span class="tag">PDF</span></div><h3>{T[langue]["fiches_resume"]}</h3>'
                  f'<p>{f"{nb_fiches} summary sheets, one per video, in French and in English." if en else f"{nb_fiches} fiches résumé, une par vidéo, en français et en anglais."}</p>'
                  f'<a class="text-link" href="{lien("fiches", langue, base)}">{"Open the sheets" if en else "Ouvrir les fiches"} →</a></article>'
                  f'<article class="card"><div class="card-top"><span class="icon-tile">☾</span><span class="tag">{"Every evening" if en else "Chaque soir"}</span></div><h3>{T[langue]["fiches_soir"]}</h3>'
                  f'<p>{"Each evening, a light one-page summary of the lesson of the day." if en else "Chaque soir, une synthèse légère d’une page de la leçon du jour."}</p>'
                  f'<a class="text-link" href="{base}fiches-du-soir/">{"See the evening sheets" if en else "Voir les fiches du soir"} →</a></article>'
                  f'<article class="card"><div class="card-top"><span class="icon-tile">⚡</span><span class="tag">{"Small phone" if en else "Petit téléphone"}</span></div><h3>{"Lite version" if en else "Version légère"}</h3>'
                  f'<p>{"Slow connection or little data? The Lite button keeps the same lessons with fewer images, and the sessions you opened stay readable offline." if en else "Connexion lente ou peu de données ? Le bouton Léger garde les mêmes leçons avec moins d’images, et les séances déjà ouvertes restent lisibles hors connexion."}</p>'
                  f'<button class="text-link bouton-lien" type="button" data-leger-toggle>{"Switch Lite on or off" if en else "Activer ou couper le mode léger"} →</button></article></div></div></section>')
    chaines = (f'<section class="section-tight"><div class="container"><div class="quote-panel"><div><span class="eyebrow">ACTU-BASICS</span>'
               f'<h2>{T[langue]["slogan"]}</h2><p>{"Follow the channels: a long lesson every day and short videos to remember the key idea." if en else "Suis les chaînes : une leçon longue chaque jour et des vidéos courtes pour retenir l’idée clé."}</p>'
               f'<div class="chaines">{"".join(f"<a href={chr(34)}{u}{chr(34)} target=_blank rel=noopener>{n} ↗</a>" for n, u in CHAINES["youtube"] + CHAINES["tiktok"])}</div></div>'
               f'<a class="button button-primary" href="{lien("apropos", langue, base)}">{"About the project" if en else "Découvrir le projet"} →</a></div></div></section>')
    return hero + nouveautes + parcours + methode + ressources + chaines


def page_parcours(donnees: dict, langue: str) -> str:
    en = langue == "en"
    base = "../../" if en else "../"
    t = T[langue]
    depart = ([("I have just finished high school", "Start with the calculation tools and the vocabulary of data.", "Mathematics, Foundations stage", url_lab("mathematiques", langue, base, "fondations")),
               ("I am preparing exam P", "Probability, from the first random experiment to exam level.", "Probability path", url_lab("probabilites", langue, base)),
               ("I want to be efficient in Excel", "The everyday tool, from the first workbook to a dashboard.", "Excel path", url_lab("excel", langue, base))] if en else
              [("Je sors du baccalauréat", "Commence par les outils de calcul et le vocabulaire des données.", "Mathématiques, étape Fondations", url_lab("mathematiques", langue, base, "fondations")),
               ("Je prépare l'examen P", "Les probabilités, de la première expérience aléatoire au niveau de l'examen.", "Parcours probabilités", url_lab("probabilites", langue, base)),
               ("Je veux être efficace sur Excel", "L'outil de tous les jours, du premier classeur au tableau de bord.", "Parcours Excel", url_lab("excel", langue, base))])
    cartes_depart = "".join(f'<article class="card start-card"><h3>{e(a)}</h3><p>{e(b)}</p><a class="text-link" href="{u}">{e(c)} →</a></article>' for a, b, c, u in depart)
    etapes = [(1, "Step 1 · The foundations" if en else "Étape 1 · Les bases",
               "The three paths everything else rests on. You can follow them side by side." if en else "Les trois parcours qui portent tout le reste. Tu peux les suivre en parallèle."),
              (2, "Step 2 · The working tool" if en else "Étape 2 · L'outil de travail",
               "Excel, to apply the methods to real tables, alongside the foundations." if en else "Excel, pour appliquer les méthodes sur de vraies tables, en parallèle des bases."),
              (3, "Step 3 · The specialization" if en else "Étape 3 · La spécialisation",
               "The actuarial profession, once the foundations are in place (prerequisites: Probability and Mathematics)." if en else "Le métier d'actuaire, une fois les bases en place (prérequis : Probabilités et Mathématiques).")]
    blocs = ""
    for n, titre, texte in etapes:
        labs = [l for l in ORDRE if PARCOURS[l]["etape"] == n]
        blocs += (f'<div class="stage"><div class="section-head"><div><span class="eyebrow">{e(titre)}</span></div><p>{e(texte)}</p></div>'
                  f'<div class="grid-3">{"".join(carte_parcours(donnees, l, langue, base) for l in labs)}</div></div>')
    feuille = ([("Calculation and data basics", "Mathematics, Foundations stage, then Statistics: data and studies."),
                ("Descriptive statistics and Excel", "Summarize data by hand, in Python and in Excel (levels 1 to 3)."),
                ("Probability up to exam P", "The whole Probability path, with The actuary's toolkit from the Mathematics path."),
                ("Financial mathematics", "Domain A1 of the Actuarial path, towards exam FM."),
                ("Inferential statistics and models", "Estimation, testing and regression, the rest of the Statistics path."),
                ("Insurance and the professional exams", "Probability and statistics for insurance, life, non-life, pensions and risk, with the Mathematics path's Towards the exams stage.")] if en else
               [("Bases du calcul et des données", "Mathématiques, étape Fondations, puis Statistique : données et études."),
                ("Statistique descriptive et Excel", "Résumer des données à la main, dans Python et dans Excel (niveaux 1 à 3)."),
                ("Probabilités jusqu'à l'examen P", "Tout le Parcours probabilités, avec les Outils de l'actuaire du Parcours mathématiques."),
                ("Mathématiques financières", "Domaine A1 du Parcours actuariel, vers l'examen FM."),
                ("Statistique inférentielle et modèles", "Estimation, tests et régression, la suite du Parcours statistique."),
                ("Assurance et examens professionnels", "Probabilités et statistique pour l'assurance, vie, non-vie, retraite et risque, avec l'étape Vers les examens du Parcours mathématiques.")])
    contenu = hero_page(f'<a href="{base}{"en/" if en else ""}">ACTU-BASICS</a> / {"Paths" if en else "Parcours"}',
                        "Learning with a clear thread" if en else "Apprendre avec un fil conducteur",
                        "The paths." if en else "Les parcours.",
                        "From high-school level to the professional actuarial exams: paths in order, one short session at a time. One Actu-Basics account keeps your progress across every path." if en else
                        "Du niveau baccalauréat jusqu'aux examens professionnels d'actuariat : des chemins dans l'ordre, une séance courte à la fois. Un seul compte Actu-Basics garde ta progression dans tous les parcours.")
    contenu += (f'<section class="section"><div class="container"><div class="section-head"><div><span class="eyebrow">{"Where to start?" if en else "Par où commencer ?"}</span>'
                f'<h2>{"Choose from where you stand." if en else "Choisis selon ton point de départ."}</h2></div>'
                f'<p>{"Each module follows a video: a written recap, questions, a calculation by hand and, except for Excel, your own Python code." if en else "Chaque module suit une vidéo : un rappel écrit, des questions, un calcul à la main et, sauf pour Excel, ton propre code Python."}</p></div>'
                f'<div class="grid-3">{cartes_depart}</div></div></section>'
                f'<section class="section band"><div class="container">{blocs}'
                f'<div class="stage"><div class="section-head"><div><span class="eyebrow">{"Later · Coming" if en else "Plus tard · À venir"}</span></div></div><div class="grid-3">'
                f'<article class="card path-card path-later" data-number="06"><div class="card-top"><span class="icon-tile">06</span><span class="tag">{"Later" if en else "Plus tard"}</span></div>'
                f'<h3>Finance</h3><p>{"A finance path will come later, once the current paths are well advanced." if en else "Un parcours finance viendra plus tard, une fois les parcours en cours bien avancés."}</p><p class="path-meta">{t["a_venir"]}</p></article></div></div></div></section>'
                f'<section class="section"><div class="narrow"><span class="eyebrow">{"The roadmap" if en else "La feuille de route"}</span>'
                f'<h2>{"From high school to the actuarial exams." if en else "Du baccalauréat aux examens d’actuariat."}</h2>'
                f'<p class="muted">{"The suggested order for a student aiming at actuarial science or a quantitative career in Canada or the United States." if en else "L’ordre conseillé pour un étudiant qui vise l’actuariat ou un métier quantitatif au Canada ou aux États-Unis."}</p>'
                f'<ol class="roadmap">{"".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in feuille)}</ol></div></section>')
    return contenu


def page_videos(donnees: dict, langue: str) -> str:
    en = langue == "en"
    base = "../../" if en else "../"
    t = T[langue]
    videos = toutes_videos(donnees, langue)
    filtres = "".join(f'<button type="button" class="puce" data-filtre-lab="{l}">{e(PARCOURS[l][langue])}</button>' for l in ORDRE)
    sections = ""
    for lab in ORDRE:
        vs = sorted((v for v in videos if v["lab"] == lab), key=lambda v: cle_date(v["sortie"]))
        if not vs:
            continue
        sections += (f'<section class="vg" data-lab="{lab}" id="{lab}"><div class="vg-tete"><h2>{e(PARCOURS[lab][langue])}</h2>'
                     f'<a class="text-link" href="{url_lab(lab, langue, base)}">{t["ouvrir_parcours"]} →</a></div>'
                     f'<div class="vc-grille">{"".join(carte_video(v, langue, base) for v in vs)}</div></section>')
    courts = ""
    for lab in ORDRE:
        items = [(m, c) for m in donnees["labs"][lab]["modules"] for c in m["courts"] if c["langue"] == langue]
        if not items:
            continue
        lignes = "".join(f'<li><a href="{e(url_court(c["url"]))}" target="_blank" rel="noopener"><span class="court-p">{"YouTube Shorts" if c["plateforme"] == "youtube" else "TikTok"}</span>'
                         f'<span class="court-t">{e(m["code"])} · {e(c["titre"])}</span><span aria-hidden="true">↗</span></a></li>' for m, c in items)
        courts += f'<details class="courts-lab"><summary>{e(PARCOURS[lab][langue])} <span class="muted">· {len(items)}</span></summary><ul class="courts-liste">{lignes}</ul></details>'
    contenu = hero_page(f'<a href="{base}{"en/" if en else ""}">ACTU-BASICS</a> / {"Videos" if en else "Vidéos"}',
                        "Every lesson, in order" if en else "Toutes les leçons, dans l’ordre",
                        "The videos." if en else "Les vidéos.",
                        "The long manga lessons of every path, in French and in English. Scheduled videos show their release date and open by themselves on the day." if en else
                        "Les leçons manga longues de tous les parcours, en français et en anglais. Les vidéos programmées affichent leur date de sortie et s’ouvrent d’elles-mêmes le jour venu.",
                        f'<p class="hero-chiffre">{compte_sorties([v["sortie"] for v in videos], len(videos))} {"videos online" if en else "vidéos en ligne"}</p>')
    contenu += (f'<section class="section"><div class="container"><div class="puces" role="group" aria-label="{t["tous"]}">'
                f'<button type="button" class="puce" data-filtre-lab="" aria-pressed="true">{t["tous"]}</button>{filtres}</div>{sections}</div></section>'
                f'<section class="section band" id="format-court"><div class="container"><div class="section-head"><div><span class="eyebrow">{t["format_court"]}</span>'
                f'<h2>{"The Shorts." if en else "Les Shorts."}</h2></div><p>{"One key idea in under a minute. They are links only: the full lesson stays the long video." if en else "Une idée clé en moins d’une minute. Ce sont de simples liens : la leçon complète reste la vidéo longue."}</p></div>'
                f'{courts}</div></section>')
    return contenu


def page_bibliotheque(donnees: dict, langue: str) -> str:
    en = langue == "en"
    base = "../../" if en else "../"
    t = T[langue]
    cartes = []
    for lab in ORDRE:
        for m in donnees["labs"][lab]["modules"]:
            vids = [v for v in m["videos"] if v["langue"] == langue]
            courts = [c for c in m["courts"] if c["langue"] == langue]
            if not (m["page"] or m["fiches"] or vids):
                continue
            liens, types = [], []
            if m["page"]:
                libelle = (f'{m["seances"]} {t["seances"] if m["seances"] > 1 else t["seance"]}' if m["seances"] else t["module"])
                liens.append(f'<a class="res res-seance" href="{url_lab(lab, langue, base, m["id"])}">{libelle} →</a>')
                if m["seances"]:
                    types.append("seance")
            for v in vids[:1]:
                plus = f' · {len(vids)}' if len(vids) > 1 else ""
                liens.append(f'<a class="res res-video" href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener" data-sortie="{e(v["sortie"])}">'
                             f'▶ {t["video"]}{plus}<span class="res-date" data-sortie-etat data-court data-fr-avant="{T["fr"]["sortie"]}" data-en-avant="{T["en"]["sortie"]}"></span></a>')
                types.append("video")
            for f in m["fiches"]:
                if langue in f["pdf"]:
                    liens.append(f'<a class="res res-fiche" href="{base}{f["pdf"][langue]}">∑ {t["fiche_pdf"]} <small>{f["ko"][langue]} Ko</small></a>' if not en else
                                 f'<a class="res res-fiche" href="{base}{f["pdf"][langue]}">∑ {t["fiche_pdf"]} <small>{f["ko"][langue]} KB</small></a>')
                    types.append("fiche")
            for a in m["animations"]:
                liens.append(f'<a class="res res-anim" href="{url_lab(lab, langue, base, m["id"] + "/" + a["id"])}">◎ {e(a[langue])}</a>')
                types.append("animation")
            if courts:
                liens.append(f'<a class="res res-court" href="{url_lab(lab, langue, base, m["id"])}#courts">⚡ {len(courts)} {t["shorts"] if len(courts) > 1 else "Short"}</a>')
            if m["lecon"]:
                liens.append(f'<a class="res" href="{lien("lecon", langue, base)}">✎ {t["lecon_ecrite"]}</a>')
            texte = " ".join([m["code"], m["titre"][langue], m["titre"]["fr" if en else "en"], m["domaine"][langue], PARCOURS[lab][langue]]).lower()
            cartes.append(f'<article class="card bib" data-lab="{lab}" data-types="{" ".join(sorted(set(types)))}" data-texte="{e(texte)}">'
                          f'<div class="card-top"><span class="lesson-code">{e(PARCOURS[lab][langue])} · {e(m["code"])}</span><span class="tag">{e(m["domaine"][langue])}</span></div>'
                          f'<h3>{e(m["titre"][langue])}</h3><div class="res-liste">{"".join(liens)}</div></article>')
    options = "".join(f'<option value="{l}">{e(PARCOURS[l][langue])}</option>' for l in ORDRE)
    types = [("", "All resources" if en else "Toutes les ressources"), ("seance", "With a session" if en else "Avec une séance"),
             ("video", "With a video" if en else "Avec une vidéo"), ("fiche", "With a summary sheet" if en else "Avec une fiche résumé"),
             ("animation", "With an animation" if en else "Avec une animation")]
    contenu = hero_page(f'<a href="{base}{"en/" if en else ""}">ACTU-BASICS</a> / {"Library" if en else "Bibliothèque"}',
                        "Every resource in one place" if en else "Toutes les ressources au même endroit",
                        "The library." if en else "La bibliothèque.",
                        "Search a concept and get straight to its video, its session, its summary sheet and its animations, across every path." if en else
                        "Cherche une notion et accède directement à sa vidéo, sa séance, sa fiche résumé et ses animations, dans tous les parcours.")
    contenu += (f'<section class="section"><div class="container"><div class="catalog-tools">'
                f'<label class="sr-only" for="recherche">{"Search" if en else "Rechercher"}</label>'
                f'<input id="recherche" class="search-input" type="search" placeholder="{"Search a concept: variance, Bayes, VLOOKUP, duration…" if en else "Rechercher une notion : variance, Bayes, RECHERCHEV, duration…"}" data-recherche>'
                f'<label class="sr-only" for="filtre-lab">{t["tous"]}</label><select id="filtre-lab" class="filter-select" data-filtre-select="lab"><option value="">{t["tous"]}</option>{options}</select>'
                f'<label class="sr-only" for="filtre-type">{types[0][1]}</label><select id="filtre-type" class="filter-select" data-filtre-select="type">{"".join(f"<option value={chr(34)}{v}{chr(34)}>{e(n)}</option>" for v, n in types)}</select></div>'
                f'<p class="muted resultat" data-resultat aria-live="polite">{len(cartes)} {"modules" }</p>'
                f'<div class="grid-3 bib-grille">{"".join(cartes)}</div>'
                f'<p class="empty-state" data-vide hidden>{"No module matches. Try another word." if en else "Aucun module ne correspond. Essaie un autre mot."}</p></div></section>')
    return contenu


def page_fiches(donnees: dict, langue: str) -> str:
    en = langue == "en"
    base = "../../" if en else "../"
    groupes = {l: [] for l in ORDRE}
    autres = []
    index = {(l, m["id"]): (i, m) for l in ORDRE for i, m in enumerate(donnees["labs"][l]["modules"])}
    for f in donnees["fiches"]:
        cle = f["lab_module"]
        (groupes[cle[0]] if cle and cle[0] in groupes else autres).append(f)
    def rang(f):
        cle = f["lab_module"]
        num = re.search(r"(\d+)\s*$", f["etiquette"].get("fr", "") or "")
        return (int(num.group(1)) if num and cle[0] in ("statistique", "probabilites") else (index[cle][0] if cle in index else 999),
                int(num.group(1)) if num else 0, f["slug"])
    blocs = ""
    for lab in ORDRE + ["_"]:
        fs = sorted(groupes.get(lab, autres if lab == "_" else []), key=rang)
        if not fs:
            continue
        lignes = ""
        for f in fs:
            lg = langue if langue in f["titre"] else next(iter(f["titre"]))
            mod = index.get(f["lab_module"], (0, None))[1]
            code = f'{mod["code"]} · ' if mod else ""
            boutons = "".join(f'<a class="button {"button-dark" if l == langue else "button-outline"} pdf" href="{base}{f["pdf"][l]}" hreflang="{l}">'
                              f'PDF {l.upper()} <small>{f["ko"][l]} {"KB" if en else "Ko"}</small></a>' for l in ("fr", "en") if l in f["pdf"])
            lignes += (f'<li class="fiche-ligne"><div><span class="lesson-code">{e(code)}{e(f["etiquette"].get(lg, ""))}</span>'
                       f'<strong>{e(f["titre"][lg])}</strong></div><div class="fiche-pdf">{boutons}</div></li>')
        nom = PARCOURS[lab][langue] if lab in PARCOURS else ("Other" if en else "Autres")
        blocs += f'<section class="fiches-groupe" id="{lab}"><h2>{e(nom)} <span class="muted">· {len(fs)}</span></h2><ul class="fiches-liste">{lignes}</ul></section>'
    contenu = hero_page(f'<a href="{base}{"en/" if en else ""}">ACTU-BASICS</a> / {T[langue]["fiches_resume"]}',
                        "One sheet per video" if en else "Une fiche par vidéo",
                        "Summary sheets." if en else "Les fiches résumé.",
                        "One sheet per video: definitions, formulas, method, common mistakes and solved exercises. PDF in French and in English, no account needed." if en else
                        "Une fiche par vidéo : définitions, formules, méthode, erreurs fréquentes et exercices corrigés. PDF en français et en anglais, sans compte.",
                        f'<p><a class="text-link" href="{base}fiches-du-soir/">{"Also: the evening sheets, one light summary each evening" if en else "Aussi : les fiches du soir, une synthèse légère chaque soir"} →</a></p>')
    blocs += (f'<section class="fiches-groupe" id="excel"><h2>Excel</h2><ul class="fiches-liste"><li class="fiche-ligne"><div>'
              f'<span class="lesson-code">{"Levels 1 to 9" if en else "Niveaux 1 à 9"}</span><strong>{"Each Excel lesson has its sheet in its session; the summary sheet of each level is on the Actu-Basics Excel site." if en else "Chaque leçon Excel a sa fiche dans sa séance ; la fiche résumé de chaque niveau est sur le site Actu-Basics Excel."}</strong></div>'
              f'<div class="fiche-pdf"><a class="button button-outline pdf" href="{url_lab("excel", langue, base)}">{"Excel path" if en else "Parcours Excel"}</a>'
              f'<a class="button button-dark pdf" href="{EXCEL_FICHES}" target="_blank" rel="noopener">{"Summary sheets by level" if en else "Fiches résumé par niveau"} ↗</a></div></li></ul></section>')
    sommaire = "".join(f'<a class="puce" href="#{l}">{e(PARCOURS[l][langue])}</a>' for l in ORDRE if groupes[l] or l == "excel")
    contenu += f'<section class="section"><div class="container"><nav class="puces" aria-label="{T[langue]["tous"]}">{sommaire}</nav>{blocs}</div></section>'
    return contenu


def page_fixe(nom: str) -> str:
    return (PAGES_FIXES / f"{nom}.html").read_text(encoding="utf-8").strip()


# ---------------------------------------------------------------------------------------------------- sortie

def pages(donnees: dict) -> dict[str, str]:
    """{chemin relatif dans docs/ : contenu HTML} de toutes les pages générées."""
    sortie = {}

    def ajouter(page, langue, titre, description, contenu):
        sortie[chemin(page, langue) + "index.html"] = document(page, langue, titre, description, contenu)

    for langue in ("fr", "en"):
        en = langue == "en"
        ajouter("accueil", langue, "ACTU-BASICS — Enlightening through numbers" if en else "ACTU-BASICS — Éveiller par les chiffres",
                "Learn statistics, probability, mathematics, Excel and actuarial science with manga video lessons, guided sessions and summary sheets." if en else
                "Apprendre la statistique, les probabilités, les mathématiques, Excel et l'actuariat avec des leçons vidéo manga, des séances guidées et des fiches résumé.",
                page_accueil(donnees, langue))
        ajouter("parcours", langue, "Learning paths · ACTU-BASICS" if en else "Parcours · ACTU-BASICS",
                "Five paths from high school to the professional actuarial exams." if en else "Cinq parcours du baccalauréat aux examens professionnels d'actuariat.",
                page_parcours(donnees, langue))
        ajouter("videos", langue, "Videos · ACTU-BASICS" if en else "Vidéos · ACTU-BASICS",
                "Every manga video lesson of Actu-Basics, path by path, and the Shorts." if en else "Toutes les leçons vidéo manga d'Actu-Basics, parcours par parcours, et les Shorts.",
                page_videos(donnees, langue))
        ajouter("bibliotheque", langue, "Library · ACTU-BASICS" if en else "Bibliothèque · ACTU-BASICS",
                "Search a concept and open its video, session, summary sheet and animations." if en else "Cherche une notion et ouvre sa vidéo, sa séance, sa fiche résumé et ses animations.",
                page_bibliotheque(donnees, langue))
        ajouter("fiches", langue, "Summary sheets · ACTU-BASICS" if en else "Fiches résumé · ACTU-BASICS",
                "One PDF sheet per video, in French and in English." if en else "Une fiche PDF par vidéo, en français et en anglais.",
                page_fiches(donnees, langue))
        ajouter("apropos", langue, "About ACTU-BASICS" if en else "À propos d'ACTU-BASICS",
                "The vision and educational approach behind ACTU-BASICS." if en else "La vision et la démarche pédagogique d'ACTU-BASICS.",
                page_fixe("en-about" if en else "a-propos"))
        ajouter("lecon", langue, "A0.01 — Actuaries: the profession and a first calculation · ACTU-BASICS" if en else "A0.01 — Actuaire : le métier et un premier calcul · ACTU-BASICS",
                "Discover what actuaries do, insurance contracts and the calculation of a pure premium." if en else "Découvrir le métier d'actuaire, le contrat d'assurance et le calcul d'une prime pure.",
                page_fixe("en-lessons-A0-01" if en else "lecons-A0-01"))
    ajouter("conditions", "fr", "Conditions d'utilisation · ACTU-BASICS", "Conditions d'utilisation d'ACTU-BASICS.", page_fixe("conditions"))
    ajouter("confidentialite", "fr", "Règles de confidentialité · ACTU-BASICS",
            "Règles de confidentialité d'ACTU-BASICS et de son outil de publication.", page_fixe("confidentialite"))
    return sortie


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    resultat = pages(charger())
    if "--verifier" in argv:
        perimees = [c for c, h in resultat.items() if not (DOCS / c).is_file() or (DOCS / c).read_text(encoding="utf-8") != h]
        if perimees:
            print("Pages de docs/ à régénérer (python3 labs/tools/site_general.py) :\n  " + "\n  ".join(perimees))
            return 1
        print(f"{len(resultat)} pages à jour.")
        return 0
    for c, h in resultat.items():
        cible = DOCS / c
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(h, encoding="utf-8")
    print(f"{len(resultat)} pages écrites dans docs/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
