"""Contrôle des animations de sondages.py (erreur standard, marge d'erreur), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

import math

from ..pages import PageInvalide
from .catalogue import _axe, _exiger

Z95 = 1.96


def marge(p: float, n: int, z: float = Z95) -> float:
    """Marge d'erreur z × racine de p(1 − p)/n, en proportion (p entre 0 et 1)."""
    return z * math.sqrt(p * (1 - p) / n)


def _tailles(v, nom: str, maxi: int):
    if not 2 <= len(v) <= maxi or any(not isinstance(n, int) or n < 2 for n in v) or list(v) != sorted(set(v)):
        raise PageInvalide(f"vecto {nom} : 2 à {maxi} tailles entières, croissantes")


def erreur_standard_n(d: dict) -> int:
    """La cloche des moyennes se resserre quand n grandit (à gauche) pendant qu'un point descend la courbe σ/√n
    (à droite). Étapes : axes et première taille ; puis une par taille suivante."""
    _exiger(d, "mu", "sigma", "tailles", "axe_x", "axe_n", "axe_es")
    _tailles(d["tailles"], "erreur_standard_n", 4)
    for a, nom in (("axe_x", "des moyennes"), ("axe_n", "des tailles"), ("axe_es", "des erreurs standards")):
        _axe(d[a], nom)
    if d["sigma"] <= 0 or not d["axe_x"]["min"] < d["mu"] < d["axe_x"]["max"]:
        raise PageInvalide("vecto erreur_standard_n : σ > 0 et μ à l'intérieur de l'axe")
    if d["axe_n"]["min"] != 0 or d["axe_es"]["min"] != 0 or d["tailles"][-1] > d["axe_n"]["max"]:
        raise PageInvalide("vecto erreur_standard_n : axes de n et de l'erreur depuis 0, tailles dans l'axe")
    if d["sigma"] / math.sqrt(d["tailles"][0]) > d["axe_es"]["max"]:
        raise PageInvalide("vecto erreur_standard_n : erreur standard hors de l'axe")
    return len(d["tailles"])


def sondages_repetes(d: dict) -> int:
    """Le même sondage recommencé : un point et sa marge à 95 % par sondage, en bleu si l'intervalle contient la vraie
    proportion, en orange sinon. `nom` (nom de l'axe) et `unite` (« portefeuille »…, à la place de « sondage ») sont facultatifs.
    Étapes : axe et vraie valeur ; premier sondage ; tous les autres ; décompte."""
    _exiger(d, "p", "n", "oui", "axe")
    for cle in ("nom", "unite"):
        if cle in d and (not isinstance(d[cle], str) or not d[cle].strip()):
            raise PageInvalide(f"vecto sondages_repetes : `{cle}` doit être un texte non vide")
    _axe(d["axe"], "des pourcentages")
    if not 0 < d["p"] < 1 or not 5 <= len(d["oui"]) <= 24:
        raise PageInvalide("vecto sondages_repetes : p entre 0 et 1, 5 à 24 sondages")
    for k in d["oui"]:
        q = k / d["n"]
        if not 0 < q < 1:
            raise PageInvalide("vecto sondages_repetes : nombre de oui entre 1 et n − 1")
        m = marge(q, d["n"])
        if 100 * (q - m) < d["axe"]["min"] or 100 * (q + m) > d["axe"]["max"]:
            raise PageInvalide("vecto sondages_repetes : intervalle hors de l'axe")
    return 4


def marge_sondage(d: dict) -> int:
    """Un résultat de sondage et sa marge à 95 %, comparés à un seuil, pour des tailles croissantes : l'intervalle
    franchit le seuil ou non. Étapes : axe, seuil et estimation ; puis une par taille."""
    _exiger(d, "p", "tailles", "seuil", "axe")
    _tailles(d["tailles"], "marge_sondage", 3)
    _axe(d["axe"], "des pourcentages")
    m = marge(d["p"], d["tailles"][0]) if 0 < d["p"] < 1 else 1
    if 100 * (d["p"] - m) < d["axe"]["min"] or 100 * (d["p"] + m) > d["axe"]["max"]:
        raise PageInvalide("vecto marge_sondage : p entre 0 et 1, intervalle dans l'axe")
    if not d["axe"]["min"] < d["seuil"] < d["axe"]["max"]:
        raise PageInvalide("vecto marge_sondage : seuil (en pour cent) dans l'axe")
    return 1 + len(d["tailles"])


def variance_proportion(d: dict) -> int:
    """La parabole p(1 − p) : lectures en quelques points, puis le sommet 1/4 en p = 1/2.
    Étapes : axes et courbe ; lectures ; sommet."""
    _exiger(d, "lectures")
    if not 1 <= len(d["lectures"]) <= 3 or any(not 0 < p < 1 or p == 0.5 for p in d["lectures"]):
        raise PageInvalide("vecto variance_proportion : 1 à 3 lectures entre 0 et 1, autres que 0,5")
    return 3


SONDAGES = {f.__name__: f for f in (erreur_standard_n, sondages_repetes, marge_sondage, variance_proportion)}
