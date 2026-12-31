"""Construit le site statique dans _site/ à partir de contenus/*.yaml.

    python tools/construire.py            # écrit _site/
    python tools/construire.py --verifier # vérifie seulement les contenus

Le contenu (YAML) est séparé de la présentation (site/gabarits, site/assets).
Un moteur, plusieurs Labs (un par parcours Actu-Basics) : contenus/<lab>/parcours.yaml et ses séances.

    python tools/construire.py --lab statistique   # écrit _site/statistique/
    python tools/construire.py --tous              # écrit _site/<lab>/ pour chaque Lab

Site bilingue : français à la racine, anglais sous en/. Les textes anglais d'une séance vivent dans
contenus/en/<id>.yaml, qui ne contient que des textes : chiffres, réponses et tests restent dans le fichier français.
"""
from __future__ import annotations

import html
import json
import time
import hashlib
import os
import re
import shutil
import sys
from pathlib import Path
from string import Template

import yaml

# Run as a script (python tools/construire.py), the repository root is not on sys.path: add it for the tools package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tools.validation_contenus as validation  # noqa: E402
from tools.comptes import url_court  # noqa: E402
from tools.validation_contenus import (  # noqa: E402
    fusionner_overlay,
    verifier_depot,
    verifier_overlay_traduction,
    verifier_seance,
)

RACINE = Path(__file__).resolve().parents[1]
LAB_DEFAUT = "actuariat"
CONTENUS = RACINE / "contenus" / LAB_DEFAUT
SITE = RACINE / "site"
SORTIE = RACINE / "_site"
# The single global logo of the Actu-Basics website (docs/assets/img, official files), never redrawn:
# only proportionally reduced for the web (brand rules). Same logo on the site and in every path (JG, 20/12/2026).
LOGOS = RACINE.parent / "docs" / "assets" / "img"
# Where the Labs are served inside the Actu-Basics site (GitHub Pages).
SITE_ACTU_BASICS = "https://johngab7.github.io/Actu-Basics/"
# Settings of the current Lab (the « lab » block of parcours.yaml); empty = actuarial defaults.
LAB: dict = {}


# Order of the paths in menus (JG, 20/12/2026): statistics, probability, mathematics, actuarial science.
ORDRE_PARCOURS = ["statistique", "probabilites", "mathematiques", "excel", "actuariat"]


def labs_disponibles() -> list[str]:
    return sorted(p.parent.name for p in (RACINE / "contenus").glob("*/parcours.yaml"))


def choisir_lab(nom: str) -> None:
    """Build or validate contenus/<nom>/ into _site/<nom>/."""
    global CONTENUS, SORTIE, LAB
    CONTENUS = validation.choisir_lab(nom)
    SORTIE = RACINE / "_site" / nom
    LAB = (yaml.safe_load((CONTENUS / "parcours.yaml").read_text(encoding="utf-8")) or {}).get("lab") or {}


def lab_texte(cle: str, langue: str, defaut):
    """A Lab text from parcours.yaml (lab.<cle>.<langue>), or the actuarial default."""
    valeur = LAB.get(cle)
    if isinstance(valeur, dict) and langue in valeur:
        return valeur[langue]
    return defaut
LANGUES = ("fr", "en")
# Compatibility alias for existing tests and downstream imports.
fusion = fusionner_overlay


def charger_parcours() -> dict:
    return yaml.safe_load((CONTENUS / "parcours.yaml").read_text(encoding="utf-8"))


def nombres_tex_en(tex: str) -> str:
    """Write the numbers of a French LaTeX formula the English way: 1\\,881{,}25 becomes 1{,}881.25."""
    tex = re.sub(r"(?<=\d)\{,\}(?=\d)", ".", tex)
    return re.sub(r"(?<=\d)\\,(?=\d{3}(?!\d))", "{,}", tex)


def _formules_en(objet):
    """Formulas and calculation labels stay in the French file: convert their numbers for the English page."""
    if isinstance(objet, dict):
        return {k: nombres_tex_en(v) if k in ("formule", "libelle") and isinstance(v, str) else _formules_en(v)
                for k, v in objet.items()}
    if isinstance(objet, list):
        return [_formules_en(v) for v in objet]
    return objet


def charger_seance(sid: str, langue: str = "fr") -> dict:
    s = yaml.safe_load((CONTENUS / f"{sid}.yaml").read_text(encoding="utf-8"))
    if langue == "fr":
        return s
    return _formules_en(fusionner_overlay(
        s, yaml.safe_load((CONTENUS / langue / f"{sid}.yaml").read_text(encoding="utf-8")), sid
    ))


def verifier_traduction(sid: str) -> list[str]:
    """Compatibility wrapper around the canonical overlay validator."""
    chemin = CONTENUS / "en" / f"{sid}.yaml"
    if not chemin.is_file():
        return [f"{sid} : traduction anglaise manquante (contenus/en/{sid}.yaml)"]
    try:
        base = charger_seance(sid)
        overlay = yaml.safe_load(chemin.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as err:
        return [f"{sid} : impossible de lire l'overlay anglais ({err})."]
    return verifier_overlay_traduction(base, overlay, session_id=sid)


def seances(parcours: dict):
    for dom in parcours["domaines"]:
        for m in dom["modules"]:
            for sid in m.get("seances", []):
                yield dom, m, sid


e = html.escape
ICONE_COMPTE = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" '
                'stroke="currentColor" stroke-width="1.7"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6" fill="none" '
                'stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>')

TXT = {
    "fr": {
        "domaines": "Domaines", "menu": "Menu des domaines", "compte": "Mon compte", "confid": "Confidentialité",
        "source": "Code source", "compte_t": "Compte", "accueil": "Accueil", "fil": "Fil d'Ariane",
        "pied": "Contenus rédigés pour ce site, sans reprise de supports de cours. Données fictives ou paramètres publics, avec leur source.",
        "autre": "English", "autre_court": "EN", "autre_aria": "Read this page in English",
        "seance": lambda n: f'{n} séance{"s" if n > 1 else ""}', "a_venir": "À venir", "bientot": "bientôt", "modules": "modules",
        "eyebrow": "Fondamentaux · Vie · Retraite · Non-vie · ALM · Risque",
        "h1": "Remettre la théorie <em>au travail.</em>",
        "hero": "Un rappel court, des questions, un calcul à la main, puis ton propre code Python. Les termes anglais à chaque étape.",
        "commencer": "Commencer", "les_domaines": "Les domaines", "h2": "Sept domaines, une séance de 25 minutes à la fois.",
        "lead": "Commence par les fondamentaux, puis suis l'ordre conseillé. Les domaines marqués « bientôt » se rempliront au fil du parcours.",
        "domaine": "Domaine", "suivant": "Domaine suivant", "module": "Module", "intro": "Avant de commencer", "video_ab": "Vidéo Actu-Basics", "regarder": "Regarder sur YouTube ↗", "seances_t": "Les séances", "min_etapes": lambda d, n: f"{d} min · {n} étapes",
        "commencer_f": "Commencer", "progression": "Progression de la séance", "etapes": "Étapes",
        "compte_desc": "Compte facultatif pour retrouver ta progression partout.",
        "a_venir_seances": "séances à venir", "seances_bientot": "Les séances de ce module arrivent bientôt. En attendant, la vidéo pose les bases.",
        "labs": "Parcours", "tous_labs": "Tous les parcours", "site_ab": "Site Actu-Basics", "theme": "Mode clair ou sombre",
        "retour_ab": "Retour à l'accueil du site Actu-Basics",
        "ressources_t": "Leçon complète", "ressource": "Ressource Actu-Basics", "ouvrir": "Ouvrir ↗", "animation": "Animation interactive", "format_court": "Format court", "format_court_d": "Les vidéos courtes de ce module, déjà en ligne : une idée en moins d'une minute, avant ou après la séance.", "explorer": "Explorer →", "animation_js": "Cette animation a besoin de JavaScript.",
        "telecharger": "Télécharger ↓", "telecharger_d": "fichier Actu-Basics, données fictives",
    },
    "en": {
        "domaines": "Domains", "menu": "Domain menu", "compte": "My account", "confid": "Privacy",
        "source": "Source code", "compte_t": "Account", "accueil": "Home", "fil": "Breadcrumbs",
        "pied": "Content written for this site, with no reuse of course materials. Fictional data or public parameters, with their source.",
        "autre": "Français", "autre_court": "FR", "autre_aria": "Lire cette page en français",
        "seance": lambda n: f'{n} session{"s" if n > 1 else ""}', "a_venir": "Coming soon", "bientot": "soon", "modules": "modules",
        "eyebrow": "Foundations · Life · Pensions · P&C · ALM · Risk",
        "h1": "Put theory <em>back to work.</em>",
        "hero": "A short recap, questions, a calculation by hand, then your own Python code. French and English terms at every step.",
        "commencer": "Start", "les_domaines": "The domains", "h2": "Seven domains, one 25-minute session at a time.",
        "lead": "Start with the foundations, then follow the suggested order. Domains marked “soon” will fill up as the path grows.",
        "domaine": "Domain", "suivant": "Next domain", "module": "Module", "intro": "Before you start", "video_ab": "Actu-Basics video", "regarder": "Watch on YouTube ↗", "seances_t": "The sessions", "min_etapes": lambda d, n: f"{d} min · {n} steps",
        "commencer_f": "Start", "progression": "Session progress", "etapes": "Steps",
        "compte_desc": "Optional account to keep your progress on every device.",
        "a_venir_seances": "sessions coming soon", "seances_bientot": "The sessions of this module are coming soon. Meanwhile, the video lays the groundwork.",
        "labs": "Paths", "tous_labs": "All paths", "site_ab": "Actu-Basics website", "theme": "Light or dark mode",
        "retour_ab": "Back to the Actu-Basics home page",
        "ressources_t": "Full lesson", "ressource": "Actu-Basics resource", "ouvrir": "Open ↗", "animation": "Interactive animation", "format_court": "Short format", "format_court_d": "The short videos of this module, already online: one idea in under a minute, before or after the session.", "explorer": "Explore →", "animation_js": "This animation needs JavaScript.",
        "telecharger": "Download ↓", "telecharger_d": "Actu-Basics file, fictitious data",
    },
}


def dom_titre(d: dict, langue: str) -> str:
    return d["titre"] if langue == "fr" else d["en"]


def dom_sous(d: dict, langue: str) -> str:
    return d["en"] if langue == "fr" else d["titre"]


def dom_accroche(d: dict, langue: str) -> str:
    return d["accroche"] if langue == "fr" else d["accroche_en"]


def mod_titre(m: dict, langue: str) -> str:
    if langue == "fr":
        return m["titre"]
    return m["titre"].split(" · ")[0] + " · " + m["en"]


def mod_sous(m: dict, langue: str) -> str:
    return m["en"] if langue == "fr" else m["titre"].split(" · ", 1)[-1]


def titre_site(langue: str) -> str:
    """Public name of the current bilingual Lab."""
    return lab_texte("nom", langue, "Actuarial path · ACTU-BASICS" if langue == "en" else "Parcours actuariel · ACTU-BASICS")


def dom_court(d: dict, langue: str) -> str:
    """Short labels for navigation and homepage cards; full names remain on domain pages."""
    courts = {
        "fondamentaux": ("Fondamentaux", "Foundations"),
        "vie": ("Vie", "Life"),
        "retraite": ("Retraite", "Pensions"),
        "non-vie": ("Non-vie", "P&C"),
        "alm": ("ALM", "ALM"),
        "risque": ("Risque", "Risk"),
        "outils": ("Outils", "Tools"),
    }
    courts.update({k: tuple(v) for k, v in (LAB.get("courts") or {}).items()})
    return courts.get(d["id"], (d["titre"], d["en"]))[0 if langue == "fr" else 1]


def marque(racine: str, langue: str, base: str | None = None) -> str:
    """Use one cacheable mark; asset paths must not include the language prefix."""
    base = racine if base is None else base
    libelle = lab_texte("libelle", langue, "ACTUARIAL PATH" if langue == "en" else "PARCOURS ACTUARIEL")
    signature = "BY ACTU-BASICS" if langue == "en" else "PAR ACTU-BASICS"
    # Official Actu-Basics logo of the page language, dark disc on light and dark backgrounds (charte.yaml, logo.sur_fond_clair).
    # The logo always leads back to the general Actu-Basics site; the path name leads to the path home (JG, 20/12/2026).
    return (
        f'<span class="brand brand-lockup">'
        f'<a class="brand-mark" href="{url_site(langue)}" aria-label="{TXT[langue]["retour_ab"]}" title="{TXT[langue]["retour_ab"]}">'
        f'<img class="brand-logo brand-logo-light" src="{base}assets/logos/{logo_fichier(langue, "light")}" alt="ACTU-BASICS" width="44" height="44" loading="eager" decoding="async">'
        f'<img class="brand-logo brand-logo-dark" src="{base}assets/logos/{logo_fichier(langue)}" alt="" width="44" height="44" loading="lazy" decoding="async">'
        f'</a><a class="brand-copy" href="{racine}index.html"><strong>{libelle}</strong><small>{signature}</small></a></span>'
    )


def logo_fichier(langue: str, variante: str = "dark") -> str:
    """Logo of the page language: light disc on the light theme, dark disc on the dark theme (as on the site)."""
    return f"logo-{variante}{'-en' if langue == 'en' else ''}.png"


def copier_logos(dossier: Path) -> None:
    """Copy the official logos, proportionally reduced when Pillow is available (no crop, no colour change).

    Shown at 44 px: 132 px covers screens of density 3, and a lossless optimised PNG weighs a few kilobytes
    instead of about 60 (DEC-136, JG, 27/12/2026: lighter pages, same quality)."""
    dossier.mkdir(parents=True, exist_ok=True)
    for nom in ("logo-dark.png", "logo-dark-en.png", "logo-light.png", "logo-light-en.png"):
        source = LOGOS / nom
        if not source.is_file():
            sys.exit(f"Logo officiel absent : {source}. Aucun logo n'est dessiné à sa place.")
        try:
            from PIL import Image
        except ImportError:
            shutil.copyfile(source, dossier / nom)
            continue
        with Image.open(source) as image:
            image.thumbnail((132, 132), Image.LANCZOS)
            image.save(dossier / nom, optimize=True)


def favicon_url(langue: str) -> str:
    """The official logo of the page language."""
    return "assets/logos/" + logo_fichier(langue)


def bascule(langue: str, autre: str) -> str:
    """FR | EN switch: the current language is marked, the other one links to the same page in that language."""
    def cote(code):
        if code == langue:
            return f'<span aria-current="true">{code.upper()}</span>'
        aria = TXT[langue]["autre_aria"]
        return f'<a href="{autre}" hreflang="{code}" lang="{code}" aria-label="{aria}" data-langue="{code}">{code.upper()}</a>'
    return f'<span class="langs" role="group" aria-label="Langue · Language">{cote("fr")}{cote("en")}</span>'


def url_site(langue: str) -> str:
    """Home page of the general Actu-Basics site, in the page language."""
    return SITE_ACTU_BASICS + ("en/" if langue == "en" else "")


def retour_site(langue: str) -> str:
    """Always-visible way back to the general Actu-Basics site, on every Lab page (JG, 20/12/2026)."""
    return (f'<a class="retour-ab" href="{url_site(langue)}" aria-label="{TXT[langue]["retour_ab"]}" title="{TXT[langue]["retour_ab"]}">'
            f'<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" '
            f'stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            f'<span>Actu-Basics</span></a>')


ICONES_THEME = ('<svg class="ico-lune" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" '
                'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
                '<svg class="ico-soleil" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" '
                'stroke="currentColor" stroke-width="1.7"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6'
                'M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>')


def bouton_theme(langue: str) -> str:
    """Light / dark switch, the same on the Actu-Basics site and every Lab (theme.js, JG, 20/12/2026)."""
    libelle = "Switch to dark mode" if langue == "en" else "Passer en mode sombre"
    leger = "Light mode for slow connections" if langue == "en" else "Mode léger pour les connexions lentes"
    court = "Lite" if langue == "en" else "Léger"
    # DEC-136 (JG, 27/12/2026): a visible light mode, added to the full quality, never in its place (acces.js).
    return (f'<button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false" aria-label="{libelle}" title="{libelle}">{ICONES_THEME}</button>'
            f'<button class="leger-toggle" type="button" data-leger-toggle aria-pressed="false" aria-label="{leger}" title="{leger}">'
            '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 19v-3M10 19v-6M15 19V9M20 19V5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
            f'<span class="leger-txt">{court}</span></button>')


def entete(parcours: dict, racine: str, autre: str, langue: str, actif: str = "", base: str | None = None) -> str:
    """Global header: brand, domain menu (inline on wide screens, a sheet on phones), language switch, account."""
    t = TXT[langue]
    liens = "".join(
        f'<a href="{racine}{d["id"]}/index.html"{" aria-current=\"page\"" if d["id"] == actif else ""}>{e(dom_court(d, langue))}</a>'
        for d in parcours["domaines"]) + f'<a class="nav-labs" href="{url_labs(langue)}">{t["tous_labs"]}</a>'
    feuille = f'<a class="nav-site" href="{url_site(langue)}">{t["site_ab"]}</a>' + liens
    return (
        f'<header class="nav gutter"><div class="nav-in">'
        f'{retour_site(langue)}'
        f'{marque(racine, langue, base)}'
        f'<nav class="nav-links" aria-label="{t["domaines"]}">{liens}</nav>'
        f'<details class="nav-more" hidden><summary>{"More" if langue == "en" else "Plus"}<span aria-hidden="true">▾</span></summary><div class="nav-more-sheet"></div></details>'
        f'<details class="nav-menu"><summary aria-label="{t["menu"]}" aria-controls="nav-sheet" aria-expanded="false"><span></span><span></span></summary>'
        f'<nav class="nav-sheet" id="nav-sheet" aria-label="{t["domaines"]}">{feuille}</nav></details>'
        f'{bouton_theme(langue)}'
        f'{bascule(langue, autre)}'
        f'<a class="acct" href="{url_compte(langue)}" aria-label="{t["compte"]}">{ICONE_COMPTE}</a>'
        f'</div></header>')



def url_compte(langue: str) -> str:
    """One account page for all of Actu-Basics (JG, 20/12/2026): /compte/ in French, /compte/en/ in English."""
    return SITE_ACTU_BASICS + ("compte/en/" if langue == "en" else "compte/")


def pied(parcours: dict, racine: str, autre: str, langue: str, base: str | None = None) -> str:
    t = TXT[langue]
    liens = "".join(f'<a href="{racine}{d["id"]}/index.html">{e(dom_court(d, langue))}</a>' for d in parcours["domaines"])
    return (
        f'<footer class="pied gutter"><div class="pied-in">'
        f'<div class="pied-col">{marque(racine, langue, base)}<p>{t["pied"]}</p></div>'
        f'<nav class="pied-col" aria-label="{t["domaines"]}"><span class="eyebrow">{t["domaines"]}</span>{liens}</nav>'
        f'<nav class="pied-col" aria-label="{t["compte_t"]}"><span class="eyebrow">{t["compte_t"]}</span>'
        f'<a href="{url_compte(langue)}">{t["compte"]}</a><a href="{url_compte(langue)}#confidentialite">{t["confid"]}</a>'
        f'<a href="{autre}" lang="{"en" if langue == "fr" else "fr"}">{t["autre"]}</a>'
        f'<a href="https://github.com/JohnGAB7/Actu-Basics/tree/main/labs">{t["source"]}</a></nav>'
        f'<nav class="pied-col" aria-label="Actu-Basics"><span class="eyebrow">Actu-Basics</span>'
        f'<a href="{url_labs(langue)}">{t["tous_labs"]}</a>'
        f'<a href="{url_site(langue)}">{t["site_ab"]}</a></nav>'
        f'</div></footer>')


def url_labs(langue: str) -> str:
    """Page of all the paths in the Actu-Basics site (parcours/ in French, en/paths/ in English)."""
    return SITE_ACTU_BASICS + ("en/paths/" if langue == "en" else "parcours/")


def plan_json(parcours: dict, titres: dict) -> str:
    """Course order with step counts, read by navigation.js to show progress and the "resume" target."""
    plan = [{"d": dom["id"], "m": m["id"], "s": sid, "n": titres[sid][0], "t": titres[sid][1]} for dom, m, sid in seances(parcours)]
    return json.dumps(plan, ensure_ascii=False).replace("</", "<\\/")


def page_accueil(parcours: dict, titres: dict, langue: str) -> str:
    """Premium learner-first homepage; all counts and links come from the actual curriculum."""
    t = TXT[langue]
    en = langue == "en"
    cartes = []
    for k, d in enumerate(parcours["domaines"], 1):
        n = sum(len(m.get("seances", [])) for m in d["modules"])
        etat = f'{t["seance"](n)} · {len(d["modules"])} {t["modules"]}' if n else f'{len(d["modules"])} {t["modules"]} · {t["bientot"]}'
        cartes.append(
            f'<a class="dom{"" if n else " futur"}" href="{d["id"]}/index.html" data-domaine="{d["id"]}">'
            f'<span class="dom-n mono">{k:02d}</span>'
            f'<span class="dom-t">{e(dom_court(d, langue))}</span><span class="dom-en">{e(dom_court(d, "en" if langue == "fr" else "fr"))}</span>'
            f'<span class="dom-a">{e(dom_accroche(d, langue))}</span>'
            f'<span class="dom-f"><span class="dom-s">{etat}</span><span class="barre" aria-hidden="true"><i></i></span></span></a>')
    # A Lab may still have no session (its path is planned, sessions come one by one): link to the first domain then.
    premiere_seance = next(seances(parcours), None)
    premier_dom = parcours["domaines"][0]
    premier_module = premier_dom["modules"][0]
    premiere = None
    if premiere_seance:
        premier_dom, premier_module, premiere = premiere_seance
    cible_debut = f"{premiere}/index.html" if premiere else f'{premier_dom["id"]}/index.html'
    nb_seances = sum(1 for _ in seances(parcours))
    nb_modules = sum(len(d["modules"]) for d in parcours["domaines"])
    sous_titre = parcours["sous_titre"] if not en else parcours["sous_titre_en"]
    if en:
        intro_kicker = "ACTUARIAL PATH · BY ACTU-BASICS"
        intro_title = "Understand the idea. See the mathematics. Make it work."
        intro_text = "A structured path from foundations to actuarial practice — built around clear explanations, meaningful experiments and hands-on modeling."
        stat_sessions, stat_domains, stat_languages = "SESSIONS", "LEARNING AREAS", "LANGUAGES"
        start_kicker, start_title = "A GOOD PLACE TO BEGIN", "Build your actuarial foundations."
        start_text = "Start with the profession: risk, the insurance contract and the pure premium. Then financial mathematics: the language of rates, cash flows, discounting and annuities that supports much of actuarial work."
        video_kicker, video_heading = "START WITH THE VIDEO", "The actuarial profession, in fifteen minutes."
        video_text = "What does an actuary really do? How do you price today a risk that has not happened yet? The Actu-Basics manga video sets out the three ideas of the job; session A0 then puts them into practice."
        video_chapters = ["What an actuary does", "The insurance contract", "Pure premium and gross premium", "Exam-style solved exercises"]
        video_action, video_play, video_on = "Open session A0", "Watch", "Online on"
        start_action = "Explore the first session"
        domains_kicker, domains_heading = "EXPLORE THE CURRICULUM", "Choose a field. Follow the connections."
        domains_text = "Follow the suggested order or explore a discipline that speaks to your goals. Your progress stays on this device without an account."
        method_kicker, method_heading = "A DIFFERENT WAY TO LEARN", "From intuition to professional practice."
        method = [
            ("01", "Understand", "Start with a question, an intuition or a real actuarial situation."),
            ("02", "Make it visible", "Connect the idea to a formula, a diagram or an interactive experiment."),
            ("03", "Put it to work", "Calculate, test your reasoning and write code against a practical problem."),
        ]
        method_note = "Not just more content. A clearer path from knowing a formula to understanding when and why to use it."
        hero_art_label = "FROM DATA TO DECISION"
        hero_art = [("01", "OBSERVE", "A real question"), ("02", "MODEL", "A mathematical structure"), ("03", "DECIDE", "An explained result")]
        hero_cta = "Start learning"
        mini_kicker, mini_title = "A SMALL EXPERIMENT", "See compound interest take shape."
        mini_text = "Change the starting capital, rate or horizon. The curve and final value update instantly — no account, no spreadsheet."
        mini_capital, mini_rate, mini_years = "Starting capital", "Annual effective rate", "Time horizon"
        mini_future, mini_interest, mini_factor = "Future value", "Interest earned", "Growth factor"
        mini_formula = "A = C × (1 + i)ⁿ · annual compounding, no additional payments"
        mini_chart_aria = "Growth of the capital over time"
        domains_count = "domains"
    else:
        intro_kicker = "PARCOURS ACTUARIEL · PAR ACTU-BASICS"
        intro_title = "Comprendre l'idée. Voir les mathématiques. Les mettre au travail."
        intro_text = "Un parcours structuré des fondamentaux à la pratique actuarielle, construit autour d'explications claires, d'expériences pertinentes et de modélisation concrète."
        stat_sessions, stat_domains, stat_languages = "SÉANCES", "DOMAINES", "LANGUES"
        start_kicker, start_title = "UN BON POINT DE DÉPART", "Construis tes fondamentaux actuariels."
        start_text = "Commence par le métier : le risque, le contrat d'assurance et la prime pure. Puis les mathématiques financières : le langage des taux, des flux, de l'actualisation et des annuités qui soutient une grande partie du travail actuariel."
        video_kicker, video_heading = "LA VIDÉO POUR COMMENCER", "Le métier d'actuaire, en un quart d'heure."
        video_text = "Que fait vraiment un actuaire ? Comment fixer aujourd'hui le prix d'un risque qui ne s'est pas encore produit ? La vidéo manga d'Actu-Basics pose les trois idées du métier ; la séance A0 te les fait ensuite pratiquer."
        video_chapters = ["Le métier d'actuaire", "Le contrat d'assurance", "Prime pure et prime commerciale", "Exercices corrigés de type examen"]
        video_action, video_play, video_on = "Ouvrir la séance A0", "Regarder", "En ligne le"
        start_action = "Découvrir la première séance"
        domains_kicker, domains_heading = "EXPLORER LE PARCOURS", "Choisis un domaine. Découvre les liens."
        domains_text = "Suis l'ordre conseillé ou explore une discipline qui correspond à tes objectifs. Ta progression reste sur cet appareil, sans création de compte."
        method_kicker, method_heading = "UNE AUTRE FAÇON D'APPRENDRE", "De l'intuition à la pratique professionnelle."
        method = [
            ("01", "Comprendre", "Partir d'une question, d'une intuition ou d'une situation actuarielle réelle."),
            ("02", "Rendre visible", "Relier l'idée à une formule, un schéma ou une expérience interactive."),
            ("03", "Mettre en pratique", "Calculer, vérifier ton raisonnement et écrire du code sur un problème concret."),
        ]
        method_note = "Pas seulement davantage de contenu : un chemin plus clair entre connaître une formule et comprendre quand et pourquoi l'utiliser."
        hero_art_label = "DE LA DONNÉE À LA DÉCISION"
        hero_art = [("01", "OBSERVER", "Une question réelle"), ("02", "MODÉLISER", "Une structure mathématique"), ("03", "DÉCIDER", "Un résultat expliqué")]
        hero_cta = "Commencer le parcours"
        mini_kicker, mini_title = "UNE EXPÉRIENCE EN 30 SECONDES", "Visualise la puissance des intérêts composés."
        mini_text = "Modifie le capital de départ, le taux ou la durée. La courbe et le résultat évoluent instantanément — sans compte ni tableur."
        mini_capital, mini_rate, mini_years = "Capital initial", "Taux annuel effectif", "Durée"
        mini_future, mini_interest, mini_factor = "Capital final", "Intérêts cumulés", "Multiplicateur"
        mini_formula = "A = C × (1 + i)ⁿ · capitalisation annuelle, sans versements supplémentaires"
        mini_chart_aria = "Évolution du capital au fil du temps"
        domains_count = "domaines"
    A = {n: v for n, v in locals().items() if n in ['domains_count', 'domains_heading', 'domains_kicker', 'domains_text', 'hero_art', 'hero_art_label', 'hero_cta', 'intro_kicker', 'intro_text', 'intro_title', 'method', 'method_heading', 'method_kicker', 'method_note', 'mini_capital', 'mini_chart_aria', 'mini_factor', 'mini_formula', 'mini_future', 'mini_interest', 'mini_kicker', 'mini_rate', 'mini_text', 'mini_title', 'mini_years', 'start_action', 'start_kicker', 'start_text', 'start_title', 'stat_domains', 'stat_languages', 'stat_sessions', 'video_action', 'video_chapters', 'video_heading', 'video_kicker', 'video_on', 'video_play', 'video_text']}
    A["hero_foot"] = "ACTUARIAL THINKING · LEARN / MODEL / PRACTICE" if en else "PENSÉE ACTUARIELLE · APPRENDRE / MODÉLISER / PRATIQUER"
    A["mini_lab"] = True
    A.update(lab_texte("accueil", langue, {}))  # texts of the current Lab (parcours.yaml, lab.accueil.<langue>)
    art = "".join(
        f'<div class="hero-step"><span class="hero-step-n mono">{num}</span>'
        f'<span class="hero-step-copy"><b>{label}</b><small>{desc}</small></span></div>'
        for num, label, desc in A["hero_art"])
    # Featured video: the first session's Actu-Basics video, in the page language only (JG, 19/12/2026).
    video_home = ""
    videos = charger_seance(premiere).get("actu_basics", {}).get("videos", []) if premiere else premier_module.get("videos_intro", [])
    v = next((x for x in videos if x["langue"] == langue), None)
    cible_video = cible_debut if premiere else f'{premier_module["id"]}/index.html'
    if v:
        chapitres = "".join(f'<li><span class="mono">{k:02d}</span>{e(c)}</li>' for k, c in enumerate(A["video_chapters"], 1))
        sortie = f' data-sortie="{e(v["sortie"])}"' if v.get("sortie") else ""
        video_home = (
            f'<section class="home-video"><div class="home-video-copy"><span class="eyebrow">{A["video_kicker"]}</span>'
            f'<h2>{A["video_heading"]}</h2><p>{A["video_text"]}</p><ol class="home-video-chapters">{chapitres}</ol>'
            f'<a class="start-link" href="{cible_video}">{A["video_action"]} <span aria-hidden="true">→</span></a></div>'
            f'<button type="button" class="video video-play home-video-card" data-yt="{e(v["id"])}" data-yt-titre="{e(v["titre"])}"{sortie} aria-label="{A["video_play"]} : {e(v["titre"])}">'
            f'<img class="video-thumb" data-yt-thumb="{e(v["id"])}" alt="" decoding="async"><span class="yt-play" aria-hidden="true"></span>'
            f'<span class="video-in"><span class="eyebrow light">Actu-Basics{(" · " + e(v["duree"])) if v.get("duree") else ""}</span>'
            f'<span class="video-q">{e(v["titre"])}</span>'
            f'<span class="play" data-sortie-etat data-sortie-prefixe="{A["video_on"]}">▶ {A["video_play"]}</span></span></button></section>')
    mini_lab = (
        f'<section class="home-mini-lab" id="mini-lab"><div class="mini-lab-head"><span class="eyebrow">{A["mini_kicker"]}</span>'
        f'<h2>{A["mini_title"]}</h2><p>{A["mini_text"]}</p></div>'
        f'<div class="mini-lab-grid"><div class="mini-lab-controls">'
        f'<label class="mini-control"><span>{A["mini_capital"]}</span><output id="mini-capital-label">3 000</output><input id="mini-capital" type="range" min="500" max="10000" step="500" value="3000"></label>'
        f'<label class="mini-control"><span>{A["mini_rate"]}</span><output id="mini-rate-label">{"4%" if langue == "en" else "4 %"}</output><input id="mini-rate" type="range" min="0" max="12" step="0.5" value="4"></label>'
        f'<label class="mini-control"><span>{A["mini_years"]}</span><output id="mini-years-label">5</output><input id="mini-years" type="range" min="1" max="30" step="1" value="5"></label>'
        f'<div class="mini-lab-stats"><div><span>{A["mini_future"]}</span><strong id="mini-future">—</strong></div><div><span>{A["mini_interest"]}</span><strong id="mini-interest">—</strong></div><div><span>{A["mini_factor"]}</span><strong id="mini-factor">—</strong></div></div>'
        f'<p class="mini-formula">{A["mini_formula"]}</p></div>'
        f'<div class="mini-lab-chart"><canvas id="mini-growth" aria-label="{A["mini_chart_aria"]}" role="img"></canvas><p id="mini-chart-summary" class="mini-chart-summary"></p></div></div></section>'
    ) if A["mini_lab"] else ""
    method_html = "".join(
        f'<article class="method-card"><span class="method-n mono">{num}</span><h3>{title}</h3><p>{desc}</p></article>'
        for num, title, desc in A["method"])
    return (
        f'<section class="hero"><div class="hero-in gutter">'
        f'<div class="hero-copy"><span class="eyebrow">{lab_texte("eyebrow", langue, t["eyebrow"])}</span><h1>{lab_texte("h1", langue, t["h1"])}</h1>'
        f'<p>{e(sous_titre)} {lab_texte("hero", langue, t["hero"])}</p>'
        f'<div class="hero-cta"><a class="cta" href="{cible_debut}" data-reprendre>{A["hero_cta"]} →</a>'
        f'<a class="cta-2" href="{url_compte(langue)}">{ICONE_COMPTE}{t["compte"]}</a></div></div>'
        f'{visuel_hero(A, art, langue)}'
        f'</div></section>'
        f'<main class="home home-plan gutter">{plan_parcours(parcours, langue)}{mini_lab}</main>')


def visuel_hero(A: dict, art: str, langue: str) -> str:
    """The hero picture of the path's home page: each path has its own (JG, 25/12/2026: a specific design per path,
    the same structure). « hero_visuel » in parcours.yaml picks it; without it, the three steps of the actuarial path."""
    sorte = LAB.get("hero_visuel")
    pied_v = f'<span class="hero-visual-foot">{A["hero_foot"]}</span>'
    tete = f'<aside class="hero-visual" data-visuel="{sorte or "etapes"}" aria-label="{A["hero_art_label"]}"><span class="hero-visual-label">{A["hero_art_label"]}</span>'
    etapes = [(n, b, d) for n, b, d in A["hero_art"]]
    if sorte == "tableur":
        # A small spreadsheet: formula bar, column letters, row numbers, a selected total cell and its fill handle.
        fx = "=SOMME(D2:D4)" if langue == "fr" else "=SUM(D2:D4)"
        entetes = ["Contrat", "Produit", "Prime", "Total"] if langue == "fr" else ["Policy", "Product", "Premium", "Total"]
        lignes = [["P-201", "Auto", "1 200", "1 200"], ["P-202", "Santé", "2 400", "2 400"], ["P-203", "Habitation", "800", "800"]]
        if langue == "en":
            lignes = [["P-201", "Auto", "1,200", "1,200"], ["P-202", "Health", "2,400", "2,400"], ["P-203", "Home", "800", "800"]]
        cols = "".join(f'<span class="xl-col">{c}</span>' for c in "ABCD")
        corps = f'<span class="xl-row">1</span>' + "".join(f'<span class="xl-cell xl-head">{e(h)}</span>' for h in entetes)
        for k, l in enumerate(lignes, 2):
            corps += f'<span class="xl-row">{k}</span>' + "".join(
                f'<span class="xl-cell{" xl-num" if j >= 2 else ""}">{e(v)}</span>' for j, v in enumerate(l))
        total = "4 400" if langue == "fr" else "4,400"
        corps += (f'<span class="xl-row">5</span><span class="xl-cell xl-head">{"Total" if langue == "en" else "Total"}</span>'
                  f'<span class="xl-cell"></span><span class="xl-cell"></span><span class="xl-cell xl-num xl-sel">{total}</span>')
        statut = "".join(f'<span class="xl-tab{" xl-tab-on" if k == 1 else ""}"><b class="mono">{n}</b> {e(b)}</span>'
                         for k, (n, b, d) in enumerate(etapes))
        return (f'{tete}<div class="xl-sheet" aria-hidden="true"><div class="xl-fx"><span class="xl-name mono">D5</span>'
                f'<span class="xl-fx-ico">fx</span><span class="xl-fx-f mono">{fx}</span></div>'
                f'<div class="xl-grid"><span class="xl-corner"></span>{cols}{corps}</div>'
                f'<div class="xl-tabs">{statut}</div></div>{pied_v}</aside>')
    if sorte == "histogramme":
        barres = [28, 46, 72, 96, 84, 58, 34, 18]
        rects = "".join(f'<rect x="{18 + k * 36}" y="{150 - h}" width="28" height="{h}" rx="3"/>' for k, h in enumerate(barres))
        svg = (f'<svg class="hv-svg" viewBox="0 0 320 180" aria-hidden="true"><g class="hv-grid">'
               + "".join(f'<line x1="10" x2="310" y1="{y}" y2="{y}"/>' for y in (30, 70, 110, 150)) +
               f'</g><g class="hv-bars">{rects}</g><path class="hv-curve" d="M14 146 C 70 140, 100 60, 140 46 S 210 70, 250 118 S 300 146, 312 148"/>'
               f'<line class="hv-mean" x1="140" x2="140" y1="20" y2="160"/><text class="hv-txt" x="146" y="28">x̄</text></svg>')
        return f'{tete}{svg}<div class="hv-steps">{"".join(f"<span><b class=mono>{n}</b> {e(b)}</span>" for n, b, d in etapes)}</div>{pied_v}</aside>'
    if sorte == "arbre":
        svg = ('<svg class="hv-svg" viewBox="0 0 320 180" aria-hidden="true"><g class="hv-edges">'
               '<path d="M30 90 L130 45"/><path d="M30 90 L130 135"/><path d="M130 45 L250 22"/><path d="M130 45 L250 68"/>'
               '<path d="M130 135 L250 112"/><path d="M130 135 L250 158"/></g><g class="hv-nodes">'
               '<circle cx="30" cy="90" r="7"/><circle cx="130" cy="45" r="7"/><circle cx="130" cy="135" r="7"/>'
               '<circle cx="250" cy="22" r="6"/><circle cx="250" cy="68" r="6"/><circle cx="250" cy="112" r="6"/><circle cx="250" cy="158" r="6"/></g>'
               '<g class="hv-txt"><text x="66" y="56">0,3</text><text x="66" y="134">0,7</text><text x="182" y="26">0,9</text>'
               '<text x="182" y="70">0,1</text><text x="182" y="114">0,2</text><text x="182" y="160">0,8</text>'
               '<text x="262" y="26">A∩B</text><text x="262" y="162">Ā∩B̄</text></g></svg>')
        if langue == "en":
            svg = svg.replace(",", ".")
        return f'{tete}{svg}<div class="hv-steps">{"".join(f"<span><b class=mono>{n}</b> {e(b)}</span>" for n, b, d in etapes)}</div>{pied_v}</aside>'
    if sorte == "courbe":
        svg = ('<svg class="hv-svg hv-paper" viewBox="0 0 320 180" aria-hidden="true"><g class="hv-grid">'
               + "".join(f'<line x1="{x}" x2="{x}" y1="0" y2="180"/>' for x in range(0, 321, 20))
               + "".join(f'<line x1="0" x2="320" y1="{y}" y2="{y}"/>' for y in range(0, 181, 20)) +
               '</g><g class="hv-axes"><line x1="20" x2="310" y1="150" y2="150"/><line x1="40" x2="40" y1="170" y2="10"/></g>'
               '<path class="hv-curve" d="M40 148 C 110 146, 170 120, 210 80 S 270 18, 300 12"/>'
               '<line class="hv-tangent" x1="150" x2="270" y1="132" y2="44"/><circle class="hv-pt" cx="210" cy="80" r="5"/>'
               '<text class="hv-txt" x="218" y="98">f′(x₀)</text></svg>')
        return f'{tete}{svg}<div class="hv-steps">{"".join(f"<span><b class=mono>{n}</b> {e(b)}</span>" for n, b, d in etapes)}</div>{pied_v}</aside>'
    return f'{tete}<div class="hero-steps">{art}</div>{pied_v}</aside>'


def video_module(m: dict, langue: str) -> dict | None:
    """The module's Actu-Basics video in the page language: its intro video, else its first session's video."""
    videos = m.get("videos_intro") or (charger_seance(m["seances"][0]).get("actu_basics", {}).get("videos", []) if m.get("seances") else [])
    return next((v for v in videos if v["langue"] == langue), None)


def plan_parcours(parcours: dict, langue: str) -> str:
    """The whole path as one ordered list a learner can follow alone (JG, 24/12/2026: « on s'y perd »).

    Available modules first, in the advised order and grouped by domain; planned modules folded at the end.
    """
    t = TXT[langue]
    en = langue == "en"
    blocs, futurs, n = [], [], 0
    # « plan_complet » (Parcours mathématiques, JG 25/12/2026) : the planned modules stay at their place in the list, marked
    # « À venir », so the whole validated plan reads in order; otherwise they are folded at the end.
    complet = bool((parcours.get("lab") or {}).get("plan_complet"))
    for d in parcours["domaines"]:
        lignes = []
        for m in d["modules"]:
            if not (m.get("seances") or m.get("videos_intro") or m.get("ressources") or m.get("fichiers") or m.get("animations")):
                if complet:
                    n += 1
                    code, nom = mod_titre(m, langue).split(" · ", 1) if " · " in mod_titre(m, langue) else ("", mod_titre(m, langue))
                    lignes.append(
                        f'<li><div class="pl-row pl-row-futur"><span class="pl-n mono"></span>'
                        f'<span class="pl-thumb pl-thumb-vide" aria-hidden="true"></span>'
                        f'<span class="pl-c"><span class="pl-code mono">{e(code)}</span><span class="pl-t">{e(nom)}</span>'
                        f'<span class="pl-en">{e(mod_sous(m, langue))}</span></span>'
                        f'<span class="pl-s"><span class="pl-meta">{t["a_venir"]}</span></span></div></li>')
                else:
                    futurs.append((d, m))
                continue
            n += 1
            v = video_module(m, langue)
            code, nom = mod_titre(m, langue).split(" · ", 1) if " · " in mod_titre(m, langue) else ("", mod_titre(m, langue))
            nb = len(m.get("seances", []))
            seule = nb == 1
            cible = f'{m["seances"][0]}/index.html' if seule else f'{m["id"]}/index.html'
            if nb:
                etat = (f'<span class="pl-meta">{t["seance"](nb)}</span><span class="barre" aria-hidden="true"><i></i></span>'
                        f'<span class="pl-x" data-etat>{"Start →" if en else "Commencer →"}</span>')
                attrs = f' data-module="{m["id"]}"' + (f' data-seance="{m["seances"][0]}"' if seule else "")
            elif not v and m.get("animations"):
                etat = (f'<span class="pl-meta">{"Interactive animation · sessions coming soon" if en else "Animation interactive · séances bientôt"}</span>'
                        f'<span class="pl-x">{"Explore →" if en else "Explorer →"}</span>')
                attrs = ""
            else:
                sortie = f' data-sortie="{e(v["sortie"])}"' if v and v.get("sortie") else ""
                etat = (f'<span class="pl-meta">{"Video · sessions coming soon" if en else "Vidéo · séances bientôt"}</span>'
                        f'<span class="pl-x" data-sortie-etat>{"Watch →" if en else "Regarder →"}</span>')
                attrs = sortie
            vignette = (f'<span class="pl-thumb" aria-hidden="true"><img data-yt-thumb="{e(v["id"])}" data-yt-small alt="" decoding="async"></span>'
                        if v else '<span class="pl-thumb pl-thumb-vide" aria-hidden="true"></span>')
            lignes.append(
                f'<li><a class="pl-row" href="{cible}"{attrs}><span class="pl-n mono">{"" if complet else f"{n:02d}"}</span>{vignette}'
                f'<span class="pl-c"><span class="pl-code mono">{e(code)}</span><span class="pl-t">{e(nom)}</span>'
                f'<span class="pl-en">{e(mod_sous(m, langue))}</span></span><span class="pl-s">{etat}</span></a></li>')
        if lignes:
            # Each domain folds, so the page stays short; the first is open, and the script opens the learner's current one.
            ouvert = " open" if not blocs else ""
            nbm = f'{len(lignes)} module{"s" if len(lignes) > 1 else ""}'
            blocs.append(f'<details class="pl-dom" id="dom-{d["id"]}" data-dom="{d["id"]}"{ouvert}>'
                         f'<summary><h3 class="pl-dom-t">{e(dom_court(d, langue))}</h3>'
                         f'<span class="pl-dom-n">{nbm}</span><span class="pl-dom-chev" aria-hidden="true"></span></summary>'
                         f'<ol class="pl-list">{"".join(lignes)}</ol>'
                         f'<a class="pl-dom-lien" href="{d["id"]}/index.html">{("See the whole domain →" if en else "Voir tout le domaine →")}</a></details>')
    futur = ""
    if futurs:
        groupes = {}
        for d, m in futurs:
            groupes.setdefault(dom_titre(d, langue), []).append(mod_titre(m, langue))
        corps = "".join(f'<div class="pl-futur-d"><b>{e(dt)}</b><span>{e(" · ".join(ms))}</span></div>' for dt, ms in groupes.items())
        futur = (f'<details class="pl-futur"><summary>{("Coming next: " if en else "À venir : ")}{len(futurs)} modules</summary>{corps}</details>')
    titre = "Your path, step by step" if en else "Ton parcours, pas à pas"
    aide = ("Follow the list from top to bottom: each line is a video and its session. The button at the top always takes you back to where you stopped."
            if en else "Suis la liste de haut en bas : chaque ligne est une vidéo et sa séance. Le bouton du haut te ramène toujours là où tu t'es arrêté.")
    bascule_tout = (f'<div class="pl-tools"><button type="button" class="pl-all" data-ouvrir="{("Expand all" if en else "Tout déplier")}"'
                    f' data-fermer="{("Collapse all" if en else "Tout replier")}">{("Expand all" if en else "Tout déplier")}</button></div>')
    return (f'<section class="pl"><div class="pl-head"><h2>{titre}</h2><p class="lead">{aide}</p>{bascule_tout}</div>'
            f'{"".join(blocs)}{futur}</section>')


def page_domaine(parcours: dict, d: dict, k: int, langue: str) -> str:
    t = TXT[langue]
    lignes = []
    for m in d["modules"]:
        corps = f'<span class="mod-t">{e(mod_titre(m, langue))}</span><span class="mod-en">{e(mod_sous(m, langue))}</span>'
        if m.get("seances"):
            lignes.append(f'<li><a class="mod" href="../{m["id"]}/index.html" data-module="{m["id"]}"><span class="mod-c">{corps}</span>'
                          f'<span class="mod-s"><span class="mod-n">{t["seance"](len(m["seances"]))}</span>'
                          f'<span class="barre" aria-hidden="true"><i></i></span></span></a></li>')
        elif m.get("videos_intro") or m.get("ressources") or m.get("animations"):
            etat = t["video_ab"] if m.get("videos_intro") else (t["ressources_t"] if m.get("ressources") else t["animation"])
            lignes.append(f'<li><a class="mod" href="../{m["id"]}/index.html"><span class="mod-c">{corps}</span>'
                          f'<span class="mod-s"><span class="mod-n">{etat} · {t["a_venir_seances"]}</span></span></a></li>')
        else:
            lignes.append(f'<li><span class="mod futur"><span class="mod-c">{corps}</span>'
                          f'<span class="mod-s"><span class="mod-n">{t["a_venir"]}</span></span></span></li>')
    autres = parcours["domaines"]
    suivant = autres[k] if k < len(autres) else None
    lien_suivant = (f'<a class="suite" href="../{suivant["id"]}/index.html"><span class="eyebrow">{t["suivant"]}</span>'
                    f'<span>{e(dom_titre(suivant, langue))} →</span></a>') if suivant else ""
    return (
        f'<main class="page gutter">'
        f'<nav class="fil" aria-label="{e(t["fil"])}"><a href="../index.html">{t["accueil"]}</a><span>/</span><span>{e(dom_titre(d, langue))}</span></nav>'
        f'<div class="page-head"><span class="eyebrow mono">{t["domaine"]} {k:02d}</span><h1>{e(dom_titre(d, langue))}</h1>'
        f'<p class="en">{e(dom_sous(d, langue))}</p><p class="lead">{e(dom_accroche(d, langue))}</p></div>'
        f'<ol class="mods-l">{"".join(lignes)}</ol>{lien_suivant}</main>')


def page_module(d: dict, m: dict, infos: dict, langue: str) -> str:
    t = TXT[langue]
    lignes = []
    for j, sid in enumerate(m.get("seances", []), 1):
        s = infos[sid]
        sous = s["en"] if langue == "fr" else charger_seance(sid)["titre"]
        lignes.append(
            f'<li><a class="sea" href="../{sid}/index.html" data-seance="{sid}">'
            f'<span class="sea-n mono">{j:02d}</span>'
            f'<span class="sea-c"><span class="sea-t">{e(s["titre"])}</span><span class="sea-en">{e(sous)}</span></span>'
            f'<span class="sea-s"><span class="sea-d">{t["min_etapes"](s["duree"], len(s["etapes"]))}</span>'
            f'<span class="barre" aria-hidden="true"><i></i></span><span class="sea-x" data-etat>{t["commencer_f"]}</span></span></a></li>')
    code, nom = mod_titre(m, langue).split(" · ", 1)
    # Introductory videos of the module: only the one in the page language (JG, 19/12/2026).
    intro = []
    for v in (x for x in m.get("videos_intro", []) if x["langue"] == langue):
        sortie = f' data-sortie="{e(v["sortie"])}"' if v.get("sortie") else ""
        meta = t["video_ab"] + (f' · {e(v["duree"])}' if v.get("duree") else "")
        intro.append(
            f'<li><a class="sea" href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener"{sortie}>'
            f'<span class="sea-n mono" aria-hidden="true">▶</span>'
            f'<span class="sea-vignette" aria-hidden="true"><img data-yt-thumb="{e(v["id"])}" data-yt-small alt="" decoding="async"></span>'
            f'<span class="sea-c"><span class="sea-t">{e(v["titre"])}</span><span class="sea-en">{meta}</span></span>'
            f'<span class="sea-s"><span class="sea-x" data-sortie-etat>{t["regarder"]}</span></span></a></li>')
    # Resources of the module on another Actu-Basics site (e.g. the full Excel lesson, its sheet, its workbook).
    for r in m.get("ressources", []):
        url = r.get("url_en", r["url"]) if langue == "en" else r["url"]
        titre = r.get("en", r["titre"]) if langue == "en" else r["titre"]
        intro.append(
            f'<li><a class="sea" href="{e(url)}" target="_blank" rel="noopener">'
            f'<span class="sea-n mono" aria-hidden="true">↗</span>'
            f'<span class="sea-c"><span class="sea-t">{e(titre)}</span><span class="sea-en">{t["ressource"]}</span></span>'
            f'<span class="sea-s"><span class="sea-x">{t["ouvrir"]}</span></span></a></li>')
    # Files of the module served by Actu-Basics itself (JG, 25/12/2026: the Excel site lives in the path, no link out):
    # exercise workbooks and data, copied from contenus/<lab>/fichiers/ to <lab>/fichiers/.
    vers_fichiers = "../fichiers/" if langue == "fr" else "../../fichiers/"
    for f in m.get("fichiers", []):
        fic = f.get("fichier_en", f["fichier"]) if langue == "en" else f["fichier"]
        titre = f.get("en", f["titre"]) if langue == "en" else f["titre"]
        sorte = fic.rsplit(".", 1)[-1].upper()
        intro.append(
            f'<li><a class="sea sea-fichier" href="{vers_fichiers}{e(fic)}" download>'
            f'<span class="sea-n mono" aria-hidden="true">↓</span>'
            f'<span class="sea-c"><span class="sea-t">{e(titre)}</span><span class="sea-en">{sorte} · {t["telecharger_d"]}</span></span>'
            f'<span class="sea-s"><span class="sea-x">{t["telecharger"]}</span></span></a></li>')
    # Interactive figures of the module (JG, 27/12/2026: the site stands out by its animated explanations).
    for a in m.get("animations", []):
        intro.append(
            f'<li><a class="sea sea-anim" href="{e(a["id"])}/index.html">'
            f'<span class="sea-n mono" aria-hidden="true">◆</span>'
            f'<span class="sea-c"><span class="sea-t">{e(a["en"] if langue == "en" else a["titre"])}</span>'
            f'<span class="sea-en">{t["animation"]}</span></span>'
            f'<span class="sea-s"><span class="sea-x">{t["explorer"]}</span></span></a></li>')
    bloc_intro = (f'<h2 class="eyebrow">{t["intro"]}</h2><ol class="seas">{"".join(intro)}</ol>'
                  f'<h2 class="eyebrow">{t["seances_t"]}</h2>') if intro else ""
    return (
        f'<main class="page gutter">'
        f'<nav class="fil" aria-label="{e(t["fil"])}"><a href="../index.html">{t["accueil"]}</a><span>/</span>'
        f'<a href="../{d["id"]}/index.html">{e(dom_court(d, langue))}</a><span>/</span><span>{e(code)}</span></nav>'
        f'<div class="page-head"><span class="eyebrow">{t["module"]}</span><h1>{e(nom)}</h1>'
        f'<p class="en">{e(mod_sous(m, langue))}</p></div>'
        f'{bloc_intro}' + (f'<ol class="seas">{"".join(lignes)}</ol>' if lignes else f'<p class="lead">{t["seances_bientot"]}</p>')
        + format_court(m, langue) + '</main>')


def format_court(m: dict, langue: str) -> str:
    """Shorts already online, as plain links (DEC-098: only long videos are embedded; Shorts and TikTok are links)."""
    t = TXT[langue]
    courts = [c for c in m.get("courts", []) if c["langue"] == langue]
    if not courts:
        return ""
    liens = "".join(
        f'<li><a href="{e(url_court(c["url"]))}" target="_blank" rel="noopener">'
        f'<span class="court-p mono">{"TikTok" if c["plateforme"] == "tiktok" else "YouTube Shorts"}</span>'
        f'<span class="court-t">{e(c["titre"])}</span><span class="court-x" aria-hidden="true">↗</span></a></li>' for c in courts)
    return (f'<section class="courts no-math" aria-labelledby="courts-{e(m["id"])}"><h2 class="eyebrow" id="courts-{e(m["id"])}">{t["format_court"]}</h2>'
            f'<p class="courts-d">{t["format_court_d"]}</p><ul class="courts-l">{liens}</ul></section>')


def page_animation(d: dict, m: dict, a: dict, langue: str) -> str:
    """One interactive figure, in the board style of the sessions; the script and its stylesheet live in assets/figures/."""
    t = TXT[langue]
    base = "../../../" if langue == "en" else "../../"
    code = mod_titre(m, langue).split(" · ", 1)[0]
    titre = a["en"] if langue == "en" else a["titre"]
    accroche = a["accroche_en"] if langue == "en" else a["accroche"]
    return (
        f'<link rel="stylesheet" href="{base}assets/figures/figures.css">'
        f'<main class="page gutter fig-page">'
        f'<nav class="fil" aria-label="{e(t["fil"])}"><a href="../../index.html">{t["accueil"]}</a><span>/</span>'
        f'<a href="../../{d["id"]}/index.html">{e(dom_court(d, langue))}</a><span>/</span>'
        f'<a href="../index.html">{e(code)}</a><span>/</span><span>{t["animation"]}</span></nav>'
        f'<div class="page-head"><span class="eyebrow">{t["animation"]}</span><h1>{e(titre)}</h1>'
        f'<p class="lead">{e(accroche)}</p></div>'
        f'<section data-figure="{e(a["figure"])}"><noscript><p>{t["animation_js"]}</p></noscript></section>'
        f'<script defer src="{base}assets/figures/figure-core.js"></script>'
        f'<script defer src="{base}assets/figures/{e(a["figure"])}.js"></script>'
        f'<p class="lead"><a href="../index.html">← {e(mod_titre(m, langue))}</a></p></main>')


def codemirror(seance: dict, base: str) -> tuple[str, str]:
    """The code editor (about 400 KB) only on sessions that show code (DEC-136: lighter pages, same quality)."""
    texte = json.dumps(seance, ensure_ascii=False)
    if '"type": "code"' not in texte and '"code":' not in texte:
        return "", ""
    v = f"{base}assets/vendor/codemirror/"
    return (f'<link rel="stylesheet" href="{v}codemirror.css">',
            "\n".join(f'<script src="{v}{n}.js"></script>' for n in ("codemirror", "python", "matchbrackets", "closebrackets")))


def config_supabase(env=None) -> dict:
    """Public Supabase settings, from the SUPABASE_URL and SUPABASE_PUBLISHABLE_KEY variables (GitHub Actions).

    Only the project URL and the publishable key may reach the browser. A secret or service_role key stops the build.
    """
    env = os.environ if env is None else env
    url, cle = env.get("SUPABASE_URL", "").strip(), env.get("SUPABASE_PUBLISHABLE_KEY", "").strip()
    if not url and not cle:
        return {}
    if not re.fullmatch(r"https://[a-z0-9]{20}\.supabase\.co", url):
        sys.exit("SUPABASE_URL doit être de la forme https://<ref>.supabase.co")
    if cle.startswith("sb_secret_") or "service_role" in cle or not cle.startswith("sb_publishable_"):
        sys.exit("SUPABASE_PUBLISHABLE_KEY doit être la clé publique sb_publishable_…, jamais une clé secrète.")
    return {"url": url, "key": cle}


def chemins(chemin: str, langue: str) -> tuple[str, str, str]:
    """For a page at <chemin>/ in <langue>: (base to the site root for assets, root of this language, same page in the other language)."""
    parties = [p for p in chemin.split("/") if p]
    profondeur = len(parties) + (1 if langue == "en" else 0)
    base = "../" * profondeur
    racine = base + ("en/" if langue == "en" else "")
    autre = base + ("" if langue == "en" else "en/") + (chemin + "/" if chemin else "") + "index.html"
    return base, racine, autre


def service_worker() -> str:
    """Offline reading of the pages already opened (DEC-136, JG, 27/12/2026), one worker at the root of each path.

    Pages and data: network first, so an online reader always gets the latest version; the copy is kept for offline.
    Fonts libraries and logos (vendor, logos): cache first, they only change with a new build (versioned cache name).
    Nothing is cached ahead of time: a phone with little data only stores what the reader has opened.
    """
    version = hashlib.sha256(json.dumps(sorted(str(p.relative_to(SORTIE)) for p in SORTIE.rglob("*") if p.is_file())
                                        ).encode() + str(time.time_ns()).encode()).hexdigest()[:12]
    return f"""/* Actu-Basics: offline reading of the pages already opened (DEC-136). Generated by tools/construire.py. */
const CACHE = "ab-{version}";
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(caches.keys().then((cles) =>
  Promise.all(cles.filter((c) => c.startsWith("ab-") && c !== CACHE).map((c) => caches.delete(c)))).then(() => self.clients.claim())));
self.addEventListener("fetch", (e) => {{
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin) return;
  const fixe = /\\/assets\\/(vendor|logos)\\//.test(u.pathname);
  const garder = (rep) => {{ if (rep && rep.ok) {{ const copie = rep.clone(); caches.open(CACHE).then((c) => c.put(r, copie)); }} return rep; }};
  e.respondWith(fixe
    ? caches.match(r).then((vu) => vu || fetch(r).then(garder))
    : fetch(r).then(garder).catch(() => caches.match(r).then((vu) => vu || (r.mode === "navigate" ? caches.match(r.url.replace(/[^/]*$/, "index.html")) : undefined)))
        .then((rep) => rep || new Response("Hors connexion / Offline", {{status: 503, headers: {{"Content-Type": "text/plain; charset=utf-8"}}}})));
}});
"""


def construire() -> None:
    erreurs = verifier_depot()
    if erreurs:
        sys.exit("\n".join(erreurs))
    parcours = charger_parcours()
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    shutil.copytree(SITE / "assets", SORTIE / "assets")
    shutil.copytree(SITE / "vendor", SORTIE / "assets" / "vendor")
    copier_logos(SORTIE / "assets" / "logos")
    if (CONTENUS / "fichiers").is_dir():  # downloadable files of the path (workbooks, data)
        shutil.copytree(CONTENUS / "fichiers", SORTIE / "fichiers", ignore=shutil.ignore_patterns("sources.yaml"))
    (SORTIE / "assets" / "config.js").write_text(
        "window.PA_CONFIG = " + json.dumps(config_supabase()) + ";\n", encoding="utf-8")
    g_seance = Template((SITE / "gabarits" / "seance.html").read_text(encoding="utf-8"))
    g_page = Template((SITE / "gabarits" / "page.html").read_text(encoding="utf-8"))

    for langue in LANGUES:
        t = TXT[langue]
        sortie = SORTIE if langue == "fr" else SORTIE / langue
        infos = {}
        for dom, m, sid in seances(parcours):
            s = charger_seance(sid, langue)
            infos[sid] = s
            base, racine, autre = chemins(sid, langue)
            donnees = dict(s, accueil=racine + "index.html", module_url=racine + m["id"] + "/index.html",
                           module_titre=mod_titre(m, langue), domaine_titre=dom_titre(dom, langue))
            page = g_seance.substitute(
                parcours=CONTENUS.name,
                titre=e(s["titre"]), site_title=e(titre_site(langue)), retour=retour_site(langue), marque=marque(racine, langue, base), favicon=base + favicon_url(langue), base=base, accueil=donnees["accueil"], lang=langue, autre=autre,
                bascule=bascule(langue, autre), alt_fr=base + sid + "/index.html", alt_en=base + "en/" + sid + "/index.html", compte=t["compte"], racine=racine, theme=bouton_theme(langue), compte_url=url_compte(langue),
                progression=t["progression"], etapes=t["etapes"],
                codemirror_css=codemirror(s, base)[0], codemirror_js=codemirror(s, base)[1],
                donnees=json.dumps(donnees, ensure_ascii=False).replace("</", "<\\/"))
            cible = sortie / sid / "index.html"
            cible.parent.mkdir(parents=True, exist_ok=True)
            cible.write_text(page, encoding="utf-8")
        plan = plan_json(parcours, {sid: (len(s["etapes"]), s["titre"]) for sid, s in infos.items()})
        titres = {sid: (len(s["etapes"]), s["titre"]) for sid, s in infos.items()}

        def ecrire(chemin, titre, description, contenu, actif="", classe=""):
            base, racine, autre = chemins(chemin, langue)
            cible = (sortie / chemin / "index.html") if chemin else sortie / "index.html"
            cible.parent.mkdir(parents=True, exist_ok=True)
            cible.write_text(g_page.substitute(
                parcours=CONTENUS.name,
                titre=e(titre), description=e(description), favicon=base + favicon_url(langue), base=base, classe=classe, plan=plan, lang=langue,
                alt_fr=base + (chemin + "/" if chemin else "") + "index.html",
                alt_en=base + "en/" + (chemin + "/" if chemin else "") + "index.html",
                entete=entete(parcours, racine, autre, langue, actif, base), contenu=contenu,
                pied=pied(parcours, racine, autre, langue, base)), encoding="utf-8")

        nom_site = titre_site(langue)
        ecrire("", nom_site, parcours["sous_titre"] if langue == "fr" else parcours["sous_titre_en"],
               page_accueil(parcours, titres, langue), classe="accueil")
        for k, d in enumerate(parcours["domaines"], 1):
            ecrire(d["id"], f'{dom_titre(d, langue)} · {nom_site}', dom_accroche(d, langue), page_domaine(parcours, d, k, langue), actif=d["id"])
            for m in d["modules"]:
                if m.get("seances") or m.get("videos_intro") or m.get("ressources") or m.get("animations") or m.get("fichiers") or m.get("courts"):
                    ecrire(m["id"], f'{mod_titre(m, langue)} · {nom_site}', f'{mod_titre(m, langue)}. {dom_accroche(d, langue)}', page_module(d, m, infos, langue), actif=d["id"])
                for a in m.get("animations", []):
                    ecrire(f'{m["id"]}/{a["id"]}', f'{a["en"] if langue == "en" else a["titre"]} · {nom_site}',
                           a["accroche_en"] if langue == "en" else a["accroche"], page_animation(d, m, a, langue), actif=d["id"])
        # One account for all of Actu-Basics: the former per-path page (old bookmarks, magic links) leads to it.
        cible_compte = url_compte(langue)
        renvoi = (f'<main class="page gutter"><p class="lead"><a href="{cible_compte}">{t["compte"]} →</a></p>'
                  f'<script>location.replace({json.dumps(cible_compte)} + location.hash);</script></main>')
        ecrire("compte", f'{t["compte"]} · {nom_site}', t["compte_desc"], renvoi)
    (SORTIE / ".nojekyll").write_text("", encoding="utf-8")
    (SORTIE / "sw.js").write_text(service_worker(), encoding="utf-8")
    print(f"Site construit dans {SORTIE}")


def construire_compte_global() -> Path:
    """The single Actu-Basics account page, served at /compte/ (FR) and /compte/en/ (EN) (JG, 20/12/2026).

    Same account script and Supabase project as the paths: signing in once covers every path, on the same origin.
    """
    sortie = RACINE / "_site" / "_compte"
    if sortie.exists():
        shutil.rmtree(sortie)
    shutil.copytree(SITE / "assets", sortie / "assets")
    shutil.copytree(SITE / "vendor", sortie / "assets" / "vendor")
    copier_logos(sortie / "assets" / "logos")
    (sortie / "assets" / "config.js").write_text("window.PA_CONFIG = " + json.dumps(config_supabase()) + ";\n", encoding="utf-8")
    g_page = Template((SITE / "gabarits" / "page.html").read_text(encoding="utf-8"))
    parcours_labs = []
    ordre = {nom: k for k, nom in enumerate(ORDRE_PARCOURS)}
    for nom in sorted(labs_disponibles(), key=lambda n: (ordre.get(n, 99), n)):
        plan = yaml.safe_load((RACINE / "contenus" / nom / "parcours.yaml").read_text(encoding="utf-8")) or {}
        lab = plan.get("lab") or {}
        parcours_labs.append((nom, lab.get("libelle", {}), plan.get("titre", nom)))
    for langue in LANGUES:
        t = TXT[langue]
        base, racine, autre = chemins("", langue)
        liens = "".join(
            f'<a href="{SITE_ACTU_BASICS}labs/{nom}/{"en/" if langue == "en" else ""}index.html">'
            f'{e((libelle.get(langue) or titre).capitalize())}</a>' for nom, libelle, titre in parcours_labs)
        entete_c = (
            f'<header class="nav gutter"><div class="nav-in">'
            f'<span class="brand brand-lockup"><a class="brand-mark" href="{url_site(langue)}" aria-label="{t["retour_ab"]}">'
            f'<img class="brand-logo brand-logo-light" src="{base}assets/logos/{logo_fichier(langue, "light")}" alt="ACTU-BASICS" width="44" height="44">'
            f'<img class="brand-logo brand-logo-dark" src="{base}assets/logos/{logo_fichier(langue)}" alt="" width="44" height="44" loading="lazy"></a>'
            f'<a class="brand-copy" href="{url_site(langue)}"><strong>ACTU-BASICS</strong><small>{e(t["compte"]).upper()}</small></a></span>'
            f'<nav class="nav-links" aria-label="{t["labs"]}">{liens}</nav>'
            f'<details class="nav-more" hidden><summary>{"More" if langue == "en" else "Plus"}<span aria-hidden="true">▾</span></summary><div class="nav-more-sheet"></div></details>'
            f'<details class="nav-menu"><summary aria-label="{t["menu"]}" aria-controls="nav-sheet" aria-expanded="false"><span></span><span></span></summary>'
            f'<nav class="nav-sheet" id="nav-sheet" aria-label="{t["labs"]}"><a class="nav-site" href="{url_site(langue)}">{t["site_ab"]}</a>{liens}</nav></details>'
            f'{bascule(langue, autre)}{bouton_theme(langue)}</div></header>')
        pied_c = (f'<footer class="pied gutter"><div class="pied-in"><div class="pied-col"><p>{t["pied"]}</p></div>'
                  f'<nav class="pied-col" aria-label="Actu-Basics"><span class="eyebrow">Actu-Basics</span>'
                  f'<a href="{url_site(langue)}">{t["site_ab"]}</a><a href="{url_labs(langue)}">{t["tous_labs"]}</a></nav></div></footer>')
        contenu = (SITE / "gabarits" / ("compte.html" if langue == "fr" else "compte.en.html")).read_text(encoding="utf-8")
        cible = sortie / ("en" if langue == "en" else "") / "index.html"
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(g_page.substitute(
            parcours="compte",
            titre=e(f'{t["compte"]} · ACTU-BASICS'), description=e(t["compte_desc"]), favicon=base + favicon_url(langue), base=base,
            classe="", plan="[]", lang=langue, alt_fr=base + "index.html", alt_en=base + "en/index.html",
            entete=entete_c, contenu=contenu, pied=pied_c), encoding="utf-8")
    (sortie / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Compte commun construit dans {sortie}")
    return sortie


def main(argv: list[str] | None = None) -> int:
    """Run canonical validation only, or build the bilingual static site."""
    args = sys.argv[1:] if argv is None else argv
    if "--lab" in args:
        choisir_lab(args[args.index("--lab") + 1])
    if "--tous" in args:
        for nom in labs_disponibles():
            choisir_lab(nom)
            if "--verifier" in args:
                errors = verifier_depot()
                if errors:
                    print("\n".join(errors), file=sys.stderr)
                    return 1
            else:
                construire()
        if "--verifier" not in args:
            construire_compte_global()
        if "--verifier" in args:
            print("All Labs are structurally valid.")
        return 0
    if "--verifier" in args:
        errors = verifier_depot()
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print("Course plan and referenced sessions are structurally valid.")
        return 0
    construire()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
