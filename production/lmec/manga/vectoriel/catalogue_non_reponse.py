"""Contrôle des animations de non_reponse.py (non-réponse, calage, taille efficace, poids de réplication), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _axe, _exiger


def redressement(d: dict) -> int:
    """Personnes tirées, réponses et absents, résultat brut, poids (aire des points), résultat redressé, vérité.
    Un point = `personnes_par_point` personnes ; `oui` : oui parmi les répondants, `oui_absents` : parmi les absents."""
    _exiger(d, "groupes", "personnes_par_point", "legende_oui")
    if len(d["groupes"]) != 2:
        raise PageInvalide("vecto redressement : deux groupes")
    for g in d["groupes"]:
        _exiger(g, "nom", "contactes", "repondants", "oui", "oui_absents")
        if not 10 <= g["contactes"] <= 60 or not 0 < g["repondants"] <= g["contactes"]:
            raise PageInvalide("vecto redressement : 10 à 60 points par groupe, et au moins un répondant")
        if not 0 <= g["oui"] <= g["repondants"] or not 0 <= g["oui_absents"] <= g["contactes"] - g["repondants"]:
            raise PageInvalide("vecto redressement : plus de oui que de personnes")
    return 6


def calage(d: dict) -> int:
    """Calage itératif d'un tableau 2 × 2 sur ses deux marges : tableau et cibles ; passage en lignes ; passage en
    colonnes ; passages suivants (`cycles` ≥ 2, un cycle = lignes puis colonnes) ; poids de chaque cellule."""
    _exiger(d, "table", "cibles_lignes", "cibles_colonnes", "noms_lignes", "noms_colonnes")
    if len(d["table"]) != 2 or any(len(l) != 2 or min(l) <= 0 for l in d["table"]):
        raise PageInvalide("vecto calage : tableau 2 × 2 d'effectifs strictement positifs")
    n = sum(map(sum, d["table"]))
    for c in ("cibles_lignes", "cibles_colonnes"):
        if len(d[c]) != 2 or abs(sum(d[c]) - n) > 1e-9 or min(d[c]) <= 0:
            raise PageInvalide(f"vecto calage : {c} doit compter deux valeurs de somme {n}")
    if not 2 <= d.get("cycles", 2) <= 3:
        raise PageInvalide("vecto calage : 2 ou 3 cycles")
    return 5


def taille_efficace(d: dict) -> int:
    """n / (1 + (m − 1) ρ) selon la taille m des grappes : axes et cas ρ = 0 ; courbe ; lecture au point m ; réponses
    « perdues » grisées."""
    _exiger(d, "n", "taille_grappe", "rho", "axe_m")
    if not 0 < d["rho"] <= 1 or not 1 < d["taille_grappe"] < d["axe_m"]["max"]:
        raise PageInvalide("vecto taille_efficace : 0 < rho ≤ 1, et taille de grappe entre 1 et la fin de l'axe")
    return 4


def jackknife(d: dict) -> int:
    """Une grappe retirée à la fois : grappes et moyenne ; moyennes sans chaque grappe ; écarts et carrés ; variance."""
    _exiger(d, "valeurs", "noms", "axe")
    _axe(d["axe"], "des valeurs")
    if not 3 <= len(d["valeurs"]) <= 6 or len(d["noms"]) != len(d["valeurs"]):
        raise PageInvalide("vecto jackknife : 3 à 6 grappes de même taille, un nom par grappe")
    if d["axe"]["min"] != 0 or not all(0 < v <= d["axe"]["max"] for v in d["valeurs"]):
        raise PageInvalide("vecto jackknife : axe qui part de zéro et contient toutes les valeurs")
    return 4


NON_REPONSE = {f.__name__: f for f in (redressement, calage, taille_efficace, jackknife)}
